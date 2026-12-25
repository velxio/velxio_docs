---
title: Scrivi il tuo World
description: Lascia che un'IA scriva un World da un prompt che contiene l'intero progetto, oppure scrivi tu stesso world.html con l'API window.velxio.
sidebar:
  order: 4
---

`world.html` è una pagina HTML semplice. Tutto ciò che il [kit di scena](/docs/it/worlds/scene-editor/) non riesce a disegnare (una macchina, una stanza, un gioco, un robot personalizzato) può essere una pagina creata da te, scritta a mano o da un'IA.

Per un modello su un tavolo, con la scheda reale, i suoi componenti e i suoi fili, non si parte da una pagina vuota: [velxio/bench](/docs/it/worlds/bench/) li mette lì.

## Con un'IA

Premi **Copy AI prompt** (Copia prompt IA), nell'introduzione 3D o nella barra World. Il prompt è una specifica completa, costruita a partire dal tuo progetto in quel momento:

- **Il tuo progetto, letto dalla canvas**: ogni scheda, ogni componente (con poche impostazioni, come il colore di un LED), i collegamenti come reti (quali pin sono uniti, anche tramite breadboard) e i file del firmware.
- **Cosa può leggere e scrivere un World**, per i componenti che hai e per ogni componente che un World supporta, così l'IA può dirti quale componente aggiungere e come collegarlo.
- **Le regole**: dove viene eseguita la pagina, l'API `window.velxio`, la fisica sul tempo simulato e i due modi per scrivere un World (una scena del kit o una pagina libera).
- **Come rispondere**: il file `world.html` completo, il nuovo firmware se deve cambiare e le modifiche di cablaggio pin per pin.

Incollalo in ChatGPT, Claude, Gemini o in qualsiasi altra chat e scrivi alla fine cosa vuoi costruire, in qualsiasi lingua. Per esempio, con un ESP32 e quattro servo sulla canvas: «un braccio robotico che prende il cubo rosso e lo lascia cadere nella scatola». Poi apri il World, passa a **HTML**, sostituisci tutto con la risposta e premi **Run** (Esegui).

## Dove viene eseguita la pagina

- Un iframe in sandbox senza accesso all'API di Velxio, al tuo account o ai tuoi cookie. `localStorage` potrebbe non essere disponibile.
- Gli script e gli stili vengono caricati solo da `cdn.jsdelivr.net`, `cdnjs.cloudflare.com`, `unpkg.com` ed `esm.sh`, oltre al codice inline. three.js proviene da `https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js`.
- `window.velxio` esiste già quando i tuoi script vengono eseguiti. È l'unico collegamento al circuito.

## L'API velxio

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

## Regole per un World che si comporta bene

1. **Fisica sul tempo simulato.** Somma `f.dt` e avanza con un passo fisso (2 ms funziona bene), limitando l'arretrato a 0,25 s. Disegna con `requestAnimationFrame`, ma non muovere mai nulla in base al tempo dell'orologio: il simulatore può funzionare più lentamente o più velocemente del tempo reale.
2. **Muovi solo mentre `f.running` è true**, e riporta tutto allo stato iniziale su `reset`.
3. **Scrivi su un sensore solo quando il suo valore cambia**, e un sensore di distanza al massimo ogni 30 ms di tempo simulato. Misura dalla scena: campiona il pavimento sotto un sensore di linea, lancia un raggio per un sensore di distanza.
4. **Mappa il drive di un motore sulla velocità della ruota** con una piccola inerzia (un ritardo del primo ordine di circa 80 ms) e una piccola zona morta. Un robot differenziale gira in base alla differenza tra i suoi due lati.
5. **Adatta la visualizzazione alla finestra.** La pagina si ridimensiona con il pannello in cui si trova, che spesso è alto e stretto, e mostra le letture importanti in un piccolo overlay.

## Un World libero minimo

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

Il [line follower Romeo ESP32-S3](/docs/it/worlds/example-romeo-line-follower/) è un World libero completo: una scena three.js con il proprio modello di robot, tre sensori di linea su un percorso ad anello tracciato con nastro adesivo e un URM09 che vede una scatola che puoi lasciar cadere sul tracciato.

## Un World in più file

Una pagina di mille righe è difficile da seguire, per te e per un'IA che deve modificarla. Il JavaScript di un World può trovarsi in una cartella `world/` accanto a `world.html`, come moduli ES:

```
sketch.ino
world.html          the frame: styles, and one line that starts the scene
world/main.js       what is in the scene and what each part of the circuit does
world/cars.js       how the cars behave
world/barrier.js    the barrier and its servo
```

`world.html` lo avvia con un solo tag e i file si importano tra loro con i rispettivi nomi relativi:

```html
<script type="module" src="world/main.js"></script>
```

```js
// world/main.js
import * as THREE from 'three';          // from the import map of world.html
import { barrier } from './barrier.js';
```

- Per aggiungere un file, usa **New file** (Nuovo file) nell'elenco file della scheda e assegnagli un nome con la sua cartella: `world/cars.js`.
- Solo file `.js` e `.mjs`, fino a 40, 128 KB ciascuno e 512 KB in totale. Gli stili vanno in `world.html`.
- Vengono eseguiti nel browser. La scheda non li vede mai e non vengono conteggiati nella sua memoria flash.

I [places](/docs/it/worlds/places/) della galleria sono tutti scritti in questo modo: aprine uno, premi **Run** e modificalo. La libreria che usano ha una pagina propria: [Crea una scena con velxio/bench](/docs/it/worlds/bench/). Un World che la importa non ha bisogno di una import map: `three` e `three/addons/` ci sono già da soli.
