---
title: Piani gratuiti e a pagamento
description: "Cosa includono Free, No AI, Maker e Pro, con prezzi, crediti AI, limiti di compilazione e di esecuzione, le schede a pagamento, condivisione, librerie, integrazioni, minuti CI e fatturazione."
sidebar:
  order: 8
---

Velxio è gratuito e il piano gratuito non è una demo. L'editor di circuiti,
l'editor di codice, ogni componente del catalogo tranne uno, la galleria di
esempi, il WiFi con accesso a internet sulle schede ESP32 e Pico W e i
progetti pubblici illimitati non costano nulla, e ogni scheda può essere
posizionata, collegata e salvata su tutti i piani.

I piani a pagamento esistono per ciò che costa denaro far funzionare e per
ciò che chiedono le persone che usano Velxio per lavoro: le schede STM32,
Raspberry Pi e UNIHIKER M10 senza limite di prova, un assistente AI che
costruisce e insegna su Maker e Pro (ogni passo che fa è una chiamata a un
modello), progetti non elencati e privati, esportazioni, integrazioni e
minuti CI.

Ci sono quattro piani. **No AI** è la postazione di lavoro Maker senza
nessuna funzione AI, per chi non vuole AI nei propri strumenti, e costa meno
di Maker. A parte questo i livelli sono cumulativi: **Pro include tutto ciò
che è in Maker, che include tutto ciò che è in Free.**

## I quattro piani

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Prezzo, pagamento mensile | $0 | $4 / mese | $7 / mese | $19 / mese |
| Prezzo, pagamento annuale | $0 | $36 / anno | $69 / anno | $189 / anno |
| Assistente AI | Chiedi, Piano | Nessuno | Auto, Piano, Chiedi, Tutor | Auto, Piano, Chiedi, Tutor |
| Messaggi AI al giorno | 300, in Chiedi e Piano | Nessuno | 300, in Chiedi | 300, in Chiedi |
| Crediti AI al giorno, per Auto, Piano e Tutor | Nessuno | Nessuno | 1.500 | 5.000 |
| Tetto mensile di crediti AI | Nessuno | Nessuno | 15.000 | 60.000 |
| STM32, Raspberry Pi e UNIHIKER M10 | 3 sessioni di prova per famiglia | Sì | Sì | Sì |
| Tempo di esecuzione ESP32 | 1 ora per esecuzione su dieci schede | Nessun limite | Nessun limite | Nessun limite |
| Compilazioni | 150 al giorno | Illimitate | Illimitate | Illimitate |
| Visibilità dei progetti | Pubblici | Pubblici, non elencati | Pubblici, non elencati | Pubblici, non elencati, privati |
| Spazio per librerie caricate | Nessun caricamento | 500 MB | 500 MB | 2 GB |
| Minuti CI al mese | Nessuno | 200 | 200 | 2.000 |

Pagare annualmente costa meno di dodici pagamenti mensili: $36 invece di $48
su No AI, $69 invece di $84 su Maker e $189 invece di $228 su Pro. Il
pagamento accetta carta (Stripe) o PayPal, mensile o annuale.

## L'assistente AI

L'assistente ha quattro modalità. Due di esse funzionano su Free.

| Modalità | Cosa fa | Piani | Cosa usa |
| --- | --- | --- | --- |
| [**Auto**](/docs/it/ai/agent-mode/) | Collega il circuito, scrive il codice, lo esegue e lo corregge finché funziona. | Maker e Pro | Crediti |
| [**Piano**](/docs/it/ai/plan-mode/) (Plan) | Studia il progetto e propone i passi. Non cambia né il tuo circuito né il tuo codice; **Costruisci** passa il piano ad Auto. | Free, Maker e Pro | Crediti su Maker e Pro, uno dei messaggi del giorno su Free |
| [**Chiedi**](/docs/it/ai/chat/) (Ask) | Risponde e spiega con il tuo progetto davanti: "perché il mio LED non si accende?", "cosa significa questo errore di compilazione?". Non cambia né il tuo circuito né il tuo codice. | Free, Maker e Pro | Messaggi, nessun credito |
| [**Tutor**](/docs/it/ai/tutor-mode/) | Ti guida mentre costruisci tu: propone esercizi, verifica ciò che hai costruito, spiega la teoria. | Maker e Pro | Crediti |

