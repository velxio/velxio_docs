---
title: Crea una scena con velxio/bench
description: Metti il tuo circuito su un tavolo in 3D, con la scheda reale, i componenti e i fili, e fai muovere con esso le cose che hai creato. Un solo import, niente da copiare.
sidebar:
  order: 4.5
---

`velxio/bench` è la libreria che sta alla base dei [progetti quotidiani](/docs/it/worlds/places/)
della galleria. Mette il circuito del tuo canvas su un tavolo: la scheda, la
breadboard, i componenti e i fili, alle loro dimensioni reali, ciascuno con il
comportamento del circuito. Ha anche il resto di una scena: la telecamera e la
luce, un pannello con pulsanti, sensori che misurano ciò che si trova davanti e
[modelli](#the-models) di componenti, automobili e persone.

Lo importi con il suo nome e scrivi solo ciò che è tuo. Velxio inserisce la
libreria nella pagina: non c'è nulla da installare e nulla da copiare nel
progetto.

```js
import { createStage, createBench } from 'velxio/bench';
```

Questa pagina costruisce un piccolo cancello. Arriva un'auto, un HC-SR04 la vede
e un servo solleva la sbarra. Serve un po' di JavaScript. Per farlo scrivere
all'assistente, vedi [Chiedi a Velxio AI di crearne uno](/docs/it/worlds/places/#ask-velxio-ai-for-one).

![Un'auto modello blu davanti a un sensore di distanza e una sbarra di legno sollevata da un servo, accanto all'Arduino e alla breadboard](../../../../assets/docs/worlds/bench-gate.webp)

## Il circuito

Un Arduino Uno, un servo con il segnale sul pin 9 e un HC-SR04 con TRIG sul
pin 2 ed ECHO sul pin 3. Entrambi ricevono 5V e GND. Lo sketch non sa nulla della
scena:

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

## La pagina

Con **New file**, nell'elenco dei file della scheda, crea `world.html`. È solo la
cornice e resta così. La libreria disegna in `scene` e scrive le sue piccole
etichette in `tags`, quindi mantieni quei due elementi.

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

## Il circuito sul tavolo

La scena è nella cartella `world/`. Crea un file chiamato `world/main.js`:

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

Premi **3D** e poi **Run**: il tuo circuito è sul tavolo. Sposta il cursore
**Distance** sotto i 5 cm e il servo ruota, sul tavolo e sul canvas. Non hai
posizionato alcuna scheda e alcun filo: `createBench` legge il circuito dal canvas
e, quando lo modifichi lì, il tavolo si aggiorna.

- **Tutto è in millimetri**: `x` verso destra, `z` verso di te, `y` verso l'alto.
- **`places` indica dove sta un componente.** Se lo ometti, il componente sta con
  gli altri: nella breadboard se può essere inserito, altrimenti accanto.
- **`turn` ruota un componente sul tavolo, in gradi**, mentre `tip` e `roll` lo
  stendono. Qui il servo è coricato su un fianco, in modo che il suo braccio si
  muova su e giù. `y` indica allora quanto è alto il suo centro: metà della sua
  larghezza, e poggia sulla base. Con il solo `y`, un componente poggia a
  quell'altezza ed è orientato come sul tavolo: nel caso di un sensore su una
  mensola, la parte superiore della mensola.
- **I nomi sono tuoi quando c'è un solo componente di un tipo.** Con
  `kind: 'servo'` l'unico servo del canvas occupa quel posto. Quando ce ne sono
  due, assegna a ogni posto il nome dell'id del suo componente. Questa riga
  scrive gli id nella console del browser:

  ```js
  for (const p of velxio.parts) console.log(p.id, p.type);
  ```

## Una prima cosa che si muove

Un elemento appeso alla paletta del servo ruota con esso. Metti ogni elemento in
un file separato, così ogni file resta breve. Questo è `world/gate.js`:

```js title="world/gate.js"
import { slab, STUFF } from 'velxio/bench';

export function hangBar(servo) {
  // 64 mm long, 3 thick and 6 high, along the horn.
  const bar = slab(64, 3, 6, STUFF.wood);
  bar.position.set(36, 4, 0);
  servo.node('horn').add(bar);
}
```

E queste righe vanno alla fine di `world/main.js`. Un `import` può trovarsi in
qualsiasi punto di un file:

```js title="world/main.js, at the end"
import { hangBar } from './gate.js';

const gate = bench.part('gate');
hangBar(gate);
```

La sbarra è di traverso sulla strada a 0 gradi e si solleva in verticale a 90.

## Un sensore che lo rileva

Ora qualcosa da far vedere all'HC-SR04. L'auto si avvicina al cancello e aspetta
lì.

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

Il cursore è scomparso da solo dal pannello: ora è la scena a dire a che distanza
si trova.

`everyStep` scorre sul clock della scheda, a piccoli passi, mentre il programma è
in esecuzione. Così la scena e lo sketch condividono lo stesso tempo, anche su un
computer lento.

È il circuito ad aprire il cancello, non la scena. Togli il filo di TRIG sul
canvas: lo sketch non sente nulla, la sbarra resta giù e l'auto aspetta.

## Cosa offre la libreria

| Nome | A cosa serve |
| --- | --- |
| `createStage({ height, look, turnMost })` | La luce, la telecamera e il disegno. `height` è l'elemento più alto della tua scena. In una finestra alta la telecamera guarda maggiormente da sinistra; `turnMost: 0` la mantiene di fronte |
| `createBench(stage, { y, right, places, keepOff })` | Il circuito del canvas sul tavolo. `right` è dove termina l'elettronica, `keepOff` una lista di `[x0, x1, z0, z1]` dove non può passare alcun filo |
| `createBase(stage, bench, { y, width, depth, notes, draw })` | La piastra stampata sotto tutto quanto, che cresce con il circuito. `notes` sono nomi: `{ x, z, text, small }`. `draw` la dipinge, in millimetri |
| `createPrint({ width, depth, high, notes, draw })` | Una piastra stampata di dimensioni fisse, con 0, 0 al centro. I progetti della galleria poggiano su una di queste |
| `createPanel(title)` | Ciò che viene scritto sopra la scena: valori, pulsanti, cursori e una nota |
| `createByHand(stage, bench, panel, { except })` | Un cursore per ogni sensore che la tua scena non fornisce, e un pulsante per un sensore PIR o un lettore di schede |
| `createReadout(panel, { except })` | Una riga per ciò che il programma pilota: LED, servo, motori, buzzer, relè |
| `everyStep(fn)`, `onStart(fn)`, `onPower(fn)` | Un passo del clock della scheda; il programma parte dall'inizio; Run e Stop |
| `circuit` | I componenti con i loro nomi: `angle` di un servo, `lit` per un LED, `drive` di un motore, `sounds` per un buzzer, `turned` per una manopola, `press` e `release` per un pulsante e `tell` per impostare qualsiasi sensore |
| `sonar(stage, bench, name)` | Ciò che sente un HC-SR04: `measure(things)` di tutto ciò che può trovarsi davanti a esso, oppure `hears(mm)` quando conosci la distanza |
| `sense(stage, bench, kind, name)` | Il valore di un altro sensore: `feels(value)`. `kind` è `light`, `climate`, `soil`, `gas`, `ppm`, `flame`, `water` o `tilt` |
| `motion(stage, bench, name, { reach })` | Un sensore PIR, che osserva dove guarda il suo componente: `sees(moving, dt)` a ogni passo, `covers(x, z)` per ciò che ha di fronte |
| `part(name, { x, y, z, turn, tip, roll })` | Un [modello](#the-models) |
| `slab`, `rod`, `sheet`, `outline`, `crate`, `block` | Un blocco, una barra tonda, una lamina tagliata a forma, la sua forma, una scatola fatta di lamine, un blocco scuro semplice |
| `STUFF` | Di cosa sono fatte le cose: `wood`, `card`, `white`, `black`, `steel`, `brass`, `copper`, `clear` |
| `createRoute(points, radius)` | Un percorso con curve arrotondate, di 30 mm se non specifichi nulla: `place(thing, distance, long)` mette su di esso qualcosa lungo `long` millimetri (40) |

- **`stage`** ha `add`, `remove` e `redraw`, `onClick(thing, fn)`,
  `onDrag(thing, { move })`, `tag(x, y, z)` per parole sopra un elemento,
  `fly({ at, look })` per la telecamera e `daylight(level)`, da 1, il giorno, a 0,
  la notte.
- **`panel`** ha `value(name)`, che restituisce una funzione che cambia il valore,
  `button(label, key, fn)`, `slider(label, { from, to, value }, fn)` e
  `say(text, seconds)`.
- **`bench.part(name)`** ha `angle()` e `speed()`, `node(name)` su cui appendere
  elementi, `foot` per spostare il componente e `paint(material, color)`.
- **Il pannello parla la tua lingua** con `words`, l'ultimo argomento di
  `createPanel`: `createPanel('Puerta', { words: { Distance: 'Distancia', quiet: 'en silencio' } })`. Lo usano anche i cursori di `createByHand`, le righe di `createReadout` e le etichette sopra i sensori.

La scena è realizzata con [three.js](https://threejs.org), e anche la tua può
esserlo. In un World che usa la libreria, `import * as THREE from 'three'`
funziona così com'è.

## I modelli {#the-models}

Ognuno è un componente reale, alle sue dimensioni reali: `x` per `y` per `z`.
`part('servo-sg90')` te ne dà un altro. Per i componenti del tuo circuito non devi
chiamare nulla: `createBench` prende il modello giusto per ciascuno.

| Modello | Componente del circuito e sue parti per `node()` | Dimensioni in mm |
| --- | --- | --- |
| `arduino-uno` | Arduino Uno | 73x13x53 |
| `esp32-devkit-v1` | ESP32 DevKit V1 | 53x7x28 |
| `breadboard-400` | Breadboard | 83x9x55 |
| `servo-sg90` | Servo: `horn` | 32x33x12 |
| `motor-130` | Motore DC: `shaft` | 38x17x20 |
| `mini-pump` | Motore DC con `model: 'mini-pump'` al suo posto: `shaft` | 64x33x24 |
| `led-5mm` | LED: `lens` | 6x14x6 |
| `buzzer` | Buzzer | 12x11x12 |
| `lcd1602-i2c` | LCD 16x2 con I2C: `glass` | 82x17x36 |
| `oled-ssd1306` | OLED SSD1306 con 4 pin: `glass` | 27x5x37 |
| `hc-sr04` | Sensore di distanza HC-SR04 | 45x15x29 |
| `pir-hc-sr501` | Sensore di movimento PIR | 32x24x32 |
| `dht22` | DHT22 | 15x27x8 |
| `ldr-module` | Modulo sensore di luce | 39x8x15 |
| `gas-mq2` | Sensore di gas (MQ-2) | 37x23x20 |
| `flame-module` | Sensore di fiamma | 48x7x15 |
| `soil-moisture-grove` | Sensore di umidità del suolo (Grove) | 24x7x60 |
| `push-button-12mm` | Pulsante: `cap` | 13x13x13 |
| `potentiometer` | Potenziometro: `knob` | 17x21x25 |
| `keypad-4x4` | Tastiera a membrana 4x4: da `key_1` a `key_9`, `key_0`, da `key_A` a `key_D`, `key_star`, `key_hash` | 69x4x161 |
| `resistor` | Resistore, con le fasce del suo valore | 11x3x2 |
| `diode-1n4007` | Diodo | 11x3x3 |
| `transistor-to92` | Transistor | 6x10x4 |
| `mosfet-to220` | MOSFET | 10x21x5 |

L'HC-SR04 e i due schermi sono appoggiati sul retro, come li restituisce `part()`.
Sul tavolo del tuo circuito sono in piedi. Una scheda o un componente senza
modello è un blocco semplice con il suo nome lì, e il resto continua.

Questi sono per la scena:

| Modello | Cosa è e i suoi colori per `paint()` | Dimensioni in mm |
| --- | --- | --- |
| `model-car-hatch` | Un'auto modello, una piccola: `paint`, `window` | 67x23x31 |
| `model-car-sedan` | Un'auto modello, una berlina: `paint`, `window` | 69x22x31 |
| `model-car-van` | Un furgone modello: `paint`, `window` | 68x31x32 |
| `model-person-standing` | Una figura in piedi: `matte` | 21x71x17 |
| `model-person-walking` | Una figura che cammina: `matte` | 18x69x38 |
| `model-person-sitting` | Una figura seduta: `matte` | 24x57x31 |
| `model-person-reaching` | Una figura che allunga le braccia: `matte` | 20x72x36 |
| `model-child-walking` | Un bambino che cammina: `matte` | 15x49x27 |
| `fan-blade-75` | Le pale di una ventola, per lo `shaft` di un motore: `plastic` | 14x75x75 |
| `desk-robot` | Un robot da scrivania, con un ESP32 e uno schermo all'interno: `plastic`, `parts` | 58x117x69 |

## Continua da qui

- **Guarda una scena finita.** I [progetti quotidiani](/docs/it/worlds/places/) sono
  scritti in questo modo, con un file breve per ogni cosa. Aprine uno e leggi
  prima il suo `world/main.js`.
- **Porta con te un elemento.** La barriera, la pompa o le persone di un progetto
  sono un file nella sua cartella. Copialo nella tua cartella `world/`.
- **Un progetto più vecchio** può avere una copia della libreria in `world/bench/`.
  Continua a funzionare e non devi modificarlo.

Un World può avere fino a 40 file nella sua cartella: vedi
[Un World in più file](/docs/it/worlds/write-your-own/#a-world-in-several-files).
