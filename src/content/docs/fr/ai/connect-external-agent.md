---
title: Connecter Claude Code ou Codex
description: Permettez à votre propre agent IA, Claude Code ou Codex, de construire dans un projet Velxio enregistré via MCP. Il place et câble les composants, écrit le firmware, le compile et crée des mondes 3D.
sidebar:
  order: 6
  badge:
    text: Pro
    variant: tip
---

L'assistant intégré de Velxio, dans [Auto](/docs/fr/ai/agent-mode/), construit pour vous
_à l'intérieur_ de l'application. Vous pouvez aussi confier cela à votre propre agent : **Claude Code** ou
**OpenAI Codex**, dans votre terminal, se connecte à un projet que vous avez enregistré et travaille
dedans. Les composants, les fils et le code apparaissent sur votre canevas en quelques secondes.

Cela fonctionne via [MCP](https://modelcontextprotocol.io), le Model Context
Protocol : Velxio est un serveur doté des outils pour construire un circuit, et votre agent les appelle.

![La fenêtre Connect AI agent, avec les onglets Claude Code et Codex, la commande d'installation et la connexion active](../../../../assets/docs/ai/connect-agent.png)

:::note
La connexion d'un agent externe est une fonctionnalité **Pro**. Dans l'application, Maker dispose
de l'assistant qui construit ([Auto](/docs/fr/ai/agent-mode/)) et de celui qui
enseigne ([Tutor](/docs/fr/ai/tutor-mode/)), et Free dispose d'[Ask](/docs/fr/ai/chat/)
et de [Plan](/docs/fr/ai/plan-mode/). Voir les [formules](/docs/fr/getting-started/plans/).
:::

## Avant de commencer

**Enregistrez le projet** : donnez-lui un nom et gardez-le ouvert dans un onglet Velxio. Votre
agent travaille dans le projet enregistré, et l'onglet est l'endroit où vous le voyez et appuyez sur
**Run**.

## Installer le plugin

Le plugin apporte la connexion et les connaissances nécessaires en une seule étape. Il fonctionne aussi bien dans Claude Code que dans Codex.

### Dans Claude Code

```
/plugin marketplace add velxio/velxio-plugin
/plugin install velxio@velxio
/reload-plugins
```

Ensuite, tapez `/mcp`, choisissez le serveur velxio et connectez-vous. Votre navigateur s'ouvre, indique
qui souhaite se connecter et vous demande de cliquer sur **Allow access**.

Il vous fournit ces commandes :

| Commande                                             | Ce qu'elle fait                                                   |
| --------------------------------------------------- | -------------------------------------------------------------- |
| `/velxio:build an HC-SR04 that prints the distance` | Construit le circuit et son firmware, le vérifie et le compile |
| `/velxio:world a smart bin`                         | Crée un [monde 3D](#3d-worlds) du projet                  |
| `/velxio:check`                                     | Vérifie et compile ce qui est présent                              |
| `/velxio:connect`                                   | Aide lorsque la connexion ne fonctionne pas                        |

Vous n'en avez pas besoin : dites ce que vous voulez avec vos propres mots, et Claude trouve les outils.

### Dans Codex

Dans votre terminal :

```bash
codex plugin marketplace add velxio/velxio-plugin
codex plugin add velxio@velxio
codex mcp login velxio
```

La dernière ouvre votre navigateur pour vous connecter. Ensuite, lancez `codex` et dites ce que vous voulez. Pour être sûr qu'il utilise ce que le plugin sait, tapez `$` et choisissez l'une de ses compétences : `velxio:velxio-circuits` pour un circuit, `velxio:velxio-worlds` pour un monde 3D.

### Dans quel projet il travaille

Après votre connexion, votre agent travaille dans le projet modifié en dernier. Si vous en avez plusieurs d'ouverts, nommez celui que vous voulez dire : son identifiant se trouve dans la commande affichée par la fenêtre **Connect AI agent**.

```bash
VELXIO_PROJECT=your-project-id claude     # or codex
```

## Se connecter sans le plugin

Vous obtenez les mêmes outils, sans les commandes ni les compétences du plugin.

1. **Ouvrez la fenêtre.** Appuyez sur **Claude / Codex** dans la zone de message du chat,
   ou allez dans **File → Connect AI agent (Claude/Codex)** dans l'éditeur.
2. **Copiez ce qu'elle affiche** pour votre agent et collez-le dans votre terminal.

Pour Claude Code, il s'agit d'une seule commande. Elle nomme votre projet et vous vous connectez avec `/mcp` la première fois :

```bash
claude mcp add --transport http velxio https://velxio.dev/api/pro/mcp \
  --header "X-Velxio-Project: your-project-id"
```

Pour Codex, et partout où vous ne pouvez pas vous connecter avec un navigateur, générez un **jeton** dans la fenêtre. Il est propre à ce projet et dure 90 jours. Dans `~/.codex/config.toml` :

```toml
[mcp_servers.velxio]
url = "https://velxio.dev/api/pro/mcp"
http_headers = { "Authorization" = "Bearer vlxmcp_your_token_here" }
tool_timeout_sec = 480
```

Dans Claude Code :

```bash
claude mcp add --transport http velxio https://velxio.dev/api/pro/mcp \
  --header "Authorization: Bearer vlxmcp_your_token_here"
```

**Laissez-lui le temps de compiler.** La première compilation avec une grande bibliothèque peut prendre plusieurs minutes, et les deux agents n'attendent qu'une minute. Le plugin définit une limite plus longue. Sans le plugin, `tool_timeout_sec = 480` remplit ce rôle dans Codex, et dans Claude Code, lancez-le avec `MCP_TIMEOUT=480000 claude`.

La fenêtre affiche **Connected** lorsque votre agent effectue son premier appel.

## Ce que l'agent peut faire

Votre agent dispose de presque tous les outils de l'assistant intégré à l'application. Il peut

- lire le projet : les cartes, les composants, les fils et les fichiers,
- placer des composants et des cartes, mettre des composants sur une breadboard et les câbler,
- écrire et modifier le code,
- partir de l'un des exemples terminés de la galerie,
- vérifier le circuit et **compiler** : `compile_sketch` construit le firmware sur le
  serveur Velxio et transmet à l'agent les messages du compilateur, afin qu'il puisse corriger ses
  propres erreurs,
- créer un [monde 3D](#3d-worlds), lorsque vous en demandez un.

Il peut aussi lire les **compétences** de Velxio : les noms exacts des broches de chaque composant, son câblage et les points à surveiller dans le simulateur. Ainsi, il n'a pas à deviner comment un SSD1306 ou un DHT22 est connecté.

**Il ne peut pas lancer la simulation.** Celle-ci se déroule dans votre onglet : lorsque la compilation est réussie, appuyez sur **Run** dans cet onglet et dites à votre agent ce que vous voyez. Si quelque chose ne va pas, collez-lui ce que dit le moniteur série. Les cartes qui exécutent MicroPython ou Linux n'ont rien à compiler : **Run** lance le programme.

## 3D Worlds

Un [World](/docs/fr/worlds/overview/) est votre circuit dans une scène 3D : le firmware déplace ce qui s'y trouve et les capteurs le mesurent. Votre agent en crée un seulement lorsque vous le demandez :

> _"Construis une poubelle intelligente avec un Arduino Uno, en 3D."_

> _"Place ce circuit sur une table en 3D et accroche une barrière au servo."_

- **Il part de quelque chose qui fonctionne.** C'est l'un des
  [projets terminés](/docs/fr/worlds/places/), ou votre propre circuit sur une table, avec
  la vraie carte, les composants et les fils. Il n'écrit que ce qui est nouveau, dans de petits
  fichiers.
- **Demandez une chose à la fois.** D'abord le circuit sur sa table, puis ce qui bouge,
  puis ce que voit le capteur.
- **Vous êtes ses yeux.** Votre agent ne peut pas voir la scène. Appuyez sur **3D** et **Run** dans
  l'onglet Velxio, regardez et dites-lui ce qui ne va pas, ou donnez-lui une capture d'écran.

Ce qu'il écrit est une page et quelques fichiers que vous pouvez aussi modifier à la main : voir
[Construire une scène avec velxio/bench](/docs/fr/worlds/bench/).

## Sécurité

Lorsque vous **vous connectez**, le navigateur indique quel programme souhaite se connecter et à
quel compte. Il peut lire et modifier vos projets, mais pas votre compte, votre
offre ni votre mot de passe. Au bout de 30 jours, vous vous reconnectez. Pour qu'un ordinateur
oublie la connexion avant cela, déconnectez-vous dans votre agent : **Clear authentication** dans
`/mcp` dans Claude Code, `codex mcp logout velxio` dans Codex. Velxio lui-même ne peut pas
mettre fin à une connexion avant la fin des 30 jours. Sur un ordinateur qui n'est pas le vôtre,
connectez-vous plutôt avec un jeton : vous pouvez le révoquer à tout moment.

Un **jeton** peut faire moins de choses et est conçu pour être collé dans un autre programme :

- **Il est réservé à un seul projet.** Il n'ouvre jamais un autre projet ni votre compte.
- **Vous ne le voyez qu'une fois.** Velxio n'en conserve qu'un hachage.
- **Vous pouvez le révoquer.** La fenêtre liste chaque connexion avec **Revoke**, et
  **Revoke all** met fin à toutes ces connexions. Cela prend effet immédiatement.
- **Il expire** au bout de 90 jours. Générez-en un nouveau pour continuer.

Si vous collez un jeton quelque part par erreur, ouvrez la fenêtre et appuyez sur **Revoke**.

## Remarques et limites

- Ce que fait l'agent est enregistré dans votre projet comme le sont vos propres modifications.
- Si le projet est lié à [GitHub Sync](/docs/fr/getting-started/github-sync/),
  ses modifications vont aussi dans votre dépôt, plusieurs d'entre elles dans un seul commit.
- Lorsque vous et l'agent modifiez le projet au même moment, l'agent est averti
  que le projet a changé et le relit.
- Un agent ne peut pas ajouter de bibliothèque au projet. Il en a rarement besoin : pour les bibliothèques
  dont dispose Velxio, le `#include` suffit. Pour une autre, ajoutez-la vous-même, avec
  [**Libraries**](/docs/fr/programming/libraries/) dans la barre d'outils.
