---
title: Oszilloskop
description: "Beobachte die Wellenform eines beliebigen Pins live: Kanäle, Zeitbasis und Triggerung."
sidebar:
  order: 2
---

Schalte das Oszilloskop mit der Schaltfläche **Scope** in der Werkzeugleiste ein. Es öffnet sich als unteres Panel neben dem seriellen Monitor.

## Einen Kanal hinzufügen

Klicke auf **+ Add Channel** und wähle den Board-Pin aus, der überwacht werden soll:

![Einen Oszilloskop-Kanal hinzufügen](../../../../assets/docs/instruments/oscilloscope-add-channel.png)

Jeder Kanal erhält eine Farbe und eine Beschriftung (Board + Pin). Entferne einen Kanal mit dem kleinen **x** unter seiner Beschriftung.

Um eine Spannung statt des Pegels eines Pins zu sehen, klicke mit der rechten Maustaste auf einen Draht und wähle **Add to scope**. Wenn sich kein Board auf der Arbeitsfläche befindet, listet das Menü von **+ Add Channel** die Netze der Schaltung auf.

## Die Kurve lesen

Hier überwacht das Oszilloskop **GPIO2**, den blinkenden LED-Pin des
[ersten Projekts](/docs/de/getting-started/first-project/):

![Eine Rechteckwelle auf dem Oszilloskop](../../../../assets/docs/instruments/oscilloscope.png)

Die Zeit ist die des Boards, nicht die des Computers: Ein Puls von 1 ms ist auch auf einem langsamen Computer 1 ms breit. Die Kanäle zweier Boards teilen sich eine Zeitachse, und ein neuer Run beginnt mit einer sauberen Kurve.

**Die Leitungen eines Busses** zeigen jedes Bit. Die eines UART tun dies auf jedem Board, und die des Hardware-SPI und -I2C auf den Arduino-Boards, dem Pico und den STM32-Boards. Wo sie nicht gezeichnet werden, wie auf einem ESP32, sagt eine Beschriftung wie **I2C SDA** neben dem Kanal dies an: Diese flache Linie ist kein ruhender Bus. Ein Bus, den der Sketch von Hand Pin für Pin erzeugt, wird überall angezeigt.

## Bedienelemente

| Bedienelement                      | Was es bewirkt                                                                                                                                                                                   |
| ---------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Time/div**                       | Horizontale Skalierung, von 0,1 ms bis 5 s pro Teilung. Passe sie an dein Signal an: Ein 1-s-Blinken liest sich am besten bei etwa 100 ms/div, ein 1-kHz-PWM bei etwa 0,5 ms/div.           |
| **V/div**, **Offset**, **DC / AC** | Vertikale Skalierung eines Spannungskanals. **Auto** passt jede Aufnahme an; **AC** zieht den Mittelwert ab, um eine kleine Welligkeit zu sehen.                                            |
| **Trigger**                        | **Auto** (freilaufend), **Normal** (zeichnet nur bei Trigger) oder **Single** (eine Aufnahme). Wähle den Triggerkanal und die Flanke: steigend, fallend oder beide. Ein Spannungskanal hat außerdem einen **Level**. |
| **Pause / Run**                    | Friert die Anzeige ein, um eine Wellenform zu untersuchen.                                                                                                                                     |
| **Clear**                          | Löscht die Kurven.                                                                                                                                                                             |

## Zum Ausprobieren

- **Ein PWM-Tastverhältnis messen**: Führe einen `analogWrite()`-Sketch aus, beobachte den Pin bei 0,5 ms/div und vergleiche die High- und Low-Zeit.
- **Ein einmaliges Ereignis abfangen**: Stelle den Trigger auf **Single**, steigende Flanke, und drücke dann eine Taste in deiner Schaltung.
- **Zwei Signale vergleichen**: Füge zwei Kanäle hinzu, z. B. die A- und B-Ausgänge eines Encoders, und beobachte ihre Phasenbeziehung.
