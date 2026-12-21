# Datenschutzrichtlinie

Wie MarsDawn, die Markdown-App für Mac, iPhone und iPad, mit deinen Daten umgeht.

Zuletzt aktualisiert am 2026-12-20

> **Standardmäßig erhebt die App MarsDawn keinerlei Daten über dich.** Es gibt kein Konto und keine Werbung. Optionale Nutzungsstatistiken bleiben deaktiviert, bis du *Teilen* wählst, und deine Dokumente und Einstellungen bleiben auf deinen Geräten.

## Die Website

Die App und diese Website sind zwei verschiedene Dinge. Die Analyse-Einstellungen der Website gelten nicht für die App, und die App erhebt standardmäßig nichts (optionale Nutzungsstatistiken in der App werden unten beschrieben). Ein Website-Besuch kann nur hier erfasst werden, auf marsdawn.southern-light.dev.

Diese Website verwendet **Google Analytics 4**, geladen über den **Google Tag Manager**. Für alle Besucher ist die Analyse zunächst abgelehnt: Der Einwilligungsmodus (Consent Mode) von Google sendet nur einen cookielosen Ping, ohne Analyse-Cookie und ohne dauerhafte Kennung, bis du im Banner *Akzeptieren* wählst. Wählst du *Ablehnen* oder triffst du gar keine Wahl, bleibt es dabei. Wählst du *Ablehnen*, nachdem du zuvor *Akzeptieren* gewählt hast, wird die Analyse sofort wieder abgeschaltet, und die unten genannten Cookies werden entfernt. Du kannst deine Wahl jederzeit über den Link „Cookie-Einstellungen“ in der Fußzeile jeder Seite ändern. Die Wahl selbst wird nur im lokalen Speicher deines Browsers abgelegt, nie in einem Cookie von uns. Teammitglieder können außerdem über einen URL-Parameter ein internes Flag im lokalen Speicher ihres Browsers ablegen, sodass diese Website den Google Tag Manager nicht lädt und keine Analyseanfragen sendet; reguläre Besucher haben dieses Flag nicht und sind davon nicht betroffen.

Sobald du zustimmst, setzt Google Analytics eigene Cookies (`_ga` und `_ga_<measurement id>`) und erfasst:

- **Seitenaufrufe und Referrer.** Welche Seite aufgerufen wurde, und die verweisende Adresse, wenn der Browser sie mitsendet.
- **Ungefährer Standort, Gerät und Browser.** Ein grober Standort, abgeleitet aus deiner IP-Adresse (höchstens auf Stadtebene), dein Gerätetyp, dein Betriebssystem und dein Browser. Nichts davon ist genau genug, um dich zu identifizieren.
- **Klicks nach außen und Scrolltiefe.** Die erweiterten Messfunktionen von Google Analytics erfassen Klicks, mit denen du die Website verlässt, etwa auf den Link zum Mac App Store, und wie weit du auf einer Seite nach unten scrollst.
- **IP-Adressen.** Google Analytics 4 protokolliert oder speichert keine IP-Adressen.
- **Was nicht erfasst wird.** Kein Konto, denn die Website hat keine. Kein Dokument und nichts, was du eingibst. Keine websiteübergreifende Werbung und kein Profil von dir. Anfragen der App nach Themadateien unter `/themes/` werden ausgelassen und nicht weitergegeben. Der Themensimulator und die Galerie unter `/themes/new/` und `/themes/gallery/` laufen vollständig in deinem Browser und senden ebenfalls keine Themendaten an Google Analytics.
- **Aufbewahrung.** Google bewahrt diese Daten 14 Monate lang auf und löscht sie dann.
- **Wo die Daten verarbeitet werden.** Google Tag Manager und Google Analytics werden von Google betrieben. Deine Daten können in den Vereinigten Staaten sowie in anderen Ländern verarbeitet werden, in denen Google tätig ist.
- **Der Hoster.** Cloudflare hostet die Website und sieht, wie jeder Hoster, deine IP-Adresse, während die Anfrage beantwortet wird. Dieses Protokoll gehört dem Hoster. Es ist nicht die oben beschriebene Analyse.

