---
title: "Auto: lo construye por ti"
description: Di lo que quieres y el asistente coloca las piezas, las conecta, escribe el código, lo ejecuta y lo corrige hasta que funciona.
sidebar:
  order: 2
---

En **Auto**, dices lo que quieres y el asistente lo construye en tu lienzo mientras lo miras. Coloca las piezas, las conecta, escribe el código, lo compila, lo ejecuta y corrige el circuito o el código hasta que funciona:

![El panel de IA en Auto](../../../../assets/docs/ai/mode-auto.png)

Prueba a pedir:

- _"Construye un semáforo con 3 LEDs."_
- _"Añade una pantalla OLED a esta placa y muestra un contador en ella."_
- _"Las lecturas de mi botón dan rebotes. Corrige el programa."_
- _"Convierte este proyecto a MicroPython."_

Auto está incluido en los planes Maker y Pro. En Free puedes conseguir que la misma solicitud se planifique paso a paso en [Plan](/docs/es/ai/plan-mode/).

## Tú mantienes el control

- Todo queda en tu proyecto habitual: las piezas aparecen en el lienzo y los cambios en el editor de código. Revisa lo que ha hecho, cámbialo o pide el siguiente paso.
- **Stop** (Detener) finaliza la tarea de inmediato.
- **Undo this turn** (Deshacer este turno), debajo de la última respuesta, devuelve el proyecto al estado que tenía antes de esa respuesta.
- Cuando falla una compilación o una ejecución, el asistente lee la salida del compilador y el monitor serie, igual que harías tú, y vuelve a intentarlo.

## Cómo trabajar bien con Auto

- **Pide pasos pequeños**: «añade un DHT22 e imprime la temperatura» da mejores resultados que una página de requisitos.
- **Para un proyecto grande, empieza en Plan**: lee los pasos, cambia lo que no te guste y pulsa **Build it** (Construir).
- **Déjalo terminar**: una tarea puede implicar muchas acciones (colocar, conectar, programar, compilar, ejecutar), y el panel te dice qué está haciendo.
- **Adjunta una imagen** de un circuito que quieras reproducir: puede trabajar a partir de una foto o de un esquema.

## Pide un mundo 3D

Un [mundo](/docs/es/worlds/overview/) es tu circuito en una escena 3D: el firmware mueve lo que hay en ella y los sensores lo miden. Auto crea uno solo cuando se lo pides.

- **Empieza por uno terminado.** _"Un aparcamiento con una barrera, en 3D"_ trae el proyecto y su escena. En [Proyectos cotidianos](/docs/es/worlds/places/) están todos.
- **O a partir de tu circuito.** _"Pon este circuito sobre una mesa en 3D"_ muestra la placa real, sus piezas y sus cables, y funciona de inmediato.
- **Después, una cosa cada vez.** _"Coloca una barrera en el servo."_ Míralo, di qué no está bien y continúa: _"Ahora, un coche que el sensor detecte."_

Hay más en [Pídele uno a Velxio AI](/docs/es/worlds/places/#ask-velxio-ai-for-one).

## Qué consume

Auto usa **créditos**: una solicitud consume lo que cuesta su trabajo, sumado y redondeado hacia arriba una sola vez. Una pregunta suele consumir de 1 a 3, un cambio pequeño de 2 a 6 y una parte grande, como una nueva pieza de un juego grande, de 15 a 40. Debajo de la última respuesta ves cuántos consumió, y debajo del cuadro de mensaje, cuántos has usado hoy. Cuando se agotan los créditos del día, [Ask](/docs/es/ai/chat/) sigue funcionando. Consulta los [planes](/docs/es/getting-started/plans/).
