---
title: "Plan : les étapes avant de construire"
description: L'assistant étudie votre projet et propose les étapes. Votre circuit et votre code ne changent pas tant que vous ne le dites pas.
sidebar:
  order: 3
---

En **Plan**, l'assistant étudie votre projet et propose comment faire ce que
vous demandez, étape par étape. Il ne modifie ni votre circuit ni votre code,
et il ne compile pas et n'exécute rien.

<!-- ![Un plan dans le panneau IA, avec ses étapes et ses trois boutons](../../../../assets/docs/ai/mode-plan.png) -->

Essayez de demander :

- _"Je veux une plante qui s'arrose toute seule. Comment la construirais-tu ?"_
- _"Ajoute un écran à ce projet."_
- _"Passe ce projet de l'Arduino UNO à un ESP32."_

Plan fonctionne sur Free, Maker et Pro.

## Ce que vous recevez

Une carte avec un titre, de deux à huit étapes numérotées et les composants
qu'il ajouterait. Sur Maker et Pro, elle a trois boutons :

| Bouton | Ce qui se passe |
| --- | --- |
| **Construire** | Le plan passe à [Auto](/docs/fr/ai/agent-mode/), qui commence à le construire. |
| **Modifier** | Vous dites ce que vous voulez de différent et recevez un nouveau plan. |
| **Je m'en charge** | Vous construisez, et l'assistant vous guide en [Tutor](/docs/fr/ai/tutor-mode/). |

Sur Free, elle en a deux. Le premier porte le nom du forfait qui peut le
construire, et avec **Je m'en charge** l'assistant vous guide en
[Demander](/docs/fr/ai/chat/). Pour changer les étapes, écrivez ce que vous
voulez de différent.

Si vous passez plus tard à ce forfait, la carte est toujours là, prête à être
construite. Dans un projet enregistré, elle reste dans le chat. Dans un projet
que vous n'avez pas enregistré, allez aux forfaits avec ce premier bouton : ce
navigateur garde alors la carte pendant 7 jours.

S'il ne vous fallait qu'une réponse, vous recevez la réponse, sans carte.

## Ce qu'il regarde

Votre code, le circuit et ses fils, le moniteur série et les écrans de la
simulation, le catalogue de composants et tout lien que vous collez. Il peut
vous poser une question avant, quand la réponse change le plan.

## Ce qu'il utilise

Sur Maker et Pro, un plan utilise des crédits, comptés comme en Auto. Sur
Free, c'est un des 300 messages du jour. Voir
[les forfaits](/docs/fr/getting-started/plans/).
