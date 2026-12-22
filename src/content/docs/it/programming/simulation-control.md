---
title: Controllare la simulazione
description: Avvia, ferma, ripristina e interagisci con un circuito in esecuzione.
sidebar:
  order: 7
---

## Run / Stop / Reset

I tre pulsanti di trasporto nella barra degli strumenti, accanto al selettore della lingua:

![Il gruppo di trasporto: compila, esegui, ferma, ripristina](../../../../assets/docs/programming/transport.png)

- **Run** (Esegui) — compila se necessario, avvia il firmware, avvia il mondo.
- **Stop** (Ferma) — arresta la simulazione. Il circuito mantiene il suo disegno ma
  nulla viene eseguito.
- **Reset** (Ripristina) — riavvia il firmware dall'inizio senza ricompilare.

Il punto di stato accanto al nome della scheda nell'albero dei file traccia lo stato:
Idle, Compiled, Running.

## Interagire durante l'esecuzione

La tela è attiva durante la simulazione:

- **Pulsanti e interruttori** rispondono ai clic.
- **Potenziometri, encoder e sensori** espongono controlli per modificarne i
  valori — la temperatura di un DHT22, il livello di luce di un LDR — e il firmware
  vede subito il cambiamento.
- **Display, LED e motori** mostrano il loro stato reale pilotato.

Anche le modifiche alle proprietà dall'[ispettore dei componenti](/docs/it/circuit-editor/part-inspector/)
si applicano in tempo reale.

## Più schede

Un progetto può contenere **più di una scheda**, ciascuna con il proprio codice, la propria scheda
seriale e il proprio stato di esecuzione — il selettore di scheda nella barra degli strumenti sceglie quale
scheda è il bersaglio dell'editor di codice e dei pulsanti di trasporto. Le schede possono comunicare tra
loro tramite UART, I2C, SPI o un semplice filo, qualunque sia il loro tipo: vedi
[Schede che comunicano tra loro](/docs/it/circuit-editor/boards-together/).

## Il motore analogico

L'attività dei pin digitali e i componenti analogici vengono risolti insieme: il
**badge SPICE** giallo sopra il circuito mostra la dimensione della rete analogica e il tempo di
risoluzione. Quando un circuito danneggerebbe un componente (un LED senza resistenza in serie,
in modalità elettrica), il verificatore lo segnala prima dell'avvio dell'esecuzione — correggi il
cablaggio o il valore e premi di nuovo Run.
