---
title: Projets du quotidien
description: Des projets terminés avec un circuit, son micrologiciel et un prototype 3D que le circuit pilote. Ouvrez-en un, appuyez sur Run et modifiez-le pour qu'il devienne le vôtre.
sidebar:
  order: 1.5
---

Voici les projets que les gens réalisent le plus souvent, chacun terminé : le circuit, le micrologiciel et un [World](/docs/fr/worlds/overview/) avec le prototype sur une table. La carte, la plaque d'essai, les capteurs et les fils qui s'y trouvent sont ceux du circuit, à leur taille réelle. Le capteur à ultrasons mesure la voiture qui attend à la barrière, et la barrière se lève parce que le servo a tourné. Retirez un fil sur le canevas et la table fait ce que ferait une vraie : un servo sans son 5 V reste immobile, et un capteur sans son GND ne mesure rien.

Ouvrez-en un, appuyez sur **Run** (Exécuter) et utilisez les boutons de la scène. **Electronics** (Électronique) vous rapproche de la carte. Enregistrez le projet et il devient le vôtre, à modifier comme vous le souhaitez.

## Rues et voitures

### Parking avec barrière

![Une voiture rouge attend à la barrière du parking, à côté de l'Arduino, de la plaque d'essai et de l'écran LCD](../../../../assets/docs/worlds/place-parking.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-smart-parking-3d).
Arduino Uno, quatre HC-SR04, un servo, un écran LCD 16x2 avec I2C, deux LED.

Un HC-SR04 voit la voiture à l'entrée, trois surveillent les places. La barrière ne se lève que s'il y a une place libre, et elle attend que la voiture soit passée avant de redescendre. L'écran LCD indique combien de places il reste.

- **Dans la scène :** envoyez des voitures, faites partir une voiture garée en cliquant dessus, ou lancez une heure de pointe. **Sensors** (Capteurs) affiche ou masque ce que voit chaque HC-SR04.
- **À modifier :** la distance à laquelle une voiture est considérée comme en attente (`CAR_WAITING`) et comme garée (`SPACE_TAKEN`).

### Feu tricolore avec bouton de traversée

![Deux feux tricolores à un passage piéton, une voiture miniature bleue attend et deux silhouettes traversent, à côté de l'Arduino](../../../../assets/docs/worlds/place-crossing.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-traffic-light-crossing-3d).
Arduino Uno, cinq LED, un bouton-poussoir, un HC-SR04.

Les voitures ont le vert jusqu'à ce que quelqu'un appuie sur le bouton. Le programme attend alors un moment sans voiture à proximité, jamais plus de douze secondes, arrête les voitures et laisse traverser les piétons.

- **Dans la scène :** envoyez des piétons et des voitures, appuyez vous-même sur le bouton, ou envoyez quelqu'un de pressé qui ne regarde pas le feu.
- **À modifier :** `CAR_NEAR`, la distance à laquelle une voiture doit se trouver pour compter, et `LONGEST_WAIT`, le temps maximal que les piétons attendent après avoir appuyé sur le bouton.

### Capteur de parking de garage

![Une voiture miniature bleue recule dans un garage en contreplaqué avec le capteur de distance et trois LED sur son mur du fond](../../../../assets/docs/worlds/place-garage.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-garage-parking-sensor-3d).
Arduino Uno, un HC-SR04, trois LED, un buzzer.

Le HC-SR04 sur le mur du fond mesure la distance de la voiture. Le feu passe du vert au jaune puis au rouge, et le buzzer bipe plus vite à mesure que la voiture approche.

- **Dans la scène :** faites entrer la voiture avec les touches fléchées, avec les deux pédales ou en la faisant glisser, et arrêtez-vous sur la ligne. **Follow the light** (Suivre le feu) conduit pour vous.
- **À modifier :** `SLOW_DOWN` et `STOP`, les distances du feu jaune et du feu rouge, et `BEEP_FAST` et `BEEP_SLOW`, la fréquence des bips du buzzer.

### Lampadaires

![Des maisons en carton au crépuscule avec trois lampadaires, celui du milieu allumé au-dessus d'une silhouette sur le trottoir, à côté de l'Arduino](../../../../assets/docs/worlds/place-lamps.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-street-lamps-3d).
Arduino Uno, trois LED, un capteur de lumière, un capteur PIR.

Le jour, les trois lampadaires sont éteints. Quand il fait nuit, celui du milieu s'allume, et les trois s'allument pendant quelques secondes quand quelqu'un passe.

- **Dans la scène :** il s'ouvre le soir. Envoyez quelqu'un se promener et les trois lampadaires s'allument pour lui. Déplacez le soleil jusqu'à midi et les lampadaires restent éteints, qui que ce soit qui passe. Retirez le fil de la broche 9, et la nuit, les gens trébuchent sur le boîtier du trottoir. Un compteur compare l'énergie avec des lampadaires qui ne s'éteignent jamais.
- **À modifier :** `DARK`, à partir de quelle valeur il fait nuit (il fait de nouveau jour 150 en dessous), et `STAY_ON`, combien de temps les lampadaires restent allumés après le dernier mouvement.

## Maison

### Pièce connectée

![Une maquette de salon avec une lampe allumée, le store sur son servo et le ventilateur dans le mur, à côté de l'ESP32 et de son écran OLED](../../../../assets/docs/worlds/place-room.webp)

[Ouvrir le projet](https://velxio.dev/example/esp32-smart-room-3d).
ESP32, un capteur PIR, un capteur de lumière, un DHT22, deux LED, un servo, un ventilateur derrière un transistor, un écran OLED.

Les lampes ne s'allument que lorsqu'il fait sombre et que quelqu'un est là, et le ventilateur ne tourne que lorsqu'il fait chaud et que quelqu'un est là : il évacue l'air chaud. Le store se ferme quand le soleil est fort, même dans une pièce vide. Le panneau compare l'énergie des lampes et du ventilateur avec celle d'une pièce où ils restent actifs.

- **Dans la scène :** faites entrer et sortir quelqu'un, déplacez le soleil, allumez le chauffage, ou laissez la personne dormir : un PIR voit le mouvement, pas les personnes.
- **À modifier :** `EMPTY_AFTER`, le temps sans mouvement avant que les lampes s'éteignent, et `DARK`, à partir de quelle valeur les lampes sont nécessaires (`NOT_DARK`, où elles ne sont plus nécessaires, le suit).

### Ventilateur avec thermostat

![Une boîte transparente avec deux ampoules, un thermomètre et un ventilateur, à côté de l'Arduino, d'un bouton rotatif et d'un écran LCD](../../../../assets/docs/worlds/place-fan.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-temperature-fan-3d).
Arduino Uno, un DHT22, un potentiomètre, un ventilateur derrière un MOSFET, un écran LCD 16x2 avec I2C, une LED.

Deux ampoules chauffent l'air d'une boîte transparente, et le bouton rotatif règle la température souhaitée à l'intérieur. Plus la boîte est chaude, plus le ventilateur souffle vite l'air, et près de la consigne il reste à l'arrêt.

- **Dans la scène :** tournez le bouton rotatif à la souris, allumez chaque ampoule ou changez la température extérieure. Un ventilateur ne produit pas de froid : par temps chaud, il fait entrer la chaleur.
- **À modifier :** `START` et `FULL`, combien de degrés au-dessus de la consigne déclenchent le ventilateur et le font passer à pleine vitesse.

### Alarme gaz et incendie

![Une bouteille de gaz, un tuyau en cuivre avec une vanne actionnée par un servo, un brûleur et un ventilateur extracteur, à côté de l'Arduino](../../../../assets/docs/worlds/place-kitchen.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-gas-fire-kitchen-3d).
Arduino Uno, un capteur de gaz, un capteur de flamme, un servo, un ventilateur derrière un MOSFET, un buzzer, deux LED.

En présence de gaz, le servo ferme la vanne, le ventilateur purifie l'air et le buzzer retentit. Le gaz ne revient que lorsque l'air est resté propre pendant un moment.

- **Dans la scène :** laissez échapper du gaz sans flamme, allumez la cuisinière ou mettez un tissu en feu, et comparez ce que lisent les deux capteurs.
- **À modifier :** `GAS_ALARM` et `FIRE_ALARM`, et observez ce qui se passe quand ils sont trop proches de la valeur normale.

C'est une leçon sur les capteurs. Le gaz réel nécessite un détecteur certifié.

### Serrure de porte à clavier

![Une boîte en bois avec une montre à gousset derrière sa fenêtre, un servo maintient le pêne de la porte, à côté du clavier et de l'écran LCD](../../../../assets/docs/worlds/place-door.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-keypad-door-lock-3d).
Arduino Uno, un clavier 4x4, un écran LCD 16x2 avec I2C, un servo, deux LED, un buzzer.

Les quatre bons chiffres déverrouillent le pêne de la boîte pendant cinq secondes. Après trois codes erronés, la serrure refuse pendant un moment.

- **Dans la scène :** cliquez sur les touches et poussez la porte. Le code est sur la note jaune. Un inconnu essaie les codes que les gens préfèrent.
- **À modifier :** `CODE`, dans le sketch et dans `world/main.js`, `OPEN_TIME`, combien de temps le pêne reste reculé, et `MOST_WRONG`, combien de codes erronés sont nécessaires avant que la serrure refuse.

### Alarme de nuit

![Une maison miniature ouverte, une silhouette à sa porte devant le HC-SR04 et une LED rouge allumée au-dessus, à côté de l'ESP32](../../../../assets/docs/worlds/place-alarm.webp)

[Ouvrir le projet](https://velxio.dev/example/esp32-night-alarm-3d).
ESP32, un capteur PIR, un HC-SR04, un bouton-poussoir, deux LED, un buzzer.

Le bouton arme l'alarme et laisse cinq secondes pour sortir. Ensuite, le HC-SR04 surveille la porte d'entrée et le capteur PIR le salon. Celui qui entre par la porte dispose de cinq secondes pour appuyer sur le bouton, car ce peut être le propriétaire. Celui qui bouge dans le salon est entré par un autre chemin, et la sirène retentit immédiatement.

- **Dans la scène :** envoyez un voleur par la porte ou par la fenêtre, et ramenez le propriétaire chez lui. Appuyez sur le bouton pendant que le propriétaire est sorti, envoyez un voleur et regardez le diamant s'éteindre.
- **À modifier :** `EXIT_TIME` et `ENTRY_TIME`, le temps pour sortir et pour appuyer sur le bouton, et `IN_THE_DOOR`, la distance à laquelle quelqu'un doit se trouver pour compter.

### Poubelle intelligente

![Une poubelle à papier avec un couvercle ouvert soulevé par un servo, une boule de papier y tombe](../../../../assets/docs/worlds/place-bin.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-smart-bin-3d).
Arduino Uno, deux HC-SR04, un servo, un bouton-poussoir, un buzzer, deux LED.

Un HC-SR04 à l'avant voit qui arrive et le servo soulève le couvercle. L'autre, sous le couvercle, mesure la hauteur du papier. Quand la poubelle est pleine, le couvercle reste fermé.

- **Dans la scène :** jetez du papier avec les boutons, ou faites glisser vous-même une boule au-dessus de la poubelle. Quand le couvercle ne s'ouvre pas, elle reste sur la table, jusqu'à ce que vous vidiez la poubelle.
- **À modifier :** `SOMEBODY`, la distance qui ouvre le couvercle, et `BIN_FULL`.

### Radar

![Un capteur de distance tourne sur un servo au-dessus d'une échelle imprimée sur la table, avec une tasse, une canette et une boîte autour](../../../../assets/docs/worlds/place-radar.webp)

[Ouvrir le projet](https://velxio.dev/example/esp32-radar-3d).
ESP32, un HC-SR04 sur un servo, un écran OLED, une LED, un buzzer.

Le servo fait tourner le HC-SR04 d'un côté à l'autre et l'écran OLED dessine ce qu'il trouve. À moins de 7 cm, la LED et le buzzer donnent l'alarme.

- **Dans la scène :** faites glisser la tasse, la boîte et la canette sur le papier et comparez son échelle avec l'écran, ou laissez les petites voitures s'approcher furtivement du radar. Il ne connaît que ce que son faisceau traverse.
- **À modifier :** `TOO_NEAR`, la taille des pas (`STEP`) et le temps accordé au servo pour chacun (`SETTLE`).

## Eau et plantes

### Serre

![Une serre miniature avec des plants de tomates, son toit soulevé par un servo, une pompe dans un bocal d'eau et l'ESP32](../../../../assets/docs/worlds/place-farm.webp)

[Ouvrir le projet](https://velxio.dev/example/esp32-smart-farm-3d).
ESP32, un capteur d'humidité du sol, un DHT22, une pompe derrière un transistor, un servo, un écran OLED, une LED.

La pompe arrose le bac quand le sol est sec, et le servo ouvre le toit quand l'air est chaud.

- **Dans la scène :** déplacez le soleil jusqu'à un midi chaud, laissez la pluie tomber par le toit ouvert ou arrosez à la main. Les plantes sans eau s'affaissent et se dessèchent, un bac inondé les noie, et aucune tomate ne mûrit dans une serre trop chaude.
- **À modifier :** `START_WATER` et `STOP_WATER`. Rapprochez-les et observez à quelle fréquence la pompe démarre. Retirez ensuite le fil jaune du capteur d'humidité du sol : le programme constate que la terre ne devient pas plus humide et arrête la pompe de lui-même.

### Réservoir d'eau

![Un réservoir transparent au-dessus d'une boîte en bois, un tuyau depuis la pompe dans le puits, et trois LED qui indiquent plein, correct et bas](../../../../assets/docs/worlds/place-tank.webp)

[Ouvrir le projet](https://velxio.dev/example/esp32-water-tank-3d).
ESP32, un HC-SR04, une pompe derrière un transistor, trois LED, un bouton-poussoir, un buzzer.

Le HC-SR04 regarde vers le bas en direction de l'eau et le programme remplit le réservoir entre deux limites. Quand la pompe tourne et que l'eau ne monte pas, il l'arrête, fait retentir le buzzer et attend le bouton.

- **Dans la scène :** ouvrez le robinet, ou asséchez le puits et regardez l'alarme attendre le bouton.
- **À modifier :** `START_FILL` et `STOP_FILL`, et le temps dont dispose la pompe pour faire monter l'eau (`MUST_RISE_IN`).

## Comment est écrit un prototype

`world.html` est court : il charge la scène. Les fichiers de la scène se trouvent dans le dossier `world/`, un petit fichier pour chaque élément. Ce que tous ces projets partagent, la carte, les composants, les fils, la caméra et le panneau, se trouve dans une bibliothèque, et la scène l'utilise par son nom : `velxio/bench`. Ce n'est pas un fichier du projet, il n'y a donc rien dedans que vous deviez conserver.

| Fichier | Ce qu'il contient |
| --- | --- |
| `sketch.ino` | Le micrologiciel. Il ne sait rien de la scène |
| `world/main.js` | Le premier à lire : les noms des composants, l'emplacement de chacun, les boutons et ce qui se passe à chaque étape |
| Les autres fichiers de `world/` | Les éléments de cette scène, un par fichier : `tank.js` est le réservoir, `car.js` la voiture |

Vous ne placez pas les fils à la main. `main.js` indique où se trouvent la carte, la plaque d'essai et les capteurs, et `createBench` lit le circuit de votre canevas et les relie. Modifiez le circuit et la table suit. Voici un exemple du parking :

```js
import { createBench } from 'velxio/bench';

const bench = await createBench(stage, {
  y: 6,                                     // the top of the table
  places: {
    board: { x: -203, z: -10 },
    breadboard: { x: -106, z: -10 },
    lcd: { x: -160, z: -92, turn: -30 },
    sonar1: { x: 92, z: -96 },
  },
});
```

`lcd` et `sonar1` sont les noms des composants sur le canevas. Tout est exprimé en millimètres depuis le milieu de la table : `x` vers la droite, `z` vers vous, `y` vers le haut. `turn` est en degrés. Un composant sans emplacement propre va sur la plaque d'essai s'il peut y être branché, et à côté sinon.

Si vous adaptez la scène à un circuit qui est le vôtre, où les composants portent d'autres noms, modifiez-les en haut de `main.js`. Lorsqu'un composant manque, le panneau de la scène indique lequel. Les textes sur la table se trouvent aussi dans `main.js`, avec les broches du projet, comme dans `small: 'servo, pin 9'` : écrivez les vôtres à cet endroit.

Pour écrire votre propre scène de la même manière, consultez [Créer une scène avec velxio/bench](/docs/fr/worlds/bench/). Un projet que vous avez enregistré auparavant peut contenir une copie de la bibliothèque dans `world/bench/` : il fonctionne comme avant, et vous pouvez le laisser tel quel.

## Demandez-en un à Velxio AI

Dans [**Auto**](/docs/fr/ai/agent-mode/), dites ce dont vous avez besoin, par exemple *un parking avec une barrière et un Arduino Uno*. Velxio AI part du projet terminé : il apporte le circuit et son programme, et vous indique qu'il existe un World pour cela.

Le World arrive quand vous le souhaitez. Dites *en 3D* dans votre demande, ou *ajoutez le World 3D* plus tard, et la scène est ajoutée au circuit de votre canevas, qui reste tel quel.

Vous pouvez aussi demander des modifications dans la scène : dites ce que vous voulez voir, et il modifie le seul fichier qui contient cet élément.

Pour quelque chose qui ne figure pas sur cette page :

- **Nommez le projet qui ressemble le plus au vôtre**, et dites *en 3D* : *comme le parking en 3D, mais la barrière s'ouvre avec un bouton*. Il part de là et n'écrit que ce qui est différent.
- **Quand rien ne ressemble à votre projet, commencez par votre circuit** : *placez ce circuit sur une table en 3D*. La carte, les composants et les fils sont immédiatement disposés là, et chaque capteur dispose d'un curseur.
- **Demandez ensuite une chose à la fois** : *accrochez une barrière au servo*, *faites venir une voiture que le capteur voit*. Appuyez sur **Run** après chaque demande, et signalez ce qui ne va pas avant de passer à la suivante.

Claude Code et Codex peuvent faire de même depuis votre terminal : consultez [Créer des World 3D depuis votre propre agent](/docs/fr/ai/connect-external-agent/#3d-worlds).
