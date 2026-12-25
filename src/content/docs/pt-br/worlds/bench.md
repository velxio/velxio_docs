---
title: Crie uma cena com velxio/bench
description: Coloque seu circuito em uma mesa em 3D, com a placa real, peças e fios, e faça coisas suas se moverem com ele. Uma importação, nada para copiar.
sidebar:
  order: 4.5
---

`velxio/bench` é a biblioteca dos [projetos do dia a dia](/docs/pt-br/worlds/places/) da galeria. Ela coloca o circuito do seu canvas em uma mesa: a placa, a protoboard, as peças e os fios, em tamanho real, cada um fazendo o que o circuito faz. Ela também tem o restante de uma cena: a câmera e a luz, um painel com botões, sensores que medem o que está à frente deles e [modelos](#the-models) de peças, carros e pessoas.

Você a importa pelo nome e escreve apenas o que é seu. O Velxio coloca a biblioteca na página: não há nada para instalar, nem nada para copiar para o projeto.

```js
import { createStage, createBench } from 'velxio/bench';
```

Esta página constrói uma pequena cancela. Um carro chega, um HC-SR04 o vê e um servo levanta a barra. Isso exige um pouco de JavaScript. Para pedir ao assistente que escreva o código, veja [Peça ao Velxio AI para criar uma](/docs/pt-br/worlds/places/#ask-velxio-ai-for-one).

![Um carro modelo azul em frente a um sensor de distância, e uma barra de madeira que um servo levantou, ao lado do Arduino e da protoboard](../../../../assets/docs/worlds/bench-gate.webp)

## O circuito

Um Arduino Uno, um servo com seu sinal no pino 9 e um HC-SR04 com TRIG no pino 2 e ECHO no pino 3. Ambos recebem 5V e GND. O sketch não sabe nada da cena:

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

## A página

Com **New file** (Novo arquivo), na lista de arquivos da placa, crie `world.html`. Ela é apenas a moldura e permanece assim. A biblioteca desenha em `scene` e escreve seus pequenos rótulos em `tags`, portanto mantenha esses dois.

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

## O circuito na mesa

A cena fica na pasta `world/`. Crie um arquivo com o nome `world/main.js`:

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

Pressione **3D** e depois **Run** (Executar): seu circuito está na mesa. Mova o controle deslizante **Distance** (Distância) para menos de 5 cm, e o servo gira, na mesa e no canvas. Você não colocou nenhuma placa nem nenhum fio: `createBench` lê o circuito do canvas e, quando você o altera lá, a mesa acompanha.

- **Tudo está em milímetros**: `x` para a direita, `z` na sua direção, `y` para cima.
- **`places` diz onde uma peça fica.** Se você omitir, a peça fica com as outras: na protoboard, se puder ser encaixada, e ao lado dela, se não puder.
- **`turn` gira uma peça na mesa, em graus**, e `tip` e `roll` a deitam. O servo fica de lado aqui, para que seu braço suba e desça. `y` é então a altura do meio dele: metade de sua largura, e ele se apoia na base. Com `y` sozinho, uma peça se apoia nessa altura e mantém a orientação que tem na mesa: para um sensor em uma prateleira, o topo da prateleira.
- **Os nomes são seus quando há uma única peça de um tipo.** Com `kind: 'servo'`, o único servo do canvas ocupa esse lugar. Quando há dois, nomeie cada lugar com o id de sua peça. Esta linha escreve os ids no console do seu navegador:

  ```js
  for (const p of velxio.parts) console.log(p.id, p.type);
  ```

## Uma primeira coisa que se move

Uma coisa que você pendura no horn do servo gira com ele. Coloque cada coisa em um arquivo próprio, para que todos os arquivos fiquem curtos. Este é `world/gate.js`:

```js title="world/gate.js"
import { slab, STUFF } from 'velxio/bench';

export function hangBar(servo) {
  // 64 mm long, 3 thick and 6 high, along the horn.
  const bar = slab(64, 3, 6, STUFF.wood);
  bar.position.set(36, 4, 0);
  servo.node('horn').add(bar);
}
```

E estas linhas vão no final de `world/main.js`. Um `import` pode ficar em qualquer lugar de um arquivo:

```js title="world/main.js, at the end"
import { hangBar } from './gate.js';

const gate = bench.part('gate');
hangBar(gate);
```

A barra fica atravessada na estrada a 0 graus e fica em pé a 90.

## Um sensor que o vê

Agora algo para o HC-SR04 ver. O carro dirige até a cancela e espera ali.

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

O controle deslizante sumiu do painel sozinho: agora é a cena que informa a distância.

`everyStep` é executado no relógio da placa, em passos curtos, enquanto o programa roda. Assim, a cena e o sketch compartilham um mesmo tempo, também em um computador lento.

É o circuito que abre a cancela, não a cena. Remova o fio de TRIG no canvas: o sketch não ouve nada, a barra permanece abaixada e o carro espera.

## O que a biblioteca oferece

| Nome | Para que serve |
| --- | --- |
| `createStage({ height, look, turnMost })` | A luz, a câmera e o desenho. `height` é a coisa mais alta da sua cena. Em uma janela alta, a câmera olha mais a partir da esquerda; `turnMost: 0` a mantém de frente |
| `createBench(stage, { y, right, places, keepOff })` | O circuito do canvas na mesa. `right` é onde a eletrônica termina, `keepOff` é uma lista de `[x0, x1, z0, z1]` onde nenhum fio pode ficar |
| `createBase(stage, bench, { y, width, depth, notes, draw })` | A placa impressa embaixo de tudo, que cresce com o circuito. `notes` são nomes: `{ x, z, text, small }`. `draw` a pinta, em milímetros |
| `createPrint({ width, depth, high, notes, draw })` | Uma placa impressa de um tamanho, com 0, 0 no meio. Os projetos da galeria ficam sobre uma |
| `createPanel(title)` | O que está escrito acima da cena: valores, botões, controles deslizantes e uma nota |
| `createByHand(stage, bench, panel, { except })` | Um controle deslizante para cada sensor que sua cena não alimenta, e um botão para um sensor PIR ou um leitor de cartão |
| `createReadout(panel, { except })` | Uma linha para o que o programa aciona: LEDs, servos, motores, buzzers, relés |
| `everyStep(fn)`, `onStart(fn)`, `onPower(fn)` | Um passo do relógio da placa; o programa começa do início; **Run** e **Stop** (Parar) |
| `circuit` | As peças pelos seus nomes: `angle` de um servo, `lit` para um LED, `drive` de um motor, `sounds` para um buzzer, `turned` para um botão giratório, `press` e `release` para um botão de pressão, e `tell` para definir qualquer sensor |
| `sonar(stage, bench, name)` | O que um HC-SR04 ouve: `measure(things)` de tudo o que pode ficar à sua frente, ou `hears(mm)` quando você sabe a distância |
| `sense(stage, bench, kind, name)` | O valor de outro sensor: `feels(value)`. `kind` é `light`, `climate`, `soil`, `gas`, `ppm`, `flame`, `water` ou `tilt` |
| `motion(stage, bench, name, { reach })` | Um sensor PIR, que observa para onde sua peça está voltada: `sees(moving, dt)` a cada passo, `covers(x, z)` para o que está à sua frente |
| `part(name, { x, y, z, turn, tip, roll })` | Um [modelo](#the-models) |
| `slab`, `rod`, `sheet`, `outline`, `crate`, `block` | Um bloco, uma barra redonda, uma folha cortada em uma forma, sua forma, uma caixa feita de folhas, um bloco escuro simples |
| `STUFF` | Do que as coisas são feitas: `wood`, `card`, `white`, `black`, `steel`, `brass`, `copper`, `clear` |
| `createRoute(points, radius)` | Um caminho com cantos arredondados, de 30 mm se você não informar nada: `place(thing, distance, long)` coloca nele algo que tenha `long` milímetros de comprimento (40) |

- **`stage`** tem `add`, `remove` e `redraw`, `onClick(thing, fn)`, `onDrag(thing, { move })`, `tag(x, y, z)` para palavras acima de uma coisa, `fly({ at, look })` para a câmera e `daylight(level)`, de 1, o dia, a 0, a noite.
- **`panel`** tem `value(name)`, que retorna uma função que altera o valor, `button(label, key, fn)`, `slider(label, { from, to, value }, fn)` e `say(text, seconds)`.
- **`bench.part(name)`** tem `angle()` e `speed()`, `node(name)` para pendurar coisas, `foot` para mover a peça, e `paint(material, color)`.
- **O painel fala a sua língua** com `words`, o último argumento de `createPanel`: `createPanel('Puerta', { words: { Distance: 'Distancia', quiet: 'en silencio' } })`. Os controles deslizantes de `createByHand`, as linhas de `createReadout` e os rótulos sobre os sensores também os usam.

A cena é feita com [three.js](https://threejs.org), e a sua também pode ser. Em um World que usa a biblioteca, `import * as THREE from 'three'` funciona como está.

## Os modelos

Cada um é uma peça real, em seu tamanho real: `x` por `y` por `z`. `part('servo-sg90')` fornece mais um deles. Para as peças do seu circuito você não precisa chamar nada: `createBench` escolhe o modelo certo para cada uma.

| Modelo | Peça do circuito e suas partes para `node()` | Tamanho em mm |
| --- | --- | --- |
| `arduino-uno` | Arduino Uno | 73x13x53 |
| `esp32-devkit-v1` | ESP32 DevKit V1 | 53x7x28 |
| `breadboard-400` | Protoboard | 83x9x55 |
| `servo-sg90` | Servo: `horn` | 32x33x12 |
| `motor-130` | Motor DC: `shaft` | 38x17x20 |
| `mini-pump` | Motor DC com `model: 'mini-pump'` no lugar dele: `shaft` | 64x33x24 |
| `led-5mm` | LED: `lens` | 6x14x6 |
| `buzzer` | Buzzer | 12x11x12 |
| `lcd1602-i2c` | LCD 16x2 com I2C: `glass` | 82x17x36 |
| `oled-ssd1306` | OLED SSD1306 com 4 pinos: `glass` | 27x5x37 |
| `hc-sr04` | Sensor de distância HC-SR04 | 45x15x29 |
| `pir-hc-sr501` | Sensor de movimento PIR | 32x24x32 |
| `dht22` | DHT22 | 15x27x8 |
| `ldr-module` | Módulo de sensor de luz | 39x8x15 |
| `gas-mq2` | Sensor de gás (MQ-2) | 37x23x20 |
| `flame-module` | Sensor de chama | 48x7x15 |
| `soil-moisture-grove` | Sensor de umidade do solo (Grove) | 24x7x60 |
| `push-button-12mm` | Botão de pressão: `cap` | 13x13x13 |
| `potentiometer` | Potenciômetro: `knob` | 17x21x25 |
| `keypad-4x4` | Teclado de membrana 4x4: `key_1` a `key_9`, `key_0`, `key_A` a `key_D`, `key_star`, `key_hash` | 69x4x161 |
| `resistor` | Resistor, com as faixas de seu valor | 11x3x2 |
| `diode-1n4007` | Diodo | 11x3x3 |
| `transistor-to92` | Transistor | 6x10x4 |
| `mosfet-to220` | MOSFET | 10x21x5 |

O HC-SR04 e as duas telas ficam deitados de costas, como `part()` os fornece. Na mesa do seu circuito, eles ficam em pé. Uma placa ou uma peça sem modelo é um bloco liso com seu nome ali, e o restante continua funcionando.

Estes são para a cena:

| Modelo | O que é e suas cores para `paint()` | Tamanho em mm |
| --- | --- | --- |
| `model-car-hatch` | Um carro modelo, pequeno: `paint`, `window` | 67x23x31 |
| `model-car-sedan` | Um carro modelo, um sedã: `paint`, `window` | 69x22x31 |
| `model-car-van` | Uma van modelo: `paint`, `window` | 68x31x32 |
| `model-person-standing` | Uma figura em pé: `matte` | 21x71x17 |
| `model-person-walking` | Uma figura andando: `matte` | 18x69x38 |
| `model-person-sitting` | Uma figura sentada: `matte` | 24x57x31 |
| `model-person-reaching` | Uma figura estendendo a mão: `matte` | 20x72x36 |
| `model-child-walking` | Uma criança andando: `matte` | 15x49x27 |
| `fan-blade-75` | As pás de um ventilador, para o `shaft` de um motor: `plastic` | 14x75x75 |
| `desk-robot` | Um robô de mesa, com um ESP32 e uma tela dentro: `plastic`, `parts` | 58x117x69 |

## Continue a partir daqui

- **Veja uma cena pronta.** Os [projetos do dia a dia](/docs/pt-br/worlds/places/) são escritos assim, com um arquivo curto para cada coisa. Abra um e leia primeiro seu `world/main.js`.
- **Leve uma coisa com você.** A barreira, a bomba ou as pessoas de um projeto são um arquivo na pasta dele. Copie-o para a pasta `world/` do seu projeto.
- **Um projeto mais antigo** pode ter uma cópia da biblioteca em `world/bench/`. Ele continua funcionando, e você não precisa alterá-lo.

Um World pode ter até 40 arquivos em sua pasta: veja [Um World em vários arquivos](/docs/pt-br/worlds/write-your-own/#a-world-in-several-files).
