---
title: 3D-Welten
description: Platziere deine Schaltung in einer 3D- oder 2D-Szene. Die Firmware des Boards steuert den Roboter, und die Sensoren des Roboters lesen die Szene zurück.
sidebar:
  order: 1
---

Eine **World** (Welt) versetzt deine Schaltung in eine Szene: einen Roboter auf einer Spur, ein Gewächshaus, einen Parkplatz, eine Küche. Die Firmware läuft auf dem emulierten Board genau so, wie sie auf dem echten laufen würde. Was sie bewegt und beleuchtet, ist in der Szene zu sehen, und was in der Szene geschieht, messen die Sensoren der Schaltung. Derselbe Code läuft anschließend auf der echten Hardware.

![Der Romeo ESP32-S3 Linienfolger in seiner World, neben der laufenden Schaltung](../../../../assets/docs/worlds/romeo-running.png)

## Die World öffnen

Jedes Projekt mit einem Board hat eine Schaltfläche **3D** in der Kopfzeile der Arbeitsfläche, neben der Board-Auswahl:

![Die 3D-Schaltfläche neben der Board-Auswahl](../../../../assets/docs/worlds/3d-button.png)

Beim ersten Mal öffnet sie eine Einführung mit vier Einstiegsmöglichkeiten:

![Die Einführung zur 3D-World](../../../../assets/docs/worlds/intro.png)

