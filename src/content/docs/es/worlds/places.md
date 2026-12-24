---
title: Proyectos cotidianos
description: Proyectos terminados con un circuito, su firmware y un prototipo 3D que el circuito controla. Abre uno, pulsa Run y conviértelo en el tuyo.
sidebar:
  order: 1.5
---

Estos son los proyectos que más se construyen, todos terminados: el circuito, el
firmware y un [World](/docs/es/worlds/overview/) con el prototipo sobre una mesa.
La placa, la protoboard, los sensores y los cables que contiene son los del
circuito, a tamaño real. El sensor ultrasónico mide el coche que espera en la
barrera, y la barrera sube porque el servo giró. Quita un cable en el lienzo y
la mesa hará lo que haría una real: un servo sin sus 5 V se queda quieto, y un
sensor sin su GND no mide nada.

Abre uno, pulsa **Run** (Ejecutar) y usa los botones de la escena. **Electronics**
(Electrónica) te acerca a la placa. Guarda el proyecto y será tuyo, para
cambiarlo como quieras.

## Calles y coches

### Aparcamiento con barrera

![Un coche rojo espera en la barrera del aparcamiento, junto al Arduino, la protoboard y la LCD](../../../../assets/docs/worlds/place-parking.webp)

[Abrir el proyecto](https://velxio.dev/example/uno-smart-parking-3d).
Arduino Uno, cuatro HC-SR04, un servo, una LCD 16x2 con I2C, dos LEDs.

Un HC-SR04 ve el coche en la entrada, tres vigilan las plazas. La barrera sube
solo cuando hay una plaza libre, y espera hasta que el coche ha pasado antes de
bajar. La LCD dice cuántas plazas quedan.

- **En la escena:** envía coches, haz que un coche aparcado se vaya haciendo clic
  en él, o inicia una hora punta. **Sensors** (Sensores) muestra u oculta lo que
  ve cada HC-SR04.
- **Para cambiar:** la distancia a la que un coche cuenta como esperando
  (`CAR_WAITING`) y como aparcado (`SPACE_TAKEN`).

### Semáforo con botón de cruce

![Dos semáforos en un paso de cebra, un coche de modelo azul espera y dos figuras cruzan, junto al Arduino](../../../../assets/docs/worlds/place-crossing.webp)

[Abrir el proyecto](https://velxio.dev/example/uno-traffic-light-crossing-3d).
Arduino Uno, cinco LEDs, un pulsador, un HC-SR04.

Los coches tienen verde hasta que alguien pulsa el botón. Entonces el programa
espera un momento sin ningún coche cerca, nunca más de doce segundos, detiene
los coches y deja cruzar a las personas.

- **En la escena:** envía personas y coches, pulsa el botón tú mismo, o envía a
  alguien con prisa que no mire el semáforo.
- **Para cambiar:** `CAR_NEAR`, lo cerca que tiene que estar un coche para contar,
  y `LONGEST_WAIT`, lo máximo que esperan las personas después de pulsar el
  botón.

### Sensor de aparcamiento de garaje

![Un coche de modelo azul entra marcha atrás en un garaje de madera contrachapada con el sensor de distancia y tres LEDs en su pared trasera](../../../../assets/docs/worlds/place-garage.webp)

[Abrir el proyecto](https://velxio.dev/example/uno-garage-parking-sensor-3d).
Arduino Uno, un HC-SR04, tres LEDs, un zumbador.

El HC-SR04 de la pared trasera mide a qué distancia está el coche. La luz pasa
de verde a amarilla y a roja, y el zumbador pita más rápido a medida que el
coche se acerca.

- **En la escena:** mete el coche con las teclas de flecha, con los dos pedales o
  arrastrándolo, y páralo en la línea. **Follow the light** (Seguir la luz)
  conduce por ti.
- **Para cambiar:** `SLOW_DOWN` y `STOP`, las distancias de la luz amarilla y la
  roja, y `BEEP_FAST` y `BEEP_SLOW`, cada cuánto pita el zumbador.

### Farolas

![Casas de cartón al atardecer con tres farolas, la del centro encendida sobre una figura en la acera, junto al Arduino](../../../../assets/docs/worlds/place-lamps.webp)

[Abrir el proyecto](https://velxio.dev/example/uno-street-lamps-3d).
Arduino Uno, tres LEDs, un sensor de luz, un sensor PIR.

De día las tres farolas están apagadas. Cuando oscurece, se enciende la del
centro, y las tres lo hacen durante unos segundos cuando alguien pasa.

- **En la escena:** se abre al anochecer. Manda a alguien a pasear y las tres
  farolas se encienden para esa persona. Mueve el sol hasta el mediodía y las
  farolas siguen apagadas, pase quien pase. Quita el cable del pin 9 y, de noche,
  la gente tropieza con la caja de la acera. Un medidor compara la energía con la
  de farolas que nunca se apagan.
- **Para cambiar:** `DARK`, a partir de dónde es de noche (vuelve a ser de día
  150 por debajo), y `STAY_ON`, cuánto tiempo siguen encendidas las farolas
  después del último movimiento.

## Casa

### Sala de estar inteligente

![Una maqueta de una sala de estar con una lámpara encendida, la persiana en su servo y el ventilador en la pared, junto al ESP32 y su OLED](../../../../assets/docs/worlds/place-room.webp)

[Abrir el proyecto](https://velxio.dev/example/esp32-smart-room-3d).
ESP32, un sensor PIR, un sensor de luz, un DHT22, dos LEDs, un servo, un
ventilador detrás de un transistor, un OLED.

Las luces se encienden solo cuando está oscuro y hay alguien, y el ventilador
gira solo cuando hace calor y hay alguien: saca el aire caliente. La persiana se
cierra cuando el sol es fuerte, también en una habitación vacía. El panel compara
el consumo de las luces y del ventilador con el de una habitación en la que
permanecen encendidos.

- **En la escena:** haz entrar y salir a alguien, mueve el sol, enciende la
  calefacción o deja que la persona duerma: un PIR ve movimiento, no personas.
- **Para cambiar:** `EMPTY_AFTER`, el tiempo sin movimiento hasta que se apagan
  las luces, y `DARK`, a partir de dónde hacen falta las luces (`NOT_DARK`, donde
  ya no hacen falta, lo sigue).

### Ventilador con termostato

![Una caja transparente con dos bombillas, un termómetro y un ventilador, junto al Arduino, un mando y una LCD](../../../../assets/docs/worlds/place-fan.webp)

[Abrir el proyecto](https://velxio.dev/example/uno-temperature-fan-3d).
Arduino Uno, un DHT22, un potenciómetro, un ventilador detrás de un MOSFET, una
LCD 16x2 con I2C, un LED.

Dos bombillas calientan el aire de una caja transparente, y el mando fija la
temperatura que quieres en ella. Cuanto más caliente está la caja, más rápido
sopla el ventilador hacia fuera, y cerca del objetivo se detiene.

- **En la escena:** gira el mando con el ratón, enciende cada bombilla o cambia
  la temperatura que hace fuera. Un ventilador no genera frío: en un día
  caluroso mete el calor.
- **Para cambiar:** `START` y `FULL`, cuántos grados de más hacen arrancar el
  ventilador y lo llevan a velocidad máxima.

### Alarma de gas e incendio

![Una bombona de gas, una tubería de cobre con una válvula girada por un servo, un quemador y un extractor, junto al Arduino](../../../../assets/docs/worlds/place-kitchen.webp)

[Abrir el proyecto](https://velxio.dev/example/uno-gas-fire-kitchen-3d).
Arduino Uno, un sensor de gas, un sensor de llama, un servo, un ventilador
detrás de un MOSFET, un zumbador, dos LEDs.

Cuando hay gas, el servo cierra la válvula, el ventilador despeja el aire y suena
el zumbador. El gas vuelve solo cuando el aire ha estado limpio durante un rato.

- **En la escena:** deja salir gas sin llama, enciende la cocina o prende fuego a
  un paño, y compara lo que leen los dos sensores.
- **Para cambiar:** `GAS_ALARM` y `FIRE_ALARM`, y mira qué pasa cuando están
  demasiado cerca del valor normal.

Es una lección sobre sensores. El gas real necesita un detector homologado.

### Cerradura de puerta con teclado

![Una caja de madera con un reloj de bolsillo detrás de su ventana, un servo sujeta el cerrojo de la puerta, junto al teclado y la LCD](../../../../assets/docs/worlds/place-door.webp)

[Abrir el proyecto](https://velxio.dev/example/uno-keypad-door-lock-3d).
Arduino Uno, un teclado 4x4, una LCD 16x2 con I2C, un servo, dos LEDs, un
zumbador.

Los cuatro dígitos correctos retiran el cerrojo de la caja durante cinco segundos.
Tras tres códigos erróneos, la cerradura se niega a abrir durante un rato.

- **En la escena:** haz clic en las teclas y empuja la puerta. El código está en
  la nota amarilla. Un desconocido prueba los códigos más habituales.
- **Para cambiar:** `CODE`, en el sketch y en `world/main.js`, `OPEN_TIME`,
  cuánto tiempo permanece retirado el cerrojo, y `MOST_WRONG`, cuántos códigos
  erróneos hacen falta para que la cerradura se niegue.

### Alarma nocturna

![Una maqueta de casa cortada, una figura en su puerta frente al HC-SR04 y un LED rojo encendido encima, junto al ESP32](../../../../assets/docs/worlds/place-alarm.webp)

[Abrir el proyecto](https://velxio.dev/example/esp32-night-alarm-3d).
ESP32, un sensor PIR, un HC-SR04, un pulsador, dos LEDs, un zumbador.

El botón activa la alarma y deja cinco segundos para salir. Después, el HC-SR04
vigila la puerta principal y el sensor PIR, la sala de estar. Quien entra por la
puerta tiene cinco segundos para pulsar el botón, porque puede ser el dueño. Quien
se mueve en la sala de estar ha entrado por otro lado, y la sirena suena al
instante.

- **En la escena:** envía a un ladrón por la puerta o por la ventana, y trae a
  casa al dueño. Pulsa el botón mientras el dueño está fuera, envía a un ladrón y
  mira cómo se lleva el diamante.
- **Para cambiar:** `EXIT_TIME` y `ENTRY_TIME`, el tiempo para salir y para pulsar
  el botón, e `IN_THE_DOOR`, lo cerca que tiene que estar alguien para contar.

### Papelera inteligente

![Una papelera con la tapa abierta levantada por un servo, una bola de papel cae dentro](../../../../assets/docs/worlds/place-bin.webp)

[Abrir el proyecto](https://velxio.dev/example/uno-smart-bin-3d).
Arduino Uno, dos HC-SR04, un servo, un pulsador, un zumbador, dos LEDs.

Un HC-SR04 en el frontal ve a quien se acerca y el servo levanta la tapa. El
otro, bajo la tapa, mide hasta dónde llega el papel. Cuando la papelera está
llena, la tapa permanece cerrada.

- **En la escena:** tira papel con los botones o arrastra tú mismo una bola sobre
  la papelera. Cuando la tapa no se abre, la bola se queda en la mesa hasta que
  vacías la papelera.
- **Para cambiar:** `SOMEBODY`, la distancia que abre la tapa, y `BIN_FULL`.

### Radar

![Un sensor de distancia gira sobre un servo por encima de una escala impresa en la mesa, con una taza, una lata y una caja alrededor](../../../../assets/docs/worlds/place-radar.webp)

[Abrir el proyecto](https://velxio.dev/example/esp32-radar-3d).
ESP32, un HC-SR04 sobre un servo, un OLED, un LED, un zumbador.

El servo gira el HC-SR04 de un lado a otro y el OLED dibuja lo que encuentra. A
menos de 7 cm, el LED y el zumbador dan la alarma.

- **En la escena:** arrastra la taza, la caja y la lata sobre el papel y compara
  su escala con la pantalla, o deja que los coches de juguete se acerquen a
  escondidas al radar. Solo sabe lo que atraviesa su haz.
- **Para cambiar:** `TOO_NEAR`, el tamaño de los pasos (`STEP`) y cuánto tiempo
  tiene el servo para cada uno (`SETTLE`).

## Agua y plantas

### Invernadero

![Un invernadero de maqueta con tomateras, su techo levantado por un servo, una bomba en un tarro de agua y el ESP32](../../../../assets/docs/worlds/place-farm.webp)

[Abrir el proyecto](https://velxio.dev/example/esp32-smart-farm-3d).
ESP32, un sensor de humedad del suelo, un DHT22, una bomba detrás de un
transistor, un servo, un OLED, un LED.

La bomba riega el bancal cuando el suelo está seco, y el servo abre el techo
cuando el aire está caliente.

- **En la escena:** mueve el sol hasta un mediodía caluroso, deja que llueva a
  través del techo abierto o riega a mano. Las plantas sin agua se marchitan y se
  secan, un bancal inundado las ahoga, y ningún tomate madura en un invernadero
  demasiado caliente.
- **Para cambiar:** `START_WATER` y `STOP_WATER`. Acércalos y mira con qué
  frecuencia arranca la bomba. Después quita el cable amarillo del sensor de
  humedad del suelo: el programa descubre que la tierra no se moja más y detiene
  la bomba por sí solo.

### Depósito de agua

![Un depósito transparente sobre una caja de madera, una manguera desde la bomba del pozo y tres LEDs que indican lleno, bien y bajo](../../../../assets/docs/worlds/place-tank.webp)

[Abrir el proyecto](https://velxio.dev/example/esp32-water-tank-3d).
ESP32, un HC-SR04, una bomba detrás de un transistor, tres LEDs, un pulsador, un
zumbador.

El HC-SR04 mira hacia abajo, al agua, y el programa llena el depósito entre dos
límites. Cuando la bomba gira y el agua no sube, se detiene, hace sonar el
zumbador y espera al botón.

- **En la escena:** abre el grifo, o seca el pozo y mira cómo la alarma espera al
  botón.
- **Para cambiar:** `START_FILL` y `STOP_FILL`, y cuánto tiempo tiene la bomba
  para hacer subir el agua (`MUST_RISE_IN`).

## Cómo se escribe un prototipo

`world.html` es corto: carga la escena. Los archivos de la escena están en la
carpeta `world/`, un archivo pequeño para cada cosa. Las piezas que comparten
todos estos proyectos están en `world/bench/`, y puedes dejarlas como están.

| Archivo | Qué contiene |
| --- | --- |
| `sketch.ino` | El firmware. No sabe nada de la escena |
| `world/main.js` | El primero que hay que leer: los nombres de las piezas, dónde está cada una, los botones y qué ocurre en cada paso |
| Los demás en `world/` | Las cosas de esta escena, una en cada archivo: `tank.js` es el depósito, `car.js` el coche |
| `world/bench/bench.js` | Coloca en la mesa la placa, la protoboard, las piezas y los cables del circuito |
| `world/bench/circuit.js` | Lo que el circuito dice y oye, según los nombres de las piezas en el lienzo |
| `world/bench/parts.js` | Los modelos de las piezas reales, por nombre |
| `world/bench/stage.js`, `world/bench/panel.js` | La cámara y la luz; los botones y los números sobre la escena |

No colocas ningún cable a mano. `main.js` indica dónde están la placa, la
protoboard y los sensores, y `bench.js` lee el circuito de tu lienzo y los
conecta. Cambia el circuito y la mesa lo sigue. Esto es del aparcamiento:

```js
const bench = await createBench(stage, {
  y: 6,                                     // the top of the table
  places: {
    board: { x: -203, z: -10 },
    breadboard: { x: -106, z: -10 },
    lcd: { x: -160, z: -92, turn: -30 },
    sonar1: { x: 92, z: -96 },
  },
});
```

`lcd` y `sonar1` son los nombres de las piezas en el lienzo. Todo está en
milímetros desde el centro de la mesa: `x` hacia la derecha, `z` hacia ti, `y`
hacia arriba. `turn` está en grados. Una pieza sin sitio propio va en la
protoboard si se puede enchufar, y al lado si no.

Si llevas la escena a un circuito tuyo, donde las piezas tienen otros nombres,
cámbialos al principio de `main.js`. Cuando falta una pieza, el panel de la
escena dice cuál.

Cómo se comunica un World con el circuito está en
[Escribe tu propio World](/docs/es/worlds/write-your-own/).

## Pide uno a Velxio AI

En [**Auto**](/docs/es/ai/agent-mode/), di lo que necesitas, por ejemplo *un aparcamiento con barrera y un
Arduino Uno*. Velxio AI parte del proyecto terminado: trae el circuito y su
programa, y te dice que hay un World para él.

El World llega cuando tú quieras. Di *en 3D* en tu petición, o *añade el World
en 3D* más tarde, y la escena se añade al circuito de tu lienzo, que se queda
como está.

También puedes pedir cambios en la escena: di lo que quieres ver y editará el
único archivo que lo contiene.
