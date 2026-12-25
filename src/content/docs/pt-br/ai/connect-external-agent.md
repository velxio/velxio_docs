---
title: Conecte o Claude Code ou o Codex
description: Deixe seu próprio agente de IA, Claude Code ou Codex, criar em um projeto Velxio salvo via MCP. Ele posiciona e conecta os componentes, escreve o firmware, compila e cria Mundos 3D.
sidebar:
  order: 6
  badge:
    text: Pro
    variant: tip
---

O próprio assistente do Velxio, em [Auto](/docs/pt-br/ai/agent-mode/), cria para você
_dentro_ do aplicativo. Você também pode fazer isso com seu próprio agente:
**Claude Code** ou **OpenAI Codex**, no seu terminal, conecta-se a um projeto
salvo e trabalha nele. Os componentes, os fios e o código aparecem na sua tela em
poucos segundos.

Funciona via [MCP](https://modelcontextprotocol.io), o Model Context Protocol: o
Velxio é um servidor com as ferramentas para montar um circuito, e seu agente as
chama.

![A janela Connect AI agent, com as abas Claude Code e Codex, o comando de configuração e a conexão ativa](../../../../assets/docs/ai/connect-agent.png)

:::note
Conectar um agente externo é um recurso **Pro**. Dentro do aplicativo, o Maker tem
o assistente que cria ([Auto](/docs/pt-br/ai/agent-mode/)) e o que ensina
([Tutor](/docs/pt-br/ai/tutor-mode/)), e o Free tem [Ask](/docs/pt-br/ai/chat/) e
[Plan](/docs/pt-br/ai/plan-mode/). Veja os [planos](/docs/pt-br/getting-started/plans/).
:::

## Antes de começar

**Salve o projeto**: dê um nome a ele e mantenha-o aberto em uma aba do Velxio.
Seu agente trabalha no projeto salvo, e a aba é onde você o vê e pressiona
**Run**.

## Instale o plugin

O plugin traz a conexão e o conhecimento necessário em uma única etapa. O mesmo
plugin funciona no Claude Code e no Codex.

### No Claude Code

```
/plugin marketplace add velxio/velxio-plugin
/plugin install velxio@velxio
/reload-plugins
```

Depois, digite `/mcp`, escolha o servidor velxio e faça login. Seu navegador abre,
informa quem deseja se conectar e pede que você selecione **Allow access**
(Permitir acesso).

Isso oferece a você estes comandos:

| Comando                                             | O que faz                                                      |
| --------------------------------------------------- | -------------------------------------------------------------- |
| `/velxio:build an HC-SR04 that prints the distance` | Monta o circuito e o firmware, verifica e compila             |
| `/velxio:world a smart bin`                         | Cria um [Mundo 3D](#3d-worlds) do projeto                     |
| `/velxio:check`                                     | Verifica e compila o que está lá                              |
| `/velxio:connect`                                   | Ajuda quando a conexão não funciona                           |

Você não precisa deles: diga o que quer com suas próprias palavras, e o Claude
encontra as ferramentas.

### No Codex

No seu terminal:

```bash
codex plugin marketplace add velxio/velxio-plugin
codex plugin add velxio@velxio
codex mcp login velxio
```

O último abre seu navegador para fazer login. Depois, inicie `codex` e diga o que
você quer. Para ter certeza de que ele usa o que o plugin sabe, digite `$` e
escolha uma das habilidades dele: `velxio:velxio-circuits` para um circuito,
`velxio:velxio-worlds` para um Mundo 3D.

### Em qual projeto ele trabalha

Depois do login, seu agente trabalha no projeto que foi alterado por último.
Quando você tiver vários abertos, nomeie o que você quer dizer: o id dele está no
comando que a janela **Connect AI agent** mostra.

```bash
VELXIO_PROJECT=your-project-id claude     # or codex
```

## Conecte sem o plugin

Você obtém as mesmas ferramentas, sem os comandos e as habilidades do plugin.

1. **Abra a janela.** Pressione **Claude / Codex** na caixa de mensagem do chat,
   ou vá até **File → Connect AI agent (Claude/Codex)** no editor.
2. **Copie o que ele mostra** para o seu agente e coloque no seu terminal.

Para o Claude Code, esse é um comando. Ele nomeia seu projeto, e você faz login
com `/mcp` na primeira vez:

```bash
claude mcp add --transport http velxio https://velxio.dev/api/pro/mcp \
  --header "X-Velxio-Project: your-project-id"
```

Para o Codex, e onde você não puder fazer login com um navegador, gere um
**token** na janela. Ele vale para aquele projeto e dura 90 dias. Em
`~/.codex/config.toml`:

```toml
[mcp_servers.velxio]
url = "https://velxio.dev/api/pro/mcp"
http_headers = { "Authorization" = "Bearer vlxmcp_your_token_here" }
tool_timeout_sec = 480
```

No Claude Code:

```bash
claude mcp add --transport http velxio https://velxio.dev/api/pro/mcp \
  --header "Authorization: Bearer vlxmcp_your_token_here"
```

**Dê tempo para compilar.** A primeira compilação com uma biblioteca grande pode
levar alguns minutos, e ambos os agentes esperam apenas um minuto. O plugin define
um limite maior. Sem ele, `tool_timeout_sec = 480` faz isso no Codex, e no Claude
Code inicie com `MCP_TIMEOUT=480000 claude`.

A janela mostra **Connected** quando seu agente faz a primeira chamada.

## O que o agente pode fazer

Seu agente tem quase todas as ferramentas do assistente no aplicativo. Ele pode

- ler o projeto: as placas, os componentes, os fios e os arquivos,
- posicionar componentes e placas, colocar componentes em uma protoboard e
  conectá-los com fios,
- escrever e alterar o código,
- começar a partir de um dos exemplos finalizados da galeria,
- verificar o circuito e **compilar**: `compile_sketch` compila o firmware no
  servidor do Velxio e entrega ao agente o que o compilador diz, para que ele
  corrija os próprios erros,
- criar um [Mundo 3D](#3d-worlds), quando você pedir um.

Ele também pode ler as **habilidades** do Velxio: os nomes exatos dos pinos de
cada componente, como ele é conectado e o que observar no simulador. Assim, ele
não precisa adivinhar como um SSD1306 ou um DHT22 está conectado.

**Ele não pode executar a simulação.** Isso acontece na sua aba: quando a
compilação estiver verde, pressione **Run** ali e diga ao seu agente o que você
vê. Se algo estiver errado, cole para ele o que o monitor serial mostra. Placas
que rodam MicroPython ou Linux não têm o que compilar: **Run** inicia o programa.

## 3D Worlds

Um [Mundo](/docs/pt-br/worlds/overview/) é seu circuito em uma cena 3D: o firmware move
o que está nela, e os sensores medem isso. Seu agente cria um somente quando você
pede:

> _"Monte uma lixeira inteligente com um Arduino Uno, em 3D."_

> _"Coloque este circuito em uma mesa em 3D e pendure uma barreira no servo."_

- **Ele parte de algo que funciona.** Isso é um dos
  [projetos finalizados](/docs/pt-br/worlds/places/), ou o seu próprio circuito em uma
  mesa, com a placa real, os componentes e os fios. O que ele escreve é apenas o
  que é novo, em arquivos pequenos.
- **Peça uma coisa de cada vez.** Primeiro o circuito na mesa dele, depois o que
  se move, depois o que o sensor vê.
- **Você é os olhos dele.** Seu agente não pode ver a cena. Pressione **3D** e
  **Run** na aba do Velxio, olhe e diga a ele o que está errado, ou envie a ele
  uma captura de tela.

O que ele escreve é uma página e alguns arquivos que você também pode alterar
manualmente: veja [Crie uma cena com velxio/bench](/docs/pt-br/worlds/bench/).

## Segurança

Quando você **faz login**, o navegador mostra qual programa quer se conectar e
com qual conta. Ele pode ler e alterar seus projetos, mas não sua conta, seu plano
ou sua senha. Depois de 30 dias, você faz login novamente. Para fazer um computador
esquecer a conexão antes disso, faça logout no seu agente: **Clear authentication**
em `/mcp` no Claude Code, `codex mcp logout velxio` no Codex. O próprio Velxio não
pode encerrar um login antes que os 30 dias terminem. Em um computador que não é
seu, conecte-se com um token: você pode revogá-lo a qualquer momento.

Um **token** pode fazer menos e foi feito para ser colado em outro programa:

- **Ele vale para um projeto.** Nunca abre outro, nem sua conta.
- **Você o vê uma vez.** O Velxio guarda apenas um hash dele.
- **Você pode revogá-lo.** A janela lista cada conexão com **Revoke**, e
  **Revoke all** encerra todas elas. Isso entra em vigor imediatamente.
- **Ele expira** após 90 dias. Gere um novo para continuar.

Se você colar um token em algum lugar por engano, abra a janela e pressione
**Revoke**.

## Notas e limites

- O que o agente faz é salvo no seu projeto, assim como as suas próprias
  alterações.
- Se o projeto estiver vinculado ao [GitHub Sync](/docs/pt-br/getting-started/github-sync/),
  as alterações dele vão para o seu repositório também, várias delas em um único
  commit.
- Quando você e o agente alteram o projeto no mesmo momento, o agente é avisado de
  que o projeto mudou e o lê novamente.
- Um agente não pode adicionar uma biblioteca ao projeto. Raramente precisa: para
  as bibliotecas que o Velxio tem, o `#include` é suficiente. Outra você adiciona
  por conta própria, com [**Libraries**](/docs/pt-br/programming/libraries/) na barra de
  ferramentas.
