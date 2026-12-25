---
title: Kostenlose und kostenpflichtige Pläne
description: "Was Free, No AI, Maker und Pro enthalten, mit Preisen, AI-Guthaben, Kompilier- und Laufzeitlimits, den kostenpflichtigen Boards, Freigabe, Bibliotheken, Integrationen, CI-Minuten und Abrechnung."
sidebar:
  order: 8
---

Velxio ist kostenlos nutzbar, und der kostenlose Plan ist keine Demo. Der Schaltungseditor, der Code-Editor, jedes Bauteil im Komponentenkatalog bis auf eines, die Beispielgalerie, WiFi mit Internetzugang auf ESP32- und Pico-W-Boards sowie unbegrenzt viele öffentliche Projekte kosten nichts, und jedes Board kann in jedem Plan platziert, verdrahtet und gespeichert werden.

Kostenpflichtige Pläne gibt es für das, dessen Betrieb Geld kostet, und für das, was Menschen verlangen, die Velxio beruflich nutzen: die Boards STM32, Raspberry Pi und UNIHIKER M10 ohne Testlimit, einen AI-Assistenten, der in Maker und Pro baut und unterrichtet (jeder seiner Schritte ist ein Modellaufruf), nicht gelistete und private Projekte, Exporte, Integrationen und CI-Minuten.

Es gibt vier Pläne. **No AI** ist die Maker-Werkbank ohne jede AI-Funktion, für Menschen, die keine AI in ihren Werkzeugen wollen, und kostet weniger als Maker. Abgesehen davon bauen die Stufen aufeinander auf: **Pro enthält alles aus Maker, und Maker enthält alles aus Free.**

## Die vier Pläne

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Preis, monatliche Zahlung | $0 | $4 / Monat | $7 / Monat | $19 / Monat |
| Preis, jährliche Zahlung | $0 | $36 / Jahr | $69 / Jahr | $189 / Jahr |
| AI-Assistent | Fragen, Plan | Keiner | Auto, Plan, Fragen, Tutor | Auto, Plan, Fragen, Tutor |
| AI-Nachrichten pro Tag | 300, in Fragen und Plan | Keine | 300, in Fragen | 300, in Fragen |
| AI-Guthaben (Credits) pro Tag, für Auto, Plan und Tutor | Keines | Keines | 1.500 | 5.000 |
| AI-Guthaben pro Monat, höchstens | Keines | Keines | 15.000 | 60.000 |
| STM32, Raspberry Pi und UNIHIKER M10 | 3 Testsitzungen pro Familie | Ja | Ja | Ja |
| ESP32-Laufzeit | 1 Stunde pro Lauf auf zehn Boards | Kein Limit | Kein Limit | Kein Limit |
| Kompilierungen | 150 pro Tag | Unbegrenzt | Unbegrenzt | Unbegrenzt |
| Projektsichtbarkeit | Öffentlich | Öffentlich, nicht gelistet | Öffentlich, nicht gelistet | Öffentlich, nicht gelistet, privat |
| Speicher für hochgeladene Bibliotheken | Keine Uploads | 500 MB | 500 MB | 2 GB |
| CI-Minuten pro Monat | Keine | 200 | 200 | 2.000 |

Die jährliche Zahlung kostet weniger als zwölf Monatszahlungen: $36 statt $48 bei No AI, $69 statt $84 bei Maker und $189 statt $228 bei Pro. Die Bezahlung erfolgt per Karte (Stripe) oder PayPal, monatlich oder jährlich.

## Der AI-Assistent

Der Assistent hat vier Modi. Zwei davon funktionieren in Free.

| Modus | Was er tut | Pläne | Was er verbraucht |
| --- | --- | --- | --- |
| [**Auto**](/docs/de/ai/agent-mode/) | Verdrahtet die Schaltung, schreibt den Code, führt ihn aus und korrigiert, bis es funktioniert. | Maker und Pro | Guthaben |
| [**Plan**](/docs/de/ai/plan-mode/) | Sieht sich das Projekt an und schlägt die Schritte vor. Er ändert weder deine Schaltung noch deinen Code; **Bauen** übergibt den Plan an Auto. | Free, Maker und Pro | Guthaben in Maker und Pro, eine der Nachrichten des Tages in Free |
| [**Fragen**](/docs/de/ai/chat/) (Ask) | Antwortet und erklärt mit deinem Projekt vor Augen: "Warum leuchtet meine LED nicht?", "Was bedeutet dieser Compilerfehler?" Er ändert weder deine Schaltung noch deinen Code. | Free, Maker und Pro | Nachrichten, kein Guthaben |
| [**Tutor**](/docs/de/ai/tutor-mode/) | Begleitet dich, während du selbst baust: schlägt Übungen vor, prüft, was du gebaut hast, erklärt die Theorie. | Maker und Pro | Guthaben |

