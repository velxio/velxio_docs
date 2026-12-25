---
title: Mundos 3D
description: Coloca tu circuito en una escena 3D o 2D. El firmware de la placa controla el robot y los sensores del robot devuelven lecturas de la escena.
sidebar:
  order: 1
---

Un **mundo** sitúa tu circuito en una escena: un robot sobre una pista, un invernadero, un
aparcamiento, una cocina. El firmware se ejecuta en la placa emulada exactamente igual que
lo haría en la real. Lo que mueve e ilumina se ve en la escena, y lo que
ocurre en la escena es lo que miden los sensores del circuito. El mismo código
se ejecuta después en el hardware real.

![El seguidor de línea Romeo ESP32-S3 en su mundo, junto al circuito en ejecución](../../../../assets/docs/worlds/romeo-running.png)

## Abrir el mundo

Cada proyecto con una placa tiene un botón **3D** en la cabecera del lienzo, junto al
selector de placa:

![El botón 3D junto al selector de placa](../../../../assets/docs/worlds/3d-button.png)

La primera vez, abre una introducción con cuatro formas de empezar:

![La introducción de los mundos 3D](../../../../assets/docs/worlds/intro.png)

- **Open a finished project** (Abrir un proyecto terminado): un circuito, su firmware y su mundo, listos para
  pulsar **Run** (Ejecutar). Los proyectos cuyas piezas se parecen más a las tuyas aparecen primero.
  [Lugares de la vida cotidiana](/docs/es/worlds/places/) son los proyectos que
  más se construyen: un aparcamiento con barrera, un invernadero que se riega solo, un cruce
  de calles, una cocina con alarma de gas. *Robots y máquinas* son robots con
  ruedas y patas, un brazo, una mano y un dron, entre ellos el
  [seguidor de línea Romeo ESP32-S3](/docs/es/worlds/example-romeo-line-follower/). Todos
  están en [la galería](https://velxio.dev/examples?facet=3d), con más
  que la introducción no muestra, como el
  [tanque Devastator](/docs/es/worlds/example-devastator-tank/).
- **Create a world for this circuit** (Crear un mundo para este circuito): Velxio crea una escena inicial a partir de
  lo que hay en tu lienzo. Los motores se convierten en un robot (de dos o cuatro ruedas), los
  sensores de línea reciben una pista con cinta debajo, un sensor de distancia recibe obstáculos
  delante, y los servos solos se convierten en un brazo robótico sobre una mesa pequeña. Una pantalla
  sin motor ni servo se convierte en un dispositivo portátil. Un circuito sin motor de CC,
  servo ni pantalla empieza con una escena vacía, y la introducción lo indica.
- **Build with Velxio AI** (Crear con Velxio AI): abre el asistente junto a tu circuito para que
  construya la escena. La forma de pedirle una se explica en
  [Pídeselo a Velxio AI](/docs/es/worlds/places/#ask-velxio-ai-for-one).
- **Copy AI prompt** (Copiar prompt de IA): copia un resumen con tus placas, piezas, cableado y
  firmware para ChatGPT, Claude o Gemini, de modo que una IA pueda escribir cualquier mundo que
  describas. Consulta [Escribe tu propio mundo](/docs/es/worlds/write-your-own/).

Una vez que el proyecto tiene un mundo, el botón **3D** alterna entre el mundo y
tu código.

## Pulsar Run

Cuando empieza la simulación, el área del editor muestra el mundo y el lienzo
permanece a su lado, para que puedas ver girar los motores del circuito mientras el
robot se desplaza. El bucle se cierra unas 125 veces por segundo:

1. El firmware configura los pines: una dirección y un ciclo de trabajo PWM para cada motor, un pulso
   para cada servo, un nivel para un LED, un tono para un zumbador.
2. Velxio lee la señal de accionamiento de cada motor (a través del controlador que use el circuito),
   el ángulo de cada servo, y si cada LED está encendido y cada zumbador suena, y
   lo envía al mundo.
3. El mundo mueve el robot y mide la escena: la cinta bajo cada sensor de línea, el obstáculo
   más cercano delante de cada sensor de distancia, la aceleración y la velocidad de giro del
   robot para una IMU.
4. Velxio escribe esas lecturas en las piezas de los sensores, y el firmware las lee
   en su siguiente `digitalRead()`, `pulseIn()` o transferencia I2C.

El mundo se ejecuta con el **reloj simulado** de la placa, no con el tiempo real. Si tu
ordenador ejecuta la simulación a la mitad de velocidad, el robot también se mueve a la mitad de velocidad,
y sigue coincidiendo con `millis()` del firmware.

## La barra del mundo

| Control            | Qué hace                                                                                                  |
| ------------------ | --------------------------------------------------------------------------------------------------------- |
| **World / HTML**   | Muestra la escena, o el código fuente `world.html` que hay detrás.                                        |
| **Guide**          | Una breve explicación del mundo, superpuesta a la escena.                                                 |
| **Copy AI prompt** | Copia el resumen para una conversación con una IA externa (consulta [Escribe tu propio mundo](/docs/es/worlds/write-your-own/)). |
| **Reload**         | Reinicia el mundo desde su archivo.                                                                       |
| **Full screen**    | Muestra solo el mundo. Pulsa Esc para volver.                                                             |

Los mundos creados con el kit de escenas de Velxio añaden su propia barra de herramientas dentro de la escena:
**Edit**, **Add**, **3D / 2D**, **Camera** (órbita, seguir al robot, desde
arriba) y **Reset** (devolver los robots a su posición inicial). Consulta
[Crea una escena](/docs/es/worlds/scene-editor/).

## 3D o 2D

La vista 3D necesita WebGL. La vista superior **2D** dibuja la misma escena y ejecuta
la misma física sin tarjeta gráfica, por lo que funciona en cualquier ordenador escolar,
y es la alternativa cuando 3D no está disponible.

![La arena de Devastator en la vista superior 2D](../../../../assets/docs/worlds/view-2d.png)

## Con qué funciona un mundo

- **Lee**: motores de CC y motores con reductora (detrás de un L293D, un transistor o
  MOSFET, el controlador integrado de una placa, o directamente en un pin), servos, motores paso a paso,
  LEDs y LEDs RGB, zumbadores, relés, joysticks e interruptores deslizantes. También muestra la
  imagen de una pantalla: las LCD de 16x2 y 20x4, OLED, TFT y tinta electrónica.
- **Alimenta**: sensores de distancia, sensores de línea, movimiento (PIR), luz, temperatura
  y humedad, humedad del suelo, agua, gas, llama, tarjetas RFID y la IMU MPU6050.
  También pulsa pulsadores y las teclas de un teclado numérico.

Cualquier otra pieza (un display de 7 segmentos, un potenciómetro, una tira de LEDs) sigue
funcionando en el lienzo. La lista completa, con recetas de firmware:
[Motores y sensores](/docs/es/worlds/motors-and-sensors/).

## Es un archivo, y una carpeta cuando crece

Un mundo es `world.html`, en el grupo de archivos de la placa junto al sketch. Un mundo
de más de unos cientos de líneas es más fácil de leer y de cambiar por partes: su
JavaScript puede ir en una carpeta `world/` junto a la página, una cosa en cada archivo
(consulta [Escribe tu propio mundo](/docs/es/worlds/write-your-own/#a-world-in-several-files)).
Lo que necesita una escena sobre una mesa, desde las piezas reales hasta el panel, está en una biblioteca
que cualquier mundo puede importar: consulta
[Crea una escena con velxio/bench](/docs/es/worlds/bench/).

Ambos se guardan, se comparten y se exportan con el proyecto, y nunca van a la
placa: no se compilan, no se escriben en la memoria flash y no se copian a la
tarjeta microSD. Si borras `world.html`, el proyecto se queda sin mundo.
