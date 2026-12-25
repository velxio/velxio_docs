---
title: Build a scene with velxio/bench
description: Put your circuit on a table in 3D, with the real board, parts and wires, and make things of your own move with it. One import, nothing to copy.
sidebar:
  order: 4.5
---

`velxio/bench` is the library under the [everyday projects](/docs/worlds/places/)
of the gallery. It puts the circuit of your canvas on a table: the board, the
breadboard, the parts and the wires, at their real size, each one doing what
the circuit does. It has the rest of a scene too: the camera and the light, a
panel with buttons, sensors that measure what stands in front of them, and
[models](#the-models) of parts, cars and people.

You import it by its name and write only what is yours. Velxio puts the library
in the page: there is nothing to install, and nothing to copy into the project.

```js
import { createStage, createBench } from 'velxio/bench';
```

This page builds a small gate. A car comes, an HC-SR04 sees it, and a servo lifts
the bar. It takes some JavaScript. To have the assistant write it, see
[Ask Velxio AI for one](/docs/worlds/places/#ask-velxio-ai-for-one).

![A blue model car in front of a distance sensor, and a wooden bar that a servo has lifted, beside the Arduino and the breadboard](../../../assets/docs/worlds/bench-gate.webp)

## The circuit

An Arduino Uno, a servo with its signal on pin 9, and an HC-SR04 with TRIG on
pin 2 and ECHO on pin 3. Both get 5V and GND. The sketch knows nothing of the
scene:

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

## The page

With **New file**, in the board's file list, make `world.html`. It is only the
frame, and it stays like this. The library draws in `scene` and writes its small
labels in `tags`, so keep those two.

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

## The circuit on the table

The scene is in the folder `world/`. Make a file with the name `world/main.js`:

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

Press **3D** and then **Run**: your circuit is on the table. Move the slider
**Distance** below 5 cm, and the servo turns, on the table and on the canvas.
You placed no board and no wire: `createBench` reads the circuit from the canvas,
and when you change it there the table follows.

- **Everything is in millimetres**: `x` to the right, `z` towards you, `y` up.
- **`places` says where a part stands.** Leave it out and the part stands with the
  others: in the breadboard if it can be plugged in, and beside it if not.
- **`turn` turns a part on the table, in degrees**, and `tip` and `roll` lay it down.
  The servo lies on its side here, so that its arm goes up and down. `y` is then how
  high its middle is: half its width, and it rests on the base. With `y` alone a part
  rests that high and faces as on the table: for a sensor on a shelf, the top of the
  shelf.
- **The names are yours when there is one part of a kind.** With `kind: 'servo'`
  the only servo of the canvas takes that place. When there are two, name each
  place after the id of its part. This line writes the ids in the console of your
  browser:

  ```js
  for (const p of velxio.parts) console.log(p.id, p.type);
  ```

## A first thing that moves

A thing you hang on the horn of the servo turns with it. Put each thing in a file
of its own, so that every file stays short. This one is `world/gate.js`:

```js title="world/gate.js"
import { slab, STUFF } from 'velxio/bench';

export function hangBar(servo) {
  // 64 mm long, 3 thick and 6 high, along the horn.
  const bar = slab(64, 3, 6, STUFF.wood);
  bar.position.set(36, 4, 0);
  servo.node('horn').add(bar);
}
```

And these lines go at the end of `world/main.js`. An `import` may stand anywhere in
a file:

```js title="world/main.js, at the end"
import { hangBar } from './gate.js';

const gate = bench.part('gate');
hangBar(gate);
```

The bar lies across the road at 0 degrees and stands up at 90.

## A sensor that sees it

Now something for the HC-SR04 to see. The car drives up to the gate and waits
there.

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

The slider is gone from the panel by itself: now the scene says how far it is.

`everyStep` runs on the clock of the board, in short steps, while the program
runs. So the scene and the sketch share one time, also on a slow computer.

It is the circuit that opens the gate, not the scene. Take the wire of TRIG out on
the canvas: the sketch hears nothing, the bar stays down and the car waits.

## What the library gives

| Name | What it is for |
| --- | --- |
| `createStage({ height, look, turnMost })` | The light, the camera and the drawing. `height` is the tallest thing of your scene. In a tall window the camera looks more from the left; `turnMost: 0` keeps it in front |
| `createBench(stage, { y, right, places, keepOff })` | The circuit of the canvas on the table. `right` is where the electronics end, `keepOff` a list of `[x0, x1, z0, z1]` where no wire may lie |
| `createBase(stage, bench, { y, width, depth, notes, draw })` | The printed board under it all, which grows with the circuit. `notes` are names: `{ x, z, text, small }`. `draw` paints it, in millimetres |
| `createPrint({ width, depth, high, notes, draw })` | A printed board of one size, with 0, 0 in its middle. The projects of the gallery stand on one |
| `createPanel(title)` | What is written over the scene: values, buttons, sliders and a note |
| `createByHand(stage, bench, panel, { except })` | A slider for each sensor that your scene does not feed, and a button for a PIR sensor or a card reader |
| `createReadout(panel, { except })` | A line for what the program drives: LEDs, servos, motors, buzzers, relays |
| `everyStep(fn)`, `onStart(fn)`, `onPower(fn)` | A step of the board's clock; the program starts from the beginning; Run and Stop |
| `circuit` | The parts by their names: `angle` of a servo, `lit` for an LED, `drive` of a motor, `sounds` for a buzzer, `turned` for a knob, `press` and `release` for a pushbutton, and `tell` to set any sensor |
| `sonar(stage, bench, name)` | What an HC-SR04 hears: `measure(things)` of all that can stand before it, or `hears(mm)` when you know the distance |
| `sense(stage, bench, kind, name)` | The value of another sensor: `feels(value)`. `kind` is `light`, `climate`, `soil`, `gas`, `ppm`, `flame`, `water` or `tilt` |
| `motion(stage, bench, name, { reach })` | A PIR sensor, which watches where its part looks: `sees(moving, dt)` in every step, `covers(x, z)` for what is in front of it |
| `part(name, { x, y, z, turn, tip, roll })` | A [model](#the-models) |
| `slab`, `rod`, `sheet`, `outline`, `crate`, `block` | A block, a round bar, a sheet cut to a shape, its shape, a box made of sheets, a plain dark block |
| `STUFF` | What things are made of: `wood`, `card`, `white`, `black`, `steel`, `brass`, `copper`, `clear` |
| `createRoute(points, radius)` | A way with round corners, of 30 mm if you say nothing: `place(thing, distance, long)` puts something on it that is `long` millimetres long (40) |

- **`stage`** has `add`, `remove` and `redraw`, `onClick(thing, fn)`,
  `onDrag(thing, { move })`, `tag(x, y, z)` for words over a thing,
  `fly({ at, look })` for the camera and `daylight(level)`, from 1, the day, to 0,
  the night.
- **`panel`** has `value(name)`, which gives a function that changes the value,
  `button(label, key, fn)`, `slider(label, { from, to, value }, fn)` and
  `say(text, seconds)`.
- **`bench.part(name)`** has `angle()` and `speed()`, `node(name)` to hang things on,
  `foot` to move the part, and `paint(material, color)`.
- **The panel speaks your language** with `words`, the last argument of `createPanel`:
  `createPanel('Puerta', { words: { Distance: 'Distancia', quiet: 'en silencio' } })`. The
  sliders of `createByHand`, the lines of `createReadout` and the labels over the
  sensors use them too.

The scene is made with [three.js](https://threejs.org), and so can yours be. In a
World that uses the library, `import * as THREE from 'three'` works as it is.

## The models

Each one is a real part, at its real size: `x` by `y` by `z`. `part('servo-sg90')`
gives you one more of them. For the parts of your circuit you call nothing:
`createBench` takes the right model for each.

| Model | Part of the circuit, and its pieces for `node()` | Size in mm |
| --- | --- | --- |
| `arduino-uno` | Arduino Uno | 73x13x53 |
| `esp32-devkit-v1` | ESP32 DevKit V1 | 53x7x28 |
| `breadboard-400` | Breadboard | 83x9x55 |
| `servo-sg90` | Servo: `horn` | 32x33x12 |
| `motor-130` | DC motor: `shaft` | 38x17x20 |
| `mini-pump` | DC motor with `model: 'mini-pump'` in its place: `shaft` | 64x33x24 |
| `led-5mm` | LED: `lens` | 6x14x6 |
| `buzzer` | Buzzer | 12x11x12 |
| `lcd1602-i2c` | LCD 16x2 with I2C: `glass` | 82x17x36 |
| `oled-ssd1306` | OLED SSD1306 with 4 pins: `glass` | 27x5x37 |
| `hc-sr04` | HC-SR04 distance sensor | 45x15x29 |
| `pir-hc-sr501` | PIR motion sensor | 32x24x32 |
| `dht22` | DHT22 | 15x27x8 |
| `ldr-module` | Light sensor module | 39x8x15 |
| `gas-mq2` | Gas sensor (MQ-2) | 37x23x20 |
| `flame-module` | Flame sensor | 48x7x15 |
| `soil-moisture-grove` | Soil moisture sensor (Grove) | 24x7x60 |
| `push-button-12mm` | Pushbutton: `cap` | 13x13x13 |
| `potentiometer` | Potentiometer: `knob` | 17x21x25 |
| `keypad-4x4` | Membrane keypad 4x4: `key_1` to `key_9`, `key_0`, `key_A` to `key_D`, `key_star`, `key_hash` | 69x4x161 |
| `resistor` | Resistor, with the bands of its value | 11x3x2 |
| `diode-1n4007` | Diode | 11x3x3 |
| `transistor-to92` | Transistor | 6x10x4 |
| `mosfet-to220` | MOSFET | 10x21x5 |

The HC-SR04 and the two screens lie on their back, as `part()` gives them. On the
table of your circuit they stand. A board or a part with no model is a plain block
with its name there, and the rest goes on.

These are for the scene:

| Model | What it is, and its colours for `paint()` | Size in mm |
| --- | --- | --- |
| `model-car-hatch` | A model car, a small one: `paint`, `window` | 67x23x31 |
| `model-car-sedan` | A model car, a saloon: `paint`, `window` | 69x22x31 |
| `model-car-van` | A model van: `paint`, `window` | 68x31x32 |
| `model-person-standing` | A figure that stands: `matte` | 21x71x17 |
| `model-person-walking` | A figure that walks: `matte` | 18x69x38 |
| `model-person-sitting` | A figure that sits: `matte` | 24x57x31 |
| `model-person-reaching` | A figure that reaches out: `matte` | 20x72x36 |
| `model-child-walking` | A child that walks: `matte` | 15x49x27 |
| `fan-blade-75` | The blades of a fan, for the `shaft` of a motor: `plastic` | 14x75x75 |
| `desk-robot` | A robot for the desk, with an ESP32 and a screen inside: `plastic`, `parts` | 58x117x69 |

## Go on from here

- **Look at a finished scene.** The [everyday projects](/docs/worlds/places/) are
  written this way, with one short file for each thing. Open one and read its
  `world/main.js` first.
- **Take a thing with you.** The barrier, the pump or the people of a project are a
  file in its folder. Copy it into the `world/` of yours.
- **An older project** may have a copy of the library in `world/bench/`. It goes on
  working, and you do not have to change it.

A World can have up to 40 files in its folder: see
[A World in several files](/docs/worlds/write-your-own/#a-world-in-several-files).
