---
title: Écrivez votre propre World
description: Laissez une IA écrire un World à partir d'un prompt qui contient tout votre projet, ou écrivez world.html vous-même avec l'API window.velxio.
sidebar:
  order: 4
---

`world.html` est une simple page HTML. Tout ce que le [kit de scène](/docs/fr/worlds/scene-editor/)
ne peut pas dessiner (une machine, une pièce, un jeu, un robot personnalisé) peut être une page à vous,
écrite à la main ou par une IA.

Pour un modèle sur une table, avec la vraie carte, ses composants et ses fils, vous ne partez pas
d'une page vide : [velxio/bench](/docs/fr/worlds/bench/) les y place.

## Avec une IA

Appuyez sur **Copy AI prompt** (copier le prompt IA), dans l'introduction 3D ou dans la barre World. Le
prompt est un brief complet, construit à partir de votre projet à cet instant :

- **Votre projet, lu depuis le canevas** : chaque carte, chaque composant (avec
  de courts réglages comme la couleur d'une LED), le câblage sous forme de nets
  (quelles broches sont reliées, y compris via les plaques d'essai), et les
  fichiers de firmware.
- **Ce qu'un World peut lire et écrire**, pour les composants que vous avez et
  pour chaque composant qu'un World prend en charge, afin que l'IA puisse vous
  dire quel composant ajouter et comment le câbler.
- **Les règles** : où la page s'exécute, l'API `window.velxio`, la physique en
  temps simulé, et les deux façons d'écrire un World (une scène du kit ou une
  page libre).
- **Comment répondre** : le `world.html` complet, le nouveau firmware s'il doit
  changer, et les modifications de câblage broche par broche.

Collez-le dans ChatGPT, Claude, Gemini ou tout autre service de chat, et écrivez à la fin ce que vous
voulez construire, dans n'importe quelle langue. Par exemple, avec un ESP32 et
quatre servomoteurs sur le canevas : « un bras robotisé qui prend le cube rouge et le dépose
dans la boîte ». Ouvrez ensuite le World, passez à **HTML**, remplacez tout par
la réponse et appuyez sur **Run** (exécuter).

## Où la page s'exécute

- Une iframe isolée (sandbox) sans accès à l'API de Velxio, à votre compte ni à
  vos cookies. `localStorage` peut être absent.
- Les scripts et les styles se chargent uniquement depuis `cdn.jsdelivr.net`, `cdnjs.cloudflare.com`,
  `unpkg.com` et `esm.sh`, ainsi que le code intégré. three.js provient de
  `https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js`.
- `window.velxio` existe déjà lorsque vos scripts s'exécutent. C'est le seul lien
  avec le circuit.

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

## Règles pour un World qui se comporte correctement

1. **Physique en temps simulé.** Additionnez `f.dt` et avancez avec un pas fixe
   (2 ms convient bien), en plafonnant le retard accumulé à 0,25 s. Dessinez avec
   `requestAnimationFrame`, mais ne déplacez jamais rien en fonction du temps réel :
   le simulateur peut tourner plus lentement ou plus vite que le temps réel.
2. **Déplacez uniquement lorsque `f.running` est vrai**, et remettez tout à son
   état initial sur `reset`.
3. **N'écrivez un capteur que lorsque sa valeur change**, et un capteur de distance
   au plus toutes les 30 ms de temps simulé. Mesurez depuis la scène : échantillonnez le
   sol sous un capteur de ligne, lancez un rayon pour un capteur de distance.
4. **Faites correspondre la commande d'un moteur à la vitesse des roues** avec un peu d'inertie (un
   retard du premier ordre d'environ 80 ms) et une petite zone morte. Un robot différentiel
   tourne selon la différence entre ses deux côtés.
5. **Adaptez-vous à la fenêtre.** La page se redimensionne avec le panneau dans lequel elle se trouve, qui est souvent
   haut et étroit, et affiche les mesures qui comptent dans une petite incrustation.

## Un World libre minimal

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

Le [suiveur de ligne Romeo ESP32-S3](/docs/fr/worlds/example-romeo-line-follower/)
est un World libre complet : une scène three.js avec son propre modèle de robot, trois
capteurs de ligne sur une boucle tracée au ruban adhésif, et un URM09 qui voit une boîte que vous pouvez déposer sur la
piste.

## Un World en plusieurs fichiers

Une page de mille lignes est difficile à suivre, pour vous comme pour une IA qui doit
la modifier. Le JavaScript d'un World peut résider dans un dossier `world/` à côté de
`world.html`, sous forme de modules ES :

```
sketch.ino
world.html          the frame: styles, and one line that starts the scene
world/main.js       what is in the scene and what each part of the circuit does
world/cars.js       how the cars behave
world/barrier.js    the barrier and its servo
```

`world.html` le démarre avec une seule balise, et les fichiers s'importent mutuellement par leurs
noms relatifs :

```html
<script type="module" src="world/main.js"></script>
```

```js
// world/main.js
import * as THREE from 'three';          // from the import map of world.html
import { barrier } from './barrier.js';
```

- Pour ajouter un fichier, utilisez **New file** (nouveau fichier) dans la liste de fichiers de la carte et nommez-le avec
  son dossier : `world/cars.js`.
- Uniquement des fichiers `.js` et `.mjs`, jusqu'à 40, 128 Ko chacun et 512 Ko au
  total. Les styles vont dans `world.html`.
- Ils s'exécutent dans le navigateur. La carte ne les voit jamais, et ils ne comptent pas
  dans sa mémoire flash.

Les [scènes](/docs/fr/worlds/places/) de la galerie sont toutes écrites de cette façon :
ouvrez-en une, appuyez sur **Run** et modifiez-la. La bibliothèque qu'elles utilisent a sa propre page :
[Construire une scène avec velxio/bench](/docs/fr/worlds/bench/). Un World qui l'importe
n'a pas besoin d'import map : `three` et `three/addons/` sont là d'eux-mêmes.
