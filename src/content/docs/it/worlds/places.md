---
title: Luoghi della vita quotidiana
description: Progetti completi con un circuito, il relativo firmware e una scena 3D che il circuito pilota. Aprine uno, premi Run e trasformalo in un tuo progetto.
sidebar:
  order: 1.5
---

Questi sono i progetti che le persone realizzano più spesso, ciascuno completo: il circuito, il firmware e un [World](/docs/it/worlds/overview/) in cui funziona. Il sensore a ultrasuoni del circuito misura l'auto che aspetta alla sbarra, e la sbarra si alza perché il servo del circuito ha girato. Taglia un filo nell'area di lavoro e smette di funzionare anche nella scena.

Apri un progetto, premi **Run** (Esegui) e usa i pulsanti della scena. Salvalo e diventa un tuo progetto, da modificare come vuoi.

## Strade e auto

### Parcheggio con sbarra

![Un'auto aspetta alla sbarra del parcheggio, sotto il cartello che conta i posti liberi](../../../../assets/docs/worlds/place-parking.webp)

[Apri il progetto](https://velxio.dev/example/uno-smart-parking-3d).
Arduino Uno, quattro HC-SR04, un servo, un LCD 16x2 con I2C, due LED.

Un HC-SR04 vede l'auto all'ingresso, tre sorvegliano i posti. La sbarra si alza solo quando c'è un posto libero, e aspetta che l'auto sia passata prima di abbassarsi. L'LCD indica quanti posti sono rimasti.

- **Nella scena:** invia auto, fai uscire un'auto parcheggiata facendo clic su di essa, oppure avvia un'ora di punta. **Sensors** (Sensori) mostra o nasconde ciò che vede ciascun HC-SR04.
- **Da modificare:** la distanza alla quale un'auto viene considerata in attesa (`CAR_WAITING`) e parcheggiata (`SPACE_TAKEN`).

### Semaforo con pulsante per l'attraversamento

![Persone attraversano sulle strisce pedonali mentre un'auto aspetta al semaforo rosso](../../../../assets/docs/worlds/place-crossing.webp)

[Apri il progetto](https://velxio.dev/example/uno-traffic-light-crossing-3d).
Arduino Uno, cinque LED, un pulsante, un HC-SR04.

Tre LED sono il semaforo delle auto e due quello dei pedoni. Qualcuno preme il pulsante, il programma cerca un momento senza auto, le ferma e lascia passare le persone, e il verde lampeggia prima che termini.

- **Nella scena:** invia persone e auto, oppure qualcuno di fretta che non guarda il semaforo.
- **Da modificare:** tutti i tempi del semaforo sono in cima allo sketch (`WALK_TIME`, `YELLOW_TIME`, `LONGEST_WAIT`).

### Sensore di parcheggio in garage

![Un'auto entra in retromarcia nel garage verso il sensore di distanza e le tre lampade sul muro](../../../../assets/docs/worlds/place-garage.webp)

[Apri il progetto](https://velxio.dev/example/uno-garage-parking-sensor-3d).
Arduino Uno, un HC-SR04, tre LED, un cicalino.

Il HC-SR04 sulla parete di fondo misura quanto è lontana l'auto. La luce passa dal verde al giallo al rosso, e il cicalino suona più velocemente man mano che l'auto si avvicina.

- **Nella scena:** guida l'auto con i tasti freccia, con i due pedali o trascinandola, e fermati sulla linea. **Follow the light** (Segui la luce) guida al posto tuo.
- **Da modificare:** `SLOW_DOWN` e `STOP`, le distanze della luce gialla e di quella rossa, e la velocità con cui suona il cicalino.

### Lampioni

![Tre lampioni accesi di sera mentre qualcuno passa davanti alle case](../../../../assets/docs/worlds/place-lamps.webp)

[Apri il progetto](https://velxio.dev/example/uno-street-lamps-3d).
Arduino Uno, un sensore di luce, un sensore PIR, tre LED.

Di giorno i lampioni sono spenti, di notte ne brilla uno, e tutti e tre quando qualcuno passa. È un buon primo progetto: lo sketch è breve, e il World mostra perché conta, perché al buio le persone inciampano nella scatola sul marciapiede.

- **Nella scena:** sposta il sole da mezzogiorno alla notte e manda qualcuno a fare una passeggiata.
- **Da modificare:** `DARK` e `BRIGHT`. Il sensore restituisce un numero più alto quando c'è meno luce.

## Casa e cortile

### Stanza intelligente

![Un soggiorno con le sue lampade, la tapparella, la ventola e lo schermo sulla parete](../../../../assets/docs/worlds/place-room.webp)

[Apri il progetto](https://velxio.dev/example/esp32-smart-room-3d).
ESP32, un sensore PIR, un sensore di luce, un DHT22, due LED, un servo, una ventola dietro un transistor, un OLED.

Le lampade brillano solo quando è buio e c'è qualcuno, e la ventola gira solo quando fa caldo e c'è qualcuno. La tapparella si chiude quando il sole è forte, anche in una stanza vuota. Un contatore confronta l'energia con una stanza in cui tutto resta acceso.

- **Nella scena:** fai entrare e uscire qualcuno, sposta il sole, accendi il riscaldamento, oppure lascia dormire la persona: un PIR vede il movimento, non le persone.
- **Da modificare:** `EMPTY_AFTER`, il tempo senza movimento prima che le lampade si spengano, e `DARK` e `NOT_DARK`, i due limiti di luce per le lampade.

### Ventola dell'aula

![Un'aula con i suoi alunni, la ventola sulla parete e il termometro](../../../../assets/docs/worlds/place-fan.webp)

[Apri il progetto](https://velxio.dev/example/uno-temperature-fan-3d).
Arduino Uno, un DHT22, un potenziometro, una ventola dietro un MOSFET, un LCD 16x2 con I2C, un LED.

La manopola imposta la temperatura desiderata. Più calda è l'aula, più veloce gira la ventola alla finestra, e vicino all'obiettivo si ferma.

- **Nella scena:** inizia e termina la lezione, lascia entrare il sole, oppure cambia quanto è caldo fuori. Una ventola non produce freddo: in una giornata calda porta dentro il calore.
- **Da modificare:** gira la manopola nell'area di lavoro, oppure cambia `START` e `FULL`, quanti gradi di troppo caldo avviano la ventola e la portano alla velocità massima.

### Cucina con allarme gas e incendio

![Una cucina con la bombola del gas, la valvola, il fornello, la ventola e l'allarme](../../../../assets/docs/worlds/place-kitchen.webp)

[Apri il progetto](https://velxio.dev/example/uno-gas-fire-kitchen-3d).
Arduino Uno, un sensore di gas, un sensore di fiamma, un servo, una ventola dietro un MOSFET, un cicalino, due LED.

Quando c'è gas il servo chiude la valvola, la ventola pulisce l'aria e il cicalino suona. Il gas torna solo quando l'aria è stata pulita per un po'.

- **Nella scena:** fai uscire gas senza fiamma, accendi il fornello, oppure dai fuoco a uno straccio, e confronta ciò che leggono i due sensori.
- **Da modificare:** `GAS_ALARM` e `FIRE_ALARM`, e osserva cosa succede quando sono troppo vicini al valore normale.

È una lezione sui sensori. Il gas reale richiede un rilevatore certificato.

### Allarme notturno

![Una casa di notte, un ladro che esce dalla finestra e la lampada rossa dell'allarme](../../../../assets/docs/worlds/place-alarm.webp)

[Apri il progetto](https://velxio.dev/example/esp32-night-alarm-3d).
ESP32, un sensore PIR, un HC-SR04, un pulsante, un cicalino, due LED.

Il pulsante arma l'allarme e dà cinque secondi per uscire. Poi l'HC-SR04 sorveglia la porta d'ingresso e il PIR il soggiorno.

- **Nella scena:** invia un ladro dalla porta o dalla finestra, oppure riporta a casa il proprietario, che ha cinque secondi per premere il pulsante.
- **Da modificare:** `EXIT_TIME` e `ENTRY_TIME`.

### Serratura con tastierino

![Un visitatore digita il codice sul tastierino accanto alla porta](../../../../assets/docs/worlds/place-door.webp)

[Apri il progetto](https://velxio.dev/example/uno-keypad-door-lock-3d).
Arduino Uno, un tastierino 4x4, un LCD 16x2 con I2C, un servo, due LED, un cicalino.

Le quattro cifre giuste estraggono il catenaccio per cinque secondi. Dopo tre codici sbagliati la serratura rifiuta per un po'.

- **Nella scena:** fai clic sui tasti sulla parete, oppure digita sulla tastiera, e spingi la porta. Uno sconosciuto prova i codici che piacciono di più alle persone.
- **Da modificare:** `CODE`, il tempo in cui il catenaccio resta aperto, e cosa fanno tre codici sbagliati. L'amico nella scena digita il vecchio codice finché non cambi anche `FRIEND_CODE` in `world/main.js`.

### Bidone intelligente

![Il coperchio del bidone si apre mentre qualcuno arriva con i rifiuti](../../../../assets/docs/worlds/place-bin.webp)

[Apri il progetto](https://velxio.dev/example/uno-smart-bin-3d).
Arduino Uno, due HC-SR04, un servo, un pulsante, un cicalino, due LED.

Un HC-SR04 sul davanti vede chi arriva e il servo solleva il coperchio. L'altro, sotto il coperchio, misura quanto è alto il livello dei rifiuti. Quando il bidone è pieno il coperchio resta chiuso.

- **Nella scena:** invia persone con i rifiuti. Quando il coperchio non si apre, li lasciano cadere a terra, finché qualcuno non svuota il bidone.
- **Da modificare:** `SOMEBODY`, la distanza che apre il coperchio, e `BIN_FULL`.

### Radar

![Il sensore spazza il campo e lo schermo disegna ciò che trova](../../../../assets/docs/worlds/place-radar.webp)

[Apri il progetto](https://velxio.dev/example/esp32-radar-3d).
ESP32, un HC-SR04 su un servo, un OLED, un LED, un cicalino.

Il servo fa girare l'HC-SR04 da un lato all'altro e l'OLED disegna ciò che trova. A meno di un metro, il LED e il cicalino danno l'allarme.

- **Nella scena:** trascina la scatola, l'anatra e l'aereo sul campo, oppure lascia che un gatto si avvicini di soppiatto al pesce. Il radar conosce solo ciò che il suo raggio attraversa.
- **Da modificare:** `TOO_NEAR`, la dimensione dei passi (`STEP`) e quanto tempo ha il servo per ciascuno (`SETTLE`).

## Acqua e piante

### Serra

![La serra con le sue piante, la pompa, il serbatoio dell'acqua e lo schermo](../../../../assets/docs/worlds/place-farm.webp)

[Apri il progetto](https://velxio.dev/example/esp32-smart-farm-3d).
ESP32, un sensore di umidità del terreno, un DHT22, una pompa dietro un transistor, un servo, un OLED, un LED.

La pompa innaffia l'aiuola quando il terreno è asciutto, e il servo apre il tetto quando l'aria è calda.

- **Nella scena:** sposta il sole in un mezzogiorno caldo, lascia piovere attraverso il tetto aperto, oppure innaffia a mano. Le piante senza acqua si afflosciano e si seccano, e un'aiuola allagata le fa annegare.
- **Da modificare:** `START_WATER` e `STOP_WATER`. Avvicinali e osserva quanto spesso parte la pompa.

### Serbatoio dell'acqua

![Il serbatoio dell'acqua sulla sua torre, la pompa al pozzo e il pannello con tre lampade](../../../../assets/docs/worlds/place-tank.webp)

[Apri il progetto](https://velxio.dev/example/esp32-water-tank-3d).
ESP32, un HC-SR04, una pompa dietro un transistor, tre LED, un pulsante, un cicalino.

L'HC-SR04 punta verso il basso sull'acqua e il programma riempie il serbatoio tra due limiti. Quando la pompa gira e l'acqua non sale, si ferma, fa suonare il cicalino e aspetta il pulsante.

- **Nella scena:** apri il rubinetto in giardino, oppure prosciuga il pozzo.
- **Da modificare:** `START_FILL` e `STOP_FILL`, e quanto tempo ha la pompa per far salire l'acqua (`MUST_RISE_IN`).

## Come si scrive un luogo

Il World di ogni progetto è una cartella. `world.html` è breve, e il resto è in `world/`, un piccolo file per ogni cosa:

| File | Cosa contiene |
| --- | --- |
| `sketch.ino` | Il firmware. Non sa nulla della scena |
| `world.html` | La pagina: poche righe che caricano `world/main.js` |
| `world/main.js` | I nomi dei componenti, la scena, i suoi pulsanti e ciò che accade a ogni passo |
| `world/circuit.js` | I componenti del circuito, con i loro nomi nell'area di lavoro |
| `world/stage.js` | La telecamera, la luce e il terreno |
| `world/panel.js` | I pulsanti e i numeri sopra la scena |
| Gli altri | Una cosa ciascuno: `barrier.js`, `car.js`, `lamp.js`, `water.js`, `person.js` |

In cima a `main.js` ci sono i nomi dei componenti, gli stessi presenti nell'area di lavoro:

```js
const SONAR_GATE = 'sonarGate';
const SERVO = 'barrier';
const LED_FREE = 'ledFree', LED_FULL = 'ledFull';
```

Se porti la scena su un circuito tuo, dove i componenti hanno altri nomi, cambiali lì. Quando manca un componente, il pannello della scena dice quale.

Come un World comunica con il circuito è spiegato in
[Scrivi il tuo World](/docs/it/worlds/write-your-own/).

## Chiedi a Velxio AI di crearne uno

In [**Auto** (Automatico)](/docs/it/ai/agent-mode/), di' cosa ti serve, per esempio *un parcheggio con una sbarra e un Arduino Uno*. Velxio AI parte dal progetto completato: porta il circuito e il suo programma, e ti dice che c'è un World per quel progetto.

Il World arriva quando lo vuoi. Di' *in 3D* nella tua richiesta, oppure *aggiungi il World 3D* in seguito, e la scena viene aggiunta al circuito nella tua area di lavoro, che resta com'è.

Puoi chiedere anche modifiche alla scena: di' cosa vuoi vedere e modifica l'unico file che la contiene.
