---
title: "Auto : il construit pour vous"
description: Dites ce que vous voulez et l'assistant place les composants, les câble, écrit le code, l'exécute et le corrige jusqu'à ce que ça marche.
sidebar:
  order: 2
---

En **Auto**, vous dites ce que vous voulez et l'assistant le construit sur
votre canevas pendant que vous regardez. Il place les composants, les câble,
écrit le code, le compile, l'exécute, et corrige le circuit ou le code
jusqu'à ce que ça marche :

![Le panneau IA en Auto](../../../../assets/docs/ai/mode-auto.png)

Essayez de demander :

- _"Construis un feu de signalisation avec 3 LED."_
- _"Ajoute un écran OLED à cette carte et affiche un compteur dessus."_
- _"Mes lectures de bouton rebondissent. Corrige le sketch."_
- _"Convertis ce projet en MicroPython."_

Auto est inclus dans les forfaits Maker et Pro. Sur Free, vous pouvez faire
planifier la même demande étape par étape en [Plan](/docs/fr/ai/plan-mode/).

## Vous gardez le contrôle

- Tout arrive dans votre projet normal : les composants apparaissent sur le
  canevas et les modifications dans l'éditeur de code. Regardez ce qu'il a
  fait, changez-le, ou demandez l'étape suivante.
- **Arrêter** met fin à la tâche aussitôt.
- **Annuler ce tour**, sous la dernière réponse, remet le projet comme il
  était avant cette réponse.
- Quand une compilation ou une exécution échoue, l'assistant lit la sortie du
  compilateur et le moniteur série, comme vous le feriez, et réessaie.

## Bien travailler avec Auto

- **Demandez de petites étapes** : "ajoute un DHT22 et affiche la
  température" donne de meilleurs résultats qu'une page d'exigences.
- **Pour un grand projet, commencez en Plan** : lisez les étapes, changez ce
  qui ne vous plaît pas et appuyez sur **Construire**.
- **Laissez-le terminer** : une tâche peut comporter beaucoup d'actions
  (placer, câbler, coder, compiler, exécuter), et le panneau vous dit ce
  qu'il est en train de faire.
- **Joignez une image** du circuit que vous voulez reproduire : il peut
  travailler à partir d'une photo ou d'un schéma.

## Ce qu'il utilise

Auto utilise des **crédits** : une requête utilise ce que coûte son travail,
additionné et arrondi au supérieur une seule fois. D'habitude, une question en
prend de 1 à 3, une petite modification de 2 à 6, et un gros morceau, comme
une nouvelle partie d'un grand jeu, de 15 à 40. Sous la dernière réponse, vous
voyez combien elle en a pris, et sous la zone de message combien vous en avez
utilisé aujourd'hui. Quand les crédits du jour sont épuisés,
[Demander](/docs/fr/ai/chat/) fonctionne toujours. Voir [les
forfaits](/docs/fr/getting-started/plans/).
