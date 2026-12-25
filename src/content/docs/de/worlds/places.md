---
title: Alltagsprojekte
description: Fertige Projekte mit einer Schaltung, ihrer Firmware und einem 3D-Prototyp, den die Schaltung ansteuert. Öffne eines, drücke Run und mach es zu deinem.
sidebar:
  order: 1.5
---

Das sind die Projekte, die am häufigsten gebaut werden, jedes davon fertig: die
Schaltung, die Firmware und eine [World](/docs/de/worlds/overview/) mit dem
Prototyp auf einem Tisch. Das Board, das Steckbrett, die Sensoren und die Kabel
darin entsprechen denen der Schaltung, in ihrer echten Größe. Der
Ultraschallsensor misst das Auto, das an der Schranke wartet, und die Schranke
hebt sich, weil sich der Servo gedreht hat. Zieh ein Kabel auf der Arbeitsfläche
heraus, und der Tisch macht, was ein echter Tisch tun würde: Ein Servo ohne
seine 5 V bleibt stehen, und ein Sensor ohne sein GND misst nichts.

Öffne eines, drücke **Run** (Ausführen) und benutze die Schaltflächen der
Szene. **Electronics** (Elektronik) bringt dich nah an das Board. Speichere das
Projekt, dann gehört es dir und du kannst es nach Belieben ändern.

## Straßen und Autos

### Parkplatz mit Schranke

![Ein rotes Auto wartet an der Schranke des Parkplatzes, neben dem Arduino, dem Steckbrett und dem LCD](../../../../assets/docs/worlds/place-parking.webp)

