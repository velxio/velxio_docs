---
title: Motoren und Sensoren
description: Was eine World aus der Schaltung liest, was sie zurück in die Sensoren schreibt und Firmware, die mit jedem Treiber einen Roboter steuert.
sidebar:
  order: 3
---

Die World führt deinen Code nie aus und greift nie direkt auf einen Pin zu. Sie
liest, was die Schaltung ansteuert, und schreibt, was die Sensoren messen
würden, sodass die Firmware derselbe Code ist, der auf dem echten Roboter
läuft.

## Was die World liest

| Bauteil                                 | Wert, den die World erhält                                      |
| --------------------------------------- | ---------------------------------------------------------------- |
| Gleichstrommotor, Getriebemotor mit Encoder | `drive`, von -1 bis 1: das Tastverhältnis am Motor, Vorzeichen = Richtung |
| Servo                                   | `angle`, 0 bis 180 Grad                                         |
| LED                                     | `on` (true, wenn sie leuchtet) und `brightness`, 0 bis 1 (folgt PWM) |
| RGB-LED                                 | `red`, `green` und `blue`, jeweils 0 bis 1 (folgt PWM)          |
| Summer, Grove-Summer                    | `on` (true, solange er tönt) und `frequency`, die Tonhöhe in Hz |
| Relais                                  | `on` (true, solange seine Spule angezogen ist)                  |
| Schrittmotor                            | `turns` der Welle seit Programmstart, im Uhrzeigersinn positiv  |
| Joystick, Schiebeschalter               | wo die Person ihn hält: `x` und `y` von -1 bis 1, `value` 0 oder 1 |
| LCD 16x2 und 20x4, OLED, TFT, E-Paper   | das Bild auf dem Bildschirm, um es auf ein Modell oder ein Schild zu setzen |

Der Antriebswert eines Motors wird über das gelesen, was ihn ansteuert: ein
L293D, ein Transistor oder MOSFET, der integrierte Treiber eines Boards (die
Romeo-Boards) oder ein Pin direkt zum Motor. Eine Roboterseite folgt dem
durchschnittlichen Antriebswert ihrer Motoren, mit etwas Trägheit (etwa 80 ms)
und einer kleinen Totzone, wie bei einem echten Getriebe.

Eine LED, ein Summer oder ein Bildschirm bewegt nichts, aber eine World, die
du selbst schreibst, kann es anzeigen: eine Ampel an einer Kreuzung, eine
Sirene über einer Tür, die Anzahl freier Plätze am Eingang eines Parkhauses.
Die [Orte](/docs/de/worlds/places/) der Galerie machen alle drei.

## Was die World schreibt

| Bauteil                                | Werte                                                      | Wie die Firmware sie liest                                    |
| -------------------------------------- | ---------------------------------------------------------- | ------------------------------------------------------------- |
| DFRobot Gravity Linienfolger (SEN0017) | Reflexionswert 0 bis 1, `black`                            | `digitalRead(pin) == LOW` über dem schwarzen Klebeband        |
| DFRobot URM09, Trig-Modus (SEN0388)    | Entfernung, 2 bis 500 cm                                   | ein Pin: 10 us Trigger, dann `pulseIn(pin, HIGH) / 58.0`      |
| DFRobot URM37 V5.0, PWM-Modus          | Entfernung, 2 bis 500 cm                                   | COMP/TRIG low ziehen, dann `pulseIn(ECHO, LOW) / 50`          |
| HC-SR04                                | Entfernung, 2 bis 400 cm                                   | TRIG 10 us high, dann `pulseIn(ECHO, HIGH) / 58.0`            |
| Grove Infrarot-Abstandssensor, 80 cm   | Entfernung, 10 bis 80 cm                                   | `analogRead`: weiter entfernt ist weniger Volt                 |
| PIR-Bewegungssensor (HC-SR501)         | jemand bewegt sich                                         | `digitalRead`: HIGH für 3 Sekunden nach der letzten Bewegung  |
| Lichtsensor-Modul (LDR)                | Licht in Lux, 0 bis 1000                                   | `analogRead` an AO: mehr Licht ist weniger Volt                |
| DHT22, Grove DHT11                     | Temperatur in Celsius, Luftfeuchtigkeit in %               | die DHT-Bibliothek, einmal alle 2 Sekunden                    |
| DS18B20                                | Temperatur in Celsius, -55 bis 125                         | die DallasTemperature-Bibliothek                              |
| NTC-Temperatursensor                   | Temperatur in Celsius, -40 bis 125                         | `analogRead`: wärmer ist weniger Volt                         |
| Bodenfeuchte (Grove, DFRobot)          | Feuchte in %, 0 trocken bis 100 in Wasser                  | `analogRead`: feuchter ist mehr Volt beim Grove, weniger beim DFRobot |
| Gassensor (MQ-2, normal und Grove)     | Gaspegel 0 bis 1023, oder ppm beim Grove                   | `analogRead`: mehr Gas ist mehr Volt                          |
| Flammensensor                          | Intensität, 0 keine Flamme bis 1023 Flamme direkt davor    | `analogRead` an AOUT: eine Flamme ist weniger Volt             |
| Grove-Wassersensor                     | wie viel davon nass ist, in %                              | `analogRead`: nasser ist weniger Volt                         |
| RFID-Leser RC522                       | eine Karte darauf oder nicht, und welche von vier          | die MFRC522-Bibliothek                                        |
| Grove 125-kHz-RFID-Leser               | die Nummer einer vorbeikommenden Karte                     | der serielle Port des Lesers                                  |
| MPU6050                                | Beschleunigung in g, Rotation in Grad pro Sekunde          | I2C, wie beim echten Chip                                     |

