---
title: 3D-Welten
description: Platziere deine Schaltung in einer 3D- oder 2D-Szene. Die Firmware des Boards steuert den Roboter, und die Sensoren des Roboters lesen die Szene zurück.
sidebar:
  order: 1
---

Eine **World** versetzt deine Schaltung in eine Szene: einen Roboter auf einer Bahn, ein Gewächshaus, einen Parkplatz, eine Küche. Die Firmware läuft auf dem emulierten Board genau so, wie sie auf dem echten laufen würde. Was sie bewegt und beleuchtet, ist in der Szene zu sehen, und was in der Szene passiert, messen die Sensoren der Schaltung. Derselbe Code läuft dann auf der echten Hardware.

![Der Romeo ESP32-S3 Linienfolger in seiner World, neben der laufenden Schaltung](../../../../assets/docs/worlds/romeo-running.png)

## Die World öffnen

Jedes Projekt mit einem Board hat in der Kopfzeile des Canvas neben der Board-Auswahl eine **3D**-Schaltfläche:

![Die 3D-Schaltfläche neben der Board-Auswahl](../../../../assets/docs/worlds/3d-button.png)

Beim ersten Mal öffnet sie eine Einführung mit vier Einstiegsmöglichkeiten:

![Die Einführung in die 3D-World](../../../../assets/docs/worlds/intro.png)

