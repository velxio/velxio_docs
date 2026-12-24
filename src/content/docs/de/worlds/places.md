---
title: Alltagsprojekte
description: Fertige Projekte mit einer Schaltung, ihrer Firmware und einem 3D-Prototyp, den die Schaltung steuert. Öffnen Sie eines, drücken Sie Run und machen Sie es zu Ihrem eigenen.
sidebar:
  order: 1.5
---

Dies sind die Projekte, die am häufigsten gebaut werden, jedes davon fertig: die Schaltung, die Firmware und eine [World](/docs/de/worlds/overview/) mit dem Prototyp auf einem Tisch. Das Board, das Steckbrett, die Sensoren und die Drähte darin entsprechen denen der Schaltung und haben ihre reale Größe. Der Ultraschallsensor misst das Auto, das an der Schranke wartet, und die Schranke hebt sich, weil der Servo gedreht hat. Trennen Sie einen Draht auf der Arbeitsfläche, und er funktioniert auf dem Tisch auch nicht mehr.

Öffnen Sie eines, drücken Sie **Run** (Ausführen) und verwenden Sie die Schaltflächen der Szene. **Electronics** (Elektronik) bringt Sie nah an das Board. Speichern Sie das Projekt, dann gehört es Ihnen und Sie können es nach Belieben ändern.

## Straßen und Autos

### Parkplatz mit Schranke

![Ein rotes Auto wartet an der Schranke des Parkplatzes, neben dem Arduino, dem Steckbrett und dem LCD](../../../../assets/docs/worlds/place-parking.webp)

