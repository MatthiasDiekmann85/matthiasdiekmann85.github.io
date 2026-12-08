# 11 · Designsystem-Bindung

Diese Site verwendet das Corporate Design von MD Decision Systems. Die
verbindliche Quelle ist ausschliesslich das Brand-Kit; die Dateien in diesem
Repository sind gepinnte Kopien und niemals die Quelle.

## Gepinnte Uebernahme

| Artefakt | Quelle im Brand-Kit | Ziel hier |
|---|---|---|
| Designtokens | `tokens/tokens.css` | `assets/tokens/tokens.css` |

Das Bewerbungsportfolio verwendet den Namen Matthias Diekmann als Link zur Startseite.

**SHA-256 der übernommenen Tokendatei mit CRLF-Zeilenenden:**
`e21a49b1e9af9393f2ea9af1d4177b8ca66c9d0654eb0ad21b33c36cce02c1f2`
Uebernommen am 2026-09-03. Die Datei wird nicht bearbeitet. Aenderungen am
Designsystem entstehen im Brand-Kit und werden von dort erneut uebernommen.

Mit den im Repository gespeicherten LF-Zeilenenden lautet der SHA-256
`cb3b560cb876b4389d17cf006a76556c538418780c878ea38584d758955faeaf`.
Für die Versionskennung in CSS- und JavaScript-URLs vereinheitlicht der
Generator CRLF zu LF und verwendet die ersten zwölf Stellen des SHA-256.

## Tokenverwendung

Produktcode dieser Site liest ausschliesslich semantische Tokens der Ebene 2
sowie eigene Anwendungstokens der Ebene 4, die ihre Werte vollstaendig aus
Ebene 2 ableiten. Es gibt keine Hex-Literale, keine Tier-1-Primitive und keine
freien Pixelwerte in `assets/site.css`.

Die eigenen Anwendungstokens stehen gebuendelt am Kopf von `assets/site.css`:

| Token | Ableitung | Zweck |
|---|---|---|
| `--app-shell-max` | Layoutmass | maximale Inhaltsbreite |
| `--app-card-bg` | `--surface-raised` | Projektkacheln |
| `--app-line` | `--border-default` | Trennlinien |
| `--app-line-soft` | `--border-subtle` | feine Trennlinien |
| `--app-header-bg` | `--surface-default` | Kopfzeile |
| `--app-hero-bg` | `--surface-brand-subtle` | Dezent blau getönte Einstiegsfläche im gewählten Modus |
| `--app-hero-title` | `--text-primary` | Einstiegsüberschrift |
| `--app-hero-text` | `--text-secondary` | Einleitungstext |

Der Themenumschalter verwendet `--surface-raised` und die primäre Textfarbe.
Beim Überfahren mit dem Mauszeiger wechselt die Fläche zu `--surface-brand-subtle`.

## Barrierefreiheit

Geprueft wurde automatisiert gegen die Seitenstruktur: genau eine H1 je Seite,
lueckenlose Ueberschriftenhierarchie, Alternativtexte an allen Bildern,
Sprunglink zum Inhalt, aufloesende interne Verweise. Die Themenumschaltung ist
als Schaltflaeche mit `aria-pressed` und sprechendem `aria-label` umgesetzt.
Der Fokusring stammt aus den Tokens und ist nirgends unterdrueckt.

Offen: eine manuelle Tastatur- und Screenreaderpruefung sowie ein
automatisierter Scan mit axe oder Lighthouse im Browser.
