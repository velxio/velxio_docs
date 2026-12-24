---
title: Progetti quotidiani
description: Progetti completi con un circuito, il relativo firmware e un prototipo 3D che il circuito comanda. Aprine uno, premi Run e trasformalo nel tuo.
sidebar:
  order: 1.5
---

Questi sono i progetti che le persone realizzano più spesso, ognuno completo: il circuito, il firmware e un [World](/docs/it/worlds/overview/) con il prototipo su un tavolo. La scheda, la breadboard, i sensori e i fili al suo interno sono quelli del circuito, a grandezza reale. Il sensore a ultrasuoni misura l'auto che aspetta alla sbarra, e la sbarra si alza perché il servo è ruotato. Taglia un filo nell'area di lavoro e smette di funzionare anche sul tavolo.

Apri uno, premi **Run** (Esegui) e usa i pulsanti della scena. **Electronics** (Elettronica) ti porta vicino alla scheda. Salva il progetto e diventa tuo, da modificare come vuoi.

## Strade e auto

### Parcheggio con sbarra

![Un'auto rossa aspetta alla sbarra del parcheggio, accanto all'Arduino, alla breadboard e all'LCD](../../../../assets/docs/worlds/place-parking.webp)

[Apri il progetto](https://velxio.dev/example/uno-smart-parking-3d).
Arduino Uno, quattro HC-SR04, un servo, un LCD 16x2 con I2C, due LED.

Un HC-SR04 vede l'auto all'ingresso, tre sorvegliano i posti. La sbarra si alza solo quando c'è un posto libero, e aspetta che l'auto sia passata prima di abbassarsi. L'LCD indica quanti posti sono rimasti.

- **Nella scena:** invia auto, fai uscire un'auto parcheggiata facendo clic su di essa, oppure avvia
  un'ora di punta. **Sensors** (Sensori) mostra o nasconde ciò che vede ciascun HC-SR04.
- **Da modificare:** la distanza alla quale un'auto conta come in attesa (`CAR_WAITING`) e come parcheggiata (`SPACE_TAKEN`).

### Semaforo con pulsante per l'attraversamento

![Due semafori a un attraversamento pedonale, un'auto modello blu aspetta e due figure attraversano, accanto all'Arduino](../../../../assets/docs/worlds/place-crossing.webp)

[Apri il progetto](https://velxio.dev/example/uno-traffic-light-crossing-3d).
Arduino Uno, cinque LED, un pulsante, un HC-SR04.

Le auto hanno il verde finché qualcuno non preme il pulsante. Poi il programma aspetta un momento senza auto vicine, non più di dodici secondi, ferma le auto e lascia attraversare le persone.

- **Nella scena:** invia persone e auto, premi tu stesso il pulsante, oppure manda qualcuno di fretta che non guarda il semaforo.
- **Da modificare:** `CAR_NEAR`, quanto deve essere vicina un'auto per contare, e `LONGEST_WAIT`, il tempo massimo che le persone aspettano dopo aver premuto il pulsante.

### Sensore di parcheggio in garage

![Un'auto modello blu fa retromarcia in un garage di compensato con il sensore di distanza e tre LED sulla parete di fondo](../../../../assets/docs/worlds/place-garage.webp)

[Apri il progetto](https://velxio.dev/example/uno-garage-parking-sensor-3d).
Arduino Uno, un HC-SR04, tre LED, un cicalino.

Il HC-SR04 sulla parete di fondo misura quanto è lontana l'auto. La luce passa dal verde al giallo al rosso, e il cicalino emette bip più frequenti man mano che l'auto si avvicina.

- **Nella scena:** fai entrare l'auto con i tasti freccia, con i due pedali o trascinandola, e fermala sulla linea. **Follow the light** (Segui la luce) guida al posto tuo.
- **Da modificare:** `SLOW_DOWN` e `STOP`, le distanze della luce gialla e di quella rossa, e `BEEP_FAST` e `BEEP_SLOW`, la frequenza con cui il cicalino emette bip.

### Lampioni

![Case di cartone al crepuscolo con tre lampioni, quello centrale acceso sopra una figura sul marciapiede, accanto all'Arduino](../../../../assets/docs/worlds/place-lamps.webp)

[Apri il progetto](https://velxio.dev/example/uno-street-lamps-3d).
Arduino Uno, tre LED, un sensore di luce, un sensore PIR.

Di giorno i tre lampioni sono spenti. Quando fa buio si accende quello centrale, e tutti e tre si accendono per alcuni secondi quando qualcuno passa.

- **Nella scena:** sposta il sole da mezzogiorno alla notte e manda qualcuno a fare una passeggiata. Senza un lampione inciampa nella scatola sul marciapiede. Un contatore confronta l'energia con quella di lampioni che non si spengono mai.
- **Da modificare:** `DARK` e `BRIGHT`, i due limiti della luce, e `STAY_ON`, per quanto tempo i lampioni restano accesi dopo l'ultimo movimento.

## Casa

### Stanza intelligente

![Un modello di soggiorno con una lampada accesa, la tapparella sul relativo servo e la ventola nella parete, accanto all'ESP32 e al suo OLED](../../../../assets/docs/worlds/place-room.webp)

[Apri il progetto](https://velxio.dev/example/esp32-smart-room-3d).
ESP32, un sensore PIR, un sensore di luce, un DHT22, due LED, un servo, una ventola dietro un transistor, un OLED.

Le lampade si accendono solo quando è buio e c'è qualcuno, e la ventola gira solo quando fa caldo e c'è qualcuno. La tapparella si abbassa quando il sole è forte, anche in una stanza vuota. Un contatore confronta l'energia con quella di una stanza dove tutto resta acceso.

- **Nella scena:** fai entrare e uscire qualcuno, sposta il sole, accendi il riscaldatore, oppure lascia dormire la persona: un PIR vede il movimento, non le persone.
- **Da modificare:** `EMPTY_AFTER`, il tempo senza movimento prima che le lampade si spengano, e `DARK` e `NOT_DARK`, i due limiti della luce per le lampade.

### Ventola con termostato

![Una scatola trasparente con due lampadine, un termometro e una ventola, accanto all'Arduino, una manopola e un LCD](../../../../assets/docs/worlds/place-fan.webp)

[Apri il progetto](https://velxio.dev/example/uno-temperature-fan-3d).
Arduino Uno, un DHT22, un potenziometro, una ventola dietro un MOSFET, un LCD 16x2 con I2C, un LED.

Due lampadine riscaldano l'aria di una scatola trasparente, e la manopola imposta la temperatura desiderata al suo interno. Più calda è la scatola, più velocemente la ventola soffia fuori l'aria, e vicino all'obiettivo si ferma.

- **Nella scena:** gira la manopola con il mouse, accendi o spegni ciascuna lampadina, oppure cambia quanto è caldo fuori. Una ventola non produce freddo: in una giornata calda porta dentro il calore.
- **Da modificare:** `START` e `FULL`, quanti gradi in eccesso avviano la ventola e la portano alla velocità massima.

### Allarme gas e incendio

![Una bombola di gas, un tubo di rame con una valvola girata da un servo, un bruciatore e una ventola di aspirazione, accanto all'Arduino](../../../../assets/docs/worlds/place-kitchen.webp)

[Apri il progetto](https://velxio.dev/example/uno-gas-fire-kitchen-3d).
Arduino Uno, un sensore di gas, un sensore di fiamma, un servo, una ventola dietro un MOSFET, un cicalino, due LED.

Quando c'è gas il servo chiude la valvola, la ventola ripulisce l'aria e il cicalino suona. Il gas torna solo quando l'aria è rimasta pulita per un po'.

- **Nella scena:** fai uscire gas senza fiamma, accendi il fornello, oppure dai fuoco a uno straccio, e confronta ciò che leggono i due sensori.
- **Da modificare:** `GAS_ALARM` e `FIRE_ALARM`, e osserva cosa succede quando sono troppo vicini al valore normale.

È una lezione sui sensori. Il gas reale richiede un rilevatore certificato.

### Serratura con tastiera

![Una scatola di legno con un orologio da taschino dietro la finestrella, un servo tiene il catenaccio della porta, accanto alla tastiera e all'LCD](../../../../assets/docs/worlds/place-door.webp)

[Apri il progetto](https://velxio.dev/example/uno-keypad-door-lock-3d).
Arduino Uno, una tastiera 4x4, un LCD 16x2 con I2C, un servo, due LED, un cicalino.

Le quattro cifre corrette fanno arretrare il catenaccio della scatola per cinque secondi. Dopo tre codici sbagliati la serratura rifiuta per un po'.

- **Nella scena:** fai clic sui tasti e spingi la porta. Il codice è sul bigliettino giallo. Uno sconosciuto prova i codici che le persone scelgono più spesso.
- **Da modificare:** `CODE`, `OPEN_TIME`, per quanto tempo il catenaccio resta arretrato, e `MOST_WRONG`, quanti codici sbagliati servono perché la serratura rifiuti.

### Allarme notturno

![Un modellino di casa sezionato, una figura alla porta davanti all'HC-SR04 e un LED rosso acceso sopra di essa, accanto all'ESP32](../../../../assets/docs/worlds/place-alarm.webp)

[Apri il progetto](https://velxio.dev/example/esp32-night-alarm-3d).
ESP32, un sensore PIR, un HC-SR04, un pulsante, due LED, un cicalino.

Il pulsante attiva l'allarme e lascia cinque secondi per uscire. Poi l'HC-SR04 sorveglia la porta d'ingresso e il sensore PIR il soggiorno. Chi entra dalla porta ha cinque secondi per premere il pulsante, perché potrebbe essere il proprietario. Chi si muove nel soggiorno è entrato in un altro modo, e la sirena suona immediatamente.

- **Nella scena:** manda un ladro dalla porta o dalla finestra, e porta a casa il proprietario. Premi il pulsante mentre il proprietario è fuori, manda un ladro e guarda il diamante scomparire.
- **Da modificare:** `EXIT_TIME` e `ENTRY_TIME`, il tempo per uscire e per premere il pulsante, e `IN_THE_DOOR`, quanto deve essere vicino qualcuno per contare.

### Cestino intelligente

![Un cestino per la carta con il coperchio aperto sollevato da un servo, una pallina di carta cade al suo interno](../../../../assets/docs/worlds/place-bin.webp)

[Apri il progetto](https://velxio.dev/example/uno-smart-bin-3d).
Arduino Uno, due HC-SR04, un servo, un pulsante, un cicalino, due LED.

Un HC-SR04 sul davanti vede chi arriva e il servo solleva il coperchio. L'altro, sotto il coperchio, misura quanto è alta la carta. Quando il cestino è pieno il coperchio resta chiuso.

- **Nella scena:** getta la carta con i pulsanti, oppure trascina tu stesso una pallina sopra il cestino. Quando il coperchio non si apre, la pallina resta sul tavolo, finché non svuoti il cestino.
- **Da modificare:** `SOMEBODY`, la distanza che apre il coperchio, e `BIN_FULL`.

### Radar

![Un sensore di distanza gira su un servo sopra una scala stampata sul tavolo, con una tazza, una lattina e una scatola intorno](../../../../assets/docs/worlds/place-radar.webp)

[Apri il progetto](https://velxio.dev/example/esp32-radar-3d).
ESP32, un HC-SR04 su un servo, un OLED, un LED, un cicalino.

Il servo fa girare l'HC-SR04 da un lato all'altro e l'OLED disegna ciò che rileva. A meno di 7 cm, il LED e il cicalino danno l'allarme.

- **Nella scena:** trascina la tazza, la scatola e la lattina sopra il foglio e confronta la sua scala con lo schermo, oppure lascia che le auto giocattolo si avvicinino di soppiatto al radar. Conosce solo ciò su cui passa il suo fascio.
- **Da modificare:** `TOO_NEAR`, la dimensione dei passi (`STEP`) e quanto tempo ha il servo per ciascuno (`SETTLE`).

## Acqua e piante

### Serra

![Una serra modello con piante di pomodoro, il tetto sollevato da un servo, una pompa in un barattolo d'acqua e l'ESP32](../../../../assets/docs/worlds/place-farm.webp)

[Apri il progetto](https://velxio.dev/example/esp32-smart-farm-3d).
ESP32, un sensore di umidità del terreno, un DHT22, una pompa dietro un transistor, un servo, un OLED, un LED.

La pompa annaffia l'aiuola quando il terreno è asciutto, e il servo apre il tetto quando l'aria è calda.

- **Nella scena:** sposta il sole a un mezzogiorno torrido, lascia che piova attraverso il tetto aperto, oppure annaffia a mano. Le piante senza acqua si afflosciano e si seccano, e un'aiuola allagata le fa affogare.
- **Da modificare:** `START_WATER` e `STOP_WATER`. Avvicinali e osserva quanto spesso parte la pompa.

### Serbatoio d'acqua

![Un serbatoio trasparente sopra una scatola di legno, un tubo flessibile dalla pompa nel pozzo e tre LED che indicano pieno, buono e basso](../../../../assets/docs/worlds/place-tank.webp)

[Apri il progetto](https://velxio.dev/example/esp32-water-tank-3d).
ESP32, un HC-SR04, una pompa dietro un transistor, tre LED, un pulsante, un cicalino.

L'HC-SR04 guarda dall'alto l'acqua e il programma riempie il serbatoio tra due limiti. Quando la pompa gira e l'acqua non sale, si ferma, fa suonare il cicalino e aspetta che si prema il pulsante.

- **Nella scena:** apri il rubinetto, oppure prosciuga il pozzo.
- **Da modificare:** `START_FILL` e `STOP_FILL`, e quanto tempo ha la pompa per far salire l'acqua (`MUST_RISE_IN`).

## Come si scrive un prototipo

Il World di ciascun progetto è una cartella. `world.html` è breve, e il resto si trova in `world/`, un piccolo file per ogni cosa:

| File | Cosa contiene |
| --- | --- |
| `sketch.ino` | Il firmware. Non sa nulla della scena |
| `world.html` | La pagina: poche righe che caricano `world/main.js` |
| `world/main.js` | I nomi dei componenti, dove si trova ciascuno, i pulsanti e cosa succede in ogni passo |
| `world/circuit.js` | Cosa dice e sente il circuito, in base ai nomi dei componenti nell'area di lavoro |
| `world/bench.js` | Dispone sul tavolo la scheda, la breadboard, i componenti e i fili del circuito |
| `world/parts.js` | I modelli dei componenti reali, per nome |
| `world/print.js` | Il foglio sotto tutto il resto, con i nomi stampati sopra |
| `world/stage.js`, `world/panel.js` | La telecamera e la luce; i pulsanti e i numeri sopra la scena |
| Gli altri | Una cosa ciascuno: `sonar.js` mostra cosa vede un HC-SR04, `tank.js` è il serbatoio, `car.js` l'auto |

Non posizioni i fili a mano. `main.js` indica dove si trovano la scheda, la breadboard e i sensori, e `bench.js` legge il circuito dalla tua area di lavoro e li collega. Cambia il circuito e il tavolo segue. Questo è tratto dal parcheggio:

```js
const bench = await createBench(stage, {
  y: 6,                                     // the top of the table
  places: {
    board: { x: -203, z: -10 },
    breadboard: { x: -106, z: -10 },
    lcd: { x: -160, z: -92 },
    sonarGate: { x: 34, z: 40, turn: -62 },
  },
});
```

`lcd` e `sonarGate` sono i nomi dei componenti nell'area di lavoro. Tutto è in millimetri dal centro del tavolo: `x` verso destra, `z` verso di te, `y` verso l'alto. `turn` è in gradi. Un componente senza un posto proprio va sulla breadboard se può essere inserito, altrimenti accanto.

Se adatti la scena a un tuo circuito, dove i componenti hanno altri nomi, cambiali in cima a `main.js`. Quando manca un componente, il pannello della scena indica quale.

Come un World comunica con il circuito è spiegato in
[Scrivi il tuo World](/docs/it/worlds/write-your-own/).

## Chiedi a Velxio AI di crearne uno

In [**Auto**](/docs/it/ai/agent-mode/) (Automatico), di' cosa ti serve, per esempio *un parcheggio con una sbarra e un Arduino Uno*. Velxio AI parte dal progetto finito: porta il circuito e il suo programma, e ti dice che c'è un World per quel progetto.

Il World arriva quando lo desideri. Scrivi *in 3D* nella richiesta, oppure *aggiungi il World 3D* più tardi, e la scena viene aggiunta al circuito nella tua area di lavoro, che resta così com'è.

Puoi chiedere modifiche anche nella scena: di' cosa vuoi vedere, e modifica l'unico file che la implementa.
