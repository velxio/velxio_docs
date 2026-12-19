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

**Linguagem:** Arduino C++ (o core STM32duino).

![STM32 Blue Pill no canvas do Velxio](../../../../assets/docs/boards/stm32-bluepill.png)

## Onde roda

A placa roda na aba do seu navegador, no motor STM32 próprio do Velxio, na
velocidade do próprio chip: o firmware é o mesmo que uma placa real recebe,
compilado com o core Arduino `stm32` real (STM32duino 3.1.0), então código de
nível de registrador (chamadas `HAL_`, acesso direto a periféricos) compila e
se comporta como na sua bancada. GPIO, interrupções, timers e PWM, `Servo`,
`tone()`, o ADC, todas as UARTs, I2C, SPI, o RTC, `EEPROM`, os watchdogs, os
modos de sleep e FreeRTOS funcionam, e um [3D World](/docs/pt-br/worlds/overview/)
também. As placas STM32 são uma família paga com três sessões de teste em uma
conta gratuita: veja os [planos](/docs/pt-br/getting-started/plans/).

Escolha a variante exata que você tem: tamanho de flash, pinagem e diferenças
de clock entre a F103C8 e a F103CB, entre a F401 e a F411, ou entre a F407VE e a
F407VG, são modelados. As Nucleo são desenhadas como saem de fábrica, pontes
de solda incluídas, e a Nucleo-F103RB roda nos 64 MHz que o core configura para
ela, não a 72.

## Placa por placa

| Placa                         | LED na placa                                                              | Botão                                                                                                                           | `Serial`                               | `Wire` SDA / SCL          |
| ----------------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------- | ------------------------- |
| Blue Pill (F103C8, F103CB)    | `PC13`, aceso quando em nível baixo                                       | apenas reset                                                                                                                    | `PA9` TX, `PA10` RX                    | `PB7` / `PB6`             |
| Black Pill (F411, F401)       | `PC13`, aceso quando em nível baixo                                       | KEY em `PA0`, baixo quando pressionado (`INPUT_PULLUP`)                                                                         | `PA9` TX, `PA10` RX                    | `PB7` / `PB6`             |
| STM32F4 Discovery             | `PD12` a `PD15`, acesos quando em nível alto                              | B1 em `PA0`, alto quando pressionado                                                                                            | `PA2` TX, `PA3` RX                     | `PB7` / `PB8`             |
| Olimex STM32-H405             | `PC12`, aceso quando em nível baixo                                       | BUT em `PA0`, baixo quando pressionado                                                                                          | `PA0` TX, `PA1` RX                     | `PB7` / `PB6`             |
| Netduino 2 / Plus 2           | `PA10`, aceso quando em nível alto                                        | SW1 em `PB11`, alto quando pressionado                                                                                          | `PA0` TX, `PA1` RX                     | `PB7` / `PB6`             |
| Nucleo-F103RB, F401RE, F411RE | LD2 `PA5` (D13), aceso quando em nível alto                               | B1 em `PC13`, baixo quando pressionado (pull-up na placa)                                                                       | `PA2` TX, `PA3` RX, para o ST-LINK     | `PB9` / `PB8` (D14 / D15) |
| Black F407VE / F407VG         | `LED_D2` `PA6` e `LED_D3` `PA7`, acesos quando em nível baixo             | K0 em `PE4` e K1 em `PE3`, baixo quando pressionado (`INPUT_PULLUP`); K_UP em `PA0`, alto quando pressionado (`INPUT_PULLDOWN`) | `PA9` TX, `PA10` RX                    | `PB9` / `PB8`             |
| Maple Mini                    | `PB1` (pino 33), aceso quando em nível alto                               | BUT em `PB8` (pino 32), alto quando pressionado                                                                                 | `PA9` TX, `PA10` RX                    | `PB7` / `PB6`             |
| Black Pill F103C8             | `PB12`, aceso quando em nível baixo                                       | apenas reset                                                                                                                    | `PA9` TX, `PA10` RX                    | `PB7` / `PB6`             |
| Feather STM32F405             | vermelho no `PC1` (13), aceso quando em nível alto; NeoPixel no `PC0` (8) | apenas reset                                                                                                                    | `PB10` TX, `PB11` RX (os pads TX e RX) | `PB7` / `PB6`             |

