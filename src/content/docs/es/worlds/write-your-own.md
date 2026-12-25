---
title: Escribe tu propio World
description: Deja que una IA escriba un World a partir de un prompt que incluye todo tu proyecto, o escribe world.html tú mismo con la API window.velxio.
sidebar:
  order: 4
---

`world.html` es una página HTML simple. Todo lo que el [kit de escena](/docs/es/worlds/scene-editor/)
no pueda dibujar (una máquina, una habitación, un juego, un robot personalizado) puede ser una página
propia, escrita a mano o por una IA.

Para un modelo sobre una mesa, con la placa real, sus componentes y sus cables, no
empiezas con una página vacía: [velxio/bench](/docs/es/worlds/bench/) los coloca ahí.

## Con una IA

Pulsa **Copy AI prompt** (copiar prompt de IA), en la introducción 3D o en la barra de World. El
prompt es un encargo completo, construido a partir de tu proyecto en ese momento:

- **Tu proyecto, leído del lienzo**: cada placa, cada componente (con
  ajustes breves como el color de un LED), el cableado como redes (qué pines están
  unidos, también a través de placas de prototipado) y los archivos de firmware.
- **Qué puede leer y escribir un World**, para los componentes que tienes y para cada
  componente que admite un World, de modo que la IA pueda decirte qué componente añadir y cómo
  cablearlo.
- **Las reglas**: dónde se ejecuta la página, la API `window.velxio`, la física sobre
  tiempo simulado y las dos formas de escribir un World (una escena del kit o una página libre).
- **Cómo responder**: el `world.html` completo, el nuevo firmware si tiene que
  cambiar y los cambios de cableado pin a pin.

Pégalo en ChatGPT, Claude, Gemini o cualquier otro chat y escribe al final lo que
quieres construir, en cualquier idioma. Por ejemplo, con un ESP32 y
cuatro servos en el lienzo: «un brazo robot que recoge el cubo rojo y lo deja
en la caja». Después abre el World, cambia a **HTML**, reemplaza todo por
la respuesta y pulsa **Run** (ejecutar).

## Dónde se ejecuta la página

- Un iframe aislado sin acceso a la API de Velxio, a tu cuenta ni a tus
  cookies. Puede que `localStorage` no esté disponible.
- Los scripts y estilos se cargan solo desde `cdn.jsdelivr.net`, `cdnjs.cloudflare.com`,
  `unpkg.com` y `esm.sh`, además de código en línea. three.js procede de
  `https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js`.
- `window.velxio` ya existe cuando se ejecutan tus scripts. Es el único enlace
  con el circuito.

## La API de velxio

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

## Reglas para que un World se comporte bien

1. **Física sobre tiempo simulado.** Suma `f.dt` y avanza con un paso fijo
   (2 ms funciona bien), limitando el atraso acumulado a 0,25 s. Dibuja con
   `requestAnimationFrame`, pero nunca muevas nada según el tiempo de reloj: el
   simulador puede ejecutarse más lento o más rápido que el tiempo real.
2. **Muévete solo mientras `f.running` sea true**, y devuelve todo a su
   estado inicial en `reset`.
3. **Escribe un sensor solo cuando cambie su valor**, y un sensor de distancia
   como máximo cada 30 ms de tiempo simulado. Mide desde la escena: muestrea el
   suelo bajo un sensor de línea, lanza un rayo para un sensor de distancia.
4. **Asigna el drive de un motor a la velocidad de la rueda** con un poco
   de inercia (un retardo de primer orden de unos 80 ms) y una pequeña banda muerta. Un robot diferencial
   gira según la diferencia entre sus dos lados.
5. **Adáptate a la ventana.** La página cambia de tamaño con el panel en el que está, que a menudo es
   alto y estrecho, y muestra las lecturas importantes en una pequeña superposición.

## Un World libre mínimo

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

El [seguidor de línea Romeo ESP32-S3](/docs/es/worlds/example-romeo-line-follower/)
es un World libre completo: una escena de three.js con su propio modelo de robot, tres
sensores de línea en un circuito marcado con cinta y un URM09 que ve una caja que puedes soltar en
la pista.

## Un World en varios archivos

Una página de mil líneas es difícil de seguir, para ti y para una IA que tenga
que modificarla. El JavaScript de un World puede vivir en una carpeta `world/` junto a
`world.html`, como módulos ES:

```
sketch.ino
world.html          the frame: styles, and one line that starts the scene
world/main.js       what is in the scene and what each part of the circuit does
world/cars.js       how the cars behave
world/barrier.js    the barrier and its servo
```

`world.html` lo inicia con una etiqueta, y los archivos se importan entre sí por sus
nombres relativos:

```html
<script type="module" src="world/main.js"></script>
```

```js
// world/main.js
import * as THREE from 'three';          // from the import map of world.html
import { barrier } from './barrier.js';
```

- Para añadir un archivo, usa **New file** (nuevo archivo) en la lista de archivos de la placa y nómbralo con
  su carpeta: `world/cars.js`.
- Solo archivos `.js` y `.mjs`, hasta 40 de ellos, 128 KB cada uno y 512 KB en
  total. Los estilos van en `world.html`.
- Se ejecutan en el navegador. La placa nunca los ve y no cuentan para su flash.

Los [lugares](/docs/es/worlds/places/) de la galería están todos escritos así:
abre uno, pulsa **Run** y cámbialo. La biblioteca que usan tiene su propia página:
[Construye una escena con velxio/bench](/docs/es/worlds/bench/). Un World que la importe
no necesita mapa de importación: `three` y `three/addons/` están ahí por sí solos.
