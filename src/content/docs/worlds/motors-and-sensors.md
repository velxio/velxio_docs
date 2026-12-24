---
title: Motors and sensors
description: What a World reads from the circuit, what it writes back into the sensors, and firmware that drives a robot with each driver.
sidebar:
  order: 3
---

The World never runs your code and never touches a pin directly. It reads
what the circuit drives and writes what the sensors would measure, so the
firmware is the same code that runs the real robot.

## What the World reads

| Part                                    | Value the World gets                                          |
| --------------------------------------- | ------------------------------------------------------------- |
| DC motor, gear motor with encoder       | `drive`, from -1 to 1: the duty on the motor, sign = direction |
| Servo                                   | `angle`, 0 to 180 degrees                                     |
| LED                                     | `on` (true when lit) and `brightness`, 0 to 1 (follows PWM)   |
| RGB LED                                 | `red`, `green` and `blue`, 0 to 1 each (follows PWM)          |
| Buzzer, Grove buzzers                   | `on` (true while it sounds) and `frequency`, the pitch in Hz  |
| Relay                                   | `on` (true while its coil is pulled in)                       |
| Stepper motor                           | `turns` of the shaft since the program started, clockwise up  |
| Joystick, slide switch                  | where the person holds it: `x` and `y` from -1 to 1, `value` 0 or 1 |
| LCD 16x2 and 20x4, OLED, TFT, e-paper   | the picture on the screen, to put on a model or a sign        |

A motor's drive is read through whatever drives it: an L293D, a transistor or
MOSFET, a board's onboard driver (the Romeo boards), or a pin straight to the
motor. A robot side follows the average drive of its motors, with a little
inertia (about 80 ms) and a small deadband, like a real gearbox.

An LED, a buzzer or a screen does not move anything, but a World you write
yourself can show it: a traffic light at a crossing, a siren over a door, the
number of free spaces at the entrance of a car park. The
[places](/docs/worlds/places/) of the gallery do all three.

## What the World writes

| Part                                   | Values                                                     | How the firmware reads it                                     |
| -------------------------------------- | ---------------------------------------------------------- | ------------------------------------------------------------- |
| DFRobot Gravity line tracker (SEN0017) | reflectance 0 to 1, `black`                                | `digitalRead(pin) == LOW` over the black tape                 |
| DFRobot URM09, Trig mode (SEN0388)     | distance, 2 to 500 cm                                      | one pin: a 10 us trigger, then `pulseIn(pin, HIGH) / 58.0`    |
| DFRobot URM37 V5.0, PWM mode           | distance, 2 to 500 cm                                      | pull COMP/TRIG low, then `pulseIn(ECHO, LOW) / 50`            |
| HC-SR04                                | distance, 2 to 400 cm                                      | TRIG high 10 us, then `pulseIn(ECHO, HIGH) / 58.0`            |
| Grove infrared distance, 80 cm         | distance, 10 to 80 cm                                      | `analogRead`: farther is fewer volts                          |
| PIR motion sensor (HC-SR501)           | somebody moves                                             | `digitalRead`: HIGH for 3 seconds after the last movement     |
| Light sensor module (LDR)              | light in lux, 0 to 1000                                    | `analogRead` on AO: more light is fewer volts                 |
| DHT22, Grove DHT11                     | temperature in Celsius, humidity in %                      | the DHT library, once every 2 seconds                         |
| DS18B20                                | temperature in Celsius, -55 to 125                         | the DallasTemperature library                                 |
| NTC temperature sensor                 | temperature in Celsius, -40 to 125                         | `analogRead`: warmer is fewer volts                           |
| Soil moisture (Grove, DFRobot)         | moisture in %, 0 dry to 100 in water                       | `analogRead`: wetter is more volts on the Grove one, fewer on DFRobot's |
| Gas sensor (MQ-2, plain and Grove)     | gas level 0 to 1023, or ppm on the Grove one               | `analogRead`: more gas is more volts                          |
| Flame sensor                           | intensity, 0 no flame to 1023 a flame right in front       | `analogRead` on AOUT: a flame is fewer volts                  |
| Grove water sensor                     | how much of it is wet, in %                                | `analogRead`: wetter is fewer volts                           |
| RFID reader RC522                      | a card on it or not, and which of four                     | the MFRC522 library                                           |
| Grove 125 kHz RFID reader              | the number of a card that passes                           | the serial port of the reader                                 |
| MPU6050                                | acceleration in g, rotation in degrees per second          | I2C, as on the real chip                                       |

On a robot, distance sensors look straight ahead from the bumper, with a narrow
cone of about 12 degrees each side, and line sensors sample the mat (or the
ramp) right under them. In a World of your own you decide what each one
measures.

A World can also press the **pushbuttons** of the circuit, and the keys of a
**membrane keypad**: the program reads them as if you had clicked them on the
canvas.

## Drive a robot: the firmware side

The sign of the drive decides the direction. If a side runs backwards in the
World, either fix the firmware or tick **Reverse** for that side in the
[scene editor](/docs/worlds/scene-editor/).

### L293D (any board)

Channel 1: EN1 (PWM) with IN1 and IN2, outputs OUT1 and OUT2. Channel 2: EN2
with IN3 and IN4. IN1 HIGH and IN2 LOW is a positive drive, and the duty on
EN1 sets the speed.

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

### DFRobot Romeo BLE and Romeo BLE mini

M1: direction D4, PWM D5. M2: direction D7, PWM D6. Wire each motor to the
board's M1+/M1- or M2+/M2- terminals.

```cpp
void side(int dirPin, int pwmPin, int speed) {
  digitalWrite(dirPin, speed >= 0 ? HIGH : LOW);
  analogWrite(pwmPin, min(abs(speed), 255));
}
void drive(int left, int right) { side(4, 5, left); side(7, 6, right); }   // M1 left, M2 right
```

DFRobot's DFMobile library (used by the Devastator samples) drives the
direction pin LOW for forward with `Robot.Direction(LOW, HIGH)`, so a robot
running it needs **Reverse** on both sides.

### DFRobot Romeo ESP32-S3

Four DRV8876 drivers in PH/EN mode. M1 EN 12 / PH 13, M2 14 / 21, M3 9 / 10,
M4 47 / 11. PH HIGH is forward.

```cpp
const int EN[4] = { 12, 14, 9, 47 }, PH[4] = { 13, 21, 10, 11 };
void motor(int i, int speed) {
  digitalWrite(PH[i], speed >= 0 ? HIGH : LOW);
  analogWrite(EN[i], min(abs(speed), 255));
}
void drive(int left, int right) { motor(0, left); motor(2, left); motor(1, right); motor(3, right); }
```

### Transistor or MOSFET

One direction only: the duty on the gate pin is the drive.

## Behaviours

A three-sensor line follower:

```cpp
bool L = digitalRead(LINE_L) == LOW, C = digitalRead(LINE_C) == LOW, R = digitalRead(LINE_R) == LOW;
if (C && !L && !R) drive(150, 150);        // on the line
else if (L)        drive(40, 170);         // tape on the left: turn left
else if (R)        drive(170, 40);         // tape on the right: turn right
else               drive(-80, 80);         // lost: spin and look for it
```

An obstacle avoider drives forward, and under 20 to 35 cm it stops, backs off,
and turns toward the side with more room (a sonar on a servo can look at 0
and 180 degrees first). Read the sonar every 50 to 100 ms and never block for
long in `loop()`.

At full drive a 2WD robot does 0.55 m/s, a 4WD 0.61 m/s and the tank
0.36 m/s. For a line follower on a 22 mm tape, 120 to 170 out of 255 keeps it
on the line.
