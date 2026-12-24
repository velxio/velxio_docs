---
title: Proyectos de todos los días
description: Proyectos terminados con un circuito, su firmware y un prototipo 3D que el circuito controla. Abre uno, pulsa Run y conviértelo en el tuyo.
sidebar:
  order: 1.5
---

Estos son los proyectos que más construye la gente, todos terminados: el circuito, el firmware y un [World](/docs/es/worlds/overview/) con el prototipo sobre una mesa. La placa, la breadboard, los sensores y los cables que hay en él son los del circuito, a tamaño real. El sensor ultrasónico mide el coche que espera en la barrera, y la barrera sube porque el servo giró. Corta un cable en el lienzo y dejará de funcionar también en la mesa.

Abre uno, pulsa **Run** (Ejecutar) y usa los botones de la escena. **Electronics** (Electrónica) te acerca a la placa. Guarda el proyecto y será tuyo, para cambiarlo como quieras.

## Calles y coches

### Aparcamiento con barrera

![Un coche rojo espera en la barrera del aparcamiento, junto al Arduino, la breadboard y la pantalla LCD](../../../../assets/docs/worlds/place-parking.webp)

[Abre el proyecto](https://velxio.dev/example/uno-smart-parking-3d).
Arduino Uno, cuatro HC-SR04, un servo, una pantalla LCD 16x2 con I2C, dos LEDs.

Un HC-SR04 ve el coche en la entrada y tres vigilan las plazas. La barrera sube solo cuando hay una plaza libre, y espera a que el coche haya pasado antes de bajar. La pantalla LCD indica cuántas plazas quedan.

- **En la escena:** envía coches, haz que se vaya un coche aparcado haciendo clic en él o inicia una hora punta. **Sensors** (Sensores) muestra u oculta lo que ve cada HC-SR04.
- **Para cambiar:** la distancia a la que un coche cuenta como esperando (`CAR_WAITING`) y como aparcado (`SPACE_TAKEN`).

### Semáforo con pulsador para cruzar

![Dos semáforos en un paso de cebra, un coche de maqueta azul espera y dos figuras cruzan, junto al Arduino](../../../../assets/docs/worlds/place-crossing.webp)

[Abre el proyecto](https://velxio.dev/example/uno-traffic-light-crossing-3d).
Arduino Uno, cinco LEDs, un pulsador, un HC-SR04.

Los coches tienen verde hasta que alguien pulsa el botón. Entonces el programa espera un momento sin ningún coche cerca, nunca más de doce segundos, detiene a los coches y deja cruzar a las personas.

- **En la escena:** envía personas y coches, pulsa tú el botón o manda a alguien con prisa que no mire el semáforo.
- **Para cambiar:** `CAR_NEAR`, la distancia a la que debe estar un coche para contar, y `LONGEST_WAIT`, lo máximo que esperan las personas después de pulsar el botón.

### Sensor de aparcamiento para garaje

![Un coche de maqueta azul entra marcha atrás en un garaje de contrachapado con el sensor de distancia y tres LEDs en la pared del fondo](../../../../assets/docs/worlds/place-garage.webp)

[Abre el proyecto](https://velxio.dev/example/uno-garage-parking-sensor-3d).
Arduino Uno, un HC-SR04, tres LEDs, un zumbador.

El HC-SR04 de la pared del fondo mide a qué distancia está el coche. La luz pasa de verde a amarilla y luego a roja, y el zumbador pita más rápido a medida que el coche se acerca.

- **En la escena:** mete el coche con las teclas de flecha, con los dos pedales o arrastrándolo, y detenlo en la línea. **Follow the light** (Sigue la luz) conduce por ti.
- **Para cambiar:** `SLOW_DOWN` y `STOP`, las distancias de la luz amarilla y la roja, y `BEEP_FAST` y `BEEP_SLOW`, cada cuánto pita el zumbador.

### Farolas

![Casas de cartón al anochecer con tres farolas, la del medio encendida sobre una figura en la acera, junto al Arduino](../../../../assets/docs/worlds/place-lamps.webp)

[Abre el proyecto](https://velxio.dev/example/uno-street-lamps-3d).
Arduino Uno, tres LEDs, un sensor de luz, un sensor PIR.

De día las tres farolas están apagadas. Cuando oscurece se enciende la del medio, y las tres lo hacen durante unos segundos cuando alguien pasa.

- **En la escena:** mueve el sol desde el mediodía hasta la noche y manda a alguien a pasear. Sin farola tropieza con la caja de la acera. Un medidor compara la energía con la de farolas que nunca se apagan.
- **Para cambiar:** `DARK` y `BRIGHT`, los dos límites de la luz, y `STAY_ON`, cuánto tiempo siguen encendidas las farolas tras el último movimiento.

## Casa

### Salón inteligente

![Una maqueta de un salón con una lámpara encendida, la persiana en su servo y el ventilador en la pared, junto al ESP32 y su OLED](../../../../assets/docs/worlds/place-room.webp)

[Abre el proyecto](https://velxio.dev/example/esp32-smart-room-3d).
ESP32, un sensor PIR, un sensor de luz, un DHT22, dos LEDs, un servo, un ventilador detrás de un transistor, una OLED.

Las lámparas solo lucen cuando está oscuro y hay alguien, y el ventilador solo gira cuando hace calor y hay alguien. La persiana se cierra cuando el sol es fuerte, también en una habitación vacía. Un medidor compara la energía con la de una habitación en la que todo queda encendido.

- **En la escena:** haz entrar y salir a alguien, mueve el sol, enciende la calefacción o deja que la persona duerma: un PIR ve movimiento, no personas.
- **Para cambiar:** `EMPTY_AFTER`, el tiempo sin movimiento hasta que se apagan las lámparas, y `DARK` y `NOT_DARK`, los dos límites de luz para las lámparas.

### Ventilador con termostato

![Una caja transparente con dos bombillas, un termómetro y un ventilador, junto al Arduino, un mando y una LCD](../../../../assets/docs/worlds/place-fan.webp)

[Abre el proyecto](https://velxio.dev/example/uno-temperature-fan-3d).
Arduino Uno, un DHT22, un potenciómetro, un ventilador detrás de un MOSFET, una LCD 16x2 con I2C, un LED.

Dos bombillas calientan el aire de una caja transparente, y el mando fija la temperatura que quieres en ella. Cuanto más caliente está la caja, más rápido saca el aire el ventilador, y cerca del objetivo se detiene.

- **En la escena:** gira el mando con el ratón, enciende o apaga cada bombilla o cambia la temperatura exterior. Un ventilador no enfría: en un día caluroso mete el calor.
- **Para cambiar:** `START` y `FULL`, cuántos grados de más ponen en marcha el ventilador y lo llevan a velocidad máxima.

### Alarma de gas y fuego

![Una bombona de gas, una tubería de cobre con una válvula girada por un servo, un quemador y un extractor, junto al Arduino](../../../../assets/docs/worlds/place-kitchen.webp)

[Abre el proyecto](https://velxio.dev/example/uno-gas-fire-kitchen-3d).
Arduino Uno, un sensor de gas, un sensor de llama, un servo, un ventilador detrás de un MOSFET, un zumbador, dos LEDs.

Cuando hay gas, el servo cierra la válvula, el ventilador limpia el aire y suena el zumbador. El gas vuelve solo cuando el aire ha estado limpio durante un rato.

- **En la escena:** deja salir gas sin llama, enciende el fogón o prende fuego a un paño, y compara lo que leen los dos sensores.
- **Para cambiar:** `GAS_ALARM` y `FIRE_ALARM`, y observa qué ocurre cuando están demasiado cerca del valor normal.

Es una lección sobre sensores. El gas real necesita un detector certificado.

### Cerradura con teclado

![Una caja de madera con un reloj de bolsillo tras su ventana, un servo sujeta el cerrojo de la puerta, junto al teclado y la LCD](../../../../assets/docs/worlds/place-door.webp)

[Abre el proyecto](https://velxio.dev/example/uno-keypad-door-lock-3d).
Arduino Uno, un teclado 4x4, una LCD 16x2 con I2C, un servo, dos LEDs, un zumbador.

Las cuatro cifras correctas retiran el cerrojo de la caja durante cinco segundos. Tras tres códigos erróneos, la cerradura se niega a abrir durante un rato.

- **En la escena:** haz clic en las teclas y empuja la puerta. El código está en la nota amarilla. Un desconocido prueba los códigos que más gustan a la gente.
- **Para cambiar:** `CODE`, `OPEN_TIME`, cuánto tiempo permanece retirado el cerrojo, y `MOST_WRONG`, cuántos códigos erróneos hacen falta para que la cerradura se niegue.

### Alarma nocturna

![Una maqueta de casa cortada por la mitad, una figura en su puerta frente al HC-SR04 y un LED rojo encendido encima, junto al ESP32](../../../../assets/docs/worlds/place-alarm.webp)

[Abre el proyecto](https://velxio.dev/example/esp32-night-alarm-3d).
ESP32, un sensor PIR, un HC-SR04, un pulsador, dos LEDs, un zumbador.

El botón activa la alarma y deja cinco segundos para salir. Después, el HC-SR04 vigila la puerta principal y el sensor PIR, el salón. Quien entra por la puerta dispone de cinco segundos para pulsar el botón, porque puede ser el dueño. Quien se mueve por el salón ha entrado por otro sitio, y la sirena suena al instante.

- **En la escena:** manda a un ladrón por la puerta o por la ventana y trae a casa al dueño. Pulsa el botón mientras el dueño está fuera, manda a un ladrón y mira desaparecer el diamante.
- **Para cambiar:** `EXIT_TIME` y `ENTRY_TIME`, el tiempo para salir y para pulsar el botón, e `IN_THE_DOOR`, la distancia a la que debe estar alguien para contar.

### Papelera inteligente

![Una papelera con la tapa abierta levantada por un servo, una bola de papel cae dentro](../../../../assets/docs/worlds/place-bin.webp)

[Abre el proyecto](https://velxio.dev/example/uno-smart-bin-3d).
Arduino Uno, dos HC-SR04, un servo, un pulsador, un zumbador, dos LEDs.

Un HC-SR04 en el frontal ve quién se acerca y el servo levanta la tapa. El otro, bajo la tapa, mide hasta dónde llega el papel. Cuando la papelera está llena, la tapa permanece cerrada.

- **En la escena:** tira papel con los botones o arrastra tú una bola hasta la papelera. Si la tapa no se abre, la bola se queda en la mesa hasta que vacíes la papelera.
- **Para cambiar:** `SOMEBODY`, la distancia que abre la tapa, y `BIN_FULL`.

### Radar

![Un sensor de distancia gira sobre un servo por encima de una escala impresa en la mesa, con una taza, una lata y una caja alrededor](../../../../assets/docs/worlds/place-radar.webp)

[Abre el proyecto](https://velxio.dev/example/esp32-radar-3d).
ESP32, un HC-SR04 sobre un servo, una OLED, un LED, un zumbador.

El servo gira el HC-SR04 de un lado a otro y la OLED dibuja lo que encuentra. A menos de 7 cm, el LED y el zumbador dan la alarma.

- **En la escena:** arrastra la taza, la caja y la lata sobre el papel y compara su escala con la pantalla, o deja que los coches de juguete se acerquen a hurtadillas al radar. Solo sabe lo que atraviesa su haz.
- **Para cambiar:** `TOO_NEAR`, el tamaño de los pasos (`STEP`) y cuánto tiempo tiene el servo para cada uno (`SETTLE`).

## Agua y plantas

### Invernadero

![Un invernadero de maqueta con tomateras, el techo levantado por un servo, una bomba en un tarro de agua y el ESP32](../../../../assets/docs/worlds/place-farm.webp)

[Abre el proyecto](https://velxio.dev/example/esp32-smart-farm-3d).
ESP32, un sensor de humedad del suelo, un DHT22, una bomba detrás de un transistor, un servo, una OLED, un LED.

La bomba riega el bancal cuando el suelo está seco, y el servo abre el techo cuando el aire está caliente.

- **En la escena:** mueve el sol hasta un mediodía caluroso, deja que llueva a través del techo abierto o riega a mano. Las plantas sin agua se marchitan y se secan, y un bancal encharcado las ahoga.
- **Para cambiar:** `START_WATER` y `STOP_WATER`. Acércalos y observa cada cuánto se pone en marcha la bomba.

### Depósito de agua

![Un depósito transparente sobre una caja de madera, una manguera desde la bomba del pozo y tres LEDs que indican lleno, bien y bajo](../../../../assets/docs/worlds/place-tank.webp)

[Abre el proyecto](https://velxio.dev/example/esp32-water-tank-3d).
ESP32, un HC-SR04, una bomba detrás de un transistor, tres LEDs, un pulsador, un zumbador.

El HC-SR04 mira hacia abajo al agua y el programa llena el depósito entre dos límites. Cuando la bomba gira y el agua no sube, se detiene, hace sonar el zumbador y espera el botón.

- **En la escena:** abre el grifo o seca el pozo.
- **Para cambiar:** `START_FILL` y `STOP_FILL`, y cuánto tiempo tiene la bomba para subir el agua (`MUST_RISE_IN`).

## Cómo se escribe un prototipo

El World de cada proyecto es una carpeta. `world.html` es breve, y el resto está en `world/`, un archivo pequeño para cada cosa:

| Archivo | Qué contiene |
| --- | --- |
| `sketch.ino` | El firmware. No sabe nada de la escena |
| `world.html` | La página: unas pocas líneas que cargan `world/main.js` |
| `world/main.js` | Los nombres de las piezas, dónde está cada una, los botones y qué ocurre en cada paso |
| `world/circuit.js` | Lo que el circuito dice y oye, por los nombres de las piezas en el lienzo |
| `world/bench.js` | Coloca la placa, la breadboard, las piezas y los cables del circuito sobre la mesa |
| `world/parts.js` | Los modelos de las piezas reales, por nombre |
| `world/print.js` | El papel que hay debajo de todo, con los nombres impresos |
| `world/stage.js`, `world/panel.js` | La cámara y la luz; los botones y los números sobre la escena |
| Los demás | Una cosa cada uno: `sonar.js` muestra lo que ve un HC-SR04, `tank.js` es el depósito, `car.js` el coche |

No colocas ningún cable a mano. `main.js` indica dónde están la placa, la breadboard y los sensores, y `bench.js` lee el circuito de tu lienzo y los conecta. Si cambias el circuito, la mesa lo sigue. Esto es del aparcamiento:

```js
const bench = await createBench(stage, {
  y: 6,                                     // the top of the table
  places: {
    board: { x: -203, z: -10 },
    breadboard: { x: -106, z: -10 },
    lcd: { x: -160, z: -92 },
    sonarGate: { x: 34, z: 40, turn: -62 },
  },
});
```

`lcd` y `sonarGate` son los nombres de las piezas en el lienzo. Todo está en milímetros desde el centro de la mesa: `x` hacia la derecha, `z` hacia ti, `y` hacia arriba. `turn` está en grados. Una pieza sin posición propia va en la breadboard si se puede enchufar, y a su lado si no.

Si llevas la escena a un circuito tuyo, en el que las piezas tienen otros nombres, cámbialos al principio de `main.js`. Cuando falta una pieza, el panel de la escena indica cuál.

Cómo se comunica un World con el circuito se explica en [Escribe tu propio World](/docs/es/worlds/write-your-own/).

## Pídele uno a Velxio AI

En [**Auto**](/docs/es/ai/agent-mode/), di lo que necesitas, por ejemplo, *un aparcamiento con barrera y un Arduino Uno*. Velxio AI parte del proyecto terminado: trae el circuito y su programa, y te avisa de que hay un World para él.

El World aparece cuando lo pidas. Di *en 3D* en tu solicitud, o *añade el World 3D* más tarde, y la escena se añade al circuito de tu lienzo, que permanece tal como está.

También puedes pedir cambios en la escena: di lo que quieres ver, y editará el único archivo que lo contiene.
