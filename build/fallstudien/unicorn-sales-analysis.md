Im Dezember 2018 machte der Unicorn Store trotz Weihnachtsgeschäft Verlust. In unserem Gruppenprojekt haben wir die Verkäufe mit SQL, Tabellenkalkulation und Tableau untersucht. Die Tableau-Story war zugleich unsere gemeinsame Präsentation.

[Interaktive Profitanalyse öffnen](https://public.tableau.com/views/Unicorn_17537098370850/Unicorn) · [Handout zur Analyse (PDF auf GitHub)](https://github.com/MatthiasDiekmann85/ds-unicorn-profit-analysis/blob/main/presentation/handout/Unicorn_Handout.pdf)

## Wo entstand der Verlust?

| Ausschnitt im Dezember 2018 | Gewinn in Geldeinheiten |
|---|---:|
| Gesamter Store | −7.339 |
| Segment Corporate | −8.021 |
| Positionen mit mehr als 40 % Rabatt | −16.151 |

Allein das Corporate-Segment verlor mehr als der Store insgesamt. Die übrigen Segmente glichen zusammen einen Teil dieses Verlusts aus. Der Blick auf die Rabatte grenzt die Untersuchung weiter ein: Wenige hochpreisige, stark rabattierte Positionen fielen besonders ins Gewicht. Segment und Rabattgruppe überschneiden sich, deshalb lassen sich die beiden Beträge nicht addieren.

## Welche Entscheidung folgt daraus?

In der Story sind wir vom Monatsverlust über Umsatz und Rabatte zu Segmenten und einzelnen Verkäufen gegangen. Unsere Empfehlung war, bei hohen Rabatten den erwarteten Gewinn pro Position sichtbar zu machen und verlustbringende Angebote vor der Freigabe zu prüfen. Damit erhält der Vertrieb einen konkreten Anlass, bei einem einzelnen Angebot einzugreifen.

[![Originalvorschau der gemeinsam präsentierten Tableau-Story zur Profitanalyse](../assets/projekte/unicorn-sales-analysis/tableau-story.png)](https://public.tableau.com/views/Unicorn_17537098370850/Unicorn)

[Gemeinsame Präsentation auf Tableau Public öffnen](https://public.tableau.com/views/Unicorn_17537098370850/Unicorn)

Die Beträge beziehen sich auf die in Tableau und der Tabellenkalkulation verwendete Fassung mit 9.994 Positionen. Der SQL-Export enthält 9.997 Zeilen. Die drei zusätzlichen Zeilen sind im vorhandenen Abgleich keinem konkreten Verkauf zugeordnet.

Die Datenbasis ist eine bearbeitete Fassung des [Tableau-Beispieldatensatzes Sample – Superstore](https://help.tableau.com/current/pro/desktop/en-gb/find_good_datasets.htm).
