---
title: Mondi 3D
description: Metti il tuo circuito in una scena 3D o 2D. Il firmware della scheda guida il robot e i sensori del robot rileggono la scena.
sidebar:
  order: 1
---

Un **Mondo** mette il tuo circuito in una scena: un robot su una pista, una serra, un parcheggio, una cucina. Il firmware viene eseguito sulla scheda emulata esattamente come farebbe su quella reale. Ciò che muove e illumina si vede nella scena, e ciò che accade nella scena è ciò che misurano i sensori del circuito. Lo stesso codice viene poi eseguito sull'hardware reale.

![Il robot segui-linea Romeo ESP32-S3 nel suo Mondo, accanto al circuito in esecuzione](../../../../assets/docs/worlds/romeo-running.png)

## Apri il Mondo

Ogni progetto con una scheda ha un pulsante **3D** nell'intestazione dell'area di lavoro, accanto al selettore della scheda:

![Il pulsante 3D accanto al selettore della scheda](../../../../assets/docs/worlds/3d-button.png)

La prima volta, apre un'introduzione con quattro modi per iniziare:

![L'introduzione ai Mondi 3D](../../../../assets/docs/worlds/intro.png)

- **Open a finished project**: un circuito, il suo firmware e il suo Mondo, pronti per premere **Run**. I progetti i cui componenti sono più vicini ai tuoi compaiono per primi. [Luoghi della vita quotidiana](/docs/it/worlds/places/) sono i progetti che le persone realizzano di più: un parcheggio con una barriera, una serra che si innaffia da sola, un attraversamento stradale, una cucina con un allarme gas. *Robot e macchine* sono robot su ruote e su gambe, un braccio, una mano e un drone, tra cui il [robot segui-linea Romeo ESP32-S3](/docs/it/worlds/example-romeo-line-follower/). Sono tutti nella [galleria](https://velxio.dev/examples?facet=3d), con altri che l'introduzione non mostra, come il [carro armato Devastator](/docs/it/worlds/example-devastator-tank/).
- **Create a world for this circuit**: Velxio costruisce una scena iniziale da ciò che si trova nella tua area di lavoro. I motori diventano un robot (a due o quattro ruote), i sensori di linea ricevono una pista con nastro sotto di loro, un sensore di distanza riceve ostacoli davanti a sé e i soli servo diventano un braccio robotico su un tavolino. Uno schermo senza motore né servo diventa un dispositivo portatile. Un circuito senza motore DC, servo o schermo parte con una scena vuota, e l'introduzione lo dice.
- **Build with Velxio AI**: apre l'assistente accanto al tuo circuito, per fargli costruire la scena. Come chiederglielo è in [Chiedi a Velxio AI di crearne uno](/docs/it/worlds/places/#ask-velxio-ai-for-one).
- **Copy AI prompt**: copia un breve riepilogo con le tue schede, i componenti, i collegamenti e il firmware per ChatGPT, Claude o Gemini, così un'IA può scrivere qualsiasi Mondo tu descriva. Vedi [Scrivi il tuo Mondo](/docs/it/worlds/write-your-own/).

Una volta che il progetto ha un Mondo, il pulsante 3D alterna tra il Mondo e il tuo codice.

## Premi Run

Quando parte la simulazione, l'area dell'editor mostra il Mondo e l'area di lavoro resta accanto, così puoi vedere i motori girare nel circuito mentre il robot si muove. Il ciclo si chiude circa 125 volte al secondo:

1. Il firmware imposta i pin: una direzione e un duty PWM per ogni motore, un impulso per ogni servo, un livello per un LED, un tono per un cicalino.
2. Velxio legge l'azionamento di ogni motore (attraverso qualunque driver usi il circuito), l'angolo di ogni servo e se ogni LED è acceso e ogni cicalino suona, poi li invia al Mondo.
3. Il Mondo muove il robot e misura la scena: il nastro sotto ogni sensore di linea, l'ostacolo più vicino davanti a ogni sensore di distanza, l'accelerazione e la velocità di rotazione del robot per un IMU.
4. Velxio scrive quelle letture nei componenti sensore e il firmware le legge alla successiva chiamata `digitalRead()`, `pulseIn()` o trasferimento I2C.

Il Mondo funziona sull'**orologio simulato** della scheda, non sul tempo reale. Se il computer esegue la simulazione a metà velocità, anche il robot si muove a metà velocità e resta comunque coerente con `millis()` del firmware.

## La barra del Mondo

| Controllo          | Cosa fa                                                                                                   |
| ------------------ | --------------------------------------------------------------------------------------------------------- |
| **World / HTML**   | Mostra la scena oppure il sorgente `world.html` che c'è dietro.                                           |
| **Guide**          | Una breve spiegazione del Mondo, sovrapposta alla scena.                                                  |
| **Copy AI prompt** | Copia il riepilogo per una chat con un'IA esterna (vedi [Scrivi il tuo Mondo](/docs/it/worlds/write-your-own/)). |
| **Reload**         | Riavvia il Mondo dal suo file.                                                                            |
| **Full screen**    | Mostra solo il Mondo. Premi Esc per tornare.                                                              |

I Mondi creati con il kit di scene di Velxio aggiungono una propria barra degli strumenti all'interno della scena: **Edit**, **Add**, **3D / 2D**, **Camera** (orbita, segui il robot, dall'alto) e **Reset** (riporta i robot alla posizione iniziale). Vedi [Crea una scena](/docs/it/worlds/scene-editor/).

## 3D o 2D

La vista 3D richiede WebGL. La vista dall'alto **2D** disegna la stessa scena ed esegue la stessa fisica senza scheda grafica, quindi funziona su qualsiasi computer scolastico ed è il ripiego quando il 3D non è disponibile.

![L'arena Devastator nella vista dall'alto 2D](../../../../assets/docs/worlds/view-2d.png)

## Con cosa lavora un Mondo

- **Legge**: motori DC e motori con riduttore (dietro un L293D, un transistor o MOSFET, un driver integrato della scheda o direttamente su un pin), servo, stepper, LED e LED RGB, cicalini, relè, joystick e interruttori a scorrimento. Mostra anche l'immagine di uno schermo: LCD 16x2 e 20x4, OLED, TFT e e-paper.
- **Fornisce**: sensori di distanza, sensori di linea, movimento (PIR), luce, temperatura e umidità, umidità del suolo, acqua, gas, fiamma, schede RFID e l'IMU MPU6050. Preme anche pulsanti e i tasti di un tastierino.

Ogni altro componente (un display a 7 segmenti, un potenziometro, una striscia LED) continua a funzionare nell'area di lavoro. L'elenco completo, con ricette per il firmware: [Motori e sensori](/docs/it/worlds/motors-and-sensors/).

## È un file, e una cartella quando cresce

Un Mondo è `world.html`, nel gruppo di file della scheda accanto allo sketch. Un Mondo di più di qualche centinaio di righe è più facile da leggere e da modificare a parti: il suo JavaScript può stare in una cartella `world/` accanto alla pagina, una cosa per file (vedi [Scrivi il tuo Mondo](/docs/it/worlds/write-your-own/#a-world-in-several-files)). Ciò di cui ha bisogno una scena su un tavolo, dai componenti reali al pannello, si trova in una libreria che ogni Mondo può importare: vedi [Crea una scena con velxio/bench](/docs/it/worlds/bench/).

Tutto questo viene salvato, condiviso ed esportato con il progetto e non arriva mai sulla scheda: non viene compilato, non viene scritto nella memoria flash e non viene copiato sulla scheda microSD. Elimina `world.html` e il progetto non ha più un Mondo.
