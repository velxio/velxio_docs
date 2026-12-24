---
title: Projets du quotidien
description: Des projets terminés avec un circuit, son firmware et un prototype 3D que le circuit pilote. Ouvrez-en un, appuyez sur Run, et faites-en le vôtre.
sidebar:
  order: 1.5
---

Voici les projets les plus souvent réalisés, chacun terminé : le circuit, le firmware et un [World](/docs/fr/worlds/overview/) avec le prototype posé sur une table. La carte, la breadboard, les capteurs et les fils qu'il contient sont ceux du circuit, à leur taille réelle. Le capteur à ultrasons mesure la voiture qui attend à la barrière, et la barrière se lève parce que le servo a tourné. Retirez un fil sur le canevas et la table réagit comme une vraie : un servo privé de son 5 V reste immobile, et un capteur privé de son GND ne mesure rien.

Ouvrez-en un, appuyez sur **Run** (Exécuter) et utilisez les boutons de la scène. **Electronics** (Électronique) vous rapproche de la carte. Enregistrez le projet et il devient le vôtre, à modifier comme vous le souhaitez.

## Rues et voitures

### Parking avec barrière

![Une voiture rouge attend à la barrière du parking, à côté de l'Arduino, de la breadboard et de l'écran LCD](../../../../assets/docs/worlds/place-parking.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-smart-parking-3d).
Arduino Uno, quatre HC-SR04, un servo, un LCD 16x2 en I2C, deux LED.

Un HC-SR04 voit la voiture à l'entrée, trois surveillent les places. La barrière ne se lève que s'il reste une place libre, et elle attend que la voiture soit passée avant de redescendre. L'écran LCD indique combien de places il reste.

- **Dans la scène :** envoyez des voitures, faites partir une voiture stationnée en cliquant dessus, ou lancez une heure de pointe. **Sensors** (Capteurs) affiche ou masque ce que voit chaque HC-SR04.
- **Pour modifier :** la distance à laquelle une voiture est considérée en attente (`CAR_WAITING`) et stationnée (`SPACE_TAKEN`).

### Feu tricolore avec bouton piéton

