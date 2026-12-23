---
title: Planos gratuitos e pagos
description: "O que os planos Free, No AI, Maker e Pro incluem, com preços, créditos de IA, limites de compilação e de tempo de execução, as placas pagas, compartilhamento, bibliotecas, integrações, minutos de CI e cobrança."
sidebar:
  order: 8
---

O Velxio é gratuito para usar, e o plano gratuito não é uma demonstração. O editor de circuitos, o editor de código, todos os componentes do catálogo exceto um, a galeria de exemplos, o WiFi com acesso à internet nas placas ESP32 e Pico W e projetos públicos ilimitados não custam nada, e toda placa pode ser posicionada, conectada e salva em todos os planos.

Os planos pagos existem para o que custa dinheiro para manter e para o que as pessoas que usam o Velxio para trabalhar pedem: as placas STM32, Raspberry Pi e UNIHIKER M10 sem limite de teste, um assistente de IA que constrói e ensina nos planos Maker e Pro (cada passo que ele dá é uma chamada ao modelo), projetos não listados e privados, exportações, integrações e minutos de CI.

Há quatro planos. O **No AI** é a bancada do Maker sem nenhum recurso de IA, para quem não quer IA nas suas ferramentas, e custa menos que o Maker. Fora isso, os níveis são cumulativos: **o Pro inclui tudo do Maker, que inclui tudo do Free.**

## Os quatro planos

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Preço, pagamento mensal | $0 | $4 / mês | $7 / mês | $19 / mês |
| Preço, pagamento anual | $0 | $36 / ano | $69 / ano | $189 / ano |
| Assistente de IA | Perguntar, Plano | Nenhum | Auto, Plano, Perguntar, Tutor | Auto, Plano, Perguntar, Tutor |
| Mensagens de IA por dia | 300, no Perguntar e no Plano | Nenhuma | 300, no Perguntar | 300, no Perguntar |
| Créditos de IA por dia, para Auto, Plano e Tutor | Nenhum | Nenhum | 1.500 | 5.000 |
| Teto de créditos de IA por mês | Nenhum | Nenhum | 15.000 | 60.000 |
| STM32, Raspberry Pi e UNIHIKER M10 | 3 sessões de teste por família | Sim | Sim | Sim |
| Tempo de execução do ESP32 | 1 hora por execução em dez placas | Sem limite | Sem limite | Sem limite |
| Compilações | 150 por dia | Ilimitadas | Ilimitadas | Ilimitadas |
| Visibilidade do projeto | Público | Público, não listado | Público, não listado | Público, não listado, privado |
| Armazenamento para bibliotecas enviadas | Sem envios | 500 MB | 500 MB | 2 GB |
| Minutos de CI por mês | Nenhum | 200 | 200 | 2.000 |

Pagar anualmente custa menos que doze pagamentos mensais: $36 em vez de $48 no No AI, $69 em vez de $84 no Maker e $189 em vez de $228 no Pro. O checkout aceita cartão (Stripe) ou PayPal, mensal ou anual.

## O assistente de IA

O assistente tem quatro modos. Dois deles funcionam no Free.

| Modo | O que faz | Planos | O que usa |
| --- | --- | --- | --- |
| [**Auto**](/docs/pt-br/ai/agent-mode/) | Conecta o circuito, escreve o código, executa e corrige até funcionar. | Maker e Pro | Créditos |
| [**Plano**](/docs/pt-br/ai/plan-mode/) (Plan) | Estuda o projeto e propõe os passos. Não altera o seu circuito nem o seu código; **Construir** passa o plano para o Auto. | Free, Maker e Pro | Créditos no Maker e no Pro, uma das mensagens do dia no Free |
| [**Perguntar**](/docs/pt-br/ai/chat/) (Ask) | Responde e explica com o seu projeto à vista: "por que meu LED não acende?", "o que significa este erro do compilador?" Não altera o seu circuito nem o seu código. | Free, Maker e Pro | Mensagens, sem créditos |
| [**Tutor**](/docs/pt-br/ai/tutor-mode/) | Guia você enquanto você constrói: propõe exercícios, verifica o que você montou, explica a teoria. | Maker e Pro | Créditos |

O plano No AI não tem assistente, nem mesmo o Perguntar, e não tem sugestões de código no editor.

### Como as mensagens são contadas

O Perguntar tem **300 mensagens por dia** só dele, em todos os planos com IA, e não gasta créditos. No Free, um pedido no Plano é uma dessas 300. O que conta é a sua mensagem: não importa quantos arquivos o assistente abra nem quantas vezes leia o monitor serial antes de responder, é uma só. A contagem recomeça às 00:00 UTC.

### Como os créditos de IA são contados

Auto e Tutor usam créditos, e o Plano também, no Maker e no Pro. Uma solicitação gasta o que o trabalho dela custa: tudo o que foi feito, somado e arredondado para cima uma única vez.

