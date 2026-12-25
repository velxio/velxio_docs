---
title: Mundos 3D
description: Coloque seu circuito em uma cena 3D ou 2D. O firmware da placa comanda o robô, e os sensores do robô leem a cena de volta.
sidebar:
  order: 1
---

Um **World** coloca seu circuito em uma cena: um robô em uma pista, uma estufa, um estacionamento, uma cozinha. O firmware é executado na placa emulada exatamente como seria na placa real. O que ele movimenta e acende é visto na cena, e o que acontece na cena é o que os sensores do circuito medem. O mesmo código então roda no hardware real.

![O seguidor de linha Romeo ESP32-S3 em seu World, ao lado do circuito em execução](../../../../assets/docs/worlds/romeo-running.png)

## Abrir o World

Todo projeto com uma placa tem um botão **3D** no cabeçalho do canvas, ao lado do seletor de placa:

![O botão 3D ao lado do seletor de placa](../../../../assets/docs/worlds/3d-button.png)

Na primeira vez, ele abre uma introdução com quatro formas de começar:

![A introdução ao World 3D](../../../../assets/docs/worlds/intro.png)

- **Open a finished project** (abrir um projeto pronto): um circuito, seu firmware e seu World, prontos para pressionar **Run** (Executar). Os projetos cujos componentes são mais parecidos com os seus aparecem primeiro. [Lugares do cotidiano](/docs/pt-br/worlds/places/) são os projetos que as pessoas mais montam: um estacionamento com cancela, uma estufa que se rega sozinha, um cruzamento de rua, uma cozinha com alarme de gás. *Robôs e máquinas* são robôs com rodas e com pernas, um braço, uma mão e um drone, entre eles o [seguidor de linha Romeo ESP32-S3](/docs/pt-br/worlds/example-romeo-line-follower/). Todos eles estão na [galeria](https://velxio.dev/examples?facet=3d), com mais projetos que a introdução não mostra, como o [tanque Devastator](/docs/pt-br/worlds/example-devastator-tank/).
- **Create a world for this circuit** (Criar um World para este circuito): o Velxio monta uma cena inicial a partir do que está no seu canvas. Motores viram um robô (duas ou quatro rodas), sensores de linha ganham uma pista com fita adesiva embaixo deles, um sensor de distância ganha obstáculos à sua frente, e servos sozinhos viram um braço robótico em uma pequena mesa. Uma tela sem motor ou servo vira um dispositivo portátil. Um circuito sem motor DC, servo ou tela começa com uma cena vazia, e a introdução diz isso.
- **Build with Velxio AI** (Construir com o Velxio AI): abre o assistente ao lado do seu circuito, para que ele monte a cena. Como pedir uma cena está em [Peça uma ao Velxio AI](/docs/pt-br/worlds/places/#ask-velxio-ai-for-one).
- **Copy AI prompt** (Copiar prompt de IA): copia um resumo com suas placas, componentes, ligações e firmware para o ChatGPT, Claude ou Gemini, para que uma IA possa escrever qualquer World que você descrever. Veja [Escreva seu próprio World](/docs/pt-br/worlds/write-your-own/).

Depois que o projeto tem um World, o botão **3D** alterna entre o World e o seu código.

## Pressione Run

Quando a simulação começa, a área do editor mostra o World e o canvas fica ao lado dele, para você ver os motores girarem no circuito enquanto o robô se move. O ciclo se fecha cerca de 125 vezes por segundo:

1. O firmware define os pinos: uma direção e um ciclo de trabalho PWM para cada motor, um pulso para cada servo, um nível para um LED, um tom para um buzzer.
2. O Velxio lê o acionamento de cada motor (por meio de qualquer driver que o circuito use), o ângulo de cada servo, se cada LED está aceso e se cada buzzer está soando, e envia esses dados ao World.
3. O World move o robô e mede a cena: a fita sob cada sensor de linha, o obstáculo mais próximo à frente de cada sensor de distância, a aceleração e a taxa de giro do robô para uma IMU.
4. O Velxio grava essas leituras nos componentes sensores, e o firmware as lê na próxima chamada de `digitalRead()`, `pulseIn()` ou transferência I2C.

O World roda no **relógio simulado** da placa, não no tempo real. Se o seu computador executar a simulação na metade da velocidade, o robô também se moverá na metade da velocidade, e ainda assim continuará coerente com o `millis()` do firmware.

## A barra do World

| Controle           | O que faz                                                                                                 |
| ------------------ | --------------------------------------------------------------------------------------------------------- |
| **World / HTML**   | Mostra a cena ou o código-fonte `world.html` por trás dela.                                               |
| **Guide**          | Uma explicação curta do World, exibida sobre a cena.                                                      |
| **Copy AI prompt** | Copia o resumo para um chat de IA externo (veja [Escreva seu próprio World](/docs/pt-br/worlds/write-your-own/)). |
| **Reload**         | Reinicia o World a partir do seu arquivo.                                                                 |
| **Full screen**    | Mostra apenas o World. Pressione Esc para voltar.                                                         |

Worlds feitos com o kit de cenas do Velxio adicionam sua própria barra de ferramentas dentro da cena: **Edit**, **Add**, **3D / 2D**, **Camera** (órbita, seguir o robô, de cima) e **Reset** (colocar os robôs de volta na posição inicial). Veja [Monte uma cena](/docs/pt-br/worlds/scene-editor/).

## 3D ou 2D

A visualização 3D precisa de WebGL. A vista superior **2D** desenha a mesma cena e executa a mesma física sem placa de vídeo, então funciona em qualquer computador escolar, e é a alternativa quando o 3D não está disponível.

![A arena do Devastator na vista superior 2D](../../../../assets/docs/worlds/view-2d.png)

## O que um World suporta

- **Lê**: motores DC e motores com redução (atrás de um L293D, de um transistor ou MOSFET, do driver integrado de uma placa, ou diretamente em um pino), servos, motores de passo, LEDs e LEDs RGB, buzzers, relés, joysticks e chaves deslizantes. Também mostra a imagem de uma tela: os LCDs 16x2 e 20x4, OLEDs, TFTs e e-paper.
- **Fornece**: sensores de distância, rastreadores de linha, movimento (PIR), luz, temperatura e umidade, umidade do solo, água, gás, chama, cartões RFID e a IMU MPU6050. Também pressiona botões e as teclas de um teclado matricial.

Todos os outros componentes (um display de 7 segmentos, um potenciômetro, uma fita de LEDs) continuam funcionando no canvas. A lista completa, com receitas de firmware: [Motores e sensores](/docs/pt-br/worlds/motors-and-sensors/).

## É um arquivo, e uma pasta quando cresce

Um World é `world.html`, no grupo de arquivos da placa ao lado do sketch. Um World com mais de algumas centenas de linhas é mais fácil de ler e de alterar em partes: seu JavaScript pode ficar em uma pasta `world/` ao lado da página, uma coisa em cada arquivo (veja [Escreva seu próprio World](/docs/pt-br/worlds/write-your-own/#a-world-in-several-files)). O que uma cena sobre uma mesa precisa, das peças reais ao painel, está em uma biblioteca que todo World pode importar: veja [Monte uma cena com velxio/bench](/docs/pt-br/worlds/bench/).

Ambos são salvos, compartilhados e exportados com o projeto, e nunca vão para a placa: não são compilados, não são gravados na flash e não são copiados para o cartão microSD. Apague `world.html` e o projeto fica sem World.
