---
title: Mondi 3D
description: Metti il tuo circuito in una scena 3D o 2D. Il firmware della scheda guida il robot e i sensori del robot leggono la scena.
sidebar:
  order: 1
---

Un **World** inserisce il tuo circuito in una scena: un robot su un percorso, una serra, un parcheggio, una cucina. Il firmware viene eseguito sulla scheda emulata esattamente come sulla scheda reale. Ciò che muove e illumina si vede nella scena, e ciò che accade nella scena è ciò che misurano i sensori del circuito. Lo stesso codice viene poi eseguito sull'hardware reale.

![Il robot line follower Romeo ESP32-S3 nel suo World, accanto al circuito in esecuzione](../../../../assets/docs/worlds/romeo-running.png)

## Apri il World

Ogni progetto con una scheda ha un pulsante **3D** nell'intestazione del canvas, accanto al selettore della scheda:

![Il pulsante 3D accanto al selettore della scheda](../../../../assets/docs/worlds/3d-button.png)

La prima volta, apre un'introduzione con quattro modi per iniziare:

![L'introduzione del World 3D](../../../../assets/docs/worlds/intro.png)

- **Open a finished project**: un circuito, il suo firmware e il suo World, pronti per premere **Run**. I progetti i cui componenti sono più simili ai tuoi vengono per primi. [Luoghi della vita quotidiana](/docs/it/worlds/places/) sono i progetti che le persone realizzano di più: un parcheggio con barriera, una serra che si innaffia da sola, un attraversamento stradale, una cucina con allarme gas. *Robot e macchine* sono robot su ruote e su gambe, un braccio, una mano e un drone, tra cui il [line follower Romeo ESP32-S3](/docs/it/worlds/example-romeo-line-follower/). Sono tutti nella [galleria](https://velxio.dev/examples?facet=3d), insieme ad altri che l'introduzione non mostra, come il [Devastator tank](/docs/it/worlds/example-devastator-tank/).
- **Create a world for this circuit**: Velxio crea una scena iniziale da ciò che si trova nel tuo canvas. I motori diventano un robot (a due o quattro ruote), i sensori di linea ricevono un percorso nastrato sotto di essi, un sensore di distanza riceve ostacoli davanti a sé, e i soli servo diventano un braccio robotico su un piccolo tavolo. Uno schermo senza motore né servo diventa un dispositivo portatile. Un circuito senza motore DC, servo o schermo parte con una scena vuota, e l'introduzione lo indica.
- **Build with Velxio AI**: apre l'assistente accanto al tuo circuito, per fargli costruire la scena. Vedi [Auto](/docs/it/ai/agent-mode/).
- **Copy AI prompt**: copia un breve riepilogo con le tue schede, i componenti, il cablaggio e il firmware per ChatGPT, Claude o Gemini, così un'IA può scrivere qualsiasi World tu descriva. Vedi [Scrivi il tuo World](/docs/it/worlds/write-your-own/).

Una volta che il progetto ha un World, il pulsante 3D alterna tra il World e il tuo codice.

## Premi Run

All'avvio della simulazione, l'area dell'editor mostra il World e il canvas resta accanto, così puoi vedere i motori girare sul circuito mentre il robot si muove. Il ciclo si chiude circa 125 volte al secondo:

1. Il firmware imposta i pin: una direzione e un duty PWM per ogni motore, un impulso per ogni servo, un livello per un LED, un tono per un buzzer.
2. Velxio legge l'azionamento di ogni motore (attraverso qualunque driver usi il circuito), l'angolo di ogni servo, e se ogni LED è acceso e ogni buzzer emette un suono, e li invia al World.
3. Il World muove il robot e misura la scena: il nastro sotto ogni sensore di linea, l'ostacolo più vicino davanti a ogni sensore di distanza, l'accelerazione e la velocità di rotazione del robot per un'IMU.
4. Velxio scrive quelle letture nei componenti sensore, e il firmware le legge alla successiva chiamata `digitalRead()`, `pulseIn()` o trasferimento I2C.

Il World funziona sull'**orologio simulato** della scheda, non sul tempo reale. Se il computer esegue la simulazione a metà velocità, anche il robot si muove a metà velocità, e resta comunque coerente con `millis()` del firmware.

## La barra del World

| Comando            | Cosa fa                                                                                                  |
| ------------------ | -------------------------------------------------------------------------------------------------------- |
| **World / HTML**   | Mostra la scena, oppure il sorgente `world.html` che vi è alla base.                                     |
| **Guide**          | Una breve spiegazione del World, sovrapposta alla scena.                                                 |
| **Copy AI prompt** | Copia il riepilogo per una chat IA esterna (vedi [Scrivi il tuo World](/docs/it/worlds/write-your-own/)).  |
| **Reload**         | Riavvia il World dal suo file.                                                                           |
| **Full screen**    | Mostra solo il World. Premi Esc per tornare.                                                             |

I World creati con il kit di scena di Velxio aggiungono una propria barra degli strumenti all'interno della scena: **Edit**, **Add**, **3D / 2D**, **Camera** (orbita, segui il robot, dall'alto) e **Reset** (riporta i robot alla loro posizione iniziale). Vedi [Crea una scena](/docs/it/worlds/scene-editor/).

## 3D o 2D

La vista 3D richiede WebGL. La vista dall'alto **2D** disegna la stessa scena ed esegue la stessa fisica senza scheda grafica, quindi funziona su qualsiasi computer scolastico ed è il ripiego quando il 3D non è disponibile.

![L'arena Devastator nella vista dall'alto 2D](../../../../assets/docs/worlds/view-2d.png)

## Cosa gestisce un World

- **Legge**: motori DC e motori con riduttore (dietro un L293D, un transistor o MOSFET, il driver integrato di una scheda, o direttamente su un pin), servo, stepper, LED e LED RGB, buzzer, relè, joystick e interruttori a slitta. Mostra anche l'immagine di uno schermo: gli LCD 16x2 e 20x4, OLED, TFT ed e-paper.
- **Invia**: sensori di distanza, sensori di linea, movimento (PIR), luce, temperatura e umidità, umidità del suolo, acqua, gas, fiamma, schede RFID e l'IMU MPU6050. Inoltre preme i pulsanti e i tasti di un tastierino.

Ogni altro componente (un display a 7 segmenti, un potenziometro, una striscia LED) continua a funzionare sul canvas. L'elenco completo, con ricette per il firmware: [Motori e sensori](/docs/it/worlds/motors-and-sensors/).

## È un file, e una cartella quando cresce

Un World è `world.html`, nel gruppo di file della scheda accanto allo sketch. Un World di più di qualche centinaio di righe è più facile da leggere e da modificare a parti: il suo JavaScript può andare in una cartella `world/` accanto alla pagina, una cosa in ogni file (vedi [Scrivi il tuo World](/docs/it/worlds/write-your-own/#un-world-in-più-file)).

Entrambi vengono salvati, condivisi ed esportati con il progetto, e non arrivano mai sulla scheda: non vengono compilati, non vengono scritti nella memoria flash e non vengono copiati sulla scheda microSD. Elimina `world.html` e il progetto non ha più un World.
