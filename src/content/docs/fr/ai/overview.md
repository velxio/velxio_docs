---
title: Présentation de l'assistant IA
description: "L'assistant IA de l'éditeur Velxio et ses quatre modes : Auto, Plan, Ask et Tutor."
sidebar:
  order: 1
---

Velxio dispose d'un assistant IA qui travaille sur votre projet : il voit le circuit
sur le canevas, lit le code dans l'éditeur et ce que la simulation
affiche. L'ampleur de ce qu'il fait dépend de vous. Le bouton de la zone de message
du chat propose quatre modes :

| Mode | Ce que vous pouvez faire avec | Forfaits | Ce qu'il utilise |
| --- | --- | --- | --- |
| [**Auto**](/docs/fr/ai/agent-mode/) | Demandez quelque chose et faites-le construire : il câble le circuit, écrit le code, l'exécute et le corrige jusqu'à ce que cela fonctionne. | Maker et Pro | Crédits |
| [**Plan**](/docs/fr/ai/plan-mode/) | Voyez les étapes avant que quoi que ce soit soit construit, modifiez-les et faites-les construire quand vous le dites. | Free, Maker et Pro | Crédits. Sur Free, l'un des messages du jour |
| [**Ask**](/docs/fr/ai/chat/) | Posez une question sur une erreur, une broche ou une ligne du croquis. Il répond et explique, sans modifier votre circuit ni votre code. | Free, Maker et Pro | Aucun crédit : 300 messages par jour |
| [**Tutor**](/docs/fr/ai/tutor-mode/) | Construisez-le vous-même, avec un guide qui vous donne l'étape suivante et vérifie ce que vous avez fait. | Maker et Pro | Crédits |

Le forfait No AI n'a pas d'assistant. Le nombre de crédits de chaque forfait,
ainsi que leur mode de comptage, sont indiqués dans [les forfaits](/docs/fr/getting-started/plans/).

## Choisir un mode

- **À la souris** : appuyez sur le bouton qui indique le mode, dans la zone de
  message, puis choisissez-en un autre.
- **Au clavier** : **Alt+P** (Option+P sur Mac) passe au mode suivant
  disponible dans votre forfait.
- **Dans le message lui-même** : commencez-le par `/auto`, `/plan`, `/ask` ou
  `/tutor`. Le chat reste dans ce mode.

Le mode est pris en compte lorsque vous envoyez le message et reste actif
jusqu'à la fin de cette tâche. Si vous le changez pendant que l'assistant
travaille, le changement s'applique à votre message suivant.

Sur Free, le menu affiche aussi les quatre modes : Auto et Tutor portent le nom
du forfait auquel ils sont associés.

## Utiliser votre propre agent

Si vous travaillez déjà avec Claude Code ou Codex, le bouton **Claude / Codex**
dans la zone de message le connecte à votre projet, et un plugin lui apporte
les commandes et les compétences de Velxio. C'est une fonctionnalité Pro : voir
[Connecter Claude Code ou Codex](/docs/fr/ai/connect-external-agent/).
