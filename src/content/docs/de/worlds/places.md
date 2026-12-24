---
title: Orte des Alltags
description: Fertige Projekte mit einer Schaltung, ihrer Firmware und einer 3D-Szene, die von der Schaltung gesteuert wird. Öffne eines, drücke Run, und mache es zu deinem.
sidebar:
  order: 1.5
---

Das sind die Projekte, die am häufigsten gebaut werden, jedes einzelne fertig: die Schaltung, die Firmware und eine [World](/docs/de/worlds/overview/), in der sie funktioniert. Der Ultraschallsensor der Schaltung misst das Auto, das an der Schranke wartet, und die Schranke hebt sich, weil sich der Servo der Schaltung gedreht hat. Trenne ein Kabel auf der Leinwand, und es funktioniert auch in der Szene nicht mehr.

Öffne eines, drücke **Run** (Ausführen) und benutze die Schaltflächen der Szene. Speichere es, und schon ist es dein eigenes Projekt, das du nach Belieben ändern kannst.

## Straßen und Autos

### Parkplatz mit Schranke

![Ein Auto wartet an der Schranke des Parkplatzes unter dem Schild, das die freien Plätze zählt](../../../../assets/docs/worlds/place-parking.webp)

[Projekt öffnen](https://velxio.dev/example/uno-smart-parking-3d).
Arduino Uno, vier HC-SR04, ein Servo, ein LCD 16x2 mit I2C, zwei LEDs.

Ein HC-SR04 erkennt das Auto am Eingang, drei überwachen die Plätze. Die Schranke hebt sich nur, wenn ein Platz frei ist, und sie wartet, bis das Auto durch ist, bevor sie wieder herunterkommt. Das LCD zeigt an, wie viele Plätze noch frei sind.

- **In der Szene:** Schicke Autos, lasse ein parkendes Auto per Klick wegfahren oder starte eine Stoßzeit. **Sensors** (Sensoren) zeigt oder verdeckt, was jeder HC-SR04 sieht.
- **Zum Ändern:** die Entfernung, bei der ein Auto als wartend (`CAR_WAITING`) und als geparkt (`SPACE_TAKEN`) gilt.

### Ampel mit Fußgängerknopf

![Menschen überqueren den Zebrastreifen, während ein Auto an der roten Ampel wartet](../../../../assets/docs/worlds/place-crossing.webp)

[Projekt öffnen](https://velxio.dev/example/uno-traffic-light-crossing-3d).
Arduino Uno, fünf LEDs, ein Druckknopf, ein HC-SR04.

Drei LEDs sind die Ampel für die Autos und zwei die Ampel für die Fußgänger. Jemand drückt den Knopf, das Programm sucht einen Moment ohne Autos, hält sie an und lässt die Fußgänger durch, und das Grün blinkt, bevor es endet.

- **In der Szene:** Schicke Fußgänger und Autos oder jemanden in Eile, der nicht auf die Ampel achtet.
- **Zum Ändern:** alle Zeiten der Ampel stehen oben im Sketch (`WALK_TIME`, `YELLOW_TIME`, `LONGEST_WAIT`).

### Garagen-Parksensor

![Ein Auto fährt rückwärts in die Garage auf den Abstandssensor zu und die drei Lampen an der Wand](../../../../assets/docs/worlds/place-garage.webp)

[Projekt öffnen](https://velxio.dev/example/uno-garage-parking-sensor-3d).
Arduino Uno, ein HC-SR04, drei LEDs, ein Summer.

Der HC-SR04 an der Rückwand misst, wie weit das Auto entfernt ist. Das Licht wechselt von Grün zu Gelb zu Rot, und der Summer piept schneller, je näher das Auto kommt.

- **In der Szene:** Fahre das Auto mit den Pfeiltasten, mit den beiden Pedalen oder durch Ziehen hinein und halte auf der Linie. **Follow the light** (Dem Licht folgen) fährt für dich.
- **Zum Ändern:** `SLOW_DOWN` und `STOP`, die Entfernungen für Gelb und Rot und wie schnell der Summer piept.

### Straßenlaternen

![Drei Straßenlaternen leuchten am Abend, während jemand an den Häusern vorbeigeht](../../../../assets/docs/worlds/place-lamps.webp)

[Projekt öffnen](https://velxio.dev/example/uno-street-lamps-3d).
Arduino Uno, ein Lichtsensor, ein PIR-Sensor, drei LEDs.

Tagsüber sind die Laternen aus, nachts leuchtet eine, und alle drei, wenn jemand vorbeigeht. Es ist ein gutes erstes Projekt: Der Sketch ist kurz, und die World zeigt, warum es wichtig ist, denn im Dunkeln stolpern Menschen über die Kiste auf dem Gehweg.

- **In der Szene:** Bewege die Sonne von Mittag bis Nacht und schicke jemanden auf einen Spaziergang.
- **Zum Ändern:** `DARK` und `BRIGHT`. Der Sensor liefert eine höhere Zahl, wenn weniger Licht da ist.

## Haus und Hof

### Smartes Zimmer

![Ein Wohnzimmer mit seinen Lampen, dem Rollladen, dem Ventilator und dem Bildschirm an der Wand](../../../../assets/docs/worlds/place-room.webp)

[Projekt öffnen](https://velxio.dev/example/esp32-smart-room-3d).
ESP32, ein PIR-Sensor, ein Lichtsensor, ein DHT22, zwei LEDs, ein Servo, ein Ventilator hinter einem Transistor, ein OLED.

Die Lampen leuchten nur, wenn es dunkel ist und jemand da ist, und der Ventilator läuft nur, wenn es heiß ist und jemand da ist. Der Rollladen schließt, wenn die Sonne stark ist, auch in einem leeren Zimmer. Ein Messgerät vergleicht den Energieverbrauch mit einem Zimmer, in dem alles an bleibt.

- **In der Szene:** Lass jemanden hinein- und hinausgehen, bewege die Sonne, schalte die Heizung ein oder lass die Person schlafen: Ein PIR erkennt Bewegung, keine Menschen.
- **Zum Ändern:** `EMPTY_AFTER`, die Zeit ohne Bewegung, bis die Lampen ausgehen, und `DARK` und `NOT_DARK`, die beiden Grenzwerte des Lichts für die Lampen.

### Ventilator im Klassenzimmer

![Ein Klassenzimmer mit seinen Schülern, dem Ventilator an der Wand und dem Thermometer](../../../../assets/docs/worlds/place-fan.webp)

[Projekt öffnen](https://velxio.dev/example/uno-temperature-fan-3d).
Arduino Uno, ein DHT22, ein Potentiometer, ein Ventilator hinter einem MOSFET, ein LCD 16x2 mit I2C, eine LED.

Der Drehknopf stellt die gewünschte Temperatur ein. Je wärmer das Klassenzimmer ist, desto schneller dreht sich der Ventilator im Fenster, und nahe am Ziel ruht er.

- **In der Szene:** Beginne und beende den Unterricht, lass die Sonne herein oder ändere, wie warm es draußen ist. Ein Ventilator macht nicht kalt: An einem heißen Tag bringt er die Hitze herein.
- **Zum Ändern:** Drehe den Knopf auf der Leinwand oder ändere `START` und `FULL`, wie viele Grad zu warm den Ventilator starten und auf volle Geschwindigkeit bringen.

### Küche mit Gas- und Brandalarm

![Eine Küche mit der Gasflasche, dem Ventil, dem Herd, dem Ventilator und dem Alarm](../../../../assets/docs/worlds/place-kitchen.webp)

[Projekt öffnen](https://velxio.dev/example/uno-gas-fire-kitchen-3d).
Arduino Uno, ein Gassensor, ein Flammensensor, ein Servo, ein Ventilator hinter einem MOSFET, ein Summer, zwei LEDs.

Wenn Gas austritt, schließt der Servo das Ventil, der Ventilator reinigt die Luft und der Summer ertönt. Das Gas kommt erst zurück, wenn die Luft eine Weile sauber war.

- **In der Szene:** Lass Gas ohne Flamme austreten, zünde den Herd an oder setze ein Tuch in Brand und vergleiche, was die beiden Sensoren messen.
- **Zum Ändern:** `GAS_ALARM` und `FIRE_ALARM`, und sieh dir an, was passiert, wenn sie zu nah am Normalwert liegen.

Das ist eine Lektion über Sensoren. Echtes Gas braucht einen zertifizierten Detektor.

### Nachtalarm

![Ein Haus bei Nacht, ein Dieb, der aus dem Fenster klettert, und die rote Lampe des Alarms](../../../../assets/docs/worlds/place-alarm.webp)

[Projekt öffnen](https://velxio.dev/example/esp32-night-alarm-3d).
ESP32, ein PIR-Sensor, ein HC-SR04, ein Druckknopf, ein Summer, zwei LEDs.

Mit dem Knopf wird der Alarm scharfgeschaltet, und man hat fünf Sekunden zum Gehen. Danach überwacht der HC-SR04 die Haustür und das PIR das Wohnzimmer.

- **In der Szene:** Schicke einen Dieb an die Tür oder ans Fenster oder bringe den Besitzer nach Hause, der fünf Sekunden hat, um den Knopf zu drücken.
- **Zum Ändern:** `EXIT_TIME` und `ENTRY_TIME`.

### Türschloss mit Ziffernblock

![Ein Besucher tippt den Code auf dem Ziffernblock neben der Tür ein](../../../../assets/docs/worlds/place-door.webp)

[Projekt öffnen](https://velxio.dev/example/uno-keypad-door-lock-3d).
Arduino Uno, ein 4x4-Ziffernblock, ein LCD 16x2 mit I2C, ein Servo, zwei LEDs, ein Summer.

Die vier richtigen Ziffern ziehen den Riegel für fünf Sekunden zurück. Nach drei falschen Codes verweigert das Schloss eine Weile.

- **In der Szene:** Klicke auf die Tasten an der Wand oder tippe auf deiner Tastatur und drücke gegen die Tür. Ein Fremder probiert die Codes aus, die Menschen am liebsten mögen.
- **Zum Ändern:** `CODE`, die Zeit, in der der Riegel zurückgezogen bleibt, und was drei falsche Codes bewirken. Der Freund in der Szene tippt den alten Code, bis du auch `FRIEND_CODE` in `world/main.js` änderst.

### Intelligenter Mülleimer

![Der Deckel des Mülleimers öffnet sich, als jemand mit Abfall kommt](../../../../assets/docs/worlds/place-bin.webp)

[Projekt öffnen](https://velxio.dev/example/uno-smart-bin-3d).
Arduino Uno, zwei HC-SR04, ein Servo, ein Druckknopf, ein Summer, zwei LEDs.

Ein HC-SR04 an der Vorderseite erkennt, wer kommt, und der Servo hebt den Deckel. Der andere misst unter dem Deckel, wie hoch der Müll steht. Wenn der Eimer voll ist, bleibt der Deckel zu.

- **In der Szene:** Schicke Leute mit Müll. Wenn der Deckel nicht aufgeht, werfen sie ihn auf den Boden, bis jemand den Eimer leert.
- **Zum Ändern:** `SOMEBODY`, die Entfernung, die den Deckel öffnet, und `BIN_FULL`.

### Radar

![Der Sensor tastet das Feld ab und der Bildschirm zeichnet, was er findet](../../../../assets/docs/worlds/place-radar.webp)

[Projekt öffnen](https://velxio.dev/example/esp32-radar-3d).
ESP32, ein HC-SR04 auf einem Servo, ein OLED, eine LED, ein Summer.

Der Servo dreht den HC-SR04 von einer Seite zur anderen, und das OLED zeichnet, was er findet. Unter einem Meter geben die LED und der Summer Alarm.

- **In der Szene:** Ziehe die Kiste, die Ente und das Flugzeug über das Feld oder lass eine Katze sich an den Fisch heranschleichen. Das Radar weiß nur, was sein Strahl überstreicht.
- **Zum Ändern:** `TOO_NEAR`, die Größe der Schritte (`STEP`) und wie viel Zeit der Servo für jeden bekommt (`SETTLE`).

## Wasser und Pflanzen

### Gewächshaus

![Das Gewächshaus mit seinen Pflanzen, der Pumpe, der Regentonne und dem Bildschirm](../../../../assets/docs/worlds/place-farm.webp)

[Projekt öffnen](https://velxio.dev/example/esp32-smart-farm-3d).
ESP32, ein Bodenfeuchtesensor, ein DHT22, eine Pumpe hinter einem Transistor, ein Servo, ein OLED, eine LED.

Die Pumpe bewässert das Beet, wenn der Boden trocken ist, und der Servo öffnet das Dach, wenn die Luft heiß ist.

- **In der Szene:** Bewege die Sonne auf einen heißen Mittag, lass es durch das offene Dach regnen oder gieße von Hand. Pflanzen ohne Wasser welken und vertrocknen, und ein überflutetes Beet ertränkt sie.
- **Zum Ändern:** `START_WATER` und `STOP_WATER`. Bring sie nah zusammen und beobachte, wie oft die Pumpe startet.

### Wassertank

![Der Wassertank auf seinem Turm, die Pumpe am Brunnen und das Panel mit drei Lampen](../../../../assets/docs/worlds/place-tank.webp)

[Projekt öffnen](https://velxio.dev/example/esp32-water-tank-3d).
ESP32, ein HC-SR04, eine Pumpe hinter einem Transistor, drei LEDs, ein Druckknopf, ein Summer.

Der HC-SR04 blickt auf das Wasser, und das Programm füllt den Tank zwischen zwei Grenzwerten. Wenn die Pumpe läuft und das Wasser nicht steigt, stoppt sie, lässt den Summer ertönen und wartet auf den Knopf.

- **In der Szene:** Öffne den Wasserhahn im Garten oder trockne den Brunnen aus.
- **Zum Ändern:** `START_FILL` und `STOP_FILL`, und wie lange die Pumpe Zeit hat, das Wasser zu heben (`MUST_RISE_IN`).

## Wie ein Ort geschrieben wird

Die World jedes Projekts ist ein Ordner. `world.html` ist kurz, und der Rest liegt in `world/`, eine kleine Datei für jede Sache:

| Datei | Inhalt |
| --- | --- |
| `sketch.ino` | Die Firmware. Sie weiß nichts von der Szene |
| `world.html` | Die Seite: ein paar Zeilen, die `world/main.js` laden |
| `world/main.js` | Die Namen der Teile, die Szene, ihre Schaltflächen und was bei jedem Schritt passiert |
| `world/circuit.js` | Die Teile der Schaltung, mit ihren Namen auf der Leinwand |
| `world/stage.js` | Die Kamera, das Licht und der Boden |
| `world/panel.js` | Die Schaltflächen und die Zahlen über der Szene |
| Die anderen | Je eine Sache: `barrier.js`, `car.js`, `lamp.js`, `water.js`, `person.js` |

Oben in `main.js` stehen die Namen der Teile, dieselben wie auf der Leinwand:

```js
const SONAR_GATE = 'sonarGate';
const SERVO = 'barrier';
const LED_FREE = 'ledFree', LED_FULL = 'ledFull';
```

Wenn du die Szene auf eine eigene Schaltung überträgst, bei der die Teile andere Namen haben, ändere sie dort. Wenn ein Teil fehlt, sagt dir das Panel der Szene, welches.

Wie eine World mit der Schaltung kommuniziert, steht in [Eigene World schreiben](/docs/de/worlds/write-your-own/).

## Frag Velxio AI danach

In [**Auto**](/docs/de/ai/agent-mode/) (Automatik) sagst du, was du brauchst, zum Beispiel *einen Parkplatz mit Schranke und einem Arduino Uno*. Velxio AI beginnt mit dem fertigen Projekt: Sie liefert die Schaltung und ihr Programm und sagt dir, dass es dafür eine World gibt.

Die World kommt, wenn du sie willst. Sag *in 3D* in deiner Anfrage oder später *füge die 3D-World hinzu*, und die Szene wird der Schaltung auf deiner Leinwand hinzugefügt, die so bleibt, wie sie ist.

Du kannst auch Änderungen an der Szene verlangen: Sag, was du sehen willst, und sie bearbeitet die eine Datei, die es enthält.
