---
title: Pro-Boards
description: Der Premium-Board-Katalog — M5Stack, Badger 2350, die XIAO-Familie und ihre IPS-Display-Boards, ESP32-C6, Galactic Unicorn, UNIHIKER.
sidebar:
  order: 8
---

Pro-Boards sind die Premium-Kategorie des Katalogs: Markenhardware mit
umfangreichen integrierten Peripheriegeräten, tief genug emuliert, um ihre
**Werksfirmware** zu booten. Sie sind Teil des gehosteten Katalogs auf velxio.dev.

:::note[Welchen Plan benötigen sie?]
**Nur der UNIHIKER M10 erfordert einen kostenpflichtigen Plan.** Jedes andere Board auf
dieser Seite — M5Stack, Pimoroni, XIAO und das ESP32-C6 DevKit — **läuft im
kostenlosen Plan**. Die rein kostenpflichtigen Boards sind genau die STM32-Familie und die
Raspberry-Pi-Linux-Familie (zu der auch der UNIHIKER gehört). Siehe
[Pläne](/docs/de/getting-started/plans/).
:::

## M5Stack

_Kostenloser Plan._

### M5 Cardputer ADV

![M5 Cardputer ADV auf der Velxio-Arbeitsfläche](../../../../assets/docs/boards/cardputer-adv.png)

Der ESP32-S3-Taschencomputer mit Tastatur und TFT. Bootet die echte M5-
Launcher-Firmware; tippe auf der Bildschirmtastatur, starte Apps, nutze den
Lautsprecher.

