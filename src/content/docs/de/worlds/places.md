---
title: Alltagsprojekte
description: Fertige Projekte mit einer Schaltung, ihrer Firmware und einem 3D-Prototyp, den die Schaltung steuert. Öffne eines, drücke Run und mach es zu deinem.
sidebar:
  order: 1.5
---

Dies sind die Projekte, die am häufigsten gebaut werden, jedes davon fertig: die Schaltung, die Firmware und eine [World](/docs/de/worlds/overview/) mit dem Prototyp auf einem Tisch. Das Board, das Breadboard, die Sensoren und die Drähte darin sind die der Schaltung, in ihrer tatsächlichen Größe. Der Ultraschallsensor misst das Auto, das an der Schranke wartet, und die Schranke hebt sich, weil sich der Servo gedreht hat. Entferne einen Draht auf der Zeichenfläche, und der Tisch verhält sich wie ein echter: Ein Servo ohne seine 5 V bleibt stehen, und ein Sensor ohne sein GND misst nichts.

Öffne eines, drücke **Run** (Ausführen) und benutze die Schaltflächen der Szene. **Electronics** (Elektronik) bringt dich nah an das Board. Speichere das Projekt, und es ist dein eigenes, das du nach Belieben ändern kannst.

## Straßen und Autos

### Parkplatz mit Schranke

![Ein rotes Auto wartet an der Schranke des Parkplatzes, neben dem Arduino, dem Breadboard und dem LCD](../../../../assets/docs/worlds/place-parking.webp)

