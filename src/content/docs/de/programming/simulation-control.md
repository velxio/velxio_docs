---
title: Die Simulation steuern
description: Ausführen, anhalten, zurücksetzen und mit einer laufenden Schaltung interagieren.
sidebar:
  order: 7
---

## Run / Stop / Reset

Die drei Transport-Schaltflächen in der Symbolleiste, neben der Sprachauswahl:

![Der Transport-Block: Kompilieren, Ausführen, Anhalten, Zurücksetzen](../../../../assets/docs/programming/transport.png)

- **Run** (Ausführen) — bei Bedarf kompilieren, die Firmware booten, die Welt starten.
- **Stop** (Anhalten) — die Simulation anhalten. Die Schaltung behält ihre Zeichnung, aber
  nichts wird mehr ausgeführt.
- **Reset** (Zurücksetzen) — die Firmware von Anfang an neu starten, ohne neu zu kompilieren.

Der Statuspunkt neben dem Namen der Platine im Dateibaum zeigt den Zustand an:
Idle, Compiled, Running.

## Interagieren während der Ausführung

Die Zeichenfläche ist während der Simulation aktiv:

- **Buttons und Schalter** reagieren auf Klicks.
- **Potentiometer, Encoder und Sensoren** bieten Bedienelemente, um ihre
  Werte zu ändern — die Temperatur eines DHT22, das Lichtniveau eines LDR — und die Firmware
  sieht die Änderung sofort.
- **Displays, LEDs und Motoren** geben ihren tatsächlich angesteuerten Zustand wieder.

Änderungen an Eigenschaften im [Bauteil-Inspektor](/docs/de/circuit-editor/part-inspector/)
werden ebenfalls live übernommen.

## Mehrere Platinen

Ein Projekt kann **mehr als eine Platine** enthalten, jede mit eigenem Code, eigenem
Serial-Tab und eigenem Run-Zustand — die Platinenauswahl in der Symbolleiste bestimmt, welche
der Code-Editor und die Transport-Schaltflächen ansprechen. Platinen können miteinander
über UART, I2C, SPI oder eine einfache Leitung kommunizieren, unabhängig von ihrer Art: siehe
[Platinen, die miteinander kommunizieren](/docs/de/circuit-editor/boards-together/).

## Die Analog-Engine

Digitale Pin-Aktivität und analoge Bauteile werden gemeinsam gelöst: Das gelbe
**SPICE badge** über der Schaltung zeigt die Größe des analogen Netzwerks und die Lösungszeit.
Wenn eine Schaltung ein Bauteil beschädigen würde (eine LED ohne Vorwiderstand,
im elektrischen Modus), markiert der Verifier dies vor dem Start des Laufs — korrigiere die
Verdrahtung oder den Wert und führe Run erneut aus.
