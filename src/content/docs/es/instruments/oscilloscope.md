---
title: Osciloscopio
description: "Observa en vivo la forma de onda de cualquier pin: canales, base de tiempo y disparo."
sidebar:
  order: 2
---

Activa el osciloscopio con el botón **Scope** (osciloscopio) de la barra de herramientas. Se abre
como un panel inferior junto al monitor serie.

## Añadir un canal

Haz clic en **+ Add Channel** (añadir canal) y elige el pin de la placa que quieres monitorizar:

![Añadir un canal al osciloscopio](../../../../assets/docs/instruments/oscilloscope-add-channel.png)

Cada canal recibe un color y una etiqueta (placa + pin). Elimina uno con la
pequeña **x** bajo su etiqueta.

Para ver un voltaje en lugar del nivel de un pin, haz clic derecho en un cable y elige
**Add to scope** (añadir al osciloscopio). Si no hay ninguna placa en el lienzo, el menú de **+ Add Channel**
enumera las redes del circuito.

## Leer la traza

Aquí el osciloscopio observa **GPIO2**, el pin del LED parpadeante del
[primer proyecto](/docs/es/getting-started/first-project/):

![Una onda cuadrada en el osciloscopio](../../../../assets/docs/instruments/oscilloscope.png)

El tiempo es el de la propia placa, no el del ordenador: un pulso de 1 ms mide 1 ms de ancho
también en un ordenador lento. Los canales de dos placas comparten una misma línea de tiempo, y una
nueva ejecución (**Run**) comienza con una traza limpia.

**Las líneas de un bus** muestran cada bit. Las de un UART lo hacen en todas las placas, y las del
SPI e I2C por hardware en las placas Arduino, la Pico y las placas STM32.
Donde no se dibujan, como en un ESP32, una etiqueta como **I2C SDA** junto al
canal lo indica: esa línea plana no es un bus inactivo. Un bus que el sketch construye a
mano, pin a pin, se muestra en todas partes.

## Controles

| Control                            | Qué hace                                                                                                                                                                                   |
| ---------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Time/div**                       | Escala horizontal, de 0.1 ms a 5 s por división. Ajústala a tu señal: un parpadeo de 1 s se lee mejor alrededor de 100 ms/div, un PWM de 1 kHz alrededor de 0.5 ms/div.                                           |
| **V/div**, **Offset**, **DC / AC** | Escala vertical de un canal de voltaje. **Auto** se ajusta a cada captura; **AC** elimina la media, para ver un pequeño rizado.                                                                            |
| **Trigger**                        | **Auto** (funcionamiento libre), **Normal** (solo dibuja al disparar) o **Single** (una captura). Elige el canal de disparo y el flanco: ascendente, descendente o cualquiera. Un canal de voltaje también tiene un **Level**. |
| **Pause / Run**                    | Congela la visualización para inspeccionar una forma de onda.                                                                                                                                                      |
| **Clear**                          | Borra las trazas.                                                                                                                                                                               |

## Qué probar

- **Medir un ciclo de trabajo PWM**: ejecuta un sketch con `analogWrite()`, observa el
  pin a 0.5 ms/div y compara el tiempo en alto frente al tiempo en bajo.
- **Capturar un evento puntual**: pon el disparo en **Single**, flanco ascendente y luego
  pulsa un botón de tu circuito.
- **Comparar dos señales**: añade dos canales, por ejemplo las salidas A y B de un
  encoder, y observa su relación de fase.