## Optionale Nutzungsstatistiken in der App

Standardmäßig erhebt die App MarsDawn keinerlei Nutzungsdaten. In Versionen, die optionale **Nutzungsstatistiken** anbieten (eingeführt in iOS 1.1.0 und Mac 1.2.4), bleibt die Erfassung deaktiviert, solange du im Zustimmungsdialog nicht *Teilen* wählst oder in den Einstellungen *Nutzungsstatistiken teilen* aktivierst. Wenn du *Nicht teilen* wählst, den Hinweis schließt oder ihn ignorierst, bleibt die Erfassung ausgeschaltet und keine Funktion wird beeinträchtigt.

Du kannst deine Wahl jederzeit in den Einstellungen ändern (*MarsDawn › Einstellungen … › Datenschutz* auf dem Mac oder die Taste „Einstellungen“ auf dem Startbildschirm auf iPhone und iPad). Wenn du *Nutzungsstatistiken teilen* deaktivierst, endet die Erfassung sofort, die Analyse-Kennung und Daten der App auf deinem Gerät werden zurückgesetzt und der lokale Leseverlauf für Zählungen erneut geöffneter Dateien wird gelöscht. Bereits gesendete Daten werden dadurch nicht gelöscht.

Wenn *Nutzungsstatistiken teilen* aktiviert ist, verwendet MarsDawn **Google Analytics for Firebase**, um Folgendes zu erfassen:

- **Funktionsnutzung und Dokumenttypen.** Übergeordnete Ereignisse wie das Öffnen oder Lesen eines Dokuments (anhand grober Bereiche für aktive Zeit und Scrolltiefe), die Nutzung von Gliederung, Suche oder Links, KI-Übergabeaktionen (Art der Aktion, gewählter KI-Assistent und Zeilenzahl als Bereich, nie der Text), Exportieren, Drucken, Teilen, Test- oder Kaufschritte sowie Fehler beim Öffnen, zusammen mit dem Dokumenttyp (`md`, `pdf`, `html`, `json`, `yaml`, `txt`, `image` oder `other`).
- **Auf deinem Gerät ermittelte Signale.** Wie ein Dokument geöffnet wurde (zum Beispiel aus dem Finder, der Seitenleiste oder der Befehlszeile); ob du es schon einmal geöffnet hattest und ob es sich seitdem geändert hat; wie lange die letzte Änderung zurückliegt, als Bereich; ob es nach der Ausgabe eines Agenten aussieht (es liegt in einem Ordner `.claude/plans`, wurde mit dem Befehl `marsdawn` geöffnet, wurde weniger als eine Minute zuvor geändert oder mit *Neu aus der Zwischenablage* erstellt); ob es sich geändert hat, während es geöffnet war, und ob du dir die Änderung danach angesehen hast; und bei Ausgaben eines Agenten ein Hinweis darauf, dass du sie durchgearbeitet hast (zum Beispiel hast du *Für KI kopieren* verwendet oder bist mithilfe der Gliederung oder der Suche darin umhergesprungen und hast weitergelesen), mit der seit dem Schreiben der Datei vergangenen Zeit als Bereich. Die Ereignisse eines Lesevorgangs teilen sich eine zufällige ID, die für diesen Lesevorgang erzeugt wird. Nichts davon enthält den Namen, den Pfad oder den Inhalt der Datei.
- **Eigene Ereignisse von Firebase.** Firebase erfasst möglicherweise auch selbst einige grundlegende Ereignisse, etwa das erste Öffnen, den Sitzungsbeginn sowie Updates der App oder des Betriebssystems.
- **App- und Gerätekontext.** Die App-Version, Plattform (`mac` oder `ios`), Gerätemodell und Betriebssystemversion.
- **Zufällige App-Kennung.** Eine zufällig erzeugte Firebase-App-Instanz-Kennung. Sie ist nicht mit deiner Identität oder deinem Apple Account verknüpft.
- **Ungefähre Region.** Eine grobe, aus deiner IP-Adresse abgeleitete Region. Die Funktion „Detaillierte Standort- und Gerätedatenerfassung“ ist in Google Analytics deaktiviert.
- **Kauf- und Lizenzstatus.** Dein allgemeiner Lizenzstatus (`trial`, `unlocked` oder `expired`) sowie Test-, Kauf- oder Wiederherstellungsereignisse. Zahlungsdaten verbleiben bei Apple.
- **Was nie erhoben wird.** MarsDawn erhebt niemals Dokumentinhalte, Dateinamen, Dateipfade, Text aus der Zwischenablage oder irgendetwas, das du eingibst. Die Daten werden nicht für Werbung genutzt, und es findet kein appübergreifendes Tracking statt.
- **Aufbewahrung und Verarbeitung.** Google bewahrt diese Daten 14 Monate lang auf und löscht sie dann. Google Analytics for Firebase wird von Google betrieben; Daten können in den Vereinigten Staaten und in anderen Ländern verarbeitet werden, in denen Google tätig ist.

