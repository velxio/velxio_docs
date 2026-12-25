---
title: "Auto : il construit pour vous"
description: Dites ce que vous voulez et l'assistant place les composants, les câble, écrit le code, l'exécute et le corrige jusqu'à ce que cela fonctionne.
sidebar:
  order: 2
---

Dans **Auto**, vous dites ce que vous voulez et l'assistant le construit sur votre canevas sous vos yeux. Il place les composants, les câble, écrit le code, le compile, l'exécute et corrige le circuit ou le code jusqu'à ce que cela fonctionne :

![Le panneau IA en mode Auto](../../../../assets/docs/ai/mode-auto.png)

Essayez de demander :

- _« Construisez un feu tricolore avec 3 LED. »_
- _« Ajoutez un écran OLED à cette carte et affichez un compteur dessus. »_
- _« Mon bouton rebondit. Corrigez le sketch. »_
- _« Convertissez ce projet en MicroPython. »_

Auto est inclus dans les offres Maker et Pro. Avec l'offre Free, vous pouvez obtenir la même demande planifiée étape par étape dans [Plan](/docs/fr/ai/plan-mode/).

## Vous gardez le contrôle

- Tout est ajouté à votre projet habituel : les composants apparaissent sur le canevas et les modifications dans l'éditeur de code. Examinez ce qu'il a fait, modifiez-le ou demandez l'étape suivante.
- **Stop** (Arrêter) met immédiatement fin à la tâche.
- **Undo this turn** (Annuler ce tour), sous la dernière réponse, ramène le projet à l'état où il était avant cette réponse.
- Quand une compilation ou une exécution échoue, l'assistant lit la sortie du compilateur et le moniteur série, comme vous le feriez, puis réessaie.

## Travailler efficacement avec Auto

- **Demandez de petites étapes** : « ajoutez un DHT22 et affichez la température » donne de meilleurs résultats qu'une page d'exigences.
- **Pour un gros projet, commencez dans Plan** : lisez les étapes, modifiez ce qui ne vous plaît pas, puis appuyez sur **Build it** (Construire).
- **Laissez-le terminer** : une tâche peut comporter de nombreuses actions (placer, câbler, coder, compiler, exécuter), et le panneau vous indique ce qu'il fait.
- **Joignez une image** d'un circuit que vous voulez reproduire : il peut travailler à partir d'une photo ou d'un schéma.

## Demander un monde 3D

Un [monde](/docs/fr/worlds/overview/) est votre circuit dans une scène 3D : le firmware déplace ce qui s'y trouve et les capteurs le mesurent. Auto n'en crée un que lorsque vous le demandez.

- **Partez d'un monde terminé.** _« Un parking avec une barrière, en 3D »_ fournit le projet et sa scène. [Les projets du quotidien](/docs/fr/worlds/places/) les réunit tous.
- **Ou partez de votre circuit.** _« Placez ce circuit sur une table en 3D »_ affiche la vraie carte, ses composants et ses câbles, et fonctionne immédiatement.
- **Puis une chose à la fois.** _« Fixez une barrière sur le servo. »_ Regardez le résultat, dites ce qui ne va pas, puis continuez : _« Maintenant, une voiture que le capteur détecte. »_

Pour en savoir plus, consultez [Demander à Velxio AI d'en créer un](/docs/fr/worlds/places/#ask-velxio-ai-for-one).

## Ce qu'Auto utilise

Auto utilise des **crédits** : une requête consomme ce que coûte son travail, additionné puis arrondi une seule fois à l'entier supérieur. Une question consomme généralement 1 à 3 crédits, une petite modification 2 à 6, et un gros élément, comme une nouvelle partie d'un grand jeu, 15 à 40. Sous la dernière réponse, vous voyez combien de crédits elle a consommés, et sous la zone de message, combien vous en avez utilisés aujourd'hui. Quand les crédits du jour sont épuisés, [Ask](/docs/fr/ai/chat/) fonctionne toujours. Voir les [offres](/docs/fr/getting-started/plans/).
