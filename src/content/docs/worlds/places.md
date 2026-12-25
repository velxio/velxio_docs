---
title: Everyday projects
description: Finished projects with a circuit, its firmware and a 3D prototype that the circuit drives. Open one, press Run, and change it into yours.
sidebar:
  order: 1.5
---

These are the projects people build most, each one finished: the circuit, the
firmware and a [World](/docs/worlds/overview/) with the prototype on a table.
The board, the breadboard, the sensors and the wires in it are the ones of the
circuit, at their real size. The ultrasonic sensor measures the car that waits
at the barrier, and the barrier rises because the servo turned. Take a wire out
on the canvas and the table does what a real one would: a servo without its 5 V
stands still, and a sensor without its GND measures nothing.

Open one, press **Run** and use the buttons of the scene. **Electronics** takes
you close to the board. Save the project and it is your own, to change as you
like.

## Streets and cars

### Car park with a barrier

![A red car waits at the barrier of the car park, beside the Arduino, the breadboard and the LCD](../../../assets/docs/worlds/place-parking.webp)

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

![Two traffic lights at a zebra crossing, a blue model car waits and two figures cross, beside the Arduino](../../../assets/docs/worlds/place-crossing.webp)

[Open the project](https://velxio.dev/example/uno-traffic-light-crossing-3d).
Arduino Uno, five LEDs, a pushbutton, an HC-SR04.

Cars have green until somebody presses the button. Then the program waits for a
moment with no car near, never longer than twelve seconds, stops the cars and
lets the people cross.

- **In the scene:** send people and cars, press the button yourself, or send
  somebody in a hurry who does not look at the light.
- **To change:** `CAR_NEAR`, how near a car has to be to count, and
  `LONGEST_WAIT`, the longest that people wait after they press the button.

### Garage parking sensor

![A blue model car backs into a plywood garage with the distance sensor and three LEDs on its back wall](../../../assets/docs/worlds/place-garage.webp)

[Open the project](https://velxio.dev/example/uno-garage-parking-sensor-3d).
Arduino Uno, an HC-SR04, three LEDs, a buzzer.

The HC-SR04 on the back wall measures how far the car is. The light goes from
green to yellow to red, and the buzzer beeps faster as the car comes closer.

- **In the scene:** drive the car in with the arrow keys, with the two pedals or
  by dragging it, and stop on the line. **Follow the light** drives for you.
- **To change:** `SLOW_DOWN` and `STOP`, the distances of the yellow and the red
  light, and `BEEP_FAST` and `BEEP_SLOW`, how often the buzzer beeps.

### Street lamps

![Card houses at dusk with three street lamps, the middle one lit over a figure on the pavement, beside the Arduino](../../../assets/docs/worlds/place-lamps.webp)

[Open the project](https://velxio.dev/example/uno-street-lamps-3d).
Arduino Uno, three LEDs, a light sensor, a PIR sensor.

By day the three lamps are off. When it gets dark the middle one shines, and
all three do for some seconds when somebody walks by.

- **In the scene:** it opens in the evening. Send somebody for a walk and all
  three lamps shine for them. Move the sun to noon and the lamps stay off,
  whoever passes. Take the wire of pin 9 out, and at night people trip over the
  box on the pavement. A meter compares the energy with lamps that never go off.
- **To change:** `DARK`, from where on it is night (it is day again 150 under
  it), and `STAY_ON`, how long the lamps shine after the last motion.

## House

### Smart room

![A model of a living room with a lit lamp, the blind on its servo and the fan in the wall, beside the ESP32 and its OLED](../../../assets/docs/worlds/place-room.webp)

[Open the project](https://velxio.dev/example/esp32-smart-room-3d).
ESP32, a PIR sensor, a light sensor, a DHT22, two LEDs, a servo, a fan behind a
transistor, an OLED.

The lamps shine only when it is dark and somebody is there, and the fan turns
only when it is hot and somebody is there: it takes the warm air out. The blind
shuts when the sun is strong, also in an empty room. The panel compares the
energy of the lamps and the fan with a room where they stay on.

- **In the scene:** walk somebody in and out, move the sun, switch on the
  heater, or let the person sleep: a PIR sees movement, not people.
- **To change:** `EMPTY_AFTER`, the time with no movement until the lamps go
  out, and `DARK`, from where on the lamps are needed (`NOT_DARK`, where they are
  not needed any more, follows it).

### Fan with a thermostat

![A clear box with two bulbs, a thermometer and a fan, beside the Arduino, a knob and an LCD](../../../assets/docs/worlds/place-fan.webp)

[Open the project](https://velxio.dev/example/uno-temperature-fan-3d).
Arduino Uno, a DHT22, a potentiometer, a fan behind a MOSFET, an LCD 16x2 with
I2C, an LED.

Two bulbs heat the air of a clear box, and the knob sets the temperature you
want in it. The warmer the box is, the faster the fan blows the air out, and
near the goal it rests.

- **In the scene:** turn the knob with the mouse, switch each bulb, or change
  how warm it is outside. A fan does not make cold: on a hot day it brings the
  heat in.
- **To change:** `START` and `FULL`, how many degrees too warm start the fan and
  take it to full speed.

### Gas and fire alarm

![A gas bottle, a copper pipe with a valve turned by a servo, a burner and an extractor fan, beside the Arduino](../../../assets/docs/worlds/place-kitchen.webp)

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

### Door lock with a keypad

![A wooden box with a pocket watch behind its window, a servo holds the bolt of the door, beside the keypad and the LCD](../../../assets/docs/worlds/place-door.webp)

[Open the project](https://velxio.dev/example/uno-keypad-door-lock-3d).
Arduino Uno, a 4x4 keypad, an LCD 16x2 with I2C, a servo, two LEDs, a buzzer.

The four right digits draw the bolt of the box for five seconds. After three
wrong codes the lock refuses for a while.

- **In the scene:** click the keys and push the door. The code is on the yellow
  note. A stranger tries the codes that people like most.
- **To change:** `CODE`, in the sketch and in `world/main.js`, `OPEN_TIME`, how
  long the bolt stays back, and `MOST_WRONG`, how many wrong codes it takes until
  the lock refuses.

### Night alarm

![A model house cut open, a figure at its door in front of the HC-SR04 and a red LED lit over it, beside the ESP32](../../../assets/docs/worlds/place-alarm.webp)

[Open the project](https://velxio.dev/example/esp32-night-alarm-3d).
ESP32, a PIR sensor, an HC-SR04, a pushbutton, two LEDs, a buzzer.

The button arms the alarm and leaves five seconds to go out. Then the HC-SR04
watches the front door and the PIR sensor the living room. Who comes in by the
door gets five seconds to press the button, because it may be the owner. Who
moves in the living room came in by another way, and the siren sounds at once.

- **In the scene:** send a thief by the door or by the window, and bring the
  owner home. Press the button while the owner is out, send a thief and see the
  diamond go.
- **To change:** `EXIT_TIME` and `ENTRY_TIME`, the time to leave and to press
  the button, and `IN_THE_DOOR`, how near somebody has to be to count.

### Smart bin

![A paper bin with an open lid lifted by a servo, a ball of paper falls into it](../../../assets/docs/worlds/place-bin.webp)

[Open the project](https://velxio.dev/example/uno-smart-bin-3d).
Arduino Uno, two HC-SR04, a servo, a pushbutton, a buzzer, two LEDs.

One HC-SR04 on the front sees who comes and the servo lifts the lid. The other,
under the lid, measures how high the paper is. When the bin is full the lid
stays shut.

- **In the scene:** throw paper with the buttons, or drag a ball over the bin
  yourself. When the lid does not open it stays on the table, until you empty
  the bin.
- **To change:** `SOMEBODY`, the distance that opens the lid, and `BIN_FULL`.

### Radar

![A distance sensor turns on a servo over a scale printed on the table, with a cup, a can and a box around it](../../../assets/docs/worlds/place-radar.webp)

[Open the project](https://velxio.dev/example/esp32-radar-3d).
ESP32, an HC-SR04 on a servo, an OLED, an LED, a buzzer.

The servo turns the HC-SR04 from side to side and the OLED draws what it finds.
Nearer than 7 cm, the LED and the buzzer give the alarm.

- **In the scene:** drag the cup, the box and the can over the paper and
  compare its scale with the screen, or let the toy cars sneak up on the radar.
  It only knows what its beam passes over.
- **To change:** `TOO_NEAR`, the size of the steps (`STEP`) and how long the
  servo gets for each one (`SETTLE`).

## Water and plants

### Greenhouse

![A model greenhouse with tomato plants, its roof lifted by a servo, a pump in a jar of water and the ESP32](../../../assets/docs/worlds/place-farm.webp)

[Open the project](https://velxio.dev/example/esp32-smart-farm-3d).
ESP32, a soil moisture sensor, a DHT22, a pump behind a transistor, a servo, an
OLED, an LED.

The pump waters the bed when the soil is dry, and the servo opens the roof when
the air is hot.

- **In the scene:** move the sun to a hot noon, let it rain through the open
  roof, or water by hand. Plants with no water droop and dry up, a flooded bed
  drowns them, and no tomato gets ripe in a house that is too hot.
- **To change:** `START_WATER` and `STOP_WATER`. Bring them close together
  and watch how often the pump starts. Then take the yellow wire of the soil
  sensor away: the program finds out that the earth gets no wetter, and stops
  the pump by itself.

### Water tank

![A clear tank over a wooden box, a hose from the pump in the well, and three LEDs that say full, good and low](../../../assets/docs/worlds/place-tank.webp)

[Open the project](https://velxio.dev/example/esp32-water-tank-3d).
ESP32, an HC-SR04, a pump behind a transistor, three LEDs, a pushbutton, a
buzzer.

The HC-SR04 looks down on the water and the program fills the tank between two
limits. When the pump turns and the water does not rise, it stops, sounds the
buzzer and waits for the button.

- **In the scene:** open the tap, or dry the well and see the alarm wait for the
  button.
- **To change:** `START_FILL` and `STOP_FILL`, and how long the pump has to
  raise the water (`MUST_RISE_IN`).

## How a prototype is written

`world.html` is short: it loads the scene. The files of the scene are in the
folder `world/`, one small file for each thing. What all these projects share, the
board, the parts, the wires, the camera and the panel, is in a library, and the
scene takes it by its name: `velxio/bench`. It is no file of the project, so there
is nothing in it that you have to keep.

| File | What is in it |
| --- | --- |
| `sketch.ino` | The firmware. It knows nothing of the scene |
| `world/main.js` | The one to read first: the names of the parts, where each one stands, the buttons, and what happens in each step |
| The others in `world/` | The things of this scene, one in each file: `tank.js` is the tank, `car.js` the car |

You do not place a wire by hand. `main.js` says where the board, the breadboard
and the sensors stand, and `createBench` reads the circuit from your canvas and
wires them. Change the circuit and the table follows. This is from the car park:

```js
import { createBench } from 'velxio/bench';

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

`lcd` and `sonar1` are the names of the parts on the canvas. Everything is in
millimetres from the middle of the table: `x` to the right, `z` towards you, `y`
up. `turn` is in degrees. A part with no place of its own goes on the breadboard
if it can be plugged in, and beside it if not.

If you bring the scene to a circuit of yours, where the parts have other names,
change them at the top of `main.js`. When a part is missing, the panel of the
scene says which one. The words on the table are in `main.js` too, with the pins of
the project, as in `small: 'servo, pin 9'`: write yours there.

To write a scene of your own in the same way, see
[Build a scene with velxio/bench](/docs/worlds/bench/). A project that you saved
before may have a copy of the library in `world/bench/`: it works as it did, and
you can leave it as it is.

## Ask Velxio AI for one

In [**Auto**](/docs/ai/agent-mode/), say what you need, for example *a car park
with a barrier and an Arduino Uno*. Velxio AI starts from the finished project: it
brings the circuit and its program, and tells you that there is a World for it.

The World comes when you want it. Say *in 3D* in your request, or *add the 3D
World* later, and the scene is added to the circuit on your canvas, which stays
as it is.

You can ask for changes in the scene too: say what you want to see, and it edits
the one file that has it.

For something that is not on this page:

- **Name the project that is most like yours**, and say *in 3D*: *like the car park
  in 3D, but the barrier opens with a button*. It starts from there, and writes only
  what is different.
- **When nothing is like it, begin with your circuit**: *put this circuit on a table
  in 3D*. The board, the parts and the wires stand there at once, and each sensor
  has a slider.
- **Then ask for one thing at a time**: *hang a barrier on the servo*, *let a car
  come that the sensor sees*. Press **Run** after each one, and say what is not
  right before you ask for the next.

Claude Code and Codex can do the same from your terminal: see
[3D Worlds from your own agent](/docs/ai/connect-external-agent/#3d-worlds).
