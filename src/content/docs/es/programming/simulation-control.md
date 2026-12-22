---
title: Controlar la simulación
description: Ejecutar, detener, reiniciar e interactuar con un circuito en vivo.
sidebar:
  order: 7
---

## Run / Stop / Reset

Los tres botones de transporte de la barra de herramientas, junto al selector de lenguaje:

![El grupo de transporte: compilar, ejecutar, detener, reiniciar](../../../../assets/docs/programming/transport.png)

- **Run** (Ejecutar) — compila si es necesario, arranca el firmware e inicia el mundo.
- **Stop** (Detener) — detiene la simulación. El circuito conserva su dibujo pero
  nada se ejecuta.
- **Reset** (Reiniciar) — reinicia el firmware desde el principio sin recompilar.

El punto de estado junto al nombre de la placa en el árbol de archivos refleja el estado:
Idle, Compiled, Running.

## Interactuar mientras se ejecuta

El lienzo está activo durante la simulación:

- **Botones e interruptores** responden a los clics.
- **Potenciómetros, codificadores y sensores** exponen controles para cambiar sus
  valores (la temperatura de un DHT22, el nivel de luz de una LDR) y el firmware
  ve el cambio de inmediato.
- **Pantallas, LEDs y motores** muestran su estado real de funcionamiento.

Las ediciones de propiedades desde el [inspector de componentes](/docs/es/circuit-editor/part-inspector/)
también se aplican en vivo.

## Varias placas

Un proyecto puede contener **más de una placa**, cada una con su propio código, pestaña
de serie y estado de ejecución: el selector de placas de la barra de herramientas elige
a cuál apuntan el editor de código y los botones de transporte. Las placas pueden comunicarse
entre sí mediante UART, I2C, SPI o una línea simple, sean del tipo que sean: consulta
[Placas que se comunican entre sí](/docs/es/circuit-editor/boards-together/).

## El motor analógico

La actividad de los pines digitales y los componentes analógicos se resuelven juntos: la
**insignia SPICE** amarilla sobre el circuito muestra el tamaño de la red analógica y el tiempo
de resolución. Cuando un circuito dañaría un componente (un LED sin resistencia en serie,
en modo eléctrico), el verificador lo señala antes de que comience la ejecución: corrige el
cableado o el valor y vuelve a pulsar Run.
