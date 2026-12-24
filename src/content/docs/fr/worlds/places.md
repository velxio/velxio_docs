---
title: Lieux du quotidien
description: Projets terminés avec un circuit, son firmware et une scène 3D que le circuit pilote. Ouvrez-en un, appuyez sur Run, et transformez-le en vôtre.
sidebar:
  order: 1.5
---

Voici les projets que les gens construisent le plus, chacun terminé : le circuit, le firmware et un [World](/docs/fr/worlds/overview/) où il fonctionne. Le capteur à ultrasons du circuit mesure la voiture qui attend à la barrière, et la barrière se lève parce que le servomoteur du circuit a tourné. Coupez un fil sur le canevas et il cesse aussi de fonctionner dans la scène.

Ouvrez-en un, appuyez sur **Run** (Exécuter) et utilisez les boutons de la scène. Enregistrez-le et c'est un projet à vous, à modifier comme vous voulez.

## Rues et voitures

### Parking avec barrière

![Une voiture attend à la barrière du parking, sous le panneau qui compte les places libres](../../../../assets/docs/worlds/place-parking.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-smart-parking-3d).
Arduino Uno, quatre HC-SR04, un servomoteur, un LCD 16x2 avec I2C, deux LED.

Un HC-SR04 voit la voiture à l'entrée, trois surveillent les places. La barrière ne se lève que s'il reste une place libre, et elle attend que la voiture soit passée avant de redescendre. L'écran LCD indique combien de places restent.

- **Dans la scène :** envoyez des voitures, faites partir une voiture garée en cliquant dessus, ou déclenchez une heure de pointe. **Sensors** (Capteurs) affiche ou masque ce que voit chaque HC-SR04.
- **À modifier :** la distance à laquelle une voiture compte comme en attente (`CAR_WAITING`) et comme garée (`SPACE_TAKEN`).

### Feu de circulation avec bouton piéton