Der Plan No AI hat keinen Assistenten, Fragen eingeschlossen, und keine Codevorschläge im Editor.

### Wie Nachrichten gezählt werden

Fragen hat eigene **300 Nachrichten pro Tag**, in jedem Plan mit AI, und verbraucht kein Guthaben. In Free ist eine Bitte in Plan eine dieser 300. Gezählt wird deine Nachricht: Egal wie viele Dateien der Assistent öffnet und wie oft er den Serial Monitor liest, bevor er antwortet, es ist eine. Die Zählung beginnt um 00:00 UTC von vorn.

### Wie AI-Guthaben gezählt wird

Auto und Tutor verbrauchen Guthaben, Plan in Maker und Pro ebenso. Eine Anfrage verbraucht, was ihre Arbeit kostet: alles, was dabei getan wurde, zusammengezählt und ein einziges Mal aufgerundet.

| Was du verlangst | Guthaben, das es meist braucht |
| --- | --- |
| Eine Frage oder etwas, das sofort beantwortet ist | 1 bis 3 |
| Eine kleine Änderung, etwa ein Wert mehr auf dem Display | 2 bis 6 |
| Ein neues Bauteil mit Kabeln und Code oder ein kleines Projekt von null an | 3 bis 12 |
| Ein großes Stück, etwa ein neuer Teil eines großen Spiels | 15 bis 40 |

Die Hälfte aller Anfragen braucht höchstens 4 Guthaben, neun von zehn brauchen höchstens 15. Unter der letzten Antwort siehst du, wie viel sie gebraucht hat, und unter dem Nachrichtenfeld des Chats, wie viel du heute schon verbraucht hast.

- Was kostet, ist das, was der Assistent zum ersten Mal liest, und mehr noch das, was er schreibt. Was er im Chat schon gelesen hat, liest er bei jedem Schritt für fast nichts noch einmal. Eine lange Suche in einem großen Projekt braucht kaum mehr als die Dateien, die er öffnet.
- Falls du weißt, was Tokens sind: 1 Guthaben sind 30.000 zum ersten Mal gelesene Tokens, 7.500 geschriebene oder 1.500.000 noch einmal gelesene.
- Das Tageskontingent **wird um 00:00 UTC zurückgesetzt**. Ungenutztes Guthaben verfällt.
- Die Monatsobergrenze ist ein zweites Limit zusätzlich zum Tageslimit und wird über den Kalendermonat in UTC gezählt.
- Eine Aufgabe, die noch läuft, wenn du die Tageszahl erreichst, darf zu Ende laufen, bis zu 110 Guthaben darüber hinaus. Die nächste wartet auf den Reset, und die Monatsobergrenze wird nie gestreckt. Fragen funktioniert in der Zwischenzeit weiter.
- Ein Bild anzusehen, das du anhängst, oder ein Display auf der Zeichenfläche, verbraucht in keinem Modus Guthaben. Dafür gilt eine eigene Grenze: 200 Mal pro Tag in Maker und Pro, 20 Mal in Free.
- Inline-Codevorschläge im Editor (Maker und Pro) haben ihren eigenen Pool von 500 pro Tag und verbrauchen nie Guthaben.

Was du in jedem Modus tun kannst, steht im [Abschnitt zum AI-Assistenten](/docs/de/ai/overview/).

## Boards und Simulation

**Jedes Board im Katalog kann in jedem Plan platziert, verdrahtet und gespeichert werden**, und jedes Mikrocontroller-Board, STM32 eingeschlossen, läuft standardmäßig in deinem Browser: Der Simulator ist ein Programm im Tab. Die Raspberry-Pi-Boards und der UNIHIKER M10 haben außerdem eine Linux-Engine, die auf Velxios Servern läuft.

