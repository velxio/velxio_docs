---
title: Schreibe deine eigene Welt
description: Lass eine KI eine Welt aus einem Prompt schreiben, der dein ganzes Projekt mitbringt, oder schreibe world.html selbst mit der window.velxio-API.
sidebar:
  order: 4
---

`world.html` ist eine einfache HTML-Seite. Alles, was das [Szenen-Kit](/docs/de/worlds/scene-editor/)
nicht zeichnen kann (eine Maschine, einen Raum, ein Spiel, einen eigenen Roboter), kann eine eigene Seite sein,
von Hand oder von einer KI geschrieben.

## Mit einer KI

Drücke **Copy AI prompt** (KI-Prompt kopieren) in der 3D-Einführung oder in der Welt-Leiste. Der
Prompt ist ein vollständiges Briefing, das aus deinem Projekt in diesem Moment erstellt wird:

- **Dein Projekt, aus dem Canvas gelesen**: jedes Board, jedes Bauteil (mit
  kurzen Einstellungen wie der Farbe einer LED), die Verdrahtung als Netze (welche Pins
  verbunden sind, auch über Breadboards) und die Firmware-Dateien.
- **Was eine Welt lesen und schreiben kann**, für die Bauteile, die du hast, und für jedes
  Bauteil, das eine Welt unterstützt, damit die KI dir sagen kann, welches Bauteil du hinzufügen musst und wie du
  es verdrahtest.
- **Die Regeln**: wo die Seite läuft, die `window.velxio`-API, Physik auf simulierter Zeit und beide Wege,
  eine Welt zu schreiben (eine Kit-Szene oder eine freie Seite).
- **Wie geantwortet werden soll**: die vollständige `world.html`, die neue Firmware, falls sie
  geändert werden muss, und die Verdrahtungsänderungen Pin für Pin.

Füge das in ChatGPT, Claude, Gemini oder einen anderen Chat ein und schreibe am Ende, in beliebiger Sprache,
was du bauen willst. Zum Beispiel mit einem ESP32 und vier Servos auf dem Canvas: "ein Roboterarm, der den roten Würfel aufnimmt und in die Kiste fallen lässt". Dann öffne die Welt, wechsle zu **HTML**, ersetze alles durch
die Antwort und drücke **Run** (Ausführen).

## Wo die Seite läuft

- Ein iframe in einer Sandbox, ohne Zugriff auf Velxios API, dein Konto oder deine
  Cookies. `localStorage` kann fehlen.
- Skripte und Styles werden nur von `cdn.jsdelivr.net`, `cdnjs.cloudflare.com`,
  `unpkg.com` und `esm.sh` sowie aus Inline-Code geladen. three.js stammt von
  `https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js`.
- `window.velxio` existiert bereits, wenn deine Skripte laufen. Es ist die einzige Verbindung
  zur Schaltung.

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

## Regeln für eine Welt, die sich richtig verhält

1. **Physik auf simulierter Zeit.** Addiere `f.dt` und schreite mit einer festen Schrittweite
   (2 ms funktionieren gut), und begrenze den Rückstand auf 0,25 s. Zeichne mit
   `requestAnimationFrame`, aber bewege nichts anhand der realen Zeit: Der
   Simulator kann langsamer oder schneller als Echtzeit laufen.
2. **Bewege dich nur, solange `f.running` true ist**, und setze bei `reset` alles wieder an seinen Start zurück.
3. **Schreibe einen Sensor nur, wenn sich sein Wert ändert**, und einen Distanzsensor
   höchstens alle 30 ms simulierter Zeit. Messe in der Szene: Taste den
   Boden unter einem Liniensensor ab, wirf einen Strahl für einen Distanzsensor.
4. **Bilde den Antrieb eines Motors auf die Radgeschwindigkeit ab** mit etwas Trägheit (ein
   Verzögerungsglied erster Ordnung von etwa 80 ms) und einer kleinen Totzone. Ein Differenzialroboter
   dreht sich durch den Unterschied zwischen seinen beiden Seiten.
5. **Passe dich dem Fenster an.** Die Seite ändert ihre Größe mit dem Panel, in dem sie liegt, das oft
   hoch und schmal ist, und zeigt die wichtigen Messwerte in einer kleinen Überlagerung.

## Eine minimale freie Welt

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

Der [Romeo ESP32-S3 Linienverfolger](/docs/de/worlds/example-romeo-line-follower/)
ist eine vollständige freie Welt: eine three.js-Szene mit eigenem Robotermodell, drei
Liniensensoren auf einer mit Klebeband markierten Runde und einem URM09, der eine Kiste sieht, die du auf die
Strecke stellen kannst.

## Eine Welt in mehreren Dateien

Eine Seite mit tausend Zeilen ist schwer zu überblicken, für dich und für eine KI, die sie
ändern muss. Das JavaScript einer Welt kann in einem Ordner `world/` neben
`world.html` liegen, als ES-Module:

```
sketch.ino
world.html          the frame: styles, and one line that starts the scene
world/main.js       what is in the scene and what each part of the circuit does
world/cars.js       how the cars behave
world/barrier.js    the barrier and its servo
```

`world.html` startet es mit einem Tag, und die Dateien importieren sich gegenseitig über ihre
relativen Namen:

```html
<script type="module" src="world/main.js"></script>
```

```js
// world/main.js
import * as THREE from 'three';          // from the import map of world.html
import { barrier } from './barrier.js';
```

- Um eine Datei hinzuzufügen, verwende **New file** (Neue Datei) in der Dateiliste des Boards und benenne sie mit
  ihrem Ordner: `world/cars.js`.
- Nur `.js`- und `.mjs`-Dateien, höchstens 24 davon, 128 KB pro Datei und 512 KB
  insgesamt. Styles gehören in `world.html`.
- Sie laufen im Browser. Das Board sieht sie nie, und sie zählen nicht
  gegen seinen Flash-Speicher.

Die [Orte](/docs/de/worlds/places/) der Galerie sind alle so geschrieben:
Öffne einen, drücke **Run** und ändere ihn.