- **Open a finished project** (fertiges Projekt öffnen): eine Schaltung, ihre Firmware und ihre World, bereit, **Run** (Ausführen) zu drücken. Die Projekte, deren Bauteile deinen am nächsten kommen, stehen zuerst. [Orte des Alltags](/docs/de/worlds/places/) sind die Projekte, die die meisten Leute bauen: ein Parkplatz mit Schranke, ein Gewächshaus, das sich selbst bewässert, ein Fußgängerüberweg, eine Küche mit Gasalarm. *Roboter und Maschinen* sind Roboter auf Rädern und Beinen, ein Arm, eine Hand und eine Drohne, darunter der [Romeo ESP32-S3 Linienfolger](/docs/de/worlds/example-romeo-line-follower/). Alle sind in [der Galerie](https://velxio.dev/examples?facet=3d), mit weiteren, die die Einführung nicht zeigt, etwa dem [Devastator-Panzer](/docs/de/worlds/example-devastator-tank/).
- **Create a world for this circuit** (eine World für diese Schaltung erstellen): Velxio baut aus dem, was auf deinem Canvas ist, eine Startszene. Motoren werden zu einem Roboter (zwei oder vier Räder), Liniensensoren bekommen eine Spur aus Klebeband darunter, ein Abstandssensor bekommt Hindernisse davor, und nur Servos werden zu einem Roboterarm auf einem kleinen Tisch. Ein Bildschirm ohne Motor oder Servo wird zu einem Handgerät. Eine Schaltung ohne Gleichstrommotor, Servo oder Bildschirm startet mit einer leeren Szene, und die Einführung sagt das auch.
- **Build with Velxio AI** (mit Velxio AI erstellen): öffnet den Assistenten neben deiner Schaltung, damit er die Szene baut. Wie du danach fragst, steht in [Velxio AI darum bitten](/docs/de/worlds/places/#ask-velxio-ai-for-one).
- **Copy AI prompt** (KI-Prompt kopieren): kopiert eine Kurzbeschreibung mit deinen Boards, Bauteilen, der Verdrahtung und der Firmware für ChatGPT, Claude oder Gemini, damit eine KI jede World schreiben kann, die du beschreibst. Siehe [Eigene World schreiben](/docs/de/worlds/write-your-own/).

Sobald das Projekt eine World hat, wechselt die 3D-Schaltfläche zwischen der World und deinem Code.

## **Run** drücken

Wenn die Simulation startet, zeigt der Editorbereich die World, und der Canvas bleibt daneben, sodass du die Motoren auf der Schaltung drehen sehen kannst, während der Roboter fährt. Die Schleife schließt sich etwa 125-mal pro Sekunde:

1. Die Firmware setzt Pins: eine Richtung und ein PWM-Tastverhältnis für jeden Motor, einen Impuls für jeden Servo, einen Pegel für eine LED, einen Ton für einen Buzzer.
2. Velxio liest den Antrieb jedes Motors (über den Treiber, den die Schaltung verwendet), den Winkel jedes Servos und ob jede LED leuchtet und jeder Buzzer ertönt, und sendet sie an die World.
3. Die World bewegt den Roboter und misst die Szene: das Klebeband unter jedem Liniensensor, das nächste Hindernis vor jedem Abstandssensor, die Beschleunigung und die Drehrate des Roboters für die IMU.
4. Velxio schreibt diese Messwerte in die Sensorbauteile, und die Firmware liest sie beim nächsten `digitalRead()`, `pulseIn()` oder bei der nächsten I2C-Übertragung.

Die World läuft auf der **simulierten Uhr** des Boards, nicht nach der Wanduhr. Wenn dein Computer die Simulation mit halber Geschwindigkeit ausführt, bewegt sich auch der Roboter mit halber Geschwindigkeit, und sie stimmt weiterhin mit dem `millis()` der Firmware überein.

## Die World-Leiste

| Steuerung          | Funktion                                                                                                   |
| ------------------ | ---------------------------------------------------------------------------------------------------------- |
| **World / HTML**   | Zeigt die Szene oder den dahinterliegenden Quelltext von `world.html`.                                     |
| **Guide**          | Eine kurze Erklärung der World, über der Szene.                                                            |
| **Copy AI prompt** | Kopiert die Kurzbeschreibung für einen externen KI-Chat (siehe [Eigene World schreiben](/docs/de/worlds/write-your-own/)). |
| **Reload**         | Startet die World aus ihrer Datei neu.                                                                     |
| **Full screen**    | Zeigt nur die World. Drücke Esc, um zurückzukehren.                                                         |

Worlds, die mit Velxios Szenen-Kit erstellt wurden, fügen eine eigene Werkzeugleiste in der Szene ein: **Edit**, **Add**, **3D / 2D**, **Camera** (Umlaufbahn, dem Roboter folgen, von oben) und **Reset** (die Roboter an ihren Startpunkt zurücksetzen). Siehe [Eine Szene bauen](/docs/de/worlds/scene-editor/).

## 3D oder 2D

Die 3D-Ansicht benötigt WebGL. Die **2D**-Draufsicht zeichnet dieselbe Szene und führt dieselbe Physik ohne Grafikkarte aus, sodass sie auf jedem Schulcomputer funktioniert und die Rückfalllösung ist, wenn 3D nicht verfügbar ist.

![Die Devastator-Arena in der 2D-Draufsicht](../../../../assets/docs/worlds/view-2d.png)

## Womit eine World arbeitet

- **Liest**: Gleichstrom- und Getriebemotoren (hinter einem L293D, einem Transistor oder MOSFET, einem integrierten Treiber des Boards oder direkt an einem Pin), Servos, Schrittmotoren, LEDs und RGB-LEDs, Buzzer, Relais, Joysticks und Schiebeschalter. Sie zeigt auch Bildschirminhalte: die 16x2- und 20x4-LCDs, OLEDs, TFTs und E-Paper.
- **Speist**: Abstandssensoren, Liniensensoren, Bewegung (PIR), Licht, Temperatur und Luftfeuchtigkeit, Bodenfeuchte, Wasser, Gas, Flamme, RFID-Karten und die MPU6050-IMU. Sie drückt außerdem Taster und die Tasten eines Keypads.

Alle anderen Bauteile (eine 7-Segment-Anzeige, ein Potentiometer, ein LED-Streifen) funktionieren auf dem Canvas weiter. Die vollständige Liste mit Firmware-Rezepten: [Motoren und Sensoren](/docs/de/worlds/motors-and-sensors/).

## Sie ist eine Datei und ein Ordner, wenn sie wächst

Eine World ist `world.html`, in der Dateigruppe des Boards neben dem Sketch. Eine World mit mehr als ein paar hundert Zeilen lässt sich leichter lesen und in Teilen ändern: Ihr JavaScript kann in einen Ordner `world/` neben der Seite gelegt werden, eine Sache pro Datei (siehe [Eigene World schreiben](/docs/de/worlds/write-your-own/#a-world-in-several-files)). Was eine Szene auf einem Tisch braucht, von den echten Bauteilen bis zum Panel, steht in einer Bibliothek, die jede World importieren kann: siehe [Eine Szene mit velxio/bench bauen](/docs/de/worlds/bench/).

Beide werden mit dem Projekt gespeichert, weitergegeben und exportiert und gelangen nie auf das Board: Sie werden nicht kompiliert, nicht in den Flash geschrieben und nicht auf die microSD-Karte kopiert. Lösche `world.html`, und das Projekt hat keine World.
