---
title: Progetti quotidiani
description: Progetti completi con un circuito, il relativo firmware e un prototipo 3D che il circuito aziona. Aprine uno, premi Run e trasformalo nel tuo.
sidebar:
  order: 1.5
---

Questi sono i progetti che le persone realizzano più spesso, tutti completi: il circuito, il firmware e un [World](/docs/it/worlds/overview/) con il prototipo su un tavolo. La scheda, la breadboard, i sensori e i fili che contiene sono quelli del circuito, a grandezza reale. Il sensore a ultrasuoni misura l'auto che aspetta alla sbarra, e la sbarra si alza perché il servo ha girato. Togli un filo dall'area di lavoro e il tavolo fa quello che farebbe uno reale: un servo senza i suoi 5 V resta fermo, e un sensore senza il suo GND non misura nulla.

Aprine uno, premi **Run** (Esegui) e usa i pulsanti della scena. **Electronics** (Elettronica) ti porta vicino alla scheda. Salva il progetto e diventa tuo, da modificare come vuoi.

## Strade e auto

### Parcheggio con sbarra

![Un'auto rossa aspetta alla sbarra del parcheggio, accanto all'Arduino, alla breadboard e al display LCD](../../../../assets/docs/worlds/place-parking.webp)

[Apri il progetto](https://velxio.dev/example/uno-smart-parking-3d).
Arduino Uno, quattro HC-SR04, un servo, un LCD 16x2 con I2C, due LED.

Un HC-SR04 vede l'auto all'ingresso, tre sorvegliano i posti. La sbarra si alza solo quando c'è un posto libero, e aspetta che l'auto sia passata prima di abbassarsi. Il display LCD indica quanti posti sono rimasti.

- **Nella scena:** invia auto, fai uscire un'auto parcheggiata cliccandola, oppure avvia un'ora di punta. **Sensors** (Sensori) mostra o nasconde ciò che vede ogni HC-SR04.
- **Da modificare:** la distanza alla quale un'auto conta come in attesa (`CAR_WAITING`) e come parcheggiata (`SPACE_TAKEN`).

### Semaforo con pulsante per l'attraversamento

![Due semafori a un attraversamento pedonale, un'auto modello blu aspetta e due figure attraversano, accanto all'Arduino](../../../../assets/docs/worlds/place-crossing.webp)

[Apri il progetto](https://velxio.dev/example/uno-traffic-light-crossing-3d).
Arduino Uno, cinque LED, un pulsante, un HC-SR04.

Le auto hanno il verde finché qualcuno non preme il pulsante. A quel punto il programma aspetta un momento senza auto vicine, mai più di dodici secondi, ferma le auto e lascia attraversare le persone.

- **Nella scena:** invia persone e auto, premi tu stesso il pulsante, oppure manda qualcuno di fretta che non guarda il semaforo.
- **Da modificare:** `CAR_NEAR`, quanto deve essere vicina un'auto per contare, e `LONGEST_WAIT`, il tempo massimo che le persone aspettano dopo aver premuto il pulsante.

### Sensore di parcheggio per garage

![Un'auto modello blu entra in retromarcia in un garage di compensato, con il sensore di distanza e tre LED sulla parete di fondo](../../../../assets/docs/worlds/place-garage.webp)

[Apri il progetto](https://velxio.dev/example/uno-garage-parking-sensor-3d).
Arduino Uno, un HC-SR04, tre LED, un cicalino.

L'HC-SR04 sulla parete di fondo misura quanto è lontana l'auto. La luce passa da verde a gialla a rossa, e il cicalino emette bip più rapidi man mano che l'auto si avvicina.

- **Nella scena:** guida l'auto all'interno con i tasti freccia, con i due pedali o trascinandola, e fermati sulla linea. **Follow the light** (Segui la luce) guida al posto tuo.
- **Da modificare:** `SLOW_DOWN` e `STOP`, le distanze della luce gialla e di quella rossa, e `BEEP_FAST` e `BEEP_SLOW`, la frequenza con cui il cicalino emette bip.

### Lampioni stradali

![Case di cartone al crepuscolo con tre lampioni, quello centrale acceso sopra una figura sul marciapiede, accanto all'Arduino](../../../../assets/docs/worlds/place-lamps.webp)

[Apri il progetto](https://velxio.dev/example/uno-street-lamps-3d).
Arduino Uno, tre LED, un sensore di luce, un sensore PIR.

Di giorno i tre lampioni sono spenti. Quando fa buio si accende quello centrale, e tutti e tre si accendono per qualche secondo quando qualcuno passa.

- **Nella scena:** si apre di sera. Manda qualcuno a fare una passeggiata e tutti e tre i lampioni si accendono per lui. Sposta il sole a mezzogiorno e i lampioni restano spenti, chiunque passi. Togli il filo del pin 9 e, di notte, le persone inciampano nella scatola sul marciapiede. Un misuratore confronta l'energia con quella di lampioni che non si spengono mai.
- **Da modificare:** `DARK`, da dove in poi è notte (è di nuovo giorno 150 sotto), e `STAY_ON`, per quanto tempo i lampioni restano accesi dopo l'ultimo movimento.

## Casa

### Stanza intelligente

![Un modello di soggiorno con una lampada accesa, la tapparella sul suo servo e la ventola nella parete, accanto all'ESP32 e al suo OLED](../../../../assets/docs/worlds/place-room.webp)

[Apri il progetto](https://velxio.dev/example/esp32-smart-room-3d).
ESP32, un sensore PIR, un sensore di luce, un DHT22, due LED, un servo, una ventola dietro un transistor, un OLED.

Le lampade si accendono solo quando è buio e c'è qualcuno, e la ventola gira solo quando fa caldo e c'è qualcuno: porta fuori l'aria calda. La tapparella si chiude quando il sole è forte, anche in una stanza vuota. Il pannello confronta il consumo energetico di lampade e ventola con quello di una stanza in cui restano accese.

- **Nella scena:** fai entrare e uscire qualcuno, sposta il sole, accendi il riscaldamento oppure lascia dormire la persona: un PIR vede il movimento, non le persone.
- **Da modificare:** `EMPTY_AFTER`, il tempo senza movimento prima che le lampade si spengano, e `DARK`, da dove in poi le lampade servono (`NOT_DARK`, dove non servono più, lo segue).

### Ventola con termostato

![Una scatola trasparente con due lampadine, un termometro e una ventola, accanto all'Arduino, una manopola e un LCD](../../../../assets/docs/worlds/place-fan.webp)

[Apri il progetto](https://velxio.dev/example/uno-temperature-fan-3d).
Arduino Uno, un DHT22, un potenziometro, una ventola dietro un MOSFET, un LCD 16x2 con I2C, un LED.

Due lampadine riscaldano l'aria di una scatola trasparente, e la manopola imposta la temperatura desiderata all'interno. Più calda è la scatola, più velocemente la ventola soffia l'aria fuori, e vicino all'obiettivo si ferma.

- **Nella scena:** gira la manopola con il mouse, accendi o spegni ciascuna lampadina, oppure cambia la temperatura esterna. Una ventola non produce freddo: in una giornata calda porta dentro il calore.
- **Da modificare:** `START` e `FULL`, quanti gradi di troppo caldo avviano la ventola e la portano alla velocità massima.

### Allarme gas e incendio

![Una bombola del gas, un tubo di rame con una valvola girata da un servo, un bruciatore e una ventola di aspirazione, accanto all'Arduino](../../../../assets/docs/worlds/place-kitchen.webp)

[Apri il progetto](https://velxio.dev/example/uno-gas-fire-kitchen-3d).
Arduino Uno, un sensore di gas, un sensore di fiamma, un servo, una ventola dietro un MOSFET, un cicalino, due LED.

Quando c'è gas il servo chiude la valvola, la ventola ripulisce l'aria e il cicalino suona. Il gas ritorna solo quando l'aria è stata pulita per un po' di tempo.

- **Nella scena:** fai uscire gas senza fiamma, accendi il fornello o dai fuoco a uno straccio, e confronta ciò che leggono i due sensori.
- **Da modificare:** `GAS_ALARM` e `FIRE_ALARM`, e osserva cosa succede quando sono troppo vicini al valore normale.

È una lezione sui sensori. Il gas reale richiede un rilevatore certificato.

### Serratura a tastiera

![Una scatola di legno con un orologio da taschino dietro la finestrella, un servo tiene il catenaccio della porta, accanto alla tastiera e all'LCD](../../../../assets/docs/worlds/place-door.webp)

[Apri il progetto](https://velxio.dev/example/uno-keypad-door-lock-3d).
Arduino Uno, una tastiera 4x4, un LCD 16x2 con I2C, un servo, due LED, un cicalino.

Le quattro cifre giuste tirano indietro il catenaccio della scatola per cinque secondi. Dopo tre codici sbagliati la serratura rifiuta ogni tentativo per un po'.

- **Nella scena:** clicca i tasti e spingi la porta. Il codice è sul biglietto giallo. Uno sconosciuto prova i codici che le persone preferiscono di più.
- **Da modificare:** `CODE`, nello sketch e in `world/main.js`, `OPEN_TIME`, per quanto tempo il catenaccio resta arretrato, e `MOST_WRONG`, quanti codici sbagliati occorrono prima che la serratura rifiuti.

### Allarme notturno

![Un modello di casa tagliato e aperto, una figura alla porta davanti all'HC-SR04 e un LED rosso acceso sopra di essa, accanto all'ESP32](../../../../assets/docs/worlds/place-alarm.webp)

[Apri il progetto](https://velxio.dev/example/esp32-night-alarm-3d).
ESP32, un sensore PIR, un HC-SR04, un pulsante, due LED, un cicalino.

Il pulsante arma l'allarme e lascia cinque secondi per uscire. Poi l'HC-SR04 sorveglia la porta d'ingresso e il sensore PIR il soggiorno. Chi entra dalla porta ha cinque secondi per premere il pulsante, perché potrebbe essere il proprietario. Chi si muove nel soggiorno è entrato in un altro modo, e la sirena suona subito.

- **Nella scena:** manda un ladro dalla porta o dalla finestra, e fai tornare il proprietario a casa. Premi il pulsante mentre il proprietario è fuori, manda un ladro e guarda il diamante sparire.
- **Da modificare:** `EXIT_TIME` e `ENTRY_TIME`, il tempo per uscire e per premere il pulsante, e `IN_THE_DOOR`, quanto deve essere vicino qualcuno per contare.

### Cestino intelligente

![Un cestino per la carta con il coperchio aperto sollevato da un servo, una palla di carta cade dentro](../../../../assets/docs/worlds/place-bin.webp)

[Apri il progetto](https://velxio.dev/example/uno-smart-bin-3d).
Arduino Uno, due HC-SR04, un servo, un pulsante, un cicalino, due LED.

Un HC-SR04 sul fronte vede chi arriva e il servo solleva il coperchio. L'altro, sotto il coperchio, misura quanto è alto il livello della carta. Quando il cestino è pieno il coperchio resta chiuso.

- **Nella scena:** getta la carta con i pulsanti, oppure trascina tu stesso una palla sopra il cestino. Quando il coperchio non si apre, la palla resta sul tavolo finché non svuoti il cestino.
- **Da modificare:** `SOMEBODY`, la distanza che apre il coperchio, e `BIN_FULL`.

### Radar

![Un sensore di distanza ruota su un servo sopra una scala stampata sul tavolo, con una tazza, una lattina e una scatola attorno](../../../../assets/docs/worlds/place-radar.webp)

[Apri il progetto](https://velxio.dev/example/esp32-radar-3d).
ESP32, un HC-SR04 su un servo, un OLED, un LED, un cicalino.

Il servo fa ruotare l'HC-SR04 da un lato all'altro e l'OLED disegna ciò che trova. A meno di 7 cm, il LED e il cicalino danno l'allarme.

- **Nella scena:** trascina la tazza, la scatola e la lattina sopra il foglio e confronta la sua scala con lo schermo, oppure lascia che le auto giocattolo si avvicinino di soppiatto al radar. Conosce solo ciò su cui passa il suo fascio.
- **Da modificare:** `TOO_NEAR`, la dimensione dei passi (`STEP`) e quanto tempo ha il servo per ciascuno (`SETTLE`).

## Acqua e piante

### Serra

![Una serra modello con piante di pomodoro, il tetto sollevato da un servo, una pompa in un barattolo d'acqua e l'ESP32](../../../../assets/docs/worlds/place-farm.webp)

[Apri il progetto](https://velxio.dev/example/esp32-smart-farm-3d).
ESP32, un sensore di umidità del terreno, un DHT22, una pompa dietro un transistor, un servo, un OLED, un LED.

La pompa annaffia l'aiuola quando il terreno è asciutto, e il servo apre il tetto quando l'aria è calda.

- **Nella scena:** sposta il sole a un mezzogiorno caldo, fai piovere attraverso il tetto aperto o annaffia a mano. Le piante senza acqua si afflosciano e si seccano, un'aiuola allagata le fa annegare e nessun pomodoro matura in una serra troppo calda.
- **Da modificare:** `START_WATER` e `STOP_WATER`. Avvicinali e osserva quanto spesso parte la pompa. Poi togli il filo giallo del sensore del terreno: il programma scopre che la terra non diventa più umida e ferma la pompa da solo.

### Serbatoio d'acqua

![Un serbatoio trasparente sopra una scatola di legno, un tubo dalla pompa nel pozzo e tre LED che indicano pieno, buono e basso](../../../../assets/docs/worlds/place-tank.webp)

[Apri il progetto](https://velxio.dev/example/esp32-water-tank-3d).
ESP32, un HC-SR04, una pompa dietro un transistor, tre LED, un pulsante, un cicalino.

L'HC-SR04 guarda dall'alto l'acqua e il programma riempie il serbatoio tra due limiti. Quando la pompa gira e l'acqua non sale, si ferma, fa suonare il cicalino e aspetta il pulsante.

- **Nella scena:** apri il rubinetto, oppure prosciuga il pozzo e vedi l'allarme aspettare il pulsante.
- **Da modificare:** `START_FILL` e `STOP_FILL`, e quanto tempo ha la pompa per far salire l'acqua (`MUST_RISE_IN`).

## Come si scrive un prototipo

`world.html` è breve: carica la scena. I file della scena sono nella cartella `world/`, un piccolo file per ogni elemento. I componenti condivisi da tutti questi progetti sono in `world/bench/`, e puoi lasciarli così come sono.

| File | Cosa contiene |
| --- | --- |
| `sketch.ino` | Il firmware. Non sa nulla della scena |
| `world/main.js` | Il primo da leggere: i nomi dei componenti, dove si trova ciascuno, i pulsanti e cosa succede a ogni passo |
| Gli altri in `world/` | Gli elementi di questa scena, uno per file: `tank.js` è il serbatoio, `car.js` l'auto |
| `world/bench/bench.js` | Dispone la scheda, la breadboard, i componenti e i fili del circuito sul tavolo |
| `world/bench/circuit.js` | Ciò che il circuito dice e sente, tramite i nomi dei componenti nell'area di lavoro |
| `world/bench/parts.js` | I modelli dei componenti reali, per nome |
| `world/bench/stage.js`, `world/bench/panel.js` | La telecamera e la luce; i pulsanti e i numeri sopra la scena |

Non posizioni i fili a mano. `main.js` indica dove si trovano la scheda, la breadboard e i sensori, e `bench.js` legge il circuito dalla tua area di lavoro e li collega. Cambia il circuito e il tavolo si adegua. Questo è tratto dal parcheggio:

```js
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

`lcd` e `sonar1` sono i nomi dei componenti nell'area di lavoro. Tutto è in millimetri dal centro del tavolo: `x` verso destra, `z` verso di te, `y` verso l'alto. `turn` è in gradi. Un componente senza una posizione propria va sulla breadboard se può essere inserito, altrimenti accanto ad essa.

Se porti la scena su un circuito tuo, dove i componenti hanno altri nomi, cambiali in cima a `main.js`. Quando manca un componente, il pannello della scena indica quale.

Come un World comunica con il circuito è descritto in [Scrivi il tuo World](/docs/it/worlds/write-your-own/).

## Chiedi a Velxio AI di crearne uno

In [**Auto**](/docs/it/ai/agent-mode/) (Automatico), descrivi ciò che ti serve, per esempio *un parcheggio con una sbarra e un Arduino Uno*. Velxio AI parte dal progetto finito: fornisce il circuito e il suo programma, e ti dice che c'è un World per quel progetto.

Il World arriva quando lo vuoi. Scrivi *in 3D* nella tua richiesta, oppure *aggiungi il World 3D* più tardi, e la scena viene aggiunta al circuito nella tua area di lavoro, che resta così com'è.

Puoi chiedere anche modifiche alla scena: descrivi cosa vuoi vedere e modifica l'unico file che la contiene.
