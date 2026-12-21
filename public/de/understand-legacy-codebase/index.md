# Alten Code geerbt? Erst die Karte, dann die Änderungen.

Du übernimmst ein altes Projekt, von jemand anderem oder von dir selbst vor Jahren? Bitte deinen Agenten nicht als Erstes, etwas zu reparieren. Bitte ihn zuerst um eine Tour durch den Code: Einstiegspunkte, wichtigste Module, einen Weg durch die Daten, Gefahrenstellen und alles, wobei er unsicher ist, in einer Markdown-Datei mit einem Mermaid-Flussdiagramm. Dann prüfe diese Tour am Code.

## Vor dem ersten Prompt

- Hat das Projekt eine `CLAUDE.md` oder `AGENTS.md`, öffne sie zuerst. Claude Code liest `CLAUDE.md` zu Beginn jeder Sitzung, und Codex liest `AGENTS.md`, bevor es mit der Arbeit anfängt. Eine alte Anweisung kann deinen Agenten also in eine Richtung schicken, mit der du nicht gerechnet hast.
- Liegt das Projekt in git, führe `git status` aus und notiere, was schon geändert ist.

## 1. Um eine Tour bitten, nicht um Änderungen

```
Ich übernehme dieses Projekt. Bearbeite, verschiebe oder lösche keine Datei und installiere nichts. Starte weder die App noch Tests oder Skripte, ohne mich vorher zu fragen. Die einzige Datei, die du schreibst, ist TOUR.md.

Lies den Code und schreibe TOUR.md mit diesen Abschnitten:

1. Was es macht: höchstens drei Zeilen.
2. Einstiegspunkte: jede Stelle, an der die Ausführung beginnt (Server, CLI-Befehle, Cronjobs, Queue-Worker), jeweils mit Fundstelle und Funktionsname.
3. Wichtigste Module: je eine Zeile: Pfad, wofür es da ist, wer es aufruft.
4. Ein Weg von Anfang bis Ende: Nimm den wichtigsten Einstiegspunkt und folge ihm Schritt für Schritt, von der Eingabe bis zum gespeicherten Ergebnis. Jeder Schritt nennt Fundstelle und Funktion.
5. Ein Mermaid-Flussdiagramm dieses Weges: ein Knoten pro Schritt, nummeriert wie in der Liste oben. Setze jede Beschriftung in gerade doppelte Anführungszeichen ("). Zeichne vermutete Verbindungen als gestrichelte Pfeile.
6. Gefahrenstellen: Code, der löscht, migriert, versendet oder bezahlt; gemeinsamer globaler Zustand; alles Wichtige ohne Tests.
7. Unsicher: jede Vermutung, jeder Aufruf, dem du nicht folgen konntest, und jeder Teil, den du nicht gelesen hast.

Schreibe jede Fundstelle als `Pfad:Zeile` in Backticks. Zitiere keine Zeile, die du nicht geöffnet hast. Markiere jede Aussage mit (gelesen), wenn du den Code geöffnet hast, mit (vermutet), wenn sie aus Namen, Kommentaren oder Dokumentation stammt, oder mit (unbekannt). Wo Kommentare oder die README dem Code widersprechen, sag es. Kopiere keine Schlüssel, Passwörter oder personenbezogenen Daten in die Datei.
```

Bei einem großen Projekt bitte immer nur um einen Ordner oder einen Weg. Eine kürzere Tour kannst du auch zu Ende prüfen.

## Was du zurückbekommen solltest

Ein erfundenes Shop-Backend:

````markdown
# Tour: shop-backend

## Was es macht

Nimmt Bestellungen aus dem Webshop an, belastet die Karte und mailt einen Beleg.

## Einstiegspunkte

- `server.js:12` `start()`: startet den HTTP-Server. (gelesen)
- `jobs/receipts.js:8` `run()`: mailt Belege für Bestellungen, die noch keinen haben. (gelesen)

## Wichtigste Module

| Pfad | Wofür es da ist | Aufgerufen von |
|---|---|---|
| `routes/orders.js` | Prüft die Anfrage und ruft dann den Checkout auf | `server.js` (gelesen) |
| `services/checkout.js` | Berechnet den Warenkorb, belastet die Karte, speichert die Bestellung | `routes/orders.js` (gelesen) |
| `db/orders.js` | Liest und schreibt die Bestelltabelle | Checkout, Beleg-Job (gelesen) |

