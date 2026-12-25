---
title: "Auto: ele constrói para você"
description: Diga o que você quer e o assistente posiciona os componentes, faz as ligações, escreve o código, executa e corrige até funcionar.
sidebar:
  order: 2
---

No **Auto**, você diz o que quer e o assistente constrói isso no seu
canvas enquanto você observa. Ele posiciona os componentes, faz as ligações, escreve o código,
compila, executa e corrige o circuito ou o código até funcionar:

![O painel de IA no Auto](../../../../assets/docs/ai/mode-auto.png)

Experimente pedir:

- _"Monte um semáforo com 3 LEDs."_
- _"Adicione um display OLED a esta placa e mostre um contador nele."_
- _"As leituras dos meus botões estão oscilando. Corrija o sketch."_
- _"Converta este projeto para MicroPython."_

O Auto vem com os planos Maker e Pro. No Free, você pode ter a mesma
solicitação planejada passo a passo no [Plan](/docs/pt-br/ai/plan-mode/).

## Você permanece no controle

- Tudo fica no seu projeto normal: os componentes aparecem no canvas
  e as edições no editor de código. Veja o que ele fez, altere ou peça
  o próximo passo.
- **Stop** (Parar) encerra a tarefa imediatamente.
- **Undo this turn** (Desfazer esta rodada), abaixo da última resposta, devolve o projeto
  ao estado anterior àquela resposta.
- Quando uma compilação ou execução falha, o assistente lê a saída do compilador e
  o monitor serial, do mesmo jeito que você faria, e tenta de novo.

## Trabalhando bem com o Auto

- **Peça passos pequenos**: "adicione um DHT22 e imprima a temperatura" gera
  melhores resultados do que uma página de requisitos.
- **Para um projeto grande, comece no Plan**: leia os passos, altere o que não
  gostar e pressione **Build it** (Construir).
- **Deixe terminar**: uma tarefa pode ter muitas ações (posicionar, fazer as ligações, escrever código,
  compilar, executar), e o painel informa o que ele está fazendo.
- **Anexe uma imagem** de um circuito que você quer reproduzir: ele pode trabalhar
  a partir de uma foto ou de um esquemático.

## Peça um mundo 3D

Um [Mundo](/docs/pt-br/worlds/overview/) é o seu circuito em uma cena 3D: o firmware movimenta
o que está nela, e os sensores o medem. O Auto só cria um quando você pede.

- **Comece por um pronto.** _"Um estacionamento com uma cancela, em 3D"_ traz o
  projeto e a cena dele. [Projetos do dia a dia](/docs/pt-br/worlds/places/) tem todos eles.
- **Ou a partir do seu circuito.** _"Coloque este circuito em uma mesa em 3D"_ mostra a placa
  real, os componentes e os fios, e funciona na hora.
- **Depois, uma coisa de cada vez.** _"Coloque uma cancela no servo."_ Observe, diga
  o que não está certo e continue: _"Agora, um carro que o sensor detecta."_

Tem mais em [Peça um ao Velxio AI](/docs/pt-br/worlds/places/#ask-velxio-ai-for-one).

## O que ele usa

O Auto usa **credits** (créditos): uma solicitação gasta o que o trabalho custar, somado e
arredondado para cima uma única vez. Uma pergunta geralmente gasta de 1 a 3, uma pequena alteração de 2 a 6, e
uma parte grande, como uma nova seção de um jogo grande, de 15 a 40. Abaixo da última
resposta você vê quantos foram gastos, e abaixo da caixa de mensagem quantos você já usou hoje. Quando os créditos do dia acabam, [Ask](/docs/pt-br/ai/chat/) (Perguntar) ainda
funciona. Veja os [planos](/docs/pt-br/getting-started/plans/).
