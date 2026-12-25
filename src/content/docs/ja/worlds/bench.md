---
title: velxio/bench でシーンを構築する
description: 実際のボード、部品、配線を使って回路を 3D のテーブルに置き、自分だけのものを一緒に動かします。インポートは 1 回、コピーするものはありません。
sidebar:
  order: 4.5
---

`velxio/bench` は、ギャラリーの[日常プロジェクト](/docs/ja/worlds/places/)で使われているライブラリです。キャンバス上の回路をテーブルに置きます。ボード、ブレッドボード、部品、配線を実寸で並べ、それぞれが回路での動作を再現します。シーンのほかの要素も備えています。カメラとライト、ボタンを備えたパネル、目の前に置かれたものを測定するセンサー、そして部品、車、人物の[モデル](#the-models)です。

`velxio/bench` は名前でインポートし、自分のコードだけを書きます。Velxio がライブラリをページに組み込みます。インストールするものも、プロジェクトにコピーするものもありません。

```js
import { createStage, createBench } from 'velxio/bench';
```

このページでは小さなゲートを作ります。車が来ると HC-SR04 がそれを検知し、サーボがバーを持ち上げます。少しばかり JavaScript を書く必要があります。アシスタントに書いてもらうには、[Velxio AI に依頼する](/docs/ja/worlds/places/#ask-velxio-ai-for-one)を参照してください。

![距離センサーの前にいる青いモデルカーと、サーボが持ち上げた木のバー。そばに Arduino とブレッドボードがある](../../../../assets/docs/worlds/bench-gate.webp)

## 回路

Arduino Uno、信号線をピン 9 に接続したサーボ、TRIG をピン 2、ECHO をピン 3 に接続した HC-SR04 を使います。どちらも 5V と GND に接続します。スケッチはシーンを一切知りません。

```cpp title="sketch.ino"
#include <Servo.h>

const int TRIG = 2, ECHO = 3;
Servo gate;

float distanceCm() {
  digitalWrite(TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG, LOW);
  return pulseIn(ECHO, HIGH, 30000) / 58.0;   // 0: no echo
}

void setup() {
  pinMode(TRIG, OUTPUT);
  pinMode(ECHO, INPUT);
  gate.attach(9);
  gate.write(0);
}

void loop() {
  float cm = distanceCm();
  gate.write(cm > 0 && cm < 5 ? 90 : 0);
  delay(200);
}
```

## ページ

ボードのファイル一覧で **New file**（新規ファイル）を押し、`world.html` を作成します。これは枠組みだけのファイルで、このままにします。ライブラリは `scene` に描画し、小さなラベルを `tags` に書き込むので、この 2 つは残してください。

```html title="world.html"
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Gate</title>
<style>
  html, body {
    margin: 0; height: 100%; overflow: hidden;
    color: #e6edf3; background: #1b1f26;
    font: 12px/1.5 system-ui, sans-serif;
  }
  body.light { color: #1f2328; background: #ccd4dc; }
  #scene, #tags { position: absolute; inset: 0; overflow: hidden; }
  #scene { width: 100%; height: 100%; }
  #tags { pointer-events: none; }
</style>
</head>
<body>
<canvas id="scene"></canvas>
<div id="tags"></div>
<script type="module" src="world/main.js"></script>
</body>
</html>
```

## テーブル上の回路

シーンは `world/` フォルダーにあります。`world/main.js` という名前のファイルを作成します。

```js title="world/main.js"
import {
  createBase, createBench, createByHand, createPanel, createReadout,
  createStage,
} from 'velxio/bench';

const Y = 6;           // the top of the base: everything stands on it
const ROAD = 40;       // the middle of the road
// The room for your scene: x from 0 to 240, z from -70 to 70.
const WIDE = 240, DEEP = 140;

// The tallest thing is the bar when it is up.
const stage = createStage({ height: 100 });
const panel = createPanel('Gate');

const bench = await createBench(stage, {
  y: Y,
  // The board and the breadboard stand on the left of x = 0,
  right: 0,
  // and these two in the scene. The servo lies on its side.
  places: {
    sonar: { x: 116, z: -25, kind: 'hc-sr04' },
    gate: { x: 170, y: 16, z: 0, roll: 90, kind: 'servo' },
  },
  // No wire lies on the road.
  keepOff: [[0, WIDE, ROAD - 22, ROAD + 22]],
});
createBase(stage, bench, {
  y: Y, width: WIDE, depth: DEEP,
  draw(c) {
    c.fillStyle = '#5b626b';
    c.fillRect(0, ROAD - 22, WIDE, 44);
  },
});

// A slider for each sensor, and a line for what the program drives.
createByHand(stage, bench, panel);
createReadout(panel);
```

**3D** を押してから **Run**（実行）を押すと、回路がテーブル上に表示されます。スライダー **Distance**（距離）を 5 cm 未満まで動かすと、テーブル上とキャンバス上の両方でサーボが回ります。ボードも配線も置いていません。`createBench` がキャンバスから回路を読み取り、キャンバス上で回路を変更すると、テーブルもそれに追従します。

- **すべてはミリメートル単位です**: `x` は右、`z` は手前、`y` は上です。
- **`places` は部品を置く場所を指定します。** 省略すると、部品はほかの部品と一緒に置かれます。差し込める場合はブレッドボード上、差し込めない場合はその横です。
- **`turn` はテーブル上の部品を度単位で回転させ**、`tip` と `roll` は部品を倒します。ここではサーボを横倒しにし、アームが上下に動くようにしています。その場合の `y` は部品の中央の高さです。部品の幅の半分で、ベースの上に載ります。`y` だけを指定すると、部品はその高さに置かれ、テーブル上と同じ向きになります。棚の上のセンサーなら、棚の上面です。
- **同じ種類の部品が 1 つだけなら、名前は自由に決められます。** `kind: 'servo'` とすると、キャンバス上で唯一のサーボがその場所を占めます。2 つある場合は、それぞれの場所を部品の id にちなんで命名します。この 1 行で、ブラウザーのコンソールに id を出力できます。

  ```js
  for (const p of velxio.parts) console.log(p.id, p.type);
  ```

## 最初の動くもの

サーボのホーンに取り付けたものは、サーボと一緒に回転します。各ファイルが短く保てるよう、ものごとに別のファイルに置きます。今回は `world/gate.js` です。

```js title="world/gate.js"
import { slab, STUFF } from 'velxio/bench';

export function hangBar(servo) {
  // 64 mm long, 3 thick and 6 high, along the horn.
  const bar = slab(64, 3, 6, STUFF.wood);
  bar.position.set(36, 4, 0);
  servo.node('horn').add(bar);
}
```

そして、次の行を `world/main.js` の末尾に追加します。`import` はファイル内のどこに書いてもかまいません。

```js title="world/main.js, at the end"
import { hangBar } from './gate.js';

const gate = bench.part('gate');
hangBar(gate);
```

バーは 0 度で道路を横切るように倒れ、90 度で立ち上がります。

## それを検知するセンサー

次に、HC-SR04 が検知するものを用意します。車がゲートまで走ってきて、そこで待ちます。

```js title="world/car.js"
import { part } from 'velxio/bench';

const FAST = 90;       // millimetres a second

export async function createCar({ from, stop, to, z, y }) {
  const model = await part('model-car-hatch', { x: from, y, z });
  model.paint('paint', '#1f5fae');
  return {
    model,
    back() { model.position.x = from; },
    drive(dt, open) {
      const before = model.position.x, x = before + FAST * dt;
      // It waits when the gate is shut.
      if (before <= stop && x > stop && !open) return;
      model.position.x = x < to ? x : from;
    },
  };
}
```

```js title="world/main.js, at the end"
import { everyStep, onStart, sonar } from 'velxio/bench';
import { createCar } from './car.js';

const car = await createCar({
  from: 34, stop: 95, to: 206, z: ROAD, y: Y,
});
stage.add(car.model);
const eye = sonar(stage, bench, 'sonar');

everyStep((dt) => {
  // The circuit opens the gate, and the car passes.
  car.drive(dt, gate.angle() > 80);
  // The car is what the sensor measures.
  eye.measure([car.model]);
  stage.redraw();
});
onStart(car.back);
```

スライダーはパネルから自然に消えました。今では、距離をシーン側が伝えます。

`everyStep` は、プログラムの実行中、ボードのクロックに合わせて短い間隔で実行されます。そのため、遅いコンピューター上でも、シーンとスケッチは同じ時間を共有します。

ゲートを開けるのは回路であり、シーンではありません。キャンバス上で TRIG の配線を外すと、スケッチは何も受け取らず、バーは下がったままで、車は待ち続けます。

## ライブラリが提供するもの

| 名前 | 用途 |
| --- | --- |
| `createStage({ height, look, turnMost })` | ライト、カメラ、描画を担当します。`height` はシーンで最も高いものの高さです。縦長のウィンドウではカメラがより左側から見ます。`turnMost: 0` にするとカメラは正面に保たれます |
| `createBench(stage, { y, right, places, keepOff })` | キャンバスの回路をテーブルに置きます。`right` は電子部品が終わる位置、`keepOff` は配線を通してはいけない `[x0, x1, z0, z1]` のリストです |
| `createBase(stage, bench, { y, width, depth, notes, draw })` | 全体の下にある印刷済みのボードで、回路に合わせて大きくなります。`notes` は注記です。`{ x, z, text, small }`。`draw` はミリメートル単位でボードを描画します |
| `createPrint({ width, depth, high, notes, draw })` | サイズを指定した印刷済みのボードで、中央が 0, 0 です。ギャラリーのプロジェクトはこの上に載っています |
| `createPanel(title)` | シーンの上に表示されるもの。値、ボタン、スライダー、注記です |
| `createByHand(stage, bench, panel, { except })` | シーンが値を与えていない各センサー用のスライダーと、PIR センサーまたはカードリーダー用のボタンです |
| `createReadout(panel, { except })` | プログラムが駆動するもの（LED、サーボ、モーター、ブザー、リレー）の表示行です |
| `everyStep(fn)`, `onStart(fn)`, `onPower(fn)` | ボードのクロックの 1 ステップ、プログラムの最初からの開始、Run と Stop |
| `circuit` | 名前による部品へのアクセス。サーボの `angle`、LED の `lit`、モーターの `drive`、ブザーの `sounds`、ノブの `turned`、押しボタンの `press` と `release`、任意のセンサーを設定する `tell` です |
| `sonar(stage, bench, name)` | HC-SR04 が聞くもの。前に立つ可能性のあるすべてのものを指定する `measure(things)`、または距離が分かっている場合の `hears(mm)` |
| `sense(stage, bench, kind, name)` | 別のセンサーの値: `feels(value)`。`kind` は `light`、`climate`、`soil`、`gas`、`ppm`、`flame`、`water`、`tilt` のいずれかです |
| `motion(stage, bench, name, { reach })` | PIR センサー。部品が向いている場所を見ます。毎ステップの `sees(moving, dt)`、前にあるものを確認する `covers(x, z)` です |
| `part(name, { x, y, z, turn, tip, roll })` | [モデル](#the-models) |
| `slab`, `rod`, `sheet`, `outline`, `crate`, `block` | ブロック、丸棒、形に合わせて切り抜いたシート、その輪郭、シートで作った箱、単純な暗いブロック |
| `STUFF` | ものの素材: `wood`、`card`、`white`、`black`、`steel`、`brass`、`copper`、`clear` |
| `createRoute(points, radius)` | 角を丸くした経路で、指定しなければ半径 30 mm です。`place(thing, distance, long)` は、長さが `long` ミリメートルのもの（40）をその上に置きます |

- **`stage`** には、`add`、`remove`、`redraw`、`onClick(thing, fn)`、`onDrag(thing, { move })`、ものの上に文字を表示する `tag(x, y, z)`、カメラ用の `fly({ at, look })`、そして 1（昼）から 0（夜）までの `daylight(level)` があります。
- **`panel`** には、値を変更する関数を返す `value(name)`、`button(label, key, fn)`、`slider(label, { from, to, value }, fn)`、`say(text, seconds)` があります。
- **`bench.part(name)`** には、`angle()` と `speed()`、ものを取り付ける `node(name)`、部品を移動する `foot`、`paint(material, color)` があります。
- **パネルは `words` で表示言語に対応します**。`words` は `createPanel` の最後の引数です。`createPanel('Puerta', { words: { Distance: 'Distancia', quiet: 'en silencio' } })`。`createByHand` のスライダー、`createReadout` の行、センサーのラベルもこれを使います。

シーンは [three.js](https://threejs.org) で作られており、あなたのシーンも同様に作れます。このライブラリを使う World では、`import * as THREE from 'three'` をそのまま使えます。

## モデル

どれも実物の部品で、実寸です。`x` × `y` × `z`。`part('servo-sg90')` を使えば、そのモデルをもう 1 つ取得できます。回路の部品については何も呼び出す必要がありません。`createBench` がそれぞれに適したモデルを使います。

| モデル | 回路の部品と、`node()` で使う各部分 | サイズ（mm） |
| --- | --- | --- |
| `arduino-uno` | Arduino Uno | 73x13x53 |
| `esp32-devkit-v1` | ESP32 DevKit V1 | 53x7x28 |
| `breadboard-400` | ブレッドボード | 83x9x55 |
| `servo-sg90` | サーボ: `horn` | 32x33x12 |
| `motor-130` | DC モーター: `shaft` | 38x17x20 |
| `mini-pump` | `model: 'mini-pump'` を指定して置く DC モーター: `shaft` | 64x33x24 |
| `led-5mm` | LED: `lens` | 6x14x6 |
| `buzzer` | ブザー | 12x11x12 |
| `lcd1602-i2c` | I2C 付き LCD 16x2: `glass` | 82x17x36 |
| `oled-ssd1306` | 4 ピンの OLED SSD1306: `glass` | 27x5x37 |
| `hc-sr04` | HC-SR04 距離センサー | 45x15x29 |
| `pir-hc-sr501` | PIR 人感センサー | 32x24x32 |
| `dht22` | DHT22 | 15x27x8 |
| `ldr-module` | 光センサーモジュール | 39x8x15 |
| `gas-mq2` | ガスセンサー（MQ-2） | 37x23x20 |
| `flame-module` | 炎センサー | 48x7x15 |
| `soil-moisture-grove` | 土壌水分センサー（Grove） | 24x7x60 |
| `push-button-12mm` | 押しボタン: `cap` | 13x13x13 |
| `potentiometer` | ポテンショメーター: `knob` | 17x21x25 |
| `keypad-4x4` | メンブレンキーパッド 4x4: `key_1` から `key_9`、`key_0`、`key_A` から `key_D`、`key_star`、`key_hash` | 69x4x161 |
| `resistor` | 抵抗器。抵抗値の色帯付き | 11x3x2 |
| `diode-1n4007` | ダイオード | 11x3x3 |
| `transistor-to92` | トランジスタ | 6x10x4 |
| `mosfet-to220` | MOSFET | 10x21x5 |

HC-SR04 と 2 つのスクリーンは、`part()` が返すとおり、仰向けになっています。回路のテーブル上では立っています。モデルのないボードまたは部品は、名前が表示された単純なブロックになり、残りの部分は引き続き機能します。

シーン用のモデルは次のとおりです:

| モデル | 内容と `paint()` で使う色 | サイズ（mm） |
| --- | --- | --- |
| `model-car-hatch` | 小型のモデルカー: `paint`、`window` | 67x23x31 |
| `model-car-sedan` | セダンのモデルカー: `paint`、`window` | 69x22x31 |
| `model-car-van` | モデルバン: `paint`、`window` | 68x31x32 |
| `model-person-standing` | 立っている人物: `matte` | 21x71x17 |
| `model-person-walking` | 歩く人物: `matte` | 18x69x38 |
| `model-person-sitting` | 座っている人物: `matte` | 24x57x31 |
| `model-person-reaching` | 手を伸ばす人物: `matte` | 20x72x36 |
| `model-child-walking` | 歩く子ども: `matte` | 15x49x27 |
| `fan-blade-75` | モーターの `shaft` に付けるファンの羽根: `plastic` | 14x75x75 |
| `desk-robot` | 机に置くロボット。ESP32 とスクリーンを内蔵: `plastic`、`parts` | 58x117x69 |

## 次に進む

- **完成したシーンを見てみましょう。** [日常プロジェクト](/docs/ja/worlds/places/)はこのように書かれており、ものごとに短いファイルが 1 つずつあります。1 つ開いて、まずその `world/main.js` を読んでみてください。
- **ものを自分のプロジェクトに持ち込みましょう。** プロジェクトのバリア、ポンプ、人物は、そのフォルダー内のファイルです。自分の `world/` にコピーしてください。
- **古いプロジェクト**には、`world/bench/` にライブラリのコピーがある場合があります。そのまま動作し、変更する必要はありません。

World のフォルダーには最大 40 個のファイルを置けます。[複数ファイルの World](/docs/ja/worlds/write-your-own/#a-world-in-several-files)を参照してください。
