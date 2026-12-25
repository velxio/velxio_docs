---
title: Connetti Claude Code o Codex
description: Consenti al tuo agente AI, Claude Code o Codex, di lavorare all'interno di un progetto Velxio salvato tramite MCP. Posiziona e collega i componenti, scrive il firmware, lo compila e crea 3D Worlds.
sidebar:
  order: 6
  badge:
    text: Pro
    variant: tip
---

L'assistente di Velxio, in [Auto](/docs/it/ai/agent-mode/), lavora per te
_all'interno_ dell'app. Puoi anche far fare questo lavoro a un agente tuo: **Claude Code** o
**OpenAI Codex**, nel tuo terminale, si connette a un progetto che hai salvato e ci lavora. I componenti, i fili e il codice compaiono sulla tua area di lavoro in pochi secondi.

Funziona tramite [MCP](https://modelcontextprotocol.io), il Model Context
Protocol: Velxio è un server con gli strumenti per costruire un circuito, e il tuo agente
li chiama.

![La finestra Connect AI agent, con le schede Claude Code e Codex, il comando di configurazione e la connessione attiva](../../../../assets/docs/ai/connect-agent.png)

:::note
La connessione di un agente esterno è una funzione **Pro**. All'interno dell'app, Maker ha
l'assistente che costruisce ([Auto](/docs/it/ai/agent-mode/)) e quello che
insegna ([Tutor](/docs/it/ai/tutor-mode/)), mentre Free ha [Ask](/docs/it/ai/chat/)
e [Plan](/docs/it/ai/plan-mode/). Vedi i [piani](/docs/it/getting-started/plans/).
:::

## Prima di iniziare

**Salva il progetto**: assegnagli un nome e tienilo aperto in una scheda di Velxio. Il tuo
agente lavora nel progetto salvato, e la scheda è il punto in cui lo vedi e premi
**Run** (Avvia).

## Installa il plugin

Il plugin porta con sé la connessione e le competenze necessarie in un solo passaggio. Lo stesso plugin funziona
in Claude Code e in Codex.

### In Claude Code

```
/plugin marketplace add velxio/velxio-plugin
/plugin install velxio@velxio
/reload-plugins
```

Poi digita `/mcp`, scegli il server velxio e accedi. Il browser si apre, indica
chi vuole connettersi e ti chiede di **Allow access** (Consenti accesso).

Ti fornisce questi comandi:

| Comando                                             | Cosa fa                                                   |
| --------------------------------------------------- | -------------------------------------------------------------- |
| `/velxio:build an HC-SR04 that prints the distance` | Costruisce il circuito e il relativo firmware, lo verifica e lo compila |
| `/velxio:world a smart bin`                         | Crea un [3D World](#3d-worlds) del progetto                  |
| `/velxio:check`                                     | Verifica e compila ciò che è presente                              |
| `/velxio:connect`                                   | Aiuta quando la connessione non funziona                        |

Non ti servono: dì cosa vuoi con parole tue e Claude troverà gli strumenti.

### In Codex

Nel tuo terminale:

```bash
codex plugin marketplace add velxio/velxio-plugin
codex plugin add velxio@velxio
codex mcp login velxio
```

L'ultimo comando apre il browser per l'accesso. Poi avvia `codex` e dì cosa vuoi. Per essere sicuro che usi ciò che il plugin conosce, digita `$` e scegli una delle sue skill: `velxio:velxio-circuits` per un circuito, `velxio:velxio-worlds` per un 3D World.

### In quale progetto lavora

Dopo che hai effettuato l'accesso, il tuo agente lavora nel progetto modificato più di recente. Quando ne hai diversi aperti, indica quello a cui ti riferisci: il suo id è nel comando mostrato dalla finestra **Connect AI agent**.

```bash
VELXIO_PROJECT=your-project-id claude     # or codex
```

## Connetti senza il plugin

Ottieni gli stessi strumenti, senza i comandi e le skill del plugin.

1. **Apri la finestra.** Premi **Claude / Codex** nella casella dei messaggi della chat,
   oppure vai su **File → Connect AI agent (Claude/Codex)** nell'editor.
2. **Copia ciò che mostra** per il tuo agente e inseriscilo nel terminale.

Per Claude Code è un solo comando. Indica il nome del tuo progetto e la prima volta accedi con
`/mcp`:

```bash
claude mcp add --transport http velxio https://velxio.dev/api/pro/mcp \
  --header "X-Velxio-Project: your-project-id"
```

Per Codex, e ovunque tu non possa accedere con un browser, genera un **token** nella finestra. Vale solo per quel progetto e dura 90 giorni. In
`~/.codex/config.toml`:

```toml
[mcp_servers.velxio]
url = "https://velxio.dev/api/pro/mcp"
http_headers = { "Authorization" = "Bearer vlxmcp_your_token_here" }
tool_timeout_sec = 480
```

In Claude Code:

```bash
claude mcp add --transport http velxio https://velxio.dev/api/pro/mcp \
  --header "Authorization: Bearer vlxmcp_your_token_here"
```

**Dagli tempo di compilare.** La prima compilazione con una libreria grande può richiedere alcuni minuti, e entrambi gli agenti aspettano solo un minuto. Il plugin imposta un limite più lungo. Senza il plugin, `tool_timeout_sec = 480` lo fa in Codex, mentre in Claude Code avvialo con
`MCP_TIMEOUT=480000 claude`.

La finestra mostra **Connected** (Connesso) quando il tuo agente effettua la prima chiamata.

## Cosa può fare l'agente

Il tuo agente dispone di quasi tutti gli strumenti dell'assistente nell'app. Può

- leggere il progetto: le schede, i componenti, i fili e i file,
- posizionare componenti e schede, mettere componenti su una breadboard e collegarli,
- scrivere e modificare il codice,
- partire da uno degli esempi completati della galleria,
- verificare il circuito e **compilare**: `compile_sketch` compila il firmware sul
  server Velxio e comunica all'agente ciò che dice il compilatore, così può correggere i propri errori,
- creare un [3D World](#3d-worlds), quando ne chiedi uno.

Può anche leggere le **skill** di Velxio: i nomi esatti dei pin di ogni componente, come è cablato e a cosa prestare attenzione nel simulatore. Così non deve indovinare come sono collegati un SSD1306 o un DHT22.

**Non può eseguire la simulazione.** Questa avviene nella tua scheda: quando la compilazione è andata a buon fine, premi lì **Run** e dì al tuo agente cosa vedi. Se qualcosa non va, incolla nel messaggio ciò che dice il monitor seriale. Le schede che eseguono MicroPython o Linux non hanno nulla da compilare: **Run** avvia il programma.

## 3D Worlds

Un [World](/docs/it/worlds/overview/) è il tuo circuito in una scena 3D: il firmware muove
ciò che contiene e i sensori lo misurano. Il tuo agente ne crea uno solo quando glielo chiedi:

> _"Costruisci un cestino intelligente con un Arduino Uno, in 3D."_

> _"Metti questo circuito su un tavolo in 3D e monta una barriera sul servo."_

- **Parte da qualcosa che funziona.** Uno dei
  [progetti completati](/docs/it/worlds/places/) oppure il tuo circuito su un tavolo, con
  la scheda, i componenti e i fili reali. Ciò che scrive è solo la parte nuova, in file di piccole dimensioni.
- **Chiedi una cosa alla volta.** Prima il circuito sul suo tavolo, poi ciò che si muove,
  poi ciò che vede il sensore.
- **Sei tu i suoi occhi.** Il tuo agente non può vedere la scena. Premi **3D** e **Run** nella
  scheda di Velxio, guarda e digli cosa non va, oppure forniscigli uno screenshot.

Ciò che scrive è una pagina e pochi file che puoi modificare anche a mano: vedi
[Crea una scena con velxio/bench](/docs/it/worlds/bench/).

## Sicurezza

Quando effettui il **sign in**, il browser mostra quale programma vuole connettersi e a
quale account. Può leggere e modificare i tuoi progetti, ma non il tuo account, il tuo piano o la tua password. Dopo 30 giorni dovrai effettuare di nuovo l'accesso. Per far dimenticare prima la connessione a un computer, esci dal tuo agente: **Clear authentication** (Cancella autenticazione) in
`/mcp` in Claude Code, `codex mcp logout velxio` in Codex. Velxio stesso non può
terminare un accesso prima che siano trascorsi i 30 giorni. Su un computer che non è tuo, connettiti invece con un token: puoi revocarlo in qualsiasi momento.

Un **token** può fare meno ed è pensato per essere incollato in un altro programma:

- **Vale per un solo progetto.** Non apre mai un altro progetto né il tuo account.
- **Lo vedi una sola volta.** Velxio conserva solo un hash.
- **Puoi revocarlo.** La finestra elenca ogni connessione con **Revoke** (Revoca) e
  **Revoke all** (Revoca tutto) le termina tutte. Ha effetto immediato.
- **Scade** dopo 90 giorni. Generane uno nuovo per continuare.

Se incolli un token nel posto sbagliato per errore, apri la finestra e premi **Revoke**.

## Note e limiti

- Ciò che fa l'agente viene salvato nel tuo progetto come le tue stesse modifiche.
- Se il progetto è collegato a [GitHub Sync](/docs/it/getting-started/github-sync/),
  anche le sue modifiche vanno nel tuo repository, diverse in un unico commit.
- Quando tu e l'agente modificate il progetto nello stesso momento, all'agente viene segnalato
  che il progetto è cambiato e lo rilegge.
- Un agente non può aggiungere una libreria al progetto. Raramente deve farlo: per le librerie
  disponibili in Velxio, l'`#include` è sufficiente. Un'altra la aggiungi tu stesso, con
  [**Libraries**](/docs/it/programming/libraries/) (Librerie) nella barra degli strumenti.
