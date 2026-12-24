---
title: Lugares do dia a dia
description: Projetos prontos com um circuito, seu firmware e uma cena 3D que o circuito controla. Abra um, pressione Run e transforme-o em seu.
sidebar:
  order: 1.5
---

Estes são os projetos que mais pessoas montam, cada um pronto: o circuito, o firmware e um [World](/docs/pt-br/worlds/overview/) onde ele funciona. O sensor ultrassônico do circuito mede o carro que espera na cancela, e a cancela sobe porque o servo do circuito girou. Corte um fio na tela e ele para de funcionar na cena também.

Abra um, pressione **Run** e use os botões da cena. Salve-o e ele vira um projeto seu, para alterar como quiser.

## Ruas e carros

### Estacionamento com cancela

![Um carro espera na cancela do estacionamento, sob a placa que conta as vagas livres](../../../../assets/docs/worlds/place-parking.webp)

[Abrir o projeto](https://velxio.dev/example/uno-smart-parking-3d).
Arduino Uno, quatro HC-SR04, um servo, um LCD 16x2 com I2C, dois LEDs.

Um HC-SR04 vê o carro na entrada, três vigiam as vagas. A cancela só sobe quando há uma vaga livre, e espera até o carro passar para descer. O LCD mostra quantas vagas restam.

- **Na cena:** envie carros, faça um carro estacionado sair clicando nele, ou inicie um horário de pico. **Sensors** mostra ou oculta o que cada HC-SR04 vê.
- **Para alterar:** a distância em que um carro conta como esperando (`CAR_WAITING`) e como estacionado (`SPACE_TAKEN`).

### Semáforo com botão de travessia

![Pessoas atravessam na faixa de pedestres enquanto um carro espera no sinal vermelho](../../../../assets/docs/worlds/place-crossing.webp)

[Abrir o projeto](https://velxio.dev/example/uno-traffic-light-crossing-3d).
Arduino Uno, cinco LEDs, um botão, um HC-SR04.

Três LEDs são o semáforo dos carros e dois o dos pedestres. Alguém pressiona o botão, o programa procura um momento sem carros, os para e deixa os pedestres passarem, e o verde pisca antes de terminar.

- **Na cena:** envie pessoas e carros, ou alguém com pressa que não olha o semáforo.
- **Para alterar:** todos os tempos do semáforo estão no topo do sketch (`WALK_TIME`, `YELLOW_TIME`, `LONGEST_WAIT`).

### Sensor de estacionamento de garagem

![Um carro dá ré na garagem em direção ao sensor de distância e às três lâmpadas na parede](../../../../assets/docs/worlds/place-garage.webp)

[Abrir o projeto](https://velxio.dev/example/uno-garage-parking-sensor-3d).
Arduino Uno, um HC-SR04, três LEDs, um buzzer.

O HC-SR04 na parede de fundo mede a distância até o carro. A luz passa de verde para amarela e vermelha, e o buzzer apita mais rápido conforme o carro se aproxima.

- **Na cena:** dirija o carro com as teclas de seta, com os dois pedais ou arrastando-o, e pare na linha. **Follow the light** dirige por você.
- **Para alterar:** `SLOW_DOWN` e `STOP`, as distâncias da luz amarela e da vermelha, e a velocidade com que o buzzer apita.

### Luminárias de rua

![Três luminárias de rua acesas à noite enquanto alguém passa pelas casas](../../../../assets/docs/worlds/place-lamps.webp)

[Abrir o projeto](https://velxio.dev/example/uno-street-lamps-3d).
Arduino Uno, um sensor de luz, um sensor PIR, três LEDs.

De dia as luminárias ficam apagadas, à noite uma acende, e todas as três quando alguém passa. É um bom primeiro projeto: o sketch é curto, e o World mostra por que isso importa, porque no escuro as pessoas tropeçam na caixa na calçada.

- **Na cena:** mova o sol do meio-dia para a noite e mande alguém passear.
- **Para alterar:** `DARK` e `BRIGHT`. O sensor fornece um número maior quando há menos luz.

## Casa e quintal

### Sala inteligente

![Uma sala de estar com suas lâmpadas, a persiana, o ventilador e a tela na parede](../../../../assets/docs/worlds/place-room.webp)

[Abrir o projeto](https://velxio.dev/example/esp32-smart-room-3d).
ESP32, um sensor PIR, um sensor de luz, um DHT22, dois LEDs, um servo, um ventilador atrás de um transistor, um OLED.

As lâmpadas só acendem quando está escuro e há alguém ali, e o ventilador só gira quando está calor e há alguém ali. A persiana fecha quando o sol está forte, mesmo em uma sala vazia. Um medidor compara o consumo de energia com o de uma sala em que tudo fica ligado.

- **Na cena:** faça alguém entrar e sair, mova o sol, ligue o aquecedor, ou deixe a pessoa dormir: um PIR vê movimento, não pessoas.
- **Para alterar:** `EMPTY_AFTER`, o tempo sem movimento até as lâmpadas apagarem, e `DARK` e `NOT_DARK`, os dois limites de luz para as lâmpadas.

### Ventilador de sala de aula

![Uma sala de aula com seus alunos, o ventilador na parede e o termômetro](../../../../assets/docs/worlds/place-fan.webp)

[Abrir o projeto](https://velxio.dev/example/uno-temperature-fan-3d).
Arduino Uno, um DHT22, um potenciômetro, um ventilador atrás de um MOSFET, um LCD 16x2 com I2C, um LED.

O botão define a temperatura desejada. Quanto mais quente está a sala, mais rápido gira o ventilador na janela, e perto da meta ele para.

- **Na cena:** comece e termine a aula, deixe o sol entrar, ou mude o quão quente está lá fora. Um ventilador não faz frio: em um dia quente, ele traz o calor para dentro.
- **Para alterar:** gire o botão na tela, ou altere `START` e `FULL`, quantos graus de excesso de calor iniciam o ventilador e o levam à velocidade máxima.

### Cozinha com alarme de gás e incêndio

![Uma cozinha com o botijão de gás, a válvula, o fogão, o ventilador e o alarme](../../../../assets/docs/worlds/place-kitchen.webp)

[Abrir o projeto](https://velxio.dev/example/uno-gas-fire-kitchen-3d).
Arduino Uno, um sensor de gás, um sensor de chama, um servo, um ventilador atrás de um MOSFET, um buzzer, dois LEDs.

Quando há gás, o servo fecha a válvula, o ventilador limpa o ar e o buzzer soa. O gás só volta quando o ar estiver limpo por um tempo.

- **Na cena:** deixe escapar gás sem chama, acenda o fogão, ou ponha fogo em um pano, e compare o que os dois sensores leem.
- **Para alterar:** `GAS_ALARM` e `FIRE_ALARM`, e veja o que acontece quando eles estão muito próximos do valor normal.

É uma lição sobre sensores. Gás de verdade precisa de um detector certificado.

### Alarme noturno

![Uma casa à noite, um ladrão que sai pela janela e a lâmpada vermelha do alarme](../../../../assets/docs/worlds/place-alarm.webp)

[Abrir o projeto](https://velxio.dev/example/esp32-night-alarm-3d).
ESP32, um sensor PIR, um HC-SR04, um botão, um buzzer, dois LEDs.

O botão arma o alarme e dá cinco segundos para sair. Depois, o HC-SR04 vigia a porta da frente e o PIR, a sala de estar.

- **Na cena:** mande um ladrão pela porta ou pela janela, ou traga o dono para casa, que tem cinco segundos para pressionar o botão.
- **Para alterar:** `EXIT_TIME` e `ENTRY_TIME`.

### Fechadura de porta com teclado

![Um visitante digita o código no teclado ao lado da porta](../../../../assets/docs/worlds/place-door.webp)

[Abrir o projeto](https://velxio.dev/example/uno-keypad-door-lock-3d).
Arduino Uno, um teclado 4x4, um LCD 16x2 com I2C, um servo, dois LEDs, um buzzer.

Os quatro dígitos corretos recolhem o ferrolho por cinco segundos. Depois de três códigos errados, a fechadura recusa por um tempo.

- **Na cena:** clique nas teclas na parede, ou digite no seu teclado, e empurre a porta. Um estranho tenta os códigos que as pessoas mais gostam.
- **Para alterar:** `CODE`, o tempo que o ferrolho fica recolhido, e o que três códigos errados fazem. O amigo na cena digita o código antigo até você alterar `FRIEND_CODE` em `world/main.js` também.

### Lixeira inteligente

![A tampa da lixeira abre quando alguém chega com lixo](../../../../assets/docs/worlds/place-bin.webp)

[Abrir o projeto](https://velxio.dev/example/uno-smart-bin-3d).
Arduino Uno, dois HC-SR04, um servo, um botão, um buzzer, dois LEDs.

Um HC-SR04 na frente vê quem chega e o servo levanta a tampa. O outro, under a tampa, mede a altura do lixo. Quando a lixeira está cheia, a tampa fica fechada.

- **Na cena:** envie pessoas com lixo. Quando a tampa não abre, elas jogam o lixo no chão, até alguém esvaziar a lixeira.
- **Para alterar:** `SOMEBODY`, a distância que abre a tampa, e `BIN_FULL`.

### Radar

![O sensor varre o campo e a tela desenha o que encontra](../../../../assets/docs/worlds/place-radar.webp)

[Abrir o projeto](https://velxio.dev/example/esp32-radar-3d).
ESP32, um HC-SR04 em um servo, um OLED, um LED, um buzzer.

O servo gira o HC-SR04 de um lado para o outro e o OLED desenha o que ele encontra. A menos de um metro, o LED e o buzzer dão o alarme.

- **Na cena:** arraste a caixa, o pato e o avião sobre o campo, ou deixe um gato se aproximar sorrateiramente do peixe. O radar só sabe o que seu feixe atravessa.
- **Para alterar:** `TOO_NEAR`, o tamanho dos passos (`STEP`) e quanto tempo o servo tem para cada um (`SETTLE`).

## Água e plantas

### Estufa

![A estufa com suas plantas, a bomba, o reservatório de água e a tela](../../../../assets/docs/worlds/place-farm.webp)

[Abrir o projeto](https://velxio.dev/example/esp32-smart-farm-3d).
ESP32, um sensor de umidade do solo, um DHT22, uma bomba atrás de um transistor, um servo, um OLED, um LED.

A bomba rega o canteiro quando o solo está seco, e o servo abre o teto quando o ar está quente.

- **Na cena:** mova o sol para um meio-dia quente, deixe chover pelo teto aberto, ou regue à mão. Plantas sem água murcham e secam, e um canteiro alagado as afoga.
- **Para alterar:** `START_WATER` e `STOP_WATER`. Aproxime-os e observe com que frequência a bomba liga.

### Caixa d'água

![A caixa d'água na torre, a bomba no poço e o painel com três lâmpadas](../../../../assets/docs/worlds/place-tank.webp)

[Abrir o projeto](https://velxio.dev/example/esp32-water-tank-3d).
ESP32, um HC-SR04, uma bomba atrás de um transistor, três LEDs, um botão, um buzzer.

O HC-SR04 olha para baixo, para a água, e o programa enche a caixa entre dois limites. Quando a bomba liga e a água não sobe, ele para, faz o buzzer soar e espera pelo botão.

- **Na cena:** abra a torneira no jardim, ou seque o poço.
- **Para alterar:** `START_FILL` e `STOP_FILL`, e quanto tempo a bomba tem para fazer a água subir (`MUST_RISE_IN`).

## Como um lugar é escrito

O World de cada projeto é uma pasta. `world.html` é curto, e o resto fica em `world/`, um pequeno arquivo para cada coisa:

| Arquivo | O que há nele |
| --- | --- |
| `sketch.ino` | O firmware. Não sabe nada da cena |
| `world.html` | A página: algumas linhas que carregam `world/main.js` |
| `world/main.js` | Os nomes das peças, a cena, seus botões e o que acontece em cada passo |
| `world/circuit.js` | As peças do circuito, pelos nomes delas na tela |
| `world/stage.js` | A câmera, a luz e o chão |
| `world/panel.js` | Os botões e os números sobre a cena |
| Os outros | Uma coisa em cada um: `barrier.js`, `car.js`, `lamp.js`, `water.js`, `person.js` |

No topo de `main.js` estão os nomes das peças, os mesmos da tela:

```js
const SONAR_GATE = 'sonarGate';
const SERVO = 'barrier';
const LED_FREE = 'ledFree', LED_FULL = 'ledFull';
```

Se você levar a cena para um circuito seu, em que as peças têm outros nomes, altere-os ali. Quando falta uma peça, o painel da cena diz qual.

Como um World conversa com o circuito está em [Escreva seu próprio World](/docs/pt-br/worlds/write-your-own/).

## Peça um ao Velxio AI

Em [**Auto**](/docs/pt-br/ai/agent-mode/), diga o que você precisa, por exemplo *um estacionamento com cancela e um Arduino Uno*. O Velxio AI parte do projeto pronto: ele traz o circuito e o programa, e avisa que há um World para ele.

O World vem quando você quiser. Diga *em 3D* no seu pedido, ou *adicione o World 3D* depois, e a cena é adicionada ao circuito na sua tela, que permanece como está.

Você também pode pedir mudanças na cena: diga o que quer ver, e ele edita o único arquivo que contém isso.
