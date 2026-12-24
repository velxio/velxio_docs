---
title: Mundos 3D
description: Coloca tu circuito en una escena 3D o 2D. El firmware de la placa controla el robot y los sensores del robot devuelven la lectura de la escena.
sidebar:
  order: 1
---

Un **World** (mundo) coloca tu circuito en una escena: un robot sobre una pista, un invernadero, un estacionamiento, una cocina. El firmware se ejecuta en la placa emulada exactamente como lo haría en la real. Lo que mueve e ilumina se ve en la escena, y lo que ocurre en la escena es lo que miden los sensores del circuito. El mismo código se ejecuta después en el hardware real.

![El seguidor de línea Romeo ESP32-S3 en su World, junto al circuito en ejecución](../../../../assets/docs/worlds/romeo-running.png)

## Abrir el World

Todo proyecto con una placa tiene un botón **3D** en el encabezado del lienzo, junto al selector de placa:

![El botón 3D junto al selector de placa](../../../../assets/docs/worlds/3d-button.png)

La primera vez, abre una introducción con cuatro formas de empezar:

![La introducción del World 3D](../../../../assets/docs/worlds/intro.png)

- **Open a finished project** (Abrir un proyecto terminado): un circuito, su firmware y su World, listos para pulsar **Run** (Ejecutar). Los proyectos cuyas piezas son más parecidas a las tuyas aparecen primero. Los [lugares de la vida cotidiana](/docs/es/worlds/places/) son los proyectos que más se construyen: un estacionamiento con barrera, un invernadero que se riega solo, un paso de peatones, una cocina con alarma de gas. *Robots y máquinas* son robots sobre ruedas y sobre patas, un brazo, una mano y un dron, entre ellos el [seguidor de línea Romeo ESP32-S3](/docs/es/worlds/example-romeo-line-follower/). Todos ellos están en [la galería](https://velxio.dev/examples?facet=3d), con más que la introducción no muestra, como el [tanque Devastator](/docs/es/worlds/example-devastator-tank/).
- **Create a world for this circuit** (Crear un mundo para este circuito): Velxio construye una escena inicial a partir de lo que hay en tu lienzo. Los motores se convierten en un robot (de dos o cuatro ruedas), los sensores de línea obtienen una pista de cinta debajo de ellos, un sensor de distancia obtiene obstáculos delante de él y los servos por sí solos se convierten en un brazo robótico sobre una mesa pequeña. Una pantalla sin motor ni servo se convierte en un dispositivo de mano. Un circuito sin motor de CC, servo ni pantalla comienza con una escena vacía, y la introducción así lo indica.
- **Build with Velxio AI** (Construir con Velxio AI): abre el asistente junto a tu circuito para que construya la escena. Consulta [Auto](/docs/es/ai/agent-mode/).
- **Copy AI prompt** (Copiar prompt de IA): copia un resumen con tus placas, piezas, cableado y firmware para ChatGPT, Claude o Gemini, de modo que una IA pueda escribir cualquier World que describas. Consulta [Escribe tu propio World](/docs/es/worlds/write-your-own/).

Una vez que el proyecto tiene un World, el botón 3D alterna entre el World y tu código.

## Pulsa Run

Cuando comienza la simulación, el área del editor muestra el World y el lienzo permanece a su lado, de modo que puedes ver girar los motores en el circuito mientras el robot avanza. El bucle se cierra unas 125 veces por segundo:

1. El firmware configura los pines: una dirección y un ciclo de trabajo PWM para cada motor, un pulso para cada servo, un nivel para un LED, un tono para un zumbador.
2. Velxio lee el accionamiento de cada motor (a través del controlador que use el circuito), el ángulo de cada servo y si cada LED está encendido y cada zumbador suena, y los envía al World.
3. El World mueve el robot y mide la escena: la cinta bajo cada sensor de línea, el obstáculo más cercano delante de cada sensor de distancia, la aceleración y la velocidad de giro del robot para una IMU.
4. Velxio escribe esas lecturas en las piezas de sensor, y el firmware las lee en su siguiente `digitalRead()`, `pulseIn()` o transferencia I2C.

El World se ejecuta con el **reloj simulado** de la placa, no con el tiempo real. Si tu ordenador ejecuta la simulación a media velocidad, el robot también se mueve a media velocidad, y sigue coincidiendo con el `millis()` del firmware.

## La barra del World

| Control            | Qué hace                                                                                              |
| ------------------ | ----------------------------------------------------------------------------------------------------- |
| **World / HTML**   | Muestra la escena o el código fuente `world.html` que hay detrás.                                     |
| **Guide**          | Una breve explicación del World, superpuesta a la escena.                                             |
| **Copy AI prompt** | Copia el resumen para una conversación de IA externa (consulta [Escribe tu propio World](/docs/es/worlds/write-your-own/)). |
| **Reload**         | Reinicia el World desde su archivo.                                                                   |
| **Full screen**    | Muestra solo el World. Pulsa Esc para volver.                                                         |

Los Worlds creados con el kit de escenas de Velxio añaden su propia barra de herramientas dentro de la escena: **Edit**, **Add**, **3D / 2D**, **Camera** (órbita, seguir al robot, desde arriba) y **Reset** (devolver los robots a su posición inicial). Consulta [Construir una escena](/docs/es/worlds/scene-editor/).

## 3D o 2D

La vista 3D necesita WebGL. La vista superior **2D** dibuja la misma escena y ejecuta la misma física sin tarjeta gráfica, así que funciona en cualquier ordenador escolar y es la alternativa cuando 3D no está disponible.

![La arena Devastator en la vista superior 2D](../../../../assets/docs/worlds/view-2d.png)

## Con qué trabaja un World

- **Lee**: motores de CC y motorreductores (detrás de un L293D, un transistor o MOSFET, un controlador integrado de la placa, o directamente en un pin), servos, motores paso a paso, LEDs y LEDs RGB, zumbadores, relés, joysticks e interruptores deslizantes. También muestra la imagen de una pantalla: LCD de 16x2 y 20x4, OLED, TFT y papel electrónico.
- **Alimenta**: sensores de distancia, seguidores de línea, movimiento (PIR), luz, temperatura y humedad, humedad del suelo, agua, gas, llama, tarjetas RFID y la IMU MPU6050. También pulsa pulsadores y las teclas de un teclado.

Cualquier otra pieza (un display de 7 segmentos, un potenciómetro, una tira de LED) sigue funcionando en el lienzo. La lista completa, con recetas de firmware: [Motores y sensores](/docs/es/worlds/motors-and-sensors/).

## Es un archivo, y una carpeta cuando crece

Un World es `world.html`, en el grupo de archivos de la placa junto al sketch. Un World de más de unos cientos de líneas es más fácil de leer y de cambiar por partes: su JavaScript puede ir en una carpeta `world/` junto a la página, una cosa en cada archivo (consulta [Escribe tu propio World](/docs/es/worlds/write-your-own/#un-world-en-varios-archivos)).

Ambos se guardan, se comparten y se exportan con el proyecto, y nunca van a la placa: no se compilan, no se escriben en la flash ni se copian a la tarjeta microSD. Si borras `world.html`, el proyecto se queda sin World.
