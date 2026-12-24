---
title: Motores y sensores
description: Qué lee un World del circuito, qué escribe de vuelta en los sensores y el firmware que controla un robot con cada driver.
sidebar:
  order: 3
---

El World nunca ejecuta tu código ni toca un pin directamente. Lee lo que acciona el circuito y escribe lo que medirían los sensores, de modo que el firmware es el mismo código que se ejecuta en el robot real.

## Qué lee el World

| Pieza                                    | Valor que obtiene el World                                          |
| --------------------------------------- | ------------------------------------------------------------- |
| Motor de CC, motorreductor con encoder  | `drive`, de -1 a 1: el ciclo de trabajo del motor, el signo = dirección |
| Servo                                   | `angle`, de 0 a 180 grados                                     |
| LED                                     | `on` (verdadero cuando está encendido) y `brightness`, de 0 a 1 (sigue al PWM)   |
| LED RGB                                 | `red`, `green` y `blue`, de 0 a 1 cada uno (sigue al PWM)          |
| Zumbador, zumbadores Grove              | `on` (verdadero mientras suena) y `frequency`, el tono en Hz  |
| Relé                                    | `on` (verdadero mientras su bobina está excitada)                       |
| Motor paso a paso                       | `turns` del eje desde que comenzó el programa, positivo en sentido horario |
| Joystick, interruptor deslizante        | dónde lo mantiene la persona: `x` e `y` de -1 a 1, `value` 0 o 1 |
| LCD 16x2 y 20x4, OLED, TFT, papel electrónico   | la imagen de la pantalla, para ponerla en una maqueta o un cartel        |

El drive de un motor se lee a través de lo que lo acciona: un L293D, un transistor o MOSFET, el driver integrado de una placa (las placas Romeo) o un pin conectado directamente al motor. Un lado del robot sigue el drive medio de sus motores, con un poco de inercia (unos 80 ms) y una pequeña zona muerta, como una caja reductora real.

Un LED, un zumbador o una pantalla no mueve nada, pero un World que escribas tú mismo puede mostrarlo: un semáforo en un cruce, una sirena sobre una puerta, el número de plazas libres en la entrada de un estacionamiento. Los [lugares](/docs/es/worlds/places/) de la galería hacen las tres cosas.

## Qué escribe el World

| Pieza                                   | Valores                                                     | Cómo lo lee el firmware                                     |
| -------------------------------------- | ---------------------------------------------------------- | ------------------------------------------------------------- |
| Seguidor de línea DFRobot Gravity (SEN0017) | reflectancia de 0 a 1, `black`                                | `digitalRead(pin) == LOW` sobre la cinta negra                 |
| DFRobot URM09, modo Trig (SEN0388)     | distancia, de 2 a 500 cm                                      | un pin: un disparo de 10 us y luego `pulseIn(pin, HIGH) / 58.0`    |
| DFRobot URM37 V5.0, modo PWM           | distancia, de 2 a 500 cm                                      | lleva COMP/TRIG a nivel bajo y luego `pulseIn(ECHO, LOW) / 50`            |
| HC-SR04                                | distancia, de 2 a 400 cm                                      | TRIG en alto 10 us y luego `pulseIn(ECHO, HIGH) / 58.0`          |
| Sensor de distancia por infrarrojos Grove, 80 cm         | distancia, de 10 a 80 cm                                      | `analogRead`: más lejos es menos voltios                          |
| Sensor de movimiento PIR (HC-SR501)           | alguien se mueve                                             | `digitalRead`: HIGH durante 3 segundos después del último movimiento     |
| Módulo sensor de luz (LDR)              | luz en lux, de 0 a 1000                                    | `analogRead` en AO: más luz es menos voltios                 |
| DHT22, Grove DHT11                     | temperatura en grados Celsius, humedad en %                      | la biblioteca DHT, una vez cada 2 segundos                         |
| DS18B20                                | temperatura en grados Celsius, de -55 a 125                         | la biblioteca DallasTemperature                                 |
| Sensor de temperatura NTC                 | temperatura en grados Celsius, de -40 a 125                         | `analogRead`: más calor es menos voltios                           |
| Humedad del suelo (Grove, DFRobot)         | humedad en %, de 0 en seco a 100 en agua                       | `analogRead`: más húmedo es más voltios en el de Grove y menos en el de DFRobot |
| Sensor de gas (MQ-2, normal y Grove)     | nivel de gas de 0 a 1023, o ppm en el de Grove               | `analogRead`: más gas es más voltios                          |
| Sensor de llama                           | intensidad, de 0 sin llama a 1023 con una llama justo delante       | `analogRead` en AOUT: una llama es menos voltios                  |
| Sensor de agua Grove                     | cuánto está mojado, en %                                | `analogRead`: más mojado es menos voltios                           |
| Lector RFID RC522                      | si hay una tarjeta encima o no, y cuál de las cuatro                     | la biblioteca MFRC522                                           |
| Lector RFID Grove de 125 kHz              | el número de una tarjeta que pasa                           | el puerto serie del lector                                 |
| MPU6050                                | aceleración en g, rotación en grados por segundo          | I2C, como en el chip real                                       |

