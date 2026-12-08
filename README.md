# Data-Science-Portfolio

Die Portfolio-Site von Matthias Diekmann stellt acht Data-Science-Projekte vor.
Die fertig erzeugte [Startseite](index.html) lässt sich lokal im Browser öffnen.
Die öffentliche Freischaltung über GitHub Pages erfolgt nach der gemeinsamen
Freigabe der Projekt-Repositories und der Site.

## Grundsatz

Fünf Projektseiten werden aus den READMEs der Projektrepositories erzeugt.
Für die drei Fallstudien in `build/fallstudien/` dienen der vorhandene Time-Series-Projektstand,
die FIFA-Arbeitsmappe und die gemeinsame Unicorn-Präsentation als Quellen.
Screenshot und Tableau-Vorschaubilder sind unveränderte Kopien aus den Projekten.

## Projekte

| Projekt | Repository oder Fallstudie |
|---|---|
| Fahrzeugklassifikation aus Silhouettenmerkmalen | [ds-vehicle-silhouette-classification](https://github.com/MatthiasDiekmann85/ds-vehicle-silhouette-classification) |
| Katastrophenmeldungen in Tweets erkennen | [ds-disaster-tweet-classification](https://github.com/MatthiasDiekmann85/ds-disaster-tweet-classification) |
| Preisbildung im Fahrzeugmarkt | [ds-car-msrp-analysis](https://github.com/MatthiasDiekmann85/ds-car-msrp-analysis) |
| Transfer Learning auf CIFAR-10 | [ds-cifar10-transfer-learning](https://github.com/MatthiasDiekmann85/ds-cifar10-transfer-learning) |
| Kundensegmentierung fuer ein Bonusprogramm | [ds-traveltide-customer-segmentation](https://github.com/MatthiasDiekmann85/ds-traveltide-customer-segmentation) |
| Tagesabsatz in Guayas | [Zeitreihenprognose](projekte/retail-demand-forecast.html) · [ds-retail-demand-forecast](https://github.com/MatthiasDiekmann85/ds-retail-demand-forecast) |
| Spielerprofile in FIFA 23 | [Tableau-Story](projekte/fifa-tableau.html) · [ds-fifa23-player-scouting](https://github.com/MatthiasDiekmann85/ds-fifa23-player-scouting) |
| Unicorn Store | [Profitanalyse der Gruppe](projekte/unicorn-sales-analysis.html) · [ds-unicorn-profit-analysis](https://github.com/MatthiasDiekmann85/ds-unicorn-profit-analysis) |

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
