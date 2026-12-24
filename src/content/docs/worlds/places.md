---
title: Places of everyday life
description: Finished projects with a circuit, its firmware and a 3D scene that the circuit drives. Open one, press Run, and change it into yours.
sidebar:
  order: 1.5
---

These are the projects people build most, each one finished: the circuit, the
firmware and a [World](/docs/worlds/overview/) where it works. The ultrasonic
sensor of the circuit measures the car that waits at the barrier, and the
barrier rises because the servo of the circuit turned. Cut a wire on the canvas
and it stops working in the scene too.

Open one, press **Run** and use the buttons of the scene. Save it and it is a
project of your own, to change as you like.

## Streets and cars

### Car park with a barrier

![A car waits at the barrier of the car park, under the sign that counts the free spaces](../../../assets/docs/worlds/place-parking.webp)

[Open the project](https://velxio.dev/example/uno-smart-parking-3d).
Arduino Uno, four HC-SR04, a servo, an LCD 16x2 with I2C, two LEDs.

One HC-SR04 sees the car at the entrance, three watch the spaces. The barrier
rises only when there is a free space, and it waits until the car is through
before it comes down. The LCD says how many spaces are left.

- **In the scene:** send cars, make a parked one leave by clicking it, or start
  a rush hour. **Sensors** shows or hides what each HC-SR04 sees.
- **To change:** the distance at which a car counts as waiting (`CAR_WAITING`)
  and as parked (`SPACE_TAKEN`).

### Traffic light with a crossing button

![People cross at the zebra crossing while a car waits at the red light](../../../assets/docs/worlds/place-crossing.webp)

[Open the project](https://velxio.dev/example/uno-traffic-light-crossing-3d).
Arduino Uno, five LEDs, a pushbutton, an HC-SR04.

Three LEDs are the light of the cars and two the light of the people. Somebody
presses the button, the program looks for a moment with no cars, stops them and
lets the people through, and the green blinks before it ends.

- **In the scene:** send people and cars, or somebody in a hurry who does not
  look at the light.
- **To change:** every time of the light is at the top of the sketch
  (`WALK_TIME`, `YELLOW_TIME`, `LONGEST_WAIT`).

### Garage parking sensor

![A car backs into the garage towards the distance sensor and the three lamps on the wall](../../../assets/docs/worlds/place-garage.webp)

[Open the project](https://velxio.dev/example/uno-garage-parking-sensor-3d).
Arduino Uno, an HC-SR04, three LEDs, a buzzer.

The HC-SR04 on the back wall measures how far the car is. The light goes from
green to yellow to red, and the buzzer beeps faster as the car comes closer.

- **In the scene:** drive the car in with the arrow keys, with the two pedals or
  by dragging it, and stop on the line. **Follow the light** drives for you.
- **To change:** `SLOW_DOWN` and `STOP`, the distances of the yellow and the red
  light, and how fast the buzzer beeps.

### Street lamps

![Three street lamps lit in the evening as somebody walks past the houses](../../../assets/docs/worlds/place-lamps.webp)

[Open the project](https://velxio.dev/example/uno-street-lamps-3d).
Arduino Uno, a light sensor, a PIR sensor, three LEDs.

By day the lamps are off, at night one shines, and all three when somebody
walks by. It is a good first project: the sketch is short, and the World shows
why it matters, because in the dark people trip over the box on the pavement.

- **In the scene:** move the sun from noon to night and send somebody for a
  walk.
- **To change:** `DARK` and `BRIGHT`. The sensor gives a higher number when
  there is less light.

## House and yard

### Smart room

![A living room with its lamps, the blind, the fan and the screen on the wall](../../../assets/docs/worlds/place-room.webp)

[Open the project](https://velxio.dev/example/esp32-smart-room-3d).
ESP32, a PIR sensor, a light sensor, a DHT22, two LEDs, a servo, a fan behind a
transistor, an OLED.

The lamps shine only when it is dark and somebody is there, and the fan turns
only when it is hot and somebody is there. The blind shuts when the sun is
strong, also in an empty room. A meter compares the energy with a room where
everything stays on.

- **In the scene:** walk somebody in and out, move the sun, light the heater,
  or let the person sleep: a PIR sees movement, not people.
- **To change:** `EMPTY_AFTER`, the time with no movement until the lamps go
  out, and `DARK` and `NOT_DARK`, the two limits of the light for the lamps.

### Classroom fan

![A classroom with its pupils, the fan on the wall and the thermometer](../../../assets/docs/worlds/place-fan.webp)

[Open the project](https://velxio.dev/example/uno-temperature-fan-3d).
Arduino Uno, a DHT22, a potentiometer, a fan behind a MOSFET, an LCD 16x2 with
I2C, an LED.

The knob sets the temperature you want. The warmer the classroom is, the faster
the fan in the window turns, and near the goal it rests.

- **In the scene:** start and end the lesson, let the sun in, or change how warm
  it is outside. A fan does not make cold: on a hot day it brings the heat in.
- **To change:** turn the knob on the canvas, or change `START` and `FULL`, how
  many degrees too warm start the fan and take it to full speed.

### Kitchen with a gas and fire alarm

![A kitchen with the gas bottle, the valve, the stove, the fan and the alarm](../../../assets/docs/worlds/place-kitchen.webp)

[Open the project](https://velxio.dev/example/uno-gas-fire-kitchen-3d).
Arduino Uno, a gas sensor, a flame sensor, a servo, a fan behind a MOSFET, a
buzzer, two LEDs.

When there is gas the servo shuts the valve, the fan clears the air and the
buzzer sounds. The gas comes back only when the air has been clean for a while.

- **In the scene:** let gas out without a flame, light the stove, or set a
  cloth on fire, and compare what the two sensors read.
- **To change:** `GAS_ALARM` and `FIRE_ALARM`, and see what happens when they
  are too close to the normal value.

It is a lesson about sensors. Real gas needs a certified detector.

### Night alarm

![A house at night, a thief who climbs out of the window and the red lamp of the alarm](../../../assets/docs/worlds/place-alarm.webp)

[Open the project](https://velxio.dev/example/esp32-night-alarm-3d).
ESP32, a PIR sensor, an HC-SR04, a pushbutton, a buzzer, two LEDs.

The button arms the alarm and gives five seconds to leave. Then the HC-SR04
watches the front door and the PIR the living room.

- **In the scene:** send a thief by the door or by the window, or bring the
  owner home, who has five seconds to press the button.
- **To change:** `EXIT_TIME` and `ENTRY_TIME`.

### Door lock with a keypad

![A visitor types the code on the keypad beside the door](../../../assets/docs/worlds/place-door.webp)

[Open the project](https://velxio.dev/example/uno-keypad-door-lock-3d).
Arduino Uno, a 4x4 keypad, an LCD 16x2 with I2C, a servo, two LEDs, a buzzer.

The four right digits draw the bolt for five seconds. After three wrong codes
the lock refuses for a while.

- **In the scene:** click the keys on the wall, or type on your keyboard, and
  push the door. A stranger tries the codes that people like most.
- **To change:** `CODE`, the time the bolt stays back, and what three wrong
  codes do. The friend in the scene types the old code until you change
  `FRIEND_CODE` in `world/main.js` too.

### Smart bin

![The lid of the bin opens as somebody comes with rubbish](../../../assets/docs/worlds/place-bin.webp)

[Open the project](https://velxio.dev/example/uno-smart-bin-3d).
Arduino Uno, two HC-SR04, a servo, a pushbutton, a buzzer, two LEDs.

One HC-SR04 on the front sees who comes and the servo lifts the lid. The other,
under the lid, measures how high the rubbish is. When the bin is full the lid
stays shut.

- **In the scene:** send people with rubbish. When the lid does not open they
  drop it on the ground, until somebody empties the bin.
- **To change:** `SOMEBODY`, the distance that opens the lid, and `BIN_FULL`.

### Radar

![The sensor sweeps the field and the screen draws what it finds](../../../assets/docs/worlds/place-radar.webp)

[Open the project](https://velxio.dev/example/esp32-radar-3d).
ESP32, an HC-SR04 on a servo, an OLED, an LED, a buzzer.

The servo turns the HC-SR04 from side to side and the OLED draws what it finds.
Nearer than a metre, the LED and the buzzer give the alarm.

- **In the scene:** drag the box, the duck and the plane over the field, or let
  a cat sneak up on the fish. The radar only knows what its beam passes over.
- **To change:** `TOO_NEAR`, the size of the steps (`STEP`) and how long the
  servo gets for each one (`SETTLE`).

## Water and plants

### Greenhouse

![The greenhouse with its plants, the pump, the water butt and the screen](../../../assets/docs/worlds/place-farm.webp)

[Open the project](https://velxio.dev/example/esp32-smart-farm-3d).
ESP32, a soil moisture sensor, a DHT22, a pump behind a transistor, a servo, an
OLED, an LED.

The pump waters the bed when the soil is dry, and the servo opens the roof when
the air is hot.

- **In the scene:** move the sun to a hot noon, let it rain through the open
  roof, or water by hand. Plants with no water droop and dry up, and a flooded
  bed drowns them.
- **To change:** `START_WATER` and `STOP_WATER`. Bring them close together
  and watch how often the pump starts.

### Water tank

![The water tank on its tower, the pump at the well and the panel with three lamps](../../../assets/docs/worlds/place-tank.webp)

[Open the project](https://velxio.dev/example/esp32-water-tank-3d).
ESP32, an HC-SR04, a pump behind a transistor, three LEDs, a pushbutton, a
buzzer.

The HC-SR04 looks down on the water and the program fills the tank between two
limits. When the pump turns and the water does not rise, it stops, sounds the
buzzer and waits for the button.

- **In the scene:** open the tap in the garden, or dry the well.
- **To change:** `START_FILL` and `STOP_FILL`, and how long the pump has to
  raise the water (`MUST_RISE_IN`).

## How a place is written

The World of each project is a folder. `world.html` is short, and the rest is in
`world/`, one small file for each thing:

| File | What is in it |
| --- | --- |
| `sketch.ino` | The firmware. It knows nothing of the scene |
| `world.html` | The page: a few lines that load `world/main.js` |
| `world/main.js` | The names of the parts, the scene, its buttons, and what happens in each step |
| `world/circuit.js` | The parts of the circuit, by their names on the canvas |
| `world/stage.js` | The camera, the light and the ground |
| `world/panel.js` | The buttons and the numbers over the scene |
| The others | One thing each: `barrier.js`, `car.js`, `lamp.js`, `water.js`, `person.js` |

At the top of `main.js` are the names of the parts, the same as on the canvas:

```js
const SONAR_GATE = 'sonarGate';
const SERVO = 'barrier';
const LED_FREE = 'ledFree', LED_FULL = 'ledFull';
```

If you bring the scene to a circuit of yours, where the parts have other names,
change them there. When a part is missing, the panel of the scene says
which one.

How a World talks to the circuit is in
[Write your own World](/docs/worlds/write-your-own/).

## Ask Velxio AI for one

In [**Auto**](/docs/ai/agent-mode/), say what you need, for example *a car park with a barrier and an
Arduino Uno*. Velxio AI starts from the finished project: it brings the circuit
and its program, and tells you that there is a World for it.

The World comes when you want it. Say *in 3D* in your request, or *add the 3D
World* later, and the scene is added to the circuit on your canvas, which stays
as it is.

You can ask for changes in the scene too: say what you want to see, and it edits
the one file that has it.
