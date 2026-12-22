---
title: Osciloscópio
description: "Observe a forma de onda de qualquer pino ao vivo: canais, base de tempo e disparo."
sidebar:
  order: 2
---

Alterne o osciloscópio com o botão **Scope** na barra de ferramentas. Ele abre
como um painel inferior ao lado do monitor serial.

## Adicionando um canal

Clique em **+ Add Channel** e escolha o pino da placa a monitorar:

![Adicionando um canal ao osciloscópio](../../../../assets/docs/instruments/oscilloscope-add-channel.png)

Cada canal recebe uma cor e um rótulo (placa + pino). Remova um com o
pequeno **x** abaixo do rótulo.

Para ver uma tensão em vez do nível de um pino, clique com o botão direito em um fio e escolha
**Add to scope**. Sem uma placa na tela, o menu de **+ Add Channel**
lista as redes do circuito.

## Lendo o traço

Aqui o osciloscópio observa o **GPIO2**, o pino do LED piscante do
[primeiro projeto](/docs/pt-br/getting-started/first-project/):

![Uma onda quadrada no osciloscópio](../../../../assets/docs/instruments/oscilloscope.png)

O tempo é o da própria placa, não o do computador: um pulso de 1 ms tem 1 ms de largura
também em um computador lento. Os canais de duas placas compartilham uma única linha de tempo, e um
novo Run começa com um traço limpo.

**As linhas de um barramento** mostram cada bit. As de um UART aparecem em todas as placas, e as do
SPI e I2C de hardware aparecem nas placas Arduino, no Pico e nas placas STM32.
Onde elas não são desenhadas, como em um ESP32, um rótulo como **I2C SDA** ao lado do
canal indica isso: aquela linha plana não é um barramento ocioso. Um barramento que o sketch cria à
mão, pino a pino, aparece em todos os lugares.

## Controles

| Controle                           | O que faz                                                                                                                                                                                      |
| ---------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Time/div**                       | Escala horizontal, de 0,1 ms a 5 s por divisão. Ajuste-a ao seu sinal: um piscar de 1 s é melhor lido em torno de 100 ms/div, um PWM de 1 kHz em torno de 0,5 ms/div.                          |
| **V/div**, **Offset**, **DC / AC** | Escala vertical de um canal de tensão. **Auto** ajusta cada captura; **AC** remove a média, para ver uma pequena ondulação.                                                                   |
| **Trigger**                        | **Auto** (livre), **Normal** (desenha apenas no disparo) ou **Single** (uma captura). Escolha o canal de disparo e a borda: de subida, de descida ou ambas. Um canal de tensão também tem um **Level**. |
| **Pause / Run**                    | Congela a exibição para inspecionar uma forma de onda.                                                                                                                                        |
| **Clear**                          | Apaga os traços.                                                                                                                                                                               |

## O que experimentar

- **Medir um ciclo de trabalho PWM**: execute um sketch com `analogWrite()`, observe o
  pino em 0,5 ms/div, compare o tempo em nível alto e em nível baixo.
- **Capturar um evento único**: defina o disparo como **Single**, borda de subida, depois
  pressione um botão no seu circuito.
- **Comparar dois sinais**: adicione dois canais, por exemplo as saídas A e B de um encoder,
  e observe a relação de fase entre eles.
