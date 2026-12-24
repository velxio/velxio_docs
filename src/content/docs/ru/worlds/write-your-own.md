---
title: Напишите собственный мир
description: Пусть ИИ напишет мир по промпту, который содержит весь ваш проект, или напишите world.html сами с помощью API window.velxio.
sidebar:
  order: 4
---

`world.html` представляет собой обычную HTML-страницу. Всё, что не может нарисовать [набор для построения сцен](/docs/ru/worlds/scene-editor/) (механизм, комната, игра, нестандартный робот), может быть вашей собственной страницей, написанной вручную или с помощью ИИ.

## С помощью ИИ

Нажмите **Copy AI prompt** (Копировать промпт для ИИ) в 3D-введении или на панели World. Этот промпт представляет собой полное задание, составленное на основе вашего проекта на текущий момент:

- **Ваш проект, считанный с холста**: каждая плата, каждая деталь (с краткими настройками, например цветом светодиода), проводка в виде цепей (какие выводы соединены, в том числе через макетные платы) и файлы прошивки.
- **Что мир умеет читать и записывать**, для имеющихся у вас деталей и для каждой детали, которую поддерживает мир, чтобы ИИ мог подсказать, какую деталь добавить и как её подключить.
- **Правила**: где выполняется страница, API `window.velxio`, физика по моделируемому времени и оба способа создать мир (сцена из набора или произвольная страница).
- **Как отвечать**: полный `world.html`, новая прошивка, если её нужно изменить, и изменения проводки от вывода к выводу.

Вставьте его в ChatGPT, Claude, Gemini или другой чат и в конце напишите, что хотите создать, на любом языке. Например, если на холсте есть ESP32 и четыре сервопривода: «манипулятор, который берёт красный куб и кладёт его в коробку». Затем откройте мир, переключитесь на **HTML** и замените всё ответом, после чего нажмите **Run** (Запуск).

## Где выполняется страница

- Изолированный iframe в песочнице без доступа к API Velxio, вашему аккаунту или файлам cookie. `localStorage` может отсутствовать.
- Скрипты и стили загружаются только с `cdn.jsdelivr.net`, `cdnjs.cloudflare.com`, `unpkg.com` и `esm.sh`, а также из встроенного кода. three.js загружается с `https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js`.
- `window.velxio` уже существует, когда выполняются ваши скрипты. Это единственная связь со схемой.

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

## Правила для корректно работающего мира

1. **Физика по моделируемому времени.** Суммируйте `f.dt` и выполняйте шаги с фиксированным шагом (хорошо подходит 2 мс), ограничивая накопленную задержку значением 0,25 с. Отрисовывайте с помощью `requestAnimationFrame`, но никогда не перемещайте объекты по реальному времени: симулятор может работать медленнее или быстрее реального времени.
2. **Перемещайте объекты только пока `f.running` равно true**, а по `reset` возвращайте всё в исходное положение.
3. **Записывайте значение датчика только при его изменении**, а датчик расстояния не чаще чем каждые 30 мс моделируемого времени. Измеряйте по сцене: считывайте пол под датчиком линии, пускайте луч для датчика расстояния.
4. **Преобразуйте сигнал привода двигателя в скорость колеса** с небольшой инерцией (запаздывание первого порядка около 80 мс) и небольшой зоной нечувствительности. Дифференциальный робот поворачивает за счёт разности скоростей двух сторон.
5. **Подстраивайтесь под окно.** Страница меняет размер вместе с панелью, в которой находится, а она часто бывает высокой и узкой; показывайте важные показания на небольшом оверлее.

## Минимальный произвольный мир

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

[Следящий по линии робот Romeo ESP32-S3](/docs/ru/worlds/example-romeo-line-follower/) представляет собой полноценный произвольный мир: сцена three.js с собственной моделью робота, тремя датчиками линии на замкнутой трассе из ленты и URM09, который видит коробку, которую можно поставить на трассу.

## Мир из нескольких файлов

Страницу на тысячу строк трудно понять и вам, и ИИ, которому придётся её изменять. JavaScript-код мира может находиться в папке `world/` рядом с `world.html` в виде ES-модулей:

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

- Чтобы добавить файл, используйте **New file** (Новый файл) в списке файлов платы и укажите папку в имени: `world/cars.js`.
- Только файлы `.js` и `.mjs`, не более 24 файлов, по 128 КБ каждый и 512 КБ всего. Стили размещаются в `world.html`.
- Они выполняются в браузере. Плата никогда их не видит, и они не занимают её флеш-память.

[Локации](/docs/ru/worlds/places/) галереи все написаны именно так: откройте одну, нажмите **Run** и измените её.
