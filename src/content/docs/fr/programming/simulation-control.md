---
title: Contrôler la simulation
description: Exécuter, arrêter, réinitialiser et interagir avec un circuit en direct.
sidebar:
  order: 7
---

## Run / Stop / Reset

Les trois boutons de transport dans la barre d'outils, à côté du sélecteur de langage :

![Le groupe de transport : compiler, exécuter, arrêter, réinitialiser](../../../../assets/docs/programming/transport.png)

- **Run** (Exécuter) — compile si nécessaire, démarre le firmware, lance le monde.
- **Stop** (Arrêter) — met la simulation en pause. Le circuit conserve son dessin mais
  rien ne s'exécute.
- **Reset** (Réinitialiser) — redémarre le firmware depuis le début sans recompiler.

Le point d'état à côté du nom de la carte dans l'arborescence des fichiers suit l'état :
Idle, Compiled, Running.

## Interagir pendant l'exécution

Le canevas est actif pendant la simulation :

- **Buttons and switches** (boutons et interrupteurs) répondent aux clics.
- **Potentiometers, encoders and sensors** (potentiomètres, encodeurs et capteurs) exposent des contrôles pour modifier leurs
  valeurs — la température d'un DHT22, le niveau de lumière d'une LDR — et le firmware
  voit le changement immédiatement.
- **Displays, LEDs and motors** (afficheurs, LED et moteurs) rendent leur état réel piloté.

Les modifications de propriétés depuis l'[inspecteur de composant](/docs/fr/circuit-editor/part-inspector/)
s'appliquent également en direct.

## Plusieurs cartes

Un projet peut contenir **plus d'une carte**, chacune avec son propre code, son onglet
série et son état Run — le sélecteur de carte dans la barre d'outils choisit laquelle
l'éditeur de code et les boutons de transport ciblent. Les cartes peuvent communiquer entre
elles via un UART, I2C, SPI ou une simple ligne, quels que soient leurs types : voir
[Des cartes qui communiquent entre elles](/docs/fr/circuit-editor/boards-together/).

## Le moteur analogique

L'activité des broches numériques et les composants analogiques sont résolus ensemble : le
**SPICE badge** jaune au-dessus du circuit affiche la taille du réseau analogique et le temps
de résolution. Lorsqu'un circuit endommagerait un composant (une LED sans résistance série,
en mode électrique), le vérificateur le signale avant le début de l'exécution — corrigez le
câblage ou la valeur et relancez Run.
