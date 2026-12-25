---
title: 独自のWorldを書く
description: プロジェクト全体を伝えるプロンプトからAIにWorldを書かせる、またはwindow.velxio APIを使って自分でworld.htmlを書く。
sidebar:
  order: 4
---

`world.html` は単純な HTML ページです。[シーンキット](/docs/ja/worlds/scene-editor/)が描けないもの（機械、部屋、ゲーム、カスタムロボット）は、手書きでもAIでも、独自のページにできます。

テーブルの上のモデルを、実物のボード、部品、配線とともに作る場合、空のページから始める必要はありません。[velxio/bench](/docs/ja/worlds/bench/)がそれらを配置してくれます。

## AI を使う

3D の紹介画面または World バーで **Copy AI prompt**（AI 用プロンプトをコピー）を押します。プロンプトはその時点のプロジェクトから作られる完全な指示書です:

- **キャンバスから読み取ったプロジェクト**: すべてのボード、すべての部品（LED の色などの短い設定を含む）、ネットとしての配線（ブレッドボードを介したものも含め、どのピン同士が接続されているか）、およびファームウェアファイル。
- **World が読み書きできる内容**: お持ちの部品と World が対応するすべての部品について。AI はこれを見て、どの部品を追加すべきか、どう配線すべきかを教えられます。
- **ルール**: ページが実行される場所、`window.velxio` API、シミュレーション時間における物理、そして World を書く 2 つの方法（キットシーンまたはフリーページ）。
- **回答方法**: 完全な `world.html`、変更が必要な場合は新しいファームウェア、そしてピン単位の配線変更。

ChatGPT、Claude、Gemini などのチャットに貼り付け、最後に作りたいものを任意の言語で書きます。たとえば、キャンバスに ESP32 と 4 つのサーボがある場合:「赤いキューブをつかんで箱に入れるロボットアーム」。次に World を開き、**HTML**（HTML 表示）に切り替えて、すべてを回答で置き換え、**Run**（実行）を押します。

## ページが実行される場所

- Velxio の API、アカウント、Cookie にアクセスできないサンドボックス化された iframe です。`localStorage` は存在しない場合があります。
- スクリプトとスタイルは `cdn.jsdelivr.net`、`cdnjs.cloudflare.com`、`unpkg.com`、`esm.sh` とインラインコードからのみ読み込まれます。three.js は `https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js` から読み込まれます。
- スクリプトの実行時に `window.velxio` はすでに存在します。これが回路への唯一のリンクです。

## velxio API

```js
const info = await velxio.ready();
// { boards: [{ id, kind }],
//   parts: [{ id, type, board, outputs: [...], inputs: [{ key, kind, min, max, unit }] }],
//   theme: 'dark' | 'light' }

velxio.onFrame((f) => {            // about 125 times per second
  // f.t        simulated seconds since the board booted (null while stopped)
  // f.dt       simulated seconds since the previous frame
  // f.running  true while the firmware runs
  // f.parts    { [id]: { drive, rpm } } for motors, { [id]: { angle } } for servos,
  //            { [id]: { on, brightness } } for LEDs, { [id]: { on, frequency } } for buzzers
});

velxio.set(partId, values);        // write a sensor: only the keys it lists, values clamped
velxio.press(partId);              // a pushbutton, down until you release it
velxio.release(partId);
velxio.set(keypadId, { key: '5' });  // a key of a membrane keypad, { key: null } to let it go
velxio.display(partId);            // the picture of a screen, as a <canvas> that stays up to date
velxio.on('reset', fn);            // the firmware restarted: put the world back at its start
velxio.on('theme', fn);            // Velxio switched between dark and light
velxio.on('visibility', fn);       // stop drawing while hidden, keep the physics on frames
velxio.telemetry({ ... });         // optional state to show in Velxio
console.log(...);                  // goes to the World log
```

## 正しく動作する World のためのルール

1. **シミュレーション時間に基づく物理。** `f.dt` を積算し、固定ステップ（2 ms が適しています）で進め、たまった分を 0.25 s で上限を設けます。描画には `requestAnimationFrame` を使いますが、実時間で物を動かしてはいけません。シミュレータは実時間より遅くも速くも動作しうるからです。
2. **`f.running` が true の間だけ動かし**、`reset` ですべてを初期状態に戻します。
3. **センサーの値が変わったときだけ書き込み**、距離センサーはシミュレーション時間で最大 30 ms ごとにします。シーンから計測します。ラインセンサーの下の床をサンプリングし、距離センサーにはレイを飛ばします。
4. **モーターの drive を車輪速度にマッピング**する際は、少しの慣性（約 80 ms の一次遅れ）と小さな不感帯を入れます。差動ロボットは左右の差で旋回します。
5. **ウィンドウに合わせる。** ページは配置されているパネルのサイズに合わせてリサイズされます。パネルは縦長で細いことが多く、重要な測定値は小さなオーバーレイに表示します。

## 最小のフリー World

```html
<!doctype html>
<html>
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>html,body{margin:0;height:100%;overflow:hidden;background:#15171a;color:#ddd;font:12px system-ui}</style>
</head>
<body>
  <script type="module">
    import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js';
    const info = await velxio.ready();
    // build the scene from info.parts ...
    const STEP = 0.002;
    let acc = 0;
    velxio.onFrame((f) => {
      if (!f.running) return;
      acc = Math.min(acc + f.dt, 0.25);
      while (acc >= STEP) {
        // step the physics: read f.parts[id].drive or f.parts[id].angle
        acc -= STEP;
      }
      // velxio.set('<sensor id>', { ... }) when a reading changed
    });
    velxio.on('reset', () => { /* back to the start */ });
    // requestAnimationFrame loop: draw only
  </script>
</body>
</html>
```

[Romeo ESP32-S3 ライントレーサー](/docs/ja/worlds/example-romeo-line-follower/)は完全なフリー World です。独自のロボットモデルを持つ three.js シーンで、テープで描いたループ上に 3 つのラインセンサーがあり、URM09 がトラックに落とせる箱を認識します。

## 複数ファイルからなる World

千行のページは、あなたにとっても変更を加える AI にとっても追いづらいものです。World の JavaScript は、ES モジュールとして `world.html` の隣のフォルダー `world/` に置けます:

```
sketch.ino
world.html          the frame: styles, and one line that starts the scene
world/main.js       what is in the scene and what each part of the circuit does
world/cars.js       how the cars behave
world/barrier.js    the barrier and its servo
```

`world.html` は 1 つのタグで起動し、ファイル同士は相対名でインポートします:

```html
<script type="module" src="world/main.js"></script>
```

```js
// world/main.js
import * as THREE from 'three';          // from the import map of world.html
import { barrier } from './barrier.js';
```

- ファイルを追加するには、ボードのファイルリストで **New file**（新規ファイル）を使い、フォルダーを含めて名前を付けます: `world/cars.js`。
- `.js` と `.mjs` ファイルのみ、最大 40 ファイル、各 128 KB、合計 512 KB までです。スタイルは `world.html` に書きます。
- これらはブラウザーで実行されます。ボードはこれらを認識せず、ボードのフラッシュにも含まれません。

ギャラリーの[場所](/docs/ja/worlds/places/)はすべてこの方法で書かれています。1 つ開いて **Run** を押し、変更してみてください。使用しているライブラリには専用のページがあります: [Build a scene with velxio/bench](/docs/ja/worlds/bench/)。これをインポートする World には import map は不要です。`three` と `three/addons/` は自動的に利用できます。
