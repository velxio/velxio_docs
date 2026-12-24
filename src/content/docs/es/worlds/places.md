---
title: Lugares de la vida cotidiana
description: Proyectos terminados con un circuito, su firmware y una escena 3D que el circuito controla. Abre uno, pulsa Run y conviértelo en el tuyo.
sidebar:
  order: 1.5
---

Estos son los proyectos que la gente construye más, cada uno terminado: el circuito, el firmware y un [World](/docs/es/worlds/overview/) donde funciona. El sensor ultrasónico del circuito mide el auto que espera en la barrera, y la barrera sube porque el servo del circuito giró. Corta un cable en el lienzo y también deja de funcionar en la escena.

Abre uno, pulsa **Run** (Ejecutar) y usa los botones de la escena. Guárdalo y será un proyecto tuyo, para cambiarlo como quieras.

## Calles y autos

### Estacionamiento inteligente

![Un auto espera en la barrera del estacionamiento, bajo el cartel que cuenta las plazas libres](../../../../assets/docs/worlds/place-parking.webp)

[Abrir el proyecto](https://velxio.dev/example/uno-smart-parking-3d).
Arduino Uno, cuatro HC-SR04, un servo, una LCD 16x2 con I2C, dos LEDs.

Un HC-SR04 ve el auto en la entrada, tres vigilan las plazas. La barrera sube solo cuando hay una plaza libre, y espera a que el auto haya pasado antes de bajar. La LCD dice cuántas plazas quedan.

- **En la escena:** envía autos, haz clic en uno estacionado para que se vaya, o inicia una hora punta. **Sensors** (Sensores) muestra u oculta lo que ve cada HC-SR04.
- **Para cambiar:** la distancia a la que un auto cuenta como esperando (`CAR_WAITING`) y como estacionado (`SPACE_TAKEN`).

### Semáforo con botón de cruce

![Unas personas cruzan por el paso de cebra mientras un auto espera en el semáforo rojo](../../../../assets/docs/worlds/place-crossing.webp)

[Abrir el proyecto](https://velxio.dev/example/uno-traffic-light-crossing-3d).
Arduino Uno, cinco LEDs, un pulsador, un HC-SR04.

Tres LEDs son el semáforo de los autos y dos el de las personas. Alguien pulsa el botón, el programa busca un momento sin autos, los detiene y deja pasar a las personas, y la luz verde parpadea antes de terminar.

- **En la escena:** envía personas y autos, o a alguien con prisa que no mira el semáforo.
- **Para cambiar:** todos los tiempos del semáforo están al principio del sketch (`WALK_TIME`, `YELLOW_TIME`, `LONGEST_WAIT`).

### Sensor de estacionamiento para el garaje

![Un auto entra marcha atrás en el garaje hacia el sensor de distancia y las tres lámparas de la pared](../../../../assets/docs/worlds/place-garage.webp)

[Abrir el proyecto](https://velxio.dev/example/uno-garage-parking-sensor-3d).
Arduino Uno, un HC-SR04, tres LEDs, un zumbador.

El HC-SR04 de la pared del fondo mide a qué distancia está el auto. La luz pasa de verde a amarilla y a roja, y el zumbador pita más rápido a medida que el auto se acerca.

- **En la escena:** conduce el auto con las flechas del teclado, con los dos pedales o arrastrándolo, y detente en la línea. **Follow the light** (Seguir la luz) conduce por ti.
- **Para cambiar:** `SLOW_DOWN` y `STOP`, las distancias de la luz amarilla y la roja, y la velocidad a la que pita el zumbador.

### Farolas

![Tres farolas encendidas al anochecer mientras alguien pasa junto a las casas](../../../../assets/docs/worlds/place-lamps.webp)

[Abrir el proyecto](https://velxio.dev/example/uno-street-lamps-3d).
Arduino Uno, un sensor de luz, un sensor PIR, tres LEDs.

De día las farolas están apagadas, de noche una brilla, y las tres cuando alguien pasa. Es un buen primer proyecto: el sketch es corto, y el World muestra por qué importa, porque a oscuras la gente tropieza con la caja de la acera.

- **En la escena:** mueve el sol desde el mediodía hasta la noche y envía a alguien a dar un paseo.
- **Para cambiar:** `DARK` y `BRIGHT`. El sensor da un número más alto cuando hay menos luz.

## Casa y jardín

### Habitación inteligente

![Un salón con sus lámparas, la persiana, el ventilador y la pantalla en la pared](../../../../assets/docs/worlds/place-room.webp)

[Abrir el proyecto](https://velxio.dev/example/esp32-smart-room-3d).
ESP32, un sensor PIR, un sensor de luz, un DHT22, dos LEDs, un servo, un ventilador detrás de un transistor, un OLED.

Las lámparas solo brillan cuando está oscuro y hay alguien, y el ventilador solo gira cuando hace calor y hay alguien. La persiana se cierra cuando el sol es fuerte, también en una habitación vacía. Un medidor compara la energía con la de una habitación donde todo permanece encendido.

- **En la escena:** haz entrar y salir a alguien, mueve el sol, enciende la calefacción o deja que la persona duerma: un PIR ve movimiento, no personas.
- **Para cambiar:** `EMPTY_AFTER`, el tiempo sin movimiento hasta que se apagan las lámparas, y `DARK` y `NOT_DARK`, los dos límites de luz para las lámparas.

### Ventilador del aula

![Un aula con sus alumnos, el ventilador en la pared y el termómetro](../../../../assets/docs/worlds/place-fan.webp)

[Abrir el proyecto](https://velxio.dev/example/uno-temperature-fan-3d).
Arduino Uno, un DHT22, un potenciómetro, un ventilador detrás de un MOSFET, una LCD 16x2 con I2C, un LED.

El mando fija la temperatura que quieres. Cuanto más caliente está el aula, más rápido gira el ventilador de la ventana, y cerca del objetivo se detiene.

- **En la escena:** empieza y termina la clase, deja entrar el sol o cambia el calor que hace fuera. Un ventilador no enfría: en un día caluroso mete el calor de fuera.
- **Para cambiar:** gira el mando en el lienzo o cambia `START` y `FULL`, cuántos grados de más de calor ponen en marcha el ventilador y lo llevan a velocidad máxima.

### Cocina con alarma de gas e incendio

![Una cocina con la bombona de gas, la válvula, el fogón, el ventilador y la alarma](../../../../assets/docs/worlds/place-kitchen.webp)

[Abrir el proyecto](https://velxio.dev/example/uno-gas-fire-kitchen-3d).
Arduino Uno, un sensor de gas, un sensor de llama, un servo, un ventilador detrás de un MOSFET, un zumbador, dos LEDs.

Cuando hay gas, el servo cierra la válvula, el ventilador saca el aire y suena el zumbador. El gas vuelve solo cuando el aire ha estado limpio durante un tiempo.

- **En la escena:** deja salir gas sin llama, enciende el fogón o prende fuego a un paño, y compara lo que leen los dos sensores.
- **Para cambiar:** `GAS_ALARM` y `FIRE_ALARM`, y mira qué pasa cuando están demasiado cerca del valor normal.

Es una lección sobre sensores. El gas real necesita un detector certificado.

### Alarma nocturna

![Una casa de noche, un ladrón que sale por la ventana y la lámpara roja de la alarma](../../../../assets/docs/worlds/place-alarm.webp)

[Abrir el proyecto](https://velxio.dev/example/esp32-night-alarm-3d).
ESP32, un sensor PIR, un HC-SR04, un pulsador, un zumbador, dos LEDs.

El botón arma la alarma y da cinco segundos para salir. Después, el HC-SR04 vigila la puerta principal y el PIR el salón.

- **En la escena:** envía a un ladrón por la puerta o por la ventana, o trae a casa al dueño, que tiene cinco segundos para pulsar el botón.
- **Para cambiar:** `EXIT_TIME` y `ENTRY_TIME`.

### Cerradura de puerta con teclado

![Un visitante teclea el código en el teclado junto a la puerta](../../../../assets/docs/worlds/place-door.webp)

[Abrir el proyecto](https://velxio.dev/example/uno-keypad-door-lock-3d).
Arduino Uno, un teclado 4x4, una LCD 16x2 con I2C, un servo, dos LEDs, un zumbador.

Los cuatro dígitos correctos abren el cerrojo durante cinco segundos. Tras tres códigos incorrectos, la cerradura se niega a abrir durante un tiempo.

- **En la escena:** haz clic en las teclas de la pared, o escribe en tu teclado, y empuja la puerta. Un desconocido prueba los códigos que más le gustan a la gente.
- **Para cambiar:** `CODE`, el tiempo que el cerrojo permanece abierto, y lo que hacen tres códigos incorrectos. El amigo de la escena escribe el código antiguo hasta que cambies también `FRIEND_CODE` en `world/main.js`.

### Basurero inteligente

![La tapa del basurero se abre cuando alguien se acerca con basura](../../../../assets/docs/worlds/place-bin.webp)

[Abrir el proyecto](https://velxio.dev/example/uno-smart-bin-3d).
Arduino Uno, dos HC-SR04, un servo, un pulsador, un zumbador, dos LEDs.

Un HC-SR04 en el frontal ve quién se acerca y el servo levanta la tapa. El otro, bajo la tapa, mide qué altura alcanza la basura. Cuando el basurero está lleno, la tapa permanece cerrada.

- **En la escena:** envía personas con basura. Cuando la tapa no se abre, la tiran al suelo, hasta que alguien vacía el basurero.
- **Para cambiar:** `SOMEBODY`, la distancia que abre la tapa, y `BIN_FULL`.

### Radar

![El sensor barre el campo y la pantalla dibuja lo que encuentra](../../../../assets/docs/worlds/place-radar.webp)

[Abrir el proyecto](https://velxio.dev/example/esp32-radar-3d).
ESP32, un HC-SR04 sobre un servo, un OLED, un LED, un zumbador.

El servo gira el HC-SR04 de un lado a otro y el OLED dibuja lo que encuentra. A menos de un metro, el LED y el zumbador dan la alarma.

- **En la escena:** arrastra la caja, el pato y el avión por el campo, o deja que un gato se acerque sigilosamente al pez. El radar solo sabe lo que atraviesa su haz.
- **Para cambiar:** `TOO_NEAR`, el tamaño de los pasos (`STEP`) y cuánto tiempo tiene el servo para cada uno (`SETTLE`).

## Agua y plantas

### Invernadero

![El invernadero con sus plantas, la bomba, el tanque de agua y la pantalla](../../../../assets/docs/worlds/place-farm.webp)

[Abrir el proyecto](https://velxio.dev/example/esp32-smart-farm-3d).
ESP32, un sensor de humedad del suelo, un DHT22, una bomba detrás de un transistor, un servo, un OLED, un LED.

La bomba riega el bancal cuando el suelo está seco, y el servo abre el techo cuando el aire está caliente.

- **En la escena:** lleva el sol a un mediodía caluroso, deja que llueva a través del techo abierto o riega a mano. Las plantas sin agua se marchitan y se secan, y un bancal inundado las ahoga.
- **Para cambiar:** `START_WATER` y `STOP_WATER`. Acércalos y observa con qué frecuencia se pone en marcha la bomba.

### Tanque de agua

![El tanque de agua sobre su torre, la bomba en el pozo y el panel con tres lámparas](../../../../assets/docs/worlds/place-tank.webp)

[Abrir el proyecto](https://velxio.dev/example/esp32-water-tank-3d).
ESP32, un HC-SR04, una bomba detrás de un transistor, tres LEDs, un pulsador, un zumbador.

El HC-SR04 mira hacia abajo, al agua, y el programa llena el tanque entre dos límites. Cuando la bomba gira y el agua no sube, se detiene, hace sonar el zumbador y espera a que pulsen el botón.

- **En la escena:** abre el grifo del jardín o seca el pozo.
- **Para cambiar:** `START_FILL` y `STOP_FILL`, y cuánto tiempo tiene la bomba para hacer subir el agua (`MUST_RISE_IN`).

## Cómo se escribe un lugar

El World de cada proyecto es una carpeta. `world.html` es corto, y el resto está en `world/`, un archivo pequeño para cada cosa:

| Archivo | Qué contiene |
| --- | --- |
| `sketch.ino` | El firmware. No sabe nada de la escena |
| `world.html` | La página: unas pocas líneas que cargan `world/main.js` |
| `world/main.js` | Los nombres de las piezas, la escena, sus botones y lo que ocurre en cada paso |
| `world/circuit.js` | Las piezas del circuito, por sus nombres en el lienzo |
| `world/stage.js` | La cámara, la luz y el suelo |
| `world/panel.js` | Los botones y los números sobre la escena |
| Los demás | Una cosa cada uno: `barrier.js`, `car.js`, `lamp.js`, `water.js`, `person.js` |

Al principio de `main.js` están los nombres de las piezas, los mismos que en el lienzo:

```js
const SONAR_GATE = 'sonarGate';
const SERVO = 'barrier';
const LED_FREE = 'ledFree', LED_FULL = 'ledFull';
```

Si llevas la escena a un circuito tuyo, donde las piezas tienen otros nombres, cámbialos ahí. Cuando falta una pieza, el panel de la escena dice cuál.

Cómo se comunica un World con el circuito está en
[Escribe tu propio World](/docs/es/worlds/write-your-own/).

## Pide uno a Velxio AI

En [**Auto**](/docs/es/ai/agent-mode/), di lo que necesitas, por ejemplo *un estacionamiento con barrera y un Arduino Uno*. Velxio AI parte del proyecto terminado: trae el circuito y su programa, y te dice que hay un World para él.

El World llega cuando lo pides. Di *en 3D* en tu petición, o *añade el World 3D* más tarde, y la escena se añade al circuito de tu lienzo, que permanece tal como está.

También puedes pedir cambios en la escena: di lo que quieres ver y edita el archivo que lo contiene.
