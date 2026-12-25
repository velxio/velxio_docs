---
title: Crea una escena con velxio/bench
description: Pon tu circuito sobre una mesa en 3D, con la placa real, los componentes y los cables, y haz que tus propias cosas se muevan con él. Una sola importación, nada que copiar.
sidebar:
  order: 4.5
---

`velxio/bench` es la biblioteca que hay bajo los [proyectos cotidianos](/docs/es/worlds/places/) de la galería. Pone el circuito de tu lienzo sobre una mesa: la placa, la breadboard, los componentes y los cables, a su tamaño real, cada uno haciendo lo que hace el circuito. También tiene el resto de una escena: la cámara y la luz, un panel con botones, sensores que miden lo que tienen delante y [modelos](#the-models) de componentes, coches y personas.

Lo importas por su nombre y escribes solo lo que es tuyo. Velxio pone la biblioteca en la página: no hay nada que instalar ni nada que copiar en el proyecto.

```js
import { createStage, createBench } from 'velxio/bench';
```

Esta página construye una pequeña barrera. Llega un coche, lo ve un HC-SR04 y un servo levanta la barra. Requiere algo de JavaScript. Para que el asistente la escriba, consulta [Pídele una a Velxio AI](/docs/es/worlds/places/#ask-velxio-ai-for-one).

![Un coche de modelismo azul delante de un sensor de distancia, y una barra de madera que un servo ha levantado, junto al Arduino y la breadboard](../../../../assets/docs/worlds/bench-gate.webp)

## El circuito

Un Arduino Uno, un servo con su señal en el pin 9 y un HC-SR04 con TRIG en el pin 2 y ECHO en el pin 3. Ambos reciben 5V y GND. El sketch no sabe nada de la escena:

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

## La página

Con **New file** (Nuevo archivo), en la lista de archivos de la placa, crea `world.html`. Es solo el marco y se queda así. La biblioteca dibuja en `scene` y escribe sus pequeñas etiquetas en `tags`, así que conserva esos dos.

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

## El circuito sobre la mesa

La escena está en la carpeta `world/`. Crea un archivo con el nombre `world/main.js`:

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

Pulsa **3D** y luego **Run** (Ejecutar): tu circuito está sobre la mesa. Mueve el deslizador **Distance** (Distancia) por debajo de 5 cm y el servo gira, en la mesa y en el lienzo. No colocaste ninguna placa ni ningún cable: `createBench` lee el circuito del lienzo y, cuando lo cambias allí, la mesa lo sigue.

- **Todo está en milímetros**: `x` hacia la derecha, `z` hacia ti, `y` hacia arriba.
- **`places` indica dónde se coloca un componente.** Si lo omites, el componente se coloca con los demás: en la breadboard si se puede enchufar, y al lado si no.
- **`turn` gira un componente sobre la mesa, en grados**, y `tip` y `roll` lo tumban. El servo aquí está de lado, para que su brazo suba y baje. Entonces `y` es la altura de su centro: la mitad de su ancho, y se apoya en la base. Con `y` solo, un componente se apoya a esa altura y se orienta como sobre la mesa: para un sensor en un estante, la parte superior del estante.
- **Los nombres son tuyos cuando hay un solo componente de un tipo.** Con `kind: 'servo'`, el único servo del lienzo ocupa ese lugar. Cuando hay dos, nombra cada lugar con el id de su componente. Esta línea escribe los id en la consola de tu navegador:

  ```js
  for (const p of velxio.parts) console.log(p.id, p.type);
  ```

## Una primera cosa que se mueve

Una cosa que cuelgas del cuerno del servo gira con él. Pon cada cosa en su propio archivo, para que todos los archivos sigan siendo cortos. Este es `world/gate.js`:

```js title="world/gate.js"
import { slab, STUFF } from 'velxio/bench';

export function hangBar(servo) {
  // 64 mm long, 3 thick and 6 high, along the horn.
  const bar = slab(64, 3, 6, STUFF.wood);
  bar.position.set(36, 4, 0);
  servo.node('horn').add(bar);
}
```

Y estas líneas van al final de `world/main.js`. Un `import` puede estar en cualquier parte de un archivo:

```js title="world/main.js, at the end"
import { hangBar } from './gate.js';

const gate = bench.part('gate');
hangBar(gate);
```

La barra cruza la calzada a 0 grados y se levanta a 90.

## Un sensor que lo ve

Ahora algo para que lo vea el HC-SR04. El coche avanza hasta la barrera y espera allí.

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

El deslizador ha desaparecido del panel por sí solo: ahora la escena dice a qué distancia está.

`everyStep` se ejecuta con el reloj de la placa, en pasos cortos, mientras el programa se ejecuta. Así, la escena y el sketch comparten un mismo tiempo, también en un ordenador lento.

Es el circuito el que abre la barrera, no la escena. Quita el cable de TRIG en el lienzo: el sketch no oye nada, la barra sigue abajo y el coche espera.

## Lo que ofrece la biblioteca

| Nombre | Para qué sirve |
| --- | --- |
| `createStage({ height, look, turnMost })` | La luz, la cámara y el dibujo. `height` es lo más alto de tu escena. En una ventana alta, la cámara mira más desde la izquierda; `turnMost: 0` la mantiene al frente |
| `createBench(stage, { y, right, places, keepOff })` | El circuito del lienzo sobre la mesa. `right` es donde terminan los componentes electrónicos, `keepOff` una lista de `[x0, x1, z0, z1]` donde no puede pasar ningún cable |
| `createBase(stage, bench, { y, width, depth, notes, draw })` | La base impresa debajo de todo, que crece con el circuito. `notes` son nombres: `{ x, z, text, small }`. `draw` la pinta, en milímetros |
| `createPrint({ width, depth, high, notes, draw })` | Una placa impresa de un tamaño, con 0, 0 en su centro. Los proyectos de la galería se apoyan en una |
| `createPanel(title)` | Lo que se escribe sobre la escena: valores, botones, deslizadores y una nota |
| `createByHand(stage, bench, panel, { except })` | Un deslizador para cada sensor que tu escena no alimenta, y un botón para un sensor PIR o un lector de tarjetas |
| `createReadout(panel, { except })` | Una línea para lo que el programa controla: LEDs, servos, motores, zumbadores, relés |
| `everyStep(fn)`, `onStart(fn)`, `onPower(fn)` | Un paso del reloj de la placa; el programa empieza desde el principio; Run y Stop |
| `circuit` | Los componentes por sus nombres: `angle` de un servo, `lit` para un LED, `drive` de un motor, `sounds` para un zumbador, `turned` para una perilla, `press` y `release` para un pulsador, y `tell` para fijar cualquier sensor |
| `sonar(stage, bench, name)` | Lo que oye un HC-SR04: `measure(things)` de todo lo que puede estar delante, o `hears(mm)` cuando conoces la distancia |
| `sense(stage, bench, kind, name)` | El valor de otro sensor: `feels(value)`. `kind` es `light`, `climate`, `soil`, `gas`, `ppm`, `flame`, `water` o `tilt` |
| `motion(stage, bench, name, { reach })` | Un sensor PIR, que vigila hacia donde mira su componente: `sees(moving, dt)` en cada paso, `covers(x, z)` para lo que tiene delante |
| `part(name, { x, y, z, turn, tip, roll })` | Un [modelo](#the-models) |
| `slab`, `rod`, `sheet`, `outline`, `crate`, `block` | Un bloque, una barra redonda, una lámina cortada con una forma, su forma, una caja hecha de láminas, un bloque oscuro liso |
| `STUFF` | De qué están hechas las cosas: `wood`, `card`, `white`, `black`, `steel`, `brass`, `copper`, `clear` |
| `createRoute(points, radius)` | Un recorrido con esquinas redondeadas, de 30 mm si no dices nada: `place(thing, distance, long)` coloca sobre él algo que mide `long` milímetros de largo (40) |

- **`stage`** tiene `add`, `remove` y `redraw`, `onClick(thing, fn)`, `onDrag(thing, { move })`, `tag(x, y, z)` para texto sobre una cosa, `fly({ at, look })` para la cámara y `daylight(level)`, de 1, el día, a 0, la noche.
- **`panel`** tiene `value(name)`, que devuelve una función que cambia el valor, `button(label, key, fn)`, `slider(label, { from, to, value }, fn)` y `say(text, seconds)`.
- **`bench.part(name)`** tiene `angle()` y `speed()`, `node(name)` para colgar cosas, `foot` para mover el componente, y `paint(material, color)`.
- **El panel habla tu idioma** con `words`, el último argumento de `createPanel`: `createPanel('Puerta', { words: { Distance: 'Distancia', quiet: 'en silencio' } })`. Los deslizadores de `createByHand`, las líneas de `createReadout` y las etiquetas sobre los sensores también los usan.

La escena está hecha con [three.js](https://threejs.org), y la tuya también puede estarlo. En un World que usa la biblioteca, `import * as THREE from 'three'` funciona tal cual.

## Los modelos

Cada uno es un componente real, a su tamaño real: `x` por `y` por `z`. `part('servo-sg90')` te da uno más de ellos. Para los componentes de tu circuito no llamas a nada: `createBench` toma el modelo adecuado para cada uno.

| Modelo | Componente del circuito y sus piezas para `node()` | Tamaño en mm |
| --- | --- | --- |
| `arduino-uno` | Arduino Uno | 73x13x53 |
| `esp32-devkit-v1` | ESP32 DevKit V1 | 53x7x28 |
| `breadboard-400` | Breadboard | 83x9x55 |
| `servo-sg90` | Servo: `horn` | 32x33x12 |
| `motor-130` | Motor de CC: `shaft` | 38x17x20 |
| `mini-pump` | Motor de CC con `model: 'mini-pump'` en su lugar: `shaft` | 64x33x24 |
| `led-5mm` | LED: `lens` | 6x14x6 |
| `buzzer` | Zumbador | 12x11x12 |
| `lcd1602-i2c` | LCD 16x2 con I2C: `glass` | 82x17x36 |
| `oled-ssd1306` | OLED SSD1306 con 4 pines: `glass` | 27x5x37 |
| `hc-sr04` | Sensor de distancia HC-SR04 | 45x15x29 |
| `pir-hc-sr501` | Sensor de movimiento PIR | 32x24x32 |
| `dht22` | DHT22 | 15x27x8 |
| `ldr-module` | Módulo sensor de luz | 39x8x15 |
| `gas-mq2` | Sensor de gas (MQ-2) | 37x23x20 |
| `flame-module` | Sensor de llama | 48x7x15 |
| `soil-moisture-grove` | Sensor de humedad del suelo (Grove) | 24x7x60 |
| `push-button-12mm` | Pulsador: `cap` | 13x13x13 |
| `potentiometer` | Potenciómetro: `knob` | 17x21x25 |
| `keypad-4x4` | Teclado de membrana 4x4: `key_1` a `key_9`, `key_0`, `key_A` a `key_D`, `key_star`, `key_hash` | 69x4x161 |
| `resistor` | Resistencia, con las bandas de su valor | 11x3x2 |
| `diode-1n4007` | Diodo | 11x3x3 |
| `transistor-to92` | Transistor | 6x10x4 |
| `mosfet-to220` | MOSFET | 10x21x5 |

El HC-SR04 y las dos pantallas quedan tumbados boca arriba, tal como los entrega `part()`. En la mesa de tu circuito se colocan de pie. Una placa o un componente sin modelo es un bloque simple con su nombre encima, y el resto sigue funcionando.

Estos son para la escena:

| Modelo | Qué es y sus colores para `paint()` | Tamaño en mm |
| --- | --- | --- |
| `model-car-hatch` | Un coche de modelismo, pequeño: `paint`, `window` | 67x23x31 |
| `model-car-sedan` | Un coche de modelismo, tipo sedán: `paint`, `window` | 69x22x31 |
| `model-car-van` | Una furgoneta de modelismo: `paint`, `window` | 68x31x32 |
| `model-person-standing` | Una figura de pie: `matte` | 21x71x17 |
| `model-person-walking` | Una figura que camina: `matte` | 18x69x38 |
| `model-person-sitting` | Una figura sentada: `matte` | 24x57x31 |
| `model-person-reaching` | Una figura que extiende los brazos: `matte` | 20x72x36 |
| `model-child-walking` | Un niño que camina: `matte` | 15x49x27 |
| `fan-blade-75` | Las aspas de un ventilador, para el `shaft` de un motor: `plastic` | 14x75x75 |
| `desk-robot` | Un robot de escritorio, con un ESP32 y una pantalla dentro: `plastic`, `parts` | 58x117x69 |

## Para seguir

- **Mira una escena terminada.** Los [proyectos cotidianos](/docs/es/worlds/places/) están escritos así, con un archivo corto para cada cosa. Abre uno y lee primero su `world/main.js`.
- **Llévate una cosa contigo.** La barrera, la bomba o la gente de un proyecto son un archivo en su carpeta. Cópialo en el `world/` del tuyo.
- **Un proyecto antiguo** puede tener una copia de la biblioteca en `world/bench/`. Sigue funcionando y no tienes que cambiarlo.

Un World puede tener hasta 40 archivos en su carpeta: consulta [Un World en varios archivos](/docs/es/worlds/write-your-own/#a-world-in-several-files).