[Projekt öffnen](https://velxio.dev/example/uno-smart-parking-3d).
Arduino Uno, vier HC-SR04, ein Servo, ein LCD 16x2 mit I2C, zwei LEDs.

Ein HC-SR04 erkennt das Auto am Eingang, drei überwachen die Parkplätze. Die Schranke hebt sich nur, wenn ein Platz frei ist, und sie wartet, bis das Auto durchgefahren ist, bevor sie wieder herunterkommt. Das LCD zeigt an, wie viele Plätze noch frei sind.

- **In der Szene:** Senden Sie Autos, lassen Sie ein geparktes Auto per Klick wegfahren oder starten Sie eine Stoßzeit. **Sensors** (Sensoren) zeigt oder verbirgt, was jeder HC-SR04 sieht.
- **Zum Ändern:** die Entfernung, ab der ein Auto als wartend (`CAR_WAITING`) und als geparkt (`SPACE_TAKEN`) gilt.

### Ampel mit Fußgängertaste

![Zwei Ampeln an einem Zebrastreifen, ein blaues Modellauto wartet und zwei Figuren überqueren die Straße, neben dem Arduino](../../../../assets/docs/worlds/place-crossing.webp)

[Projekt öffnen](https://velxio.dev/example/uno-traffic-light-crossing-3d).
Arduino Uno, fünf LEDs, ein Taster, ein HC-SR04.

Die Autos haben Grün, bis jemand die Taste drückt. Dann wartet das Programm auf einen Moment, in dem kein Auto in der Nähe ist, nie länger als zwölf Sekunden, stoppt die Autos und lässt die Menschen über die Straße.

- **In der Szene:** Senden Sie Menschen und Autos, drücken Sie die Taste selbst oder schicken Sie jemanden in Eile, der nicht auf die Ampel achtet.
- **Zum Ändern:** `CAR_NEAR`, wie nah ein Auto sein muss, um zu zählen, und `LONGEST_WAIT`, die längste Wartezeit für Menschen, nachdem sie die Taste gedrückt haben.

### Garagen-Parksensor

![Ein blaues Modellauto fährt rückwärts in eine Garage aus Sperrholz ein, mit dem Abstandssensor und drei LEDs an der Rückwand](../../../../assets/docs/worlds/place-garage.webp)

[Projekt öffnen](https://velxio.dev/example/uno-garage-parking-sensor-3d).
Arduino Uno, ein HC-SR04, drei LEDs, ein Summer.

Der HC-SR04 an der Rückwand misst den Abstand zum Auto. Das Licht wechselt von Grün über Gelb zu Rot, und der Summer piept schneller, je näher das Auto kommt.

- **In der Szene:** Fahren Sie das Auto mit den Pfeiltasten, mit den beiden Pedalen oder durch Ziehen hinein und halten Sie auf der Linie. **Follow the light** (Dem Licht folgen) fährt für Sie.
- **Zum Ändern:** `SLOW_DOWN` und `STOP`, die Entfernungen für das gelbe und das rote Licht, sowie `BEEP_FAST` und `BEEP_SLOW`, wie oft der Summer piept.

### Straßenlaternen

![Kartenhäuser in der Dämmerung mit drei Straßenlaternen, die mittlere leuchtet über einer Figur auf dem Gehweg, neben dem Arduino](../../../../assets/docs/worlds/place-lamps.webp)

[Projekt öffnen](https://velxio.dev/example/uno-street-lamps-3d).
Arduino Uno, drei LEDs, ein Lichtsensor, ein PIR-Sensor.

Tagsüber sind die drei Laternen aus. Wenn es dunkel wird, leuchtet die mittlere, und alle drei leuchten einige Sekunden lang, wenn jemand vorbeigeht.

- **In der Szene:** Bewegen Sie die Sonne von Mittag bis Nacht und schicken Sie jemanden spazieren. Ohne Laterne stolpern sie über die Kiste auf dem Gehweg. Ein Messgerät vergleicht den Energieverbrauch mit Laternen, die nie ausgehen.
- **Zum Ändern:** `DARK` und `BRIGHT`, die beiden Grenzwerte des Lichts, und `STAY_ON`, wie lange die Laternen nach der letzten Bewegung leuchten.

## Haus

### Smartes Zimmer

![Ein Modell eines Wohnzimmers mit einer leuchtenden Lampe, dem Rollladen am Servo und dem Lüfter in der Wand, neben dem ESP32 und seinem OLED](../../../../assets/docs/worlds/place-room.webp)

[Projekt öffnen](https://velxio.dev/example/esp32-smart-room-3d).
ESP32, ein PIR-Sensor, ein Lichtsensor, ein DHT22, zwei LEDs, ein Servo, ein Lüfter hinter einem Transistor, ein OLED-Display.

Die Lampen leuchten nur, wenn es dunkel ist und jemand da ist, und der Lüfter läuft nur, wenn es heiß ist und jemand da ist. Der Rollladen schließt sich, wenn die Sonne stark ist, auch in einem leeren Zimmer. Ein Messgerät vergleicht den Energieverbrauch mit einem Zimmer, in dem alles eingeschaltet bleibt.

- **In der Szene:** Lassen Sie jemanden hinein- und hinausgehen, bewegen Sie die Sonne, schalten Sie die Heizung ein oder lassen Sie die Person schlafen: Ein PIR erkennt Bewegung, keine Menschen.
- **Zum Ändern:** `EMPTY_AFTER`, die Zeit ohne Bewegung, bis die Lampen ausgehen, sowie `DARK` und `NOT_DARK`, die beiden Grenzwerte des Lichts für die Lampen.

### Lüfter mit Thermostat

![Eine klare Box mit zwei Glühbirnen, einem Thermometer und einem Lüfter, neben dem Arduino, einem Drehknopf und einem LCD](../../../../assets/docs/worlds/place-fan.webp)

[Projekt öffnen](https://velxio.dev/example/uno-temperature-fan-3d).
Arduino Uno, ein DHT22, ein Potentiometer, ein Lüfter hinter einem MOSFET, ein LCD 16x2 mit I2C, eine LED.

Zwei Glühbirnen heizen die Luft in einer transparenten Box, und der Drehknopf stellt die gewünschte Temperatur darin ein. Je wärmer die Box ist, desto schneller bläst der Lüfter die Luft hinaus, und nahe am Ziel steht er still.

- **In der Szene:** Drehen Sie den Knopf mit der Maus, schalten Sie jede Glühbirne einzeln oder ändern Sie die Außentemperatur. Ein Lüfter erzeugt keine Kälte: An einem heißen Tag bringt er die Hitze herein.
- **Zum Ändern:** `START` und `FULL`, um wie viele Grad zu warm es sein muss, damit der Lüfter startet und auf volle Drehzahl geht.

### Gas- und Brandalarm

![Eine Gasflasche, ein Kupferrohr mit einem von einem Servo gedrehten Ventil, ein Brenner und ein Abluftlüfter, neben dem Arduino](../../../../assets/docs/worlds/place-kitchen.webp)

[Projekt öffnen](https://velxio.dev/example/uno-gas-fire-kitchen-3d).
Arduino Uno, ein Gassensor, ein Flammensensor, ein Servo, ein Lüfter hinter einem MOSFET, ein Summer, zwei LEDs.

Wenn Gas austritt, schließt der Servo das Ventil, der Lüfter reinigt die Luft und der Summer ertönt. Das Gas kommt erst zurück, wenn die Luft eine Weile sauber war.

- **In der Szene:** Lassen Sie Gas ohne Flamme austreten, zünden Sie den Herd an oder setzen Sie ein Tuch in Brand und vergleichen Sie, was die beiden Sensoren messen.
- **Zum Ändern:** `GAS_ALARM` und `FIRE_ALARM`, und sehen Sie, was passiert, wenn sie zu nah am Normalwert liegen.

Dies ist eine Lektion über Sensoren. Echtes Gas benötigt einen zertifizierten Melder.

### Türschloss mit Tastenfeld

![Eine Holzkiste mit einer Taschenuhr hinter ihrem Fenster, ein Servo hält den Riegel der Tür, neben dem Tastenfeld und dem LCD](../../../../assets/docs/worlds/place-door.webp)

[Projekt öffnen](https://velxio.dev/example/uno-keypad-door-lock-3d).
Arduino Uno, ein 4x4-Tastenfeld, ein LCD 16x2 mit I2C, ein Servo, zwei LEDs, ein Summer.

Die vier richtigen Ziffern ziehen den Riegel der Kiste für fünf Sekunden zurück. Nach drei falschen Codes verweigert das Schloss eine Weile.

- **In der Szene:** Klicken Sie auf die Tasten und drücken Sie die Tür. Der Code steht auf dem gelben Zettel. Ein Fremder probiert die Codes, die Menschen am häufigsten verwenden.
- **Zum Ändern:** `CODE`, `OPEN_TIME`, wie lange der Riegel zurückgezogen bleibt, und `MOST_WRONG`, wie viele falsche Codes nötig sind, bis das Schloss verweigert.

### Nachtalarm

![Ein aufgeschnittenes Modellhaus, eine Figur an seiner Tür vor dem HC-SR04 und eine darüber leuchtende rote LED, neben dem ESP32](../../../../assets/docs/worlds/place-alarm.webp)

[Projekt öffnen](https://velxio.dev/example/esp32-night-alarm-3d).
ESP32, ein PIR-Sensor, ein HC-SR04, ein Taster, zwei LEDs, ein Summer.

Die Taste scharf schaltet den Alarm und lässt fünf Sekunden Zeit, hinauszugehen. Danach überwacht der HC-SR04 die Haustür und der PIR-Sensor das Wohnzimmer. Wer durch die Tür hereinkommt, hat fünf Sekunden, die Taste zu drücken, denn es könnte der Besitzer sein. Wer sich im Wohnzimmer bewegt, ist auf einem anderen Weg hereingekommen, und die Sirene ertönt sofort.

- **In der Szene:** Schicken Sie einen Dieb durch die Tür oder durch das Fenster und bringen Sie den Besitzer nach Hause. Drücken Sie die Taste, während der Besitzer außer Haus ist, schicken Sie einen Dieb und sehen Sie, wie der Diamant verschwindet.
- **Zum Ändern:** `EXIT_TIME` und `ENTRY_TIME`, die Zeit zum Gehen und zum Drücken der Taste, sowie `IN_THE_DOOR`, wie nah jemand sein muss, um zu zählen.

### Smarter Papierkorb

![Ein Papierkorb mit einem von einem Servo angehobenen offenen Deckel, eine Papierkugel fällt hinein](../../../../assets/docs/worlds/place-bin.webp)

[Projekt öffnen](https://velxio.dev/example/uno-smart-bin-3d).
Arduino Uno, zwei HC-SR04, ein Servo, ein Taster, ein Summer, zwei LEDs.

Ein HC-SR04 an der Vorderseite erkennt, wer kommt, und der Servo hebt den Deckel. Der andere unter dem Deckel misst, wie hoch das Papier steht. Wenn der Korb voll ist, bleibt der Deckel zu.

- **In der Szene:** Werfen Sie Papier mit den Schaltflächen oder ziehen Sie selbst eine Kugel über den Korb. Wenn der Deckel nicht aufgeht, bleibt sie auf dem Tisch, bis Sie den Korb leeren.
- **Zum Ändern:** `SOMEBODY`, die Entfernung, die den Deckel öffnet, und `BIN_FULL`.

### Radar

![Ein Abstandssensor dreht sich auf einem Servo über einer auf den Tisch gedruckten Skala, mit einer Tasse, einer Dose und einer Kiste darum herum](../../../../assets/docs/worlds/place-radar.webp)

[Projekt öffnen](https://velxio.dev/example/esp32-radar-3d).
ESP32, ein HC-SR04 auf einem Servo, ein OLED-Display, eine LED, ein Summer.

Der Servo dreht den HC-SR04 von einer Seite zur anderen, und das OLED-Display zeichnet, was er findet. Näher als 7 cm lösen die LED und der Summer Alarm aus.

- **In der Szene:** Ziehen Sie die Tasse, die Kiste und die Dose über das Papier und vergleichen Sie seine Skala mit dem Bildschirm, oder lassen Sie die Spielzeugautos sich an das Radar heranschleichen. Es kennt nur, was sein Strahl überstreicht.
- **Zum Ändern:** `TOO_NEAR`, die Größe der Schritte (`STEP`) und wie lange der Servo für jeden Schritt Zeit hat (`SETTLE`).

## Wasser und Pflanzen

### Gewächshaus

![Ein Modellgewächshaus mit Tomatenpflanzen, sein von einem Servo angehobenes Dach, eine Pumpe in einem Glas Wasser und der ESP32](../../../../assets/docs/worlds/place-farm.webp)

[Projekt öffnen](https://velxio.dev/example/esp32-smart-farm-3d).
ESP32, ein Bodenfeuchtigkeitssensor, ein DHT22, eine Pumpe hinter einem Transistor, ein Servo, ein OLED-Display, eine LED.

Die Pumpe bewässert das Beet, wenn die Erde trocken ist, und der Servo öffnet das Dach, wenn die Luft heiß ist.

- **In der Szene:** Bewegen Sie die Sonne auf einen heißen Mittag, lassen Sie es durch das offene Dach regnen oder gießen Sie von Hand. Pflanzen ohne Wasser lassen die Blätter hängen und vertrocknen, und ein überflutetes Beet lässt sie ertrinken.
- **Zum Ändern:** `START_WATER` und `STOP_WATER`. Bringen Sie sie nah zusammen und beobachten Sie, wie oft die Pumpe startet.

### Wassertank

![Ein klarer Tank über einer Holzkiste, ein Schlauch von der Pumpe im Brunnen und drei LEDs für voll, gut und niedrig](../../../../assets/docs/worlds/place-tank.webp)

[Projekt öffnen](https://velxio.dev/example/esp32-water-tank-3d).
ESP32, ein HC-SR04, eine Pumpe hinter einem Transistor, drei LEDs, ein Taster, ein Summer.

Der HC-SR04 blickt auf das Wasser hinunter, und das Programm füllt den Tank zwischen zwei Grenzwerten. Wenn die Pumpe läuft und das Wasser nicht steigt, stoppt sie, lässt den Summer ertönen und wartet auf die Taste.

- **In der Szene:** Öffnen Sie den Wasserhahn oder trocknen Sie den Brunnen aus.
- **Zum Ändern:** `START_FILL` und `STOP_FILL`, sowie wie lange die Pumpe Zeit hat, das Wasser steigen zu lassen (`MUST_RISE_IN`).

## Wie ein Prototyp geschrieben wird

Die World jedes Projekts ist ein Ordner. `world.html` ist kurz, und der Rest liegt in `world/`, eine kleine Datei für jede Sache:

| Datei | Was darin steht |
| --- | --- |
| `sketch.ino` | Die Firmware. Sie weiß nichts von der Szene |
| `world.html` | Die Seite: ein paar Zeilen, die `world/main.js` laden |
| `world/main.js` | Die Namen der Teile, wo jedes steht, die Schaltflächen und was in jedem Schritt passiert |
| `world/circuit.js` | Was die Schaltung sagt und hört, nach den Namen der Teile auf der Arbeitsfläche |
| `world/bench.js` | Legt das Board, das Steckbrett, die Teile und die Drähte der Schaltung auf den Tisch |
| `world/parts.js` | Die Modelle der realen Teile, nach Namen |
| `world/print.js` | Das Papier unter allem, mit den darauf gedruckten Namen |
| `world/stage.js`, `world/panel.js` | Die Kamera und das Licht; die Schaltflächen und die Zahlen über der Szene |
| Die übrigen | Jeweils eine Sache: `sonar.js` zeigt, was ein HC-SR04 sieht, `tank.js` ist der Tank, `car.js` das Auto |

Sie legen keinen Draht von Hand. `main.js` sagt, wo das Board, das Steckbrett und die Sensoren stehen, und `bench.js` liest die Schaltung aus Ihrer Arbeitsfläche und verbindet sie. Ändern Sie die Schaltung, und der Tisch folgt. Das stammt aus dem Parkplatzprojekt:

```js
const bench = await createBench(stage, {
  y: 6,                                     // the top of the table
  places: {
    board: { x: -203, z: -10 },
    breadboard: { x: -106, z: -10 },
    lcd: { x: -160, z: -92 },
    sonarGate: { x: 34, z: 40, turn: -62 },
  },
});
```

`lcd` und `sonarGate` sind die Namen der Teile auf der Arbeitsfläche. Alles wird in Millimetern von der Mitte des Tisches aus angegeben: `x` nach rechts, `z` zu Ihnen hin, `y` nach oben. `turn` ist in Grad. Ein Teil ohne eigenen Platz kommt auf das Steckbrett, wenn es eingesteckt werden kann, andernfalls daneben.

Wenn Sie die Szene auf eine eigene Schaltung übertragen, in der die Teile andere Namen haben, ändern Sie diese oben in `main.js`. Wenn ein Teil fehlt, nennt das Panel der Szene, welches.

Wie eine World mit der Schaltung spricht, steht in [Eigene World schreiben](/docs/de/worlds/write-your-own/).

## Bitten Sie Velxio AI um eine

In [**Auto**](/docs/de/ai/agent-mode/) sagen Sie, was Sie brauchen, zum Beispiel *einen Parkplatz mit einer Schranke und einem Arduino Uno*. Velxio AI beginnt mit dem fertigen Projekt: Es bringt die Schaltung und ihr Programm mit und sagt Ihnen, dass es dafür eine World gibt.

Die World kommt, wann Sie sie wollen. Sagen Sie *in 3D* in Ihrer Anfrage oder später *fügen Sie die 3D-World hinzu*, und die Szene wird der Schaltung auf Ihrer Arbeitsfläche hinzugefügt, die bleibt, wie sie ist.

Sie können auch Änderungen an der Szene anfragen: Sagen Sie, was Sie sehen möchten, und es bearbeitet die eine Datei, die es enthält.
