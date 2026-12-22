---
title: "Auto: baut für Sie"
description: Sagen Sie, was Sie möchten, und der Assistent platziert die Bauteile, verdrahtet sie, schreibt den Code, führt ihn aus und korrigiert, bis es funktioniert.
sidebar:
  order: 2
---

In **Auto** sagen Sie, was Sie möchten, und der Assistent baut es auf Ihrer
Arbeitsfläche, während Sie zusehen. Er platziert die Bauteile, verdrahtet
sie, schreibt den Code, kompiliert ihn, führt ihn aus und korrigiert die
Schaltung oder den Code, bis es funktioniert:

![Das KI-Panel in Auto](../../../../assets/docs/ai/mode-auto.png)

Bitten Sie zum Beispiel um:

- _„Baue eine Ampel mit 3 LEDs.“_
- _„Füge diesem Board ein OLED-Display hinzu und zeige einen Zähler darauf an.“_
- _„Meine Tastenwerte prellen. Korrigiere den Sketch.“_
- _„Konvertiere dieses Projekt zu MicroPython.“_

Auto gehört zu den Tarifen Maker und Pro. Bei Free können Sie sich dieselbe
Bitte in [Plan](/docs/de/ai/plan-mode/) Schritt für Schritt planen lassen.

## Sie behalten die Kontrolle

- Alles landet in Ihrem normalen Projekt: Die Bauteile erscheinen auf der
  Arbeitsfläche und die Änderungen im Code-Editor. Sehen Sie sich an, was er
  getan hat, ändern Sie es oder bitten Sie um den nächsten Schritt.
- **Stoppen** beendet die Aufgabe sofort.
- **Diese Runde rückgängig machen**, unter der letzten Antwort, versetzt das
  Projekt in den Zustand vor dieser Antwort.
- Wenn ein Build oder ein Lauf fehlschlägt, liest der Assistent die
  Compiler-Ausgabe und den seriellen Monitor, so wie Sie es tun würden, und
  versucht es erneut.

## Gut mit Auto arbeiten

- **Bitten Sie um kleine Schritte**: „füge einen DHT22 hinzu und gib die
  Temperatur aus“ bringt bessere Ergebnisse als eine Seite Anforderungen.
- **Beginnen Sie bei einem großen Projekt in Plan**: Lesen Sie die Schritte,
  ändern Sie, was Ihnen nicht gefällt, und drücken Sie **Bauen**.
- **Lassen Sie ihn zu Ende arbeiten**: Eine Aufgabe kann aus vielen Aktionen
  bestehen (platzieren, verdrahten, Code schreiben, kompilieren, ausführen),
  und das Panel sagt Ihnen, was er gerade tut.
- **Hängen Sie ein Bild an**, wenn eine Schaltung nachgebaut werden soll: Er
  kann nach einem Foto oder einem Schaltplan arbeiten.

## Was es verbraucht

Auto verbraucht **Guthaben**: Eine Anfrage verbraucht, was ihre Arbeit kostet,
zusammengezählt und ein einziges Mal aufgerundet. Eine Frage braucht meist 1
bis 3, eine kleine Änderung 2 bis 6 und ein großes Stück, etwa ein neuer Teil
eines großen Spiels, 15 bis 40. Unter der letzten Antwort sehen Sie, wie viel
es war, und unter dem Nachrichtenfeld, wie viel Sie heute schon verbraucht
haben. Wenn das Guthaben des Tages aufgebraucht ist, funktioniert
[Fragen](/docs/de/ai/chat/) weiterhin. Siehe
[Tarife](/docs/de/getting-started/plans/).