O SPI fica em `PA5` (SCK), `PA6` (MISO) e `PA7` (MOSI), exceto na F407 preta
(`PB3`, `PB4`, `PB5`, os do soquete do NRF24L01) e na Feather (SPI2 em `PB13`,
`PB14`, `PB15`, os pads SCK, MI e MO dela). Em uma Nucleo esses três são D13 a
D11, e o SCK faz o LD2 piscar. A lógica é de 3,3 V. `analogRead()` retorna de 0 a
1023 até `analogReadResolution(12)`. Os pads analógicos são `PA0` a `PA7`, `PB0` e
`PB1` nas placas do formato pill; esses mesmos e `PC0` a `PC5` nas Nucleo, na
Discovery, na F407 preta, na Olimex e nas Netduino; `PA0` a `PA7` e `PB0` na Maple
Mini (`PB1` é o LED dela); e na Feather apenas A0 a A5 (`PA4` a `PA7`, `PC4`,
`PC5`), os únicos pads que o core dela liga ao ADC. A0 a A5 são `PA0`, `PA1`,
`PA4`, `PB0`, `PC1`, `PC0` em uma Nucleo.

## O que quebra um sketch aqui, e na placa real também

- **Bibliotecas TFT da Adafruit** (ILI9341, ST7735, ST7789): coloque CS e RST em
  um pino que o core numera como digital, como `PB12` e `PB10` (11 e 12, `PC3` e
  `PC2`, na Feather), nunca em um que ele numera como analógico. A biblioteca
  guarda CS e RST em um número inteiro de 8 bits com sinal, que vai até 127, o
  core numera os pinos analógicos a partir de 192, e a biblioteca os interpreta
  como "sem pino": CS nunca se move e a tela fica preta. D/C pode ir em qualquer
  lugar. Os pinos numerados como analógicos são `PA0` a `PA7`, `PB0` e `PB1` nas
  placas do formato pill, `PA0` a `PA7` e `PB0` na Maple Mini, A0 a A5 (`PA4` a
  `PA7`, `PC4`, `PC5`) na Feather, e `PA0` a `PA7`, `PB0`, `PB1` e `PC0` a `PC5`
  nas demais placas (a Nucleo-F103RB numera `PA2` e `PA3` como pinos digitais 1 e
  0).
- **`Keypad.h`** perde ou repete teclas com o core 3.x: as linhas dele não
  recebem pull-up. Adicione um arquivo `hal_conf_extra.h` ao projeto com
  `#define INPUT_PULLUP INPUT_PULLUP`.
- **`pulseIn()`** retorna 0 nos pinos 8 a 15 de uma porta (`PB8`...`PB15`) com
  o core 3.x. Para o ECHO de um HC-SR04, use um pino de 0 a 7 de uma porta, como
  `PB1` ou `PA0`.
- **`printf`** não tem ponto flutuante: imprima com `Serial.print(x, 2)`.
- **FastLED** não funciona nessas placas: use **Adafruit NeoPixel**.
- **Um buffer de bytes lido como `uint64_t`, `double` ou struct em endereço
  ímpar** para a placa em `HardFault_Handler`, aqui como no chip: copie os
  bytes com `memcpy` primeiro.
- Na **Olimex STM32-H405** o botão compartilha `PA0` com o TX do `Serial`: um
  sketch que imprime não consegue lê-lo. `LED_BUILTIN` não existe na Olimex
  nem nas Netduinos: use o nome do pino.
- Em uma **Nucleo** como sai de fábrica, os pinos D0 e D1 do Arduino não estão
  ligados (pontes de solda SB62 e SB63 abertas): o `Serial` vai para o
  ST-LINK, e um fio no `D0` ou no `D1` não chega a lugar nenhum. Nela, A4 e A5
  são `PC1` e `PC0`, não I2C. Na **Nucleo-F103RB**, `analogWrite()` no LD2 só o
  liga e desliga: o `PA5` não tem timer ali; a F401RE e a F411RE regulam o
  brilho dele.
- Na **F407 preta**, `D2` e `D3` são os nomes que o core dá aos pinos 2 e 3 do
  Arduino, então `const int D2 = PA6;` não compila: os LEDs são `LED_D2` e
  `LED_D3`, e acendem com LOW.
- Na **Black Pill F103C8** o LED é o `PB12`, não o `PC13`: um sketch de Blue
  Pill que pisca o `PC13` o deixa apagado, como na placa real.
- Na **Feather STM32F405**, o `Serial` imprime nos pads TX e RX, não na porta
  USB-C.
- A **Maple Mini** não tem cristal de 32,768 kHz: um RTC configurado para rodar
  com o LSE nunca inicia.

## O que o simulador não tem

- **USB**: `Serial` via USB CDC, `Keyboard` e `Mouse`. O `Serial` fica em uma
  UART, como na tabela acima.
- O chip como **escravo I2C ou SPI** de outra placa: conecte duas placas por
  UART.
- O acelerômetro, o DAC de áudio e o microfone da própria Discovery, e os slots
  microSD e os chips de flash SPI da F407 preta e da Feather.
- Os modos multi-ADC e as entradas de tamper e time-stamp do RTC.

## Arte das placas e pinagens

A arte no canvas e o mapa completo de pinos de cada placa, gerados a partir do
simulador:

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
