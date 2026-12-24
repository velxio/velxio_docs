---
title: Projetos do dia a dia
description: Projetos finalizados com um circuito, seu firmware e um protótipo 3D que o circuito controla. Abra um, pressione Run e transforme-o em seu.
sidebar:
  order: 1.5
---

Estes são os projetos que as pessoas mais montam, cada um finalizado: o circuito, o firmware e um [World](/docs/pt-br/worlds/overview/) com o protótipo sobre uma mesa. A placa, a protoboard, os sensores e os fios dele são os do circuito, em tamanho real. O sensor ultrassônico mede o carro que espera na cancela, e a cancela sobe porque o servo girou. Corte um fio na tela e ele também para de funcionar na mesa.

Abra um, pressione **Run** (Executar) e use os botões da cena. **Electronics** (Eletrônica) leva você para perto da placa. Salve o projeto e ele passa a ser seu, para alterar como quiser.

## Ruas e carros

### Estacionamento com cancela

![Um carro vermelho espera na cancela do estacionamento, ao lado do Arduino, da protoboard e do LCD](../../../../assets/docs/worlds/place-parking.webp)

[Abrir o projeto](https://velxio.dev/example/uno-smart-parking-3d).
Arduino Uno, quatro HC-SR04, um servo, um LCD 16x2 com I2C, dois LEDs.

Um HC-SR04 vê o carro na entrada, três vigiam as vagas. A cancela só sobe quando há uma vaga livre, e espera até o carro passar antes de descer. O LCD informa quantas vagas restam.

- **Na cena:** envie carros, faça um carro estacionado sair clicando nele, ou inicie um horário de pico. **Sensors** (Sensores) mostra ou oculta o que cada HC-SR04 vê.
- **Para alterar:** a distância em que um carro conta como esperando (`CAR_WAITING`) e como estacionado (`SPACE_TAKEN`).

### Semáforo com botão de travessia

![Dois semáforos em uma faixa de pedestres, um carro azul em miniatura espera e duas figuras atravessam, ao lado do Arduino](../../../../assets/docs/worlds/place-crossing.webp)

[Abrir o projeto](https://velxio.dev/example/uno-traffic-light-crossing-3d).
Arduino Uno, cinco LEDs, um botão de pressão, um HC-SR04.

Os carros têm sinal verde até alguém pressionar o botão. Então o programa espera um momento sem carro por perto, nunca por mais de doze segundos, para os carros e deixa as pessoas atravessarem.

- **Na cena:** envie pessoas e carros, pressione o botão você mesmo, ou mande alguém apressado que não olha o semáforo.
- **Para alterar:** `CAR_NEAR`, o quão perto um carro precisa estar para contar, e `LONGEST_WAIT`, o tempo máximo que as pessoas esperam depois de pressionar o botão.

### Sensor de estacionamento na garagem

![Um carro azul em miniatura dá ré em uma garagem de compensado, com o sensor de distância e três LEDs na parede do fundo](../../../../assets/docs/worlds/place-garage.webp)

[Abrir o projeto](https://velxio.dev/example/uno-garage-parking-sensor-3d).
Arduino Uno, um HC-SR04, três LEDs, um buzzer.

O HC-SR04 na parede do fundo mede a distância até o carro. A luz passa de verde para amarelo e para vermelho, e o buzzer apita mais rápido conforme o carro se aproxima.

- **Na cena:** leve o carro para dentro com as setas do teclado, com os dois pedais ou arrastando-o, e pare na linha. **Follow the light** (Seguir a luz) dirige por você.
- **Para alterar:** `SLOW_DOWN` e `STOP`, as distâncias da luz amarela e da vermelha, e `BEEP_FAST` e `BEEP_SLOW`, a frequência com que o buzzer apita.

### Luminárias de rua

![Casas de cartão ao anoitecer com três luminárias de rua, a do meio acesa sobre uma figura na calçada, ao lado do Arduino](../../../../assets/docs/worlds/place-lamps.webp)

[Abrir o projeto](https://velxio.dev/example/uno-street-lamps-3d).
Arduino Uno, três LEDs, um sensor de luz, um sensor PIR.

Durante o dia, as três luminárias ficam apagadas. Quando escurece, a do meio acende, e todas as três acendem por alguns segundos quando alguém passa.

- **Na cena:** mova o sol do meio-dia para a noite e mande alguém caminhar. Sem uma luminária, a pessoa tropeça na caixa na calçada. Um medidor compara o consumo de energia com luminárias que nunca apagam.
- **Para alterar:** `DARK` e `BRIGHT`, os dois limites de luz, e `STAY_ON`, por quanto tempo as luminárias ficam acesas depois do último movimento.

## Casa

### Sala inteligente

![Uma maquete de sala de estar com uma luminária acesa, a persiana no servo e o ventilador na parede, ao lado do ESP32 e do OLED](../../../../assets/docs/worlds/place-room.webp)

[Abrir o projeto](https://velxio.dev/example/esp32-smart-room-3d).
ESP32, um sensor PIR, um sensor de luz, um DHT22, dois LEDs, um servo, um ventilador atrás de um transistor, um OLED.

As luminárias só acendem quando está escuro e há alguém no local, e o ventilador só gira quando está calor e há alguém no local. A persiana fecha quando o sol está forte, inclusive em uma sala vazia. Um medidor compara o consumo de energia com uma sala em que tudo fica ligado.

- **Na cena:** faça alguém entrar e sair, mova o sol, ligue o aquecedor ou deixe a pessoa dormir: um PIR vê movimento, não pessoas.
- **Para alterar:** `EMPTY_AFTER`, o tempo sem movimento até as luminárias apagarem, e `DARK` e `NOT_DARK`, os dois limites de luz para as luminárias.

### Ventilador com termostato

![Uma caixa transparente com duas lâmpadas, um termômetro e um ventilador, ao lado do Arduino, de um botão giratório e de um LCD](../../../../assets/docs/worlds/place-fan.webp)

[Abrir o projeto](https://velxio.dev/example/uno-temperature-fan-3d).
Arduino Uno, um DHT22, um potenciômetro, um ventilador atrás de um MOSFET, um LCD 16x2 com I2C, um LED.

Duas lâmpadas aquecem o ar de uma caixa transparente, e o botão giratório define a temperatura desejada dentro dela. Quanto mais quente a caixa está, mais rápido o ventilador sopra o ar para fora, e, perto da meta, ele para.

- **Na cena:** gire o botão giratório com o mouse, ligue cada lâmpada ou altere a temperatura lá fora. Um ventilador não produz frio: em um dia quente, ele traz o calor para dentro.
- **Para alterar:** `START` e `FULL`, quantos graus acima do desejado fazem o ventilador começar e atingir a velocidade máxima.

### Alarme de gás e incêndio

![Um botijão de gás, um cano de cobre com uma válvula girada por um servo, um queimador e um exaustor, ao lado do Arduino](../../../../assets/docs/worlds/place-kitchen.webp)

[Abrir o projeto](https://velxio.dev/example/uno-gas-fire-kitchen-3d).
Arduino Uno, um sensor de gás, um sensor de chama, um servo, um ventilador atrás de um MOSFET, um buzzer, dois LEDs.

Quando há gás, o servo fecha a válvula, o ventilador purifica o ar e o buzzer soa. O gás só volta quando o ar fica limpo por um tempo.

- **Na cena:** deixe vazar gás sem chama, acenda o fogão ou ponha fogo em um pano, e compare o que os dois sensores leem.
- **Para alterar:** `GAS_ALARM` e `FIRE_ALARM`, e veja o que acontece quando eles ficam muito próximos do valor normal.

É uma lição sobre sensores. Gás real precisa de um detector certificado.

### Fechadura de porta com teclado

![Uma caixa de madeira com um relógio de bolso atrás da janela, um servo segura o ferrolho da porta, ao lado do teclado e do LCD](../../../../assets/docs/worlds/place-door.webp)

[Abrir o projeto](https://velxio.dev/example/uno-keypad-door-lock-3d).
Arduino Uno, um teclado 4x4, um LCD 16x2 com I2C, um servo, dois LEDs, um buzzer.

Os quatro dígitos corretos recuam o ferrolho da caixa por cinco segundos. Depois de três códigos errados, a fechadura recusa por um tempo.

- **Na cena:** clique nas teclas e empurre a porta. O código está no bilhete amarelo. Um estranho tenta os códigos que as pessoas mais gostam.
- **Para alterar:** `CODE`, `OPEN_TIME`, por quanto tempo o ferrolho fica recuado, e `MOST_WRONG`, quantos códigos errados são necessários até a fechadura recusar.

### Alarme noturno

![Uma maquete de casa aberta, uma figura na porta em frente ao HC-SR04 e um LED vermelho aceso acima dela, ao lado do ESP32](../../../../assets/docs/worlds/place-alarm.webp)

[Abrir o projeto](https://velxio.dev/example/esp32-night-alarm-3d).
ESP32, um sensor PIR, um HC-SR04, um botão de pressão, dois LEDs, um buzzer.

O botão arma o alarme e dá cinco segundos para sair. Depois, o HC-SR04 vigia a porta da frente e o sensor PIR, a sala de estar. Quem entra pela porta tem cinco segundos para pressionar o botão, porque pode ser o dono. Quem se move na sala de estar entrou por outro caminho, e a sirene soa imediatamente.

- **Na cena:** mande um ladrão pela porta ou pela janela, e traga o dono para casa. Pressione o botão enquanto o dono está fora, mande um ladrão e veja o diamante sumir.
- **Para alterar:** `EXIT_TIME` e `ENTRY_TIME`, o tempo para sair e para pressionar o botão, e `IN_THE_DOOR`, o quão perto alguém precisa estar para contar.

### Lixeira inteligente

![Uma lixeira de papel com a tampa aberta levantada por um servo, uma bola de papel cai dentro dela](../../../../assets/docs/worlds/place-bin.webp)

[Abrir o projeto](https://velxio.dev/example/uno-smart-bin-3d).
Arduino Uno, dois HC-SR04, um servo, um botão de pressão, um buzzer, dois LEDs.

Um HC-SR04 na frente vê quem se aproxima e o servo levanta a tampa. O outro, sob a tampa, mede a altura do papel. Quando a lixeira está cheia, a tampa permanece fechada.

- **Na cena:** jogue papel com os botões ou arraste uma bola sobre a lixeira você mesmo. Quando a tampa não abre, a bola fica sobre a mesa, até você esvaziar a lixeira.
- **Para alterar:** `SOMEBODY`, a distância que abre a tampa, e `BIN_FULL`.

### Radar

![Um sensor de distância gira em um servo sobre uma escala impressa na mesa, com uma xícara, uma lata e uma caixa ao redor](../../../../assets/docs/worlds/place-radar.webp)

[Abrir o projeto](https://velxio.dev/example/esp32-radar-3d).
ESP32, um HC-SR04 em um servo, um OLED, um LED, um buzzer.

O servo gira o HC-SR04 de um lado para o outro e o OLED desenha o que ele encontra. A menos de 7 cm, o LED e o buzzer dão o alarme.

- **Na cena:** arraste a xícara, a caixa e a lata sobre o papel e compare a escala dele com a tela, ou deixe os carrinhos se aproximarem sorrateiramente do radar. Ele só sabe o que seu feixe atravessa.
- **Para alterar:** `TOO_NEAR`, o tamanho dos passos (`STEP`) e quanto tempo o servo tem para cada um (`SETTLE`).

## Água e plantas

### Estufa

![Uma estufa em miniatura com pés de tomate, o telhado levantado por um servo, uma bomba em um pote de água e o ESP32](../../../../assets/docs/worlds/place-farm.webp)

[Abrir o projeto](https://velxio.dev/example/esp32-smart-farm-3d).
ESP32, um sensor de umidade do solo, um DHT22, uma bomba atrás de um transistor, um servo, um OLED, um LED.

A bomba rega o canteiro quando o solo está seco, e o servo abre o telhado quando o ar está quente.

- **Na cena:** mova o sol para um meio-dia quente, deixe chover pelo telhado aberto ou regue à mão. Plantas sem água murcham e secam, e um canteiro alagado as afoga.
- **Para alterar:** `START_WATER` e `STOP_WATER`. Aproxime-os e veja com que frequência a bomba liga.

### Reservatório de água

![Um reservatório transparente sobre uma caixa de madeira, uma mangueira vinda da bomba no poço, e três LEDs que indicam cheio, bom e baixo](../../../../assets/docs/worlds/place-tank.webp)

[Abrir o projeto](https://velxio.dev/example/esp32-water-tank-3d).
ESP32, um HC-SR04, uma bomba atrás de um transistor, três LEDs, um botão de pressão, um buzzer.

O HC-SR04 olha para baixo, para a água, e o programa enche o reservatório entre dois limites. Quando a bomba liga e a água não sobe, ele para, aciona o buzzer e espera pelo botão.

- **Na cena:** abra a torneira ou seque o poço.
- **Para alterar:** `START_FILL` e `STOP_FILL`, e quanto tempo a bomba tem para fazer a água subir (`MUST_RISE_IN`).

## Como um protótipo é escrito

O World de cada projeto é uma pasta. `world.html` é curto, e o resto fica em `world/`, um arquivo pequeno para cada coisa:

| Arquivo | O que há nele |
| --- | --- |
| `sketch.ino` | O firmware. Não sabe nada da cena |
| `world.html` | A página: algumas linhas que carregam `world/main.js` |
| `world/main.js` | Os nomes das peças, onde cada uma fica, os botões e o que acontece em cada etapa |
| `world/circuit.js` | O que o circuito diz e ouve, pelos nomes das peças na tela |
| `world/bench.js` | Coloca a placa, a protoboard, as peças e os fios do circuito sobre a mesa |
| `world/parts.js` | Os modelos das peças reais, por nome |
| `world/print.js` | O papel sob tudo, com os nomes impressos nele |
| `world/stage.js`, `world/panel.js` | A câmera e a luz; os botões e os números sobre a cena |
| Os outros | Uma coisa cada: `sonar.js` mostra o que um HC-SR04 vê, `tank.js` é o reservatório, `car.js` o carro |

Você não posiciona um fio à mão. `main.js` diz onde ficam a placa, a protoboard e os sensores, e `bench.js` lê o circuito da sua tela e os conecta. Altere o circuito e a mesa acompanha. Isto é do estacionamento:

```js
const bench = await createBench(stage, {
  y: 6,                                     // the top of the table
  places: {
    board: { x: -203, z: -10 },
    breadboard: { x: -106, z: -10 },
    lcd: { x: -160, z: -92 },
    sonarGate: { x: 34, z: 40, turn: -62 },
  },
});
```

`lcd` e `sonarGate` são os nomes das peças na tela. Tudo é em milímetros a partir do centro da mesa: `x` para a direita, `z` na sua direção, `y` para cima. `turn` é em graus. Uma peça sem lugar próprio vai para a protoboard se puder ser encaixada, e para o lado dela se não puder.

Se você levar a cena para um circuito seu, em que as peças têm outros nomes, altere-os no topo de `main.js`. Quando falta uma peça, o painel da cena diz qual.

Como um World se comunica com o circuito está em [Escreva seu próprio World](/docs/pt-br/worlds/write-your-own/).

## Peça um ao Velxio AI

Em [**Auto**](/docs/pt-br/ai/agent-mode/) (Automático), diga o que precisa, por exemplo *um estacionamento com cancela e um Arduino Uno*. O Velxio AI parte do projeto finalizado: traz o circuito e seu programa, e informa que há um World para ele.

O World vem quando você quiser. Diga *em 3D* no seu pedido, ou *adicione o World 3D* depois, e a cena é adicionada ao circuito na sua tela, que permanece como está.

Você também pode pedir alterações na cena: diga o que quer ver, e ele edita o único arquivo que contém isso.
