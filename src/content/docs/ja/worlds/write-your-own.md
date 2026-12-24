---
title: 自分だけの World を作る
description: プロジェクト全体を盛り込んだプロンプトから AI に World を書かせるか、window.velxio API を使って world.html を自分で書きます。
sidebar:
  order: 4
---

`world.html` は単なる HTML ページです。[シーンキット](/docs/ja/worlds/scene-editor/)では描けないもの（機械、部屋、ゲーム、カスタムロボット）も、手書きまたは AI によって、独自のページとして作ることができます。

## AI を使う

3D の紹介画面または World バーで **Copy AI prompt**（AI プロンプトをコピー）を押します。このプロンプトは、その時点のプロジェクトから生成される完全なブリーフです。

- **キャンバスから読み取ったプロジェクト**: すべてのボード、すべてのパーツ（LED の色のような短い設定を含む）、ネットとしての配線（ブレッドボードを介したものも含め、どのピン同士が接続されているか）、およびファームウェアファイル。
- **World が読み書きできるもの**: お使いのパーツと、World がサポートするすべてのパーツについて記載されており、AI が追加すべきパーツとその配線方法を教えられるようになっています。
- **ルール**: ページが実行される場所、`window.velxio` API、シミュレーション時間に基づく物理、および World を書く 2 つの方法（キットのシーンまたは自由なページ）。
- **回答方法**: 完全な `world.html`、変更が必要な場合は新しいファームウェア、およびピンごとの配線変更。

これを ChatGPT、Claude、Gemini、その他のチャットに貼り付け、末尾に作りたいものを任意の言語で書きます。たとえば、キャンバス上に ESP32 と 4 つのサーボがある場合:「赤い立方体を拾って箱に入れるロボットアーム」。次に World を開き、**HTML** に切り替え、すべてを回答で置き換えて **Run**（実行）を押します。

## ページが実行される場所

- Velxio の API、アカウント、Cookie にアクセスできないサンドボックス化された iframe。`localStorage` が利用できない場合があります。
- スクリプトとスタイルは、`cdn.jsdelivr.net`、`cdnjs.cloudflare.com`、`unpkg.com`、`esm.sh`、およびインラインコードからのみ読み込まれます。three.js は `https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js` から取得されます。
- スクリプトの実行時には `window.velxio` がすでに存在します。これが回路への唯一の接続です。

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

## きちんと動作する World のためのルール

1. **シミュレーション時間に基づく物理。** `f.dt` を合計し、固定ステップ（2 ms が適しています）で進め、遅延分は 0.25 s で上限を設けます。描画には `requestAnimationFrame` を使いますが、実時間で何かを動かしてはいけません。シミュレーターは実時間より遅くも速くも動作します。
2. **`f.running` が true の間だけ動かし**、`reset` 時にはすべてを開始状態に戻します。
3. **センサーの値が変わったときだけ書き込み**、距離センサーはシミュレーション時間で最大 30 ms ごととします。シーンから測定します。ラインセンサーの下の床をサンプリングし、距離センサーにはレイをキャストします。
4. **モーターの `drive` を車輪速度にマッピング**し、少し慣性（約 80 ms の一次遅れ）と小さなデッドバンドを持たせます。差動ロボットは左右の速度差で旋回します。
5. **ウィンドウに合わせる。** ページは配置先のパネルに合わせてサイズ変更されます。パネルは縦長で狭いことが多く、重要な測定値は小さなオーバーレイに表示します。

## 最小限の自由な World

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

[Romeo ESP32-S3 ライントレーサー](/docs/ja/worlds/example-romeo-line-follower/)は完全な自由な World です。独自のロボットモデルを持つ three.js シーン、テープで作られた周回路上の 3 つのラインセンサー、およびトラックに落とせる箱を検知する URM09 を備えています。

## 複数ファイルに分かれた World

千行もあるページは、あなたにとっても、それを変更しなければならない AI にとっても追いにくいものです。World の JavaScript は、ES モジュールとして `world.html` の隣の `world/` フォルダーに置くことができます。

```
sketch.ino
world.html          the frame: styles, and one line that starts the scene
world/main.js       what is in the scene and what each part of the circuit does
world/cars.js       how the cars behave
world/barrier.js    the barrier and its servo
```

`world.html` では 1 つのタグでそれを開始し、ファイル同士は相対名でインポートします。

```html
<script type="module" src="world/main.js"></script>
```

```js
// world/main.js
import * as THREE from 'three';          // from the import map of world.html
import { barrier } from './barrier.js';
```

- ファイルを追加するには、ボードのファイル一覧で **New file**（新規ファイル）を使い、フォルダー名を含めて `world/cars.js` のように名前を付けます。
- `.js` と `.mjs` ファイルのみ、最大 40 個、各 128 KB、合計 512 KB までです。スタイルは `world.html` に記述します。
- これらはブラウザーで実行されます。ボードはこれらを認識せず、フラッシュ容量にもカウントされません。

ギャラリーの[places](/docs/ja/worlds/places/)はすべてこの方法で書かれています。1 つ開いて **Run** を押し、変更してみてください。