| O que você pede | Créditos que costuma gastar |
| --- | --- |
| Uma pergunta, ou algo que ele responde na hora | 1 a 3 |
| Uma mudança pequena, como mais um valor na tela | 2 a 6 |
| Uma peça nova com os fios e o código dela, ou um projeto pequeno do zero | 3 a 12 |
| Algo grande, como uma parte nova de um jogo grande | 15 a 40 |

Metade das solicitações gasta 4 créditos ou menos, e nove em cada dez gastam 15 ou menos. Abaixo da última resposta você vê quantos ela gastou, e abaixo da caixa de mensagem do chat, quantos você já usou hoje.

- O que custa é o que o assistente lê pela primeira vez e, mais do que isso, o que ele escreve. O que ele já leu no chat, ele lê de novo a cada passo por quase nada. Uma busca longa em um projeto grande gasta pouco mais do que os arquivos que ele abre.
- Se você sabe o que são tokens: um crédito são 30.000 tokens lidos pela primeira vez, 7.500 escritos ou 1.500.000 lidos de novo.
- A cota diária **é reiniciada às 00:00 UTC**. Créditos não usados não acumulam.
- O teto mensal é um segundo limite além do diário, contado ao longo do mês civil em UTC.
- Uma tarefa que já está em execução quando você atinge o número diário pode terminar, até 110 créditos além dele. A próxima espera o reinício, e o teto mensal nunca é estendido. Enquanto isso, o Perguntar continua funcionando.
- Olhar uma imagem que você anexa, ou um display no canvas, não usa créditos em nenhum modo. Tem um limite próprio: 200 vezes por dia no Maker e no Pro, 20 no Free.
- As sugestões de código inline no editor (Maker e Pro) têm a sua própria cota de 500 por dia e nunca gastam créditos.

Veja a [seção do assistente de IA](/docs/pt-br/ai/overview/) para saber o que você pode fazer em cada modo.

## Placas e simulação

**Toda placa do catálogo pode ser posicionada, conectada e salva em todos os planos**, e toda placa de microcontrolador, inclusive as STM32, roda no seu navegador por padrão: o simulador é um programa na aba. As placas Raspberry Pi e a UNIHIKER M10 também têm um motor Linux que roda nos servidores do Velxio.

| Placas | Onde rodam | Free | Planos pagos |
| --- | --- | --- | --- |
| ESP32 DevKit V1, ESP32 DevKit C V4, ESP32-CAM, Wemos Lolin32 Lite, ESP32-S3 DevKit, Arduino Nano ESP32, ESP32-C3 DevKit, ESP32-C3 SuperMini, XIAO ESP32-S3, XIAO ESP32-C3 | Seu navegador | Sim, 1 hora por execução | Sim, sem limite por execução |
| Toda outra placa de microcontrolador, como as placas Arduino (AVR), Raspberry Pi Pico e Pico W, as placas RP2350, micro:bit, M5Stack e as outras placas ESP32 e XIAO (incluindo ESP32-C6, C5 e P4) | Seu navegador | Sim, sem limite de tempo | Sim |
| **STM32** (Blue Pill, Black Pill, Nucleo-64, F4 Discovery, F407 preta, Maple Mini, Feather STM32F405, Olimex H405, Netduino) | Seu navegador | 3 sessões de teste | Sim |
| **Raspberry Pi** (Zero, 1, 2, 3, 4, 5) | Seu navegador (motor instantâneo) ou os servidores do Velxio (motor Linux) | 3 sessões de teste | Sim |
| **UNIHIKER M10** | Os mesmos dois motores do Pi | 3 sessões de teste | Sim |

Quando a hora acaba em uma dessas dez placas ESP32, a simulação para, e Run inicia uma nova hora.

As **placas pagas**, aquelas que uma conta gratuita só pode executar em sessões de teste, são a família STM32, a família Raspberry Pi e a UNIHIKER M10, e elas trazem um **selo PRO** no seletor de componentes. Qualquer pessoa ainda pode **posicioná-las**, conectar um circuito ao redor delas e salvar o projeto; só o Run é limitado. Placas parceiras como o M5Stack Cardputer, o Pimoroni Badger 2350, a família XIAO e a UNIHIKER K10 não são placas pagas: elas rodam no Free também, com o XIAO ESP32-S3 e o ESP32-C3 sujeitos à hora por execução acima.

### O teste das placas pagas