Il piano No AI non ha l'assistente, nemmeno Chiedi, e nessun suggerimento di
codice nell'editor.

### Come vengono conteggiati i messaggi

Chiedi ha **300 messaggi al giorno** tutti suoi, su ogni piano con AI, e non
spende crediti. Su Free, una richiesta in Piano è uno di quei 300. Quello che
conta è il tuo messaggio: per quanti file l'assistente apra e per quante
volte legga il monitor seriale prima di rispondere, è uno solo. Il conto
riparte alle 00:00 UTC.

### Come vengono conteggiati i crediti AI

Auto e Tutor usano crediti, e anche Piano su Maker e Pro. Una richiesta usa
quanto costa il suo lavoro: tutto quello che ha fatto, sommato e arrotondato
per eccesso una volta sola.

| Che cosa chiedi | Crediti che usa di solito |
| --- | --- |
| Una domanda, o qualcosa a cui risponde subito | da 1 a 3 |
| Una piccola modifica, come un valore in più sullo schermo | da 2 a 6 |
| Un componente nuovo con i suoi fili e il suo codice, o un piccolo progetto da zero | da 3 a 12 |
| Un pezzo grande, come una parte nuova di un gioco grande | da 15 a 40 |

Metà delle richieste usa 4 crediti o meno, e nove su dieci ne usano 15 o
meno. Sotto l'ultima risposta vedi quanti ne ha usati, e sotto la casella del
messaggio della chat quanti ne hai usati oggi.

- Quello che costa è ciò che l'assistente legge per la prima volta e, più di
  questo, ciò che scrive. Quello che ha già letto nella chat lo rilegge a ogni
  passo quasi per niente. Una ricerca lunga in un progetto grande usa poco più
  dei file che apre.
- Se sai che cosa sono i token: un credito sono 30.000 token letti per la
  prima volta, 7.500 scritti o 1.500.000 riletti.
- L'indennità giornaliera **si azzera alle 00:00 UTC**. I crediti non
  utilizzati non si accumulano.
- Il tetto mensile è un secondo limite oltre a quello giornaliero, contato
  sul mese di calendario in UTC.
- Un'attività già in corso quando raggiungi il numero giornaliero può
  terminare, fino a 110 crediti oltre. La successiva attende l'azzeramento, e
  il tetto mensile non si estende mai. Nel frattempo Chiedi continua a
  funzionare.
- Guardare un'immagine che alleghi, o un display sulla tela, non usa crediti
  in nessuna modalità. Ha un limite a parte: 200 volte al giorno su Maker e
  Pro, 20 su Free.
- I suggerimenti di codice inline nell'editor (Maker e Pro) hanno il proprio
  pool di 500 al giorno e non spendono mai crediti.

