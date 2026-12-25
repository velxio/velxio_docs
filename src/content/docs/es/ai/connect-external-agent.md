---
title: Conecta Claude Code o Codex
description: Permite que tu propio agente de IA, Claude Code o Codex, construya en un proyecto guardado de Velxio a través de MCP. Coloca y cablea los componentes, escribe el firmware, lo compila y crea 3D Worlds.
sidebar:
  order: 6
  badge:
    text: Pro
    variant: tip
---

El asistente propio de Velxio, en [Auto](/docs/es/ai/agent-mode/), construye por ti _dentro_ de la aplicación. También puedes hacer que lo haga tu propio agente: **Claude Code** o **OpenAI Codex**, en tu terminal, se conecta a un proyecto que guardaste y trabaja en él. Los componentes, los cables y el código aparecen en tu lienzo en unos segundos.

Funciona mediante [MCP](https://modelcontextprotocol.io), el Model Context Protocol: Velxio es un servidor con las herramientas para construir un circuito y tu agente las llama.

![La ventana Connect AI agent, con las pestañas Claude Code y Codex, el comando de configuración y la conexión activa](../../../../assets/docs/ai/connect-agent.png)

:::note
Conectar un agente externo es una función **Pro**. Dentro de la aplicación, Maker tiene el asistente que construye ([Auto](/docs/es/ai/agent-mode/)) y el que enseña ([Tutor](/docs/es/ai/tutor-mode/)), y Free tiene [Ask](/docs/es/ai/chat/) y [Plan](/docs/es/ai/plan-mode/). Consulta [planes](/docs/es/getting-started/plans/).
:::

## Antes de empezar

**Guarda el proyecto**: dale un nombre y mantenlo abierto en una pestaña de Velxio. Tu agente trabaja en el proyecto guardado, y la pestaña es donde lo ves y pulsas **Run** (Ejecutar).

## Instala el plugin

El plugin trae la conexión y los conocimientos en un solo paso. Funciona igual en Claude Code y en Codex.

### En Claude Code

```
/plugin marketplace add velxio/velxio-plugin
/plugin install velxio@velxio
/reload-plugins
```

Después escribe `/mcp`, elige el servidor velxio e inicia sesión. Se abre tu navegador, indica quién quiere conectarse y te pide que **Allow access** (Permitir acceso).

Te ofrece estos comandos:

| Comando                                             | Qué hace                                                   |
| --------------------------------------------------- | -------------------------------------------------------------- |
| `/velxio:build an HC-SR04 that prints the distance` | Construye el circuito y su firmware, lo comprueba y lo compila |
| `/velxio:world a smart bin`                         | Crea un [3D World](#3d-worlds) del proyecto                  |
| `/velxio:check`                                     | Comprueba y compila lo que hay                              |
| `/velxio:connect`                                   | Ayuda cuando la conexión no funciona                        |

No los necesitas: di lo que quieres con tus propias palabras y Claude encuentra las herramientas.

### En Codex

En tu terminal:

```bash
codex plugin marketplace add velxio/velxio-plugin
codex plugin add velxio@velxio
codex mcp login velxio
```

El último abre tu navegador para iniciar sesión. Después inicia `codex` y di lo que quieres. Para asegurarte de que usa lo que sabe el plugin, escribe `$` y elige una de sus habilidades: `velxio:velxio-circuits` para un circuito, `velxio:velxio-worlds` para un 3D World.

### En qué proyecto trabaja

Después de iniciar sesión, tu agente trabaja en el proyecto que se modificó por última vez. Cuando tengas varios abiertos, indica a cuál te refieres: su id está en el comando que muestra la ventana **Connect AI agent** (Conectar agente de IA).

```bash
VELXIO_PROJECT=your-project-id claude     # or codex
```

## Conéctate sin el plugin

Obtienes las mismas herramientas, sin los comandos ni las habilidades del plugin.

1. **Abre la ventana.** Pulsa **Claude / Codex** en el cuadro de mensaje del chat, o ve a **File → Connect AI agent (Claude/Codex)** en el editor.
2. **Copia lo que muestra** para tu agente y pégalo en tu terminal.

Para Claude Code es un solo comando. Incluye el nombre de tu proyecto y la primera vez inicias sesión con `/mcp`:

```bash
claude mcp add --transport http velxio https://velxio.dev/api/pro/mcp \
  --header "X-Velxio-Project: your-project-id"
```

Para Codex, y cuando no puedas iniciar sesión con un navegador, genera un **token** en la ventana. Es para ese único proyecto y dura 90 días. En `~/.codex/config.toml`:

```toml
[mcp_servers.velxio]
url = "https://velxio.dev/api/pro/mcp"
http_headers = { "Authorization" = "Bearer vlxmcp_your_token_here" }
tool_timeout_sec = 480
```

En Claude Code:

```bash
claude mcp add --transport http velxio https://velxio.dev/api/pro/mcp \
  --header "Authorization: Bearer vlxmcp_your_token_here"
```

**Dale tiempo para compilar.** La primera compilación con una biblioteca grande puede tardar algunos minutos, y ambos agentes solo esperan un minuto. El plugin establece un límite mayor. Sin él, `tool_timeout_sec = 480` hace eso en Codex, y en Claude Code inícialo con `MCP_TIMEOUT=480000 claude`.

La ventana muestra **Connected** (Conectado) cuando tu agente hace su primera llamada.

## Qué puede hacer el agente

Tu agente tiene casi todas las herramientas del asistente de la aplicación. Puede

- leer el proyecto: las placas, los componentes, los cables y los archivos,
- colocar componentes y placas, poner componentes en una protoboard y cablearlos,
- escribir y cambiar el código,
- partir de uno de los ejemplos terminados de la galería,
- comprobar el circuito y **compilar**: `compile_sketch` construye el firmware en el servidor de Velxio y le da al agente lo que dice el compilador, para que pueda corregir sus propios errores,
- crear un [3D World](#3d-worlds), cuando lo pidas.

También puede leer las **habilidades** de Velxio: los nombres exactos de los pines de cada componente, cómo se cablea y qué hay que tener en cuenta en el simulador. Así no tiene que adivinar cómo se conecta un SSD1306 o un DHT22.

**No puede ejecutar la simulación.** Eso ocurre en tu pestaña: cuando la compilación esté en verde, pulsa **Run** allí y cuéntale a tu agente lo que ves. Si algo va mal, pégale lo que dice el monitor serie. Las placas que ejecutan MicroPython o Linux no tienen nada que compilar: **Run** inicia el programa.

## 3D Worlds

Un [World](/docs/es/worlds/overview/) es tu circuito en una escena 3D: el firmware mueve lo que hay en ella y los sensores la miden. Tu agente crea uno solo cuando se lo pides:

> _"Construye una papelera inteligente con un Arduino Uno, en 3D."_

> _"Pon este circuito sobre una mesa en 3D y cuelga una barrera del servo."_

- **Parte de algo que funciona.** Se trata de uno de los [proyectos terminados](/docs/es/worlds/places/), o de tu propio circuito sobre una mesa, con la placa, los componentes y los cables reales. Lo que escribe es solo lo nuevo, en archivos pequeños.
- **Pide una cosa cada vez.** Primero el circuito sobre su mesa, después lo que se mueve y luego lo que ve el sensor.
- **Tú eres sus ojos.** Tu agente no puede ver la escena. Pulsa **3D** y **Run** en la pestaña de Velxio, mira y dile qué está mal, o dale una captura de pantalla.

Lo que escribe es una página y unos pocos archivos que también puedes cambiar a mano: consulta [Construye una escena con velxio/bench](/docs/es/worlds/bench/).

## Seguridad

Cuando **inicias sesión**, el navegador muestra qué programa quiere conectarse y a qué cuenta. Puede leer y cambiar tus proyectos, pero no tu cuenta, tu plan ni tu contraseña. A los 30 días vuelves a iniciar sesión. Para que un equipo olvide la conexión antes, cierra sesión en tu agente: **Clear authentication** (Borrar autenticación) en `/mcp` en Claude Code, `codex mcp logout velxio` en Codex. Velxio no puede cerrar una sesión antes de que pasen los 30 días. En un equipo que no sea tuyo, conéctate con un token en su lugar: puedes revocarlo en cualquier momento.

Un **token** puede hacer menos y está pensado para pegarlo en otro programa:

- **Es para un solo proyecto.** Nunca abre otro ni tu cuenta.
- **Lo ves una vez.** Velxio solo guarda un hash de él.
- **Puedes revocarlo.** La ventana enumera cada conexión con **Revoke** (Revocar), y **Revoke all** (Revocar todo) las finaliza todas. Surte efecto de inmediato.
- **Caduca** a los 90 días. Genera uno nuevo para continuar.

Si pegas un token en algún sitio por error, abre la ventana y pulsa **Revoke**.

## Notas y límites

- Lo que hace el agente se guarda en tu proyecto igual que tus propios cambios.
- Si el proyecto está vinculado a [GitHub Sync](/docs/es/getting-started/github-sync/), sus cambios también van a tu repositorio, varios de ellos en un mismo commit.
- Cuando tú y el agente modifican el proyecto al mismo tiempo, se le informa al agente de que el proyecto cambió y lo vuelve a leer.
- Un agente no puede añadir una biblioteca al proyecto. Rara vez tiene que hacerlo: para las bibliotecas que tiene Velxio, basta con `#include`. Otra la añades tú mismo, con [**Libraries** (Bibliotecas)](/docs/es/programming/libraries/) en la barra de herramientas.
