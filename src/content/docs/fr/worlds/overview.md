---
title: Mondes 3D
description: Placez votre circuit dans une scène 3D ou 2D. Le firmware de la carte pilote le robot, et les capteurs du robot relisent la scène.
sidebar:
  order: 1
---

Un **monde** place votre circuit dans une scène : un robot sur une piste, une serre, un parking, une cuisine. Le firmware s'exécute sur la carte émulée exactement comme il le ferait sur la vraie. Ce qu'il déplace et allume se voit dans la scène, et ce qui se passe dans la scène est ce que mesurent les capteurs du circuit. Le même code s'exécute ensuite sur le matériel réel.

![Le suiveur de ligne Romeo ESP32-S3 dans son monde, à côté du circuit en cours d'exécution](../../../../assets/docs/worlds/romeo-running.png)

## Ouvrir le monde

Chaque projet comportant une carte dispose d'un bouton **3D** dans l'en-tête du canevas, à côté du sélecteur de carte :

![Le bouton 3D à côté du sélecteur de carte](../../../../assets/docs/worlds/3d-button.png)

La première fois, il ouvre une introduction avec quatre façons de commencer :

![L'introduction des mondes 3D](../../../../assets/docs/worlds/intro.png)

- **Open a finished project** (Ouvrir un projet terminé) : un circuit, son firmware et son monde, prêts à appuyer sur **Run** (Exécuter). Les projets dont les composants sont les plus proches des vôtres apparaissent en premier. [Lieux du quotidien](/docs/fr/worlds/places/) sont les projets que les gens construisent le plus : un parking avec une barrière, une serre qui s'arrose toute seule, un passage piéton, une cuisine avec une alarme à gaz. *Robots et machines* sont des robots à roues et à pattes, un bras, une main et un drone, parmi lesquels le [suiveur de ligne Romeo ESP32-S3](/docs/fr/worlds/example-romeo-line-follower/). Tous se trouvent dans [la galerie](https://velxio.dev/examples?facet=3d), avec d'autres que l'introduction ne montre pas, comme le [Devastator tank](/docs/fr/worlds/example-devastator-tank/).
- **Create a world for this circuit** (Créer un monde pour ce circuit) : Velxio construit une scène de départ à partir de ce qui se trouve sur votre canevas. Les moteurs deviennent un robot (deux ou quatre roues), les capteurs de ligne reçoivent une piste adhésive en dessous, un capteur de distance reçoit des obstacles devant lui, et des servos seuls deviennent un bras robotisé sur une petite table. Un écran sans moteur ni servo devient un appareil portable. Un circuit sans moteur CC, sans servo ni écran démarre avec une scène vide, et l'introduction le précise.
- **Build with Velxio AI** (Construire avec Velxio AI) : ouvre l'assistant à côté de votre circuit, pour qu'il construise la scène. Voir [Auto](/docs/fr/ai/agent-mode/).
- **Copy AI prompt** (Copier l'invite IA) : copie un descriptif contenant vos cartes, composants, câblage et firmware pour ChatGPT, Claude ou Gemini, afin qu'une IA puisse écrire n'importe quel monde que vous décrivez. Voir [Écrire votre propre monde](/docs/fr/worlds/write-your-own/).

Une fois que le projet possède un monde, le bouton 3D bascule entre le monde et votre code.

## Appuyez sur Run

Lorsque la simulation démarre, la zone de l'éditeur affiche le monde et le canevas reste à côté, ce qui vous permet de voir les moteurs tourner sur le circuit pendant que le robot se déplace. La boucle se referme environ 125 fois par seconde :

1. Le firmware configure les broches : une direction et un rapport cyclique PWM pour chaque moteur, une impulsion pour chaque servo, un niveau pour une LED, une tonalité pour un buzzer.
2. Velxio lit la commande de chaque moteur (quel que soit le pilote utilisé par le circuit), l'angle de chaque servo, et détermine si chaque LED est allumée et si chaque buzzer émet un son, puis envoie ces informations au monde.
3. Le monde déplace le robot et mesure la scène : la bande adhésive sous chaque capteur de ligne, l'obstacle le plus proche devant chaque capteur de distance, l'accélération et la vitesse de rotation du robot pour une IMU.
4. Velxio écrit ces relevés dans les composants capteurs, et le firmware les lit lors de son prochain appel à `digitalRead()`, `pulseIn()` ou lors de son prochain transfert I2C.

Le monde fonctionne sur l'**horloge simulée** de la carte, et non sur le temps réel écoulé. Si votre ordinateur exécute la simulation à la moitié de la vitesse normale, le robot se déplace aussi à la moitié de cette vitesse, et cela reste cohérent avec `millis()` du firmware.

## La barre du monde

| Commande | Ce qu'elle fait |
| ------------------ | --------------------------------------------------------------------------------------------------------- |
| **World / HTML** | Affiche la scène, ou le code source `world.html` qui la sous-tend. |
| **Guide** | Une courte explication du monde, affichée par-dessus la scène. |
| **Copy AI prompt** | Copie le descriptif pour une discussion IA externe (voir [Écrire votre propre monde](/docs/fr/worlds/write-your-own/)). |
| **Reload** | Redémarre le monde à partir de son fichier. |
| **Full screen** | Affiche uniquement le monde. Appuyez sur Esc pour revenir. |

Les mondes créés avec le kit de scène de Velxio ajoutent leur propre barre d'outils dans la scène : **Edit**, **Add**, **3D / 2D**, **Camera** (orbite, suivre le robot, vue de dessus) et **Reset** (remettre les robots à leur position de départ). Voir [Construire une scène](/docs/fr/worlds/scene-editor/).

## 3D ou 2D

La vue 3D nécessite WebGL. La vue de dessus **2D** dessine la même scène et exécute la même physique sans carte graphique, elle fonctionne donc sur n'importe quel ordinateur scolaire et constitue le repli lorsque la 3D n'est pas disponible.

![L'arène Devastator dans la vue de dessus 2D](../../../../assets/docs/worlds/view-2d.png)

## Ce avec quoi un monde fonctionne

- **Lit** : moteurs CC et motoréducteurs (derrière un L293D, un transistor ou un MOSFET, le pilote intégré d'une carte, ou directement sur une broche), servos, moteurs pas à pas, LED et LED RVB, buzzers, relais, joysticks et interrupteurs à glissière. Il affiche aussi l'image d'un écran : les LCD 16x2 et 20x4, les OLED, les TFT et l'e-paper.
- **Fournit** : capteurs de distance, capteurs de ligne, détection de mouvement (PIR), lumière, température et humidité, humidité du sol, eau, gaz, flamme, cartes RFID et IMU MPU6050. Il appuie aussi sur les boutons-poussoirs et sur les touches d'un clavier.

Tout autre composant (un afficheur 7 segments, un potentiomètre, un ruban LED) continue de fonctionner sur le canevas. La liste complète, avec des recettes de firmware : [Moteurs et capteurs](/docs/fr/worlds/motors-and-sensors/).

## C'est un fichier, et un dossier quand il grandit

Un monde est un fichier `world.html`, dans le groupe de fichiers de la carte, à côté du sketch. Un monde de plus de quelques centaines de lignes est plus facile à lire et à modifier par parties : son JavaScript peut être placé dans un dossier `world/` à côté de la page, un élément par fichier (voir [Écrire votre propre monde](/docs/fr/worlds/write-your-own/#un-world-en-plusieurs-fichiers)).

Les deux sont enregistrés, partagés et exportés avec le projet, et ne vont jamais sur la carte : ils ne sont ni compilés, ni écrits dans la mémoire flash, ni copiés sur la carte microSD. Supprimez `world.html` et le projet n'a plus de monde.