Vedi la [sezione sull'assistente AI](/docs/it/ai/overview/) per ciò che puoi
fare in ogni modalità.

## Schede e simulazione

**Ogni scheda del catalogo può essere posizionata, collegata e salvata su
tutti i piani**, e ogni scheda a microcontrollore, STM32 inclusa, gira nel
tuo browser per impostazione predefinita: il simulatore è un programma nella
scheda. Le schede Raspberry Pi e la UNIHIKER M10 hanno anche un motore Linux
che gira sui server di Velxio.

| Schede | Dove girano | Free | Piani a pagamento |
| --- | --- | --- | --- |
| ESP32 DevKit V1, ESP32 DevKit C V4, ESP32-CAM, Wemos Lolin32 Lite, ESP32-S3 DevKit, Arduino Nano ESP32, ESP32-C3 DevKit, ESP32-C3 SuperMini, XIAO ESP32-S3, XIAO ESP32-C3 | Il tuo browser | Sì, 1 ora per esecuzione | Sì, nessun limite per esecuzione |
| Ogni altra scheda a microcontrollore, come le schede Arduino (AVR), Raspberry Pi Pico e Pico W, le schede RP2350, micro:bit, M5Stack e le altre schede ESP32 e XIAO (ESP32-C6, C5 e P4 incluse) | Il tuo browser | Sì, nessun limite di tempo | Sì |
| **STM32** (Blue Pill, Black Pill, Nucleo-64, F4 Discovery, F407 nera, Maple Mini, Feather STM32F405, Olimex H405, Netduino) | Il tuo browser | 3 sessioni di prova | Sì |
| **Raspberry Pi** (Zero, 1, 2, 3, 4, 5) | Il tuo browser (motore istantaneo) o i server di Velxio (motore Linux) | 3 sessioni di prova | Sì |
| **UNIHIKER M10** | Gli stessi due motori del Pi | 3 sessioni di prova | Sì |

Quando l'ora scade su una di quelle dieci schede ESP32 la simulazione si
ferma, e **Run** (Avvia) fa partire una nuova ora.

Le **schede a pagamento**, quelle che un account gratuito può eseguire solo
in sessioni di prova, sono la famiglia STM32, la famiglia Raspberry Pi e la
UNIHIKER M10, e portano un **badge PRO** nel selettore dei componenti.
Chiunque può comunque **posizionarle**, collegare un circuito attorno a esse
e salvare il progetto; solo **Run** è limitato. Le schede partner come la
M5Stack Cardputer, la Pimoroni Badger 2350, la famiglia XIAO e la UNIHIKER
K10 non sono schede a pagamento: girano anche su Free, con la XIAO ESP32-S3
e ESP32-C3 soggette all'ora per esecuzione di cui sopra.

### La prova delle schede a pagamento

Un account gratuito ha **tre sessioni da 15 minuti** per ciascuna famiglia a
pagamento: STM32, Raspberry Pi e UNIHIKER sono tre budget separati. Una
sessione si apre quando premi **Run** su una scheda di quella famiglia mentre
nessuna sessione di essa è aperta, e per i suoi 15 minuti puoi fermare e
riavviare tutte le volte che vuoi. Il conteggio vale per tutta la vita
dell'account e non si azzera, e una sessione viene consumata qualunque
motore esegua la scheda: una STM32 nel tuo browser, o uno script Raspberry Pi
eseguito dal motore istantaneo, ne consuma una proprio come fa un avvio
Linux. Quando la terza sessione finisce puoi ancora modificare il circuito e
il codice, ma **Run** chiede un piano. Senza un account, **Run** ti chiede
prima di accedere.

Non c'è una prova di Auto e Tutor che puoi avviare da solo. Un
codice promozionale, quando ne hai uno, si riscatta sotto **Have a code?**
nella [pagina dei prezzi](https://velxio.dev/pricing).

Cosa un Raspberry Pi simulato può e non può fare oggi (due motori, un guest
Alpine invece di Raspberry Pi OS, GPIO, I2C, SPI, 1-Wire, la UART
dell'header e gli scatti della fotocamera, e nessun ingresso analogico su un
GPIO, che nemmeno un Pi reale ha) è spiegato nella
[pagina Raspberry Pi](/docs/it/boards/raspberry-pi/); leggila prima di spendere
una sessione di prova su un progetto con sensori.

### Limiti su tutti i piani

Due limiti valgono per tutti, piani a pagamento inclusi:

- Una delle dieci schede ESP32 di cui sopra, una STM32, un Raspberry Pi o una
  UNIHIKER M10 si ferma dopo **2 ore senza attività di mouse o tastiera**
  nella scheda. Premi **Run** per farla ripartire.
- Una sessione Raspberry Pi o UNIHIKER nel **motore Linux** termina dopo
  **2 ore** al massimo, qualunque sia il piano. **Run** ne avvia una nuova.

### Funzioni a pagamento nel simulatore

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| WiFi con accesso a internet per gli sketch ESP32 e Pico W, sulle reti integrate | Sì | Sì | Sì | Sì |
| [Le tue reti WiFi](/docs/it/wifi-iot/esp32-wifi/#your-own-networks) (il componente WiFi Access Point) | No | Sì | Sì | Sì |
| Internet da uno script Raspberry Pi o UNIHIKER M10 (`requests` nel motore istantaneo, verso siti in una lista consentita) | No | Sì | Sì | Sì |
| Caricare i tuoi file su una scheda microSD simulata | No | Sì | Sì | Sì |
| [Chip personalizzati](/docs/it/custom-chips/overview/) e sensori programmabili, con slider in tempo reale | Sì | Sì | Sì | Sì |
| Far scrivere all'AI un chip personalizzato per te | No | No | Sì | Sì |
| [My Chips](/docs/it/custom-chips/my-chips/): salva i tuoi chip una volta e riutilizzali in ogni progetto | No | No | No | Sì |

Il WiFi Access Point è l'unico componente del catalogo che oggi richiede un
piano a pagamento; ogni altro componente si posiziona e si simula su Free.
Su Free, i file di dati del progetto vengono comunque copiati
automaticamente sulla scheda microSD; solo il caricamento dei tuoi file
richiede un piano.

## Progetti e condivisione

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Progetti pubblici (elencati nella galleria) | Illimitati | Illimitati | Illimitati | Illimitati |
| Progetti non elencati (solo link, nascosti dalla galleria) | No | Sì | Sì | Sì |
| Progetti privati (solo tu) | No | No | No | Sì |
| Incorporamento senza il badge "Powered by Velxio" | No | Sì | Sì | Sì |
| Cronologia e replay della simulazione | No | No | No | Sì |

Se un piano a pagamento scade, **non viene cancellato nulla**. I progetti
già privati o non elencati mantengono quella visibilità; semplicemente non
puoi impostare un progetto come non elencato o privato finché non ti
abboni di nuovo.

## Librerie e compilazione

Compilare e installare librerie tramite il Library Manager funziona su tutti
i piani. Ciò che cambia è quante build al giorno, se puoi caricare librerie
tue e quanto spazio hanno:

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Library Manager + compilazione | Sì | Sì | Sì | Sì |
| Compilazioni al giorno | 150 | Illimitate | Illimitate | Illimitate |
| Caricare una tua libreria come `.zip` | No | Sì | Sì | Sì |
| Spazio per librerie caricate | Nessun caricamento | 500 MB | 500 MB | 2 GB |
| Coda di compilazione prioritaria nei momenti di carico | No | Sì | Sì | Sì |

- **Senza un account**, un browser ha 3 compilazioni. La quarta ti chiede di
  accedere, e ciò che stavi costruendo torna non appena lo hai fatto.
- **Su Free**, le 150 compilazioni al giorno si contano dalle 00:00 UTC. Un
  avviso compare da 100, e a 150 la compilazione successiva viene rifiutata
  fino all'azzeramento. Una build servita dalla cache non conta.
- **La coda prioritaria** mette prima le build Pro, poi quelle No AI e Maker,
  poi quelle gratuite. Cambia l'ordine della coda, mai se una build viene
  eseguita.
- **Lo spazio per le librerie** conta solo le librerie `.zip` che carichi.
  Una libreria installata tramite il Library Manager proviene da una cache
  condivisa e non conta su nessun piano. Un account che torna a Free
  conserva i propri caricamenti; finché questi superano i 100 MB del piano
  Free, il Library Manager non installa altro finché non ne elimini alcuni.

[Usare le librerie](/docs/it/programming/libraries/) mostra come installare e
fissare le librerie in un progetto.

## Esportazioni e integrazioni

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Gateway IoT privato: apri la pagina web servita dalla tua scheda simulata dall'esterno dell'editor | No | Sì | Sì | Sì |
| [Gateway di rete locale](/docs/it/wifi-iot/local-gateway/) (`velxiogw`): la scheda raggiunge la tua LAN e `localhost` | No | Sì | Sì | Sì |
| Esportazione BOM (CSV, pronta per Mouser o Digi-Key) | No | No | No | Sì |
| Esportazione dello schema (PNG) | No | No | No | Sì |
| [GitHub Sync](/docs/it/getting-started/github-sync/) | No | No | No | Sì |
| [Collega il tuo agente AI](/docs/it/ai/connect-external-agent/) (Claude Code, Codex) tramite MCP | No | No | No | Sì |
| Supporto diretto dal manutentore | No | No | No | Sì |

Velxio Desktop non è più offerto ai nuovi utenti; le installazioni già
esistenti continuano a funzionare.

## Velxio CI

[Velxio CI](/docs/it/ci/) esegue il tuo firmware compilato su una scheda
simulata da un terminale o da un job CI, e fa fallire la build quando il
firmware si comporta male. È incluso in ogni piano a pagamento: **No AI,
Maker e Pro**.

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Minuti CI al mese (tempo simulato) | Nessuno | 200 | 200 | 2.000 |
| Job CI contemporanei | Nessuno | 1 | 1 | 2 |
| Budget massimo di una esecuzione (simulato) | Nessuno | 5 min | 5 min | 10 min |
| Tempo reale massimo di una esecuzione | Nessuno | 30 min | 30 min | 60 min |

Un job in più rispetto a quelli che il piano esegue contemporaneamente
attende uno slot, fino a 10 minuti, invece di fallire. Quanto costa
un'esecuzione e quanto può durare:
[Velxio CI](/docs/it/ci/#what-it-costs).

## Fatturazione

- **Metodi di pagamento**: carta tramite Stripe Checkout, o PayPal. Entrambi
  supportano la fatturazione mensile e annuale.
- **Disdici quando vuoi** da **Manage subscription** nel tuo menu utente, che
  apre il portale di fatturazione del processore che ti addebita. La disdetta
  ferma il rinnovo successivo; mantieni l'accesso fino alla fine del periodo
  che hai già pagato.
- **L'upgrade**, a un piano superiore o da mensile ad annuale sullo stesso
  piano, si fa dalla [pagina dei prezzi](https://velxio.dev/pricing). Con
  carta l'abbonamento cambia subito e paghi la differenza proporzionale; con
  PayPal il nuovo piano parte come un nuovo abbonamento, e quello vecchio
  viene disdetto con il rimborso della parte non usata dell'ultimo pagamento.
- **Il passaggio a un piano inferiore**, a un piano più economico o da
  annuale a mensile: disdici, poi sottoscrivi l'altro piano una volta
  terminato il periodo pagato.
- **Rimborsi**: entro 14 giorni dall'ultimo addebito, senza domande. Scrivi a
  davidmonterocrespo24@gmail.com.

Quando un piano a pagamento termina l'account torna a Free: nulla viene
cancellato, e le schede STM32, Raspberry Pi e UNIHIKER tornano alle sessioni
di prova che restano all'account.

Le istruzioni passo passo sono in
[Abbonamento e fatturazione](/docs/it/account/subscription/).

## Classi e istituzioni

[Velxio per la classe](https://velxio.dev/classroom/) dà a ogni studente di
un corso un account Pro completo sotto un unico contratto istituzionale:
$40 per studente all'anno, meno uno sconto istruzione del 15% ($34), per 5
studenti o più, con sconti di volume su richiesta da 100 postazioni.

## Self-hosting

L'editor e il simulatore principale sono open source sotto AGPLv3, e puoi
eseguirli tu stesso gratuitamente. L'immagine self-hosted copre le schede
Arduino, Raspberry Pi Pico ed ESP32 (classica, S3 e C3); le schede STM32 e le
schede Raspberry Pi con Linux, il micro:bit, le ESP32-C6, C5 e P4, la maggior
parte delle schede partner e l'assistente AI girano solo su velxio.dev. I piani
a pagamento finanziano il servizio ospitato, i suoi motori di simulazione e i
provider AI che stanno dietro.

Per i prezzi attuali e il pagamento, vedi la
[pagina dei prezzi](https://velxio.dev/pricing).
