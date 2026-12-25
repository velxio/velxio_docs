---
title: Mondes 3D
description: Placez votre circuit dans une scène 3D ou 2D. Le micrologiciel de la carte pilote le robot, et les capteurs du robot relisent la scène.
sidebar:
  order: 1
---

Un **World** (monde) place votre circuit dans une scène : un robot sur une piste, une serre, un parking, une cuisine. Le micrologiciel s'exécute sur la carte émulée exactement comme il le ferait sur une carte réelle. Ce qu'il déplace et allume est visible dans la scène, et ce qui se passe dans la scène est ce que mesurent les capteurs du circuit. Le même code s'exécute ensuite sur le matériel réel.

![Le suiveur de ligne Romeo ESP32-S3 dans son World, à côté du circuit en cours d'exécution](../../../../assets/docs/worlds/romeo-running.png)

## Ouvrir le World

Chaque projet comportant une carte dispose d'un bouton **3D** dans l'en-tête du canevas, à côté du sélecteur de carte :

![Le bouton 3D à côté du sélecteur de carte](../../../../assets/docs/worlds/3d-button.png)

La première fois, il ouvre une introduction proposant quatre façons de commencer :

![L'introduction du World 3D](../../../../assets/docs/worlds/intro.png)

- **Open a finished project** : un circuit, son micrologiciel et son World, prêt à appuyer sur **Run**. Les projets dont les composants sont les plus proches des vôtres apparaissent en premier. [Lieux du quotidien](/docs/fr/worlds/places/) sont les projets que les gens construisent le plus : un parking avec une barrière, une serre qui s'arrose toute seule, un passage piéton, une cuisine avec une alarme à gaz. *Robots et machines* regroupent des robots à roues et à pattes, un bras, une main et un drone, parmi lesquels le [suiveur de ligne Romeo ESP32-S3](/docs/fr/worlds/example-romeo-line-follower/). Tous se trouvent dans [la galerie](https://velxio.dev/examples?facet=3d), avec d'autres projets que l'introduction ne montre pas, comme le [char Devastator](/docs/fr/worlds/example-devastator-tank/).
- **Create a world for this circuit** : Velxio construit une scène de départ à partir de ce qui se trouve sur votre canevas. Les moteurs deviennent un robot (à deux ou quatre roues), les capteurs de ligne reçoivent une piste en ruban adhésif en dessous, un capteur de distance reçoit des obstacles devant lui, et les servomoteurs seuls deviennent un bras robotisé sur une petite table. Un écran sans moteur ni servomoteur devient un appareil portable. Un circuit sans moteur à courant continu, sans servomoteur ni écran démarre avec une scène vide, et l'introduction le signale.
- **Build with Velxio AI** : ouvre l'assistant à côté de votre circuit, pour qu'il construise la scène. La marche à suivre pour en demander un se trouve dans [Demander à Velxio AI d'en créer un](/docs/fr/worlds/places/#ask-velxio-ai-for-one).
- **Copy AI prompt** : copie un résumé contenant vos cartes, composants, câblage et micrologiciel pour ChatGPT, Claude ou Gemini, afin qu'une IA puisse écrire tout World que vous décrivez. Voir [Écrire votre propre World](/docs/fr/worlds/write-your-own/).

Une fois que le projet dispose d'un World, le bouton 3D bascule entre le World et votre code.

## Appuyer sur Run

Lorsque la simulation démarre, la zone d'éditeur affiche le World et le canevas reste à côté, afin que vous puissiez voir les moteurs tourner sur le circuit pendant que le robot avance. La boucle se referme environ 125 fois par seconde :

1. Le micrologiciel configure les broches : une direction et un rapport cyclique PWM pour chaque moteur, une impulsion pour chaque servomoteur, un niveau pour une LED, une tonalité pour un buzzer.
2. Velxio lit la commande de chaque moteur (quel que soit le pilote utilisé par le circuit), l'angle de chaque servomoteur, si chaque LED est allumée et si chaque buzzer émet un son, puis transmet ces informations au World.
3. Le World déplace le robot et mesure la scène : le ruban sous chaque capteur de ligne, l'obstacle le plus proche devant chaque capteur de distance, l'accélération et la vitesse de rotation du robot pour une IMU.
4. Velxio écrit ces mesures dans les composants capteurs, et le micrologiciel les lit lors de son prochain `digitalRead()`, `pulseIn()` ou transfert I2C.

Le World fonctionne sur l'**horloge simulée** de la carte, et non sur le temps réel. Si votre ordinateur exécute la simulation deux fois moins vite, le robot se déplace également deux fois moins vite, et cela reste cohérent avec `millis()` du micrologiciel.

## La barre du World

| Commande           | Ce qu'elle fait                                                                                           |
| ------------------ | --------------------------------------------------------------------------------------------------------- |
| **World / HTML**   | Affiche la scène, ou le code source `world.html` qui la sous-tend.                                         |
| **Guide**          | Une brève explication du World, affichée par-dessus la scène.                                              |
| **Copy AI prompt** | Copie le résumé destiné à une conversation IA externe (voir [Écrire votre propre World](/docs/fr/worlds/write-your-own/)). |
| **Reload**         | Redémarre le World à partir de son fichier.                                                                |
| **Full screen**    | Affiche uniquement le World. Appuyez sur Esc pour revenir.                                                 |

Les Worlds créés avec le kit de scène de Velxio ajoutent leur propre barre d'outils dans la scène : **Edit**, **Add**, **3D / 2D**, **Camera** (orbite, suivre le robot, vue de dessus) et **Reset** (remettre les robots à leur position de départ). Voir [Construire une scène](/docs/fr/worlds/scene-editor/).

## 3D ou 2D

La vue 3D nécessite WebGL. La vue de dessus **2D** dessine la même scène et exécute la même physique sans carte graphique ; elle fonctionne donc sur n'importe quel ordinateur scolaire et constitue le repli lorsque la 3D n'est pas disponible.

![L'arène Devastator dans la vue de dessus 2D](../../../../assets/docs/worlds/view-2d.png)

## Ce qu'un World prend en charge

- **Lit** : les moteurs à courant continu et les motoréducteurs (derrière un L293D, un transistor ou un MOSFET, le pilote intégré d'une carte, ou directement sur une broche), les servomoteurs, les moteurs pas à pas, les LED et LED RGB, les buzzers, les relais, les joysticks et les interrupteurs à glissière. Il affiche aussi l'image d'un écran : les LCD 16x2 et 20x4, les OLED, les TFT et l'e-paper.
- **Fournit** : les capteurs de distance, de ligne, de mouvement (PIR), de lumière, de température et d'humidité, d'humidité du sol, d'eau, de gaz et de flamme, les cartes RFID et l'IMU MPU6050. Il actionne aussi les boutons-poussoirs et les touches d'un clavier.

Tout autre composant (un afficheur 7 segments, un potentiomètre, une bande de LED) continue de fonctionner sur le canevas. La liste complète, avec des recettes de micrologiciel : [Moteurs et capteurs](/docs/fr/worlds/motors-and-sensors/).

## C'est un fichier, et un dossier lorsqu'il grandit

Un World est un fichier `world.html`, dans le groupe de fichiers de la carte, à côté du croquis. Un World de plus de quelques centaines de lignes est plus facile à lire et à modifier par parties : son JavaScript peut être placé dans un dossier `world/` à côté de la page, avec un élément par fichier (voir [Écrire votre propre World](/docs/fr/worlds/write-your-own/#a-world-in-several-files)). Ce dont une scène sur une table a besoin, des composants réels jusqu'au panneau, se trouve dans une bibliothèque que chaque World peut importer : voir [Construire une scène avec velxio/bench](/docs/fr/worlds/bench/).

Les deux sont enregistrés, partagés et exportés avec le projet, et ne vont jamais sur la carte : ils ne sont ni compilés, ni écrits dans la mémoire flash, ni copiés sur la carte microSD. Supprimez `world.html` et le projet n'a plus de World.
