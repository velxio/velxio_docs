---
title: Напишите свой World
description: Позвольте ИИ написать World по промпту, который содержит весь ваш проект, или напишите world.html самостоятельно с помощью API window.velxio.
sidebar:
  order: 4
---

`world.html` представляет собой обычную HTML-страницу. Всё, что [набор сцен](/docs/ru/worlds/scene-editor/) не может нарисовать (машина, комната, игра, нестандартный робот), может быть вашей собственной страницей, написанной вручную или с помощью ИИ.

Для модели на столе с реальной платой, её компонентами и проводами вы не начинаете с пустой страницы: [velxio/bench](/docs/ru/worlds/bench/) размещает их там.

## С помощью ИИ

Нажмите **Copy AI prompt** (копировать промпт для ИИ) в 3D-представлении или на панели World. Промпт представляет собой полное задание, составленное из вашего проекта в этот момент:

- **Ваш проект, считанный с холста**: каждая плата, каждый компонент (с краткими настройками, например цветом светодиода), соединения в виде цепей (какие выводы соединены, в том числе через макетные платы) и файлы прошивки.
- **Что World может читать и записывать**, для имеющихся у вас компонентов и для каждого компонента, который поддерживает World, чтобы ИИ мог подсказать, какой компонент добавить и как его подключить.
- **Правила**: где выполняется страница, API `window.velxio`, физика по моделируемому времени и оба способа написать World (сцена из набора или свободная страница).
- **Как ответить**: полный `world.html`, новая прошивка, если её нужно изменить, и изменения в подключении от вывода к выводу.

Вставьте его в ChatGPT, Claude, Gemini или любой другой чат и в конце напишите, что хотите построить, на любом языке. Например, с ESP32 и четырьмя сервоприводами на холсте: «робот-манипулятор, который берёт красный куб и опускает его в коробку». Затем откройте World, переключитесь в **HTML**, замените всё содержимое ответом и нажмите **Run** (запустить).

## Где выполняется страница

- Iframe в песочнице без доступа к API Velxio, вашему аккаунту или вашим файлам cookie. `localStorage` может отсутствовать.
- Скрипты и стили загружаются только с `cdn.jsdelivr.net`, `cdnjs.cloudflare.com`, `unpkg.com` и `esm.sh`, а также из встроенного кода. three.js загружается с `https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js`.
- `window.velxio` уже существует к моменту запуска ваших скриптов. Это единственная связь со схемой.

## API velxio

```js
const info = await velxio.ready();
// { boards: [{ id, kind }],
//   parts: [{ id, type, board, outputs: [...], inputs: [{ key, kind, min, max, unit }] }],
//   theme: 'dark' | 'light' }

velxio.onFrame((f) => {            // about 125 times per second
  // f.t        simulated seconds since the board booted (null while stopped)
  // f.dt       simulated seconds since the previous frame
  // f.running  true while the firmware runs
  // f.parts    { [id]: { drive, rpm } } for motors, { [id]: { angle } } for servos,
  //            { [id]: { on, brightness } } for LEDs, { [id]: { on, frequency } } for buzzers
});

velxio.set(partId, values);        // write a sensor: only the keys it lists, values clamped
velxio.press(partId);              // a pushbutton, down until you release it
velxio.release(partId);
velxio.set(keypadId, { key: '5' });  // a key of a membrane keypad, { key: null } to let it go
velxio.display(partId);            // the picture of a screen, as a <canvas> that stays up to date
velxio.on('reset', fn);            // the firmware restarted: put the world back at its start
velxio.on('theme', fn);            // Velxio switched between dark and light
velxio.on('visibility', fn);       // stop drawing while hidden, keep the physics on frames
velxio.telemetry({ ... });         // optional state to show in Velxio
console.log(...);                  // goes to the World log
```

## Правила для World, который ведёт себя правильно

1. **Физика по моделируемому времени.** Суммируйте `f.dt` и выполняйте шаги с фиксированным шагом (2 мс подходит), ограничивая накопленное отставание значением 0,25 с. Рисуйте через `requestAnimationFrame`, но никогда не перемещайте объекты по реальному времени: симулятор может работать медленнее или быстрее реального времени.
2. **Перемещайте объекты только пока `f.running` имеет значение true** и возвращайте всё в исходное состояние при `reset`.
3. **Записывайте значение датчика только при его изменении**, а для датчика расстояния не чаще чем каждые 30 мс моделируемого времени. Измеряйте по сцене: считывайте поверхность под датчиком линии, пускайте луч для датчика расстояния.
4. **Сопоставляйте управляющий сигнал мотора со скоростью колеса** с небольшой инерцией (задержка первого порядка около 80 мс) и небольшим мёртвым ходом. Дифференциальный робот поворачивает за счёт разницы между двумя сторонами.
5. **Вписывайтесь в окно.** Страница изменяет размер вместе с панелью, в которой находится, а она часто высокая и узкая; показывайте важные показания в небольшом оверлее.

## Минимальный свободный World

```html
<!doctype html>
<html>
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>html,body{margin:0;height:100%;overflow:hidden;background:#15171a;color:#ddd;font:12px system-ui}</style>
</head>
<body>
  <script type="module">
    import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js';
    const info = await velxio.ready();
    // build the scene from info.parts ...
    const STEP = 0.002;
    let acc = 0;
    velxio.onFrame((f) => {
      if (!f.running) return;
      acc = Math.min(acc + f.dt, 0.25);
      while (acc >= STEP) {
        // step the physics: read f.parts[id].drive or f.parts[id].angle
        acc -= STEP;
      }
      // velxio.set('<sensor id>', { ... }) when a reading changed
    });
    velxio.on('reset', () => { /* back to the start */ });
    // requestAnimationFrame loop: draw only
  </script>
</body>
</html>
```

[Робот для движения по линии Romeo ESP32-S3](/docs/ru/worlds/example-romeo-line-follower/) представляет собой полноценный свободный World: сцену three.js с собственной моделью робота, тремя датчиками линии на контуре, обозначенном лентой, и URM09, который видит коробку, которую можно поставить на трассу.

## World из нескольких файлов

Страницу длиной в тысячу строк трудно разобрать и вам, и ИИ, которому нужно её изменить. JavaScript-код World может находиться в папке `world/` рядом с `world.html` в виде ES-модулей:

```
sketch.ino
world.html          the frame: styles, and one line that starts the scene
world/main.js       what is in the scene and what each part of the circuit does
world/cars.js       how the cars behave
world/barrier.js    the barrier and its servo
```

`world.html` запускает его одним тегом, а файлы импортируют друг друга по относительным именам:

```html
<script type="module" src="world/main.js"></script>
```

```js
// world/main.js
import * as THREE from 'three';          // from the import map of world.html
import { barrier } from './barrier.js';
```

- Чтобы добавить файл, используйте **New file** (новый файл) в списке файлов платы и укажите его имя вместе с папкой: `world/cars.js`.
- Допускаются только файлы `.js` и `.mjs`, до 40 файлов, по 128 КБ каждый и до 512 КБ всего. Стили размещаются в `world.html`.
- Они выполняются в браузере. Плата их не видит, и они не занимают её флеш-память.

Все [места](/docs/ru/worlds/places/) из галереи написаны именно так: откройте любое, нажмите **Run** и измените его. У используемой в них библиотеки есть отдельная страница: [Создание сцены с помощью velxio/bench](/docs/ru/worlds/bench/). World, который импортирует её, не нуждается в import map: `three` и `three/addons/` уже присутствуют сами по себе.
