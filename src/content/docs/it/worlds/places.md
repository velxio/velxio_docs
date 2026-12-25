---
title: Progetti di tutti i giorni
description: Progetti completi con un circuito, il suo firmware e un prototipo 3D che il circuito comanda. Aprine uno, premi Run e trasformalo in un tuo progetto.
sidebar:
  order: 1.5
---

Questi sono i progetti che le persone realizzano più spesso, ognuno completo: il circuito, il firmware e un [World](/docs/it/worlds/overview/) con il prototipo su un tavolo. La scheda, la breadboard, i sensori e i fili al suo interno sono quelli del circuito, alle loro dimensioni reali. Il sensore a ultrasuoni misura l'auto che attende alla barriera, e la barriera si alza perché il servo ha girato. Togli un filo dal canvas e il tavolo fa ciò che farebbe uno reale: un servo senza i suoi 5 V resta fermo, e un sensore senza la sua GND non misura nulla.

Aprine uno, premi **Run** (Avvia) e usa i pulsanti della scena. **Electronics** (Elettronica) ti porta vicino alla scheda. Salva il progetto e diventa tuo, da modificare come vuoi.

## Strade e auto

### Parcheggio con barriera

![Un'auto rossa attende alla barriera del parcheggio, accanto all'Arduino, alla breadboard e all'LCD](../../../../assets/docs/worlds/place-parking.webp)

[Apri il progetto](https://velxio.dev/example/uno-smart-parking-3d).
Arduino Uno, quattro HC-SR04, un servo, un LCD 16x2 con I2C, due LED.

Un HC-SR04 vede l'auto all'ingresso, tre controllano gli spazi. La barriera si alza solo quando c'è un posto libero e aspetta che l'auto sia passata prima di abbassarsi. L'LCD indica quanti posti sono rimasti.

- **Nella scena:** invia auto, fai uscire un'auto parcheggiata cliccandola, oppure avvia un'ora di punta. **Sensors** (Sensori) mostra o nasconde quello che vede ciascun HC-SR04.
- **Da cambiare:** la distanza alla quale un'auto conta come in attesa (`CAR_WAITING`) e come parcheggiata (`SPACE_TAKEN`).

### Semaforo con pulsante per l'attraversamento

![Due semafori a un attraversamento pedonale, un'auto modello blu attende e due figure attraversano, accanto all'Arduino](../../../../assets/docs/worlds/place-crossing.webp)

[Apri il progetto](https://velxio.dev/example/uno-traffic-light-crossing-3d).
Arduino Uno, cinque LED, un pulsante, un HC-SR04.

Le auto hanno il verde finché qualcuno non preme il pulsante. Allora il programma aspetta un momento senza auto vicine, mai più di dodici secondi, ferma le auto e lascia attraversare le persone.

- **Nella scena:** invia persone e auto, premi tu stesso il pulsante, oppure invia qualcuno di fretta che non guarda il semaforo.
- **Da cambiare:** `CAR_NEAR`, quanto vicina deve essere un'auto per contare, e `LONGEST_WAIT`, il tempo massimo che le persone aspettano dopo aver premuto il pulsante.

### Sensore di parcheggio del garage

![Un'auto modello blu entra in retromarcia in un garage di compensato con il sensore di distanza e tre LED sulla parete di fondo](../../../../assets/docs/worlds/place-garage.webp)

[Apri il progetto](https://velxio.dev/example/uno-garage-parking-sensor-3d).
Arduino Uno, un HC-SR04, tre LED, un cicalino.

Il HC-SR04 sulla parete di fondo misura quanto è lontana l'auto. La luce passa dal verde al giallo al rosso, e il cicalino emette bip sempre più veloci man mano che l'auto si avvicina.

- **Nella scena:** guida l'auto dentro con i tasti delle frecce, con i due pedali o trascinandola, e fermati sulla linea. **Follow the light** (Segui la luce) guida al posto tuo.
- **Da cambiare:** `SLOW_DOWN` e `STOP`, le distanze della luce gialla e di quella rossa, e `BEEP_FAST` e `BEEP_SLOW`, quanto spesso suona il cicalino.

### Lampioni stradali

![Case di cartoncino al crepuscolo con tre lampioni, quello centrale acceso sopra una figura sul marciapiede, accanto all'Arduino](../../../../assets/docs/worlds/place-lamps.webp)

[Apri il progetto](https://velxio.dev/example/uno-street-lamps-3d).
Arduino Uno, tre LED, un sensore di luce, un sensore PIR.

Di giorno i tre lampioni sono spenti. Quando fa buio si accende quello centrale, e tutti e tre si accendono per qualche secondo quando qualcuno passa.

- **Nella scena:** si apre di sera. Manda qualcuno a fare una passeggiata e tutti e tre i lampioni si accendono per lui. Sposta il sole a mezzogiorno e i lampioni restano spenti, chiunque passi. Togli il filo del pin 9 e, di notte, le persone inciampano nella scatola sul marciapiede. Un contatore confronta l'energia con quella di lampioni che non si spengono mai.
- **Da cambiare:** `DARK`, da quale valore in poi è notte (si torna al giorno 150 unità sotto), e `STAY_ON`, quanto tempo i lampioni restano accesi dopo l'ultimo movimento.

## Casa

### Stanza intelligente

![Un modello di soggiorno con una lampada accesa, la tapparella sul suo servo e la ventola nel muro, accanto all'ESP32 e al suo OLED](../../../../assets/docs/worlds/place-room.webp)

[Apri il progetto](https://velxio.dev/example/esp32-smart-room-3d).
ESP32, un sensore PIR, un sensore di luce, un DHT22, due LED, un servo, una ventola dietro un transistor, un OLED.

Le lampade si accendono solo quando è buio e c'è qualcuno, e la ventola gira solo quando fa caldo e c'è qualcuno: porta fuori l'aria calda. La tapparella si chiude quando il sole è forte, anche in una stanza vuota. Il pannello confronta l'energia delle lampade e della ventola con una stanza in cui restano accese.

- **Nella scena:** fai entrare e uscire qualcuno, sposta il sole, accendi il riscaldamento o lascia dormire la persona: un PIR vede il movimento, non le persone.
- **Da cambiare:** `EMPTY_AFTER`, il tempo senza movimento prima che le lampade si spengano, e `DARK`, da quale valore in poi servono le lampade (`NOT_DARK`, dove non servono più, lo segue).

### Ventola con termostato

![Una scatola trasparente con due lampadine, un termometro e una ventola, accanto all'Arduino, a una manopola e a un LCD](../../../../assets/docs/worlds/place-fan.webp)

[Apri il progetto](https://velxio.dev/example/uno-temperature-fan-3d).
Arduino Uno, un DHT22, un potenziometro, una ventola dietro un MOSFET, un LCD 16x2 con I2C, un LED.

Due lampadine riscaldano l'aria di una scatola trasparente, e la manopola imposta la temperatura desiderata al suo interno. Più calda è la scatola, più velocemente la ventola spinge fuori l'aria, e vicino all'obiettivo si ferma.

- **Nella scena:** gira la manopola con il mouse, accendi o spegni ciascuna lampadina, oppure cambia quanto caldo fa fuori. Una ventola non produce freddo: in una giornata calda porta dentro il calore.
- **Da cambiare:** `START` e `FULL`, quanti gradi di troppo caldo avviano la ventola e la portano alla massima velocità.

### Allarme gas e incendio

![Una bombola del gas, un tubo di rame con una valvola azionata da un servo, un bruciatore e una ventola aspirante, accanto all'Arduino](../../../../assets/docs/worlds/place-kitchen.webp)

[Apri il progetto](https://velxio.dev/example/uno-gas-fire-kitchen-3d).
Arduino Uno, un sensore di gas, un sensore di fiamma, un servo, una ventola dietro un MOSFET, un cicalino, due LED.

Quando c'è gas il servo chiude la valvola, la ventola ripulisce l'aria e il cicalino suona. Il gas torna solo quando l'aria è stata pulita per un po'.

- **Nella scena:** lascia uscire gas senza fiamma, accendi il fornello o dai fuoco a uno straccio, e confronta ciò che leggono i due sensori.
- **Da cambiare:** `GAS_ALARM` e `FIRE_ALARM`, e osserva cosa succede quando sono troppo vicini al valore normale.

È una lezione sui sensori. Per il gas reale serve un rilevatore certificato.

### Serratura con tastiera

![Una scatola di legno con un orologio da taschino dietro la finestrella, con un servo che trattiene il catenaccio della porta, accanto alla tastiera e all'LCD](../../../../assets/docs/worlds/place-door.webp)

[Apri il progetto](https://velxio.dev/example/uno-keypad-door-lock-3d).
Arduino Uno, una tastiera 4x4, un LCD 16x2 con I2C, un servo, due LED, un cicalino.

Le quattro cifre giuste fanno arretrare il catenaccio della scatola per cinque secondi. Dopo tre codici sbagliati la serratura rifiuta per un po'.

- **Nella scena:** fai clic sui tasti e spingi la porta. Il codice è sul foglietto giallo. Uno sconosciuto prova i codici che piacciono di più alle persone.
- **Da cambiare:** `CODE`, nello sketch e in `world/main.js`, `OPEN_TIME`, quanto tempo il catenaccio resta arretrato, e `MOST_WRONG`, quanti codici sbagliati servono prima che la serratura rifiuti.

### Allarme notturno

![Un modello di casa aperto in sezione, una figura alla porta davanti all'HC-SR04 e un LED rosso acceso sopra la porta, accanto all'ESP32](../../../../assets/docs/worlds/place-alarm.webp)

[Apri il progetto](https://velxio.dev/example/esp32-night-alarm-3d).
ESP32, un sensore PIR, un HC-SR04, un pulsante, due LED, un cicalino.

Il pulsante attiva l'allarme e lascia cinque secondi per uscire. Poi l'HC-SR04 sorveglia la porta d'ingresso e il sensore PIR il soggiorno. Chi entra dalla porta ha cinque secondi per premere il pulsante, perché potrebbe essere il proprietario. Chi si muove in soggiorno è entrato in un altro modo, e la sirena suona subito.

- **Nella scena:** manda un ladro dalla porta o dalla finestra e fai tornare il proprietario a casa. Premi il pulsante mentre il proprietario è fuori, manda un ladro e vedi sparire il diamante.
- **Da cambiare:** `EXIT_TIME` e `ENTRY_TIME`, il tempo per uscire e per premere il pulsante, e `IN_THE_DOOR`, quanto vicino deve essere qualcuno per contare.

### Cestino intelligente

![Un cestino per la carta con il coperchio aperto sollevato da un servo, una palla di carta cade dentro](../../../../assets/docs/worlds/place-bin.webp)

[Apri il progetto](https://velxio.dev/example/uno-smart-bin-3d).
Arduino Uno, due HC-SR04, un servo, un pulsante, un cicalino, due LED.

Un HC-SR04 sul davanti vede chi arriva e il servo solleva il coperchio. L'altro, sotto il coperchio, misura a che altezza arriva la carta. Quando il cestino è pieno il coperchio resta chiuso.

- **Nella scena:** getta carta con i pulsanti, oppure trascina tu stesso una palla sopra il cestino. Quando il coperchio non si apre, resta sul tavolo finché non svuoti il cestino.
- **Da cambiare:** `SOMEBODY`, la distanza che apre il coperchio, e `BIN_FULL`.

### Radar

![Un sensore di distanza ruota su un servo sopra una scala stampata sul tavolo, con una tazza, una lattina e una scatola intorno](../../../../assets/docs/worlds/place-radar.webp)

[Apri il progetto](https://velxio.dev/example/esp32-radar-3d).
ESP32, un HC-SR04 su un servo, un OLED, un LED, un cicalino.

Il servo fa ruotare l'HC-SR04 da un lato all'altro e l'OLED disegna ciò che rileva. A meno di 7 cm, il LED e il cicalino danno l'allarme.

- **Nella scena:** trascina la tazza, la scatola e la lattina sopra il foglio e confronta la sua scala con lo schermo, oppure lascia che le auto giocattolo si avvicinino di soppiatto al radar. Sa solo quello che il suo fascio intercetta.
- **Da cambiare:** `TOO_NEAR`, la dimensione dei passi (`STEP`) e quanto tempo ha il servo per ciascuno (`SETTLE`).

## Acqua e piante

### Serra

![Una serra modello con piante di pomodoro, il tetto sollevato da un servo, una pompa in un barattolo d'acqua e l'ESP32](../../../../assets/docs/worlds/place-farm.webp)

[Apri il progetto](https://velxio.dev/example/esp32-smart-farm-3d).
ESP32, un sensore di umidità del terreno, un DHT22, una pompa dietro un transistor, un servo, un OLED, un LED.

La pompa innaffia l'aiuola quando il terreno è asciutto, e il servo apre il tetto quando l'aria è calda.

- **Nella scena:** sposta il sole a un mezzogiorno caldo, lascia che piova attraverso il tetto aperto o innaffia a mano. Le piante senza acqua si afflosciano e si seccano, un'aiuola allagata le soffoca e nessun pomodoro matura in una serra troppo calda.
- **Da cambiare:** `START_WATER` e `STOP_WATER`. Avvicinali e osserva quanto spesso parte la pompa. Poi scollega il filo giallo del sensore del terreno: il programma scopre che la terra non si bagna di più e ferma la pompa da solo.

### Serbatoio d'acqua

![Un serbatoio trasparente sopra una cassa di legno, un tubo flessibile dalla pompa nel pozzo e tre LED che indicano pieno, buono e basso](../../../../assets/docs/worlds/place-tank.webp)

[Apri il progetto](https://velxio.dev/example/esp32-water-tank-3d).
ESP32, un HC-SR04, una pompa dietro un transistor, tre LED, un pulsante, un cicalino.

L'HC-SR04 guarda dall'alto l'acqua e il programma riempie il serbatoio tra due limiti. Quando la pompa gira e l'acqua non sale, si ferma, fa suonare il cicalino e aspetta il pulsante.

- **Nella scena:** apri il rubinetto, oppure prosciuga il pozzo e guarda l'allarme aspettare il pulsante.
- **Da cambiare:** `START_FILL` e `STOP_FILL`, e quanto tempo ha la pompa per far salire l'acqua (`MUST_RISE_IN`).

## Come si scrive un prototipo

`world.html` è breve: carica la scena. I file della scena si trovano nella cartella `world/`, un piccolo file per ogni cosa. Ciò che tutti questi progetti condividono, cioè la scheda, i componenti, i fili, la telecamera e il pannello, sta in una libreria, e la scena la richiama con il suo nome: `velxio/bench`. Non è un file del progetto, quindi non c'è nulla al suo interno che tu debba conservare.

| File | Cosa contiene |
| --- | --- |
| `sketch.ino` | Il firmware. Non sa nulla della scena |
| `world/main.js` | Quello da leggere per primo: i nomi dei componenti, dove si trova ciascuno, i pulsanti e cosa succede in ogni passo |
| Gli altri in `world/` | Le cose di questa scena, una in ogni file: `tank.js` è il serbatoio, `car.js` l'auto |

Non posizioni i fili a mano. `main.js` indica dove si trovano la scheda, la breadboard e i sensori, e `createBench` legge il circuito dal tuo canvas e li collega. Cambia il circuito e il tavolo segue. Questo viene dal parcheggio:

```js
import { createBench } from 'velxio/bench';

const bench = await createBench(stage, {
  y: 6,                                     // the top of the table
  places: {
    board: { x: -203, z: -10 },
    breadboard: { x: -106, z: -10 },
    lcd: { x: -160, z: -92, turn: -30 },
    sonar1: { x: 92, z: -96 },
  },
});
```

`lcd` e `sonar1` sono i nomi dei componenti sul canvas. Tutto è in millimetri dal centro del tavolo: `x` verso destra, `z` verso di te, `y` verso l'alto. `turn` è in gradi. Un componente senza una posizione propria va sulla breadboard se può essere inserito, altrimenti le sta accanto.

Se porti la scena su un circuito tuo, in cui i componenti hanno altri nomi, cambiali in cima a `main.js`. Quando manca un componente, il pannello della scena indica quale. Anche le scritte sul tavolo sono in `main.js`, con i pin del progetto, come in `small: 'servo, pin 9'`: scrivi le tue lì.

Per scrivere una scena tua nello stesso modo, vedi [Crea una scena con velxio/bench](/docs/it/worlds/bench/). Un progetto salvato in precedenza può avere una copia della libreria in `world/bench/`: funziona come prima e puoi lasciarla così com'è.

## Chiedi a Velxio AI di crearne uno

Nella modalità [**Auto**](/docs/it/ai/agent-mode/), di' ciò di cui hai bisogno, per esempio *un parcheggio con una barriera e un Arduino Uno*. Velxio AI parte dal progetto finito: porta il circuito e il suo programma e ti dice che c'è un World anche per questo.

Il World arriva quando lo vuoi. Di' *in 3D* nella tua richiesta, oppure *aggiungi il World 3D* più tardi, e la scena viene aggiunta al circuito sul tuo canvas, che resta com'è.

Puoi chiedere modifiche anche alla scena: di' cosa vuoi vedere e verrà modificato l'unico file che contiene quella cosa.

Per qualcosa che non è in questa pagina:

- **Indica il progetto che assomiglia di più al tuo** e di' *in 3D*: *come il parcheggio in 3D, ma la barriera si apre con un pulsante*. Parte da lì e scrive solo ciò che è diverso.
- **Quando nulla gli assomiglia, inizia dal tuo circuito**: *metti questo circuito su un tavolo in 3D*. La scheda, i componenti e i fili sono lì subito, e ogni sensore ha un cursore.
- **Poi chiedi una cosa alla volta**: *appendi una barriera al servo*, *fai arrivare un'auto che il sensore veda*. Premi **Run** dopo ciascuna e di' cosa non va prima di chiedere la successiva.

Claude Code e Codex possono fare lo stesso dal tuo terminale: vedi [World 3D dal tuo agente](/docs/it/ai/connect-external-agent/#3d-worlds).
