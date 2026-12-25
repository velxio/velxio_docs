---
title: "Auto: costruisce per te"
description: Di' cosa vuoi e l'assistente posiziona i componenti, li collega, scrive il codice, lo esegue e lo corregge finché non funziona.
sidebar:
  order: 2
---

In **Auto** dici cosa vuoi e l'assistente lo costruisce sulla tua area di lavoro mentre osservi. Posiziona i componenti, li collega, scrive il codice, lo compila, lo esegue e corregge il circuito o il codice finché non funziona:

![Il pannello IA in Auto](../../../../assets/docs/ai/mode-auto.png)

Prova a chiedere:

- _"Costruisci un semaforo con 3 LED."_
- _"Aggiungi un display OLED a questa scheda e mostra un contatore."_
- _"Le letture del mio pulsante sono instabili. Correggi lo sketch."_
- _"Converti questo progetto in MicroPython."_

Auto è incluso nei piani Maker e Pro. Nel piano Free puoi ottenere la stessa richiesta pianificata passo dopo passo in [Plan](/docs/it/ai/plan-mode/).

## Mantieni il controllo

- Tutto confluisce nel tuo progetto abituale: i componenti compaiono sull'area di lavoro e le modifiche nell'editor del codice. Guarda il risultato, modificalo o chiedi il passo successivo.
- **Stop** (Interrompi) termina subito l'attività.
- **Undo this turn** (Annulla questo turno), sotto l'ultima risposta, riporta il progetto com'era prima di quella risposta.
- Quando una compilazione o un'esecuzione fallisce, l'assistente legge l'output del compilatore e il monitor seriale, come faresti tu, e riprova.

## Usare Auto al meglio

- **Chiedi passi piccoli**: "aggiungi un DHT22 e stampa la temperatura" dà risultati migliori di una pagina di requisiti.
- **Per un progetto grande, parti da Plan**: leggi i passaggi, cambia ciò che non ti piace e premi **Build it** (Costruiscilo).
- **Lascialo finire**: un'attività può comprendere molte azioni (posiziona, collega, scrive il codice, compila, esegue) e il pannello ti dice cosa sta facendo.
- **Allega un'immagine** di un circuito che vuoi riprodurre: può partire da una foto o da uno schema.

## Chiedi un World 3D

Un [World](/docs/it/worlds/overview/) è il tuo circuito in una scena 3D: il firmware muove ciò che contiene e i sensori lo misurano. Auto ne crea uno solo quando glielo chiedi.

- **Parti da uno già pronto.** _"Un parcheggio con una barriera, in 3D"_ porta con sé il progetto e la sua scena. [Progetti di tutti i giorni](/docs/it/worlds/places/) li contiene tutti.
- **Oppure parti dal tuo circuito.** _"Metti questo circuito su un tavolo in 3D"_ mostra la scheda reale, i suoi componenti e i suoi fili e funziona subito.
- **Poi una cosa alla volta.** _"Monta una barriera sul servo."_ Guarda il risultato, di' cosa non va e continua: _"Ora un'auto che il sensore rileva."_

Trovi altri dettagli in [Chiedi a Velxio AI di crearne uno](/docs/it/worlds/places/#ask-velxio-ai-for-one).

## Cosa utilizza

Auto utilizza **crediti**: una richiesta costa quanto il lavoro che comporta, sommato e arrotondato per eccesso una sola volta. Una domanda ne richiede di solito da 1 a 3, una piccola modifica da 2 a 6 e un lavoro importante, come una nuova parte di un gioco di grandi dimensioni, da 15 a 40. Sotto l'ultima risposta vedi quanti crediti ha usato e sotto la casella del messaggio quanti ne hai usati oggi. Quando i crediti del giorno sono esauriti, [Ask](/docs/it/ai/chat/) funziona comunque. Vedi i [piani](/docs/it/getting-started/plans/).
