---
title: STM32
description: Blue Pill, Black Pill, F4 Discovery e afins — placas ARM Cortex-M que rodam no seu navegador.
sidebar:
  badge: PRO
  order: 6
---

As placas STM32 clássicas de hobby, com chip e placa emulados, no seu navegador:

| Placa                            | MCU                  | Núcleo         |
| -------------------------------- | -------------------- | -------------- |
| **Blue Pill**                    | STM32F103C8 (64 KB)  | Cortex-M3      |
| **Blue Pill F103CB**             | STM32F103CB (128 KB) | Cortex-M3      |
| **Black Pill**                   | STM32F411CE          | Cortex-M4      |
| **Black Pill F401**              | STM32F401CE          | Cortex-M4      |
| **STM32F4 Discovery**            | STM32F407VG          | Cortex-M4      |
| **Olimex STM32-H405**            | STM32F405RG          | Cortex-M4      |
| **Netduino Plus 2 / Netduino 2** | STM32F405 / F205     | Cortex-M4 / M3 |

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
de clock entre a F103C8 e a F103CB, ou entre a F401 e a F411, são modelados.

## Placa por placa

| Placa                      | LED na placa                    | Botão                                           | `Serial`            | `Wire` SDA / SCL |
| -------------------------- | ------------------------------- | ----------------------------------------------- | ------------------- | ---------------- |
| Blue Pill (F103C8, F103CB) | `PC13`, aceso quando em nível baixo | apenas reset                                | `PA9` TX, `PA10` RX | `PB7` / `PB6`    |
| Black Pill (F411, F401)    | `PC13`, aceso quando em nível baixo | KEY em `PA0`, baixo quando pressionado (`INPUT_PULLUP`) | `PA9` TX, `PA10` RX | `PB7` / `PB6`    |
| STM32F4 Discovery          | `PD12` a `PD15`, acesos quando em nível alto | B1 em `PA0`, alto quando pressionado | `PA2` TX, `PA3` RX  | `PB7` / `PB8`    |
| Olimex STM32-H405          | `PC12`, aceso quando em nível baixo | BUT em `PA0`, baixo quando pressionado      | `PA0` TX, `PA1` RX  | `PB7` / `PB6`    |
| Netduino 2 / Plus 2        | `PA10`, aceso quando em nível alto | SW1 em `PB11`, alto quando pressionado      | `PA0` TX, `PA1` RX  | `PB7` / `PB6`    |

O SPI fica em `PA5` (SCK), `PA6` (MISO) e `PA7` (MOSI) em todas as placas. A
lógica é de 3,3 V. `analogRead()` retorna de 0 a 1023 até `analogReadResolution(12)`;
os pads analógicos são `PA0` a `PA7`, `PB0` e `PB1`, além de `PC0` a `PC5` na
Discovery, na Olimex e nas Netduinos.

## O que quebra um sketch aqui, e na placa real também

- **Bibliotecas TFT da Adafruit** (ILI9341, ST7735, ST7789): coloque CS e RST
  em um pad digital comum, como `PB12` e `PB10`, nunca em `PA0` a `PA7`, `PB0`
  ou `PB1`. A biblioteca guarda esses pinos em um número inteiro de 8 bits com
  sinal, o core numera os pads analógicos acima de 127, e a biblioteca os
  interpreta como "sem pino": CS nunca se move e a tela fica preta. D/C pode
  ir em qualquer lugar.
- **`Keypad.h`** perde ou repete teclas com o core 3.x: as linhas dele não
  recebem pull-up. Adicione um arquivo `hal_conf_extra.h` ao projeto com
  `#define INPUT_PULLUP INPUT_PULLUP`.
- **`pulseIn()`** retorna 0 nos pinos 8 a 15 de uma porta (`PB8`...`PB15`) com
  o core 3.x. Use `PB1` ou `PA0` para o ECHO de um HC-SR04.
- **`printf`** não tem ponto flutuante: imprima com `Serial.print(x, 2)`.
- **FastLED** não funciona nessas placas: use **Adafruit NeoPixel**.
- **Um buffer de bytes lido como `uint64_t`, `double` ou struct em endereço
  ímpar** para a placa em `HardFault_Handler`, aqui como no chip: copie os
  bytes com `memcpy` primeiro.
- Na **Olimex STM32-H405** o botão compartilha `PA0` com o TX do `Serial`: um
  sketch que imprime não consegue lê-lo. `LED_BUILTIN` não existe na Olimex
  nem nas Netduinos: use o nome do pino.

## O que o simulador não tem

- **USB**: `Serial` via USB CDC, `Keyboard` e `Mouse`. O `Serial` fica em uma
  UART, como na tabela acima.
- O chip como **escravo I2C ou SPI** de outra placa: conecte duas placas por
  UART.
- O acelerômetro, o DAC de áudio e o microfone da própria Discovery.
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
[Netduino 2](/docs/pt-br/boards/reference/stm32-netduino2/)
