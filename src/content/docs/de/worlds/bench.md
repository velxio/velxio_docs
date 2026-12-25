---
title: Eine Szene mit velxio/bench bauen
description: Stellen Sie Ihren Schaltkreis in 3D auf einen Tisch, mit der echten Platine, den Bauteilen und Drähten, und lassen Sie eigene Dinge sich damit bewegen. Ein Import, nichts zu kopieren.
sidebar:
  order: 4.5
---

`velxio/bench` ist die Bibliothek hinter den [Alltagsprojekten](/docs/de/worlds/places/)
der Galerie. Sie stellt den Schaltkreis Ihrer Zeichenfläche auf einen Tisch: die
Platine, das Steckbrett, die Bauteile und die Drähte, in ihrer echten Größe, und
jedes davon tut, was der Schaltkreis tut. Sie enthält auch den Rest einer Szene:
die Kamera und das Licht, ein Bedienfeld mit Schaltflächen, Sensoren, die messen,
was vor ihnen steht, und [Modelle](#the-models) von Bauteilen, Autos und Personen.

Sie importieren sie über ihren Namen und schreiben nur das, was zu Ihnen gehört.
Velxio legt die Bibliothek in die Seite: Es gibt nichts zu installieren und nichts
in das Projekt zu kopieren.

```js
import { createStage, createBench } from 'velxio/bench';
```

Diese Seite baut eine kleine Schranke. Ein Auto kommt, ein HC-SR04 sieht es und
ein Servo hebt den Balken an. Dafür braucht es etwas JavaScript. Wenn der
Assistent dies schreiben soll, siehe
[Velxio AI darum bitten](/docs/de/worlds/places/#ask-velxio-ai-for-one).

![Ein blaues Modellauto vor einem Abstandssensor und ein hölzerner Balken, den ein Servo angehoben hat, neben dem Arduino und dem Steckbrett](../../../../assets/docs/worlds/bench-gate.webp)

## Die Schaltung

Ein Arduino Uno, ein Servo mit seinem Signal an Pin 9 und ein HC-SR04 mit TRIG an
Pin 2 und ECHO an Pin 3. Beide erhalten 5V und GND. Der Sketch weiß nichts von der
Szene:

```cpp title="sketch.ino"
#include <Servo.h>

const int TRIG = 2, ECHO = 3;
Servo gate;

float distanceCm() {
  digitalWrite(TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG, LOW);
  return pulseIn(ECHO, HIGH, 30000) / 58.0;   // 0: no echo
}

void setup() {
  pinMode(TRIG, OUTPUT);
  pinMode(ECHO, INPUT);
  gate.attach(9);
  gate.write(0);
}

void loop() {
  float cm = distanceCm();
  gate.write(cm > 0 && cm < 5 ? 90 : 0);
  delay(200);
}
```

## Die Seite

Erstellen Sie mit **New file** (Neue Datei) in der Dateiliste der Platine die Datei
`world.html`. Sie ist nur der Rahmen und bleibt so. Die Bibliothek zeichnet in
`scene` und schreibt ihre kleinen Beschriftungen in `tags`, behalten Sie diese
beiden also bei.

```html title="world.html"
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Gate</title>
<style>
  html, body {
    margin: 0; height: 100%; overflow: hidden;
    color: #e6edf3; background: #1b1f26;
    font: 12px/1.5 system-ui, sans-serif;
  }
  body.light { color: #1f2328; background: #ccd4dc; }
  #scene, #tags { position: absolute; inset: 0; overflow: hidden; }
  #scene { width: 100%; height: 100%; }
  #tags { pointer-events: none; }
</style>
</head>
<body>
<canvas id="scene"></canvas>
<div id="tags"></div>
<script type="module" src="world/main.js"></script>
</body>
</html>
```

## Die Schaltung auf dem Tisch

Die Szene befindet sich im Ordner `world/`. Erstellen Sie eine Datei mit dem Namen
`world/main.js`:

```js title="world/main.js"
import {
  createBase, createBench, createByHand, createPanel, createReadout,
  createStage,
} from 'velxio/bench';

const Y = 6;           // the top of the base: everything stands on it
const ROAD = 40;       // the middle of the road
// The room for your scene: x from 0 to 240, z from -70 to 70.
const WIDE = 240, DEEP = 140;

// The tallest thing is the bar when it is up.
const stage = createStage({ height: 100 });
const panel = createPanel('Gate');

const bench = await createBench(stage, {
  y: Y,
  // The board and the breadboard stand on the left of x = 0,
  right: 0,
  // and these two in the scene. The servo lies on its side.
  places: {
    sonar: { x: 116, z: -25, kind: 'hc-sr04' },
    gate: { x: 170, y: 16, z: 0, roll: 90, kind: 'servo' },
  },
  // No wire lies on the road.
  keepOff: [[0, WIDE, ROAD - 22, ROAD + 22]],
});
createBase(stage, bench, {
  y: Y, width: WIDE, depth: DEEP,
  draw(c) {
    c.fillStyle = '#5b626b';
    c.fillRect(0, ROAD - 22, WIDE, 44);
  },
});

// A slider for each sensor, and a line for what the program drives.
createByHand(stage, bench, panel);
createReadout(panel);
```

Drücken Sie **3D** und dann **Run** (Ausführen): Ihre Schaltung steht auf dem
Tisch. Verschieben Sie den Regler **Distance** (Abstand) unter 5 cm, und der
Servo dreht sich, auf dem Tisch und auf der Zeichenfläche. Sie haben weder eine
Platine noch einen Draht platziert: `createBench` liest die Schaltung aus der
Zeichenfläche, und wenn Sie sie dort ändern, folgt der Tisch.

- **Alles ist in Millimetern**: `x` nach rechts, `z` zu Ihnen hin, `y` nach oben.
- **`places` gibt an, wo ein Bauteil steht.** Lassen Sie es weg, steht das Bauteil
  bei den anderen: im Steckbrett, wenn es eingesteckt werden kann, und daneben,
  wenn nicht.
- **`turn` dreht ein Bauteil auf dem Tisch, in Grad**, und `tip` und `roll` legen es
  hin. Der Servo liegt hier auf der Seite, sodass sich sein Arm nach oben und unten
  bewegt. `y` ist dann, wie hoch seine Mitte ist: die Hälfte seiner Breite, und er
  ruht auf der Grundplatte. Mit `y` allein ruht ein Bauteil in dieser Höhe und ist
  so ausgerichtet wie auf dem Tisch: Für einen Sensor auf einem Regal ist das die
  Oberkante des Regals.
- **Die Namen sind Ihre, wenn es nur ein Bauteil einer Art gibt.** Mit
  `kind: 'servo'` nimmt der einzige Servo der Zeichenfläche diesen Platz ein. Wenn
  es zwei gibt, benennen Sie jeden Platz nach der ID seines Bauteils. Diese Zeile
  schreibt die IDs in die Konsole Ihres Browsers:

  ```js
  for (const p of velxio.parts) console.log(p.id, p.type);
  ```

## Ein erstes Ding, das sich bewegt

Ein Ding, das Sie an das Horn des Servos hängen, dreht sich mit ihm. Legen Sie
jedes Ding in eine eigene Datei, damit jede Datei kurz bleibt. Diese hier ist
`world/gate.js`:

```js title="world/gate.js"
import { slab, STUFF } from 'velxio/bench';

export function hangBar(servo) {
  // 64 mm long, 3 thick and 6 high, along the horn.
  const bar = slab(64, 3, 6, STUFF.wood);
  bar.position.set(36, 4, 0);
  servo.node('horn').add(bar);
}
```

Und diese Zeilen kommen ans Ende von `world/main.js`. Ein `import` darf überall in
einer Datei stehen:

```js title="world/main.js, at the end"
import { hangBar } from './gate.js';

const gate = bench.part('gate');
hangBar(gate);
```

Der Balken liegt bei 0 Grad quer über der Straße und steht bei 90 Grad aufrecht.

## Ein Sensor, der es sieht

Nun etwas, das der HC-SR04 sehen kann. Das Auto fährt bis zur Schranke und wartet
dort.

```js title="world/car.js"
import { part } from 'velxio/bench';

const FAST = 90;       // millimetres a second

export async function createCar({ from, stop, to, z, y }) {
  const model = await part('model-car-hatch', { x: from, y, z });
  model.paint('paint', '#1f5fae');
  return {
    model,
    back() { model.position.x = from; },
    drive(dt, open) {
      const before = model.position.x, x = before + FAST * dt;
      // It waits when the gate is shut.
      if (before <= stop && x > stop && !open) return;
      model.position.x = x < to ? x : from;
    },
  };
}
```

```js title="world/main.js, at the end"
import { everyStep, onStart, sonar } from 'velxio/bench';
import { createCar } from './car.js';

const car = await createCar({
  from: 34, stop: 95, to: 206, z: ROAD, y: Y,
});
stage.add(car.model);
const eye = sonar(stage, bench, 'sonar');

everyStep((dt) => {
  // The circuit opens the gate, and the car passes.
  car.drive(dt, gate.angle() > 80);
  // The car is what the sensor measures.
  eye.measure([car.model]);
  stage.redraw();
});
onStart(car.back);
```

Der Regler ist von selbst aus dem Bedienfeld verschwunden: Jetzt sagt die Szene,
wie weit es entfernt ist.

`everyStep` läuft mit dem Takt der Platine in kurzen Schritten, während das
Programm läuft. So teilen sich Szene und Sketch eine Zeit, auch auf einem
langsamen Computer.

Es ist die Schaltung, die die Schranke öffnet, nicht die Szene. Entfernen Sie den
Draht von TRIG auf der Zeichenfläche: Der Sketch hört nichts, der Balken bleibt
unten und das Auto wartet.

## Was die Bibliothek bietet

| Name | Wofür es gedacht ist |
| --- | --- |
| `createStage({ height, look, turnMost })` | Licht, Kamera und Zeichnung. `height` ist das höchste Ding Ihrer Szene. In einem hohen Fenster schaut die Kamera stärker von links; `turnMost: 0` hält sie frontal |
| `createBench(stage, { y, right, places, keepOff })` | Der Schaltkreis der Zeichenfläche auf dem Tisch. `right` ist die Stelle, an der die Elektronik endet, `keepOff` eine Liste von `[x0, x1, z0, z1]`, wo kein Draht liegen darf |
| `createBase(stage, bench, { y, width, depth, notes, draw })` | Die gedruckte Grundplatte unter allem, die mit der Schaltung mitwächst. `notes` sind Beschriftungen: `{ x, z, text, small }`. `draw` malt sie, in Millimetern |
| `createPrint({ width, depth, high, notes, draw })` | Eine gedruckte Platte fester Größe, mit 0, 0 in ihrer Mitte. Die Projekte der Galerie stehen auf einer solchen |
| `createPanel(title)` | Was über die Szene geschrieben wird: Werte, Schaltflächen, Regler und ein Hinweis |
| `createByHand(stage, bench, panel, { except })` | Ein Regler für jeden Sensor, den Ihre Szene nicht mit Werten versorgt, und eine Schaltfläche für einen PIR-Sensor oder einen Kartenleser |
| `createReadout(panel, { except })` | Eine Zeile für das, was das Programm ansteuert: LEDs, Servos, Motoren, Summer, Relais |
| `everyStep(fn)`, `onStart(fn)`, `onPower(fn)` | Ein Schritt im Takt der Platine; das Programm startet von Anfang an; Run und Stop |
| `circuit` | Die Bauteile bei ihren Namen: `angle` eines Servos, `lit` für eine LED, `drive` eines Motors, `sounds` für einen Summer, `turned` für einen Drehknopf, `press` und `release` für einen Taster und `tell`, um einen beliebigen Sensor einzustellen |
| `sonar(stage, bench, name)` | Was ein HC-SR04 hört: `measure(things)` von allem, was vor ihm stehen kann, oder `hears(mm)`, wenn Sie den Abstand kennen |
| `sense(stage, bench, kind, name)` | Der Wert eines anderen Sensors: `feels(value)`. `kind` ist `light`, `climate`, `soil`, `gas`, `ppm`, `flame`, `water` oder `tilt` |
| `motion(stage, bench, name, { reach })` | Ein PIR-Sensor, der beobachtet, wohin sein Bauteil blickt: `sees(moving, dt)` in jedem Schritt, `covers(x, z)` für das, was vor ihm ist |
| `part(name, { x, y, z, turn, tip, roll })` | Ein [Modell](#the-models) |
| `slab`, `rod`, `sheet`, `outline`, `crate`, `block` | Ein Block, ein runder Stab, eine auf eine Form zugeschnittene Platte, ihre Form, eine Kiste aus Platten, ein schlichter dunkler Block |
| `STUFF` | Woraus Dinge gemacht sind: `wood`, `card`, `white`, `black`, `steel`, `brass`, `copper`, `clear` |
| `createRoute(points, radius)` | Ein Weg mit runden Ecken, 30 mm, wenn Sie nichts angeben: `place(thing, distance, long)` setzt etwas darauf, das `long` Millimeter lang ist (40) |

- **`stage`** hat `add`, `remove` und `redraw`, `onClick(thing, fn)`,
  `onDrag(thing, { move })`, `tag(x, y, z)` für Wörter über einem Ding,
  `fly({ at, look })` für die Kamera und `daylight(level)`, von 1, dem Tag, bis 0,
  der Nacht.
- **`panel`** hat `value(name)`, was eine Funktion liefert, die den Wert ändert,
  `button(label, key, fn)`, `slider(label, { from, to, value }, fn)` und
  `say(text, seconds)`.
- **`bench.part(name)`** hat `angle()` und `speed()`, `node(name)`, um Dinge daran
  zu hängen, `foot`, um das Bauteil zu verschieben, und `paint(material, color)`.
- **Das Bedienfeld spricht Ihre Sprache** mit `words`, dem letzten Argument von
  `createPanel`: `createPanel('Puerta', { words: { Distance: 'Distancia', quiet: 'en silencio' } })`.
  Die Regler von `createByHand`, die Zeilen von `createReadout` und die
  Beschriftungen über den Sensoren verwenden sie ebenfalls.

Die Szene wird mit [three.js](https://threejs.org) erstellt, und Ihre kann es auch
sein. In einer World, die die Bibliothek verwendet, funktioniert
`import * as THREE from 'three'` unverändert.

## Die Modelle

Jedes ist ein echtes Bauteil in seiner echten Größe: `x` mal `y` mal `z`.
`part('servo-sg90')` liefert Ihnen ein weiteres davon. Für die Bauteile Ihrer
Schaltung rufen Sie nichts auf: `createBench` nimmt für jedes das richtige Modell.

| Modell | Bauteil der Schaltung und seine Teile für `node()` | Größe in mm |
| --- | --- | --- |
| `arduino-uno` | Arduino Uno | 73x13x53 |
| `esp32-devkit-v1` | ESP32 DevKit V1 | 53x7x28 |
| `breadboard-400` | Steckbrett | 83x9x55 |
| `servo-sg90` | Servo: `horn` | 32x33x12 |
| `motor-130` | Gleichstrommotor: `shaft` | 38x17x20 |
| `mini-pump` | Gleichstrommotor mit `model: 'mini-pump'` an seinem Platz: `shaft` | 64x33x24 |
| `led-5mm` | LED: `lens` | 6x14x6 |
| `buzzer` | Summer | 12x11x12 |
| `lcd1602-i2c` | LCD 16x2 mit I2C: `glass` | 82x17x36 |
| `oled-ssd1306` | OLED SSD1306 mit 4 Pins: `glass` | 27x5x37 |
| `hc-sr04` | HC-SR04-Abstandssensor | 45x15x29 |
| `pir-hc-sr501` | PIR-Bewegungssensor | 32x24x32 |
| `dht22` | DHT22 | 15x27x8 |
| `ldr-module` | Lichtsensor-Modul | 39x8x15 |
| `gas-mq2` | Gassensor (MQ-2) | 37x23x20 |
| `flame-module` | Flammensensor | 48x7x15 |
| `soil-moisture-grove` | Bodenfeuchtesensor (Grove) | 24x7x60 |
| `push-button-12mm` | Taster: `cap` | 13x13x13 |
| `potentiometer` | Potentiometer: `knob` | 17x21x25 |
| `keypad-4x4` | Membrantastenfeld 4x4: `key_1` bis `key_9`, `key_0`, `key_A` bis `key_D`, `key_star`, `key_hash` | 69x4x161 |
| `resistor` | Widerstand mit den Farbringen für seinen Wert | 11x3x2 |
| `diode-1n4007` | Diode | 11x3x3 |
| `transistor-to92` | Transistor | 6x10x4 |
| `mosfet-to220` | MOSFET | 10x21x5 |

Der HC-SR04 und die beiden Bildschirme liegen auf dem Rücken, so wie `part()` sie
liefert. Auf dem Tisch Ihrer Schaltung stehen sie. Eine Platine oder ein Bauteil
ohne Modell ist ein schlichter Block mit seinem Namen daran, und der Rest läuft
weiter.

Diese sind für die Szene:

| Modell | Was es ist und seine Farben für `paint()` | Größe in mm |
| --- | --- | --- |
| `model-car-hatch` | Ein Modellauto, ein kleines: `paint`, `window` | 67x23x31 |
| `model-car-sedan` | Ein Modellauto, eine Limousine: `paint`, `window` | 69x22x31 |
| `model-car-van` | Ein Modelltransporter: `paint`, `window` | 68x31x32 |
| `model-person-standing` | Eine stehende Figur: `matte` | 21x71x17 |
| `model-person-walking` | Eine gehende Figur: `matte` | 18x69x38 |
| `model-person-sitting` | Eine sitzende Figur: `matte` | 24x57x31 |
| `model-person-reaching` | Eine Figur, die sich ausstreckt: `matte` | 20x72x36 |
| `model-child-walking` | Ein gehendes Kind: `matte` | 15x49x27 |
| `fan-blade-75` | Die Blätter eines Lüfters, für den `shaft` eines Motors: `plastic` | 14x75x75 |
| `desk-robot` | Ein Roboter für den Schreibtisch, mit einem ESP32 und einem Bildschirm im Inneren: `plastic`, `parts` | 58x117x69 |

## So geht es weiter

- **Schauen Sie sich eine fertige Szene an.** Die
  [Alltagsprojekte](/docs/de/worlds/places/) sind auf diese Weise geschrieben, mit
  einer kurzen Datei für jedes Ding. Öffnen Sie eines und lesen Sie zuerst seine
  `world/main.js`.
- **Nehmen Sie ein Ding mit.** Die Schranke, die Pumpe oder die Personen eines
  Projekts sind eine Datei in seinem Ordner. Kopieren Sie sie in den Ordner
  `world/` Ihres Projekts.
- **Ein älteres Projekt** kann eine Kopie der Bibliothek in `world/bench/`
  enthalten. Es funktioniert weiter, und Sie müssen es nicht ändern.

Eine World kann bis zu 40 Dateien in ihrem Ordner haben: Siehe
[Eine World in mehreren Dateien](/docs/de/worlds/write-your-own/#a-world-in-several-files).
