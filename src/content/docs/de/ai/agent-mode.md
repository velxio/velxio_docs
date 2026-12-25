---
title: "Auto: baut für dich"
description: Sag, was du willst, und der Assistent platziert die Bauteile, verdrahtet sie, schreibt den Code, führt ihn aus und korrigiert ihn, bis es funktioniert.
sidebar:
  order: 2
---

In **Auto** sagst du, was du willst, und der Assistent baut es auf deiner
Arbeitsfläche auf, während du zuschaust. Er platziert die Bauteile, verdrahtet sie, schreibt den Code,
kompiliert ihn, führt ihn aus und korrigiert die Schaltung oder den Code, bis es funktioniert:

![Das KI-Panel in Auto](../../../../assets/docs/ai/mode-auto.png)

Frag zum Beispiel nach:

- _„Baue eine Ampel mit 3 LEDs.“_
- _„Füge diesem Board ein OLED-Display hinzu und zeige einen Zähler darauf an.“_
- _„Meine Tastenabfragen prellen. Repariere den Sketch.“_
- _„Konvertiere dieses Projekt nach MicroPython.“_

Auto ist in den Tarifen Maker und Pro enthalten. Im Free-Tarif kannst du dieselbe
Anfrage Schritt für Schritt in [Plan](/docs/de/ai/plan-mode/) planen lassen.

## Du behältst die Kontrolle

- Alles landet in deinem normalen Projekt: Die Bauteile erscheinen auf der Arbeitsfläche
  und die Änderungen im Code-Editor. Schau dir an, was Auto getan hat, ändere es oder bitte
  um den nächsten Schritt.
- **Stop** (Stopp) beendet die Aufgabe sofort.
- **Undo this turn** (Diesen Zug rückgängig machen) setzt unter der letzten Antwort das Projekt auf den Stand
  vor dieser Antwort zurück.
- Wenn ein Build oder eine Ausführung fehlschlägt, liest der Assistent die Compiler-Ausgabe und
  den seriellen Monitor, genauso wie du es tun würdest, und versucht es erneut.

## Gut mit Auto arbeiten

- **Frag in kleinen Schritten**: „Füge einen DHT22 hinzu und gib die Temperatur aus“ liefert
  bessere Ergebnisse als eine Seite voller Anforderungen.
- **Für ein großes Projekt starte in Plan**: Lies die Schritte, ändere, was dir
  nicht gefällt, und drück **Build it** (Erstellen).
- **Lass es zu Ende laufen**: Eine Aufgabe kann viele Aktionen umfassen (platzieren, verdrahten, codieren,
  kompilieren, ausführen), und das Panel sagt dir, was es gerade tut.
- **Häng ein Bild an**, wenn du eine Schaltung nachbauen möchtest: Es kann mit
  einem Foto oder einem Schaltplan arbeiten.

## Frag nach einer 3D-Welt

Eine [World](/docs/de/worlds/overview/) ist deine Schaltung in einer 3D-Szene: Die Firmware bewegt,
was sich darin befindet, und die Sensoren messen es. Auto erstellt eine World nur, wenn du danach fragst.

- **Starte mit einer fertigen.** _„Ein Parkplatz mit einer Schranke, in 3D“_ bringt das
  Projekt und seine Szene mit. In [Alltagsprojekte](/docs/de/worlds/places/) findest du sie alle.
- **Oder mit deiner Schaltung.** _„Stell diese Schaltung in 3D auf einen Tisch“_ zeigt das echte
  Board, seine Bauteile und seine Leitungen und funktioniert sofort.
- **Dann eins nach dem anderen.** _„Häng eine Schranke an den Servo.“_ Schau es dir an, sag,
  was nicht stimmt, und mach weiter: _„Jetzt ein Auto, das der Sensor sieht.“_

Mehr dazu findest du unter [Velxio AI um eine Welt bitten](/docs/de/worlds/places/#ask-velxio-ai-for-one).

## Was es verbraucht

Auto nutzt **Credits**: Eine Anfrage verbraucht die aufsummierten Kosten ihrer Arbeit, einmal aufgerundet. Eine Frage verbraucht meist 1 bis 3, eine kleine Änderung 2 bis 6 und
ein großer Posten, etwa ein neuer Teil eines großen Spiels, 15 bis 40. Unter der letzten
Antwort siehst du, wie viele dafür verbraucht wurden, und unter dem Nachrichtenfeld, wie viele du heute schon
verbraucht hast. Wenn die Credits für den Tag aufgebraucht sind, funktioniert [Ask](/docs/de/ai/chat/) weiterhin. Siehe [Tarife](/docs/de/getting-started/plans/).