[Projekt öffnen](https://velxio.dev/example/uno-smart-parking-3d).
Arduino Uno, vier HC-SR04, ein Servo, ein LCD 16x2 mit I2C, zwei LEDs.

Ein HC-SR04 sieht das Auto am Eingang, drei überwachen die Parkplätze. Die
Schranke hebt sich nur, wenn ein Platz frei ist, und sie wartet, bis das Auto
durch ist, bevor sie herunterkommt. Das LCD zeigt an, wie viele Plätze noch
frei sind.

- **In der Szene:** Schicke Autos, lass ein geparktes durch Anklicken wegfahren
  oder starte eine Stoßzeit. **Sensors** (Sensoren) zeigt an oder blendet aus,
  was jeder HC-SR04 sieht.
- **Zum Ändern:** der Abstand, ab dem ein Auto als wartend (`CAR_WAITING`) bzw.
  als geparkt (`SPACE_TAKEN`) gilt.

### Ampel mit Fußgängerknopf

![Zwei Ampeln an einem Zebrastreifen, ein blaues Modellauto wartet und zwei Figuren überqueren die Straße, neben dem Arduino](../../../../assets/docs/worlds/place-crossing.webp)

[Projekt öffnen](https://velxio.dev/example/uno-traffic-light-crossing-3d).
Arduino Uno, fünf LEDs, ein Taster, ein HC-SR04.

Autos haben Grün, bis jemand den Knopf drückt. Dann wartet das Programm auf
einen Moment, in dem kein Auto in der Nähe ist, nie länger als zwölf Sekunden,
stoppt die Autos und lässt die Leute überqueren.

- **In der Szene:** Schicke Leute und Autos, drücke den Knopf selbst oder
  schicke jemanden in Eile, der nicht auf die Ampel schaut.
- **Zum Ändern:** `CAR_NEAR`, wie nah ein Auto sein muss, um zu zählen, und
  `LONGEST_WAIT`, wie lange Leute höchstens warten, nachdem sie den Knopf
  gedrückt haben.

### Parksensor für die Garage

![Ein blaues Modellauto setzt in eine Garage aus Sperrholz zurück, mit dem Abstandssensor und drei LEDs an der Rückwand](../../../../assets/docs/worlds/place-garage.webp)

[Projekt öffnen](https://velxio.dev/example/uno-garage-parking-sensor-3d).
Arduino Uno, ein HC-SR04, drei LEDs, ein Summer.

Der HC-SR04 an der Rückwand misst, wie weit das Auto entfernt ist. Das Licht
wechselt von Grün über Gelb zu Rot, und der Summer piept schneller, je näher
das Auto kommt.

- **In der Szene:** Fahre das Auto mit den Pfeiltasten, mit den zwei Pedalen
  oder durch Ziehen hinein und halte auf der Linie an. **Follow the light** (Dem
  Licht folgen) fährt für dich.
- **Zum Ändern:** `SLOW_DOWN` und `STOP`, die Abstände für das gelbe und das rote
  Licht, sowie `BEEP_FAST` und `BEEP_SLOW`, wie oft der Summer piept.

### Straßenlaternen

![Häuser aus Pappe in der Abenddämmerung mit drei Straßenlaternen, die mittlere leuchtet über einer Figur auf dem Gehweg, neben dem Arduino](../../../../assets/docs/worlds/place-lamps.webp)

[Projekt öffnen](https://velxio.dev/example/uno-street-lamps-3d).
Arduino Uno, drei LEDs, ein Lichtsensor, ein PIR-Sensor.

Tagsüber sind die drei Laternen aus. Wenn es dunkel wird, leuchtet die mittlere,
und alle drei leuchten für einige Sekunden, wenn jemand vorbeigeht.

- **In der Szene:** Beim Öffnen ist es Abend. Schicke jemanden spazieren, und
  alle drei Laternen leuchten für ihn. Stelle die Sonne auf Mittag, und die
  Laternen bleiben aus, egal, wer vorbeigeht. Zieh das Kabel von Pin 9 heraus,
  und nachts stolpern Leute über die Kiste auf dem Gehweg. Ein Messgerät
  vergleicht den Energieverbrauch mit Laternen, die nie ausgehen.
- **Zum Ändern:** `DARK`, ab wann es Nacht ist (150 darunter ist es wieder Tag),
  und `STAY_ON`, wie lange die Laternen nach der letzten Bewegung leuchten.

## Haus

### Smartes Zimmer

![Ein Modell eines Wohnzimmers mit einer leuchtenden Lampe, dem Rollladen an seinem Servo und dem Ventilator in der Wand, neben dem ESP32 und seinem OLED](../../../../assets/docs/worlds/place-room.webp)

[Projekt öffnen](https://velxio.dev/example/esp32-smart-room-3d).
ESP32, ein PIR-Sensor, ein Lichtsensor, ein DHT22, zwei LEDs, ein Servo, ein
Ventilator hinter einem Transistor, ein OLED.

Die Lampen leuchten nur, wenn es dunkel ist und jemand da ist, und der
Ventilator läuft nur, wenn es heiß ist und jemand da ist: Er befördert die
warme Luft nach draußen. Der Rollladen schließt sich, wenn die Sonne stark ist,
auch in einem leeren Zimmer. Das Panel vergleicht den Energieverbrauch der
Lampen und des Ventilators mit einem Zimmer, in dem sie eingeschaltet bleiben.

- **In der Szene:** Lass jemanden hinein- und hinausgehen, bewege die Sonne,
  schalte die Heizung ein oder lass die Person schlafen: Ein PIR sieht Bewegung,
  keine Menschen.
- **Zum Ändern:** `EMPTY_AFTER`, die Zeit ohne Bewegung, bis die Lampen
  ausgehen, und `DARK`, ab wann die Lampen gebraucht werden (`NOT_DARK`, ab wann
  sie nicht mehr gebraucht werden, folgt darauf).

### Ventilator mit Thermostat

![Eine durchsichtige Kiste mit zwei Glühbirnen, einem Thermometer und einem Ventilator, neben dem Arduino, einem Drehknopf und einem LCD](../../../../assets/docs/worlds/place-fan.webp)

[Projekt öffnen](https://velxio.dev/example/uno-temperature-fan-3d).
Arduino Uno, ein DHT22, ein Potentiometer, ein Ventilator hinter einem MOSFET,
ein LCD 16x2 mit I2C, eine LED.

Zwei Glühbirnen heizen die Luft in einer durchsichtigen Kiste, und der Drehknopf
stellt die Temperatur ein, die du darin haben willst. Je wärmer die Kiste ist,
desto schneller bläst der Ventilator die Luft hinaus, und nahe am Ziel ruht er.

- **In der Szene:** Drehe den Knopf mit der Maus, schalte jede Birne einzeln
  oder ändere, wie warm es draußen ist. Ein Ventilator macht keine Kälte: An
  einem heißen Tag bringt er die Hitze herein.
- **Zum Ändern:** `START` und `FULL`, wie viele Grad zu warm den Ventilator
  starten und auf volle Drehzahl bringen.

### Gas- und Feueralarm

![Eine Gasflasche, ein Kupferrohr mit einem Ventil, das von einem Servo gedreht wird, ein Brenner und ein Abluftventilator, neben dem Arduino](../../../../assets/docs/worlds/place-kitchen.webp)

[Projekt öffnen](https://velxio.dev/example/uno-gas-fire-kitchen-3d).
Arduino Uno, ein Gassensor, ein Flammensensor, ein Servo, ein Ventilator hinter
einem MOSFET, ein Summer, zwei LEDs.

Wenn Gas da ist, schließt der Servo das Ventil, der Ventilator reinigt die Luft
und der Summer ertönt. Das Gas kommt erst zurück, wenn die Luft eine Weile
sauber gewesen ist.

- **In der Szene:** Lass Gas ohne Flamme austreten, zünde den Herd an oder setze
  ein Tuch in Brand und vergleiche, was die beiden Sensoren messen.
- **Zum Ändern:** `GAS_ALARM` und `FIRE_ALARM`, und sieh, was passiert, wenn sie
  zu nah am Normalwert liegen.

Es ist eine Lektion über Sensoren. Echtes Gas braucht einen zertifizierten
Melder.

### Türschloss mit Tastenfeld

![Eine Holzkiste mit einer Taschenuhr hinter ihrem Fenster, ein Servo hält den Riegel der Tür, neben dem Tastenfeld und dem LCD](../../../../assets/docs/worlds/place-door.webp)

[Projekt öffnen](https://velxio.dev/example/uno-keypad-door-lock-3d).
Arduino Uno, ein 4x4-Tastenfeld, ein LCD 16x2 mit I2C, ein Servo, zwei LEDs,
ein Summer.

Die vier richtigen Ziffern ziehen den Riegel der Kiste für fünf Sekunden zurück.
Nach drei falschen Codes verweigert das Schloss eine Weile.

- **In der Szene:** Klicke die Tasten und drücke die Tür. Der Code steht auf dem
  gelben Zettel. Ein Fremder probiert die beliebtesten Codes.
- **Zum Ändern:** `CODE`, im Sketch und in `world/main.js`, `OPEN_TIME`, wie
  lange der Riegel zurückgezogen bleibt, und `MOST_WRONG`, wie viele falsche
  Codes es braucht, bis das Schloss verweigert.

### Nachtalarm

![Ein aufgeschnittenes Modellhaus, eine Figur an seiner Tür vor dem HC-SR04 und eine darüber leuchtende rote LED, neben dem ESP32](../../../../assets/docs/worlds/place-alarm.webp)

[Projekt öffnen](https://velxio.dev/example/esp32-night-alarm-3d).
ESP32, ein PIR-Sensor, ein HC-SR04, ein Taster, zwei LEDs, ein Summer.

Der Knopf schaltet die Alarmanlage scharf und gibt fünf Sekunden, um
hinauszugehen. Dann überwacht der HC-SR04 die Haustür und der PIR-Sensor das
Wohnzimmer. Wer durch die Tür hereinkommt, bekommt fünf Sekunden, um den Knopf
zu drücken, denn es könnte der Besitzer sein. Wer sich im Wohnzimmer bewegt, ist
auf einem anderen Weg hereingekommen, und die Sirene ertönt sofort.

- **In der Szene:** Schicke einen Dieb durch die Tür oder durch das Fenster und
  bring den Besitzer nach Hause. Drücke den Knopf, während der Besitzer außer
  Haus ist, schicke einen Dieb und sieh zu, wie der Diamant verschwindet.
- **Zum Ändern:** `EXIT_TIME` und `ENTRY_TIME`, die Zeit zum Hinausgehen und zum
  Drücken des Knopfes, und `IN_THE_DOOR`, wie nah jemand sein muss, um zu
  zählen.

### Smarter Mülleimer

![Ein Papierkorb mit einem offenen Deckel, der von einem Servo angehoben wird, ein Papierball fällt hinein](../../../../assets/docs/worlds/place-bin.webp)

[Projekt öffnen](https://velxio.dev/example/uno-smart-bin-3d).
Arduino Uno, zwei HC-SR04, ein Servo, ein Taster, ein Summer, zwei LEDs.

Ein HC-SR04 an der Vorderseite sieht, wer kommt, und der Servo hebt den Deckel.
Der andere unter dem Deckel misst, wie hoch das Papier steht. Wenn der Eimer
voll ist, bleibt der Deckel zu.

- **In der Szene:** Wirf Papier mit den Schaltflächen hinein oder zieh selbst
  einen Ball über den Eimer. Wenn sich der Deckel nicht öffnet, bleibt er auf dem
  Tisch, bis du den Eimer leerst.
- **Zum Ändern:** `SOMEBODY`, der Abstand, der den Deckel öffnet, und `BIN_FULL`.

### Radar

![Ein Abstandssensor dreht sich auf einem Servo über einer auf den Tisch gedruckten Skala, mit einer Tasse, einer Dose und einer Kiste drumherum](../../../../assets/docs/worlds/place-radar.webp)

[Projekt öffnen](https://velxio.dev/example/esp32-radar-3d).
ESP32, ein HC-SR04 auf einem Servo, ein OLED, eine LED, ein Summer.

Der Servo dreht den HC-SR04 von einer Seite zur anderen, und das OLED zeichnet,
was er findet. Näher als 7 cm geben die LED und der Summer Alarm.

- **In der Szene:** Zieh die Tasse, die Kiste und die Dose über das Papier und
  vergleiche seine Skala mit dem Bildschirm, oder lass die Spielzeugautos sich an
  das Radar heranschleichen. Es kennt nur, worüber sein Strahl fährt.
- **Zum Ändern:** `TOO_NEAR`, die Größe der Schritte (`STEP`) und wie lange der
  Servo für jeden Schritt braucht (`SETTLE`).

## Wasser und Pflanzen

### Gewächshaus

![Ein Modell-Gewächshaus mit Tomatenpflanzen, dessen Dach von einem Servo angehoben wird, eine Pumpe in einem Glas Wasser und der ESP32](../../../../assets/docs/worlds/place-farm.webp)

[Projekt öffnen](https://velxio.dev/example/esp32-smart-farm-3d).
ESP32, ein Bodenfeuchtesensor, ein DHT22, eine Pumpe hinter einem Transistor,
ein Servo, ein OLED, eine LED.

Die Pumpe gießt das Beet, wenn die Erde trocken ist, und der Servo öffnet das
Dach, wenn die Luft heiß ist.

- **In der Szene:** Stelle die Sonne auf einen heißen Mittag, lass es durch das
  offene Dach regnen oder gieße von Hand. Pflanzen ohne Wasser lassen die Köpfe
  hängen und vertrocknen, ein überflutetes Beet lässt sie ertrinken, und keine
  Tomate wird in einem zu heißen Haus reif.
- **Zum Ändern:** `START_WATER` und `STOP_WATER`. Bring sie nah zusammen und
  beobachte, wie oft die Pumpe startet. Nimm dann das gelbe Kabel des
  Bodensensors weg: Das Programm merkt, dass die Erde nicht feuchter wird, und
  stoppt die Pumpe von selbst.

### Wassertank

![Ein durchsichtiger Tank über einer Holzkiste, ein Schlauch von der Pumpe im Brunnen und drei LEDs, die voll, gut und niedrig anzeigen](../../../../assets/docs/worlds/place-tank.webp)

[Projekt öffnen](https://velxio.dev/example/esp32-water-tank-3d).
ESP32, ein HC-SR04, eine Pumpe hinter einem Transistor, drei LEDs, ein Taster,
ein Summer.

Der HC-SR04 blickt auf das Wasser hinunter, und das Programm füllt den Tank
zwischen zwei Grenzwerten. Wenn die Pumpe läuft und das Wasser nicht steigt,
stoppt es, lässt den Summer ertönen und wartet auf den Knopf.

- **In der Szene:** Öffne den Hahn oder trockne den Brunnen und sieh zu, wie der
  Alarm auf den Knopf wartet.
- **Zum Ändern:** `START_FILL` und `STOP_FILL`, und wie lange die Pumpe Zeit
  hat, das Wasser steigen zu lassen (`MUST_RISE_IN`).

## Wie ein Prototyp geschrieben wird

`world.html` ist kurz: Es lädt die Szene. Die Dateien der Szene liegen im Ordner
`world/`, eine kleine Datei für jedes Ding. Was all diese Projekte gemeinsam
haben, das Board, die Teile, die Kabel, die Kamera und das Panel, steckt in
einer Bibliothek, und die Szene bindet sie über ihren Namen ein: `velxio/bench`.
Sie ist keine Datei des Projekts, also gibt es darin nichts, das du behalten
musst.

| Datei | Was darin steht |
| --- | --- |
| `sketch.ino` | Die Firmware. Sie weiß nichts von der Szene |
| `world/main.js` | Die Datei, die du zuerst lesen solltest: die Namen der Teile, wo jedes steht, die Schaltflächen und was in jedem Schritt passiert |
| Die anderen in `world/` | Die Dinge dieser Szene, eines pro Datei: `tank.js` ist der Tank, `car.js` das Auto |

Du platzierst kein Kabel von Hand. `main.js` sagt, wo das Board, das Steckbrett
und die Sensoren stehen, und `createBench` liest die Schaltung von deiner
Arbeitsfläche und verkabelt sie. Ändere die Schaltung, und der Tisch folgt. Das
stammt aus dem Parkplatzprojekt:

```js
import { createBench } from 'velxio/bench';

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

`lcd` und `sonar1` sind die Namen der Teile auf der Arbeitsfläche. Alles ist in
Millimetern von der Mitte des Tisches aus: `x` nach rechts, `z` zu dir hin, `y`
nach oben. `turn` ist in Grad. Ein Teil ohne eigenen Platz kommt auf das
Steckbrett, wenn es eingesteckt werden kann, und sonst daneben.

Wenn du die Szene an eine eigene Schaltung anpasst, in der die Teile andere
Namen haben, ändere sie oben in `main.js`. Wenn ein Teil fehlt, sagt dir das
Panel der Szene, welches. Die Beschriftungen auf dem Tisch stehen ebenfalls in
`main.js`, zusammen mit den Pins des Projekts, wie in
`small: 'servo, pin 9'`: Schreib deine dort hinein.

Um eine eigene Szene auf dieselbe Weise zu schreiben, sieh dir
[Eine Szene mit velxio/bench bauen](/docs/de/worlds/bench/) an. Ein Projekt, das
du zuvor gespeichert hast, kann eine Kopie der Bibliothek in `world/bench/`
enthalten: Es funktioniert wie zuvor, und du kannst es so lassen, wie es ist.

## Frag Velxio AI nach einem Projekt

In [**Auto**](/docs/de/ai/agent-mode/) (Automatik) sagst du, was du brauchst, zum
Beispiel *einen Parkplatz mit einer Schranke und einem Arduino Uno*. Velxio AI
geht vom fertigen Projekt aus: Es bringt die Schaltung und ihr Programm mit und
sagt dir, dass es dafür eine World gibt.

Die World kommt, wenn du sie willst. Sag *in 3D* in deiner Anfrage oder später
*füge die 3D-World hinzu*, und die Szene wird der Schaltung auf deiner
Arbeitsfläche hinzugefügt, die so bleibt, wie sie ist.

Du kannst auch Änderungen an der Szene verlangen: Sag, was du sehen willst, und
es bearbeitet die eine Datei, die das enthält.

Für etwas, das nicht auf dieser Seite steht:

- **Nenne das Projekt, das deinem am meisten ähnelt**, und sag *in 3D*: *wie der
  Parkplatz in 3D, aber die Schranke öffnet sich mit einem Knopf*. Es geht davon
  aus und schreibt nur, was anders ist.
- **Wenn nichts ähnlich ist, beginne mit deiner Schaltung**: *stell diese
  Schaltung auf einen Tisch in 3D*. Das Board, die Teile und die Kabel stehen
  sofort da, und jeder Sensor hat einen Schieberegler.
- **Dann frage nach einer Sache auf einmal**: *häng eine Schranke an den Servo*,
  *lass ein Auto kommen, das der Sensor sieht*. Drücke nach jeder Anfrage
  **Run** und sag, was nicht stimmt, bevor du nach der nächsten fragst.

Claude Code und Codex können dasselbe von deinem Terminal aus tun: Sieh dir
[3D-Welten von deinem eigenen Agenten](/docs/de/ai/connect-external-agent/#3d-worlds)
an.