[Projekt öffnen](https://velxio.dev/example/uno-smart-parking-3d).
Arduino Uno, vier HC-SR04, ein Servo, ein LCD 16x2 mit I2C, zwei LEDs.

Ein HC-SR04 sieht das Auto am Eingang, drei überwachen die Parkplätze. Die Schranke hebt sich nur, wenn ein Platz frei ist, und sie wartet, bis das Auto durchgefahren ist, bevor sie wieder herunterkommt. Das LCD zeigt an, wie viele Plätze noch frei sind.

- **In der Szene:** Schicke Autos, lass ein geparktes durch Anklicken wegfahren oder starte eine Stoßzeit. **Sensors** (Sensoren) zeigt an oder blendet aus, was jeder HC-SR04 sieht.
- **Zum Ändern:** die Entfernung, ab der ein Auto als wartend (`CAR_WAITING`) und als geparkt (`SPACE_TAKEN`) gilt.

### Ampel mit Fußgängerknopf

![Zwei Ampeln an einem Zebrastreifen, ein blaues Modellauto wartet und zwei Figuren überqueren die Straße, neben dem Arduino](../../../../assets/docs/worlds/place-crossing.webp)

[Projekt öffnen](https://velxio.dev/example/uno-traffic-light-crossing-3d).
Arduino Uno, fünf LEDs, ein Druckknopf, ein HC-SR04.

Die Autos haben Grün, bis jemand den Knopf drückt. Dann wartet das Programm auf einen Moment, in dem kein Auto in der Nähe ist, nie länger als zwölf Sekunden, stoppt die Autos und lässt die Menschen über die Straße.

- **In der Szene:** Schicke Menschen und Autos, drücke den Knopf selbst oder schicke jemanden in Eile, der nicht auf die Ampel schaut.
- **Zum Ändern:** `CAR_NEAR`, wie nah ein Auto sein muss, um zu zählen, und `LONGEST_WAIT`, wie lange Menschen höchstens warten, nachdem sie den Knopf gedrückt haben.

### Garagenparksensor

![Ein blaues Modellauto fährt rückwärts in eine Sperrholzgarage, an deren Rückwand sich der Abstandssensor und drei LEDs befinden](../../../../assets/docs/worlds/place-garage.webp)

[Projekt öffnen](https://velxio.dev/example/uno-garage-parking-sensor-3d).
Arduino Uno, ein HC-SR04, drei LEDs, ein Summer.

Der HC-SR04 an der Rückwand misst, wie weit das Auto entfernt ist. Das Licht wechselt von Grün zu Gelb zu Rot, und der Summer piept schneller, je näher das Auto kommt.

- **In der Szene:** Fahre das Auto mit den Pfeiltasten, mit den beiden Pedalen oder durch Ziehen hinein und halte auf der Linie an. **Follow the light** (Dem Licht folgen) fährt für dich.
- **Zum Ändern:** `SLOW_DOWN` und `STOP`, die Entfernungen des gelben und des roten Lichts, sowie `BEEP_FAST` und `BEEP_SLOW`, wie oft der Summer piept.

### Straßenlaternen

![Kartenhäuser in der Abenddämmerung mit drei Straßenlaternen, wobei die mittlere über einer Figur auf dem Gehweg leuchtet, neben dem Arduino](../../../../assets/docs/worlds/place-lamps.webp)

[Projekt öffnen](https://velxio.dev/example/uno-street-lamps-3d).
Arduino Uno, drei LEDs, ein Lichtsensor, ein PIR-Sensor.

Tagsüber sind die drei Laternen aus. Wenn es dunkel wird, leuchtet die mittlere, und alle drei leuchten einige Sekunden lang, wenn jemand vorbeigeht.

- **In der Szene:** Die Szene öffnet am Abend. Schicke jemanden spazieren, und alle drei Laternen leuchten für ihn. Verschiebe die Sonne auf Mittag, und die Laternen bleiben aus, wer auch vorbeigeht. Entferne den Draht von Pin 9, und nachts stolpern Menschen über die Kiste auf dem Gehweg. Ein Messgerät vergleicht den Energieverbrauch mit Laternen, die nie ausgehen.
- **Zum Ändern:** `DARK`, ab wann es Nacht ist (150 unter diesem Wert ist es wieder Tag), und `STAY_ON`, wie lange die Laternen nach der letzten Bewegung leuchten.

## Haus

### Smartes Zimmer

![Ein Modell eines Wohnzimmers mit einer leuchtenden Lampe, der Jalousie an ihrem Servo und dem Ventilator in der Wand, neben dem ESP32 und seinem OLED](../../../../assets/docs/worlds/place-room.webp)

[Projekt öffnen](https://velxio.dev/example/esp32-smart-room-3d).
ESP32, ein PIR-Sensor, ein Lichtsensor, ein DHT22, zwei LEDs, ein Servo, ein Ventilator hinter einem Transistor, ein OLED.

Die Lampen leuchten nur, wenn es dunkel ist und jemand da ist, und der Ventilator läuft nur, wenn es heiß ist und jemand da ist: Er befördert die warme Luft nach draußen. Die Jalousie schließt sich, wenn die Sonne stark ist, auch in einem leeren Zimmer. Das Panel vergleicht den Energieverbrauch der Lampen und des Ventilators mit einem Zimmer, in dem sie eingeschaltet bleiben.

- **In der Szene:** Lass jemanden hinein- und hinausgehen, verschiebe die Sonne, schalte die Heizung ein oder lass die Person schlafen: Ein PIR sieht Bewegung, nicht Menschen.
- **Zum Ändern:** `EMPTY_AFTER`, die Zeit ohne Bewegung, bis die Lampen ausgehen, und `DARK`, ab wann die Lampen benötigt werden (`NOT_DARK`, ab wann sie nicht mehr benötigt werden, folgt darauf).

### Ventilator mit Thermostat

![Eine durchsichtige Kiste mit zwei Glühbirnen, einem Thermometer und einem Ventilator, neben dem Arduino, einem Drehknopf und einem LCD](../../../../assets/docs/worlds/place-fan.webp)

[Projekt öffnen](https://velxio.dev/example/uno-temperature-fan-3d).
Arduino Uno, ein DHT22, ein Potentiometer, ein Ventilator hinter einem MOSFET, ein LCD 16x2 mit I2C, eine LED.

Zwei Glühbirnen erwärmen die Luft in einer durchsichtigen Kiste, und mit dem Drehknopf stellst du die gewünschte Temperatur darin ein. Je wärmer die Kiste ist, desto schneller bläst der Ventilator die Luft hinaus, und nahe am Ziel ruht er.

- **In der Szene:** Drehe den Knopf mit der Maus, schalte jede Glühbirne ein oder ändere, wie warm es draußen ist. Ein Ventilator macht nicht kalt: An einem heißen Tag bringt er die Hitze herein.
- **Zum Ändern:** `START` und `FULL`, wie viele Grad zu warm den Ventilator starten und auf volle Geschwindigkeit bringen.

### Gas- und Brandalarm

![Eine Gasflasche, ein Kupferrohr mit einem von einem Servo gedrehten Ventil, ein Brenner und ein Abzugslüfter, neben dem Arduino](../../../../assets/docs/worlds/place-kitchen.webp)

[Projekt öffnen](https://velxio.dev/example/uno-gas-fire-kitchen-3d).
Arduino Uno, ein Gassensor, ein Flammensensor, ein Servo, ein Ventilator hinter einem MOSFET, ein Summer, zwei LEDs.

Wenn Gas vorhanden ist, schließt der Servo das Ventil, der Ventilator klärt die Luft und der Summer ertönt. Das Gas kommt erst zurück, wenn die Luft eine Weile sauber war.

- **In der Szene:** Lass Gas ohne Flamme austreten, zünde den Herd an oder setze ein Tuch in Brand und vergleiche, was die beiden Sensoren messen.
- **Zum Ändern:** `GAS_ALARM` und `FIRE_ALARM`, und sieh nach, was passiert, wenn sie zu nah am normalen Wert liegen.

Es ist eine Lektion über Sensoren. Echtes Gas braucht einen zertifizierten Detektor.

### Türschloss mit Keypad

![Eine Holzkiste mit einer Taschenuhr hinter ihrem Fenster, ein Servo hält den Riegel der Tür, neben dem Keypad und dem LCD](../../../../assets/docs/worlds/place-door.webp)

[Projekt öffnen](https://velxio.dev/example/uno-keypad-door-lock-3d).
Arduino Uno, ein 4x4-Keypad, ein LCD 16x2 mit I2C, ein Servo, zwei LEDs, ein Summer.

Die vier richtigen Ziffern ziehen den Riegel der Kiste fünf Sekunden lang zurück. Nach drei falschen Codes verweigert das Schloss eine Weile.

- **In der Szene:** Klicke die Tasten und drücke die Tür. Der Code steht auf dem gelben Zettel. Ein Fremder probiert die beliebtesten Codes.
- **Zum Ändern:** `CODE`, im Sketch und in `world/main.js`, `OPEN_TIME`, wie lange der Riegel zurückgezogen bleibt, und `MOST_WRONG`, wie viele falsche Codes nötig sind, bis das Schloss verweigert.

### Nachtalarm

![Ein aufgeschnittenes Modellhaus, eine Figur an seiner Tür vor dem HC-SR04 und eine darüber leuchtende rote LED, neben dem ESP32](../../../../assets/docs/worlds/place-alarm.webp)

[Projekt öffnen](https://velxio.dev/example/esp32-night-alarm-3d).
ESP32, ein PIR-Sensor, ein HC-SR04, ein Druckknopf, zwei LEDs, ein Summer.

Mit dem Knopf wird der Alarm scharfgeschaltet, und es bleiben fünf Sekunden, um hinauszugehen. Dann überwacht der HC-SR04 die Haustür und der PIR-Sensor das Wohnzimmer. Wer durch die Tür hereinkommt, hat fünf Sekunden, um den Knopf zu drücken, denn es könnte der Besitzer sein. Wer sich im Wohnzimmer bewegt, ist auf einem anderen Weg hereingekommen, und die Sirene ertönt sofort.

- **In der Szene:** Schicke einen Dieb durch die Tür oder durch das Fenster und bring den Besitzer nach Hause. Drücke den Knopf, während der Besitzer außer Haus ist, schicke einen Dieb und sieh zu, wie der Diamant verschwindet.
- **Zum Ändern:** `EXIT_TIME` und `ENTRY_TIME`, die Zeit zum Hinausgehen und zum Drücken des Knopfs, und `IN_THE_DOOR`, wie nah jemand sein muss, um zu zählen.

### Smarter Papierkorb

![Ein Papierkorb mit einem von einem Servo angehobenen offenen Deckel, ein Papierknäuel fällt hinein](../../../../assets/docs/worlds/place-bin.webp)

[Projekt öffnen](https://velxio.dev/example/uno-smart-bin-3d).
Arduino Uno, zwei HC-SR04, ein Servo, ein Druckknopf, ein Summer, zwei LEDs.

Ein HC-SR04 an der Vorderseite sieht, wer kommt, und der Servo hebt den Deckel. Der andere, unter dem Deckel, misst, wie hoch das Papier steht. Wenn der Korb voll ist, bleibt der Deckel zu.

- **In der Szene:** Wirf Papier mit den Schaltflächen hinein oder zieh ein Knäuel selbst über den Korb. Wenn der Deckel nicht aufgeht, bleibt es auf dem Tisch, bis du den Korb leerst.
- **Zum Ändern:** `SOMEBODY`, die Entfernung, die den Deckel öffnet, und `BIN_FULL`.

### Radar

![Ein Abstandssensor dreht sich auf einem Servo über einer auf den Tisch gedruckten Skala, mit einer Tasse, einer Dose und einer Kiste darum herum](../../../../assets/docs/worlds/place-radar.webp)

[Projekt öffnen](https://velxio.dev/example/esp32-radar-3d).
ESP32, ein HC-SR04 auf einem Servo, ein OLED, eine LED, ein Summer.

Der Servo dreht den HC-SR04 von einer Seite zur anderen, und das OLED zeichnet, was er findet. Näher als 7 cm lösen die LED und der Summer Alarm aus.

- **In der Szene:** Zieh die Tasse, die Kiste und die Dose über das Papier und vergleiche seine Skala mit dem Bildschirm, oder lass die Spielzeugautos sich an das Radar heranschleichen. Es kennt nur, worüber sein Strahl hinweggeht.
- **Zum Ändern:** `TOO_NEAR`, die Größe der Schritte (`STEP`) und wie viel Zeit der Servo für jeden bekommt (`SETTLE`).

## Wasser und Pflanzen

### Gewächshaus

![Ein Modell-Gewächshaus mit Tomatenpflanzen, dessen Dach von einem Servo angehoben wird, eine Pumpe in einem Glas Wasser und der ESP32](../../../../assets/docs/worlds/place-farm.webp)

[Projekt öffnen](https://velxio.dev/example/esp32-smart-farm-3d).
ESP32, ein Bodenfeuchtigkeitssensor, ein DHT22, eine Pumpe hinter einem Transistor, ein Servo, ein OLED, eine LED.

Die Pumpe bewässert das Beet, wenn die Erde trocken ist, und der Servo öffnet das Dach, wenn die Luft heiß ist.

- **In der Szene:** Verschiebe die Sonne auf einen heißen Mittag, lass es durch das offene Dach regnen oder gieße von Hand. Pflanzen ohne Wasser lassen die Blätter hängen und vertrocknen, ein überflutetes Beet ertränkt sie, und im zu heißen Haus wird keine Tomate reif.
- **Zum Ändern:** `START_WATER` und `STOP_WATER`. Bring sie nahe zusammen und beobachte, wie oft die Pumpe startet. Entferne dann den gelben Draht des Bodensensors: Das Programm erkennt, dass die Erde nicht feuchter wird, und stoppt die Pumpe von selbst.

### Wassertank

![Ein durchsichtiger Tank über einer Holzkiste, ein Schlauch von der Pumpe im Brunnen und drei LEDs, die voll, gut und niedrig anzeigen](../../../../assets/docs/worlds/place-tank.webp)

[Projekt öffnen](https://velxio.dev/example/esp32-water-tank-3d).
ESP32, ein HC-SR04, eine Pumpe hinter einem Transistor, drei LEDs, ein Druckknopf, ein Summer.

Der HC-SR04 blickt auf das Wasser hinunter, und das Programm füllt den Tank zwischen zwei Grenzwerten. Wenn die Pumpe läuft und das Wasser nicht steigt, stoppt es, lässt den Summer ertönen und wartet auf den Knopf.

- **In der Szene:** Öffne den Hahn oder trockne den Brunnen aus und sieh zu, wie der Alarm auf den Knopf wartet.
- **Zum Ändern:** `START_FILL` und `STOP_FILL`, und wie lange die Pumpe Zeit hat, das Wasser steigen zu lassen (`MUST_RISE_IN`).

## Wie ein Prototyp geschrieben wird

`world.html` ist kurz: Es lädt die Szene. Die Dateien der Szene liegen im Ordner `world/`, eine kleine Datei für jede Sache. Die Teile, die alle diese Projekte gemeinsam haben, liegen in `world/bench/`, und du kannst sie unverändert lassen.

| Datei | Inhalt |
| --- | --- |
| `sketch.ino` | Die Firmware. Sie weiß nichts von der Szene |
| `world/main.js` | Die Datei, die man zuerst lesen sollte: die Namen der Teile, wo jedes steht, die Schaltflächen und was in jedem Schritt passiert |
| Die anderen in `world/` | Die Dinge dieser Szene, eines pro Datei: `tank.js` ist der Tank, `car.js` das Auto |
| `world/bench/bench.js` | Legt das Board, das Breadboard, die Teile und die Drähte der Schaltung auf den Tisch |
| `world/bench/circuit.js` | Was die Schaltung sagt und hört, nach den Namen der Teile auf der Zeichenfläche |
| `world/bench/parts.js` | Die Modelle der echten Teile, nach Namen |
| `world/bench/stage.js`, `world/bench/panel.js` | Die Kamera und das Licht; die Schaltflächen und die Zahlen über der Szene |

Du platzierst keinen Draht von Hand. `main.js` gibt an, wo das Board, das Breadboard und die Sensoren stehen, und `bench.js` liest die Schaltung von deiner Zeichenfläche und verdrahtet sie. Ändere die Schaltung, und der Tisch folgt. Das stammt vom Parkplatz:

```js
const bench = await createBench(stage, {
  y: 6,                                     // the top of the table
  places: {
    board: { x: -203, z: -10 },
    breadboard: { x: -106, z: -10 },
    lcd: { x: -160, z: -92, turn: -30 },
    sonar1: { x: 92, z: -96 },
  },
});
```

`lcd` und `sonar1` sind die Namen der Teile auf der Zeichenfläche. Alles ist in Millimetern von der Mitte des Tisches aus angegeben: `x` nach rechts, `z` zu dir hin, `y` nach oben. `turn` ist in Grad. Ein Teil ohne eigenen Platz kommt auf das Breadboard, wenn es eingesteckt werden kann, und sonst daneben.

Wenn du die Szene mit einer eigenen Schaltung verwendest, in der die Teile andere Namen haben, ändere sie oben in `main.js`. Wenn ein Teil fehlt, sagt dir das Panel der Szene, welches.

Wie eine World mit der Schaltung kommuniziert, steht in [Schreibe deine eigene World](/docs/de/worlds/write-your-own/).

## Velxio AI um eines bitten

In [**Auto**](/docs/de/ai/agent-mode/) (Automatik) sagst du, was du brauchst, zum Beispiel *einen Parkplatz mit einer Schranke und einem Arduino Uno*. Velxio AI beginnt mit dem fertigen Projekt: Es bringt die Schaltung und ihr Programm und sagt dir, dass es eine World dafür gibt.

Die World kommt, wenn du sie willst. Sag *in 3D* in deiner Anfrage oder später *füge die 3D-World hinzu*, und die Szene wird der Schaltung auf deiner Zeichenfläche hinzugefügt, die unverändert bleibt.

Du kannst auch Änderungen an der Szene verlangen: Sag, was du sehen möchtest, und es bearbeitet die eine Datei, in der es enthalten ist.
