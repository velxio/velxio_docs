---
title: Übersicht über den KI-Assistenten
description: "Der KI-Assistent im Velxio-Editor und seine vier Modi: Auto, Plan, Fragen und Tutor."
sidebar:
  order: 1
---

Velxio hat einen KI-Assistenten, der an Ihrem Projekt arbeitet: Er sieht die
Schaltung auf der Arbeitsfläche, liest den Code im Editor und das, was die
Simulation ausgibt. Wie viel er tut, entscheiden Sie. Die Schaltfläche im
Nachrichtenfeld des Chats hat vier Modi:

| Modus | Was Sie damit tun können | Tarife | Was er verbraucht |
| --- | --- | --- | --- |
| [**Auto**](/docs/de/ai/agent-mode/) | Etwas verlangen und es bauen lassen: Er verdrahtet die Schaltung, schreibt den Code, führt ihn aus und korrigiert, bis es funktioniert. | Maker und Pro | Guthaben (Credits) |
| [**Plan**](/docs/de/ai/plan-mode/) | Die Schritte sehen, bevor etwas angefasst wird, sie ändern und bauen lassen, wenn Sie es sagen. | Free, Maker und Pro | Guthaben. Bei Free eine der Nachrichten des Tages |
| [**Fragen**](/docs/de/ai/chat/) (Ask) | Nach einem Fehler, einem Pin oder einer Zeile des Sketches fragen. Er antwortet und erklärt und ändert weder Ihre Schaltung noch Ihren Code. | Free, Maker und Pro | Kein Guthaben: 300 Nachrichten pro Tag |
| [**Tutor**](/docs/de/ai/tutor-mode/) | Selbst bauen, mit einem Begleiter, der den nächsten Schritt nennt und prüft, was Sie gemacht haben. | Maker und Pro | Guthaben |

Der Tarif No AI hat keinen Assistenten. Wie viel Guthaben jeder Tarif hat und
wie es gezählt wird, steht unter [Tarife](/docs/de/getting-started/plans/).

## Einen Modus wählen

- **Mit der Maus**: Drücken Sie im Nachrichtenfeld die Schaltfläche, die den
  Modus anzeigt, und wählen Sie einen anderen.
- **Mit der Tastatur**: **Alt+P** (Option+P auf einem Mac) geht zum nächsten
  Modus, den Ihr Tarif hat.
- **In der Nachricht selbst**: Beginnen Sie sie mit `/auto`, `/plan`, `/ask`
  oder `/tutor`. Der Chat bleibt in diesem Modus.

Der Modus wird beim Senden der Nachricht übernommen und gilt, bis diese
Aufgabe endet. Wenn Sie ihn ändern, während der Assistent arbeitet, gilt die
Änderung für Ihre nächste Nachricht.

Bei Free zeigt das Menü ebenfalls alle vier Modi: Auto und Tutor tragen den
Namen des Tarifs, der sie enthält.

## Den eigenen Agenten verwenden

Wenn Sie schon mit Claude Code oder Codex arbeiten, verbindet die Schaltfläche
**Claude / Codex** im Nachrichtenfeld ihn mit Ihrem Projekt. Das ist eine
Pro-Funktion: siehe
[Claude Code oder Codex verbinden](/docs/de/ai/connect-external-agent/).