![Deux feux tricolores à un passage piéton, une voiture miniature bleue attend et deux personnages traversent, à côté de l'Arduino](../../../../assets/docs/worlds/place-crossing.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-traffic-light-crossing-3d).
Arduino Uno, cinq LED, un bouton-poussoir, un HC-SR04.

Les voitures ont le feu vert tant que personne n'appuie sur le bouton. Le programme attend alors un moment où aucune voiture n'est proche, jamais plus de douze secondes, arrête les voitures et laisse les gens traverser.

- **Dans la scène :** envoyez des personnes et des voitures, appuyez vous-même sur le bouton, ou envoyez quelqu'un de pressé qui ne regarde pas le feu.
- **Pour modifier :** `CAR_NEAR`, la distance à laquelle une voiture doit se trouver pour être prise en compte, et `LONGEST_WAIT`, l'attente maximale des personnes après avoir appuyé sur le bouton.

### Capteur de stationnement de garage

![Une voiture miniature bleue recule dans un garage en contreplaqué, avec le capteur de distance et trois LED sur son mur du fond](../../../../assets/docs/worlds/place-garage.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-garage-parking-sensor-3d).
Arduino Uno, un HC-SR04, trois LED, un buzzer.

Le HC-SR04 fixé au mur du fond mesure la distance à laquelle se trouve la voiture. Le témoin passe du vert au jaune puis au rouge, et le buzzer bipe de plus en plus vite à mesure que la voiture s'approche.

- **Dans la scène :** faites entrer la voiture avec les touches fléchées, avec les deux pédales ou en la faisant glisser, et arrêtez-la sur la ligne. **Follow the light** (Suivre le témoin) conduit à votre place.
- **Pour modifier :** `SLOW_DOWN` et `STOP`, les distances du témoin jaune et du témoin rouge, ainsi que `BEEP_FAST` et `BEEP_SLOW`, la fréquence des bips du buzzer.

### Lampadaires

![Des maisons en carton au crépuscule avec trois lampadaires, celui du milieu allumé au-dessus d'un personnage sur le trottoir, à côté de l'Arduino](../../../../assets/docs/worlds/place-lamps.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-street-lamps-3d).
Arduino Uno, trois LED, un capteur de lumière, un capteur PIR.

Le jour, les trois lampadaires sont éteints. Quand il fait nuit, celui du milieu s'allume, et les trois s'allument pendant quelques secondes lorsqu'une personne passe.

- **Dans la scène :** la scène s'ouvre le soir. Envoyez quelqu'un se promener et les trois lampadaires s'allument pour cette personne. Déplacez le soleil jusqu'à midi et les lampadaires restent éteints, quelle que soit la personne qui passe. Retirez le fil de la broche 9 et, la nuit, les gens trébuchent sur la boîte posée sur le trottoir. Un compteur compare l'énergie consommée avec celle de lampadaires qui ne s'éteignent jamais.
- **Pour modifier :** `DARK`, le seuil à partir duquel il fait nuit (il fait de nouveau jour 150 unités en dessous), et `STAY_ON`, la durée pendant laquelle les lampadaires restent allumés après le dernier mouvement.

## Maison

### Pièce intelligente

![Une maquette de salon avec une lampe allumée, le volet sur son servo et le ventilateur dans le mur, à côté de l'ESP32 et de son écran OLED](../../../../assets/docs/worlds/place-room.webp)

[Ouvrir le projet](https://velxio.dev/example/esp32-smart-room-3d).
ESP32, un capteur PIR, un capteur de lumière, un DHT22, deux LED, un servo, un ventilateur derrière un transistor, un écran OLED.

Les lampes ne s'allument que lorsqu'il fait nuit et que quelqu'un est présent, et le ventilateur ne tourne que lorsqu'il fait chaud et que quelqu'un est présent : il extrait l'air chaud. Le volet se ferme lorsque le soleil est fort, même dans une pièce vide. Le panneau compare la consommation d'énergie des lampes et du ventilateur à celle d'une pièce où ils restent allumés.

- **Dans la scène :** faites entrer et sortir une personne, déplacez le soleil, allumez le radiateur, ou laissez la personne dormir : un PIR détecte les mouvements, pas les personnes.
- **Pour modifier :** `EMPTY_AFTER`, le délai sans mouvement avant que les lampes ne s'éteignent, et `DARK`, le seuil à partir duquel les lampes sont nécessaires (`NOT_DARK`, le seuil à partir duquel elles ne le sont plus, le suit).

### Ventilateur avec thermostat

![Une boîte transparente avec deux ampoules, un thermomètre et un ventilateur, à côté de l'Arduino, d'un bouton rotatif et d'un écran LCD](../../../../assets/docs/worlds/place-fan.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-temperature-fan-3d).
Arduino Uno, un DHT22, un potentiomètre, un ventilateur derrière un MOSFET, un LCD 16x2 en I2C, une LED.

Deux ampoules chauffent l'air d'une boîte transparente, et le bouton rotatif règle la température souhaitée à l'intérieur. Plus la boîte est chaude, plus le ventilateur souffle l'air vite vers l'extérieur, et près de la consigne il s'arrête.

- **Dans la scène :** tournez le bouton rotatif avec la souris, allumez ou éteignez chaque ampoule, ou modifiez la température extérieure. Un ventilateur ne produit pas de froid : par temps chaud, il fait entrer la chaleur.
- **Pour modifier :** `START` et `FULL`, le nombre de degrés de dépassement au-delà duquel le ventilateur démarre et celui auquel il atteint sa vitesse maximale.

### Alarme gaz et incendie

![Une bouteille de gaz, un tuyau en cuivre avec une vanne tournée par un servo, un brûleur et un ventilateur extracteur, à côté de l'Arduino](../../../../assets/docs/worlds/place-kitchen.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-gas-fire-kitchen-3d).
Arduino Uno, un capteur de gaz, un capteur de flamme, un servo, un ventilateur derrière un MOSFET, un buzzer, deux LED.

En présence de gaz, le servo ferme la vanne, le ventilateur purge l'air et le buzzer retentit. Le gaz ne revient qu'après que l'air est resté propre pendant un certain temps.

- **Dans la scène :** laissez échapper du gaz sans flamme, allumez la cuisinière ou mettez le feu à un chiffon, et comparez ce que lisent les deux capteurs.
- **Pour modifier :** `GAS_ALARM` et `FIRE_ALARM`, et observez ce qui se passe lorsqu'ils sont trop proches de la valeur normale.

Il s'agit d'une démonstration pédagogique sur les capteurs. Un gaz réel exige un détecteur certifié.

### Serrure de porte avec clavier

![Une boîte en bois avec une montre à gousset derrière sa fenêtre, un servo maintient le pêne de la porte, à côté du clavier et de l'écran LCD](../../../../assets/docs/worlds/place-door.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-keypad-door-lock-3d).
Arduino Uno, un clavier 4x4, un LCD 16x2 en I2C, un servo, deux LED, un buzzer.

Les quatre chiffres corrects actionnent le pêne de la boîte pendant cinq secondes. Après trois codes erronés, la serrure bloque les tentatives pendant un certain temps.

- **Dans la scène :** cliquez sur les touches et poussez la porte. Le code figure sur la note jaune. Un inconnu essaie les codes les plus utilisés.
- **Pour modifier :** `CODE`, dans le sketch et dans `world/main.js`, `OPEN_TIME`, la durée pendant laquelle le pêne reste retiré, et `MOST_WRONG`, le nombre de codes erronés nécessaires pour que la serrure bloque.

### Alarme nocturne

![Une maquette de maison en coupe, un personnage à sa porte devant le HC-SR04 et une LED rouge allumée au-dessus, à côté de l'ESP32](../../../../assets/docs/worlds/place-alarm.webp)

[Ouvrir le projet](https://velxio.dev/example/esp32-night-alarm-3d).
ESP32, un capteur PIR, un HC-SR04, un bouton-poussoir, deux LED, un buzzer.

Le bouton arme l'alarme et laisse cinq secondes pour sortir. Ensuite, le HC-SR04 surveille la porte d'entrée et le capteur PIR le salon. Toute personne qui entre par la porte dispose de cinq secondes pour appuyer sur le bouton, car ce peut être le propriétaire. Toute personne qui bouge dans le salon est entrée autrement, et la sirène retentit immédiatement.

- **Dans la scène :** envoyez un voleur par la porte ou par la fenêtre, et faites rentrer le propriétaire. Appuyez sur le bouton pendant que le propriétaire est absent, envoyez un voleur et voyez le diamant disparaître.
- **Pour modifier :** `EXIT_TIME` et `ENTRY_TIME`, le temps pour sortir et pour appuyer sur le bouton, et `IN_THE_DOOR`, la distance à laquelle une personne doit se trouver pour être prise en compte.

### Poubelle intelligente

![Une corbeille à papier avec un couvercle ouvert soulevé par un servo, une boule de papier tombe dedans](../../../../assets/docs/worlds/place-bin.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-smart-bin-3d).
Arduino Uno, deux HC-SR04, un servo, un bouton-poussoir, un buzzer, deux LED.

Un HC-SR04 à l'avant voit qui approche et le servo soulève le couvercle. L'autre, sous le couvercle, mesure la hauteur du papier. Lorsque la poubelle est pleine, le couvercle reste fermé.

- **Dans la scène :** jetez du papier avec les boutons ou faites glisser vous-même une boule au-dessus de la poubelle. Quand le couvercle ne s'ouvre pas, la boule reste sur la table jusqu'à ce que vous vidiez la poubelle.
- **Pour modifier :** `SOMEBODY`, la distance qui ouvre le couvercle, et `BIN_FULL`.

### Radar

![Un capteur de distance tourne sur un servo au-dessus d'une échelle imprimée sur la table, avec une tasse, une canette et une boîte autour](../../../../assets/docs/worlds/place-radar.webp)

[Ouvrir le projet](https://velxio.dev/example/esp32-radar-3d).
ESP32, un HC-SR04 monté sur un servo, un écran OLED, une LED, un buzzer.

Le servo fait pivoter le HC-SR04 d'un côté à l'autre et l'écran OLED dessine ce qu'il détecte. À moins de 7 cm, la LED et le buzzer déclenchent l'alarme.

- **Dans la scène :** faites glisser la tasse, la boîte et la canette sur la feuille et comparez son échelle avec l'écran, ou laissez les voitures jouets s'approcher furtivement du radar. Il ne connaît que ce que son faisceau balaie.
- **Pour modifier :** `TOO_NEAR`, la taille des pas (`STEP`) et le temps accordé au servo pour chacun (`SETTLE`).

## Eau et plantes

### Serre

![Une serre miniature avec des plants de tomates, son toit soulevé par un servo, une pompe dans un bocal d'eau et l'ESP32](../../../../assets/docs/worlds/place-farm.webp)

[Ouvrir le projet](https://velxio.dev/example/esp32-smart-farm-3d).
ESP32, un capteur d'humidité du sol, un DHT22, une pompe derrière un transistor, un servo, un écran OLED, une LED.

La pompe arrose le bac lorsque le sol est sec, et le servo ouvre le toit lorsque l'air est chaud.

- **Dans la scène :** déplacez le soleil jusqu'à un midi très chaud, laissez la pluie entrer par le toit ouvert ou arrosez à la main. Les plantes privées d'eau flétrissent et se dessèchent, un bac inondé les noie, et aucune tomate ne mûrit dans une serre trop chaude.
- **Pour modifier :** `START_WATER` et `STOP_WATER`. Rapprochez-les et observez la fréquence de démarrage de la pompe. Retirez ensuite le fil jaune du capteur d'humidité du sol : le programme constate que la terre ne devient pas plus humide et arrête la pompe de lui-même.

### Réservoir d'eau

![Un réservoir transparent au-dessus d'une caisse en bois, un tuyau depuis la pompe dans le puits, et trois LED qui indiquent plein, correct et bas](../../../../assets/docs/worlds/place-tank.webp)

[Ouvrir le projet](https://velxio.dev/example/esp32-water-tank-3d).
ESP32, un HC-SR04, une pompe derrière un transistor, trois LED, un bouton-poussoir, un buzzer.

Le HC-SR04 regarde le niveau de l'eau vers le bas et le programme remplit le réservoir entre deux limites. Lorsque la pompe tourne sans que le niveau monte, il l'arrête, fait retentir le buzzer et attend que l'on appuie sur le bouton.

- **Dans la scène :** ouvrez le robinet, ou videz le puits et voyez l'alarme attendre que l'on appuie sur le bouton.
- **Pour modifier :** `START_FILL` et `STOP_FILL`, ainsi que le temps dont dispose la pompe pour faire monter l'eau (`MUST_RISE_IN`).

## Comment est écrit un prototype

`world.html` est court : il charge la scène. Les fichiers de la scène sont dans le dossier `world/`, un petit fichier par élément. Les éléments communs à tous ces projets se trouvent dans `world/bench/`, et vous pouvez les laisser tels quels.

| Fichier | Ce qu'il contient |
| --- | --- |
| `sketch.ino` | Le firmware. Il ne sait rien de la scène |
| `world/main.js` | Le fichier à lire en premier : les noms des composants, l'emplacement de chacun, les boutons et ce qui se passe à chaque étape |
| Les autres dans `world/` | Les éléments de cette scène, un par fichier : `tank.js` est le réservoir, `car.js` la voiture |
| `world/bench/bench.js` | Dispose sur la table la carte, la breadboard, les composants et les fils du circuit |
| `world/bench/circuit.js` | Ce que le circuit dit et entend, d'après les noms des composants sur le canevas |
| `world/bench/parts.js` | Les modèles des composants réels, par nom |
| `world/bench/stage.js`, `world/bench/panel.js` | La caméra et la lumière ; les boutons et les valeurs numériques affichées au-dessus de la scène |

Vous ne placez pas les fils à la main. `main.js` indique où se trouvent la carte, la breadboard et les capteurs, et `bench.js` lit le circuit depuis votre canevas et les relie. Modifiez le circuit et la table suit. Voici un extrait du parking :

```js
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

`lcd` et `sonar1` sont les noms des composants sur le canevas. Tout est exprimé en millimètres depuis le centre de la table : `x` vers la droite, `z` vers vous, `y` vers le haut. `turn` est en degrés. Un composant sans emplacement propre va sur la breadboard s'il peut y être enfiché, et à côté sinon.

Si vous adaptez la scène à un circuit qui est le vôtre, où les composants portent d'autres noms, modifiez-les en haut de `main.js`. Lorsqu'un composant est manquant, le panneau de la scène indique lequel.

La façon dont un World communique avec le circuit est décrite dans [Écrire votre propre World](/docs/fr/worlds/write-your-own/).

## Demandez à Velxio AI d'en créer un

Dans [**Auto**](/docs/fr/ai/agent-mode/), indiquez ce dont vous avez besoin, par exemple *un parking avec une barrière et un Arduino Uno*. Velxio AI part du projet terminé : il apporte le circuit et son programme, et vous indique qu'il existe un World pour ce projet.

Le World est ajouté quand vous le souhaitez. Dites *en 3D* dans votre demande, ou *ajouter le World 3D* plus tard, et la scène est ajoutée au circuit sur votre canevas, qui reste tel quel.

Vous pouvez aussi demander des modifications dans la scène : dites ce que vous voulez voir, et il modifie le seul fichier concerné.