**Leseverlauf auf deinem Gerät.** Solange *Nutzungsstatistiken teilen* aktiviert ist, führt MarsDawn Einträge zu bis zu 500 Dateien, die du öffnest, um erkennen zu können, ob du eine Datei erneut geöffnet hast oder ob sie sich geändert hat. Ein Eintrag besteht aus einem mit Salt versehenen SHA-256-Hash des Dateipfads sowie der Dateigröße, dem Änderungsdatum und dem Zeitpunkt, zu dem du die Datei zuletzt geöffnet hast. Gehasht wird nur der Pfad. MarsDawn sendet weder das Salt noch die Hashes, die Größen oder die genauen Zeitpunkte. Wie andere App-Einstellungen können diese Einträge in deinen Gerätebackups enthalten sein.

## Umfrage zum Launch

Vom 26. Oktober bis zum 8. November 2026 führte MarsDawn eine kurze Umfrage über Google Formulare durch. Ob du mitmachst, lag bei dir, und während der Umfrage erhob die App selbst nichts.

- **Was erhoben wird.** Deine Antworten und die E-Mail-Adresse, die du eingibst. Sonst nichts.
- **Die E-Mail-Adresse.** Sie wird verwendet, um den ersten 500 Teilnehmenden einen Code zu schicken. Wenn du das Kästchen für Update-Hinweise nicht anklickst, wird sie innerhalb von 30 Tagen nach dem Versand der Codes gelöscht. Wenn du es anklickst, wird sie nur aufbewahrt, um dir E-Mails zu neuen MarsDawn-Versionen zu schicken, jeweils mit Abmeldung per Klick, bis du dich abmeldest.
- **Die Antworten.** Nach Ende der Umfrage werden sie ohne die E-Mail-Adresse aufbewahrt und können anonymisiert und zusammengefasst in einer veröffentlichten Auswertung erscheinen.
- **Nie weitergegeben oder verkauft,** und nie für etwas anderes verwendet.
- **Wo sie gespeichert werden.** Google Formulare speichert die Antworten bei Google, nach der Datenschutzerklärung von Google.
- **Löschung.** Wenn du deine Antwort oder E-Mail-Adresse früher löschen lassen möchtest, schreibe an support@southern-light.dev.

## Was auf deinem Mac bleibt

- **Deine Dokumente.** MarsDawn liest und schreibt nur die Dateien und Ordner, die du öffnest, sicherst oder auswählst. Die App lädt sie nirgendwohin hoch.
- **Deine Einstellungen.** Erscheinungsbild, Vorschau-Thema, Fensterlayout und die Einstellung für Bilder werden in den eigenen Einstellungen der App auf deinem Mac gespeichert.
- **Ordnerzugriff, den du erlaubst.** Wenn du MarsDawn Bilder oder Seitendateien aus einem Ordner anzeigen lässt oder einen Notizordner auswählst, behält die App ein macOS-Lesezeichen, damit sie diesen Ordner wieder öffnen kann. Ein Ordner, den du in der Seitenleiste öffnest, bleibt für MarsDawn lesbar und beschreibbar, bis du ihn in den Einstellungen entfernst, nicht nur, solange sein Fenster offen ist. Du kannst Ordner jederzeit unter „MarsDawn“ › „Einstellungen“ entfernen.