| Boards | Wo sie laufen | Free | Kostenpflichtige Pläne |
| --- | --- | --- | --- |
| ESP32 DevKit V1, ESP32 DevKit C V4, ESP32-CAM, Wemos Lolin32 Lite, ESP32-S3 DevKit, Arduino Nano ESP32, ESP32-C3 DevKit, ESP32-C3 SuperMini, XIAO ESP32-S3, XIAO ESP32-C3 | Dein Browser | Ja, 1 Stunde pro Lauf | Ja, kein Limit pro Lauf |
| Jedes andere Mikrocontroller-Board, etwa die Arduino-Boards (AVR), Raspberry Pi Pico und Pico W, die RP2350-Boards, micro:bit, M5Stack und die übrigen ESP32- und XIAO-Boards (ESP32-C6, C5 und P4 eingeschlossen) | Dein Browser | Ja, kein Zeitlimit | Ja |
| **STM32** (Blue Pill, Black Pill, Nucleo-64, F4 Discovery, schwarzes F407-Board, Maple Mini, Feather STM32F405, Olimex H405, Netduino) | Dein Browser | 3 Testsitzungen | Ja |
| **Raspberry Pi** (Zero, 1, 2, 3, 4, 5) | Dein Browser (Instant-Engine) oder Velxios Server (Linux-Engine) | 3 Testsitzungen | Ja |
| **UNIHIKER M10** | Dieselben zwei Engines wie beim Pi | 3 Testsitzungen | Ja |

Wenn die Stunde auf einem dieser zehn ESP32-Boards abläuft, stoppt die Simulation, und Run startet eine neue Stunde.

Die **kostenpflichtigen Boards**, also die, die ein kostenloses Konto nur in Testsitzungen ausführen kann, sind die STM32-Familie, die Raspberry-Pi-Familie und der UNIHIKER M10, und sie tragen ein **PRO-Badge** in der Komponentenauswahl. Jeder kann sie trotzdem **platzieren**, eine Schaltung darum verdrahten und das Projekt speichern; nur Run ist eingeschränkt. Partner-Boards wie der M5Stack Cardputer, der Pimoroni Badger 2350, die XIAO-Familie und der UNIHIKER K10 sind keine kostenpflichtigen Boards: Sie laufen auch in Free, die XIAO ESP32-S3 und ESP32-C3 mit der Stunde pro Lauf von oben.

### Die Testphase für kostenpflichtige Boards

Ein kostenloses Konto erhält **drei Sitzungen von 15 Minuten** für jede kostenpflichtige Familie: STM32, Raspberry Pi und UNIHIKER sind drei getrennte Budgets. Eine Sitzung beginnt, wenn du auf einem Board dieser Familie Run drückst, während keine Sitzung dieser Familie offen ist, und während ihrer 15 Minuten kannst du so oft stoppen und starten, wie du willst. Die Zählung gilt für die gesamte Lebensdauer des Kontos und wird nicht zurückgesetzt, und eine Sitzung wird verbraucht, egal welche Engine das Board ausführt: ein STM32 in deinem Browser oder ein Raspberry-Pi-Skript in der Instant-Engine verbraucht eine, genau wie ein Linux-Boot. Wenn die dritte Sitzung endet, kannst du Schaltung und Code weiterhin bearbeiten, aber Run verlangt einen Plan. Ohne Konto verlangt Run zuerst eine Anmeldung.

