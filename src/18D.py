# /// script
# requires-python = ">=3.12,<3.13"
# dependencies = ["torch==2.8.0", "transformers==4.57.3", "numpy==2.3.5"]
# ///
"""ENGRAM 18D. Frozen Qwen pilot. Run with uv run src/18D.py."""
import argparse
import json
import platform
from pathlib import Path
from datetime import datetime, timezone

MODEL = 'Qwen/Qwen3-1.7B'
REV = '70d244cc86ccca08cf5af4e1e306ecf908b1ad5e'
PAIRS = [('red','blue','circle','square'),('green','yellow','triangle','star'),
         ('black','white','heart','diamond'),('pink','orange','oval','cross')]


def cases():
    for a,b,u,v in PAIRS:
        for c,d in [(a,b),(b,a)]:
            for s,t in [(u,v),(v,u)]:
                for reverse in [False,True]:
                    yield c,d,s,t,reverse


def prompt(c,s,question,options):
    return (f'The shape is a {s}. The color is {c}. Record complete.\n'
            f'What is the {question}? A: {options[0]}. B: {options[1]}. '
            'Reply only with the letter A or B.')


def group(case,question):
    c,d,s,t,reverse = case
    options = (c,d) if question=='color' else (s,t)
    if reverse:
        options = options[::-1]
    # Receiver, different color and shape, same color and different shape,
    # explicit edit retaining the shape of the receiver.
    return [prompt(*p,question,options) for p in [(c,s),(d,t),(c,t),(d,s)]],int(reverse)


def score(rows):
    n = len(rows)
    def rate(test):
        return round(100*sum(test(r) for r in rows)/n,3)
    return dict(n=n,base=rate(lambda r:r['base']==r['want']),
                explicit=rate(lambda r:r['explicit']==r['target']),
                target=rate(lambda r:r['patch']==r['target']),
                changed=rate(lambda r:r['base']!=r['patch']),
                control_changed=rate(lambda r:r['base']!=r['control']),
                self_changed=rate(lambda r:r['base']!=r['self']))


def summary(rows):
    return {f"{layer}-{site}-{question}":score([r for r in rows if
            (r['layer'],r['site'],r['question'])==(layer,site,question)])
            for layer,site,question in sorted({(r['layer'],r['site'],r['question']) for r in rows})}


def test():
    assert len(set(cases()))==32
    for question in ('color','shape'):
        for case in cases():
            texts,want=group(case,question)
            assert len(set(texts))==4
            assert ('AB'[want]+': '+(case[0] if question=='color' else case[2])+'.') in texts[0]
    rows=[dict(layer=1,site='neutral',question='color',want=0,target=1,base=0,
               explicit=1,patch=1,control=0,self=0)]
    assert summary(rows)['1-neutral-color']==dict(n=1,base=100,explicit=100,target=100,
                    changed=100,control_changed=0,self_changed=0)
    print('OK · 32 scenari, due domande, quattro testi per gruppo e metriche sintetiche.')