## Wann MarsDawn das Internet nutzt

MarsDawn funktioniert vollständig offline. Es verbindet sich nur dann mit dem Internet, **wenn du dich dafür entscheidest**, und zwar für ein Dokument, das auf das Web verweist, für einen Link, den du in *URL öffnen …* einfügst, für die Themengalerie oder zum Senden von Nutzungsstatistiken, wenn du sie aktiviert hast. Für Dokumente gilt:

- **Markdown-Dokumente.** Bilder aus dem Web sind standardmäßig blockiert. Sie werden erst geladen, wenn du in der Vorschau auf *Bilder laden* klickst, *Darstellung › Webbilder laden* wählst oder in den Einstellungen *Bilder aus dem Web automatisch laden* aktivierst. Sie in den Ordner des Dokuments herunterzuladen ist ein eigener Befehl, der weiter unten beschrieben wird. Sonst wird nichts, worauf ein Markdown-Dokument verweist, aus dem Web geladen.
- **HTML-Dokumente.** Ein HTML-Dokument öffnet sich statisch: Sein Code läuft nicht, und nichts wird aus dem Web geladen. Enthält ein Dokument Code, der laufen könnte, kannst du für dieses Dokument *Darstellung › Dieses Dokument ausführen* wählen. Sein Code läuft dann, bis du ihn stoppst, das Dokument neu geladen wird oder du das Fenster schließt. Diese Wahl wird nie gespeichert, und sie ist keine Einstellung. Während der Code läuft, kann das Dokument Daten über das Netzwerk senden sowie Bilder, Stylesheets, Schriften und Medien in seinem Ordner und den darin enthaltenen Ordnern lesen. Der laufende Code kann auch Code umfassen, den das Dokument von https-Websites lädt. Dieser Code ist nicht in der Datei enthalten und kann sich jederzeit ändern. Diese Websites sehen die Anfrage, wie jede Website. Code von http-Adressen läuft nicht.

MarsDawn lädt Webinhalte nur über https. Eine einfache http-Adresse wird nie geladen, bei keiner Einstellung, und MarsDawn schreibt sie auch nicht in https um. In einem Markdown-Dokument zeigt die Vorschau an ihrer Stelle einen Platzhalter.

Wenn Webinhalte geladen werden, fordert dein Mac sie direkt bei den Servern an, die sie bereitstellen. Wie bei jeder Webanfrage sehen diese Server dadurch deine IP-Adresse und was angefordert wurde. Der Entwickler von MarsDawn erhält keine dieser Informationen.

Links, auf die du in der Vorschau klickst, öffnen sich in deinem Standard-Webbrowser, nach dessen eigenen Datenschutzpraktiken. Audio und Video spielen nie von selbst ab.

Wenn du *Bearbeiten › Webbilder in Dokumentordner herunterladen …* wählst (auf dem Mac, ab Version 1.2.4) und im Dialog, der die Hosts auflistet, auf *Herunterladen* klickst, lädt MarsDawn die in deinem Markdown-Dokument verlinkten https-Webbilder direkt von den Websites herunter, die sie bereitstellen, und zwar ohne Umweg über einen MarsDawn-Server. Jedes Bild wird unter der im Dokument angegebenen Adresse angefordert. Es folgt bis zu drei Weiterleitungen, und zwar nur zu https-Adressen; eine Weiterleitung kann zu einem Host führen, der nicht aufgelistet war. Dieser Befehl lädt nichts herunter, bis du auf *Herunterladen* klickst. MarsDawn fügt der Anfrage kein Konto, kein Cookie, kein gespeichertes Passwort, keine Kennung und keine anderen Dokumentdaten hinzu und meldet sich bei keiner Website an. Die Anfrage gibt die App als MarsDawn zu erkennen; wie bei jeder Webanfrage sehen die Server, die sie erreicht, deine IP-Adresse und was angefordert wurde. Heruntergeladene Bilder werden in einem Ordner `assets` neben dem Dokument gespeichert, und ihre Links im Dokument werden so geändert, dass sie auf diese Dateien verweisen.

