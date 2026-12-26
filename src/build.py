from pathlib import Path
import json
old=Path('archivio/07.html').read_text()
panel=Path('src/pannello.html').read_text().replace('/*ENGINE*/',Path('src/rete.js').read_text()).replace('/*DATA*/',json.dumps(Path('dati/08.csv').read_text()))
Path('Engram.html').write_text(old.replace('Semiotica 07','Stato continuo 08',1).replace('>07</span>','>08</span>',1).replace('>SEMIOTICA<','>STATO CONTINUO<',1).replace('</header>','</header>'+panel,1))