En un robot, los sensores de distancia miran de frente desde el parachoques, con un cono estrecho de unos 12 grados por cada lado, y los sensores de línea muestrean la alfombrilla (o la rampa) justo debajo de ellos. En un World propio, tú decides qué mide cada uno.

Un World también puede pulsar los **botones pulsadores** del circuito y las teclas de un **teclado de membrana**: el programa los lee como si hubieras hecho clic en ellos en el lienzo.

## Controlar un robot: el lado del firmware

El signo del drive decide la dirección. Si un lado funciona al revés en el World, corrige el firmware o marca **Reverse** (Invertir) para ese lado en el [editor de escena](/docs/es/worlds/scene-editor/).

### L293D (cualquier placa)

Canal 1: EN1 (PWM) con IN1 e IN2, salidas OUT1 y OUT2. Canal 2: EN2 con IN3 e IN4. IN1 en HIGH e IN2 en LOW es un drive positivo, y el ciclo de trabajo en EN1 fija la velocidad.

```cpp
// Arduino Uno: left motor on channel 1, right motor on channel 2
const int EN_L = 5, IN1 = 4, IN2 = 7;
const int EN_R = 6, IN3 = 8, IN4 = 12;

void side(int en, int a, int b, int speed) {   // speed -255..255
  digitalWrite(a, speed >= 0 ? HIGH : LOW);
  digitalWrite(b, speed >= 0 ? LOW : HIGH);
  analogWrite(en, min(abs(speed), 255));
}

void drive(int left, int right) {
  side(EN_L, IN1, IN2, left);
  side(EN_R, IN3, IN4, right);
}
```

### DFRobot Romeo BLE y Romeo BLE mini

M1: dirección D4, PWM D5. M2: dirección D7, PWM D6. Conecta cada motor a los terminales M1+/M1- o M2+/M2- de la placa.

```cpp
void side(int dirPin, int pwmPin, int speed) {
  digitalWrite(dirPin, speed >= 0 ? HIGH : LOW);
  analogWrite(pwmPin, min(abs(speed), 255));
}
void drive(int left, int right) { side(4, 5, left); side(7, 6, right); }   // M1 left, M2 right
```

La biblioteca DFMobile de DFRobot (usada por los ejemplos de Devastator) lleva el pin de dirección a LOW para avanzar con `Robot.Direction(LOW, HIGH)`, así que un robot que la use necesita **Reverse** en ambos lados.

### DFRobot Romeo ESP32-S3

Cuatro drivers DRV8876 en modo PH/EN. M1 EN 12 / PH 13, M2 14 / 21, M3 9 / 10, M4 47 / 11. PH en HIGH es hacia delante.

```cpp
const int EN[4] = { 12, 14, 9, 47 }, PH[4] = { 13, 21, 10, 11 };
void motor(int i, int speed) {
  digitalWrite(PH[i], speed >= 0 ? HIGH : LOW);
  analogWrite(EN[i], min(abs(speed), 255));
}
void drive(int left, int right) { motor(0, left); motor(2, left); motor(1, right); motor(3, right); }
```

### Transistor o MOSFET

Solo una dirección: el ciclo de trabajo en el pin de puerta es el drive.

## Comportamientos

Un seguidor de línea de tres sensores:

```cpp
bool L = digitalRead(LINE_L) == LOW, C = digitalRead(LINE_C) == LOW, R = digitalRead(LINE_R) == LOW;
if (C && !L && !R) drive(150, 150);        // on the line
else if (L)        drive(40, 170);         // tape on the left: turn left
else if (R)        drive(170, 40);         // tape on the right: turn right
else               drive(-80, 80);         // lost: spin and look for it
```

Un evitador de obstáculos avanza y, por debajo de 20 a 35 cm, se detiene, retrocede y gira hacia el lado con más espacio (un sonar montado en un servo puede mirar primero a 0 y 180 grados). Lee el sonar cada 50 a 100 ms y nunca bloquees durante mucho tiempo en `loop()`.

Con el drive al máximo, un robot 2WD alcanza 0.55 m/s, uno 4WD 0.61 m/s y el tanque 0.36 m/s. Para un seguidor de línea sobre una cinta de 22 mm, de 120 a 170 sobre 255 lo mantiene en la línea.
