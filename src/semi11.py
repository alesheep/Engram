"""Codificatore sperimentale per UTF-8 o PCM mono signed 16 bit little-endian."""
from pathlib import Path
import csv,struct,zlib,sys,os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
HEADER=struct.Struct('<3scBBI')
def dtype(kind):return 'u1' if kind=='t' else '<i2'
def blocks(data,kind,n):
    x=np.frombuffer(data,dtype(kind))
    return np.pad(x,(0,(-len(x))%n)).reshape(-1,n)
def win(x,W,kind):
    # Testo: massimo di attivazioni one-hot coincidenti. Audio: 2w·x − ||w||².
    if not len(x):return np.array([],dtype='u1')
    b=W.astype(float)
    def score(a):
        if kind=='t':return (a[:,None,:]==W).sum(axis=2)
        return 2*a.astype(float)@b.T-(b*b).sum(axis=1)
    return np.concatenate([score(x[i:i+512]).argmax(axis=1) for i in range(0,len(x),512)]).astype('u1')
def train(data,kind,n):
    x=blocks(data,kind,n)
    r=np.random.default_rng(1160+n)
    if len(x)>12000:x=x[r.choice(len(x),12000,replace=False)]
    unique=np.unique(x,axis=0)
    W=unique[r.choice(len(unique),256,replace=False)]
    for _ in range(12):
        ids=win(x,W,kind)
        for k in range(256):
            group=x[ids==k]
            if not len(group):continue
            if kind=='t':W[k]=[np.bincount(a).argmax() for a in group.T]
            else:W[k]=np.rint(group.mean(axis=0))
    return W
def encode(data,kind,W,exact):
    n=W.shape[1];x=blocks(data,kind,n);ids=win(x,W,kind)
    payload=ids.tobytes()
    if exact:
        ref=W[ids]
        if kind=='t':
            mask=x!=ref
            payload+=np.packbits(mask).tobytes()+x[mask].tobytes()
        else:
            residual=(x.astype('i4')-ref).astype('<i2')
            payload+=residual.tobytes()
    return HEADER.pack(b'EG1',kind.encode(),n,int(exact),len(data))+zlib.compress(payload,9)
def decode(packet,W):
    magic,k,n,exact,size=HEADER.unpack_from(packet)
    kind=k.decode()
    if magic!=b'EG1' or W.shape!=(256,n) or kind not in ('a','t'):raise ValueError('Formato incompatibile')
    body=zlib.decompress(packet[HEADER.size:])
    width=n*(2 if kind=='a' else 1);count=(size+width-1)//width
    ids=np.frombuffer(body[:count],dtype='u1')
    out=W[ids].copy().reshape(-1)
    if exact:
        if kind=='t':
            end=count+(len(out)+7)//8
            mask=np.unpackbits(np.frombuffer(body[count:end],dtype='u1'))[:len(out)].astype(bool)
            out[mask]=np.frombuffer(body[end:],dtype='u1')
        else:out+=np.frombuffer(body[count:],dtype='<i2')
    return out.tobytes()[:size]
def audio(seed):
    # Sonda non musicale: sweep, rumore filtrato, impulsi e silenzio.
    r=np.random.default_rng(seed)
    t=np.arange(16000)/16000
    sweep=.65*np.sin(2*np.pi*(r.uniform(50,150)*t+r.uniform(1900,2800)*t*t))
    noise=np.convolve(r.normal(size=t.size),np.ones(8)/8,'same')*.55
    clicks=np.zeros_like(t);clicks[r.choice(len(t),80,replace=False)]=r.uniform(-.9,.9,80)
    return np.rint(32767*np.clip(np.r_[sweep,noise,clicks,np.zeros_like(t)],-1,1)).astype('<i2').tobytes()
def fit():
    out=Path('dati/semi11');out.mkdir(exist_ok=True)
    stats=[]
    for kind,widths in [('t',[2,4,8]),('a',[4,8,16])]:
        training=b'\n'.join(Path('docs/'+s+'.md').read_bytes() for s in ['08','09','09-protocollo','10-protocollo']) if kind=='t' else b''.join(audio(i) for i in range(4))
        test=Path('docs/10.md').read_bytes() if kind=='t' else audio(1100)
        for n in widths:
            W=train(training,kind,n)
            base=out/(kind+str(n))
            base.with_suffix('.bin').write_bytes(W.tobytes())
            W=np.fromfile(base.with_suffix('.bin'),dtype=dtype(kind)).reshape(256,n)
            lossy=encode(test,kind,W,False);exact=encode(test,kind,W,True)
            base.with_suffix('.eg').write_bytes(exact)
            rec=decode(lossy,W)
            assert decode(base.with_suffix('.eg').read_bytes(),W)==test
            for sample in [b'',test[:2],test[:30],test[:212]]:
                assert decode(encode(sample,kind,W,True),W)==sample
            x,y=[np.frombuffer(v,dtype=dtype(kind)).astype(float) for v in (test,rec)]
            quality=100*(x==y).mean() if kind=='t' else 10*np.log10(x@x/((x-y)@(x-y)))
            stats.append([kind,n,len(test),W.nbytes,len(lossy),round(quality,4),len(exact),len(exact)+W.nbytes,len(zlib.compress(test,9)),int(test==decode(exact,W))])
            print(stats[-1])
    with open('dati/11-semi.csv','w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows([['input','blocco','originale','modello','solo_semi','byte_pct_o_snr_db','esatto','primo_invio','zlib','identico']]+stats)
if __name__=='__main__':
    if len(sys.argv)==1:fit()
    else:
        _,op,model,source,dest=sys.argv
        kind=Path(model).stem[0]
        W=np.fromfile(model,dtype=dtype(kind)).reshape(256,-1)
        data=Path(source).read_bytes()
        if op not in ('encode','decode','approx'):raise ValueError('Usare encode, decode o approx')
        raw=decode(data,W) if op=='decode' else encode(data,kind,W,op=='encode')
        with open(dest,'xb') as f:f.write(raw)