## Ein Weg: eine Bestellung aufgeben

1. `routes/orders.js:21` `createOrder()` prüft den Inhalt der Anfrage. (gelesen)
2. `services/checkout.js:14` `priceCart()` rechnet die Summe aus. (gelesen)
3. `services/checkout.js:40` `charge()` ruft den Zahlungsanbieter auf. Eine abgelehnte Karte ergibt 402. (gelesen)
4. `db/orders.js:9` `insertOrder()` speichert die Bestellung. (gelesen)
5. `jobs/receipts.js:8` `run()` greift sie später auf und mailt den Beleg. (vermutet: Beide nutzen die Spalte `receipt_sent`, einen direkten Aufruf habe ich nicht gefunden)

## Flussdiagramm

```mermaid
flowchart TD
    S1["1. createOrder()<br/>routes/orders.js:21"] --> S2["2. priceCart()<br/>services/checkout.js:14"]
    S2 --> S3["3. charge()<br/>services/checkout.js:40"]
    S3 -->|"bezahlt"| S4["4. insertOrder()<br/>db/orders.js:9"]
    S3 -->|"abgelehnt"| E["402 zurückgeben"]
    S4 -.->|"vermutet"| S5["5. run()<br/>jobs/receipts.js:8"]
```

## Gefahrenstellen

- `services/checkout.js:40`: belastet die Karte, bevor die Bestellung gespeichert ist. Schlägt das Speichern fehl, ist das Geld abgebucht, aber es gibt keine Bestellung. (gelesen)
- `jobs/receipts.js:8`: schickt E-Mails an echte Kunden. (gelesen)
- Für `services/checkout.js` habe ich keine Tests gefunden. (gelesen)

## Unsicher

- Was `jobs/receipts.js` ausführt, und wie oft. Im Repository gibt es keine Crontab. (unbekannt)
- `admin/` habe ich nicht gelesen. (unbekannt)
````

