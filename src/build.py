from pathlib import Path
import json
old=Path('archivio/07.html').read_text()
panel=Path('src/pannello.html').read_text().replace('/*ENGINE*/',Path('src/rete.js').read_text()).replace('/*DATA*/',json.dumps(Path('dati/08.csv').read_text()))
Path('Engram.html').write_text(old.replace('Semiotica 07','Stato continuo 08',1).replace('>07</span>','>08</span>',1).replace('>SEMIOTICA<','>STATO CONTINUO<',1).replace('</header>','</header>'+panel,1))
page=Path('Engram.html')
data=[Path('dati/09-'+k+'.csv').read_text() for k in ('trasferimento','plasticita')]
p9=Path('src/pannello09.html').read_text().replace('/*CSV9*/',json.dumps(data))
page.write_text(page.read_text().replace('Stato continuo 08','Memoria plastica 09',1).replace('>08</span>','>09</span>',1).replace('>STATO CONTINUO<','>MEMORIA PLASTICA<',1).replace('</header>','</header>'+p9,1))
