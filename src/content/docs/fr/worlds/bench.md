---
title: Construire une scène avec velxio/bench
description: Placez votre circuit sur une table en 3D, avec la carte réelle, les composants et les fils, et faites bouger vos propres éléments avec lui. Un import, rien à copier.
sidebar:
  order: 4.5
---

`velxio/bench` est la bibliothèque des [projets du quotidien](/docs/fr/worlds/places/) de la galerie. Elle place le circuit de votre canevas sur une table : la carte, la plaque d'essai, les composants et les fils, à leur taille réelle, chacun faisant ce que fait le circuit. Elle fournit aussi le reste d'une scène : la caméra et la lumière, un panneau avec des boutons, des capteurs qui mesurent ce qui se trouve devant eux, et des [modèles](#the-models) de composants, de voitures et de personnes.

Vous l'importez par son nom et n'écrivez que ce qui est à vous. Velxio place la bibliothèque dans la page : il n'y a rien à installer, et rien à copier dans le projet.

```js
import { createStage, createBench } from 'velxio/bench';
```

Cette page construit une petite barrière. Une voiture arrive, un HC-SR04 la voit, et un servo relève la barre. Cela demande un peu de JavaScript. Pour que l'assistant l'écrive, voir [Demander à Velxio AI de l'écrire](/docs/fr/worlds/places/#ask-velxio-ai-for-one).

![Une voiture miniature bleue devant un capteur de distance, et une barre en bois qu'un servo a relevée, à côté de l'Arduino et de la plaque d'essai](../../../../assets/docs/worlds/bench-gate.webp)

## Le circuit

Un Arduino Uno, un servo dont le signal est sur la broche 9, et un HC-SR04 avec TRIG sur la broche 2 et ECHO sur la broche 3. Tous deux reçoivent 5V et GND. Le sketch ne sait rien de la scène :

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

## La page

Avec **New file**, dans la liste de fichiers de la carte, créez `world.html`. Ce n'est que le cadre, et il reste ainsi. La bibliothèque dessine dans `scene` et écrit ses petites étiquettes dans `tags`, alors gardez ces deux éléments.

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

## Le circuit sur la table

La scène se trouve dans le dossier `world/`. Créez un fichier nommé `world/main.js` :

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

Appuyez sur **3D** puis sur **Run** : votre circuit est sur la table. Déplacez le curseur **Distance** sous 5 cm, et le servo tourne, sur la table et sur le canevas. Vous n'avez placé ni carte ni fil : `createBench` lit le circuit depuis le canevas, et lorsque vous le modifiez là, la table suit.

- **Tout est en millimètres** : `x` vers la droite, `z` vers vous, `y` vers le haut.
- **`places` indique où se trouve un composant.** Ne le précisez pas et le composant se place avec les autres : dans la plaque d'essai s'il peut y être branché, et à côté sinon.
- **`turn` fait tourner un composant sur la table, en degrés**, et `tip` et `roll` le couchent. Le servo est ici couché sur le côté, de sorte que son bras monte et descend. `y` est alors la hauteur de son milieu : la moitié de sa largeur, et il repose sur la base. Avec `y` seul, un composant repose à cette hauteur et est orienté comme sur la table : pour un capteur sur une étagère, le dessus de l'étagère.
- **Vous choisissez les noms lorsqu'il y a un seul composant d'un type.** Avec `kind: 'servo'`, le seul servo du canevas prend cette place. Lorsqu'il y en a deux, nommez chaque place d'après l'id de son composant. Cette ligne écrit les ids dans la console de votre navigateur :

  ```js
  for (const p of velxio.parts) console.log(p.id, p.type);
  ```

## Une première chose qui bouge

Un objet accroché au palonnier du servo tourne avec lui. Placez chaque objet dans son propre fichier, afin que chaque fichier reste court. Celui-ci est `world/gate.js` :

```js title="world/gate.js"
import { slab, STUFF } from 'velxio/bench';

export function hangBar(servo) {
  // 64 mm long, 3 thick and 6 high, along the horn.
  const bar = slab(64, 3, 6, STUFF.wood);
  bar.position.set(36, 4, 0);
  servo.node('horn').add(bar);
}
```

Et ces lignes vont à la fin de `world/main.js`. Un `import` peut se trouver n'importe où dans un fichier :

```js title="world/main.js, at the end"
import { hangBar } from './gate.js';

const gate = bench.part('gate');
hangBar(gate);
```

La barre est en travers de la route à 0 degré et se relève à 90.

## Un capteur qui la voit

Maintenant, quelque chose que le HC-SR04 peut voir. La voiture avance jusqu'à la barrière et y attend.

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

Le curseur a disparu du panneau tout seul : désormais, c'est la scène qui indique la distance.

`everyStep` s'exécute sur l'horloge de la carte, par petits pas, pendant que le programme tourne. Ainsi, la scène et le sketch partagent un même temps, même sur un ordinateur lent.

C'est le circuit qui ouvre la barrière, pas la scène. Retirez le fil de TRIG sur le canevas : le sketch n'entend rien, la barre reste baissée et la voiture attend.

## Ce que la bibliothèque fournit

| Nom | À quoi cela sert |
| --- | --- |
| `createStage({ height, look, turnMost })` | La lumière, la caméra et le dessin. `height` est l'élément le plus haut de votre scène. Dans une fenêtre haute, la caméra regarde davantage depuis la gauche ; `turnMost: 0` la garde de face |
| `createBench(stage, { y, right, places, keepOff })` | Le circuit du canevas sur la table. `right` est l'endroit où se termine l'électronique, `keepOff` une liste de `[x0, x1, z0, z1]` où aucun fil ne peut passer |
| `createBase(stage, bench, { y, width, depth, notes, draw })` | La plaque imprimée sous l'ensemble, qui grandit avec le circuit. `notes` sont des noms : `{ x, z, text, small }`. `draw` la peint, en millimètres |
| `createPrint({ width, depth, high, notes, draw })` | Une plaque imprimée d'une seule taille, avec 0, 0 en son milieu. Les projets de la galerie reposent sur l'une d'elles |
| `createPanel(title)` | Ce qui est écrit au-dessus de la scène : des valeurs, des boutons, des curseurs et une note |
| `createByHand(stage, bench, panel, { except })` | Un curseur pour chaque capteur dont votre scène ne fournit pas la valeur, et un bouton pour un capteur PIR ou un lecteur de carte |
| `createReadout(panel, { except })` | Une ligne pour ce que le programme pilote : LED, servos, moteurs, buzzers, relais |
| `everyStep(fn)`, `onStart(fn)`, `onPower(fn)` | Un pas de l'horloge de la carte ; le programme repart du début ; Run et Stop |
| `circuit` | Les composants par leur nom : `angle` d'un servo, `lit` pour une LED, `drive` d'un moteur, `sounds` pour un buzzer, `turned` pour un bouton rotatif, `press` et `release` pour un bouton-poussoir, et `tell` pour régler n'importe quel capteur |
| `sonar(stage, bench, name)` | Ce qu'entend un HC-SR04 : `measure(things)` de tout ce qui peut se trouver devant lui, ou `hears(mm)` quand vous connaissez la distance |
| `sense(stage, bench, kind, name)` | La valeur d'un autre capteur : `feels(value)`. `kind` vaut `light`, `climate`, `soil`, `gas`, `ppm`, `flame`, `water` ou `tilt` |
| `motion(stage, bench, name, { reach })` | Un capteur PIR, qui surveille là où regarde son composant : `sees(moving, dt)` à chaque pas, `covers(x, z)` pour ce qui se trouve devant lui |
| `part(name, { x, y, z, turn, tip, roll })` | Un [modèle](#the-models) |
| `slab`, `rod`, `sheet`, `outline`, `crate`, `block` | Un bloc, une barre ronde, une plaque découpée à une forme, sa forme, une boîte faite de plaques, un bloc sombre uni |
| `STUFF` | Ce dont les choses sont faites : `wood`, `card`, `white`, `black`, `steel`, `brass`, `copper`, `clear` |
| `createRoute(points, radius)` | Un chemin aux coins arrondis, de 30 mm si vous ne précisez rien : `place(thing, distance, long)` y place un objet dont la longueur est `long` millimètres (40) |

- **`stage`** possède `add`, `remove` et `redraw`, `onClick(thing, fn)`, `onDrag(thing, { move })`, `tag(x, y, z)` pour des mots au-dessus d'un objet, `fly({ at, look })` pour la caméra et `daylight(level)`, de 1, le jour, à 0, la nuit.
- **`panel`** possède `value(name)`, qui renvoie une fonction modifiant la valeur, `button(label, key, fn)`, `slider(label, { from, to, value }, fn)` et `say(text, seconds)`.
- **`bench.part(name)`** possède `angle()` et `speed()`, `node(name)` pour y accrocher des objets, `foot` pour déplacer le composant, et `paint(material, color)`.
- **Le panneau parle votre langue** avec `words`, le dernier argument de `createPanel` : `createPanel('Puerta', { words: { Distance: 'Distancia', quiet: 'en silencio' } })`. Les curseurs de `createByHand`, les lignes de `createReadout` et les étiquettes au-dessus des capteurs les utilisent aussi.

La scène est réalisée avec [three.js](https://threejs.org), et la vôtre peut l'être aussi. Dans un World qui utilise la bibliothèque, `import * as THREE from 'three'` fonctionne tel quel.

## Les modèles

Chacun est un vrai composant, à sa taille réelle : `x` par `y` par `z`. `part('servo-sg90')` vous en donne un de plus. Pour les composants de votre circuit, vous n'appelez rien : `createBench` prend le bon modèle pour chacun.

| Modèle | Composant du circuit, et ses pièces pour `node()` | Taille en mm |
| --- | --- | --- |
| `arduino-uno` | Arduino Uno | 73x13x53 |
| `esp32-devkit-v1` | ESP32 DevKit V1 | 53x7x28 |
| `breadboard-400` | Plaque d'essai | 83x9x55 |
| `servo-sg90` | Servo : `horn` | 32x33x12 |
| `motor-130` | Moteur CC : `shaft` | 38x17x20 |
| `mini-pump` | Moteur CC avec `model: 'mini-pump'` à sa place : `shaft` | 64x33x24 |
| `led-5mm` | LED : `lens` | 6x14x6 |
| `buzzer` | Buzzer | 12x11x12 |
| `lcd1602-i2c` | LCD 16x2 avec I2C : `glass` | 82x17x36 |
| `oled-ssd1306` | OLED SSD1306 à 4 broches : `glass` | 27x5x37 |
| `hc-sr04` | Capteur de distance HC-SR04 | 45x15x29 |
| `pir-hc-sr501` | Capteur de mouvement PIR | 32x24x32 |
| `dht22` | DHT22 | 15x27x8 |
| `ldr-module` | Module capteur de lumière | 39x8x15 |
| `gas-mq2` | Capteur de gaz (MQ-2) | 37x23x20 |
| `flame-module` | Capteur de flamme | 48x7x15 |
| `soil-moisture-grove` | Capteur d'humidité du sol (Grove) | 24x7x60 |
| `push-button-12mm` | Bouton-poussoir : `cap` | 13x13x13 |
| `potentiometer` | Potentiomètre : `knob` | 17x21x25 |
| `keypad-4x4` | Clavier à membrane 4x4 : `key_1` à `key_9`, `key_0`, `key_A` à `key_D`, `key_star`, `key_hash` | 69x4x161 |
| `resistor` | Résistance, avec les anneaux de sa valeur | 11x3x2 |
| `diode-1n4007` | Diode | 11x3x3 |
| `transistor-to92` | Transistor | 6x10x4 |
| `mosfet-to220` | MOSFET | 10x21x5 |

Le HC-SR04 et les deux écrans sont posés sur le dos, tels que `part()` les renvoie. Sur la table de votre circuit, ils sont debout. Une carte ou un composant sans modèle est un bloc uni portant son nom, et le reste continue de fonctionner.

Ceux-ci servent à la scène :

| Modèle | Ce que c'est, et ses couleurs pour `paint()` | Taille en mm |
| --- | --- | --- |
| `model-car-hatch` | Une voiture miniature, une compacte : `paint`, `window` | 67x23x31 |
| `model-car-sedan` | Une voiture miniature, une berline : `paint`, `window` | 69x22x31 |
| `model-car-van` | Une camionnette miniature : `paint`, `window` | 68x31x32 |
| `model-person-standing` | Une figurine debout : `matte` | 21x71x17 |
| `model-person-walking` | Une figurine qui marche : `matte` | 18x69x38 |
| `model-person-sitting` | Une figurine assise : `matte` | 24x57x31 |
| `model-person-reaching` | Une figurine qui tend le bras : `matte` | 20x72x36 |
| `model-child-walking` | Un enfant qui marche : `matte` | 15x49x27 |
| `fan-blade-75` | Les pales d'un ventilateur, pour le `shaft` d'un moteur : `plastic` | 14x75x75 |
| `desk-robot` | Un robot de bureau, avec un ESP32 et un écran à l'intérieur : `plastic`, `parts` | 58x117x69 |

## Pour continuer

- **Regardez une scène terminée.** Les [projets du quotidien](/docs/fr/worlds/places/) sont écrits de cette manière, avec un petit fichier pour chaque objet. Ouvrez-en un et lisez d'abord son `world/main.js`.
- **Emportez un objet avec vous.** La barrière, la pompe ou les personnages d'un projet sont un fichier dans son dossier. Copiez-le dans le `world/` du vôtre.
- **Un projet plus ancien** peut contenir une copie de la bibliothèque dans `world/bench/`. Il continue de fonctionner, et vous n'avez pas besoin de le modifier.

Un World peut contenir jusqu'à 40 fichiers dans son dossier : voir
[Un World en plusieurs fichiers](/docs/fr/worlds/write-your-own/#a-world-in-several-files).
