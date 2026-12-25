---
title: Claude Code oder Codex verbinden
description: Lass deinen eigenen KI-Agenten, Claude Code oder Codex, über MCP in einem gespeicherten Velxio-Projekt bauen. Er platziert und verdrahtet die Bauteile, schreibt die Firmware, kompiliert sie und erstellt 3D-Welten.
sidebar:
  order: 6
  badge:
    text: Pro
    variant: tip
---

Der eigene Assistent von Velxio in [Auto](/docs/de/ai/agent-mode/) baut für dich
_innerhalb_ der App. Du kannst das auch deinen eigenen Agenten machen lassen:
**Claude Code** oder **OpenAI Codex** in deinem Terminal verbindet sich mit
einem gespeicherten Projekt und arbeitet darin. Die Bauteile, die Leitungen und
der Code erscheinen innerhalb weniger Sekunden auf deiner Zeichenfläche.

Es funktioniert über [MCP](https://modelcontextprotocol.io), das Model Context
Protocol: Velxio ist ein Server mit den Werkzeugen zum Aufbau einer Schaltung,
und dein Agent ruft sie auf.

![Das Fenster Connect AI agent mit den Tabs Claude Code und Codex, dem Einrichtungsbefehl und der aktiven Verbindung](../../../../assets/docs/ai/connect-agent.png)

:::note
Das Verbinden eines externen Agenten ist eine **Pro**-Funktion. In der App hat
Maker den Assistenten, der baut ([Auto](/docs/de/ai/agent-mode/)), und den, der
unterrichtet ([Tutor](/docs/de/ai/tutor-mode/)), und Free hat [Ask](/docs/de/ai/chat/)
und [Plan](/docs/de/ai/plan-mode/). Siehe [Tarife](/docs/de/getting-started/plans/).
:::

## Bevor du beginnst

**Projekt speichern**: Gib ihm einen Namen und halte es in einem Velxio-Tab
geöffnet. Dein Agent arbeitet im gespeicherten Projekt, und im Tab siehst du die
Ergebnisse und drückst **Run** (Ausführen).

## Plugin installieren

Das Plugin bringt die Verbindung und das nötige Wissen in einem Schritt.
Dasselbe Plugin funktioniert in Claude Code und in Codex.

### In Claude Code

```
/plugin marketplace add velxio/velxio-plugin
/plugin install velxio@velxio
/reload-plugins
```

Dann tippe `/mcp`, wähle den Server velxio und melde dich an. Dein Browser
öffnet sich, zeigt an, wer sich verbinden möchte, und fordert dich auf,
**Allow access** (Zugriff erlauben) zu wählen.

Damit stehen dir diese Befehle zur Verfügung:

| Command                                             | What it does                                                   |
| --------------------------------------------------- | -------------------------------------------------------------- |
| `/velxio:build an HC-SR04 that prints the distance` | Baut die Schaltung und ihre Firmware, prüft sie und kompiliert sie |
| `/velxio:world a smart bin`                         | Erstellt eine [3D World](#3d-worlds) des Projekts              |
| `/velxio:check`                                     | Prüft und kompiliert, was vorhanden ist                        |
| `/velxio:connect`                                   | Hilft, wenn die Verbindung nicht funktioniert                  |

Du brauchst sie nicht: Sag in deinen eigenen Worten, was du möchtest, und
Claude findet die Werkzeuge.

### In Codex

In deinem Terminal:

```bash
codex plugin marketplace add velxio/velxio-plugin
codex plugin add velxio@velxio
codex mcp login velxio
```

Der letzte Befehl öffnet deinen Browser zur Anmeldung. Starte dann `codex` und
sag, was du möchtest. Um sicherzugehen, dass es nutzt, was das Plugin kennt,
tippe `$` und wähle einen seiner Skills: `velxio:velxio-circuits` für eine
Schaltung, `velxio:velxio-worlds` für eine 3D World.

### In welchem Projekt er arbeitet

Nach der Anmeldung arbeitet dein Agent im zuletzt geänderten Projekt. Wenn du
mehrere geöffnet hast, nenne das gemeinte Projekt: Seine ID steht im Befehl, den
das Fenster **Connect AI agent** anzeigt.

```bash
VELXIO_PROJECT=your-project-id claude     # or codex
```

## Ohne Plugin verbinden

Du erhältst dieselben Werkzeuge, ohne die Befehle und die Skills des Plugins.

1. **Fenster öffnen.** Drücke **Claude / Codex** im Nachrichtenfeld des Chats
   oder gehe im Editor zu **File → Connect AI agent (Claude/Codex)**.
2. **Kopiere, was es anzeigt**, für deinen Agenten und füge es in dein Terminal
   ein.

Für Claude Code ist das ein Befehl. Er nennt dein Projekt, und beim ersten Mal
meldest du dich mit `/mcp` an:

```bash
claude mcp add --transport http velxio https://velxio.dev/api/pro/mcp \
  --header "X-Velxio-Project: your-project-id"
```

Für Codex und überall dort, wo du dich nicht mit einem Browser anmelden kannst,
erzeuge ein **Token** im Fenster. Es gilt für genau dieses Projekt und ist 90
Tage gültig. In `~/.codex/config.toml`:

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

**Gib ihm Zeit zum Kompilieren.** Der erste Build mit einer großen Bibliothek
kann einige Minuten dauern, und beide Agenten warten nur eine Minute. Das Plugin
setzt ein längeres Limit. Ohne das Plugin sorgt `tool_timeout_sec = 480` in Codex
dafür, und in Claude Code startest du es mit `MCP_TIMEOUT=480000 claude`.

Das Fenster zeigt **Connected** (Verbunden) an, sobald dein Agent seinen ersten
Aufruf macht.

## Was der Agent kann

Dein Agent hat fast alle Werkzeuge des Assistenten in der App. Er kann

- das Projekt lesen: die Boards, die Bauteile, die Verbindungen und die Dateien,
- Bauteile und Boards platzieren, Bauteile auf ein Breadboard setzen und sie
  verdrahten,
- den Code schreiben und ändern,
- mit einem der fertigen Beispiele aus der Galerie beginnen,
- die Schaltung prüfen und **kompilieren**: `compile_sketch` baut die Firmware
  auf dem Velxio-Server und gibt dem Agenten weiter, was der Compiler meldet,
  damit er seine eigenen Fehler korrigieren kann,
- eine [3D World](#3d-worlds) erstellen, wenn du danach fragst.

Er kann auch die **Skills** von Velxio lesen: die genauen Pin-Namen jedes
Bauteils, wie es verdrahtet wird und worauf im Simulator zu achten ist. So muss
er nicht raten, wie ein SSD1306 oder ein DHT22 angeschlossen ist.

**Er kann die Simulation nicht ausführen.** Das geschieht in deinem Tab: Wenn
der Build grün ist, drücke dort **Run** und sag deinem Agenten, was du siehst.
Wenn etwas nicht stimmt, füge ihm ein, was der serielle Monitor anzeigt. Boards,
auf denen MicroPython oder Linux läuft, haben nichts zu kompilieren: **Run**
startet das Programm.

## 3D Worlds

Eine [World](/docs/de/worlds/overview/) ist deine Schaltung in einer 3D-Szene: Die
Firmware bewegt, was sich darin befindet, und die Sensoren messen sie. Dein Agent
erstellt eine nur, wenn du danach fragst:

> _"Baue eine intelligente Mülltonne mit einem Arduino Uno in 3D."_

> _"Stell diese Schaltung in 3D auf einen Tisch und befestige eine Schranke am
> Servo."_

- **Es beginnt mit etwas, das funktioniert.** Das ist eines der
  [fertigen Projekte](/docs/de/worlds/places/) oder deine eigene Schaltung auf einem
  Tisch, mit dem echten Board, den Bauteilen und Leitungen. Es schreibt nur das,
  was neu ist, in kleinen Dateien.
- **Frage nach einer Sache nach der anderen.** Zuerst die Schaltung auf ihrem
  Tisch, dann, was sich bewegt, dann, was der Sensor sieht.
- **Du bist seine Augen.** Dein Agent kann die Szene nicht sehen. Drücke **3D**
  und **Run** im Velxio-Tab, schau hin und sag ihm, was nicht stimmt, oder gib
  ihm einen Screenshot.

Was er schreibt, ist eine Seite und ein paar Dateien, die du auch von Hand ändern
kannst: Siehe [Eine Szene mit velxio/bench bauen](/docs/de/worlds/bench/).

## Sicherheit

Wenn du dich **anmeldest**, zeigt der Browser, welches Programm sich verbinden
möchte und mit welchem Konto. Es kann deine Projekte lesen und ändern, aber nicht
dein Konto, deinen Tarif oder dein Passwort. Nach 30 Tagen meldest du dich erneut
an. Damit ein Computer die Verbindung vorher vergisst, melde dich in deinem
Agenten ab: **Clear authentication** (Authentifizierung löschen) in `/mcp` in
Claude Code, `codex mcp logout velxio` in Codex. Velxio selbst kann eine
Anmeldung nicht beenden, bevor die 30 Tage abgelaufen sind. Auf einem Computer,
der nicht dir gehört, verbinde dich stattdessen mit einem Token: Du kannst es
jederzeit widerrufen.

Ein **Token** kann weniger und ist dafür gedacht, in ein anderes Programm
eingefügt zu werden:

- **Es gilt für ein Projekt.** Es öffnet niemals ein anderes Projekt und auch
  nicht dein Konto.
- **Du siehst es nur einmal.** Velxio speichert nur einen Hash davon.
- **Du kannst es widerrufen.** Das Fenster listet jede Verbindung mit **Revoke**
  (Widerrufen) auf, und **Revoke all** (Alle widerrufen) beendet alle. Es wirkt
  sofort.
- **Es läuft ab** nach 90 Tagen. Erzeuge ein neues, um weiterzumachen.

Wenn du ein Token versehentlich irgendwo einfügst, öffne das Fenster und drücke
**Revoke**.

## Hinweise und Grenzen

- Was der Agent tut, wird in deinem Projekt gespeichert, so wie auch deine
  eigenen Änderungen.
- Wenn das Projekt mit [GitHub Sync](/docs/de/getting-started/github-sync/)
  verknüpft ist, gehen seine Änderungen auch in dein Repository, mehrere davon
  in einem Commit.
- Wenn du und der Agent das Projekt im selben Moment ändern, wird dem Agenten
  mitgeteilt, dass sich das Projekt geändert hat, und er liest es erneut.
- Ein Agent kann dem Projekt keine Bibliothek hinzufügen. Er muss es selten: Für
  die Bibliotheken, die Velxio hat, reicht der `#include` aus. Eine weitere fügst
  du selbst hinzu, mit [**Libraries**](/docs/de/programming/libraries/)
  (Bibliotheken) in der Symbolleiste.