Es gibt keine Testphase für Auto und Tutor, die du selbst starten kannst. Ein Aktionscode, wenn du einen hast, wird unter **Have a code?** auf der [Preisseite](https://velxio.dev/pricing) eingelöst.

Was ein simulierter Raspberry Pi heute kann und was nicht (zwei Engines, ein Alpine-Gast statt Raspberry Pi OS, GPIO, I2C, SPI, 1-Wire, der Header-UART und Kamerastandbilder, und kein Analogeingang an einem GPIO, den ein echter Pi auch nicht hat), ist auf der [Raspberry-Pi-Seite](/docs/de/boards/raspberry-pi/) ausgeführt; lies sie, bevor du eine Testsitzung für ein Sensorprojekt verbrauchst.

### Limits in jedem Plan

Zwei Limits gelten für alle, kostenpflichtige Pläne eingeschlossen:

- Eines der zehn ESP32-Boards oben, ein STM32, ein Raspberry Pi oder ein UNIHIKER M10 stoppt nach **2 Stunden ohne Maus- oder Tastaturaktivität** im Tab. Drücke Run, um es wieder zu starten.
- Eine Raspberry-Pi- oder UNIHIKER-Sitzung in der **Linux-Engine** endet spätestens nach **2 Stunden**, unabhängig vom Plan. Run bootet eine neue.

### Kostenpflichtige Funktionen im Simulator

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| WiFi mit Internetzugang für ESP32- und Pico-W-Sketches, über die eingebauten Netzwerke | Ja | Ja | Ja | Ja |
| [Deine eigenen WiFi-Netzwerke](/docs/de/wifi-iot/esp32-wifi/#your-own-networks) (das Bauteil WiFi Access Point) | Nein | Ja | Ja | Ja |
| Internet aus einem Raspberry-Pi- oder UNIHIKER-M10-Skript (`requests` in der Instant-Engine, zu Seiten auf einer Allowlist) | Nein | Ja | Ja | Ja |
| Eigene Dateien auf eine simulierte microSD-Karte hochladen | Nein | Ja | Ja | Ja |
| [Eigene Chips](/docs/de/custom-chips/overview/) und programmierbare Sensoren, mit Live-Schiebereglern | Ja | Ja | Ja | Ja |
| Die AI einen eigenen Chip für dich schreiben lassen | Nein | Nein | Ja | Ja |
| [My Chips](/docs/de/custom-chips/my-chips/): Chips einmal speichern und in jedem Projekt wiederverwenden | Nein | Nein | Nein | Ja |

Der WiFi Access Point ist das einzige Bauteil im Katalog, das heute einen kostenpflichtigen Plan braucht; jedes andere Bauteil lässt sich in Free platzieren und simulieren. In Free werden die Datendateien des Projekts trotzdem automatisch auf die microSD-Karte kopiert; nur das Hochladen eigener Dateien braucht einen Plan.

## Projekte und Freigabe

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Öffentliche Projekte (in der Galerie gelistet) | Unbegrenzt | Unbegrenzt | Unbegrenzt | Unbegrenzt |
| Nicht gelistete Projekte (nur per Link, in der Galerie verborgen) | Nein | Ja | Ja | Ja |
| Private Projekte (nur du) | Nein | Nein | Nein | Ja |
| Einbetten ohne das Badge "Powered by Velxio" | Nein | Ja | Ja | Ja |
| Simulationsverlauf und Wiedergabe | Nein | Nein | Nein | Ja |

Wenn ein kostenpflichtiger Plan ausläuft, **wird nichts gelöscht**. Projekte, die bereits privat oder nicht gelistet sind, behalten diese Sichtbarkeit; du kannst ein Projekt nur nicht auf nicht gelistet oder privat stellen, bis du wieder abonnierst.

## Bibliotheken und Kompilieren

Kompilieren und das Installieren von Bibliotheken über den Library Manager funktionieren in jedem Plan. Was sich ändert, ist die Zahl der Builds pro Tag, ob du eigene Bibliotheken hochladen kannst und wie viel Platz sie bekommen:

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Library Manager + Kompilieren | Ja | Ja | Ja | Ja |
| Kompilierungen pro Tag | 150 | Unbegrenzt | Unbegrenzt | Unbegrenzt |
| Eigene Bibliothek als `.zip` hochladen | Nein | Ja | Ja | Ja |
| Speicher für hochgeladene Bibliotheken | Keine Uploads | 500 MB | 500 MB | 2 GB |
| Bevorzugte Kompilier-Warteschlange zu Stoßzeiten | Nein | Ja | Ja | Ja |

- **Ohne Konto** erhält ein Browser 3 Kompilierungen. Die vierte verlangt eine Anmeldung, und was du gerade gebaut hast, kommt zurück, sobald du angemeldet bist.
- **In Free** zählen die 150 Kompilierungen pro Tag ab 00:00 UTC. Ab 100 erscheint ein Hinweis, und bei 150 wird die nächste Kompilierung bis zum Reset abgelehnt. Ein Build aus dem Cache zählt nicht.
- **Die bevorzugte Warteschlange** stellt Pro-Builds zuerst, dann No-AI- und Maker-Builds, dann kostenlose. Sie ändert die Reihenfolge der Warteschlange, nie, ob ein Build läuft.
- **Der Bibliotheksspeicher** zählt nur die `.zip`-Bibliotheken, die du hochlädst. Eine über den Library Manager installierte Bibliothek stammt aus einem gemeinsamen Cache und zählt in keinem Plan. Ein Konto, das zu Free zurückkehrt, behält seine Uploads; solange sie zusammen mehr als die 100 MB des Free-Plans ausmachen, installiert der Library Manager nichts mehr, bis du einige davon löschst.

[Bibliotheken verwenden](/docs/de/programming/libraries/) zeigt, wie man Bibliotheken in einem Projekt installiert und festnagelt.

## Exporte und Integrationen

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Privates IoT-Gateway: die Webseite, die dein simuliertes Board ausliefert, von außerhalb des Editors öffnen | Nein | Ja | Ja | Ja |
| [Lokales Netzwerk-Gateway](/docs/de/wifi-iot/local-gateway/) (`velxiogw`): das Board erreicht dein LAN und `localhost` | Nein | Ja | Ja | Ja |
| BOM-Export (CSV, bereit für Mouser oder Digi-Key) | Nein | Nein | Nein | Ja |
| Schaltplan-Export (PNG) | Nein | Nein | Nein | Ja |
| [GitHub Sync](/docs/de/getting-started/github-sync/) | Nein | Nein | Nein | Ja |
| [Eigenen AI-Agenten verbinden](/docs/de/ai/connect-external-agent/) (Claude Code, Codex) über MCP | Nein | Nein | Nein | Ja |
| Direkter Support durch den Maintainer | Nein | Nein | Nein | Ja |

Velxio Desktop wird neuen Nutzern nicht mehr angeboten; bestehende Installationen funktionieren weiter.

## Velxio CI

[Velxio CI](/docs/de/ci/) führt deine kompilierte Firmware auf einem simulierten Board von einem Terminal oder einem CI-Job aus und lässt den Build fehlschlagen, wenn sich die Firmware falsch verhält. Es ist in jedem kostenpflichtigen Plan enthalten: **No AI, Maker und Pro**.

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| CI-Minuten pro Monat (simulierte Zeit) | Keine | 200 | 200 | 2.000 |
| Gleichzeitige CI-Jobs | Keine | 1 | 1 | 2 |
| Längstes Budget eines Laufs (simuliert) | Keine | 5 min | 5 min | 10 min |
| Längste Wanduhrzeit eines Laufs | Keine | 30 min | 30 min | 60 min |

Ein Job mehr, als der Plan gleichzeitig ausführt, wartet bis zu 10 Minuten auf einen Platz, statt fehlzuschlagen. Was ein Lauf kostet und wie lange er dauern darf: [Velxio CI](/docs/de/ci/#what-it-costs).

## Abrechnung

- **Zahlungsmethoden**: Karte über Stripe Checkout oder PayPal. Beide unterstützen monatliche und jährliche Abrechnung.
- **Jederzeit kündbar** über **Manage subscription** in deinem Benutzermenü, das das Abrechnungsportal des Zahlungsdienstleisters öffnet, der dich belastet. Eine Kündigung stoppt die nächste Verlängerung; du behältst den Zugang bis zum Ende des bereits bezahlten Zeitraums.
- **Upgrades**, auf einen höheren Plan oder vom monatlichen auf den jährlichen Abrechnungszeitraum desselben Plans, erfolgen über die [Preisseite](https://velxio.dev/pricing). Bei Karte wechselt das Abonnement sofort, und du zahlst die anteilige Differenz; bei PayPal startet der neue Plan als neues Abonnement, und das alte wird gekündigt, wobei der ungenutzte Teil der letzten Zahlung erstattet wird.
- **Herabstufen**, auf einen günstigeren Plan oder vom jährlichen auf den monatlichen Abrechnungszeitraum: kündigen und dann den anderen Plan abonnieren, sobald der bezahlte Zeitraum beendet ist.
- **Erstattungen**: innerhalb von 14 Tagen nach der letzten Belastung, ohne Rückfragen. E-Mail an davidmonterocrespo24@gmail.com.

Wenn ein kostenpflichtiger Plan endet, kehrt das Konto zu Free zurück: Nichts wird gelöscht, und die Boards STM32, Raspberry Pi und UNIHIKER fallen auf die Testsitzungen zurück, die dem Konto noch bleiben.

Schritt-für-Schritt-Anleitungen stehen unter [Abonnement und Abrechnung](/docs/de/account/subscription/).

## Klassenzimmer und Institutionen

[Velxio für das Klassenzimmer](https://velxio.dev/classroom/) gibt jedem Studenten in einem Kurs ein volles Pro-Konto unter einem Institutionsvertrag: $40 pro Student und Jahr, abzüglich 15 % Bildungsrabatt ($34), ab 5 Studenten, mit Mengenrabatten auf Anfrage ab 100 Plätzen.

## Selbst-Hosting

Der Editor und der Kern-Simulator sind Open Source unter der AGPLv3, und du kannst sie kostenlos selbst betreiben. Das selbst gehostete Image deckt die Boards Arduino, Raspberry Pi Pico und ESP32 (klassisch, S3 und C3) ab; die STM32-Boards und die Raspberry-Pi-Linux-Boards, der micro:bit, die ESP32-C6, C5 und P4, die meisten Partner-Boards und der AI-Assistent laufen nur auf velxio.dev. Die kostenpflichtigen Pläne finanzieren den gehosteten Dienst, seine Simulations-Engines und die AI-Anbieter dahinter.

Aktuelle Preise und die Bezahlung findest du auf der [Preisseite](https://velxio.dev/pricing).
