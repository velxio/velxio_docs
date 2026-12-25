---
title: Forfaits gratuits et payants
description: "Ce que comprennent Free, No AI, Maker et Pro : prix, crédits IA, limites de compilation et d'exécution, cartes payantes, partage, bibliothèques, intégrations, minutes CI et facturation."
sidebar:
  order: 8
---

Velxio est gratuit à utiliser, et le forfait gratuit n'est pas une démo. L'éditeur de circuits, l'éditeur de code, tous les composants du catalogue sauf un, la galerie d'exemples, le WiFi avec accès à Internet sur les cartes ESP32 et Pico W et les projets publics illimités ne coûtent rien, et chaque carte peut être placée, câblée et enregistrée sur tous les forfaits.

Les forfaits payants existent pour ce qui coûte de l'argent à faire tourner et pour ce que demandent les personnes qui utilisent Velxio pour leur travail : les cartes STM32, Raspberry Pi et UNIHIKER M10 sans limite d'essai, un assistant IA qui construit et enseigne sur Maker et Pro (chaque étape qu'il fait est un appel à un modèle), les projets non répertoriés et privés, les exports, les intégrations et les minutes CI.

Il existe quatre forfaits. **No AI** est l'atelier Maker avec toutes les fonctionnalités IA retirées, pour les personnes qui ne veulent pas d'IA dans leurs outils, et il coûte moins cher que Maker. À part cela, les niveaux sont cumulatifs : **Pro inclut tout ce que contient Maker, qui inclut tout ce que contient Free.**

## Les quatre forfaits

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Prix, paiement mensuel | $0 | $4 / mois | $7 / mois | $19 / mois |
| Prix, paiement annuel | $0 | $36 / an | $69 / an | $189 / an |
| Assistant IA | Demander, Plan | Aucun | Auto, Plan, Demander, Tutor | Auto, Plan, Demander, Tutor |
| Messages IA par jour | 300, en Demander et en Plan | Aucun | 300, en Demander | 300, en Demander |
| Crédits IA par jour, pour Auto, Plan et Tutor | Aucun | Aucun | 1 500 | 5 000 |
| Plafond de crédits IA par mois | Aucun | Aucun | 15 000 | 60 000 |
| STM32, Raspberry Pi et UNIHIKER M10 | 3 sessions d'essai par famille | Oui | Oui | Oui |
| Durée d'exécution ESP32 | 1 heure par exécution sur dix cartes | Sans limite | Sans limite | Sans limite |
| Compilations | 150 par jour | Illimitées | Illimitées | Illimitées |
| Visibilité des projets | Public | Public, non répertorié | Public, non répertorié | Public, non répertorié, privé |
| Stockage pour les bibliothèques téléversées | Aucun téléversement | 500 Mo | 500 Mo | 2 Go |
| Minutes CI par mois | Aucune | 200 | 200 | 2 000 |

Le paiement annuel coûte moins cher que douze paiements mensuels : $36 au lieu de $48 sur No AI, $69 au lieu de $84 sur Maker et $189 au lieu de $228 sur Pro. Le paiement se fait par carte (Stripe) ou PayPal, mensuel ou annuel.

## L'assistant IA

L'assistant a quatre modes. Deux d'entre eux fonctionnent sur Free.

| Mode | Ce qu'il fait | Forfaits | Ce qu'il utilise |
| --- | --- | --- | --- |
| [**Auto**](/docs/fr/ai/agent-mode/) | Câble le circuit, écrit le code, l'exécute et le corrige jusqu'à ce que ça marche. | Maker et Pro | Crédits |
| [**Plan**](/docs/fr/ai/plan-mode/) | Étudie le projet et propose les étapes. Il ne modifie ni votre circuit ni votre code ; **Construire** passe le plan à Auto. | Free, Maker et Pro | Crédits sur Maker et Pro, un des messages du jour sur Free |
| [**Demander**](/docs/fr/ai/chat/) (Ask) | Répond et explique avec votre projet sous les yeux : « pourquoi ma LED ne s'allume-t-elle pas ? », « que signifie cette erreur de compilation ? » Il ne modifie ni votre circuit ni votre code. | Free, Maker et Pro | Messages, aucun crédit |
| [**Tutor**](/docs/fr/ai/tutor-mode/) | Vous guide pendant que vous construisez : propose des exercices, vérifie ce que vous avez construit, explique la théorie. | Maker et Pro | Crédits |

Le forfait No AI n'a pas d'assistant, Demander compris, et aucune suggestion de code dans l'éditeur.

### Comment les messages sont comptés

Demander dispose de ses propres **300 messages par jour**, sur chaque forfait avec IA, et ne dépense aucun crédit. Sur Free, une demande en Plan est un de ces 300. Ce qui compte, c'est votre message : quel que soit le nombre de fichiers que l'assistant ouvre et de fois où il lit le moniteur série avant de répondre, il n'en compte qu'un. Le compte repart à 00:00 UTC.

### Comment les crédits IA sont comptés

Auto et Tutor utilisent des crédits, et Plan aussi sur Maker et Pro. Une requête utilise ce que coûte son travail : tout ce qu'elle a fait, additionné et arrondi au supérieur une seule fois.

| Ce que vous demandez | Crédits utilisés d'habitude |
| --- | --- |
| Une question, ou une réponse immédiate | 1 à 3 |
| Une petite modification, comme une valeur de plus à l'écran | 2 à 6 |
| Un nouveau composant avec ses fils et son code, ou un petit projet à partir de rien | 3 à 12 |
| Un gros morceau, comme une nouvelle partie d'un grand jeu | 15 à 40 |

La moitié des requêtes utilisent 4 crédits ou moins, et neuf sur dix en utilisent 15 ou moins. Sous la dernière réponse, vous voyez combien elle en a pris, et sous la zone de message du chat, combien vous en avez utilisé aujourd'hui.

- Ce qui coûte, c'est ce que l'assistant lit pour la première fois et, plus encore, ce qu'il écrit. Ce qu'il a déjà lu dans le chat, il le relit à chaque étape pour presque rien. Une longue recherche dans un gros projet n'utilise guère plus que les fichiers qu'il ouvre.
- Si vous savez ce que sont les tokens : un crédit correspond à 30 000 tokens lus pour la première fois, 7 500 écrits ou 1 500 000 relus.
- L'allocation quotidienne **se réinitialise à 00:00 UTC**. Les crédits non utilisés ne sont pas reportés.
- Le plafond mensuel est une seconde limite en plus de la limite quotidienne, comptée sur le mois calendaire en UTC.
- Une tâche déjà en cours lorsque vous atteignez le nombre quotidien est autorisée à se terminer, jusqu'à 110 crédits au-delà. La suivante attend la réinitialisation, et le plafond mensuel ne s'étend jamais. En attendant, Demander fonctionne toujours.
- Regarder une image que vous joignez, ou un écran sur le canevas, n'utilise aucun crédit, quel que soit le mode. Il y a une limite à part : 200 fois par jour sur Maker et Pro, 20 sur Free.
- Les suggestions de code en ligne dans l'éditeur (Maker et Pro) disposent de leur propre pool de 500 par jour et ne dépensent jamais de crédits.

Consultez la [section assistant IA](/docs/fr/ai/overview/) pour savoir ce que vous pouvez faire dans chaque mode.

## Cartes et simulation

**Chaque carte du catalogue peut être placée, câblée et enregistrée sur tous les forfaits**, et chaque carte à microcontrôleur, STM32 comprise, s'exécute par défaut dans votre navigateur : le simulateur est un programme dans l'onglet. Les cartes Raspberry Pi et l'UNIHIKER M10 disposent aussi d'un moteur Linux qui tourne sur les serveurs de Velxio.

| Cartes | Où elles s'exécutent | Free | Forfaits payants |
| --- | --- | --- | --- |
| ESP32 DevKit V1, ESP32 DevKit C V4, ESP32-CAM, Wemos Lolin32 Lite, ESP32-S3 DevKit, Arduino Nano ESP32, ESP32-C3 DevKit, ESP32-C3 SuperMini, XIAO ESP32-S3, XIAO ESP32-C3 | Votre navigateur | Oui, 1 heure par exécution | Oui, sans limite par exécution |
| Toute autre carte à microcontrôleur, comme les cartes Arduino (AVR), Raspberry Pi Pico et Pico W, les cartes RP2350, micro:bit, M5Stack et les autres cartes ESP32 et XIAO (ESP32-C6, C5 et P4 comprises) | Votre navigateur | Oui, sans limite de durée | Oui |
| **STM32** (Blue Pill, Black Pill, Nucleo-64, F4 Discovery, F407 noire, Maple Mini, Feather STM32F405, Olimex H405, Netduino) | Votre navigateur | 3 sessions d'essai | Oui |
| **Raspberry Pi** (Zero, 1, 2, 3, 4, 5) | Votre navigateur (moteur instantané) ou les serveurs de Velxio (moteur Linux) | 3 sessions d'essai | Oui |
| **UNIHIKER M10** | Les deux mêmes moteurs que le Pi | 3 sessions d'essai | Oui |

Lorsque l'heure s'écoule sur l'une de ces dix cartes ESP32, la simulation s'arrête, et **Run** (Exécuter) démarre une nouvelle heure.

Les **cartes payantes**, celles qu'un compte gratuit ne peut exécuter qu'en sessions d'essai, sont la famille STM32, la famille Raspberry Pi et l'UNIHIKER M10, et elles portent un **badge PRO** dans le sélecteur de composants. N'importe qui peut toujours les **placer**, câbler un circuit autour d'elles et enregistrer le projet ; seule l'exécution est limitée. Les cartes partenaires comme la M5Stack Cardputer, la Pimoroni Badger 2350, la famille XIAO et l'UNIHIKER K10 ne sont pas des cartes payantes : elles s'exécutent aussi sur Free, les XIAO ESP32-S3 et ESP32-C3 avec l'heure par exécution mentionnée ci-dessus.

### L'essai des cartes payantes

Un compte gratuit dispose de **trois sessions de 15 minutes** pour chaque famille payante : STM32, Raspberry Pi et UNIHIKER sont trois budgets distincts. Une session s'ouvre lorsque vous appuyez sur **Run** (Exécuter) sur une carte de cette famille alors qu'aucune session de celle-ci n'est ouverte, et pendant ses 15 minutes vous pouvez arrêter et redémarrer autant que vous le souhaitez. Le décompte vaut pour la durée de vie du compte et ne se réinitialise pas, et une session est consommée quel que soit le moteur qui exécute la carte : un STM32 dans votre navigateur, ou un script Raspberry Pi exécuté par le moteur instantané, en consomme une tout comme un démarrage Linux. Lorsque la troisième session se termine, vous pouvez toujours modifier le circuit et le code, mais **Run** (Exécuter) demande un forfait. Sans compte, **Run** (Exécuter) vous demande d'abord de vous connecter.

Il n'existe pas d'essai d'Auto et de Tutor que vous puissiez lancer vous-même. Un code promotionnel, lorsque vous en avez un, s'utilise sous **Have a code?** sur la [page des tarifs](https://velxio.dev/pricing).

Ce qu'un Raspberry Pi simulé peut et ne peut pas faire aujourd'hui (deux moteurs, un invité Alpine plutôt que Raspberry Pi OS, GPIO, I2C, SPI, 1-Wire, l'UART du connecteur et des photos de caméra, et aucune entrée analogique sur un GPIO, ce qu'un vrai Pi n'a pas non plus) est détaillé sur la [page Raspberry Pi](/docs/fr/boards/raspberry-pi/) ; lisez-la avant de dépenser une session d'essai sur un projet de capteurs.

### Limites sur tous les forfaits

Deux limites s'appliquent à tout le monde, forfaits payants compris :

- L'une des dix cartes ESP32 ci-dessus, une STM32, une Raspberry Pi ou une UNIHIKER M10 s'arrête après **2 heures sans activité de souris ou de clavier** dans l'onglet. Appuyez sur **Run** (Exécuter) pour la relancer.
- Une session Raspberry Pi ou UNIHIKER dans le **moteur Linux** se termine après **2 heures** au plus tard, quel que soit le forfait. **Run** (Exécuter) en démarre une nouvelle.

### Fonctionnalités payantes dans le simulateur

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| WiFi avec accès à Internet pour les croquis ESP32 et Pico W, sur les réseaux intégrés | Oui | Oui | Oui | Oui |
| [Vos propres réseaux WiFi](/docs/fr/wifi-iot/esp32-wifi/#your-own-networks) (le composant WiFi Access Point) | Non | Oui | Oui | Oui |
| Internet depuis un script Raspberry Pi ou UNIHIKER M10 (`requests` dans le moteur instantané, vers des sites d'une liste autorisée) | Non | Oui | Oui | Oui |
| Téléverser vos propres fichiers sur une carte microSD simulée | Non | Oui | Oui | Oui |
| [Puces personnalisées](/docs/fr/custom-chips/overview/) et capteurs programmables, avec curseurs en direct | Oui | Oui | Oui | Oui |
| Faire écrire une puce personnalisée par l'IA | Non | Non | Oui | Oui |
| [My Chips](/docs/fr/custom-chips/my-chips/) : enregistrer vos puces une fois et les réutiliser dans chaque projet | Non | Non | Non | Oui |

Le WiFi Access Point est le seul composant du catalogue qui nécessite aujourd'hui un forfait payant ; tous les autres composants se placent et se simulent sur Free. Sur Free, les fichiers de données du projet sont toujours copiés automatiquement sur la carte microSD ; seul le téléversement de vos propres fichiers nécessite un forfait.

## Projets et partage

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Projets publics (répertoriés dans la galerie) | Illimités | Illimités | Illimités | Illimités |
| Projets non répertoriés (lien uniquement, masqués de la galerie) | Non | Oui | Oui | Oui |
| Projets privés (vous seul) | Non | Non | Non | Oui |
| Intégration sans le badge « Powered by Velxio » | Non | Oui | Oui | Oui |
| Historique et relecture de la simulation | Non | Non | Non | Oui |

Si un forfait payant expire, **rien n'est supprimé**. Les projets déjà privés ou non répertoriés conservent cette visibilité ; vous ne pouvez simplement plus définir un projet comme non répertorié ou privé tant que vous ne vous réabonnez pas.

## Bibliothèques et compilation

La compilation et l'installation de bibliothèques via le Library Manager fonctionnent sur tous les forfaits. Ce qui change, c'est le nombre de compilations par jour, la possibilité de téléverser vos propres bibliothèques et l'espace dont elles disposent :

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Library Manager + compilation | Oui | Oui | Oui | Oui |
| Compilations par jour | 150 | Illimitées | Illimitées | Illimitées |
| Téléverser votre propre bibliothèque en `.zip` | Non | Oui | Oui | Oui |
| Stockage pour les bibliothèques téléversées | Aucun téléversement | 500 Mo | 500 Mo | 2 Go |
| File de compilation prioritaire aux heures chargées | Non | Oui | Oui | Oui |

- **Sans compte**, un navigateur dispose de 3 compilations. La quatrième vous demande de vous connecter, et ce que vous étiez en train de construire revient une fois connecté.
- **Sur Free**, les 150 compilations par jour se comptent à partir de 00:00 UTC. Un avis apparaît à partir de 100, et à 150 la compilation suivante est refusée jusqu'à la réinitialisation. Une compilation servie depuis le cache ne compte pas.
- **La file prioritaire** place les compilations Pro en premier, puis celles de No AI et Maker, puis les gratuites. Elle change l'ordre de la file, jamais le fait qu'une compilation s'exécute.
- **Le stockage des bibliothèques** ne compte que les bibliothèques `.zip` que vous téléversez. Une bibliothèque installée via le Library Manager provient d'un cache partagé et ne compte sur aucun forfait. Un compte qui revient à Free conserve ses téléversements ; tant qu'ils dépassent les 100 Mo du forfait Free, le Library Manager n'installe plus rien jusqu'à ce que vous en supprimiez.

[Utiliser les bibliothèques](/docs/fr/programming/libraries/) montre comment installer et épingler des bibliothèques dans un projet.

## Exports et intégrations

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Passerelle IoT privée : ouvrir depuis l'extérieur de l'éditeur la page web servie par votre carte simulée | Non | Oui | Oui | Oui |
| [Passerelle réseau local](/docs/fr/wifi-iot/local-gateway/) (`velxiogw`) : la carte atteint votre LAN et `localhost` | Non | Oui | Oui | Oui |
| Export BOM (CSV, prêt pour Mouser ou Digi-Key) | Non | Non | Non | Oui |
| Export du schéma (PNG) | Non | Non | Non | Oui |
| [GitHub Sync](/docs/fr/getting-started/github-sync/) | Non | Non | Non | Oui |
| [Connecter votre propre agent IA](/docs/fr/ai/connect-external-agent/) (Claude Code, Codex) via MCP | Non | Non | Non | Oui |
| Support direct du mainteneur | Non | Non | Non | Oui |

Velxio Desktop n'est plus proposé aux nouveaux utilisateurs ; les installations existantes continuent de fonctionner.

## Velxio CI

[Velxio CI](/docs/fr/ci/) exécute votre firmware compilé sur une carte simulée depuis un terminal ou une tâche CI, et fait échouer la compilation lorsque le firmware se comporte mal. Il est inclus dans tous les forfaits payants : **No AI, Maker et Pro**.

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Minutes CI par mois (temps simulé) | Aucune | 200 | 200 | 2 000 |
| Tâches CI simultanées | Aucune | 1 | 1 | 2 |
| Budget maximal d'une exécution (simulé) | Aucun | 5 min | 5 min | 10 min |
| Durée réelle maximale d'une exécution | Aucune | 30 min | 30 min | 60 min |

Une tâche de plus que ce que le forfait exécute à la fois attend un créneau, jusqu'à 10 minutes, au lieu d'échouer. Ce que coûte une exécution et combien de temps elle peut prendre : [Velxio CI](/docs/fr/ci/#what-it-costs).

## Facturation

- **Moyens de paiement** : carte via Stripe Checkout, ou PayPal. Les deux prennent en charge la facturation mensuelle et annuelle.
- **Annulez à tout moment** depuis **Manage subscription** dans votre menu utilisateur, qui ouvre le portail de facturation du processeur qui vous facture. L'annulation arrête le prochain renouvellement ; vous conservez l'accès jusqu'à la fin de la période déjà payée.
- **Passer à un forfait supérieur**, ou du mensuel à l'annuel sur le même forfait, se fait depuis la [page des tarifs](https://velxio.dev/pricing). Par carte, l'abonnement bascule immédiatement et vous payez la différence au prorata ; par PayPal, le nouveau forfait démarre comme un nouvel abonnement, et l'ancien est annulé avec remboursement de la partie non utilisée de son dernier paiement.
- **Passer à un forfait inférieur**, ou de l'annuel au mensuel : annulez, puis abonnez-vous à l'autre forfait une fois la période payée terminée.
- **Remboursements** : dans les 14 jours suivant le dernier prélèvement, sans justification. Écrivez à davidmonterocrespo24@gmail.com.

Lorsqu'un forfait payant se termine, le compte revient à Free : rien n'est supprimé, et les cartes STM32, Raspberry Pi et UNIHIKER reviennent aux sessions d'essai qu'il reste au compte.

Les instructions pas à pas se trouvent dans [Abonnement et facturation](/docs/fr/account/subscription/).

## Classes et établissements

[Velxio pour la classe](https://velxio.dev/classroom/) donne à chaque étudiant d'un cours un compte Pro complet sous un contrat d'établissement unique : $40 par étudiant et par an, moins une remise éducation de 15 % ($34), à partir de 5 étudiants, avec des remises sur volume sur demande à partir de 100 sièges.

## Auto-hébergement

L'éditeur et le simulateur de base sont open source sous AGPLv3, et vous pouvez les exécuter vous-même gratuitement. L'image auto-hébergée couvre les cartes Arduino, Raspberry Pi Pico et ESP32 (classique, S3 et C3) ; les cartes STM32 et les cartes Raspberry Pi sous Linux, la micro:bit, les ESP32-C6, C5 et P4, la plupart des cartes partenaires et l'assistant IA ne fonctionnent que sur velxio.dev. Les forfaits payants financent le service hébergé, ses moteurs de simulation et les fournisseurs d'IA qui le sous-tendent.

Pour les prix actuels et le paiement, consultez la [page des tarifs](https://velxio.dev/pricing).
