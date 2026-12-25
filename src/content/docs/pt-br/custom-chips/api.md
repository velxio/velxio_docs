---
title: Referência da API de Chips
description: A API velxio-chip.h — pinos, atributos, I2C, SPI, UART, timers, framebuffer, ROM.
sidebar:
  order: 6
---

Tudo o que um chip pode fazer é declarado em **`velxio-chip.h`**. O host
chama seu `chip_setup()` exportado uma vez por instância; lá você registra
pinos e periféricos e conecta callbacks. Toda a execução posterior acontece
nesses callbacks.

## Pinos

```c
vx_pin vx_pin_register(const char* name, vx_pin_mode mode);
int    vx_pin_read(vx_pin p);
void   vx_pin_write(vx_pin p, int value);          // VX_LOW / VX_HIGH
double vx_pin_read_analog(vx_pin p);               // volts
void   vx_pin_dac_write(vx_pin p, double voltage); // drive analog out
void   vx_pin_set_mode(vx_pin p, vx_pin_mode mode);
```

Modos: `VX_INPUT`, `VX_OUTPUT`, `VX_INPUT_PULLUP`, `VX_INPUT_PULLDOWN`,
`VX_ANALOG`, além de `VX_OUTPUT_LOW` / `VX_OUTPUT_HIGH` para iniciar já
acionando um nível conhecido (sem glitch entre o registro e a primeira
escrita).

Observe as bordas:

```c
void vx_pin_watch(vx_pin p, vx_edge edge,
                  void (*cb)(void* ud, vx_pin pin, int value), void* ud);
void vx_pin_watch_stop(vx_pin p);
```

com `VX_EDGE_RISING`, `VX_EDGE_FALLING` ou `VX_EDGE_BOTH`.

## Atributos

Parâmetros editáveis pelo usuário. Os padrões ficam no inspetor da peça; declare uma
seção `controls` em `chip.json` e cada um ganha um **slider ao vivo
enquanto a simulação roda** (veja
[Sensores programáveis](/docs/pt-br/custom-chips/programmable-sensors/)):

```c
vx_attr vx_attr_register(const char* name, double default_val);
double  vx_attr_read(vx_attr a);   // re-read in callbacks — sliders move it live

// String attributes (a device id, an SSID, a preset name):
vx_attr  vx_attr_register_string(const char* name, const char* default_val);
uint32_t vx_attr_string_len(vx_attr a);
uint32_t vx_attr_string_read(vx_attr a, char* buf, uint32_t cap);
```

Declare-os também em `chip.json` para que o editor possa renderizá-los.

## Escravo I2C

```c
vx_i2c vx_i2c_attach(const vx_i2c_config* cfg);
```

A configuração carrega o `address` de 7 bits, os pinos `scl`/`sda` e quatro
callbacks: `on_connect(addr, is_read)`, `on_read()` (retorna o próximo
byte), `on_write(byte)` (ack/nack), `on_stop()`. O suficiente para implementar qualquer
dispositivo I2C no estilo de registradores — veja os exemplos PCF8574 e DS3231.

## UART

```c
vx_uart vx_uart_attach(const vx_uart_config* cfg); // rx, tx, baud_rate
bool    vx_uart_write(vx_uart u, const uint8_t* buf, uint32_t count);
```

`on_rx_byte` dispara por byte recebido; `on_tx_done` quando seu buffer
foi enviado.

## Escravo SPI

```c
vx_spi vx_spi_attach(const vx_spi_config* cfg);
void   vx_spi_start(vx_spi s, uint8_t* buffer, uint32_t count);
void   vx_spi_stop(vx_spi s);
```

Troque buffers enquanto o chip-select está ativo — o exemplo MCP3008
mostra toda a dança de requisição/resposta.

## Tempo e timers

```c
uint64_t vx_sim_now_nanos(void);
vx_timer vx_timer_create(void (*cb)(void* ud), void* ud);
void     vx_timer_start(vx_timer t, uint64_t period_nanos, bool repeat);
void     vx_timer_stop(vx_timer t);
```

Os timers rodam em **tempo de simulação**, então seu chip permanece consistente em ciclos
com as placas ao redor dele.