Wenn du *Ablage › URL öffnen …* wählst (auf dem Mac, ab Version 1.2.5), einen öffentlichen https-Link einfügst und auf *Öffnen* klickst, lädt MarsDawn diese Markdown-Datei direkt von der Website herunter, die sie bereitstellt, und zwar ohne Umweg über einen MarsDawn-Server. Bei Datei- und Notizseiten auf GitHub, Gist, GitLab, Bitbucket und HackMD fordert MarsDawn stattdessen die Rohtext-Adresse des Dienstes an. Es folgt bis zu drei Weiterleitungen, und zwar nur zu https-Adressen. Bis du auf *Öffnen* klickst, wird nichts heruntergeladen, und MarsDawn speichert den Link nicht. MarsDawn fügt der Anfrage kein Konto, kein Cookie, kein gespeichertes Passwort, keine Kennung und keine Dokumentdaten hinzu und meldet sich bei keiner Website an. Die Anfrage gibt die App als MarsDawn zu erkennen; wie bei jeder Webanfrage sehen die Server, die sie erreicht, deine IP-Adresse und was angefordert wurde.


Wenn du *Einstellungen › Erscheinungsbild › Weitere Themes laden …* öffnest, *Nach Theme-Updates suchen* wählst oder ein Theme installierst oder aktualisierst, lädt MarsDawn die Theme-Liste, Vorschauen und Theme-Dateien von marsdawn.southern-light.dev herunter. Themes werden nur bei diesen Downloads automatisch aktualisiert, nie im Hintergrund. Die Anfrage enthält kein Konto, keine Kennung, kein Cookie und keine Dokumentdaten; wie bei jeder Webanfrage sieht unser Hoster Cloudflare deine IP-Adresse und welche Dateien angefordert wurden. *Theme melden…* sendet keine Anfrage aus der App: Der Befehl öffnet nur einen GitHub- oder E-Mail-Link in deinem Browser oder deiner Mail-App.

## Siri, Kurzbefehle und Spotlight

MarsDawn bietet Aktionen für Siri, die App „Kurzbefehle“ und Spotlight, etwa zum Erstellen eines Dokuments oder zum Hinzufügen einer Notiz. Wenn du sie verwendest, wird der Text, den du angibst, an MarsDawn auf deinem Mac übergeben und nur dort gesichert, wo die Aktion es angibt (ein neues Dokument oder die Datei `Inbox.md` in dem von dir gewählten Notizordner). Sprache, die du Siri diktierst, verarbeitet Apple gemäß der [Datenschutzrichtlinie von Apple](https://www.apple.com/legal/privacy/).

## Exportieren und Drucken

PDF-Export und Drucken finden auf deinem Mac statt. Das PDF wird dort gesichert, wo du es festlegst. Gedruckt wird über macOS auf dem Drucker, den du auswählst.

## Das Befehlszeilenprogramm marsdawn

Das optionale Befehlszeilenprogramm `marsdawn`, das separat vertrieben wird, läuft ebenfalls vollständig auf deinem Mac. Es liest die Markdown-Datei, die du angibst, und schreibt das PDF, das du anforderst. Bilder aus dem Web lädt es nur, wenn du `--allow-remote-images` übergibst.

## Kinder

Standardmäßig erhebt die App MarsDawn von niemandem Daten, auch nicht von Kindern. Selbst wenn optionale Nutzungsstatistiken aktiviert sind, erhebt die App kein Konto, keinen Namen und kein persönliches Profil, sondern erfasst nur die oben beschriebenen Nutzungsdaten. Ein auf der Website erfasster Besuch ist kein Konto und wird nicht verwendet, um jemanden zu identifizieren.

## Käufe

MarsDawn wird über den App Store verkauft, für Mac, iPhone und iPad. Apple wickelt den Kauf nach eigenen Bedingungen ab, und der Entwickler erhält nie deine Zahlungsdaten.

## Änderungen dieser Richtlinie

Falls MarsDawn jemals beginnt, Daten anders zu verarbeiten, wird diese Seite aktualisiert, bevor diese Version erscheint, und das Datum oben ändert sich.

## Kontakt

Fragen zum Datenschutz: [support@southern-light.dev](mailto:support@southern-light.dev)