Uma conta gratuita recebe **três sessões de 15 minutos** para cada família paga: STM32, Raspberry Pi e UNIHIKER são três orçamentos separados. Uma sessão é aberta quando você pressiona Run em uma placa dessa família enquanto nenhuma sessão dela está aberta, e durante os seus 15 minutos você pode parar e iniciar quantas vezes quiser. A contagem vale para toda a vida da conta e não é reiniciada, e uma sessão é gasta qualquer que seja o motor que executa a placa: uma STM32 no seu navegador, ou um script de Raspberry Pi executado pelo motor instantâneo, gasta uma assim como um boot Linux gasta. Quando a terceira sessão termina, você ainda pode editar o circuito e o código, mas o Run pede um plano. Sem uma conta, o Run pede que você faça login primeiro.

Não há teste do Auto e do Tutor que você possa iniciar por conta própria. Um código promocional, quando você tiver um, é resgatado em **Have a code?** na [página de preços](https://velxio.dev/pricing).

O que uma Raspberry Pi simulada pode e não pode fazer hoje (dois motores, um guest Alpine em vez do Raspberry Pi OS, GPIO, I2C, SPI, 1-Wire, a UART do cabeçalho e fotos da câmera, e nenhuma entrada analógica em um GPIO, que um Pi real também não tem) está detalhado na [página do Raspberry Pi](/docs/pt-br/boards/raspberry-pi/); leia-a antes de gastar uma sessão de teste em um projeto com sensores.

### Limites em todos os planos

Dois limites valem para todos, inclusive nos planos pagos:

- Uma das dez placas ESP32 acima, uma STM32, uma Raspberry Pi ou uma UNIHIKER M10 para após **2 horas sem atividade de mouse ou teclado** na aba. Pressione Run para iniciá-la novamente.
- Uma sessão de Raspberry Pi ou UNIHIKER no **motor Linux** termina após **2 horas** no máximo, qualquer que seja o plano. Run inicia uma nova.

### Recursos pagos no simulador

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| WiFi com acesso à internet para sketches ESP32 e Pico W, nas redes integradas | Sim | Sim | Sim | Sim |
| [Suas próprias redes WiFi](/docs/pt-br/wifi-iot/esp32-wifi/#your-own-networks) (o componente WiFi Access Point) | Não | Sim | Sim | Sim |
| Internet a partir de um script de Raspberry Pi ou UNIHIKER M10 (`requests` no motor instantâneo, para sites de uma lista de permissões) | Não | Sim | Sim | Sim |
| Enviar seus próprios arquivos para um cartão microSD simulado | Não | Sim | Sim | Sim |
| [Chips personalizados](/docs/pt-br/custom-chips/overview/) e sensores programáveis, com sliders ao vivo | Sim | Sim | Sim | Sim |
| Ter a IA escrevendo um chip personalizado para você | Não | Não | Sim | Sim |
| [My Chips](/docs/pt-br/custom-chips/my-chips/): salve seus chips uma vez e reutilize-os em todos os projetos | Não | Não | Não | Sim |

O WiFi Access Point é o único componente do catálogo que precisa de um plano pago hoje; todos os outros componentes são posicionados e simulados no Free. No Free, os arquivos de dados do projeto ainda são copiados automaticamente para o cartão microSD; só o envio dos seus próprios arquivos precisa de um plano.

## Projetos e compartilhamento

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Projetos públicos (listados na galeria) | Ilimitados | Ilimitados | Ilimitados | Ilimitados |
| Projetos não listados (somente por link, ocultos da galeria) | Não | Sim | Sim | Sim |
| Projetos privados (somente você) | Não | Não | Não | Sim |
| Incorporar sem o selo "Powered by Velxio" | Não | Sim | Sim | Sim |
| Histórico e replay da simulação | Não | Não | Não | Sim |

Se um plano pago expirar, **nada é excluído**. Projetos que já são privados ou não listados mantêm essa visibilidade; você simplesmente não pode definir um projeto como não listado ou privado até assinar novamente.

## Bibliotecas e compilação

Compilar e instalar bibliotecas pelo Library Manager funciona em todos os planos. O que muda é quantas compilações por dia, se você pode enviar bibliotecas próprias e quanto espaço elas recebem:

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Library Manager + compilação | Sim | Sim | Sim | Sim |
| Compilações por dia | 150 | Ilimitadas | Ilimitadas | Ilimitadas |
| Enviar sua própria biblioteca como um `.zip` | Não | Sim | Sim | Sim |
| Armazenamento para bibliotecas enviadas | Sem envios | 500 MB | 500 MB | 2 GB |
| Fila de compilação prioritária em horários de pico | Não | Sim | Sim | Sim |

- **Sem uma conta**, um navegador recebe 3 compilações. A quarta pede que você faça login, e o que você estava compilando volta assim que você fizer.
- **No Free**, as 150 compilações por dia são contadas a partir das 00:00 UTC. Um aviso aparece a partir de 100, e em 150 a próxima compilação é recusada até o reinício. Uma compilação servida do cache não conta.
- **A fila prioritária** coloca as compilações Pro primeiro, depois as do No AI e do Maker, depois as gratuitas. Ela muda a ordem da fila, nunca se uma compilação é executada.
- **O armazenamento de bibliotecas** conta apenas as bibliotecas `.zip` que você envia. Uma biblioteca instalada pelo Library Manager vem de um cache compartilhado e não conta em nenhum plano. Uma conta que volta para o Free mantém seus envios; enquanto eles somarem mais que os 100 MB do plano Free, o Library Manager não instala mais nada até que você exclua alguns deles.

[Usando bibliotecas](/docs/pt-br/programming/libraries/) mostra como instalar e fixar bibliotecas em um projeto.

## Exportações e integrações

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Gateway IoT privado: abrir a página web que sua placa simulada serve a partir de fora do editor | Não | Sim | Sim | Sim |
| [Gateway de rede local](/docs/pt-br/wifi-iot/local-gateway/) (`velxiogw`): a placa alcança sua LAN e o `localhost` | Não | Sim | Sim | Sim |
| Exportação de BOM (CSV, pronto para Mouser ou Digi-Key) | Não | Não | Não | Sim |
| Exportação de esquema (PNG) | Não | Não | Não | Sim |
| [GitHub Sync](/docs/pt-br/getting-started/github-sync/) | Não | Não | Não | Sim |
| [Conectar seu próprio agente de IA](/docs/pt-br/ai/connect-external-agent/) (Claude Code, Codex) via MCP | Não | Não | Não | Sim |
| Suporte direto do mantenedor | Não | Não | Não | Sim |

O Velxio Desktop não é mais oferecido a novos usuários; instalações que já existem continuam funcionando.

## Velxio CI

O [Velxio CI](/docs/pt-br/ci/) executa seu firmware compilado em uma placa simulada a partir de um terminal ou de um job de CI, e falha a build quando o firmware se comporta mal. Ele vem com todos os planos pagos: **No AI, Maker e Pro**.

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Minutos de CI por mês (tempo simulado) | Nenhum | 200 | 200 | 2.000 |
| Jobs de CI simultâneos | Nenhum | 1 | 1 | 2 |
| Maior orçamento de uma execução (simulado) | Nenhum | 5 min | 5 min | 10 min |
| Maior tempo real de uma execução | Nenhum | 30 min | 30 min | 60 min |

Um job além do que o plano executa ao mesmo tempo espera por uma vaga, até 10 minutos, em vez de falhar. Quanto custa uma execução e quanto tempo ela pode levar: [Velxio CI](/docs/pt-br/ci/#what-it-costs).

## Cobrança

- **Formas de pagamento**: cartão pelo Stripe Checkout, ou PayPal. Ambos suportam cobrança mensal e anual.
- **Cancele quando quiser** em **Manage subscription** no seu menu de usuário, que abre o portal de cobrança do processador que cobra de você. Cancelar interrompe a próxima renovação; você mantém o acesso até o fim do período que já pagou.
- **Fazer upgrade**, para um plano superior ou de mensal para anual no mesmo plano, é feito na [página de preços](https://velxio.dev/pricing). No cartão, a assinatura muda na hora e você paga a diferença proporcional; no PayPal, o novo plano começa como uma nova assinatura, e a antiga é cancelada com a parte não usada do último pagamento reembolsada.
- **Mudar para baixo**, para um plano mais barato ou de anual para mensal: cancele, depois assine o outro plano quando o período pago tiver terminado.
- **Reembolsos**: em até 14 dias da cobrança mais recente, sem perguntas. Envie um e-mail para davidmonterocrespo24@gmail.com.

Quando um plano pago termina, a conta volta para o Free: nada é excluído, e as placas STM32, Raspberry Pi e UNIHIKER voltam para as sessões de teste que a conta ainda tiver.

As instruções passo a passo estão em [Assinatura e cobrança](/docs/pt-br/account/subscription/).

## Salas de aula e instituições

O [Velxio para a sala de aula](https://velxio.dev/classroom/) dá a cada aluno de um curso uma conta Pro completa sob um único contrato institucional: $40 por aluno por ano, menos um desconto educacional de 15% ($34), para 5 alunos ou mais, com descontos por volume sob consulta a partir de 100 assentos.

## Auto-hospedagem

O editor e o simulador principal são de código aberto sob a AGPLv3, e você pode executá-los por conta própria gratuitamente. A imagem auto-hospedada cobre as placas Arduino, Raspberry Pi Pico e ESP32 (clássico, S3 e C3); as placas STM32 e Raspberry Pi Linux, o micro:bit, o ESP32-C6, C5 e P4, a maioria das placas parceiras e o assistente de IA rodam apenas em velxio.dev. Os planos pagos financiam o serviço hospedado, seus motores de simulação e os provedores de IA por trás dele.

Para preços atuais e checkout, veja a [página de preços](https://velxio.dev/pricing).
