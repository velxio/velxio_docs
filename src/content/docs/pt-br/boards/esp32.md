---
title: ESP32 (clássico)
description: ESP32 DevKit V1, DevKit-C V4, ESP32-CAM e Wemos Lolin32 Lite.
sidebar:
  order: 3
---

O Xtensa ESP32 dual-core original — o cavalo de batalha do catálogo, com
**WiFi e Bluetooth** disponíveis no simulador.

| Placa                  | Destaques                                           |
| ---------------------- | --------------------------------------------------- |
| **ESP32 DevKit V1**    | O devkit padrão de 30 pinos; LED integrado no GPIO2 |
| **ESP32 DevKit-C V4**  | Devkit oficial da Espressif, 38 GPIO                |
| **ESP32-CAM**          | ESP32 + módulo de câmera de 2 MP + slot microSD     |
| **Wemos Lolin32 Lite** | Compacto, com footprint de carregador LiPo          |

**Linguagens:** Arduino C++, MicroPython, ESP-IDF — alterne com o
[seletor de linguagem](/docs/pt-br/programming/languages/) da barra de ferramentas.

## O que funciona

- **WiFi**: conecte-se ao `Velxio-GUEST` e alcance a internet real — veja
  [ESP32 WiFi](/docs/pt-br/wifi-iot/esp32-wifi/).
- **Periféricos**: GPIO, PWM (LEDC), ADC, I2C, SPI, UART e o
  mecanismo de temporizadores/interrupções — seu firmware inicializa com o log real da ROM.
- **Saídas analógicas**: GPIO25 e GPIO26 são o DAC do chip. `dacWrite(25, v)` coloca
  ali uma tensão constante, de 0 V a 3,3 V para valores de 0 a 255, enquanto
  `analogWrite()` gera um PWM. Uma entrada analógica ligada ao fio, desta placa ou
  de outra, lê essa tensão, e também um chip personalizado e o
  [osciloscópio](/docs/pt-br/instruments/oscilloscope/). A Espressif não informa que
  carga ele suporta, então aqui a saída mantém a tensão com qualquer uma; em uma
  placa real coloque um transistor ou um amplificador entre o pino e um LED ou um
  alto-falante. O gerador de cosseno do chip e a saída dele por DMA não chegam ao
  pino aqui: escreva a onda com `dacWrite()`. O ESP32-CAM não tem nenhum dos dois
  pinos em um pad.
- **ESP32-CAM** expõe sua câmera e microSD nos
  painéis de componentes do simulador.
- **Web flash**: envie o mesmo binário para um ESP32 físico via USB —
  [como](/docs/pt-br/wifi-iot/web-flash/).

## Notas

- A primeira compilação ESP-IDF/Arduino de uma sessão é a lenta; as compilações
  posteriores usam cache.
- O exemplo de piscar LED integrado
  ([seu primeiro projeto](/docs/pt-br/getting-started/first-project/)) tem como alvo
  o DevKit V1.

----- END PAGE -----