## Framebuffer

```c
vx_buffer vx_framebuffer_init(uint32_t* out_width, uint32_t* out_height);
void      vx_buffer_write(vx_buffer b, uint32_t offset,
                          const void* data, uint32_t len);
void      vx_buffer_read(vx_buffer b, uint32_t offset,
                         void* data, uint32_t len);
```

Para chips que _são_ displays: escreva pixels RGBA e a peça os renderiza
no canvas.

O tamanho é o que `chip.json` declara em `display: { width, height }`
— é o que `vx_framebuffer_init` retorna, e escritas além disso são
descartadas. O `chip.json` do Wokwi declara o display com a mesma chave, então
um chip de display portado do Wokwi mantém o seu tamanho. **Um `chip.json` sem
`display` recebe um buffer de 128x64**: um chip ILI9488 480x320 cujo `chip.json`
não tem a chave desenha em 128x64 e mostra quase nada.

Onde o chip roda não decide nada aqui. No navegador (AVR, Pico, STM32, os
motores ESP32 no navegador) a peça pinta o buffer direto em seu
canvas; no caminho QEMU ESP32 o chip roda ao lado do guest e o
worker transmite as linhas que ele tocou de volta para a peça, a até 20 frames por
segundo. Ambos pintam no máximo uma vez por frame de animação, por mais vezes que o
chip chame `vx_buffer_write`.

## Blobs de ROM e logging

```c
uint32_t vx_rom_size(void);
void     vx_rom_read(uint32_t offset, uint8_t* dst, uint32_t len);
void     vx_log(const char* msg);   // appears in the browser console
```

A ROM permite que um chip carregue dados externos (ROMs de caracteres, microcódigo) injetados
pelo host antes de `chip_setup()`.

## A face do chip

O corpo é desenhado a partir de `chip.json`. Os pinos dados por nome
preenchem duas colunas: a primeira metade (a maior, se a quantidade for
ímpar) desce pelo lado esquerdo e o restante pelo lado direito, **ambas de
cima para baixo**, então escreva a coluna da direita como você a lê no chip,
começando pelo pino de cima. Uma string vazia deixa sua linha vazia. Um pino
com `x` e `y` vai exatamente ali. Um `display: { width, height }` opcional
reserva uma área de framebuffer.

Um chip é desenhado em um de dois layouts, o campo **Layout** de suas
propriedades:

- **Breakout** — todo chip posicionado agora: uma placa com os pads a
  0,1 pol (2,54 mm), o passo dos conectores das placas; o pad do pino 1 é
  quadrado.
- **Classic** — o layout maior com que os chips eram desenhados antes. Um
  chip salvo antes do layout breakout o mantém, então os fios ligados a ele
  ficam onde estavam.

Trocar o layout move os pinos, e os fios os acompanham.

Um chip também pode carregar uma **imagem** — um PNG, JPEG ou SVG adicionado
à sua seção de arquivos como `chip.png` / `chip.jpg` / `chip.svg` — que
cobre o corpo sem mover nenhum pino. Veja
[Dando uma face ao chip](/docs/pt-br/custom-chips/getting-started/#giving-the-chip-a-face).

:::note[Chips escritos para o Wokwi]
O Wokwi numera os pinos de um chip no sentido anti-horário, como um DIP: sua
coluna da direita vai de baixo para cima. O Velxio percorre as duas colunas
de cima para baixo, então os pinos do lado direito de um chip do Wokwi
aparecem na ordem inversa. Os pinos, seus nomes e a fiação são os mesmos.
:::

## O manifesto (`chip.json`)

```json
{
  "schema": "velxio-chip/v1",
  "name": "My Chip",
  "author": "you",
  "description": "What it does",
  "pins": ["IN", "OUT", "GND", "VCC"],
  "attributes": []
}
```

`pins` define a ordem do footprint físico; os nomes devem corresponder ao que o código
C registra. Seções opcionais: `attributes` (valores ajustáveis),
`controls` (sliders/botões ao vivo durante a simulação), `display`
(`{"width", "height"}` para chips com framebuffer) e `programTargets`
(chips de CPU retrô que executam um programa do usuário).