![MarsDawn auf einem Mac mit geöffneter TOUR.md: links der Markdown-Quelltext, rechts das gezeichnete Flussdiagramm der Bestellung.](https://marsdawn.southern-light.dev/assets/screens/tour-en-2360.png)

Jeder Viewer, der Mermaid zeichnet, reicht aus. Auf dem Mac kann MarsDawn den Quelltext und das gezeichnete Flussdiagramm nebeneinander zeigen (⌘2), und wenn sich ein Diagramm nicht zeichnen lässt, zeigt die Vorschau [die Fehlermeldung von Mermaid](/de/mermaid-preview-mac/).

Ein möglicher Grund, warum ein Diagramm nicht gezeichnet wird, sind Klammern in einer Beschriftung ohne Anführungszeichen: `A[createOrder()]` schlägt fehl, `A["createOrder()"]` funktioniert. Für ein eigenes Flussdiagramm fang mit der [Flussdiagramm-Vorlage](/de/templates/flowchart/) an.

## 2. Am Code prüfen

1. Mit git: Führe `git status` noch einmal aus. Neu sein sollte nur `TOUR.md`.
2. Lies zuerst „Unsicher“. Dort ist die Karte noch leer.
3. Gib jede Zeile aus, die die Tour zitiert (vom Projektstamm aus, in einer Unix-Shell):

   ```sh
   grep -oE '`[^` ]+:[0-9]+`' TOUR.md | tr -d '`' | sort -u | while IFS=: read -r f n; do printf '%s:%s  %s\n' "$f" "$n" "$(sed -n "${n}p" "$f")"; done
   ```

   Eine fehlende Datei, eine leere Zeile oder eine Zeile, die nicht zur Aussage passt, bedeutet: Der Abschnitt ist ungeprüft. Lass ihn vom Agenten neu schreiben.
4. Geh den einen Weg im Quelltext der Reihe nach durch. Führt jeder Schritt wirklich zum nächsten? Fehlen Verzweigungen oder Fehlerrückgaben? Such nach weiteren Aufrufern: `grep -rn "priceCart" .`
5. Sieh dir das Flussdiagramm an. Bei jedem durchgezogenen Pfeil solltest du auf die Zeile zeigen können, die den nächsten Schritt auslöst. Geht das nicht, behandle ihn als Vermutung.
6. Hält dieser Weg der Prüfung stand, nimm den nächsten Einstiegspunkt. Findest du einen Fehler, lass den Agenten `TOUR.md` korrigieren, damit du am Ende die berichtigte Fassung behältst.

## 3. Vermutungen erkennen

„(gelesen)“ ist die Markierung des Agenten selbst, kein Beweis. Prüf also auch davon Stichproben. Schau genauer hin, wenn du Folgendes siehst:

- Eine zitierte Zeile, in der die genannte Funktion gar nicht vorkommt.
- Wörter wie „wahrscheinlich“, „vermutlich“, „typischerweise“ oder „sollte“.
- Eine Beschreibung, die nur den Namen wiederholt: „`UserManager` verwaltet Benutzer.“
- Eine runde Erklärung ohne Zeilennummer.
- Aufrufe, die über Ereignisnamen, Strings, Reflection oder Konfiguration laufen. Frag: „Welche Zeile macht diesen Aufruf?“

## Bevor du etwas änderst

Wenn die Tour zum Code passt, lass dir vor jeder Änderung einen Plan geben und [prüfe den Plan](/de/reviewing-agent-plans/), bevor er läuft.

## Weiter

- Wie du liest, was dein Agent schreibt: [Lesen, was dein Agent zurückgibt](/de/reading-agent-output/).
- Claude Code auf dem Mac: [Lass den Agenten öffnen, was er geschrieben hat](/de/claude-code-markdown-viewer/).

## Mehr

- [MarsDawn](https://marsdawn.southern-light.dev/de/index.md): Lies Markdown, JSON und YAML deines Agenten nativ auf dem Mac: Live-Vorschau, Mermaid, KaTeX, Übersicht, PDF-Export. Kostenlos testen, dann einmal 9,99 USD.
- [Funktionen](https://marsdawn.southern-light.dev/de/features/index.md): Nativer Mac-Editor für Markdown, JSON und YAML: Live-Vorschau, Mermaid, Formeln, Themes und saubere PDF- und Druckseiten für Besprechungen und Papierakten.
- [Deine Texte bleiben auf deinem Mac](https://marsdawn.southern-light.dev/de/yours/index.md): MarsDawn hat kein Konto, keine Synchronisierung und keine Cloud. Deine Markdown-Dokumente bleiben auf deinem Mac, in den Dateien und Ordnern, die du wählst.
- [Kostenlos testen, einmal bezahlen](https://marsdawn.southern-light.dev/de/pay-once/index.md): MarsDawn ist kostenlos zum Herunterladen. Teste alles 14 Tage lang und schalte es dann einmalig für 9,99 USD frei. Kein Abo, kein Konto.
- [Drucken und PDF](https://marsdawn.southern-light.dev/de/pdf/index.md): Sieh dir dein Markdown in der Vorschau an, drucke es dann oder sichere es als PDF, im Layout Dokument, Handbuch oder Handout, mit Diagrammen und farbigem Code.
- [Eine Mac-App](https://marsdawn.southern-light.dev/de/native/index.md): Ein Markdown-Editor, der eine echte Mac-App ist: native Fenster und Tabs, automatisches Sichern, Versionsverlauf, Übersicht im Finder und ein Texteditor, der sich wie ein Mac verhält.
- [Was MarsDawn nicht kann](https://marsdawn.southern-light.dev/de/limits/index.md): Keine Synchronisierung, kein Bearbeiten auf iPhone oder iPad, keine Plug-ins, keine Konten. Themen, aber kein eigenes CSS. Vor dem Kauf gut zu wissen.
- [Support](https://marsdawn.southern-light.dev/de/support/index.md): Hilfe zu MarsDawn, dem Markdown-Editor für macOS.
- [Datenschutzrichtlinie](https://marsdawn.southern-light.dev/de/privacy/index.md): MarsDawn erhebt standardmäßig keine Daten. Optionale Nutzungsstatistiken bleiben deaktiviert, bis du zustimmst, und deine Dokumente und Einstellungen bleiben auf deinen Geräten.
- [So öffnest du .md-Dateien auf dem Mac](https://marsdawn.southern-light.dev/de/view-markdown-on-mac/index.md): So öffnest du eine .md-Datei auf dem Mac: Doppelklick, Standard-App, Übersicht im Finder. Von einem KI-Agenten geschriebene .md liest du gerendert in MarsDawn.
- [Mermaid-Vorschau auf dem Mac](https://marsdawn.southern-light.dev/de/mermaid-preview-mac/index.md): Mermaid-Diagramme auf dem Mac neben deinem Markdown: Live-Vorschau, Übersicht und PDF-Export. Ein fehlerhaftes Diagramm zeigt den Fehler und die Zeile.
- [Markdown-Formeln auf dem Mac](https://marsdawn.southern-light.dev/de/markdown-math-preview-mac/index.md): Schreib Formeln in Markdown mit $ und $$ und sieh sie auf dem Mac gezeichnet. Was geht, was aus \( \) wird, und ein Prompt für deinen Agenten.
- [Übersicht für Markdown](https://marsdawn.southern-light.dev/de/quicklook/index.md): Mit MarsDawn zeigt die Übersicht Markdown im Finder per Leertaste gerendert: Mermaid, KaTeX, hervorgehobener Code. Sie funktioniert auch nach dem Test weiter.
- [Für KI kopieren](https://marsdawn.southern-light.dev/de/copy-for-ai/index.md): Kopiere ausgewählten Text mit Dateipfad und Zeilennummern und füge ihn in Claude Code oder einen anderen Agenten ein. Das geht auf dem Mac, ohne IDE oder Plugin.
- [Von HackMD auf den Mac](https://marsdawn.southern-light.dev/de/from-hackmd/index.md): Lade deine HackMD-Notizen als .md herunter und lies sie in MarsDawn auf dem Mac. Alle Notizen herunterladen, ein GitHub-Repository nutzen und Bilder retten.
- [Markdown zu PDF](https://marsdawn.southern-light.dev/de/markdown-to-pdf/index.md): Wandle Markdown auf dem Mac mit dem kostenlosen Befehlszeilenwerkzeug marsdawn in ein PDF um. Mit Homebrew installieren, einen Befehl ausführen: Tabellen, Mathematik, Mermaid und Code.
- [MarsDawn im Vergleich: VS-Code-Vorschau, Obsidian, QLMarkdown, LynxOffice](https://marsdawn.southern-light.dev/de/vs/index.md): Für alle, die entscheiden, wie sie Markdown auf dem Mac lesen und prüfen, oft das, was ein Agent geschrieben hat. Jede Zelle unten stammt von den Seiten des Herstellers oder aus unserer eigenen Prüfung, alles am 16. Oktober 2026, außer der PDF-Zelle von MarsDawn, aktualisiert am 7. November 2026; Produkte ändern sich, also kann eine Zelle veralten. Der Preis von MarsDawn gilt ab dem 13. Januar 2027. Wenn du einen Fehler findest, schreib an die Adresse auf Support.
- [MacMD Viewer vs. MarsDawn](https://marsdawn.southern-light.dev/de/vs/macmd-viewer/index.md): MacMD Viewer ist ein Markdown-Viewer nur zum Lesen für 19,99 USD. MarsDawn bearbeitet und zeigt die Vorschau daneben: 14 Tage kostenlos, dann einmalig 9,99 USD.
- [Der beste Markdown-Viewer für den Mac (2026)](https://marsdawn.southern-light.dev/de/best-markdown-viewer-mac/index.md): Acht Markdown-Viewer für den Mac im Vergleich: Preis, Mermaid, Formeln, PDF, Live-Neuladen, Übersicht, nativ oder Electron, und für wen sich jeder eignet.
- [Befehlszeile](https://marsdawn.southern-light.dev/de/cli/index.md): Das kostenlose Befehlszeilenprogramm marsdawn für den Mac: Markdown aus einer Shell, einem Skript oder einem LLM-Agenten als PDF exportieren, mit JSON-Ausgabe. Installation mit Homebrew.
- [marsdawn für Agenten](https://marsdawn.southern-light.dev/de/cli/agents/index.md): Eine Referenz für KI-Agenten und Skripte, die marsdawn aufrufen, um Markdown in PDF umzuwandeln: Befehle, JSON-Ausgabe, Schemas, Exit-Codes und Voraussetzungen.
- [Agent-Skill](https://marsdawn.southern-light.dev/de/cli/skill/index.md): Eine Datei, die dein Coding-Agent lädt, um geschriebenes Markdown zur Prüfung in MarsDawn zu öffnen, marsdawn zu installieren, Markdown als PDF zu exportieren und das JSON-Ergebnis zu lesen.
- [MCP-Server](https://marsdawn.southern-light.dev/de/cli/mcp/index.md): marsdawn hat kein eigenes KI-Modell, daher ist egal, welcher Agent das Markdown geschrieben hat. Ruf es über die CLI, eine Skill-Datei oder den MCP-Server marsdawn-mcp auf: Alle drei führen denselben Export aus.
- [Review mit wenigen Tokens](https://marsdawn.southern-light.dev/de/token-efficient-review/index.md): Ein Mensch prüft die gerenderte Seite in MarsDawn, sie wird nie in den Kontext des Agenten zurückgelesen. Der Werkzeugaufruf selbst liefert ein kompaktes JSON-Ergebnis statt des gerenderten Inhalts, auch der Aufruf ist also günstig.
- [Markdown anderswo ansehen vs. MarsDawn](https://marsdawn.southern-light.dev/de/vs/markdown-preview-tools/index.md): Wie sich MarsDawn mit dem Lesen von Markdown in der eingebauten Vorschau von VS Code, einer Browsererweiterung oder der Dateivorschau von Claude Desktop vergleicht: was jeweils gerendert wird und was es braucht, eine Datei zu öffnen.
- [Themen](https://marsdawn.southern-light.dev/de/themes/index.md): Vier integrierte Vorschauthemen in Hell und Dunkel sowie eine kuratierte Galerie in den Einstellungen von MarsDawn für Mac. Die Übersicht nutzt das Thema.
- [Ein Thema erstellen](https://marsdawn.southern-light.dev/de/themes/new/index.md): Wähle Farben und ein paar Stiloptionen, sieh sie live auf einem Beispieldokument und reiche dein Thema als GitHub-Issue ein. Keine Installation, kein git.
- [Mit deinem Agenten ein Thema erstellen](https://marsdawn.southern-light.dev/de/themes/agents/index.md): MarsDawn-Themen-Referenz für KI-Agenten: jedes Feld der theme.json mit Typ und Bereich, Prüfen und Rendern per CLI, ein Übergabe-Link und die Einreichung.
- [Themen-Galerie](https://marsdawn.southern-light.dev/de/themes/gallery/index.md): Geprüfte Vorschauthemen für MarsDawn durchsuchen, nach Szenario filtern oder ein Problem melden. Eigenes Thema im Browser erstellen, ohne git.
- [Exportierte PDFs teilen](https://marsdawn.southern-light.dev/de/sharing-exported-pdfs/index.md): Exportiere das Markdown eines Agenten als PDF und gib es einer Kollegin, die kein Markdown liest und nichts installieren wird. Zum Öffnen braucht es keine Syntax, keine App und keinen Account.
- [Warum KI-Ergebnisse weiterhin einen menschlichen Leser brauchen](https://marsdawn.southern-light.dev/de/reviewing-ai-output/index.md): Von KI geschriebenes Markdown muss ein Mensch verstehen, nicht auf den ersten Blick glauben. MarsDawn stellt die gerenderte Seite neben den Quelltext und zeichnet Mermaid-Diagramme und KaTeX-Formeln, damit die Struktur auf einen Blick lesbar ist.
- [Lesen, was dein Agent zurückgibt](https://marsdawn.southern-light.dev/de/reading-agent-output/index.md): KI-Agenten geben ihre Arbeit als Markdown zurück: Pläne, Spezifikationen, Fortschrittsberichte. Was Leute, die Agenten bauen, über Checkpoints und Fehler sagen, warum diese Ausgabe schwer zu lesen ist, und eine Checkliste, um einen Plan in fünf Minuten zu prüfen.
- [Transparenz von Agenten](https://marsdawn.southern-light.dev/de/agent-transparency/index.md): Anthropics Leitfaden zum Bau von Agenten verlangt Transparenz: Zeig die Planungsschritte. Was er sagt, was nicht, und warum die Schritte meist als Markdown-Datei enden, die jemand lesen muss.
- [Den Plan eines Agenten prüfen](https://marsdawn.southern-light.dev/de/reviewing-agent-plans/index.md): Ein Weg in sechs Schritten, den Plan eines KI-Agenten zu prüfen, bevor er läuft, in etwa fünf Minuten und in jedem Editor, mit einem durchgespielten Beispiel.
- [Zu viele .md-Dateien vom KI-Agenten? Was du zuerst liest](https://marsdawn.southern-light.dev/de/too-many-markdown-files/index.md): Eine Lesereihenfolge für die .md-Dateien eines Agententags: was auf dich wartet, was Code oder Daten ändert, was sich für erledigt erklärt und was du überspringen kannst.
- [Entwurfsmuster für Agenten](https://marsdawn.southern-light.dev/de/agent-design-patterns/index.md): Reflexion, Werkzeugnutzung, Planung und Zusammenarbeit mehrerer Agenten, wie Andrew Ng sie beschrieben hat, und was jedes Muster dir typischerweise zum Lesen zurückgibt.
- [So testen wir](https://marsdawn.southern-light.dev/de/how-we-test/index.md): Ein Test bestand auf einem Mac und schlug auf einem anderen fehl. Das Produkt war in Ordnung; der Test las die Farben des Bildschirms. Wie wir Tests schichten, und vier Gewohnheiten zum Nachmachen.
- [Änderungsprotokoll](https://marsdawn.southern-light.dev/de/changelog/index.md): Was sich in jeder Version der MarsDawn-App und des kostenlosen Befehlszeilenprogramms marsdawn geändert hat.
- [Roadmap](https://marsdawn.southern-light.dev/de/roadmap/index.md): Woran wir bei MarsDawn für Mac, iPhone und iPad arbeiten und was als Nächstes kommt, nach Version. Ohne Termine; Ideen ohne Zeitplan sind markiert.
- [Lektürenotizen der Redaktion](https://marsdawn.southern-light.dev/de/reading-notes/index.md): Sechs kurze Notizen dazu, was die Leute, die KI-Agenten bauen, tatsächlich argumentieren — Anthropic, Chip Huyen, Lilian Weng, Harrison Chase, LangChain und Andrew Ng — und was das jeweils für die Person bedeutet, die lesen muss, was so ein Agent zurückgibt.
- [Lektürenotizen: Anthropic](https://marsdawn.southern-light.dev/de/reading-notes/anthropic-building-effective-agents/index.md): Anthropics Leitfaden vom Dezember 2024 für Leute, die Agenten bauen, trennt Workflows von Agenten und beschreibt fünf Workflow-Muster, darunter eines, bei dem ein zweiter LLM-Aufruf den ersten prüft. Was das für Dateien in deinem Ordner bedeutet.
- [Lektürenotizen: Chip Huyen](https://marsdawn.southern-light.dev/de/reading-notes/chip-huyen-agents/index.md): Chip Huyens Essay „Agents“ vom Januar 2025 teilt Aktionen von Agenten in read-only und write. Warum diese Aufteilung ein schneller Weg ist, in einem Plan die Zeile zu finden, die vor der Freigabe einen genaueren Blick verdient.
- [Lektürenotizen: Lilian Weng](https://marsdawn.southern-light.dev/de/reading-notes/lilian-weng-llm-agents/index.md): Lilian Wengs viel zitierte Umfrage von 2023 beschreibt einen LLM-Agenten als Gehirn plus Planung, Gedächtnis und Werkzeugnutzung. Was jeder Teil dir typischerweise zum Lesen hinterlässt, und die Grenze, die sie bei Plänen nennt, die sich Überraschungen nicht anpassen.
- [Lektürenotizen: Harrison Chase](https://marsdawn.southern-light.dev/de/reading-notes/harrison-chase-what-is-an-agent/index.md): Harrison Chases Definition eines Agenten von 2024 und sein Spektrum agentischen Verhaltens, und sein Plädoyer für Beobachtbarkeit, je weiter ein System darauf wandert — gelesen von der Seite der Person, die die Datei liest, die er zurückgibt.
- [Lektürenotizen: LangChain (Jess Ou)](https://marsdawn.southern-light.dev/de/reading-notes/langchain-what-is-an-agent/index.md): LangChains „What is an AI agent?“ von Jess Ou (2026) greift Harrison Chases Definition von 2024 auf und beschreibt eine Pipeline zur automatischen Bewertung von Agenten. Wo diese Pipeline noch einen Schritt an eine Person übergibt — und wo nicht.
- [Lektürenotizen: Andrew Ng](https://marsdawn.southern-light.dev/de/reading-notes/andrew-ng-design-patterns/index.md): Über fünf Briefe in The Batch ordnet Andrew Ng Reflexion, Werkzeugnutzung, Planung und Multi-Agenten-Zusammenarbeit danach, wie verlässlich und vorhersagbar er jedes findet — und was diese Rangfolge dazu nahelegt, wie genau man die Ausgabe jedes Musters prüfen sollte.
- [Vorlagen](https://marsdawn.southern-light.dev/de/templates/index.md): Markdown-Vorlagen für die Dokumente, die ein Agent schreibt und du liest: eine Spezifikation, ein Flussdiagramm und ein Protokoll, jeweils mit einem Prompt für deinen Agenten.
- [Spezifikationsvorlage](https://marsdawn.southern-light.dev/de/templates/spec/index.md): Eine Markdown-Vorlage für Spezifikationen mit Anforderungen, einem Mermaid-Ablaufdiagramm und Akzeptanzkriterien. Dein Agent füllt sie aus, du prüfst sie in MarsDawn.
- [Flussdiagramm-Vorlage](https://marsdawn.southern-light.dev/de/templates/flowchart/index.md): Eine Mermaid-Flussdiagramm-Vorlage in Markdown, darunter die Schritte ausgeschrieben. Auf dem Mac in der Vorschau ansehen und als PDF exportieren.
- [Protokollvorlage](https://marsdawn.southern-light.dev/de/templates/meeting-notes/index.md): Eine Markdown-Vorlage für Besprechungsprotokolle mit Entscheidungen und Aufgaben, jeweils mit einer verantwortlichen Person. Dein Agent schreibt es, du prüfst es in MarsDawn.
- [English](https://marsdawn.southern-light.dev/understand-legacy-codebase/index.md): Before your AI agent touches old code, have it write a tour in Markdown with a Mermaid flowchart. A prompt to copy, a sample, and how to check it.
- [繁體中文](https://marsdawn.southern-light.dev/zh-hant/understand-legacy-codebase/index.md): 讓 agent 改舊專案之前，先叫它寫一份 Markdown 導覽和 Mermaid 流程圖。附可直接複製的提示詞、範例導覽，以及怎麼抓出猜的和寫錯的地方。
- [简体中文](https://marsdawn.southern-light.dev/zh-hans/understand-legacy-codebase/index.md): 让代理改旧项目之前，先叫它写一份 Markdown 导览和 Mermaid 流程图。附可直接复制的提示词、范例导览，以及怎么抓出猜的和写错的地方。
- [日本語](https://marsdawn.southern-light.dev/ja/understand-legacy-codebase/index.md): AI エージェントに古いコードを触らせる前に、Mermaid フローチャートつきの案内書を Markdown で書かせる。コピーできるプロンプト、サンプル、確かめ方も。
- [Français](https://marsdawn.southern-light.dev/fr/understand-legacy-codebase/index.md): Avant que votre agent IA ne touche à l’ancien code, faites-lui écrire une visite guidée en Markdown avec un organigramme Mermaid. Prompt, exemple, vérification.
- [Español](https://marsdawn.southern-light.dev/es/understand-legacy-codebase/index.md): Antes de que tu agente de IA toque código antiguo, pídele un recorrido en Markdown con un diagrama de flujo Mermaid. Prompt, ejemplo y cómo comprobarlo.
- [한국어](https://marsdawn.southern-light.dev/ko/understand-legacy-codebase/index.md): 에이전트가 오래된 코드를 건드리기 전에, Mermaid 순서도를 담은 Markdown 안내서부터 쓰게 하세요. 복사해 쓰는 프롬프트, 예시, 확인하는 방법을 담았습니다.
