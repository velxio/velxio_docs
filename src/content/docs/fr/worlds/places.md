---
title: Projets du quotidien
description: Des projets terminés avec un circuit, son firmware et un prototype 3D que le circuit pilote. Ouvrez-en un, appuyez sur Run et transformez-le en le vôtre.
sidebar:
  order: 1.5
---

Voici les projets que les gens construisent le plus, chacun terminé : le circuit, le firmware et un [World](/docs/fr/worlds/overview/) avec le prototype sur une table. La carte, la plaque d'essai, les capteurs et les fils qu'il contient sont ceux du circuit, à leur taille réelle. Le capteur à ultrasons mesure la voiture qui attend à la barrière, et la barrière se lève parce que le servo a tourné. Coupez un fil sur le canevas et il cesse de fonctionner sur la table aussi.

Ouvrez-en un, appuyez sur **Run** (Exécuter) et utilisez les boutons de la scène. **Electronics** (Électronique) vous rapproche de la carte. Enregistrez le projet et il devient le vôtre, à modifier comme vous le souhaitez.

## Rues et voitures

### Parking avec barrière

![Une voiture rouge attend à la barrière du parking, à côté de l'Arduino, de la plaque d'essai et de l'écran LCD](../../../../assets/docs/worlds/place-parking.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-smart-parking-3d).
Arduino Uno, quatre HC-SR04, un servo, un LCD 16x2 avec I2C, deux LED.

Un HC-SR04 voit la voiture à l'entrée, trois surveillent les places. La barrière ne se lève que s'il y a une place libre, et elle attend que la voiture soit passée avant de redescendre. L'écran LCD indique combien de places restent.

- **Dans la scène :** envoyez des voitures, faites partir une voiture garée en cliquant dessus, ou lancez une heure de pointe. **Sensors** (Capteurs) affiche ou masque ce que voit chaque HC-SR04.
- **À modifier :** la distance à laquelle une voiture compte comme en attente (`CAR_WAITING`) et comme garée (`SPACE_TAKEN`).

### Feu tricolore avec bouton de passage piéton

![Deux feux tricolores à un passage piéton, une voiture miniature bleue attend et deux silhouettes traversent, à côté de l'Arduino](../../../../assets/docs/worlds/place-crossing.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-traffic-light-crossing-3d).
Arduino Uno, cinq LED, un bouton-poussoir, un HC-SR04.

Les voitures ont le vert jusqu'à ce que quelqu'un appuie sur le bouton. Le programme attend alors un moment sans voiture à proximité, jamais plus de douze secondes, arrête les voitures et laisse les piétons traverser.

- **Dans la scène :** envoyez des piétons et des voitures, appuyez vous-même sur le bouton, ou envoyez quelqu'un de pressé qui ne regarde pas le feu.
- **À modifier :** `CAR_NEAR`, la distance à laquelle une voiture doit être pour compter, et `LONGEST_WAIT`, le temps maximal d'attente des piétons après avoir appuyé sur le bouton.

### Capteur de stationnement de garage

![Une voiture miniature bleue recule dans un garage en contreplaqué, avec le capteur de distance et trois LED sur son mur du fond](../../../../assets/docs/worlds/place-garage.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-garage-parking-sensor-3d).
Arduino Uno, un HC-SR04, trois LED, un buzzer.

Le HC-SR04 fixé au mur du fond mesure la distance de la voiture. La lumière passe du vert au jaune puis au rouge, et le buzzer bipe de plus en plus vite à mesure que la voiture approche.

- **Dans la scène :** faites entrer la voiture avec les touches fléchées, avec les deux pédales ou en la faisant glisser, et arrêtez-la sur la ligne. **Follow the light** (Suivre la lumière) la conduit à votre place.
- **À modifier :** `SLOW_DOWN` et `STOP`, les distances du feu jaune et du feu rouge, ainsi que `BEEP_FAST` et `BEEP_SLOW`, la fréquence des bips du buzzer.

### Lampadaires

![Des maisons en carton au crépuscule avec trois lampadaires, celui du milieu allumé au-dessus d'un personnage sur le trottoir, à côté de l'Arduino](../../../../assets/docs/worlds/place-lamps.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-street-lamps-3d).
Arduino Uno, trois LED, un capteur de lumière, un capteur PIR.

Le jour, les trois lampadaires sont éteints. Quand la nuit tombe, celui du milieu s'allume, et les trois s'allument pendant quelques secondes lorsqu'un passant s'approche.

- **Dans la scène :** faites passer le soleil de midi à la nuit et envoyez quelqu'un se promener. Sans lampadaire, il trébuche sur la boîte posée sur le trottoir. Un compteur compare l'énergie avec celle de lampadaires qui ne s'éteignent jamais.
- **À modifier :** `DARK` et `BRIGHT`, les deux seuils de luminosité, et `STAY_ON`, la durée pendant laquelle les lampadaires restent allumés après le dernier mouvement.

## Maison

### Pièce intelligente

![Une maquette de salon avec une lampe allumée, le store sur son servo et le ventilateur dans le mur, à côté de l'ESP32 et de son écran OLED](../../../../assets/docs/worlds/place-room.webp)

[Ouvrir le projet](https://velxio.dev/example/esp32-smart-room-3d).
ESP32, un capteur PIR, un capteur de lumière, un DHT22, deux LED, un servo, un ventilateur derrière un transistor, un écran OLED.

Les lampes ne s'allument que lorsqu'il fait sombre et que quelqu'un est présent, et le ventilateur ne tourne que lorsqu'il fait chaud et que quelqu'un est présent. Le store se ferme quand le soleil est fort, même dans une pièce vide. Un compteur compare l'énergie avec celle d'une pièce où tout reste allumé.

- **Dans la scène :** faites entrer et sortir quelqu'un, déplacez le soleil, allumez le chauffage, ou laissez la personne dormir : un PIR voit les mouvements, pas les personnes.
- **À modifier :** `EMPTY_AFTER`, le délai sans mouvement avant que les lampes s'éteignent, et `DARK` et `NOT_DARK`, les deux seuils de luminosité pour les lampes.

### Ventilateur avec thermostat

![Une boîte transparente avec deux ampoules, un thermomètre et un ventilateur, à côté de l'Arduino, d'un bouton rotatif et d'un écran LCD](../../../../assets/docs/worlds/place-fan.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-temperature-fan-3d).
Arduino Uno, un DHT22, un potentiomètre, un ventilateur derrière un MOSFET, un LCD 16x2 avec I2C, une LED.

Deux ampoules chauffent l'air d'une boîte transparente, et le bouton rotatif règle la température souhaitée. Plus la boîte est chaude, plus le ventilateur souffle vite l'air vers l'extérieur, et près de la consigne il s'arrête.

- **Dans la scène :** tournez le bouton rotatif à la souris, allumez ou éteignez chaque ampoule, ou changez la température extérieure. Un ventilateur ne produit pas de froid : par temps chaud, il fait entrer la chaleur.
- **À modifier :** `START` et `FULL`, le nombre de degrés au-dessus de la consigne qui déclenche le ventilateur et le fait passer à pleine vitesse.

### Alarme gaz et incendie

![Une bouteille de gaz, un tuyau en cuivre avec une vanne actionnée par un servo, un brûleur et un ventilateur d'extraction, à côté de l'Arduino](../../../../assets/docs/worlds/place-kitchen.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-gas-fire-kitchen-3d).
Arduino Uno, un capteur de gaz, un capteur de flamme, un servo, un ventilateur derrière un MOSFET, un buzzer, deux LED.

En présence de gaz, le servo ferme la vanne, le ventilateur évacue l'air et le buzzer retentit. Le gaz ne revient que lorsque l'air est resté propre pendant un moment.

- **Dans la scène :** laissez échapper du gaz sans flamme, allumez la cuisinière ou mettez le feu à un chiffon, et comparez ce que lisent les deux capteurs.
- **À modifier :** `GAS_ALARM` et `FIRE_ALARM`, et observez ce qui se passe lorsqu'ils sont trop proches de la valeur normale.

C'est une leçon sur les capteurs. Un vrai gaz nécessite un détecteur certifié.

### Serrure de porte avec clavier

![Une boîte en bois avec une montre à gousset derrière sa vitre, un servo maintient le verrou de la porte, à côté du clavier et de l'écran LCD](../../../../assets/docs/worlds/place-door.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-keypad-door-lock-3d).
Arduino Uno, un clavier 4x4, un LCD 16x2 avec I2C, un servo, deux LED, un buzzer.

Les quatre bons chiffres tirent le verrou de la boîte pendant cinq secondes. Après trois codes erronés, la serrure refuse pendant un moment.

- **Dans la scène :** cliquez sur les touches et poussez la porte. Le code est sur la note jaune. Un inconnu essaie les codes les plus courants.
- **À modifier :** `CODE`, `OPEN_TIME`, la durée pendant laquelle le verrou reste ouvert, et `MOST_WRONG`, le nombre de codes erronés avant que la serrure refuse.

### Alarme nocturne

![Une maison miniature ouverte, un personnage à sa porte devant le HC-SR04 et une LED rouge allumée au-dessus, à côté de l'ESP32](../../../../assets/docs/worlds/place-alarm.webp)

[Ouvrir le projet](https://velxio.dev/example/esp32-night-alarm-3d).
ESP32, un capteur PIR, un HC-SR04, un bouton-poussoir, deux LED, un buzzer.

Le bouton arme l'alarme et laisse cinq secondes pour sortir. Ensuite, le HC-SR04 surveille la porte d'entrée et le capteur PIR le salon. Celui qui entre par la porte dispose de cinq secondes pour appuyer sur le bouton, car ce peut être le propriétaire. Celui qui bouge dans le salon est entré par un autre chemin, et la sirène retentit immédiatement.

- **Dans la scène :** envoyez un voleur par la porte ou par la fenêtre, et ramenez le propriétaire chez lui. Appuyez sur le bouton pendant que le propriétaire est dehors, envoyez un voleur et regardez le diamant disparaître.
- **À modifier :** `EXIT_TIME` et `ENTRY_TIME`, le temps pour sortir et pour appuyer sur le bouton, et `IN_THE_DOOR`, la distance à laquelle quelqu'un doit se trouver pour compter.

### Poubelle intelligente

![Une corbeille à papier avec un couvercle ouvert soulevé par un servo, une boule de papier tombe dedans](../../../../assets/docs/worlds/place-bin.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-smart-bin-3d).
Arduino Uno, deux HC-SR04, un servo, un bouton-poussoir, un buzzer, deux LED.

Un HC-SR04 à l'avant voit qui approche et le servo soulève le couvercle. L'autre, sous le couvercle, mesure la hauteur du papier. Quand la corbeille est pleine, le couvercle reste fermé.

- **Dans la scène :** jetez du papier avec les boutons, ou faites glisser vous-même une boule au-dessus de la corbeille. Quand le couvercle ne s'ouvre pas, la boule reste sur la table, jusqu'à ce que vous vidiez la corbeille.
- **À modifier :** `SOMEBODY`, la distance qui ouvre le couvercle, et `BIN_FULL`.

### Radar

![Un capteur de distance tourne sur un servo au-dessus d'une échelle imprimée sur la table, avec une tasse, une canette et une boîte autour](../../../../assets/docs/worlds/place-radar.webp)

[Ouvrir le projet](https://velxio.dev/example/esp32-radar-3d).
ESP32, un HC-SR04 sur un servo, un écran OLED, une LED, un buzzer.

Le servo fait tourner le HC-SR04 d'un côté à l'autre et l'écran OLED dessine ce qu'il détecte. À moins de 7 cm, la LED et le buzzer déclenchent l'alarme.

- **Dans la scène :** faites glisser la tasse, la boîte et la canette sur le papier et comparez son échelle avec l'écran, ou laissez les voitures jouets s'approcher furtivement du radar. Il ne connaît que ce que son faisceau balaie.
- **À modifier :** `TOO_NEAR`, la taille des pas (`STEP`) et le temps accordé au servo pour chacun (`SETTLE`).

## Eau et plantes

### Serre

![Une serre miniature avec des plants de tomates, son toit soulevé par un servo, une pompe dans un bocal d'eau et l'ESP32](../../../../assets/docs/worlds/place-farm.webp)

[Ouvrir le projet](https://velxio.dev/example/esp32-smart-farm-3d).
ESP32, un capteur d'humidité du sol, un DHT22, une pompe derrière un transistor, un servo, un écran OLED, une LED.

La pompe arrose le bac quand le sol est sec, et le servo ouvre le toit quand l'air est chaud.

- **Dans la scène :** placez le soleil à un midi brûlant, laissez la pluie tomber par le toit ouvert, ou arrosez à la main. Les plantes sans eau se flétrissent et sèchent, et un bac inondé les noie.
- **À modifier :** `START_WATER` et `STOP_WATER`. Rapprochez-les et observez la fréquence à laquelle la pompe démarre.

### Réservoir d'eau

![Un réservoir transparent au-dessus d'une caisse en bois, un tuyau relié à la pompe dans le puits, et trois LED qui indiquent plein, correct et bas](../../../../assets/docs/worlds/place-tank.webp)

[Ouvrir le projet](https://velxio.dev/example/esp32-water-tank-3d).
ESP32, un HC-SR04, une pompe derrière un transistor, trois LED, un bouton-poussoir, un buzzer.

Le HC-SR04 est orienté vers le bas, vers l'eau, et le programme remplit le réservoir entre deux limites. Quand la pompe tourne sans que l'eau monte, il l'arrête, fait retentir le buzzer et attend l'appui sur le bouton.

- **Dans la scène :** ouvrez le robinet ou asséchez le puits.
- **À modifier :** `START_FILL` et `STOP_FILL`, et le temps dont dispose la pompe pour faire monter l'eau (`MUST_RISE_IN`).

## Comment est écrit un prototype

Le World de chaque projet est un dossier. `world.html` est court, et le reste se trouve dans `world/`, un petit fichier par élément :

| Fichier | Contenu |
| --- | --- |
| `sketch.ino` | Le firmware. Il ne connaît rien de la scène |
| `world.html` | La page : quelques lignes qui chargent `world/main.js` |
| `world/main.js` | Les noms des pièces, l'emplacement de chacune, les boutons et ce qui se passe à chaque étape |
| `world/circuit.js` | Ce que le circuit dit et entend, par les noms des pièces sur le canevas |
| `world/bench.js` | Dispose sur la table la carte, la plaque d'essai, les pièces et les fils du circuit |
| `world/parts.js` | Les modèles des pièces réelles, par nom |
| `world/print.js` | Le papier sous le tout, avec les noms imprimés dessus |
| `world/stage.js`, `world/panel.js` | La caméra et la lumière ; les boutons et les nombres au-dessus de la scène |
| Les autres | Une chose chacun : `sonar.js` montre ce que voit un HC-SR04, `tank.js` est le réservoir, `car.js` la voiture |

Vous ne placez pas les fils à la main. `main.js` indique où se trouvent la carte, la plaque d'essai et les capteurs, et `bench.js` lit le circuit de votre canevas et les relie. Modifiez le circuit et la table suit. Voici un extrait du parking :

```js
const bench = await createBench(stage, {
  y: 6,                                     // the top of the table
  places: {
    board: { x: -203, z: -10 },
    breadboard: { x: -106, z: -10 },
    lcd: { x: -160, z: -92 },
    sonarGate: { x: 34, z: 40, turn: -62 },
  },
});
```

`lcd` et `sonarGate` sont les noms des pièces sur le canevas. Tout est exprimé en millimètres depuis le centre de la table : `x` vers la droite, `z` vers vous, `y` vers le haut. `turn` est en degrés. Une pièce sans emplacement propre va sur la plaque d'essai si elle peut y être enfichée, et à côté sinon.

Si vous adaptez la scène à un circuit qui est le vôtre, où les pièces portent d'autres noms, modifiez-les en haut de `main.js`. Si une pièce manque, le panneau de la scène indique laquelle.

La façon dont un World communique avec le circuit est expliquée dans [Écrire votre propre World](/docs/fr/worlds/write-your-own/).

## Demandez à Velxio AI d'en créer un

Dans [**Auto**](/docs/fr/ai/agent-mode/), dites ce dont vous avez besoin, par exemple *un parking avec une barrière et un Arduino Uno*. Velxio AI part du projet terminé : il apporte le circuit et son programme, et vous indique qu'un World est disponible pour celui-ci.

Le World arrive quand vous le souhaitez. Dites *en 3D* dans votre demande, ou *ajoute le World 3D* plus tard, et la scène est ajoutée au circuit de votre canevas, qui reste inchangé.

Vous pouvez aussi demander des modifications dans la scène : dites ce que vous voulez voir, et il modifie le seul fichier qui la contient.