- **Open a finished project** (Ein fertiges Projekt öffnen): eine Schaltung, ihre Firmware und ihre World, bereit zum Drücken von **Run** (Ausführen). Die Projekte, deren Bauteile deinen am nächsten kommen, stehen zuerst. [Orte des Alltags](/docs/de/worlds/places/) sind die Projekte, die am häufigsten gebaut werden: ein Parkplatz mit Schranke, ein Gewächshaus, das sich selbst bewässert, eine Straßenkreuzung, eine Küche mit Gasalarm. *Roboter und Maschinen* sind Roboter auf Rädern und Beinen, ein Arm, eine Hand und eine Drohne, darunter der [Romeo ESP32-S3 Linienfolger](/docs/de/worlds/example-romeo-line-follower/). Alle sind in [der Galerie](https://velxio.dev/examples?facet=3d) zu finden, zusammen mit weiteren, die die Einführung nicht zeigt, etwa dem [Devastator-Panzer](/docs/de/worlds/example-devastator-tank/).
- **Create a world for this circuit** (Eine Welt für diese Schaltung erstellen): Velxio baut aus dem, was sich auf deiner Arbeitsfläche befindet, eine Ausgangsszene. Motoren werden zu einem Roboter (zwei oder vier Räder), Liniensensoren bekommen eine aufgeklebte Spur unter sich, ein Abstandssensor bekommt Hindernisse vor sich, und Servos allein werden zu einem Roboterarm auf einem kleinen Tisch. Ein Bildschirm ohne Motor oder Servo wird zu einem Handgerät. Eine Schaltung ohne Gleichstrommotor, Servo oder Bildschirm startet mit einer leeren Szene, und die Einführung sagt das auch.
- **Build with Velxio AI** (Mit Velxio AI erstellen): öffnet den Assistenten neben deiner Schaltung, damit er die Szene baut. Siehe [Auto](/docs/de/ai/agent-mode/).
- **Copy AI prompt** (KI-Prompt kopieren): kopiert eine Kurzbeschreibung mit deinen Boards, Bauteilen, Verdrahtungen und deiner Firmware für ChatGPT, Claude oder Gemini, damit eine KI jede World schreiben kann, die du beschreibst. Siehe [Eine eigene World schreiben](/docs/de/worlds/write-your-own/).

Wenn das Projekt eine World hat, wechselt die 3D-Schaltfläche zwischen der World und deinem Code.

## Run drücken

Wenn die Simulation startet, zeigt der Editorbereich die World und die Arbeitsfläche bleibt daneben, sodass du beobachten kannst, wie sich die Motoren in der Schaltung drehen, während der Roboter fährt. Die Schleife schließt sich etwa 125 Mal pro Sekunde:

1. Die Firmware setzt Pins: eine Richtung und einen PWM-Tastgrad für jeden Motor, einen Impuls für jeden Servo, einen Pegel für eine LED, einen Ton für einen Buzzer.
2. Velxio liest die Ansteuerung jedes Motors (egal, welchen Treiber die Schaltung verwendet), den Winkel jedes Servos und ob jede LED leuchtet und jeder Buzzer einen Ton erzeugt, und sendet diese Werte an die World.
3. Die World bewegt den Roboter und misst die Szene: das Klebeband unter jedem Liniensensor, das nächste Hindernis vor jedem Abstandssensor, die Beschleunigung und Drehrate des Roboters für eine IMU.
4. Velxio schreibt diese Messwerte in die Sensorbauteile, und die Firmware liest sie bei ihrer nächsten `digitalRead()`, `pulseIn()`- oder I2C-Übertragung.

Die World läuft auf dem **simulierten Takt** des Boards, nicht auf der Wanduhrzeit. Wenn dein Computer die Simulation mit halber Geschwindigkeit ausführt, bewegt sich der Roboter ebenfalls mit halber Geschwindigkeit, und es stimmt weiterhin mit `millis()` der Firmware überein.

## Die World-Leiste

| Steuerung          | Was sie bewirkt                                                                                           |
| ------------------ | --------------------------------------------------------------------------------------------------------- |
| **World / HTML**   | Zeigt die Szene oder den dahinterliegenden Quelltext `world.html`.                                        |
| **Guide**          | Eine kurze Erklärung der World, über der Szene eingeblendet.                                              |
| **Copy AI prompt** | Kopiert die Kurzbeschreibung für einen externen KI-Chat (siehe [Eine eigene World schreiben](/docs/de/worlds/write-your-own/)). |
| **Reload**         | Startet die World aus ihrer Datei neu.                                                                    |
| **Full screen**    | Zeigt nur die World. Mit Esc kehrst du zurück.                                                            |

Worlds, die mit Velxios Szenen-Baukasten erstellt wurden, fügen innerhalb der Szene eine eigene Symbolleiste hinzu: **Edit**, **Add**, **3D / 2D**, **Camera** (Orbit, dem Roboter folgen, von oben) und **Reset** (die Roboter an ihren Startpunkt zurückversetzen). Siehe [Eine Szene bauen](/docs/de/worlds/scene-editor/).

## 3D oder 2D

Die 3D-Ansicht benötigt WebGL. Die **2D**-Draufsicht zeichnet dieselbe Szene und führt dieselbe Physik ohne Grafikkarte aus, sodass sie auf jedem Schulcomputer funktioniert, und sie dient als Rückfalllösung, wenn 3D nicht verfügbar ist.

![Die Devastator-Arena in der 2D-Draufsicht](../../../../assets/docs/worlds/view-2d.png)

## Womit eine World arbeitet

- **Liest**: Gleichstrommotoren und Getriebemotoren (hinter einem L293D, einem Transistor oder MOSFET, einem integrierten Treiber des Boards oder direkt an einem Pin), Servos, Schrittmotoren, LEDs und RGB-LEDs, Buzzer, Relais, Joysticks und Schiebeschalter. Sie zeigt auch das Bild eines Bildschirms: die 16x2- und 20x4-LCDs, OLEDs, TFTs und E-Paper.
- **Speist**: Abstandssensoren, Linienverfolger, Bewegung (PIR), Licht, Temperatur und Luftfeuchtigkeit, Bodenfeuchte, Wasser, Gas, Flamme, RFID-Karten und die MPU6050-IMU. Sie drückt außerdem Drucktasten und die Tasten eines Tastenfelds.

Jedes andere Bauteil (eine 7-Segment-Anzeige, ein Potentiometer, ein LED-Streifen) funktioniert auf der Arbeitsfläche weiter. Die vollständige Liste mit Firmware-Rezepten: [Motoren und Sensoren](/docs/de/worlds/motors-and-sensors/).

## Es ist eine Datei, und ein Ordner, wenn es wächst

Eine World ist `world.html`, in der Dateigruppe des Boards neben dem Sketch. Eine World mit mehr als ein paar hundert Zeilen lässt sich leichter lesen und in Teilen ändern: Ihr JavaScript kann in einen Ordner `world/` neben der Seite ausgelagert werden, mit einer Sache pro Datei (siehe [Eine eigene World schreiben](/docs/de/worlds/write-your-own/#eine-welt-in-mehreren-dateien)).

Beide werden mit dem Projekt gespeichert, geteilt und exportiert und gelangen nie auf das Board: Sie werden nicht kompiliert, nicht in den Flash geschrieben und nicht auf die microSD-Karte kopiert. Lösche `world.html`, und das Projekt hat keine World.
