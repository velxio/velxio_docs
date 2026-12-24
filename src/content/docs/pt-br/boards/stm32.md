---
title: STM32
description: "Blue Pill, Black Pill, Nucleo, F4 Discovery e afins: placas ARM Cortex-M que rodam no seu navegador."
sidebar:
  badge: PRO
  order: 6
---

As placas STM32 clássicas, com chip e placa emulados, no seu navegador:

| Placa                            | MCU                              | Núcleo         |
| -------------------------------- | -------------------------------- | -------------- |
| **Blue Pill**                    | STM32F103C8 (64 KB)              | Cortex-M3      |
| **Blue Pill F103CB**             | STM32F103CB (128 KB)             | Cortex-M3      |
| **Black Pill**                   | STM32F411CE                      | Cortex-M4      |
| **Black Pill F401**              | STM32F401CE                      | Cortex-M4      |
| **STM32F4 Discovery**            | STM32F407VG                      | Cortex-M4      |
| **Olimex STM32-H405**            | STM32F405RG                      | Cortex-M4      |
| **Netduino Plus 2 / Netduino 2** | STM32F405 / F205                 | Cortex-M4 / M3 |
| **Nucleo-F103RB**                | STM32F103RB (128 KB)             | Cortex-M3      |
| **Nucleo-F401RE**                | STM32F401RE                      | Cortex-M4      |
| **Nucleo-F411RE**                | STM32F411RE                      | Cortex-M4      |
| **Black F407VE / F407VG**        | STM32F407VE (512 KB) / VG (1 MB) | Cortex-M4      |
| **Maple Mini**                   | STM32F103CB (128 KB)             | Cortex-M3      |
| **Black Pill F103C8**            | STM32F103C8 (64 KB)              | Cortex-M3      |
| **Adafruit Feather STM32F405**   | STM32F405RG                      | Cortex-M4      |

**Linguagem:** Arduino C++ (o núcleo STM32duino).

![STM32 Blue Pill na tela do Velxio](../../../../assets/docs/boards/stm32-bluepill.png)

## Onde ele roda

A placa roda na aba do seu navegador, no motor STM32 próprio do Velxio, na
velocidade do próprio chip: o firmware é o mesmo que uma placa real recebe,
compilado com o núcleo Arduino `stm32` de verdade (STM32duino 3.1.0), então
código de nível de registrador (chamadas `HAL_`, acesso direto a periféricos)
compila e se comporta como na sua bancada. GPIO, interrupções, timers e PWM,
`Servo`, `tone()`, o ADC, o DAC, todas as UARTs (com RTS e CTS, breaks LIN e o clock
síncrono), I2C com SMBus, SPI, I2S, CAN, a porta USB, o RTC, `EEPROM`, os
watchdogs, os modos de sono, a unidade de proteção de memória e o FreeRTOS
funcionam, e um [3D World](/docs/pt-br/worlds/overview/) também. As placas STM32
são uma família paga com três sessões de teste em uma conta gratuita: veja os
[planos](/docs/pt-br/getting-started/plans/).

Um STM32 também conversa com outras placas, de qualquer tipo, por UART, I2C e
SPI, e pode ser o escravo: `Wire.begin(8)`, ou `SPI.setSSEL(PA4)` e
`SPI.begin(SPI_PERIPHERAL)`. Veja
[Placas que conversam entre si](/docs/pt-br/circuit-editor/boards-together/).

Escolha a variante exata que você tem: tamanho de flash, pinagem e diferenças
de clock entre o F103C8 e o F103CB, o F401 e o F411, ou o F407VE e o F407VG,
são modelados. As Nucleos são desenhadas como saem de fábrica, pontes de solda
incluídas, e a Nucleo-F103RB roda a 64 MHz, o que o núcleo configura para ela,
não 72.

## Placa por placa

