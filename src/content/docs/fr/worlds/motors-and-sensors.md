---
title: Moteurs et capteurs
description: Ce qu'un World lit du circuit, ce qu'il écrit en retour dans les capteurs, et le firmware qui commande un robot avec chaque pilote.
sidebar:
  order: 3
---

Le World n'exécute jamais votre code et ne touche jamais directement une broche. Il lit ce que le circuit commande et écrit ce que les capteurs mesureraient, afin que le firmware soit le même code que celui qui s'exécute sur le robot réel.

## Ce que le World lit

| Composant                               | Valeur que le World reçoit                                    |
| --------------------------------------- | ------------------------------------------------------------- |
| Moteur CC, moteur réducteur avec encodeur | `drive`, de -1 à 1 : le rapport cyclique appliqué au moteur, le signe donne le sens |
| Servomoteur                             | `angle`, de 0 à 180 degrés                                    |
| LED                                     | `on` (vrai quand allumée) et `brightness`, de 0 à 1 (suit le PWM) |
| LED RGB                                 | `red`, `green` et `blue`, de 0 à 1 chacun (suit le PWM)       |
| Buzzer, buzzers Grove                   | `on` (vrai tant qu'il sonne) et `frequency`, la hauteur en Hz |
| Relais                                  | `on` (vrai tant que sa bobine est excitée)                    |
| Moteur pas à pas                        | `turns` de l'arbre depuis le début du programme, positif dans le sens horaire |
| Joystick, interrupteur à glissière      | la position donnée par la personne : `x` et `y` de -1 à 1, `value` 0 ou 1 |
| LCD 16x2 et 20x4, OLED, TFT, papier électronique | l'image à l'écran, pour l'afficher sur une maquette ou un panneau |

La commande d'un moteur est lue à travers l'élément qui le pilote : un L293D, un transistor ou un MOSFET, un pilote intégré à la carte (les cartes Romeo), ou une broche reliée directement au moteur. Un côté du robot suit la commande moyenne de ses moteurs, avec un peu d'inertie (environ 80 ms) et une petite zone morte, comme une vraie transmission.

Une LED, un buzzer ou un écran ne déplace rien, mais un World que vous écrivez vous-même peut les représenter : un feu de circulation à un carrefour, une sirène au-dessus d'une porte, le nombre de places libres à l'entrée d'un parking. Les [lieux](/docs/fr/worlds/places/) de la galerie illustrent ces trois cas.

## Ce que le World écrit

| Composant                              | Valeurs                                                     | Lecture par le firmware                                        |
| -------------------------------------- | ---------------------------------------------------------- | ------------------------------------------------------------- |
| Capteur de ligne DFRobot Gravity (SEN0017) | réflectance de 0 à 1, `black`                          | `digitalRead(pin) == LOW` sur le ruban noir                   |
| DFRobot URM09, mode Trig (SEN0388)     | distance, de 2 à 500 cm                                    | une broche : une impulsion de déclenchement de 10 us, puis `pulseIn(pin, HIGH) / 58.0` |
| DFRobot URM37 V5.0, mode PWM           | distance, de 2 à 500 cm                                    | mettre COMP/TRIG à l'état bas, puis `pulseIn(ECHO, LOW) / 50` |
| HC-SR04                                | distance, de 2 à 400 cm                                    | TRIG à l'état haut pendant 10 us, puis `pulseIn(ECHO, HIGH) / 58.0` |
| Capteur de distance infrarouge Grove, 80 cm | distance, de 10 à 80 cm                              | `analogRead` : plus la distance est grande, plus la tension est faible |
| Capteur de mouvement PIR (HC-SR501)    | quelqu'un bouge                                            | `digitalRead` : HIGH pendant 3 secondes après le dernier mouvement |
| Module capteur de lumière (LDR)        | luminosité en lux, de 0 à 1000                             | `analogRead` sur AO : plus il y a de lumière, plus la tension est faible |
| DHT22, Grove DHT11                     | température en degrés Celsius, humidité en %              | la bibliothèque DHT, une fois toutes les 2 secondes           |
| DS18B20                                | température en degrés Celsius, de -55 à 125                | la bibliothèque DallasTemperature                             |
| Capteur de température NTC             | température en degrés Celsius, de -40 à 125                | `analogRead` : plus la température augmente, plus la tension est faible |
| Humidité du sol (Grove, DFRobot)       | humidité en %, de 0 (sec) à 100 (dans l'eau)              | `analogRead` : plus c'est humide, plus la tension est élevée sur le modèle Grove et plus elle est faible sur celui de DFRobot |
| Capteur de gaz (MQ-2, simple et Grove) | taux de gaz de 0 à 1023, ou en ppm sur le modèle Grove    | `analogRead` : plus il y a de gaz, plus la tension est élevée |
| Capteur de flamme                      | intensité, de 0 sans flamme à 1023 avec une flamme juste devant | `analogRead` sur AOUT : une flamme donne une tension plus faible |
| Capteur d'eau Grove                    | proportion mouillée, en %                                  | `analogRead` : plus c'est mouillé, plus la tension est faible |
| Lecteur RFID RC522                     | présence ou non d'une carte, et laquelle parmi quatre      | la bibliothèque MFRC522                                       |
| Lecteur RFID Grove 125 kHz             | le numéro d'une carte qui passe                           | le port série du lecteur                                      |
| MPU6050                                | accélération en g, rotation en degrés par seconde          | I2C, comme sur la puce réelle                                 |

Sur un robot, les capteurs de distance regardent droit devant depuis le pare-chocs, avec un cône étroit d'environ 12 degrés de chaque côté, et les capteurs de ligne échantillonnent le tapis (ou la rampe) juste sous eux. Dans un World que vous créez vous-même, vous décidez de ce que chaque capteur mesure.

Un World peut aussi appuyer sur les **boutons-poussoirs** du circuit, et sur les touches d'un **clavier à membrane** : le programme les lit comme si vous aviez cliqué dessus sur le canevas.

## Piloter un robot : le côté firmware

Le signe de la commande détermine le sens. Si un côté tourne à l'envers dans le World, corrigez le firmware ou cochez **Reverse** pour ce côté dans l'[éditeur de scène](/docs/fr/worlds/scene-editor/).

### L293D (toutes cartes)

Canal 1 : EN1 (PWM) avec IN1 et IN2, sorties OUT1 et OUT2. Canal 2 : EN2 avec IN3 et IN4. IN1 à l'état HIGH et IN2 à l'état LOW correspond à une commande positive, et le rapport cyclique sur EN1 règle la vitesse.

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

### DFRobot Romeo BLE et Romeo BLE mini

M1 : direction D4, PWM D5. M2 : direction D7, PWM D6. Reliez chaque moteur aux bornes M1+/M1- ou M2+/M2- de la carte.

```cpp
void side(int dirPin, int pwmPin, int speed) {
  digitalWrite(dirPin, speed >= 0 ? HIGH : LOW);
  analogWrite(pwmPin, min(abs(speed), 255));
}
void drive(int left, int right) { side(4, 5, left); side(7, 6, right); }   // M1 left, M2 right
```

La bibliothèque DFMobile de DFRobot (utilisée par les exemples Devastator) met la broche de direction à LOW pour la marche avant avec `Robot.Direction(LOW, HIGH)` ; un robot qui l'utilise a donc besoin de **Reverse** sur les deux côtés.

### DFRobot Romeo ESP32-S3

Quatre pilotes DRV8876 en mode PH/EN. M1 EN 12 / PH 13, M2 14 / 21, M3 9 / 10, M4 47 / 11. PH à HIGH correspond à la marche avant.

```cpp
const int EN[4] = { 12, 14, 9, 47 }, PH[4] = { 13, 21, 10, 11 };
void motor(int i, int speed) {
  digitalWrite(PH[i], speed >= 0 ? HIGH : LOW);
  analogWrite(EN[i], min(abs(speed), 255));
}
void drive(int left, int right) { motor(0, left); motor(2, left); motor(1, right); motor(3, right); }
```

### Transistor ou MOSFET

Un seul sens : le rapport cyclique sur la broche de grille constitue la commande.

## Comportements

Un suiveur de ligne à trois capteurs :

```cpp
bool L = digitalRead(LINE_L) == LOW, C = digitalRead(LINE_C) == LOW, R = digitalRead(LINE_R) == LOW;
if (C && !L && !R) drive(150, 150);        // on the line
else if (L)        drive(40, 170);         // tape on the left: turn left
else if (R)        drive(170, 40);         // tape on the right: turn right
else               drive(-80, 80);         // lost: spin and look for it
```

Un éviteur d'obstacles avance et, quand la distance passe sous 20 à 35 cm, il s'arrête, recule et tourne vers le côté où il y a le plus d'espace (un sonar monté sur un servomoteur peut d'abord regarder à 0 et 180 degrés). Lisez le sonar toutes les 50 à 100 ms et ne bloquez jamais longtemps dans `loop()`.

À pleine commande, un robot 2WD roule à 0,55 m/s, un 4WD à 0,61 m/s et le robot à chenilles à 0,36 m/s. Pour un suiveur de ligne sur un ruban de 22 mm, une commande de 120 à 170 sur 255 le maintient sur la ligne.
