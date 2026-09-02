# 11 · Designsystem-Bindung

Diese Site verwendet das Corporate Design von MD Decision Systems. Die
verbindliche Quelle ist ausschliesslich das Brand-Kit; die Dateien in diesem
Repository sind gepinnte Kopien und niemals die Quelle.

## Gepinnte Uebernahme

| Artefakt | Quelle im Brand-Kit | Ziel hier |
|---|---|---|
| Designtokens | `tokens/tokens.css` | `assets/tokens/tokens.css` |
| Logo hell | `assets/logos/md-ds-logo.svg` | `assets/logos/md-ds-logo.svg` |
| Logo dunkel | `assets/logos/md-ds-logo-dark.svg` | `assets/logos/md-ds-logo-dark.svg` |
| Signet | `assets/logos/md-ds-mark.svg` | `assets/logos/md-ds-mark.svg` |
| Favicon-Satz | `assets/favicon/` | `assets/favicon/` |

**Pin der Tokendatei:** SHA-256
`e21a49b1e9af9393f2ea9af1d4177b8ca66c9d0654eb0ad21b33c36cce02c1f2`
Uebernommen am 2026-09-03. Die Datei wird nicht bearbeitet. Aenderungen am
Designsystem entstehen im Brand-Kit und werden von dort erneut uebernommen.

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
| `--app-hero-bg` | `--surface-inverse` / dunkel `--surface-raised` | Einstiegsflaeche |
| `--app-hero-title` | `--text-on-inverse` / dunkel `--text-primary` | Einstiegsueberschrift |
| `--app-hero-text` | `--text-on-inverse` / dunkel `--text-secondary` | Einstiegsfliesstext |

## Dokumentierte Abweichung

**Einstiegsflaeche im dunklen Modus.** Die Rolle `--surface-inverse` kehrt sich
im dunklen Modus um und wuerde den Einstieg dort zu einer hellen Flaeche machen.
Fuer eine Marke, in der Navy die Flaeche traegt, waere das ein Bruch. Die Site
bindet den Einstieg deshalb an eigene Anwendungstokens, die im hellen Modus
`--surface-inverse` und im dunklen Modus `--surface-raised` waehlen. Beide Werte
stammen aus Ebene 2, es entsteht kein neuer Farbwert, und Flaeche und Textfarbe
werden immer gemeinsam gewechselt, sodass der Kontrast in beiden Modi erhalten
bleibt.

Umfang: nur `.hero`. Grund: Markencharakter im dunklen Modus.
Naechste Pruefung: bei der naechsten Uebernahme einer neuen Kit-Version.

## Barrierefreiheit

Geprueft wurde automatisiert gegen die Seitenstruktur: genau eine H1 je Seite,
lueckenlose Ueberschriftenhierarchie, Alternativtexte an allen Bildern,
Sprunglink zum Inhalt, aufloesende interne Verweise. Die Themenumschaltung ist
als Schaltflaeche mit `aria-pressed` und sprechendem `aria-label` umgesetzt.
Der Fokusring stammt aus den Tokens und ist nirgends unterdrueckt.

Offen: eine manuelle Tastatur- und Screenreaderpruefung sowie ein
automatisierter Scan mit axe oder Lighthouse im Browser.
