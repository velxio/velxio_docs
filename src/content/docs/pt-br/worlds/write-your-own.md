---
title: Escreva seu próprio World
description: Deixe uma IA escrever um World a partir de um prompt que carrega todo o seu projeto, ou escreva world.html você mesmo com a API window.velxio.
sidebar:
  order: 4
---

`world.html` é uma página HTML simples. Qualquer coisa que o [kit de cena](/docs/pt-br/worlds/scene-editor/)
não consegue desenhar (uma máquina, uma sala, um jogo, um robô personalizado) pode ser uma página sua,
escrita à mão ou por uma IA.

Para um modelo em uma mesa, com a placa real, seus componentes e seus fios, você não
começa com uma página vazia: [velxio/bench](/docs/pt-br/worlds/bench/) os coloca lá.

## Com uma IA

Pressione **Copy AI prompt** (Copiar prompt de IA), na introdução 3D ou na barra do World. O
prompt é um briefing completo, montado a partir do seu projeto naquele momento:

- **Seu projeto, lido do canvas**: cada placa, cada componente (com
  configurações curtas, como a cor de um LED), a fiação como nets (quais pinos estão
  unidos, inclusive através de breadboards) e os arquivos de firmware.
- **O que um World pode ler e escrever**, para os componentes que você tem e para cada
  componente que um World suporta, para que a IA possa dizer qual componente adicionar e como
  ligá-lo.
- **As regras**: onde a página roda, a API `window.velxio`, física em
  tempo simulado e as duas formas de escrever um World (uma cena de kit ou uma página livre).
- **Como responder**: o `world.html` completo, o novo firmware se ele precisar
  mudar e as mudanças de fiação pino a pino.

Cole-o no ChatGPT, Claude, Gemini ou em qualquer outro chat, e escreva no final o que você
quer construir, em qualquer idioma. Por exemplo, com um ESP32 e
quatro servos no canvas: "um braço robótico que pega o cubo vermelho e o solta
na caixa". Depois abra o World, mude para **HTML**, substitua tudo pela
resposta e pressione **Run** (Executar).

## Onde a página roda

- Um iframe em sandbox, sem acesso à API do Velxio, à sua conta ou aos seus
  cookies. `localStorage` pode estar ausente.
- Scripts e estilos são carregados somente de `cdn.jsdelivr.net`, `cdnjs.cloudflare.com`,
  `unpkg.com` e `esm.sh`, além de código inline. O three.js vem de
  `https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js`.
- `window.velxio` já existe quando seus scripts são executados. É o único link
  para o circuito.

## A API velxio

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

## Regras para um World que se comporta bem

1. **Física em tempo simulado.** Some `f.dt` e avance com um passo fixo
   (2 ms funciona bem), limitando o acúmulo a 0,25 s. Desenhe com
   `requestAnimationFrame`, mas nunca mova nada pelo tempo real: o
   simulador pode rodar mais devagar ou mais rápido que o tempo real.
2. **Mova somente enquanto `f.running` for verdadeiro**, e coloque tudo de volta no
   estado inicial em `reset`.
3. **Grave em um sensor somente quando o valor dele mudar**, e em um sensor de distância no
   máximo a cada 30 ms de tempo simulado. Meça a partir da cena: amostre o
   piso sob um sensor de linha, lance um raio para um sensor de distância.
4. **Mapeie o acionamento de um motor para a velocidade da roda** com um pouco de
   inércia (um atraso de primeira ordem de cerca de 80 ms) e uma pequena zona morta. Um
   robô diferencial gira pela diferença entre seus dois lados.
5. **Adapte-se à janela.** A página é redimensionada com o painel em que está, que muitas vezes é
   alto e estreito, e mostra as leituras importantes em uma pequena sobreposição.

## Um World livre mínimo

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

O [seguidor de linha Romeo ESP32-S3](/docs/pt-br/worlds/example-romeo-line-follower/)
é um World livre completo: uma cena three.js com seu próprio modelo de robô, três
sensores de linha em um circuito com fita e um URM09 que vê uma caixa que você pode soltar
na pista.

## Um World em vários arquivos

Uma página de mil linhas é difícil de acompanhar, para você e para uma IA que precise
alterá-la. O JavaScript de um World pode ficar em uma pasta `world/` ao lado de
`world.html`, como módulos ES:

```
sketch.ino
world.html          the frame: styles, and one line that starts the scene
world/main.js       what is in the scene and what each part of the circuit does
world/cars.js       how the cars behave
world/barrier.js    the barrier and its servo
```

`world.html` o inicia com uma tag, e os arquivos importam uns aos outros pelos
nomes relativos deles:

```html
<script type="module" src="world/main.js"></script>
```

```js
// world/main.js
import * as THREE from 'three';          // from the import map of world.html
import { barrier } from './barrier.js';
```

- Para adicionar um arquivo, use **New file** (Novo arquivo) na lista de arquivos da placa e nomeie-o com
  a pasta: `world/cars.js`.
- Somente arquivos `.js` e `.mjs`, até 40 deles, 128 KB cada e 512 KB no
  total. Estilos ficam em `world.html`.
- Eles são executados no navegador. A placa nunca os vê, e eles não contam
  contra a flash dela.

Os [lugares](/docs/pt-br/worlds/places/) da galeria são todos escritos assim:
abra um, pressione **Run** e altere-o. A biblioteca que eles usam tem uma página
própria: [Crie uma cena com velxio/bench](/docs/pt-br/worlds/bench/). Um World que a importa
não precisa de import map: `three` e `three/addons/` já estão lá por conta própria.
