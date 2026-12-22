---
title: Oscilloscopio
description: "Osserva in tempo reale la forma d'onda di qualsiasi pin: canali, base dei tempi e trigger."
sidebar:
  order: 2
---

Attiva o disattiva l'oscilloscopio con il pulsante **Scope** nella barra degli strumenti. Si apre come pannello inferiore accanto al monitor seriale.

## Aggiungere un canale

Fai clic su **+ Add Channel** e scegli il pin della scheda da monitorare:

![Aggiunta di un canale dell'oscilloscopio](../../../../assets/docs/instruments/oscilloscope-add-channel.png)

Ogni canale riceve un colore e un'etichetta (scheda + pin). Rimuovine uno con la piccola **x** sotto la sua etichetta.

Per vedere una tensione invece del livello di un pin, fai clic con il tasto destro su un filo e scegli **Add to scope**. Senza alcuna scheda sulla tela, il menu di **+ Add Channel** elenca le reti del circuito.

## Leggere la traccia

Qui l'oscilloscopio osserva **GPIO2**, il pin del LED lampeggiante del [primo progetto](/docs/it/getting-started/first-project/):

![Un'onda quadra sull'oscilloscopio](../../../../assets/docs/instruments/oscilloscope.png)

Il tempo è quello della scheda stessa, non del computer: un impulso di 1 ms è largo 1 ms anche su un computer lento. I canali di due schede condividono una sola linea temporale e una nuova esecuzione (**Run**) parte con una traccia pulita.

**Le linee di un bus** mostrano ogni bit. Quelle di una UART su ogni scheda, e quelle dello SPI e dell'I2C hardware sulle schede Arduino, sul Pico e sulle schede STM32. Dove non vengono disegnate, come su un ESP32, un'etichetta come **I2C SDA** accanto al canale lo segnala: quella linea piatta non è un bus inattivo. Un bus creato dallo sketch a mano, pin per pin, viene mostrato ovunque.

## Controlli

| Controllo                          | Cosa fa                                                                                                                                                                                        |
| ---------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Time/div**                       | Scala orizzontale, da 0,1 ms a 5 s per divisione. Adattala al tuo segnale: un lampeggio di 1 s si legge meglio intorno a 100 ms/div, un PWM a 1 kHz intorno a 0,5 ms/div.                    |
| **V/div**, **Offset**, **DC / AC** | Scala verticale di un canale di tensione. **Auto** adatta ogni acquisizione; **AC** sottrae la media, per vedere un piccolo ripple.                                                           |
| **Trigger**                        | **Auto** (a scorrimento libero), **Normal** (disegna solo al trigger) o **Single** (un'acquisizione). Scegli il canale di trigger e il fronte: di salita, di discesa o entrambi. Un canale di tensione ha anche un **Level**. |
| **Pause / Run**                    | Congela il display per esaminare una forma d'onda.                                                                                                                                            |
| **Clear**                          | Cancella le tracce.                                                                                                                                                                            |

## Cosa provare

- **Misurare un duty cycle PWM**: esegui uno sketch con `analogWrite()`, osserva il pin a 0,5 ms/div e confronta il tempo alto con quello basso.
- **Catturare un evento singolo**: imposta il trigger su **Single**, fronte di salita, poi premi un pulsante nel tuo circuito.
- **Confrontare due segnali**: aggiungi due canali, ad esempio le uscite A e B di un encoder, e osserva la loro relazione di fase.