def run(args):
    import torch
    import transformers
    from transformers import AutoTokenizer,AutoModelForCausalLM
    device = 'cpu' if args.cpu else 'mps'
    if device=='mps' and not torch.backends.mps.is_available():
        raise SystemExit('MPS non disponibile. Controlla macOS e Python arm64 oppure usa --cpu.')
    dtype = torch.bfloat16 if device=='cpu' else torch.float16
    print('Caricamento',MODEL,device,dtype,flush=True)
    model=AutoModelForCausalLM.from_pretrained(args.local or MODEL,revision=REV,dtype=dtype,attn_implementation='eager',
             trust_remote_code=False,use_safetensors=True).eval().requires_grad_(False).to(device)
    revision=model.config._commit_hash or REV
    tok=AutoTokenizer.from_pretrained(args.local or MODEL,revision=revision,trust_remote_code=False)
    layers=model.model.layers
    choices=[tok.encode(x,add_special_tokens=False) for x in ('A','B')]
    assert all(len(a)==1 for a in choices) and choices[0]!=choices[1]
    ids=[a[0] for a in choices]
    def inputs(text):
        chat=tok.apply_chat_template([dict(role='user',content=text)],tokenize=False,
                                     add_generation_prompt=True,enable_thinking=False)
        enc=tok(chat,return_offsets_mapping=True,add_special_tokens=False)
        color_end=chat.index('. Record complete.')
        marker_end=chat.index('complete.',color_end)+len('complete')
        def locate(end):
            return next(i for i,(a,b) in enumerate(enc.offset_mapping) if a<end<=b)
        return torch.tensor([enc.input_ids],device=device),[locate(color_end),locate(marker_end)]
    selected=[len(layers)//2-1] if args.quick else [len(layers)//4-1,len(layers)//2-1,3*len(layers)//4-1]
    def hidden(out):
        return out[0] if isinstance(out,tuple) else out
    def forward(x):
        logits=model(input_ids=x,use_cache=False,logits_to_keep=1).logits[0,-1]
        pair=logits[ids].float().cpu()
        if not torch.isfinite(pair).all():
            raise ArithmeticError('Logit non finiti')
        return (pair[1]-pair[0]).item()
    def capture(x,pos):
        cache={}
        def hook(i):
            def save(module,inputs,out):
                cache[i]=hidden(out)[0,pos,:].clone()
            return save
        handles=[layers[i].register_forward_hook(hook(i)) for i in selected]
        try:
            margin=forward(x)
        finally:
            for h in handles:h.remove()
        return margin,cache
    def patch(x,pos,i,vector):
        def replace(module,inputs,out):
            state=hidden(out).clone()
            state[0,pos,:]=vector
            return (state,)+out[1:] if isinstance(out,tuple) else state
        handle=layers[i].register_forward_hook(replace)
        try:
            return forward(x)
        finally:
            handle.remove()
    rows=[]
    tasks=list(cases())
    if args.quick: tasks=[tasks[i] for i in (0,11,20,31)]
    with torch.inference_mode():
        for number,case in enumerate(tasks,1):
            for question in ('color','shape'):
                texts,want=group(case,question)
                values=[inputs(t) for t in texts]
                x,pos=values[0]
                # All donors have the same neutral token. Positions can differ.
                assert len({int(a[0,b[1]].item()) for a,b in values})==1
                base,own=capture(x,pos)
                caches=[capture(*v)[1] for v in values[1:3]]
                explicit=forward(values[3][0])
                for i in selected:
                    for j,site in enumerate(('literal','neutral')):
                        margins=dict(base=base,explicit=explicit)
                        for name,cache in zip(('patch','control','self'),[*caches,own]):
                            margins[name]=patch(x,pos[j],i,cache[i][j])
                        rows.append(dict(case=case,question=question,layer=i+1,site=site,
                                         want=want,target=want^int(question=='color'),
                                         margins=margins,**{k:int(v>0) for k,v in margins.items()}))
            print(f'Scenario {number}/{len(tasks)}',flush=True)
    result=summary(rows)
    meta=dict(model=MODEL,revision=revision,torch=str(torch.__version__),transformers=transformers.__version__,
              device=device,dtype=str(dtype),architecture=platform.machine(),python=platform.python_version(),
              quick=args.quick,layers=len(layers),token_ids=ids)
    now=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    path=Path(f"ENGRAM-18D-{'quick' if args.quick else 'full'}-{now}.json")
    path.write_text(json.dumps(dict(metadata=meta,summary=result,rows=rows),indent=2,allow_nan=False))
    print(json.dumps(result,indent=2))
    print('Risultati in',path.resolve())


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--local',help='Directory contenente la copia del modello fissato')
    parser.add_argument('--cpu',action='store_true')
    parser.add_argument('--quick',action='store_true')
    parser.add_argument('--self-test',action='store_true')
    args=parser.parse_args()
    test()
    if not args.self_test:run(args)
