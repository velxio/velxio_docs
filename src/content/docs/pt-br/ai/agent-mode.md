---
title: "Auto: constrói para você"
description: Diga o que você quer e o assistente posiciona as peças, conecta tudo, escreve o código, executa e corrige até funcionar.
sidebar:
  order: 2
---

No **Auto** você diz o que quer e o assistente constrói no seu canvas
enquanto você observa. Ele posiciona as peças, conecta tudo, escreve o
código, compila, executa e corrige o circuito ou o código até funcionar:

![O painel de IA no Auto](../../../../assets/docs/ai/mode-auto.png)

Experimente pedir:

- _"Construa um semáforo com 3 LEDs."_
- _"Adicione um display OLED a esta placa e mostre um contador nele."_
- _"As leituras do meu botão estão com bouncing. Corrija o sketch."_
- _"Converta este projeto para MicroPython."_

O Auto vem com os planos Maker e Pro. No Free você pode ter o mesmo pedido
planejado passo a passo no [Plano](/docs/pt-br/ai/plan-mode/).

## Você mantém o controle

- Tudo fica no seu projeto normal: as peças aparecem no canvas e as edições
  no editor de código. Veja o que ele fez, mude ou peça o próximo passo.
- **Parar** encerra a tarefa na hora.
- **Desfazer este turno**, abaixo da última resposta, deixa o projeto como
  estava antes dessa resposta.
- Quando uma compilação ou uma execução falha, o assistente lê a saída do
  compilador e o monitor serial, como você faria, e tenta de novo.

## Trabalhando bem com o Auto

- **Peça passos pequenos**: "adicione um DHT22 e imprima a temperatura" traz
  resultados melhores do que uma página de requisitos.
- **Para um projeto grande, comece no Plano**: leia os passos, mude o que
  não gostar e clique em **Construir**.
- **Deixe-o terminar**: uma tarefa pode ter muitas ações (posicionar,
  conectar, programar, compilar, executar), e o painel diz o que ele está
  fazendo.
- **Anexe uma imagem** do circuito que você quer reproduzir: ele consegue
  trabalhar a partir de uma foto ou de um esquemático.

## O que ele usa

O Auto usa **créditos**: uma solicitação gasta o que o trabalho dela custa,
somado e arredondado para cima uma única vez. Uma pergunta costuma gastar de 1
a 3, uma mudança pequena de 2 a 6, e algo grande, como uma parte nova de um
jogo grande, de 15 a 40. Abaixo da última resposta você vê quantos ela gastou,
e abaixo da caixa de mensagem quantos você já usou hoje. Quando os créditos do
dia acabam, o [Perguntar](/docs/pt-br/ai/chat/) continua funcionando. Veja
[planos](/docs/pt-br/getting-started/plans/).
