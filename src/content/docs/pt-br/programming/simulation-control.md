---
title: Controlando a simulação
description: Execute, pare, reinicie e interaja com um circuito ao vivo.
sidebar:
  order: 7
---

## Run / Stop / Reset

Os três botões de transporte na barra de ferramentas, ao lado do seletor de idioma:

![O conjunto de transporte: compilar, executar, parar, reiniciar](../../../../assets/docs/programming/transport.png)

- **Run** (Executar) — compila se necessário, inicializa o firmware, inicia o mundo.
- **Stop** (Parar) — interrompe a simulação. O circuito mantém seu desenho, mas
  nada é executado.
- **Reset** (Reiniciar) — reinicia o firmware do começo sem recompilar.

O ponto de status ao lado do nome da placa na árvore de arquivos acompanha o estado:
Idle, Compiled, Running.

## Interagindo durante a execução

A tela fica ativa durante a simulação:

- **Botões e chaves** respondem a cliques.
- **Potenciômetros, encoders e sensores** expõem controles para alterar seus
  valores — a temperatura de um DHT22, o nível de luz de um LDR — e o firmware
  vê a mudança imediatamente.
- **Displays, LEDs e motores** renderizam seu estado real de acionamento.

Edições de propriedades no [inspetor de peças](/docs/pt-br/circuit-editor/part-inspector/)
também são aplicadas ao vivo.

## Múltiplas placas

Um projeto pode conter **mais de uma placa**, cada uma com seu próprio código, aba
serial e estado de execução — o seletor de placas na barra de ferramentas escolhe qual delas
o editor de código e os botões de transporte têm como alvo. As placas podem se comunicar
entre si por UART, I2C, SPI ou uma linha simples, independentemente de seus tipos: veja
[Placas que conversam entre si](/docs/pt-br/circuit-editor/boards-together/).

## O motor analógico

A atividade dos pinos digitais e as peças analógicas são resolvidas em conjunto: o
**selo SPICE** amarelo sobre o circuito mostra o tamanho da rede analógica e o tempo
de resolução. Quando um circuito danificaria uma peça (um LED sem resistor em série,
no modo elétrico), o verificador sinaliza isso antes do início da execução — corrija a
fiação ou o valor e execute novamente.