| Placa                         | LED na placa                                         | Botão                                                                                                              | `Serial`                                  | `Wire` SDA / SCL          |
| ----------------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- | ------------------------- |
| Blue Pill (F103C8, F103CB)    | `PC13`, aceso quando em nível baixo                  | apenas reset                                                                                                        | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Black Pill (F411, F401)       | `PC13`, aceso quando em nível baixo                  | KEY em `PA0`, baixo quando pressionado (`INPUT_PULLUP`)                                                             | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| STM32F4 Discovery             | `PD12` a `PD15`, acesos quando em nível alto         | B1 em `PA0`, alto quando pressionado                                                                                | `PA2` TX, `PA3` RX                        | `PB7` / `PB8`             |
| Olimex STM32-H405             | `PC12`, aceso quando em nível baixo                  | BUT em `PA0`, baixo quando pressionado                                                                              | `PA0` TX, `PA1` RX                        | `PB7` / `PB6`             |
| Netduino 2 / Plus 2           | `PA10`, aceso quando em nível alto                   | SW1 em `PB11`, alto quando pressionado                                                                              | `PA0` TX, `PA1` RX                        | `PB7` / `PB6`             |
| Nucleo-F103RB, F401RE, F411RE | LD2 `PA5` (D13), aceso quando em nível alto          | B1 em `PC13`, baixo quando pressionado (pull-up na placa)                                                           | `PA2` TX, `PA3` RX, para o ST-LINK        | `PB9` / `PB8` (D14 / D15) |
| Black F407VE / F407VG         | `LED_D2` `PA6` e `LED_D3` `PA7`, acesos quando em nível baixo | K0 em `PE4` e K1 em `PE3`, baixos quando pressionados (`INPUT_PULLUP`); K_UP em `PA0`, alto quando pressionado (`INPUT_PULLDOWN`) | `PA9` TX, `PA10` RX                       | `PB9` / `PB8`             |
| Maple Mini                    | `PB1` (pino 33), aceso quando em nível alto          | BUT em `PB8` (pino 32), alto quando pressionado                                                                     | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Black Pill F103C8             | `PB12`, aceso quando em nível baixo                  | apenas reset                                                                                                        | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Feather STM32F405             | `PC1` vermelho (13), aceso quando em nível alto; NeoPixel em `PC0` (8) | apenas reset                                                                                                        | `PB10` TX, `PB11` RX (os pads TX e RX)    | `PB7` / `PB6`             |

O SPI fica em `PA5` (SCK), `PA6` (MISO) e `PA7` (MOSI), exceto na black F407
(`PB3`, `PB4`, `PB5`, os do soquete NRF24L01) e na Feather (SPI2 em `PB13`,
`PB14`, `PB15`, seus pads SCK, MI e MO). Em uma Nucleo esses três são D13 a
D11, e o SCK pisca o LD2. A lógica é 3,3 V, e 3,0 V na Discovery, onde um diodo
segue o regulador: seus pinos HIGH, seus pads `3V3` e a escala total do seu
`analogRead()`. `analogRead()` dá 0 a 1023 até `analogReadResolution(12)`. Os
pads analógicos são `PA0` a `PA7`, `PB0` e `PB1` nas pills; os mesmos e `PC0` a
`PC5` nas Nucleos, na Discovery, na black F407, na Olimex e nas Netduinos;
`PA0` a `PA7` e `PB0` na Maple Mini (`PB1` é o LED dela); e na Feather apenas
A0 a A5 (`PA4` a `PA7`, `PC4`, `PC5`), os únicos pads que o núcleo dela mapeia
para o ADC. A0 a A5 são `PA0`, `PA1`, `PA4`, `PB0`, `PC1`, `PC0` em uma Nucleo.

## Saídas analógicas

As placas com um F405, um F407 ou um F205 têm um DAC em `PA4` e `PA5` (A0 e A1
da Feather). Ali `analogWrite()` coloca no pino uma tensão constante, não um
PWM: de 0 a 255 são 0 V a 3,3 V (3,0 V na Discovery), e o mesmo de 0 a 4095
depois de `analogWriteResolution(12)`. Uma entrada analógica ligada ao fio,
desta placa ou de outra, lê essa tensão, e também a leem um chip personalizado e
o [osciloscópio](/docs/pt-br/instruments/oscilloscope/).

A saída é feita para uma carga de 5 kohm ou mais: para um LED use outro pino, ou
coloque um transistor ou um amplificador operacional depois do DAC. Ligado
direto no DAC, um LED vermelho continua apagado abaixo de cerca de 1,7 V e
brilha pouco acima disso, aqui como na bancada.

## O que a própria placa coloca nos pinos

- **O pad de reset** (`NRST`, `RST` ou `R` no serigrafado) funciona: o chip
  fica em reset enquanto o circuito o mantém em nível baixo, sem nenhum pino
  acionado, e o sketch recomeça quando ele é solto. Ele tem seu próprio
  pull-up, então um botão de reset entre ele e `GND` não precisa de resistor.
