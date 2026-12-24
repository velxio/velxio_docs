---
title: Mundos 3D
description: Coloque seu circuito em uma cena 3D ou 2D. O firmware da placa controla o robô, e os sensores do robô leem a cena de volta.
sidebar:
  order: 1
---

Um **Mundo** coloca seu circuito em uma cena: um robô em uma pista, uma estufa, um
estacionamento, uma cozinha. O firmware roda na placa emulada exatamente como
rodaria na placa real. O que ele movimenta e acende é visto na cena, e o que
acontece na cena é o que os sensores do circuito medem. O mesmo código roda
então no hardware real.

![O seguidor de linha Romeo ESP32-S3 em seu Mundo, ao lado do circuito em execução](../../../../assets/docs/worlds/romeo-running.png)

## Abrir o Mundo

Todo projeto com uma placa tem um botão **3D** no cabeçalho da área de desenho,
ao lado do seletor de placa:

![O botão 3D ao lado do seletor de placa](../../../../assets/docs/worlds/3d-button.png)

Na primeira vez, ele abre uma introdução com quatro formas de entrar:

![A introdução do Mundo 3D](../../../../assets/docs/worlds/intro.png)

- **Open a finished project**: um circuito, seu firmware e seu Mundo, prontos
  para pressionar **Run**. Os projetos cujas peças são mais parecidas com as
  suas vêm primeiro. [Lugares do dia a dia](/docs/pt-br/worlds/places/) são os
  projetos que as pessoas mais montam: um estacionamento com cancela, uma
  estufa que se rega sozinha, uma travessia de rua, uma cozinha com alarme de
  gás. *Robôs e máquinas* são robôs sobre rodas e sobre pernas, um braço, uma
  mão e um drone, entre eles o
  [seguidor de linha Romeo ESP32-S3](/docs/pt-br/worlds/example-romeo-line-follower/).
  Todos eles estão na [galeria](https://velxio.dev/examples?facet=3d), com mais
  projetos que a introdução não mostra, como o
  [tanque Devastator](/docs/pt-br/worlds/example-devastator-tank/).
- **Create a world for this circuit**: o Velxio monta uma cena inicial a partir
  do que está na sua área de desenho. Motores viram um robô (duas ou quatro
  rodas), sensores de linha ganham uma pista marcada com fita embaixo deles, um
  sensor de distância ganha obstáculos à sua frente, e servos sozinhos viram um
  braço robótico em uma pequena mesa. Uma tela sem motor ou servo vira um
  dispositivo portátil. Um circuito sem motor DC, servo ou tela começa com uma
  cena vazia, e a introdução informa isso.
- **Build with Velxio AI**: abre o assistente ao lado do seu circuito, para que
  ele construa a cena. Veja [Auto](/docs/pt-br/ai/agent-mode/).
- **Copy AI prompt**: copia um resumo com suas placas, peças, fiação e firmware
  para ChatGPT, Claude ou Gemini, para que uma IA possa escrever qualquer Mundo
  que você descrever. Veja
  [Escreva seu próprio Mundo](/docs/pt-br/worlds/write-your-own/).

Depois que o projeto tem um Mundo, o botão 3D alterna entre o Mundo e o seu
código.

## Pressione Run

Quando a simulação começa, a área do editor mostra o Mundo e a área de desenho
fica ao lado, para que você possa ver os motores girarem no circuito enquanto o
robô se desloca. O ciclo se fecha cerca de 125 vezes por segundo:

1. O firmware define os pinos: uma direção e um ciclo de trabalho PWM para cada
   motor, um pulso para cada servo, um nível para um LED, um tom para um buzzer.
2. O Velxio lê o acionamento de cada motor (pelo driver que o circuito usar), o
   ângulo de cada servo, e se cada LED está aceso e cada buzzer está soando, e
   envia tudo para o Mundo.
3. O Mundo move o robô e mede a cena: a fita embaixo de cada sensor de linha, o
   obstáculo mais próximo à frente de cada sensor de distância, a aceleração e a
   taxa de giro do robô para uma IMU.
4. O Velxio grava essas leituras nas peças de sensor, e o firmware as lê na
   próxima chamada a `digitalRead()`, `pulseIn()` ou transferência I2C.

O Mundo roda no **relógio simulado** da placa, não no tempo real. Se o seu
computador roda a simulação em meia velocidade, o robô também se move em meia
velocidade, e ainda assim fica em sincronia com o `millis()` do firmware.

## A barra do Mundo

| Controle           | O que faz                                                                                                 |
| ------------------ | --------------------------------------------------------------------------------------------------------- |
| **World / HTML**   | Mostra a cena, ou o código-fonte `world.html` por trás dela.                                               |
| **Guide**          | Uma explicação curta do Mundo, sobre a cena.                                                               |
| **Copy AI prompt** | Copia o resumo para um chat de IA externo (veja [Escreva seu próprio Mundo](/docs/pt-br/worlds/write-your-own/)). |
| **Reload**         | Reinicia o Mundo a partir do arquivo.                                                                     |
| **Full screen**    | Mostra apenas o Mundo. Pressione Esc para voltar.                                                          |

Mundos feitos com o kit de cenas do Velxio adicionam sua própria barra de
ferramentas dentro da cena: **Edit**, **Add**, **3D / 2D**, **Camera** (órbita,
seguir o robô, vista de cima) e **Reset** (colocar os robôs de volta na posição
inicial). Veja [Construir uma cena](/docs/pt-br/worlds/scene-editor/).

## 3D ou 2D

A visualização 3D precisa de WebGL. A vista superior **2D** desenha a mesma cena
e roda a mesma física sem placa de vídeo, então funciona em qualquer computador
escolar, e é a alternativa quando o 3D não está disponível.

![A arena do Devastator na vista superior 2D](../../../../assets/docs/worlds/view-2d.png)

## O que um Mundo suporta

- **Lê**: motores DC e motores com redução (atrás de um L293D, de um transistor
  ou MOSFET, de um driver integrado da placa, ou ligados diretamente a um pino),
  servos, motores de passo, LEDs e LEDs RGB, buzzers, relés, joysticks e chaves
  deslizantes. Também mostra a imagem de uma tela: os LCDs 16x2 e 20x4, OLEDs,
  TFTs e e-paper.
- **Alimenta**: sensores de distância, sensores de linha, movimento (PIR), luz,
  temperatura e umidade, umidade do solo, água, gás, chama, cartões RFID e a IMU
  MPU6050. Também pressiona botões de pressão e as teclas de um teclado.

Todas as outras peças (um display de 7 segmentos, um potenciômetro, uma fita de
LEDs) continuam funcionando na área de desenho. A lista completa, com receitas
de firmware: [Motores e sensores](/docs/pt-br/worlds/motors-and-sensors/).

## É um arquivo, e uma pasta quando cresce

Um Mundo é o `world.html`, no grupo de arquivos da placa, ao lado do sketch. Um
Mundo com mais de algumas centenas de linhas é mais fácil de ler e de alterar em
partes: seu JavaScript pode ir para uma pasta `world/` ao lado da página, uma
coisa em cada arquivo (veja
[Escreva seu próprio Mundo](/docs/pt-br/worlds/write-your-own/#um-world-em-vários-arquivos)).

Ambos são salvos, compartilhados e exportados com o projeto, e nunca vão para a
placa: não são compilados, não são gravados na memória flash e não são copiados
para o cartão microSD. Exclua o `world.html` e o projeto fica sem Mundo.
