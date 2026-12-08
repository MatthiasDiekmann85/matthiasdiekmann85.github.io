Wie viele Einheiten von Artikel 115894 werden an einem Tag in Filiale 24 verkauft? Die Streamlit-Demo zeigt die täglichen Prognosen für eine Filiale in der ecuadorianischen Provinz Guayas vom 1. Januar bis zum 31. März 2014. Grundlage sind die historischen Verkäufe von Corporación Favorita.

## Wie gut trifft die Prognose den Tagesbedarf?

Für den gezeigten Artikel weicht die Prognose im Mittel um **5,53 Einheiten pro Tag** vom beobachteten Absatz ab. Über alle 90 Tage liegt die Summe der prognostizierten Verkäufe mit dem Faktor **1,0002** nahe an der tatsächlichen Summe. Über- und Unterschätzungen an einzelnen Tagen können sich dabei ausgleichen.

![Streamlit-Demo mit Tagesprognosen, Fehlermaßen und einer Tabelle für Filiale 24 und Artikel 115894](../assets/projekte/retail-demand-forecast/app_streamlit_final.png)

## Modellwahl und Geltungsbereich

Für die Modellwahl wurden die Verkäufe zeitlich aufgeteilt. Die abgestimmte XGBoost-Variante erreichte unter den verglichenen Kandidaten den niedrigsten mittleren absoluten Fehler auf den Validierungsdaten (**2,4451**). Beim quadratisch gewichteten Fehler RMSE lag die XGBoost-Basisvariante knapp vorn. Die Testdaten blieben bei der Modellwahl außen vor.

Der Validierungswert beschreibt den Modellvergleich. Die **5,53 Einheiten** beziehen sich speziell auf die in der App gezeigte Reihe. Für die Demo wurde eine Reihe mit vollständiger Abdeckung und günstigen Fehlerwerten ausgewählt. Wer die Prognose für weitere Artikel einsetzen möchte, braucht deren jeweilige Fehlerverteilung.

## Demo ausprobieren

Im Projektordner installiert `pip install -r requirements.txt` die Abhängigkeiten. Mit `streamlit run app/main.py` öffnet sich die Demo lokal. Die Tagesprognosen für Filiale 24 und Artikel 115894 bringt das Repository mit. Die [Anleitung im Projekt](https://github.com/MatthiasDiekmann85/ds-retail-demand-forecast#readme) beschreibt auch, welche sechs Dateien für eine Wiederholung der vollständigen Analyse unter `data/raw/` liegen müssen. [Originaldaten bei Kaggle](https://www.kaggle.com/competitions/favorita-grocery-sales-forecasting/data)
