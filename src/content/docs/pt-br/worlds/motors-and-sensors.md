---
title: Motores e sensores
description: O que um World lê do circuito, o que ele escreve de volta nos sensores e o firmware que controla um robô com cada driver.
sidebar:
  order: 3
---

O World nunca executa seu código e nunca toca diretamente em um pino. Ele lê
o que o circuito aciona e escreve o que os sensores mediriam, então o
firmware é o mesmo código que roda no robô real.

## O que o World lê

| Componente                              | Valor que o World recebe                                      |
| --------------------------------------- | ------------------------------------------------------------- |
| Motor DC, motor com redução e encoder   | `drive`, de -1 a 1: o ciclo de trabalho no motor, o sinal indica a direção |
| Servo                                   | `angle`, de 0 a 180 graus                                     |
| LED                                     | `on` (verdadeiro quando aceso) e `brightness`, de 0 a 1 (segue o PWM) |
| LED RGB                                 | `red`, `green` e `blue`, de 0 a 1 cada (seguem o PWM)          |
| Buzzer, buzzers Grove                   | `on` (verdadeiro enquanto emite som) e `frequency`, a altura tonal em Hz |
| Relé                                    | `on` (verdadeiro enquanto a bobina está energizada)           |
| Motor de passo                          | `turns` do eixo desde o início do programa, positivo no sentido horário |
| Joystick, chave deslizante              | posição em que a pessoa o mantém: `x` e `y` de -1 a 1, `value` 0 ou 1 |
| LCD 16x2 e 20x4, OLED, TFT, e-paper     | a imagem na tela, para colocar em um modelo ou em um letreiro  |

O acionamento de um motor é lido por meio de qualquer coisa que o acione: um L293D, um transistor ou MOSFET, o driver integrado de uma placa (as placas Romeo) ou um pino ligado diretamente ao motor. Cada lado do robô segue o acionamento médio de seus motores, com um pouco de inércia (cerca de 80 ms) e uma pequena zona morta, como em uma caixa de engrenagens real.

Um LED, um buzzer ou uma tela não movem nada, mas um World que você mesmo escreve pode exibir isso: um semáforo em um cruzamento, uma sirene sobre uma porta, o número de vagas livres na entrada de um estacionamento. Os
[lugares](/docs/pt-br/worlds/places/) da galeria fazem as três coisas.

## O que o World escreve

| Componente                             | Valores                                                     | Como o firmware faz a leitura                                  |
| -------------------------------------- | ---------------------------------------------------------- | ------------------------------------------------------------- |
| Seguidor de linha DFRobot Gravity (SEN0017) | reflectância de 0 a 1, `black`                             | `digitalRead(pin) == LOW` sobre a fita preta                   |
| DFRobot URM09, modo Trig (SEN0388)     | distância, 2 a 500 cm                                      | um pino: um disparo de 10 us, depois `pulseIn(pin, HIGH) / 58.0` |
| DFRobot URM37 V5.0, modo PWM           | distância, 2 a 500 cm                                      | coloque COMP/TRIG em LOW, depois `pulseIn(ECHO, LOW) / 50`     |
| HC-SR04                                | distância, 2 a 400 cm                                      | TRIG em HIGH por 10 us, depois `pulseIn(ECHO, HIGH) / 58.0`    |
| Sensor de distância infravermelho Grove, 80 cm | distância, 10 a 80 cm                                      | `analogRead`: mais longe significa menos volts                 |
| Sensor de movimento PIR (HC-SR501)     | alguém se move                                             | `digitalRead`: HIGH por 3 segundos após o último movimento     |
| Módulo sensor de luz (LDR)             | luz em lux, 0 a 1000                                       | `analogRead` em AO: mais luz significa menos volts             |
| DHT22, DHT11 Grove                     | temperatura em Celsius, umidade em %                       | a biblioteca DHT, uma vez a cada 2 segundos                    |
| DS18B20                                | temperatura em Celsius, -55 a 125                          | a biblioteca DallasTemperature                                 |
| Sensor de temperatura NTC              | temperatura em Celsius, -40 a 125                          | `analogRead`: mais quente significa menos volts                |
| Umidade do solo (Grove, DFRobot)       | umidade em %, de 0 seco a 100 na água                      | `analogRead`: mais molhado significa mais volts no Grove e menos no da DFRobot |
| Sensor de gás (MQ-2, comum e Grove)    | nível de gás de 0 a 1023, ou ppm no modelo Grove           | `analogRead`: mais gás significa mais volts                     |
| Sensor de chama                        | intensidade, de 0 sem chama a 1023 com uma chama bem na frente | `analogRead` em AOUT: uma chama significa menos volts          |
| Sensor de água Grove                   | o quanto está molhado, em %                                | `analogRead`: mais molhado significa menos volts               |
| Leitor RFID RC522                      | se há um cartão sobre ele ou não, e qual dos quatro        | a biblioteca MFRC522                                           |
| Leitor RFID Grove de 125 kHz           | o número de um cartão que passa                            | a porta serial do leitor                                       |
| MPU6050                                | aceleração em g, rotação em graus por segundo              | I2C, como no chip real                                         |

