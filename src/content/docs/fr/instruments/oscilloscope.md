---
title: Oscilloscope
description: "Observez en direct la forme d'onde de n'importe quelle broche : voies, base de temps et déclenchement."
sidebar:
  order: 2
---

Affichez ou masquez l'oscilloscope avec le bouton **Scope** de la barre d'outils. Il s'ouvre
en tant que panneau inférieur, à côté du moniteur série.

## Ajouter une voie

Cliquez sur **+ Add Channel** et choisissez la broche de la carte à surveiller :

![Ajout d'une voie d'oscilloscope](../../../../assets/docs/instruments/oscilloscope-add-channel.png)

Chaque voie reçoit une couleur et une étiquette (carte + broche). Supprimez-en une avec le
petit **x** sous son étiquette.

Pour voir une tension plutôt que le niveau d'une broche, faites un clic droit sur un fil et choisissez
**Add to scope**. Sans carte sur le canevas, le menu de **+ Add Channel**
liste les nets du circuit.

## Lire la trace

Ici, l'oscilloscope surveille **GPIO2**, la broche de la LED clignotante du
[premier projet](/docs/fr/getting-started/first-project/) :

![Une onde carrée sur l'oscilloscope](../../../../assets/docs/instruments/oscilloscope.png)

Le temps est celui de la carte, pas celui de l'ordinateur : une impulsion de 1 ms mesure 1 ms de large
même sur un ordinateur lent. Les voies de deux cartes partagent une même ligne de temps, et un nouveau Run démarre avec une trace propre.

**Les lignes d'un bus** affichent chaque bit. Celles d'un UART le font sur toutes les cartes, et celles du SPI et de l'I2C matériels sur les cartes Arduino, la Pico et les cartes STM32.
Là où elles ne sont pas tracées, comme sur un ESP32, une étiquette telle que **I2C SDA** à côté de la
voie l'indique : cette ligne plate n'est pas un bus au repos. Un bus que le sketch construit à
la main, broche par broche, s'affiche partout.

## Commandes

| Commande                           | Ce qu'elle fait                                                                                                                                                                                   |
| ---------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Time/div**                       | Échelle horizontale, de 0,1 ms à 5 s par division. Adaptez-la à votre signal : un clignotement de 1 s se lit mieux vers 100 ms/div, un PWM de 1 kHz vers 0,5 ms/div.                                           |
| **V/div**, **Offset**, **DC / AC** | Échelle verticale d'une voie de tension. **Auto** ajuste chaque capture ; **AC** retire la moyenne, pour voir une petite ondulation.                                                                            |
| **Trigger**                        | **Auto** (libre), **Normal** (ne trace que sur déclenchement) ou **Single** (une capture). Choisissez la voie et le front de déclenchement : montant, descendant ou les deux. Une voie de tension dispose aussi d'un **Level**. |
| **Pause / Run**                    | Fige l'affichage pour inspecter une forme d'onde.                                                                                                                                                      |
| **Clear**                          | Efface les traces.                                                                                                                                                                               |

## À essayer

- **Mesurer un rapport cyclique PWM** : exécutez un sketch `analogWrite()`, observez la
  broche à 0,5 ms/div, comparez la durée à l'état haut et à l'état bas.
- **Capter un événement ponctuel** : réglez le déclenchement sur **Single**, front montant, puis
  appuyez sur un bouton de votre circuit.
- **Comparer deux signaux** : ajoutez deux voies, par exemple les sorties A et B d'un encodeur,
  et observez leur relation de phase.
