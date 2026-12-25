---
title: Schreibe deine eigene World
description: Lass eine KI eine World aus einem Prompt schreiben, der dein gesamtes Projekt enthält, oder schreibe world.html selbst mit der window.velxio-API.
sidebar:
  order: 4
---

`world.html` ist eine einfache HTML-Seite. Alles, was das [Szenen-Kit](/docs/de/worlds/scene-editor/) nicht zeichnen kann (eine Maschine, ein Raum, ein Spiel, ein eigener Roboter), kann eine eigene Seite sein, von Hand oder von einer KI geschrieben.

Für ein Modell auf einem Tisch, mit dem echten Board, seinen Bauteilen und seinen Kabeln, beginnst du nicht mit einer leeren Seite: [velxio/bench](/docs/de/worlds/bench/) platziert sie dort.

## Mit einer KI

Drücke **Copy AI prompt** (KI-Prompt kopieren) in der 3D-Einführung oder in der World-Leiste. Der Prompt ist eine vollständige Aufgabenbeschreibung, die aus deinem aktuellen Projekt erstellt wird:

- **Dein Projekt, von der Arbeitsfläche gelesen**: jedes Board, jedes Bauteil (mit kurzen Einstellungen wie der Farbe einer LED), die Verdrahtung als Netze (welche Pins verbunden sind, auch über Breadboards hinweg) und die Firmware-Dateien.
- **Was eine World lesen und schreiben kann**, für die Bauteile, die du hast, und für jedes Bauteil, das eine World unterstützt, damit die KI dir sagen kann, welches Bauteil du hinzufügen und wie du es verdrahten musst.
- **Die Regeln**: wo die Seite läuft, die `window.velxio`-API, Physik auf Basis simulierter Zeit und beide Wege, eine World zu schreiben (eine Kit-Szene oder eine freie Seite).
- **Wie geantwortet werden soll**: die vollständige `world.html`, die neue Firmware, falls sie geändert werden muss, und die Verdrahtungsänderungen Pin für Pin.

Füge ihn in ChatGPT, Claude, Gemini oder einen anderen Chat ein und schreibe am Ende, in beliebiger Sprache, was du bauen möchtest. Zum Beispiel mit einem ESP32 und vier Servos auf der Arbeitsfläche: „ein Roboterarm, der den roten Würfel aufnimmt und in die Kiste legt“. Öffne dann die World, wechsle zu **HTML**, ersetze alles durch die Antwort und drücke **Run** (Ausführen).

## Wo die Seite läuft

- Ein abgeschotteter iframe ohne Zugriff auf die Velxio-API, dein Konto oder deine Cookies. `localStorage` kann fehlen.
- Skripte und Stylesheets werden nur von `cdn.jsdelivr.net`, `cdnjs.cloudflare.com`, `unpkg.com` und `esm.sh` sowie aus Inline-Code geladen. three.js kommt von `https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js`.
- `window.velxio` existiert bereits, wenn deine Skripte laufen. Es ist die einzige Verbindung zur Schaltung.

## Die velxio-API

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

## Regeln für eine World, die sich richtig verhält

1. **Physik auf Basis simulierter Zeit.** Summiere `f.dt` und rechne mit einem festen Schritt (2 ms funktionieren gut), wobei du den Rückstand auf 0,25 s begrenzt. Zeichne mit `requestAnimationFrame`, aber bewege nichts nach Wanduhrzeit: Der Simulator kann langsamer oder schneller als Echtzeit laufen.
2. **Bewege nur, während `f.running` wahr ist**, und setze bei `reset` alles an seinen Anfang zurück.
3. **Schreibe einen Sensor nur, wenn sich sein Wert ändert**, und einen Abstandssensor höchstens alle 30 ms simulierter Zeit. Miss aus der Szene: Taste den Boden unter einem Liniensensor ab, wirf einen Strahl für einen Abstandssensor.
4. **Ordne den Antrieb eines Motors der Radgeschwindigkeit zu**, mit etwas Trägheit (ein Verzögerungsglied erster Ordnung von etwa 80 ms) und einem kleinen Totband. Ein Differenzialroboter dreht sich durch den Unterschied zwischen seinen beiden Seiten.
5. **Passe dich an das Fenster an.** Die Seite ändert ihre Größe mit dem Panel, in dem sie sich befindet, das oft hoch und schmal ist, und zeigt die wichtigen Messwerte in einem kleinen Overlay.

## Eine minimale freie World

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

Der [Romeo ESP32-S3 Linienfolger](/docs/de/worlds/example-romeo-line-follower/) ist eine vollständige freie World: eine three.js-Szene mit eigenem Robotermodell, drei Liniensensoren auf einer mit Klebeband markierten Runde und einem URM09, der eine Kiste erkennt, die du auf die Strecke fallen lassen kannst.

## Eine World in mehreren Dateien

Eine Seite mit tausend Zeilen ist schwer zu überblicken, für dich und für eine KI, die sie ändern muss. Das JavaScript einer World kann in einem Ordner `world/` neben `world.html` liegen, als ES-Module:

```
sketch.ino
world.html          the frame: styles, and one line that starts the scene
world/main.js       what is in the scene and what each part of the circuit does
world/cars.js       how the cars behave
world/barrier.js    the barrier and its servo
```

`world.html` startet es mit einem Tag, und die Dateien importieren sich gegenseitig über ihre relativen Namen:

```html
<script type="module" src="world/main.js"></script>
```

```js
// world/main.js
import * as THREE from 'three';          // from the import map of world.html
import { barrier } from './barrier.js';
```

- Um eine Datei hinzuzufügen, verwende **New file** (Neue Datei) in der Dateiliste des Boards und gib ihr einen Namen mit ihrem Ordner: `world/cars.js`.
- Nur `.js`- und `.mjs`-Dateien, bis zu 40 davon, 128 KB pro Datei und insgesamt 512 KB. Stylesheets gehören in `world.html`.
- Sie laufen im Browser. Das Board sieht sie nie, und sie zählen nicht gegen sein Flash.

Die [Orte](/docs/de/worlds/places/) der Galerie sind alle so geschrieben: Öffne einen, drücke **Run**, und ändere ihn. Die Bibliothek, die sie verwenden, hat eine eigene Seite: [Eine Szene mit velxio/bench bauen](/docs/de/worlds/bench/). Eine World, die sie importiert, braucht keine Import Map: `three` und `three/addons/` sind von selbst vorhanden.