Em um robô, os sensores de distância apontam para a frente a partir do para-choque, com um cone estreito de cerca de 12 graus para cada lado, e os sensores de linha amostram o tapete (ou a rampa) logo abaixo deles. Em um World seu, você decide o que cada um mede.

Um World também pode pressionar os **botões de pressão** do circuito e as teclas de um **teclado de membrana**: o programa os lê como se você tivesse clicado neles na tela.

## Controlar um robô: o lado do firmware

O sinal do acionamento decide a direção. Se um lado girar ao contrário no World, corrija o firmware ou marque **Reverse** (Reverso) para esse lado no
[editor de cena](/docs/pt-br/worlds/scene-editor/).

### L293D (qualquer placa)

Canal 1: EN1 (PWM) com IN1 e IN2, saídas OUT1 e OUT2. Canal 2: EN2 com IN3 e IN4. IN1 em HIGH e IN2 em LOW é um acionamento positivo, e o ciclo de trabalho em EN1 define a velocidade.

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

### DFRobot Romeo BLE e Romeo BLE mini

M1: direção D4, PWM D5. M2: direção D7, PWM D6. Conecte cada motor aos terminais M1+/M1- ou M2+/M2- da placa.

```cpp
void side(int dirPin, int pwmPin, int speed) {
  digitalWrite(dirPin, speed >= 0 ? HIGH : LOW);
  analogWrite(pwmPin, min(abs(speed), 255));
}
void drive(int left, int right) { side(4, 5, left); side(7, 6, right); }   // M1 left, M2 right
```

A biblioteca DFMobile da DFRobot (usada nos exemplos do Devastator) coloca o pino de direção em LOW para avançar com `Robot.Direction(LOW, HIGH)`, então um robô que a usa precisa de **Reverse** nos dois lados.

### DFRobot Romeo ESP32-S3

Quatro drivers DRV8876 em modo PH/EN. M1 EN 12 / PH 13, M2 14 / 21, M3 9 / 10, M4 47 / 11. PH em HIGH é avanço.

```cpp
const int EN[4] = { 12, 14, 9, 47 }, PH[4] = { 13, 21, 10, 11 };
void motor(int i, int speed) {
  digitalWrite(PH[i], speed >= 0 ? HIGH : LOW);
  analogWrite(EN[i], min(abs(speed), 255));
}
void drive(int left, int right) { motor(0, left); motor(2, left); motor(1, right); motor(3, right); }
```

### Transistor ou MOSFET

Apenas uma direção: o ciclo de trabalho no pino de gate é o acionamento.

## Comportamentos

Um seguidor de linha com três sensores:

```cpp
bool L = digitalRead(LINE_L) == LOW, C = digitalRead(LINE_C) == LOW, R = digitalRead(LINE_R) == LOW;
if (C && !L && !R) drive(150, 150);        // on the line
else if (L)        drive(40, 170);         // tape on the left: turn left
else if (R)        drive(170, 40);         // tape on the right: turn right
else               drive(-80, 80);         // lost: spin and look for it
```

Um desviador de obstáculos avança e, a menos de 20 a 35 cm, para, recua e vira para o lado com mais espaço (um sonar em um servo pode olhar primeiro para 0 e 180 graus). Leia o sonar a cada 50 a 100 ms e nunca bloqueie por muito tempo em `loop()`.

Com acionamento máximo, um robô 2WD atinge 0,55 m/s, um 4WD 0,61 m/s e o tanque 0,36 m/s. Para um seguidor de linha em uma fita de 22 mm, 120 a 170 de 255 o mantêm na linha.
