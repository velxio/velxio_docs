---
title: "Piano: i passi prima di costruire"
description: L'assistente studia il tuo progetto e propone i passi. Il circuito e il codice non cambiano finché non lo dici tu.
sidebar:
  order: 3
---

In **Piano** (Plan) l'assistente studia il tuo progetto e propone come fare
quello che chiedi, passo per passo. Non cambia né il tuo circuito né il tuo
codice, e non compila e non esegue.

<!-- ![Un piano nel pannello AI, con i suoi passi e i suoi tre pulsanti](../../../../assets/docs/ai/mode-plan.png) -->

Prova a chiedere:

- _"Voglio una pianta che si annaffi da sola. Come la costruiresti?"_
- _"Aggiungi un display a questo progetto."_
- _"Sposta questo progetto dall'Arduino UNO a un ESP32."_

Piano funziona su Free, Maker e Pro.

## Cosa ricevi

Una scheda con un titolo, da due a otto passi numerati e i componenti che
aggiungerebbe. Su Maker e Pro ha tre pulsanti:

| Pulsante | Cosa succede |
| --- | --- |
| **Costruisci** | Il piano passa ad [Auto](/docs/it/ai/agent-mode/), che comincia a costruirlo. |
| **Cambia qualcosa** | Dici cosa vuoi di diverso e ricevi un piano nuovo. |
| **Lo monto io** | Costruisci tu, e l'assistente ti guida in [Tutor](/docs/it/ai/tutor-mode/). |

Su Free ne ha due. Il primo porta il nome del piano a pagamento che può
costruirlo, e con **Lo monto io** l'assistente ti guida in
[Chiedi](/docs/it/ai/chat/). Per cambiare i passi, scrivi cosa vuoi di
diverso.

Se più avanti passi a quel piano, la scheda è ancora lì, pronta da costruire.
In un progetto salvato resta nella chat. In uno che non hai salvato, vai ai
piani con quel primo pulsante: questo browser conserva allora la scheda per 7
giorni.

Se ti serviva solo una risposta, ricevi la risposta, senza scheda.

## Cosa guarda

Il tuo codice, il circuito e i suoi fili, il monitor seriale e i display
della simulazione, il catalogo dei componenti e qualsiasi link che incolli.
Può chiederti qualcosa prima, quando la risposta cambia il piano.

## Cosa usa

Su Maker e Pro un piano usa crediti, contati come in Auto. Su Free è uno dei
300 messaggi del giorno. Vedi [piani](/docs/it/getting-started/plans/).