- **Os resistores soldados na placa** fazem parte do circuito: 10 kohm de `PA12`
  para 3,3 V nas Blue Pills, 4,7 kohm em `PB6` e `PB9` da Discovery, 10 kohm em
  `PB6` e `PB7` da Feather, cujo I2C não precisa de mais nada.
- **O acelerômetro da Discovery**, um LIS3DSH, responde no `SPI` (`PA5`, `PA6`,
  `PA7`) com CS em `PE3`, INT1 em `PE0` e INT2 em `PE1`. Pressione **Sensors**
  (Sensores) abaixo da placa e arraste o pad Tilt para incliná-la. X aponta para
  a borda esquerda da placa e Y para a borda inferior; deitada, Z lê 1 g. Uma
  nova amostra é sinalizada em INT1. Seu FIFO e suas máquinas de estado não
  existem, então INT2 nunca se move. Mantenha `PE3` em nível alto enquanto outra
  peça usa o `SPI`.
- **O slot microSD** da black F407 e da Feather tem um cartão dentro, no SDIO do
  chip: clock em `PC12`, comando em `PD2`, dados em `PC8` a `PC11`. Não há nada a
  colocar nem a ligar. Instale a biblioteca **STM32duino STM32SD**, que traz a
  FatFs, e chame `SD.begin()` sem nenhum pino; a biblioteca `SD` é para um módulo
  de microSD no `SPI`. O cartão tem os arquivos de dados do projeto. O botão
  **Arquivos do cartão SD** abaixo da placa adiciona os seus e lista o que o
  sketch escreveu. Exemplo:
  [Um registro no cartão microSD](https://velxio.dev/example/stm32-black-f407ve-microsd).

## A porta USB

Em todas as placas daqui, exceto as Nucleo, o conector USB é o do próprio chip, e o
Velxio tem um computador na outra ponta do cabo. Ele abre a porta serial da placa e
ouve a placa como teclado e mouse. O que um sketch tem ali se escolhe no menu
**USB support** do Arduino IDE. No Velxio, clique com o botão direito na placa e abra
**Opções da placa**:

| Opções da placa              | USB support no Arduino IDE               | O que o sketch tem                                                   |
| ---------------------------- | ---------------------------------------- | -------------------------------------------------------------------- |
| O que o sketch usa           |                                          | `Keyboard.h` e `Mouse.h`, ou `SerialUSB`, se usar. `Serial` é a UART |
| Nenhum                       | None                                     | Nada no USB. `Serial` é a UART                                       |
| Porta serial, como Serial    | CDC (generic 'Serial' supersede U(S)ART) | `Serial` pelo USB                                                    |
| Porta serial, como SerialUSB | CDC (no generic 'Serial')                | `SerialUSB` pelo USB. `Serial` é a UART                              |
| Teclado e mouse              | HID (keyboard and mouse)                 | `Keyboard.h` e `Mouse.h`. `Serial` é a UART                          |

Uma placa começa com a primeira opção, e o log de compilação diz qual foi usada.

- **O Monitor Serial** é o terminal da porta USB desde o primeiro texto que o sketch
  imprime ali, nos dois sentidos.
- **O que o sketch imprime primeiro se perde**, como na placa real. O computador leva
  cerca de 0,15 s desde o início de `setup()` para abrir a porta, e um real costuma
  levar mais. `while (!Serial);` espera por ela, ou `while (!SerialUSB);`.
- **Um teclado ou um mouse** não tem janela para digitar aqui. O Monitor Serial diz o
  que a placa faz: `USB keyboard: Hello`, `USB mouse: moved by 20, 10`.
- **`Keyboard.println()`** digita o texto, mas não o Enter, com este núcleo: use
  `Keyboard.write(KEY_RETURN)` depois de `Keyboard.print()`.
- **`Mouse`** precisa de 10 ms entre duas chamadas. O computador recebe um movimento a
  cada 8 ms, e o núcleo descarta um que chega enquanto outro espera.

Em uma **Nucleo** o conector é o do ST-LINK, que repassa o `Serial`. O USB do próprio
chip não tem conector ali.

## Som por I2S

As placas F2 e F4 enviam som a um **MAX98357A** ou a um **PCM5102A** por I2S2 ou I2S3
(a F411 tem cinco I2S). O core do Arduino não traz nenhuma biblioteca para isso, mas a
HAL da ST já vem compilada: chame `HAL_I2S_Init()` e `HAL_I2S_Transmit_DMA()`. Exemplo:
[Uma melodia com uma Black Pill e um amplificador](https://velxio.dev/example/stm32-blackpill-i2s-amplifier).

A **Discovery** tem um DAC próprio atrás do conector de áudio, um CS43L22. O som chega
a ele por I2S3 (MCK `PC7`, CK `PC10`, WS `PA4`, SD `PC12`) e o sketch o configura por
I2C no endereço 0x4A (SCL `PB6`, SDA `PB9`). `PD4` é o seu reset: fica em LOW até o
sketch colocá-lo em HIGH. O que toca no conector sai pelo som do seu computador. Um DAC
mantido em reset, sem clock mestre, desligado ou com as saídas de fone desativadas fica
em silêncio, e o monitor serial diz qual é o caso. As placas até a MB997-E01 têm o
CS43L22; a mais nova, a MB997-G01, tem um WM8904 em 0x1A, que este exemplo não
configura. Exemplo:
[Uma melodia pelo conector de áudio](https://velxio.dev/example/stm32-f4-discovery-audio).

## O que quebra um sketch aqui, e na placa real também

- **Bibliotecas Adafruit TFT** (ILI9341, ST7735, ST7789): coloque CS e RST em
  um pino que o núcleo numera como pino digital, como `PB12` e `PB10` (11 e 12,
  `PC3` e `PC2`, na Feather), nunca em um que ele numera como pino analógico. A
  biblioteca guarda CS e RST em um número inteiro com sinal de 8 bits, que
  comporta até 127, o núcleo numera seus pinos analógicos a partir de 192, e a
  biblioteca os toma por "nenhum pino": CS nunca se move e a tela fica preta.
  D/C pode ir em qualquer lugar. Os pinos numerados como analógicos são `PA0` a
  `PA7`, `PB0` e `PB1` nas pills, `PA0` a `PA7` e `PB0` na Maple Mini, A0 a A5
  (`PA4` a `PA7`, `PC4`, `PC5`) na Feather, e `PA0` a `PA7`, `PB0`, `PB1` e
  `PC0` a `PC5` nas outras placas (a Nucleo-F103RB numera `PA2` e `PA3` como
  pinos digitais 1 e 0).
- **`Keypad.h`** perde ou repete teclas com o núcleo 3.x: suas linhas não
  recebem pull-up. Adicione um arquivo `hal_conf_extra.h` ao projeto com
  `#define INPUT_PULLUP INPUT_PULLUP`.
- **`pulseIn()`** retorna 0 nos pinos 8 a 15 de uma porta (`PB8`...`PB15`) com
  o núcleo 3.x. Use um pino 0 a 7 de uma porta, como `PB1` ou `PA0`, para o
  ECHO de um HC-SR04.
- **`printf`** não tem floats: imprima-os com `Serial.print(x, 2)`.
- **FastLED** não funciona nessas placas: use **Adafruit NeoPixel**.
- **Uma linha I2C em `GND`** mantém o barramento ocupado, e
  `Wire.endTransmission()` retorna 4 até ela ser solta. Procure um fio no pino
  errado.
- **`Wire` e um SPI em `PB3`, `PB4`, `PB5`** não funcionam juntos em um
  STM32F103 (as Blue Pills, a Black Pill F103C8, a Maple Mini e a
  Nucleo-F103RB). Enquanto o I2C1 está ligado, seu sinal de alerta usa `PB5`: o
  SPI não envia nada além de uns, e um PWM em `PB5` fica em nível alto. A ST
  diz isso na errata do chip (ES096, 2.3.7), e o monitor serial em uma linha
  que começa com `[Velxio]`. Deixe o SPI em `PA5`, `PA6`, `PA7`, ou coloque o
  `Wire` no I2C2 com `Wire.setSDA(PB11)` e `Wire.setSCL(PB10)` antes de
  `Wire.begin()`.
- **Uma variável que nunca é atribuída** tem qualquer valor. A memória de um
  chip que acabou de ser ligado guarda ruído, aqui também, e outro ruído a cada
  Run: uma variável local ou um `malloc()` que o sketch lê antes de escrever dá
  algo diferente a cada vez. Variáveis globais começam em 0.
- **Uma escrita no slot microSD** da black F407 ou da Feather pode falhar de vez
  em quando, um bloco de 512 bytes entre milhares. A STM32SD entrega cada bloco ao
  chip palavra por palavra e, quando a interrupção de 1 ms do core cai nas
  primeiras, o chip não tem a tempo nada para enviar e descarta o bloco. `print()`
  e `write()` então devolvem menos do que receberam, e 0 dali em diante, até o
  arquivo ser aberto de novo: olhe o que eles devolvem, como faz o exemplo acima.
- **Um buffer de bytes lido como `uint64_t`, `double` ou struct em um endereço
  ímpar** para a placa em `HardFault_Handler`, aqui como no chip: copie os bytes
  com `memcpy` primeiro.
- Na **Olimex STM32-H405** o botão compartilha `PA0` com o TX do `Serial`: um
  sketch que imprime não consegue lê-lo. `LED_BUILTIN` não existe na Olimex nem
  nas Netduinos: use o nome do pino.
- Em uma **Nucleo** os pinos D0 e D1 do Arduino não estão conectados como a
  placa sai de fábrica (pontes de solda SB62 e SB63 abertas): o `Serial` vai
  para o ST-LINK, e um fio em `D0` ou `D1` não alcança nada. Seus A4 e A5 são
  `PC1` e `PC0`, não I2C. Na **Nucleo-F103RB** o `analogWrite()` no LD2 apenas
  o liga e desliga: `PA5` não tem timer ali; a F401RE e a F411RE o dimerizam.
- Na **black F407**, `D2` e `D3` são os nomes do núcleo para os pinos 2 e 3 do
  Arduino, então `const int D2 = PA6;` não compila: os LEDs são `LED_D2` e
  `LED_D3`, e acendem em nível baixo.
- Na **Black Pill F103C8** o LED é `PB12`, não `PC13`: um sketch de Blue Pill
  que pisca `PC13` o deixa apagado, como na placa real.
- Na **Feather STM32F405**, o `Serial` imprime nos pads TX e RX. Para a porta
  USB-C, escolha-a em **Opções da placa**.
- A **Maple Mini** não tem cristal de 32,768 kHz: um RTC configurado para rodar
  pelo LSE nunca inicia.

## O que o simulador não tem

- **Um dispositivo USB de outro tipo** que não uma porta serial, um teclado ou um
  mouse. O computador o configura como qualquer outro, e então nada fala com ele.
- **Ethernet, FSMC e a interface de câmera**.
- O microfone da Discovery, os chips de flash SPI da black F407 e da Feather, e o
  slot microSD da Netduino Plus 2. Um módulo de microSD no `SPI` funciona em todas as
  placas.
- Os modos smartcard e IrDA das UARTs.
- Uma alimentação ou um cristal que falha: o detector de tensão (PVD) lê a
  alimentação da placa, que nunca muda, e o sistema de segurança de clock não
  tem nada a relatar.

## Arte das placas e pinagens

A arte de cada placa na tela e o mapa completo de pinos, gerados pelo simulador:

[Blue Pill F103C8](/docs/pt-br/boards/reference/stm32-bluepill/) ·
[Blue Pill F103CB](/docs/pt-br/boards/reference/stm32-bluepill-f103cb/) ·
[Black Pill F411CE](/docs/pt-br/boards/reference/stm32-blackpill/) ·
[Black Pill F401CE](/docs/pt-br/boards/reference/stm32-blackpill-f401/) ·
[F4 Discovery](/docs/pt-br/boards/reference/stm32-f4-discovery/) ·
[Olimex H405](/docs/pt-br/boards/reference/stm32-olimex-h405/) ·
[Netduino Plus 2](/docs/pt-br/boards/reference/stm32-netduino-plus2/) ·
[Netduino 2](/docs/pt-br/boards/reference/stm32-netduino2/) ·
[Nucleo-F103RB](/docs/pt-br/boards/reference/stm32-nucleo-f103rb/) ·
[Nucleo-F401RE](/docs/pt-br/boards/reference/stm32-nucleo-f401re/) ·
[Nucleo-F411RE](/docs/pt-br/boards/reference/stm32-nucleo-f411re/) ·
[Black F407VE](/docs/pt-br/boards/reference/stm32-black-f407ve/) ·
[Black F407VG](/docs/pt-br/boards/reference/stm32-black-f407vg/) ·
[Maple Mini](/docs/pt-br/boards/reference/stm32-maple-mini/) ·
[Black Pill F103C8](/docs/pt-br/boards/reference/stm32-blackpill-f103c8/) ·
[Feather STM32F405](/docs/pt-br/boards/reference/stm32-feather-f405/)
