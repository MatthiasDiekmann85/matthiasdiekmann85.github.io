# Data-Science-Portfolio

Quellcode der Portfolio-Site von Matthias Diekmann. Die Site buendelt fuenf
abgeschlossene Data-Science-Projekte und wird ueber GitHub Pages unter
<https://matthiasdiekmann85.github.io> ausgeliefert.

## Grundsatz

**Die README-Datei eines Projektrepositories ist die inhaltliche Quelle der
Wahrheit.** Die Projektseiten dieser Site werden daraus erzeugt und niemals
parallel gepflegt. Kennzahlen werden hier weder berechnet noch neu formuliert;
sie stammen aus dem jeweils dokumentierten Projektlauf.

## Projekte

| Projekt | Repository |
|---|---|
| Fahrzeugklassifikation aus Silhouettenmerkmalen | [vehicle-silhouette-classification](https://github.com/MatthiasDiekmann85/vehicle-silhouette-classification) |
| Katastrophenmeldungen in Tweets erkennen | [disaster-tweet-classification](https://github.com/MatthiasDiekmann85/disaster-tweet-classification) |
| Preisbildung im Fahrzeugmarkt | [car-msrp-analysis](https://github.com/MatthiasDiekmann85/car-msrp-analysis) |
| Transfer Learning auf CIFAR-10 | [cifar10-transfer-learning](https://github.com/MatthiasDiekmann85/cifar10-transfer-learning) |
| Kundensegmentierung fuer ein Bonusprogramm | [traveltide-customer-segmentation](https://github.com/MatthiasDiekmann85/traveltide-customer-segmentation) |

## Aufbau

```text
.
├── assets/
│   ├── favicon/            Favicon-Satz aus dem Brand-Kit
│   ├── logos/              Logovarianten aus dem Brand-Kit
│   ├── projekte/           beim Erzeugen uebernommene Ergebnisgrafiken
│   ├── tokens/tokens.css   gepinnte Designtokens, nicht bearbeiten
│   ├── site.css            Seitenstile, ausschliesslich semantische Tokens
│   └── site.js             Themenumschaltung
├── build/
│   ├── generate.py         Generator: READMEs zu Projektseiten
│   ├── projects.json       Projektregister mit Kachelkennzahl je Projekt
│   └── requirements.txt    Build-Abhaengigkeit
├── docs/
│   └── 11_design-system.md Tokenpin, Tokenverwendung, dokumentierte Abweichung
├── projekte/               erzeugte Projektseiten
├── index.html              erzeugte Einstiegsseite
└── .nojekyll
```

## Neu erzeugen

Der Generator liest die READMEs aus den Projektordnern neben diesem Repository.
Die Pfade stehen je Projekt als `source` in `build/projects.json`.

```powershell
python -m pip install -r build/requirements.txt
python build/generate.py
```

Das Skript uebernimmt dabei die in den READMEs referenzierten Ergebnisgrafiken,
schreibt repository-relative Verweise auf GitHub um und erzeugt `index.html`
sowie die Seiten unter `projekte/`. Erzeugte Dateien werden mit eingecheckt,
damit GitHub Pages ohne Buildschritt ausliefern kann.

## Designsystem

Verbindliche Quelle ist das Corporate Design von MD Decision Systems. Tokens und
Assets sind gepinnte Kopien; Pin, Tokenverwendung und die eine dokumentierte
Abweichung stehen in [docs/11_design-system.md](docs/11_design-system.md).

## Lizenz

Der Code dieser Site steht unter der MIT-Lizenz, siehe [LICENSE](LICENSE). Die
Logo- und Favicon-Dateien gehoeren zum Corporate Design von MD Decision Systems
und sind davon ausgenommen.
