---
title: Соберите сцену с velxio/bench
description: Поставьте вашу схему на стол в 3D, с настоящей платой, деталями и проводами, и заставьте собственные предметы двигаться вместе с ней. Один импорт, ничего копировать не нужно.
sidebar:
  order: 4.5
---

Библиотека `velxio/bench` лежит в разделе [повседневных проектов](/docs/ru/worlds/places/) галереи. Она ставит схему с вашего холста на стол: плату, макетную плату, детали и провода в их реальном размере, и каждая деталь делает то же, что и схема. У неё есть и остальное для сцены: камера и свет, панель с кнопками, датчики, которые измеряют то, что стоит перед ними, и [модели](#the-models) деталей, машин и людей.

Вы импортируете её по имени и пишете только своё. Velxio добавляет библиотеку на страницу: ничего устанавливать не нужно и ничего не нужно копировать в проект.

```js
import { createStage, createBench } from 'velxio/bench';
```

На этой странице собирается небольшой шлагбаум. Приезжает машина, HC-SR04 её видит, а сервопривод поднимает перекладину. Для этого понадобится немного JavaScript. Чтобы попросить ассистента написать её, см. [Ask Velxio AI for one](/docs/ru/worlds/places/#ask-velxio-ai-for-one).

![Синяя модель машины перед датчиком расстояния и деревянная перекладина, поднятая сервоприводом, рядом с Arduino и макетной платой](../../../../assets/docs/worlds/bench-gate.webp)

## Схема

Arduino Uno, сервопривод с сигналом на выводе 9 и HC-SR04 с TRIG на выводе 2 и ECHO на выводе 3. Оба получают 5V и GND. Скетч ничего не знает о сцене:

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

## Страница

С помощью **New file** в списке файлов платы создайте `world.html`. Это только каркас, и он остаётся таким. Библиотека рисует в `scene` и пишет свои небольшие подписи в `tags`, поэтому оставьте эти два элемента.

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

## Схема на столе

Сцена находится в папке `world/`. Создайте файл с именем `world/main.js`:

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

Нажмите **3D**, а затем **Run**: ваша схема окажется на столе. Переместите ползунок **Distance** до значения ниже 5 см, и сервопривод повернётся, и на столе, и на холсте. Вы не добавляли ни плату, ни провода: `createBench` читает схему с холста, и когда вы меняете её там, стол следует за ней.

- **Всё в миллиметрах**: `x` вправо, `z` к вам, `y` вверх.
- **`places` задаёт, где стоит деталь.** Если его не указать, деталь стоит вместе с остальными: на макетной плате, если её можно воткнуть, и рядом с ней, если нет.
- **`turn` поворачивает деталь на столе, в градусах**, а `tip` и `roll` укладывают её. Здесь сервопривод лежит на боку, так что его рычаг ходит вверх и вниз. Тогда `y` задаёт высоту его середины: половину его ширины, и он опирается на основание. Если указан только `y`, деталь опирается на этой высоте и обращена так же, как на столе: для датчика на полке это верх полки.
- **Имена задаёте вы, когда деталь такого типа одна.** С `kind: 'servo'` это место займёт единственный сервопривод на холсте. Когда их два, назовите каждое место по id его детали. Эта строка выводит id в консоль вашего браузера:

  ```js
  for (const p of velxio.parts) console.log(p.id, p.type);
  ```

## Первое, что движется

Вещь, которую вы закрепляете на качалке сервопривода, поворачивается вместе с ней. Каждую вещь кладите в отдельный файл, чтобы все файлы оставались короткими. Этот файл называется `world/gate.js`:

```js title="world/gate.js"
import { slab, STUFF } from 'velxio/bench';

export function hangBar(servo) {
  // 64 mm long, 3 thick and 6 high, along the horn.
  const bar = slab(64, 3, 6, STUFF.wood);
  bar.position.set(36, 4, 0);
  servo.node('horn').add(bar);
}
```

А эти строки добавьте в конец `world/main.js`. `import` может находиться в любом месте файла:

```js title="world/main.js, at the end"
import { hangBar } from './gate.js';

const gate = bench.part('gate');
hangBar(gate);
```

Перекладина лежит поперёк дороги при 0 градусах и поднимается при 90.

## Датчик, который её видит

Теперь нужно что-то, что увидит HC-SR04. Машина подъезжает к шлагбауму и ждёт там.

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

Ползунок сам исчез с панели: теперь расстояние задаёт сцена.

`everyStep` работает по тактовому сигналу платы, короткими шагами, пока выполняется программа. Так сцена и скетч используют одно время, даже на медленном компьютере.

Шлагбаум открывает именно схема, а не сцена. Отсоедините провод TRIG на холсте: скетч ничего не услышит, перекладина останется опущенной, а машина будет ждать.

## Что даёт библиотека

| Название | Для чего |
| --- | --- |
| `createStage({ height, look, turnMost })` | Свет, камера и отрисовка. `height` задаёт самую высокую вещь вашей сцены. В высоком окне камера смотрит сильнее слева; `turnMost: 0` оставляет её спереди |
| `createBench(stage, { y, right, places, keepOff })` | Схема с холста на столе. `right` задаёт, где заканчивается электроника, а `keepOff` задаёт список `[x0, x1, z0, z1]`, где не должен лежать ни один провод |
| `createBase(stage, bench, { y, width, depth, notes, draw })` | Печатное основание под всем этим, которое растёт вместе со схемой. `notes` задаёт надписи: `{ x, z, text, small }`. `draw` рисует его, размеры в миллиметрах |
| `createPrint({ width, depth, high, notes, draw })` | Печатное основание одного размера, с 0, 0 в середине. Проекты галереи стоят на таком |
| `createPanel(title)` | То, что написано поверх сцены: значения, кнопки, ползунки и примечание |
| `createByHand(stage, bench, panel, { except })` | Ползунок для каждого датчика, который не получает данные от вашей сцены, и кнопка для PIR-датчика или считывателя карт |
| `createReadout(panel, { except })` | Строка для того, чем управляет программа: светодиоды, сервоприводы, моторы, зуммеры, реле |
| `everyStep(fn)`, `onStart(fn)`, `onPower(fn)` | Шаг тактового сигнала платы; программа запускается с начала; Run и Stop |
| `circuit` | Детали по их именам: `angle` у сервопривода, `lit` для светодиода, `drive` у мотора, `sounds` для зуммера, `turned` у ручки, `press` и `release` для кнопки и `tell` для установки любого датчика |
| `sonar(stage, bench, name)` | То, что слышит HC-SR04: `measure(things)` по всему, что может стоять перед ним, или `hears(mm)`, когда вы знаете расстояние |
| `sense(stage, bench, kind, name)` | Значение другого датчика: `feels(value)`. `kind` может быть `light`, `climate`, `soil`, `gas`, `ppm`, `flame`, `water` или `tilt` |
| `motion(stage, bench, name, { reach })` | PIR-датчик, который наблюдает туда, куда смотрит его деталь: `sees(moving, dt)` на каждом шаге, `covers(x, z)` для того, что находится перед ним |
| `part(name, { x, y, z, turn, tip, roll })` | [Модель](#the-models) |
| `slab`, `rod`, `sheet`, `outline`, `crate`, `block` | Брусок, круглая штанга, лист, вырезанный по форме, его форма, коробка из листов, простой тёмный блок |
| `STUFF` | Материалы вещей: `wood`, `card`, `white`, `black`, `steel`, `brass`, `copper`, `clear` |
| `createRoute(points, radius)` | Путь со скруглёнными углами, 30 мм, если ничего не указать: `place(thing, distance, long)` ставит на него что-то длиной `long` миллиметров (40) |

- **`stage`** имеет `add`, `remove` и `redraw`, `onClick(thing, fn)`, `onDrag(thing, { move })`, `tag(x, y, z)` для надписей над вещью, `fly({ at, look })` для камеры и `daylight(level)`, от 1 (день) до 0 (ночь).
- **`panel`** имеет `value(name)`, который возвращает функцию для изменения значения, `button(label, key, fn)`, `slider(label, { from, to, value }, fn)` и `say(text, seconds)`.
- **`bench.part(name)`** имеет `angle()` и `speed()`, `node(name)` для закрепления вещей, `foot` для перемещения детали и `paint(material, color)`.
- **Панель говорит на вашем языке** с помощью `words`, последнего аргумента `createPanel`: `createPanel('Puerta', { words: { Distance: 'Distancia', quiet: 'en silencio' } })`. Ползунки `createByHand`, строки `createReadout` и подписи над датчиками тоже их используют.

Сцена сделана с помощью [three.js](https://threejs.org), и ваша тоже может быть. В World, который использует библиотеку, `import * as THREE from 'three'` работает как есть.

## Модели

Каждая модель соответствует реальной детали в её реальном размере: `x` на `y` на `z`. `part('servo-sg90')` даёт ещё одну такую. Для деталей вашей схемы ничего вызывать не нужно: `createBench` берёт подходящую модель для каждой.

| Модель | Деталь схемы и её части для `node()` | Размер в мм |
| --- | --- | --- |
| `arduino-uno` | Arduino Uno | 73x13x53 |
| `esp32-devkit-v1` | ESP32 DevKit V1 | 53x7x28 |
| `breadboard-400` | Макетная плата | 83x9x55 |
| `servo-sg90` | Сервопривод: `horn` | 32x33x12 |
| `motor-130` | Мотор постоянного тока: `shaft` | 38x17x20 |
| `mini-pump` | Мотор постоянного тока с `model: 'mini-pump'` в соответствующем месте: `shaft` | 64x33x24 |
| `led-5mm` | Светодиод: `lens` | 6x14x6 |
| `buzzer` | Зуммер | 12x11x12 |
| `lcd1602-i2c` | LCD 16x2 с I2C: `glass` | 82x17x36 |
| `oled-ssd1306` | OLED SSD1306 с 4 выводами: `glass` | 27x5x37 |
| `hc-sr04` | Датчик расстояния HC-SR04 | 45x15x29 |
| `pir-hc-sr501` | PIR-датчик движения | 32x24x32 |
| `dht22` | DHT22 | 15x27x8 |
| `ldr-module` | Модуль датчика света | 39x8x15 |
| `gas-mq2` | Датчик газа (MQ-2) | 37x23x20 |
| `flame-module` | Датчик пламени | 48x7x15 |
| `soil-moisture-grove` | Датчик влажности почвы (Grove) | 24x7x60 |
| `push-button-12mm` | Кнопка: `cap` | 13x13x13 |
| `potentiometer` | Потенциометр: `knob` | 17x21x25 |
| `keypad-4x4` | Мембранная клавиатура 4x4: от `key_1` до `key_9`, `key_0`, от `key_A` до `key_D`, `key_star`, `key_hash` | 69x4x161 |
| `resistor` | Резистор с цветными полосами его номинала | 11x3x2 |
| `diode-1n4007` | Диод | 11x3x3 |
| `transistor-to92` | Транзистор | 6x10x4 |
| `mosfet-to220` | MOSFET | 10x21x5 |

HC-SR04 и два экрана лежат на спине, в том виде, в каком их создаёт `part()`. На столе вашей схемы они стоят. Плата или деталь без модели изображается простым блоком с её названием, а остальное продолжает работать.

Следующие модели предназначены для сцены:

| Модель | Что это и какие цвета доступны для `paint()` | Размер в мм |
| --- | --- | --- |
| `model-car-hatch` | Модель машины, небольшая: `paint`, `window` | 67x23x31 |
| `model-car-sedan` | Модель машины, седан: `paint`, `window` | 69x22x31 |
| `model-car-van` | Модель фургона: `paint`, `window` | 68x31x32 |
| `model-person-standing` | Стоящая фигура: `matte` | 21x71x17 |
| `model-person-walking` | Идущая фигура: `matte` | 18x69x38 |
| `model-person-sitting` | Сидящая фигура: `matte` | 24x57x31 |
| `model-person-reaching` | Фигура, тянущаяся вперёд: `matte` | 20x72x36 |
| `model-child-walking` | Идущий ребёнок: `matte` | 15x49x27 |
| `fan-blade-75` | Лопасти вентилятора для `shaft` мотора: `plastic` | 14x75x75 |
| `desk-robot` | Настольный робот с ESP32 и экраном внутри: `plastic`, `parts` | 58x117x69 |

## Что делать дальше

- **Посмотрите на готовую сцену.** [Повседневные проекты](/docs/ru/worlds/places/) написаны именно так, по одному короткому файлу на каждую вещь. Откройте один и сначала прочитайте его `world/main.js`.
- **Возьмите вещь с собой.** Шлагбаум, насос или люди из проекта находятся в отдельном файле в его папке. Скопируйте его в `world/` вашего проекта.
- **В старом проекте** может быть копия библиотеки в `world/bench/`. Она продолжит работать, и её не нужно менять.

В папке World может быть до 40 файлов: см. [World в нескольких файлах](/docs/ru/worlds/write-your-own/#a-world-in-several-files).