Hole das echte Board im [M5Stack-Shop](https://shop.m5stack.com/products/m5stack-cardputer-adv-version-esp32-s3?ref=ehphcrsn&utm_source=velxio&utm_medium=docs-family&utm_content=cardputer-adv).

### M5Stack Core

![M5Stack Core auf der Velxio-Arbeitsfläche](../../../../assets/docs/boards/m5stack-core.png)

Der klassische stapelbare ESP32 mit 320x240-TFT und drei Tasten.

Hole das echte Board im [M5Stack-Shop](https://shop.m5stack.com/products/esp32-basic-core-lot-development-kit-v2-7?ref=ehphcrsn&utm_source=velxio&utm_medium=docs-family&utm_content=m5stack-core).

*Die Shop-Links auf dieser Seite sind Affiliate-Links: Velxio erhält eine kleine Provision, ohne dass dir zusätzliche Kosten entstehen.*

## Pimoroni

_Kostenloser Plan._

### Badger 2350

![Pimoroni Badger 2350 auf der Velxio-Arbeitsfläche](../../../../assets/docs/boards/badger-2350.png)

Das RP2350-E-Paper-Badge. Es bootet die vollständige **BadgeOS-Werksfirmware**:
Navigiere mit den A/B/C/UP/DOWN-Tasten durch den Launcher, öffne
die Uhr-, Badge- und Galerie-Apps und beobachte, wie das E-Paper aktualisiert wird, so wie
E-Paper es wirklich tut.

### Galactic Unicorn

![Pimoroni Galactic Unicorn auf der Velxio-Arbeitsfläche](../../../../assets/docs/boards/galactic-unicorn.png)

Die 53x11-RGB-LED-Matrix (583 Pixel), angetrieben von einem integrierten Pico 2 W
(RP2350), mit den A/B/C/D- und Lautstärke-/Helligkeitstasten.

### Pico Plus 2 W

![Pimoroni Pico Plus 2 W auf der Velxio-Arbeitsfläche](../../../../assets/docs/boards/pimoroni-pico-plus-2w.png)

Pimoronis RP2350B-Board im Standard-Pico-Format (GP0..GP28 plus
Stromversorgung), sodass jede Pico-Verkabelung direkt darauf passt. GPIO, UART, USB-Serial,
I2C und SPI laufen; der CYW43-WiFi-Coprozessor und PSRAM werden nicht emuliert.

## Seeed Studio XIAO

_Kostenloser Plan._

### XIAO ESP32S3 Sense

![XIAO ESP32S3 Sense auf der Velxio-Arbeitsfläche](../../../../assets/docs/boards/xiao-esp32s3-sense.png)

Der S3 mit Kameramodul, PDM-Mikrofon und microSD.

### XIAO ESP32C6

![XIAO ESP32C6 auf der Velxio-Arbeitsfläche](../../../../assets/docs/boards/xiao-esp32c6.png)

WiFi-6-fähiger RISC-V-C6 im XIAO-Format.

### XIAO RP2040

![XIAO RP2040 auf der Velxio-Arbeitsfläche](../../../../assets/docs/boards/xiao-rp2040.png)

Der RP2040-XIAO mit seinem NeoPixel.

### XIAO RP2350

![XIAO RP2350 auf der Velxio-Arbeitsfläche](../../../../assets/docs/boards/xiao-rp2350.png)

Der RP2350-XIAO — Dual-Core mit 150 MHz, Arduino C++ oder MicroPython.

### XIAO nRF52840 Sense

![XIAO nRF52840 Sense auf der Velxio-Arbeitsfläche](../../../../assets/docs/boards/xiao-nrf52840-sense.png)

Nordics nRF52840 mit 6-Achsen-IMU: Neige ihn über die **Sensors**-Taste in
der Arbeitsflächen-Symbolleiste. Bluetooth wird nicht emuliert.

### Seeeduino XIAO (SAMD21)

![Seeeduino XIAO (SAMD21) auf der Velxio-Arbeitsfläche](../../../../assets/docs/boards/xiao-samd21.png)

Der ursprüngliche XIAO, mit einem echten 10-Bit-DAC auf A0 (dem Pad `D0`).
`analogWrite(A0, v)` legt dort eine gleichbleibende Spannung an, kein PWM: 0 bis
1023 sind 0 V bis 3,3 V. Ein analoger Eingang eines anderen Boards, ein
benutzerdefinierter Chip und das [Oszilloskop](/docs/de/instruments/oscilloscope/)
lesen sie über die Leitung. Der DAC ist für 5 kOhm oder mehr gemacht, nimm für eine
LED also einen anderen Pin; und lass `pinMode(A0, OUTPUT)` weg, das den Pin zu einem
digitalen Ausgang macht.

### XIAO RA4M1

![XIAO RA4M1 auf der Velxio-Arbeitsfläche](../../../../assets/docs/boards/xiao-ra4m1.png)

Der MCU des UNO R4 Minima im XIAO-Format, inklusive 12-Bit-DAC. Auch er liegt auf
A0: `analogWrite(A0, v)` nimmt 0 bis 255, oder 0 bis 4095 nach
`analogWriteResolution(12)`, und was an der Leitung hängt, liest die Spannung. Er
verträgt weniger Last als der des SAMD21: 30 kOhm oder mehr.

### XIAO MG24 Sense

![XIAO MG24 Sense auf der Velxio-Arbeitsfläche](../../../../assets/docs/boards/xiao-mg24-sense.png)

Silicon Labs' EFR32MG24 mit 6-Achsen-IMU. Das Funkmodul wird nicht emuliert.

### XIAO nRF54L15 Sense

![XIAO nRF54L15 Sense auf der Velxio-Arbeitsfläche](../../../../assets/docs/boards/xiao-nrf54l15-sense.png)

Nordics nRF54L15 mit 6-Achsen-IMU. Das Funkmodul wird nicht emuliert.

### XIAO IPS Display Boards

![XIAO 1,47" IPS Touch Display auf der Velxio-Arbeitsfläche](../../../../assets/docs/boards/xiao-147-touch-display.png)

Drei Trägerplatinen mit vorverlötetem XIAO nRF52840 Plus, von vorn und
hinten dargestellt: das [0,96"](/docs/de/boards/reference/xiao-096-display/) (80 x 160, zwei
Tasten), das [1,14"](/docs/de/boards/reference/xiao-114-display/) (135 x 240,
drei Tasten, Grove I2C) und das
[1,47" Touch](/docs/de/boards/reference/xiao-147-touch-display/) (172 x 320,
kapazitiver Touch, microSD). Das Glas ist der Speicher des emulierten
Panel-Controllers; die Tasten, die IMU, die Touch-Ebene und die Karte funktionieren alle, und
Seeeds eigene Demo-Sketches laufen unverändert.

## Espressif ESP32-C6

_Kostenloser Plan._

![ESP32-C6 DevKit auf der Velxio-Arbeitsfläche](../../../../assets/docs/boards/esp32-c6.png)

Das **ESP32-C6 DevKit** — der RISC-V-WiFi-6-Chip, mit demselben Sprach-
Trio (Arduino / MicroPython / ESP-IDF) wie der Rest der ESP32-Familie.

## DFRobot UNIHIKER M10

_Kostenpflichtiger Plan erforderlich._

![DFRobot UNIHIKER M10 auf der Velxio-Arbeitsfläche](../../../../assets/docs/boards/unihiker-m10.png)

Ein Linux-Einplatinencomputer mit integriertem Touchscreen — dokumentiert mit
der [Raspberry-Pi-Familie](/docs/de/boards/raspberry-pi/), da er den
Full-Linux-Workflow teilt. Wie der Rest dieser Familie ist er das einzige Board auf
dieser Seite, das **einen kostenpflichtigen Plan** zum Laufen benötigt.

Hole das echte Board im [DFRobot-Shop](https://www.dfrobot.com/product-2691.html?tracking=rzqVux&utm_source=velxio&utm_medium=docs-family&utm_content=unihiker-m10).

*Dieser Shop-Link ist ein Affiliate-Link: Velxio erhält eine kleine Provision, ohne dass dir zusätzliche Kosten entstehen.*

DFRobots Boards für den BBC micro:bit, vom Maqueen Lite Roboter bis zum
micro:Driver, laufen im kostenlosen Plan und haben eine eigene Seite:
[BBC micro:bit](/docs/de/boards/microbit/).

---

Pro-Boards erscheinen im [Komponenten-Auswahldialog](/docs/de/circuit-editor/placing-components/)
mit einem **PRO-Badge**; die [Starter-Vorlagen](/docs/de/getting-started/projects/)
enthalten sofort einsatzbereite Projekte für jedes.

## Board-Grafiken und Pinbelegungen

Die Arbeitsflächen-Grafik und die vollständige Pinbelegung jedes Boards, generiert aus dem Simulator:

[Badger 2350](/docs/de/boards/reference/badger-2350/) ·
[Galactic Unicorn](/docs/de/boards/reference/galactic-unicorn/) ·
[Pico Plus 2 W](/docs/de/boards/reference/pimoroni-pico-plus-2w/) ·
[M5 Cardputer ADV](/docs/de/boards/reference/cardputer-adv/) ·
[M5Stack Core](/docs/de/boards/reference/m5stack-core/) ·
[ESP32-C6 DevKit](/docs/de/boards/reference/esp32-c6/) ·
[XIAO ESP32S3 Sense](/docs/de/boards/reference/xiao-esp32s3-sense/) ·
[XIAO ESP32C6](/docs/de/boards/reference/xiao-esp32c6/) ·
[XIAO RP2040](/docs/de/boards/reference/xiao-rp2040/) ·
[XIAO RP2350](/docs/de/boards/reference/xiao-rp2350/) ·
[XIAO nRF52840 Sense](/docs/de/boards/reference/xiao-nrf52840-sense/) ·
[Seeeduino XIAO (SAMD21)](/docs/de/boards/reference/xiao-samd21/) ·
[XIAO RA4M1](/docs/de/boards/reference/xiao-ra4m1/) ·
[XIAO MG24 Sense](/docs/de/boards/reference/xiao-mg24-sense/) ·
[XIAO nRF54L15 Sense](/docs/de/boards/reference/xiao-nrf54l15-sense/) ·
[XIAO 0,96" IPS Display](/docs/de/boards/reference/xiao-096-display/) ·
[XIAO 1,14" IPS Display](/docs/de/boards/reference/xiao-114-display/) ·
[XIAO 1,47" IPS Touch Display](/docs/de/boards/reference/xiao-147-touch-display/) ·
[UNIHIKER M10](/docs/de/boards/reference/unihiker-m10/)