Auf einem Roboter schauen Abstandssensoren von der Stoßstange aus gerade nach
vorn, mit einem schmalen Kegel von etwa 12 Grad zu jeder Seite, und
Liniensensoren tasten die Matte (oder die Rampe) direkt unter sich ab. In
einer eigenen World entscheidest du, was jeder einzelne misst.

Eine World kann auch die **Drucktasten** der Schaltung und die Tasten einer
**Membrantastatur** drücken: Das Programm liest sie, als hättest du sie auf
der Zeichenfläche angeklickt.

## Einen Roboter fahren: die Firmware-Seite

Das Vorzeichen des Antriebswerts bestimmt die Richtung. Wenn eine Seite in der
World rückwärts läuft, korrigiere entweder die Firmware oder setze ein Häkchen
bei **Reverse** (Umkehren) für diese Seite im
[Szeneneditor](/docs/de/worlds/scene-editor/).

### L293D (jedes Board)

Kanal 1: EN1 (PWM) mit IN1 und IN2, Ausgänge OUT1 und OUT2. Kanal 2: EN2 mit
IN3 und IN4. IN1 HIGH und IN2 LOW ist ein positiver Antriebswert, und das
Tastverhältnis an EN1 bestimmt die Geschwindigkeit.

```cpp
// Arduino Uno: left motor on channel 1, right motor on channel 2
const int EN_L = 5, IN1 = 4, IN2 = 7;
const int EN_R = 6, IN3 = 8, IN4 = 12;

void side(int en, int a, int b, int speed) {   // speed -255..255
  digitalWrite(a, speed >= 0 ? HIGH : LOW);
  digitalWrite(b, speed >= 0 ? LOW : HIGH);
  analogWrite(en, min(abs(speed), 255));
}

void drive(int left, int right) {
  side(EN_L, IN1, IN2, left);
  side(EN_R, IN3, IN4, right);
}
```

### DFRobot Romeo BLE und Romeo BLE mini

M1: Richtung D4, PWM D5. M2: Richtung D7, PWM D6. Schließe jeden Motor an die
Klemmen M1+/M1- oder M2+/M2- des Boards an.

```cpp
void side(int dirPin, int pwmPin, int speed) {
  digitalWrite(dirPin, speed >= 0 ? HIGH : LOW);
  analogWrite(pwmPin, min(abs(speed), 255));
}
void drive(int left, int right) { side(4, 5, left); side(7, 6, right); }   // M1 left, M2 right
```

DFRobots DFMobile-Bibliothek (in den Devastator-Beispielen verwendet) zieht den
Richtungspin für Vorwärts mit `Robot.Direction(LOW, HIGH)` auf LOW, daher
braucht ein Roboter damit **Reverse** auf beiden Seiten.

### DFRobot Romeo ESP32-S3

Vier DRV8876-Treiber im PH/EN-Modus. M1 EN 12 / PH 13, M2 14 / 21, M3 9 / 10,
M4 47 / 11. PH HIGH ist vorwärts.

```cpp
const int EN[4] = { 12, 14, 9, 47 }, PH[4] = { 13, 21, 10, 11 };
void motor(int i, int speed) {
  digitalWrite(PH[i], speed >= 0 ? HIGH : LOW);
  analogWrite(EN[i], min(abs(speed), 255));
}
void drive(int left, int right) { motor(0, left); motor(2, left); motor(1, right); motor(3, right); }
```

### Transistor oder MOSFET

Nur eine Richtung: Das Tastverhältnis am Gate-Pin ist der Antriebswert.

## Verhaltensweisen

Ein Linienfolger mit drei Sensoren:

```cpp
bool L = digitalRead(LINE_L) == LOW, C = digitalRead(LINE_C) == LOW, R = digitalRead(LINE_R) == LOW;
if (C && !L && !R) drive(150, 150);        // on the line
else if (L)        drive(40, 170);         // tape on the left: turn left
else if (R)        drive(170, 40);         // tape on the right: turn right
else               drive(-80, 80);         // lost: spin and look for it
```

Ein Hindernisvermeider fährt vorwärts und bleibt unter 20 bis 35 cm stehen,
setzt zurück und dreht sich zur Seite mit mehr Platz (ein Sonar auf einem
Servo kann zuerst bei 0 und 180 Grad schauen). Lies das Sonar alle 50 bis
100 ms und blockiere in `loop()` nie lange.

Bei vollem Antrieb erreicht ein 2WD-Roboter 0,55 m/s, ein 4WD 0,61 m/s und der
Kettenroboter 0,36 m/s. Für einen Linienfolger auf 22 mm Klebeband hält 120
bis 170 von 255 ihn auf der Linie.