![Des personnes traversent au passage piéton pendant qu'une voiture attend au feu rouge](../../../../assets/docs/worlds/place-crossing.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-traffic-light-crossing-3d).
Arduino Uno, cinq LED, un bouton-poussoir, un HC-SR04.

Trois LED sont le feu des voitures et deux celui des piétons. Quelqu'un appuie sur le bouton, le programme cherche un moment sans voiture, les arrête et laisse passer les piétons, puis le vert clignote avant de s'éteindre.

- **Dans la scène :** envoyez des piétons et des voitures, ou quelqu'un de pressé qui ne regarde pas le feu.
- **À modifier :** toutes les durées du feu sont en haut du sketch (`WALK_TIME`, `YELLOW_TIME`, `LONGEST_WAIT`).

### Capteur de stationnement pour garage

![Une voiture recule dans le garage vers le capteur de distance et les trois lampes au mur](../../../../assets/docs/worlds/place-garage.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-garage-parking-sensor-3d).
Arduino Uno, un HC-SR04, trois LED, un buzzer.

Le HC-SR04 fixé au mur du fond mesure la distance à la voiture. Le feu passe du vert au jaune puis au rouge, et le buzzer bipe plus vite à mesure que la voiture approche.

- **Dans la scène :** faites entrer la voiture avec les touches fléchées, avec les deux pédales ou en la faisant glisser, et arrêtez la voiture sur la ligne. **Follow the light** (Suivre la lumière) conduit pour vous.
- **À modifier :** `SLOW_DOWN` et `STOP`, les distances du feu jaune et du feu rouge, et la vitesse des bips du buzzer.

### Lampadaires

![Trois lampadaires allumés le soir pendant que quelqu'un passe devant les maisons](../../../../assets/docs/worlds/place-lamps.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-street-lamps-3d).
Arduino Uno, un capteur de lumière, un capteur PIR, trois LED.

Le jour, les lampes sont éteintes ; la nuit, un seul s'allume, et les trois quand quelqu'un passe. C'est un bon premier projet : le sketch est court, et le World montre pourquoi cela compte, car dans le noir, les gens trébuchent sur la boîte posée sur le trottoir.

- **Dans la scène :** faites passer le soleil de midi à la nuit et envoyez quelqu'un se promener.
- **À modifier :** `DARK` et `BRIGHT`. Le capteur donne un nombre plus élevé quand il y a moins de lumière.

## Maison et jardin

### Pièce intelligente

![Un salon avec ses lampes, le store, le ventilateur et l'écran au mur](../../../../assets/docs/worlds/place-room.webp)

[Ouvrir le projet](https://velxio.dev/example/esp32-smart-room-3d).
ESP32, un capteur PIR, un capteur de lumière, un DHT22, deux LED, un servomoteur, un ventilateur derrière un transistor, un OLED.

Les lampes ne s'allument que lorsqu'il fait sombre et que quelqu'un est là, et le ventilateur ne tourne que lorsqu'il fait chaud et que quelqu'un est là. Le store se ferme quand le soleil est fort, même dans une pièce vide. Un compteur compare l'énergie avec celle d'une pièce où tout reste allumé.

- **Dans la scène :** faites entrer et sortir quelqu'un, déplacez le soleil, allumez le radiateur ou laissez la personne dormir : un PIR voit le mouvement, pas les personnes.
- **À modifier :** `EMPTY_AFTER`, le temps sans mouvement avant que les lampes s'éteignent, et `DARK` et `NOT_DARK`, les deux seuils de luminosité pour les lampes.

### Ventilateur de salle de classe

![Une salle de classe avec ses élèves, le ventilateur au mur et le thermomètre](../../../../assets/docs/worlds/place-fan.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-temperature-fan-3d).
Arduino Uno, un DHT22, un potentiomètre, un ventilateur derrière un MOSFET, un LCD 16x2 avec I2C, une LED.

Le bouton rotatif règle la température souhaitée. Plus la salle de classe est chaude, plus le ventilateur de la fenêtre tourne vite, et près de la consigne il s'arrête.

- **Dans la scène :** commencez et terminez le cours, laissez entrer le soleil ou changez la température à l'extérieur. Un ventilateur ne produit pas de froid : par une journée chaude, il fait entrer la chaleur.
- **À modifier :** tournez le bouton rotatif sur le canevas, ou changez `START` et `FULL`, le nombre de degrés de surchauffe qui démarrent le ventilateur et le font passer à pleine vitesse.

### Cuisine avec alarme gaz et incendie

![Une cuisine avec la bouteille de gaz, la vanne, la cuisinière, le ventilateur et l'alarme](../../../../assets/docs/worlds/place-kitchen.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-gas-fire-kitchen-3d).
Arduino Uno, un capteur de gaz, un capteur de flamme, un servomoteur, un ventilateur derrière un MOSFET, un buzzer, deux LED.

Quand il y a du gaz, le servomoteur ferme la vanne, le ventilateur purifie l'air et le buzzer sonne. Le gaz ne revient que lorsque l'air est resté propre un moment.

- **Dans la scène :** laissez échapper du gaz sans flamme, allumez la cuisinière ou mettez le feu à un chiffon, et comparez ce que lisent les deux capteurs.
- **À modifier :** `GAS_ALARM` et `FIRE_ALARM`, et observez ce qui se passe lorsqu'ils sont trop proches de la valeur normale.

C'est une leçon sur les capteurs. Le gaz réel nécessite un détecteur certifié.

### Alarme nocturne

![Une maison la nuit, un voleur qui sort par la fenêtre et la lampe rouge de l'alarme](../../../../assets/docs/worlds/place-alarm.webp)

[Ouvrir le projet](https://velxio.dev/example/esp32-night-alarm-3d).
ESP32, un capteur PIR, un HC-SR04, un bouton-poussoir, un buzzer, deux LED.

Le bouton arme l'alarme et laisse cinq secondes pour sortir. Ensuite, le HC-SR04 surveille la porte d'entrée et le PIR le salon.

- **Dans la scène :** envoyez un voleur par la porte ou par la fenêtre, ou ramenez le propriétaire, qui a cinq secondes pour appuyer sur le bouton.
- **À modifier :** `EXIT_TIME` et `ENTRY_TIME`.

### Serrure de porte avec clavier

![Un visiteur saisit le code sur le clavier à côté de la porte](../../../../assets/docs/worlds/place-door.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-keypad-door-lock-3d).
Arduino Uno, un clavier 4x4, un LCD 16x2 avec I2C, un servomoteur, deux LED, un buzzer.

Les quatre bons chiffres rétractent le pêne pendant cinq secondes. Après trois codes erronés, la serrure refuse pendant un moment.

- **Dans la scène :** cliquez sur les touches du mur, ou tapez sur votre clavier, et poussez la porte. Un inconnu essaie les codes les plus courants.
- **À modifier :** `CODE`, la durée pendant laquelle le pêne reste rétracté, et ce que font trois codes erronés. L'ami dans la scène tape l'ancien code jusqu'à ce que vous changiez aussi `FRIEND_CODE` dans `world/main.js`.

### Poubelle intelligente

![Le couvercle de la poubelle s'ouvre quand quelqu'un arrive avec des déchets](../../../../assets/docs/worlds/place-bin.webp)

[Ouvrir le projet](https://velxio.dev/example/uno-smart-bin-3d).
Arduino Uno, deux HC-SR04, un servomoteur, un bouton-poussoir, un buzzer, deux LED.

Un HC-SR04 à l'avant voit qui arrive et le servomoteur soulève le couvercle. L'autre, sous le couvercle, mesure la hauteur des déchets. Quand la poubelle est pleine, le couvercle reste fermé.

- **Dans la scène :** envoyez des personnes avec des déchets. Quand le couvercle ne s'ouvre pas, elles les laissent tomber par terre, jusqu'à ce que quelqu'un vide la poubelle.
- **À modifier :** `SOMEBODY`, la distance qui ouvre le couvercle, et `BIN_FULL`.

### Radar

![Le capteur balaie le terrain et l'écran dessine ce qu'il trouve](../../../../assets/docs/worlds/place-radar.webp)

[Ouvrir le projet](https://velxio.dev/example/esp32-radar-3d).
ESP32, un HC-SR04 sur un servomoteur, un OLED, une LED, un buzzer.

Le servomoteur fait pivoter le HC-SR04 d'un côté à l'autre et l'OLED dessine ce qu'il trouve. À moins d'un mètre, la LED et le buzzer donnent l'alarme.

- **Dans la scène :** faites glisser la boîte, le canard et l'avion sur le terrain, ou laissez un chat s'approcher en douce du poisson. Le radar ne connaît que ce que son faisceau balaie.
- **À modifier :** `TOO_NEAR`, la taille des pas (`STEP`) et le temps accordé au servomoteur pour chacun (`SETTLE`).

## Eau et plantes

### Serre

![La serre avec ses plantes, la pompe, la cuve d'eau et l'écran](../../../../assets/docs/worlds/place-farm.webp)

[Ouvrir le projet](https://velxio.dev/example/esp32-smart-farm-3d).
ESP32, un capteur d'humidité du sol, un DHT22, une pompe derrière un transistor, un servomoteur, un OLED, une LED.

La pompe arrose le bac quand le sol est sec, et le servomoteur ouvre le toit quand l'air est chaud.

- **Dans la scène :** amenez le soleil à un midi chaud, laissez pleuvoir par le toit ouvert ou arrosez à la main. Les plantes sans eau se fanent et se dessèchent, et un bac inondé les noie.
- **À modifier :** `START_WATER` et `STOP_WATER`. Rapprochez-les et observez à quelle fréquence la pompe démarre.

### Réservoir d'eau

![Le réservoir d'eau sur sa tour, la pompe au puits et le panneau avec trois lampes](../../../../assets/docs/worlds/place-tank.webp)

[Ouvrir le projet](https://velxio.dev/example/esp32-water-tank-3d).
ESP32, un HC-SR04, une pompe derrière un transistor, trois LED, un bouton-poussoir, un buzzer.

Le HC-SR04 regarde vers le bas en direction de l'eau et le programme remplit le réservoir entre deux limites. Quand la pompe tourne et que l'eau ne monte pas, il s'arrête, fait sonner le buzzer et attend le bouton.

- **Dans la scène :** ouvrez le robinet du jardin ou asséchez le puits.
- **À modifier :** `START_FILL` et `STOP_FILL`, et le temps dont la pompe dispose pour faire monter l'eau (`MUST_RISE_IN`).

## Comment un lieu est écrit

Le World de chaque projet est un dossier. `world.html` est court, et le reste se trouve dans `world/`, un petit fichier par élément :

| Fichier | Contenu |
| --- | --- |
| `sketch.ino` | Le firmware. Il ne connaît rien de la scène |
| `world.html` | La page : quelques lignes qui chargent `world/main.js` |
| `world/main.js` | Les noms des pièces, la scène, ses boutons et ce qui se passe à chaque étape |
| `world/circuit.js` | Les pièces du circuit, par leurs noms sur le canevas |
| `world/stage.js` | La caméra, la lumière et le sol |
| `world/panel.js` | Les boutons et les nombres au-dessus de la scène |
| Les autres | Une chose chacun : `barrier.js`, `car.js`, `lamp.js`, `water.js`, `person.js` |

En haut de `main.js` se trouvent les noms des pièces, les mêmes que sur le canevas :

```js
const SONAR_GATE = 'sonarGate';
const SERVO = 'barrier';
const LED_FREE = 'ledFree', LED_FULL = 'ledFull';
```

Si vous adaptez la scène à un circuit qui est le vôtre, où les pièces portent d'autres noms, modifiez-les à cet endroit. Quand une pièce manque, le panneau de la scène indique laquelle.

La façon dont un World communique avec le circuit est décrite dans [Écrire votre propre World](/docs/fr/worlds/write-your-own/).

## Demandez-en un à Velxio AI

Dans [**Auto**](/docs/fr/ai/agent-mode/), dites ce dont vous avez besoin, par exemple *un parking avec une barrière et un Arduino Uno*. Velxio AI part du projet terminé : il apporte le circuit et son programme, et vous indique qu'il existe un World pour celui-ci.

Le World vient quand vous le souhaitez. Dites *en 3D* dans votre demande, ou *ajoutez le World 3D* plus tard, et la scène est ajoutée au circuit sur votre canevas, qui reste tel quel.

Vous pouvez aussi demander des modifications dans la scène : dites ce que vous voulez voir, et il modifie le seul fichier qui la contient.
