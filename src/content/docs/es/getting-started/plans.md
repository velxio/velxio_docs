---
title: Planes gratuitos y de pago
description: "Qué incluyen Free, No AI, Maker y Pro, con precios, créditos de IA, límites de compilación y de tiempo de ejecución, las placas de pago, el uso compartido, las bibliotecas, las integraciones, los minutos de CI y la facturación."
sidebar:
  order: 8
---

Velxio es gratuito de usar, y el plan gratuito no es una demo. El editor de circuitos, el editor de código, todos los componentes del catálogo menos uno, la galería de ejemplos, el WiFi con acceso a internet en las placas ESP32 y Pico W y los proyectos públicos ilimitados no cuestan nada, y cualquier placa se puede colocar, cablear y guardar en todos los planes.

Los planes de pago existen para lo que cuesta dinero mantener en marcha y para lo que piden quienes usan Velxio para trabajar: las placas STM32, Raspberry Pi y UNIHIKER M10 sin límite de prueba, un asistente de IA que construye y enseña en Maker y Pro (cada paso que da es una llamada al modelo), los proyectos no listados y privados, las exportaciones, las integraciones y los minutos de CI.

Hay cuatro planes. **No AI** es el banco de trabajo de Maker sin ninguna función de IA, para quienes no quieren IA en sus herramientas, y cuesta menos que Maker. Aparte de eso, los niveles son acumulativos: **Pro incluye todo lo de Maker, que incluye todo lo de Free.**

## Los cuatro planes

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Precio, pago mensual | $0 | $4 / mes | $7 / mes | $19 / mes |
| Precio, pago anual | $0 | $36 / año | $69 / año | $189 / año |
| Asistente de IA | Preguntar, Plan | Ninguno | Auto, Plan, Preguntar, Tutor | Auto, Plan, Preguntar, Tutor |
| Mensajes de IA al día | 300, en Preguntar y Plan | Ninguno | 300, en Preguntar | 300, en Preguntar |
| Créditos de IA al día, para Auto, Plan y Tutor | Ninguno | Ninguno | 1,500 | 5,000 |
| Tope mensual de créditos de IA | Ninguno | Ninguno | 15,000 | 60,000 |
| STM32, Raspberry Pi y UNIHIKER M10 | 3 sesiones de prueba por familia | Sí | Sí | Sí |
| Tiempo de ejecución de ESP32 | 1 hora por ejecución en diez placas | Sin límite | Sin límite | Sin límite |
| Compilaciones | 150 al día | Ilimitadas | Ilimitadas | Ilimitadas |
| Visibilidad del proyecto | Público | Público, no listado | Público, no listado | Público, no listado, privado |
| Almacenamiento para bibliotecas subidas | Sin subidas | 500 MB | 500 MB | 2 GB |
| Minutos de CI al mes | Ninguno | 200 | 200 | 2,000 |

Pagar anualmente cuesta menos que doce pagos mensuales: $36 en lugar de $48 en No AI, $69 en lugar de $84 en Maker y $189 en lugar de $228 en Pro. El pago se hace con tarjeta (Stripe) o PayPal, mensual o anual.

## El asistente de IA

El asistente tiene cuatro modos. Dos de ellos funcionan en Free.

| Modo | Qué hace | Planes | Qué usa |
| --- | --- | --- | --- |
| [**Auto**](/docs/es/ai/agent-mode/) | Conecta el circuito, escribe el código, lo ejecuta y lo corrige hasta que funciona. | Maker y Pro | Créditos |
| [**Plan**](/docs/es/ai/plan-mode/) | Estudia el proyecto y propone los pasos. No cambia tu circuito ni tu código; **Construir** le pasa el plan a Auto. | Free, Maker y Pro | Créditos en Maker y Pro, uno de los mensajes del día en Free |
| [**Preguntar**](/docs/es/ai/chat/) (Ask) | Responde y explica con tu proyecto a la vista: "¿por qué no se enciende mi LED?", "¿qué significa este error del compilador?". No cambia tu circuito ni tu código. | Free, Maker y Pro | Mensajes, sin créditos |
| [**Tutor**](/docs/es/ai/tutor-mode/) | Te guía mientras lo construyes tú: propone ejercicios, comprueba lo que has construido, explica la teoría. | Maker y Pro | Créditos |

El plan No AI no tiene asistente, tampoco Preguntar, ni sugerencias de código en el editor.

### Cómo se cuentan los mensajes

Preguntar tiene sus propios **300 mensajes al día**, en todos los planes con IA, y no gasta créditos. En Free, una petición en Plan es uno de esos 300. Lo que cuenta es tu mensaje: por muchos archivos que el asistente abra y por muchas veces que lea el monitor serie antes de responder, es uno. La cuenta vuelve a empezar a las 00:00 UTC.

### Cómo se cuentan los créditos de IA

Auto y Tutor usan créditos, y Plan también en Maker y Pro. Una petición gasta lo que cuesta su trabajo: todo lo que hizo, sumado y redondeado hacia arriba una sola vez.

| Lo que pides | Créditos que suele gastar |
| --- | --- |
| Una pregunta, o algo que responde en el momento | 1 a 3 |
| Un cambio pequeño, como un valor más en la pantalla | 2 a 6 |
| Una pieza nueva con sus cables y su código, o un proyecto pequeño desde cero | 3 a 12 |
| Algo grande, como una parte nueva de un juego grande | 15 a 40 |

La mitad de las peticiones gasta 4 créditos o menos, y nueve de cada diez gastan 15 o menos. Debajo de la última respuesta ves cuántos gastó, y debajo del cuadro de mensaje del chat, cuántos llevas hoy.

- Lo que cuesta es lo que el asistente lee por primera vez y, más que eso, lo que escribe. Lo que ya leyó en el chat lo vuelve a leer en cada paso por casi nada. Una búsqueda larga en un proyecto grande gasta poco más que los archivos que abre.
- Si sabes qué son los tokens: un crédito son 30,000 tokens leídos por primera vez, 7,500 escritos o 1,500,000 releídos.
- La asignación diaria **se reinicia a las 00:00 UTC**. Los créditos no usados no se acumulan.
- El tope mensual es un segundo límite además del diario, contado sobre el mes natural en UTC.
- Una tarea que ya está en marcha cuando alcanzas la cifra diaria puede terminar, hasta 110 créditos por encima. La siguiente espera al reinicio, y el tope mensual nunca se amplía. Mientras tanto, Preguntar sigue funcionando.
- Mirar una imagen que adjuntas, o una pantalla del lienzo, no usa créditos en ningún modo. Tiene su propio límite: 200 veces al día en Maker y Pro, 20 en Free.
- Las sugerencias de código en línea del editor (Maker y Pro) tienen su propio cupo de 500 al día y nunca gastan créditos.

Consulta la [sección del asistente de IA](/docs/es/ai/overview/) para saber qué puedes hacer en cada modo.

## Placas y simulación

**Todas las placas del catálogo se pueden colocar, cablear y guardar en todos los planes**, y todas las placas de microcontrolador, STM32 incluida, se ejecutan en tu navegador por defecto: el simulador es un programa en la pestaña. Las placas Raspberry Pi y la UNIHIKER M10 también tienen un motor Linux que se ejecuta en los servidores de Velxio.

| Placas | Dónde se ejecutan | Free | Planes de pago |
| --- | --- | --- | --- |
| ESP32 DevKit V1, ESP32 DevKit C V4, ESP32-CAM, Wemos Lolin32 Lite, ESP32-S3 DevKit, Arduino Nano ESP32, ESP32-C3 DevKit, ESP32-C3 SuperMini, XIAO ESP32-S3, XIAO ESP32-C3 | Tu navegador | Sí, 1 hora por ejecución | Sí, sin límite por ejecución |
| Cualquier otra placa de microcontrolador, como las placas Arduino (AVR), Raspberry Pi Pico y Pico W, las placas RP2350, micro:bit, M5Stack y las demás placas ESP32 y XIAO (ESP32-C6, C5 y P4 incluidas) | Tu navegador | Sí, sin límite de tiempo | Sí |
| **STM32** (Blue Pill, Black Pill, Nucleo-64, F4 Discovery, F407 negra, Maple Mini, Feather STM32F405, Olimex H405, Netduino) | Tu navegador | 3 sesiones de prueba | Sí |
| **Raspberry Pi** (Zero, 1, 2, 3, 4, 5) | Tu navegador (motor instantáneo) o los servidores de Velxio (motor Linux) | 3 sesiones de prueba | Sí |
| **UNIHIKER M10** | Los mismos dos motores que la Pi | 3 sesiones de prueba | Sí |

Cuando se agota la hora en una de esas diez placas ESP32, la simulación se detiene, y **Run** inicia una nueva hora.

Las **placas de pago**, las que una cuenta gratuita solo puede ejecutar en sesiones de prueba, son la familia STM32, la familia Raspberry Pi y la UNIHIKER M10, y llevan una **insignia PRO** en el selector de componentes. Cualquiera puede seguir **colocándolas**, cableando un circuito alrededor de ellas y guardando el proyecto; solo **Run** está limitado. Las placas de socios como la M5Stack Cardputer, la Pimoroni Badger 2350, la familia XIAO y la UNIHIKER K10 no son placas de pago: también se ejecutan en Free, con la XIAO ESP32-S3 y la ESP32-C3 sujetas a la hora por ejecución mencionada arriba.

### La prueba de las placas de pago

Una cuenta gratuita recibe **tres sesiones de 15 minutos** por cada familia de pago: STM32, Raspberry Pi y UNIHIKER son tres presupuestos separados. Una sesión se abre cuando pulsas **Run** en una placa de esa familia mientras no hay ninguna sesión de ella abierta, y durante sus 15 minutos puedes detener e iniciar tantas veces como quieras. El recuento es para toda la vida de la cuenta y no se reinicia, y una sesión se gasta con cualquiera de los motores que ejecute la placa: un STM32 en tu navegador, o un script de Raspberry Pi ejecutado por el motor instantáneo, gasta una igual que un arranque de Linux. Cuando termina la tercera sesión todavía puedes editar el circuito y el código, pero **Run** pide un plan. Sin cuenta, **Run** te pide iniciar sesión primero.

No hay una prueba de Auto y Tutor que puedas iniciar tú mismo. Un código promocional, cuando lo tengas, se canjea en **Have a code?** en la [página de precios](https://velxio.dev/pricing).

Lo que una Raspberry Pi simulada puede y no puede hacer hoy (dos motores, un invitado Alpine en lugar de Raspberry Pi OS, GPIO, I2C, SPI, 1-Wire, el UART de la cabecera y capturas de cámara, y ninguna entrada analógica en un GPIO, que una Pi real tampoco tiene) se detalla en la [página de Raspberry Pi](/docs/es/boards/raspberry-pi/); léela antes de gastar una sesión de prueba en un proyecto con sensores.

### Límites en todos los planes

Dos límites se aplican a todos, planes de pago incluidos:

- Una de las diez placas ESP32 de arriba, una STM32, una Raspberry Pi o una UNIHIKER M10 se detiene tras **2 horas sin actividad de ratón o teclado** en la pestaña. Pulsa **Run** para iniciarla de nuevo.
- Una sesión de Raspberry Pi o UNIHIKER en el **motor Linux** termina como máximo tras **2 horas**, sea cual sea el plan. **Run** arranca una nueva.

### Funciones de pago en el simulador

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| WiFi con acceso a internet para sketches de ESP32 y Pico W, en las redes integradas | Sí | Sí | Sí | Sí |
| [Tus propias redes WiFi](/docs/es/wifi-iot/esp32-wifi/#your-own-networks) (el componente WiFi Access Point) | No | Sí | Sí | Sí |
| Internet desde un script de Raspberry Pi o UNIHIKER M10 (`requests` en el motor instantáneo, hacia sitios de una lista permitida) | No | Sí | Sí | Sí |
| Subir tus propios archivos a una tarjeta microSD simulada | No | Sí | Sí | Sí |
| [Chips personalizados](/docs/es/custom-chips/overview/) y sensores programables, con deslizadores en vivo | Sí | Sí | Sí | Sí |
| Que la IA escriba un chip personalizado por ti | No | No | Sí | Sí |
| [My Chips](/docs/es/custom-chips/my-chips/): guarda tus chips una vez y reutilízalos en todos los proyectos | No | No | No | Sí |

El WiFi Access Point es el único componente del catálogo que necesita un plan de pago hoy; todos los demás componentes se colocan y simulan en Free. En Free, los archivos de datos del proyecto se siguen copiando automáticamente a la tarjeta microSD; solo subir tus propios archivos necesita un plan.

## Proyectos y uso compartido

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Proyectos públicos (listados en la galería) | Ilimitados | Ilimitados | Ilimitados | Ilimitados |
| Proyectos no listados (solo por enlace, ocultos en la galería) | No | Sí | Sí | Sí |
| Proyectos privados (solo tú) | No | No | No | Sí |
| Insertar sin la insignia "Powered by Velxio" | No | Sí | Sí | Sí |
| Historial y repetición de la simulación | No | No | No | Sí |

Si un plan de pago caduca, **no se borra nada**. Los proyectos que ya son privados o no listados conservan esa visibilidad; simplemente no puedes marcar un proyecto como no listado o privado hasta que vuelvas a suscribirte.

## Bibliotecas y compilación

Compilar e instalar bibliotecas a través del Library Manager funciona en todos los planes. Lo que cambia es cuántas compilaciones al día tienes, si puedes subir bibliotecas propias y cuánto espacio reciben:

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Library Manager + compilación | Sí | Sí | Sí | Sí |
| Compilaciones al día | 150 | Ilimitadas | Ilimitadas | Ilimitadas |
| Subir tu propia biblioteca como `.zip` | No | Sí | Sí | Sí |
| Almacenamiento para bibliotecas subidas | Sin subidas | 500 MB | 500 MB | 2 GB |
| Cola de compilación prioritaria en momentos de carga | No | Sí | Sí | Sí |

- **Sin cuenta**, un navegador tiene 3 compilaciones. La cuarta te pide iniciar sesión, y lo que estabas construyendo vuelve cuando lo hayas hecho.
- **En Free**, las 150 compilaciones al día se cuentan desde las 00:00 UTC. Aparece un aviso a partir de 100, y a las 150 se rechaza la siguiente compilación hasta el reinicio. Una compilación servida desde la caché no cuenta.
- **La cola prioritaria** pone primero las compilaciones de Pro, luego las de No AI y Maker, y después las gratuitas. Cambia el orden de la cola, nunca si una compilación se ejecuta.
- **El almacenamiento de bibliotecas** cuenta solo las bibliotecas `.zip` que subes. Una biblioteca instalada a través del Library Manager viene de una caché compartida y no cuenta en ningún plan. Una cuenta que vuelve a Free conserva sus subidas; mientras sumen más de los 100 MB del plan Free, el Library Manager no instala nada más hasta que borres algunas.

[Usar bibliotecas](/docs/es/programming/libraries/) muestra cómo instalar y fijar bibliotecas en un proyecto.

## Exportaciones e integraciones

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Pasarela IoT privada: abrir desde fuera del editor la página web que sirve tu placa simulada | No | Sí | Sí | Sí |
| [Pasarela de red local](/docs/es/wifi-iot/local-gateway/) (`velxiogw`): la placa llega a tu LAN y a `localhost` | No | Sí | Sí | Sí |
| Exportación de BOM (CSV, lista para Mouser o Digi-Key) | No | No | No | Sí |
| Exportación de esquemático (PNG) | No | No | No | Sí |
| [GitHub Sync](/docs/es/getting-started/github-sync/) | No | No | No | Sí |
| [Conectar tu propio agente de IA](/docs/es/ai/connect-external-agent/) (Claude Code, Codex) mediante MCP | No | No | No | Sí |
| Soporte directo del mantenedor | No | No | No | Sí |

Velxio Desktop ya no se ofrece a usuarios nuevos; las instalaciones que ya existen siguen funcionando.

## Velxio CI

[Velxio CI](/docs/es/ci/) ejecuta tu firmware compilado en una placa simulada desde una terminal o un job de CI, y hace fallar la compilación cuando el firmware se comporta mal. Viene con todos los planes de pago: **No AI, Maker y Pro**.

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Minutos de CI al mes (tiempo simulado) | Ninguno | 200 | 200 | 2,000 |
| Jobs de CI a la vez | Ninguno | 1 | 1 | 2 |
| Presupuesto máximo de una ejecución (simulado) | Ninguno | 5 min | 5 min | 10 min |
| Tiempo real máximo de una ejecución | Ninguno | 30 min | 30 min | 60 min |

Un job más de los que el plan ejecuta a la vez espera un hueco, hasta 10 minutos, en lugar de fallar. Cuánto cuesta una ejecución y cuánto puede durar: [Velxio CI](/docs/es/ci/#what-it-costs).

## Facturación

- **Métodos de pago**: tarjeta a través de Stripe Checkout, o PayPal. Ambos admiten facturación mensual y anual.
- **Cancela cuando quieras** desde **Manage subscription** en tu menú de usuario, que abre el portal de facturación del procesador que te cobra. Cancelar detiene la siguiente renovación; conservas el acceso hasta el final del periodo que ya has pagado.
- **Subir de plan**, a uno superior o de mensual a anual en el mismo plan, se hace desde la [página de precios](https://velxio.dev/pricing). Con tarjeta la suscripción cambia al instante y pagas la diferencia prorrateada; con PayPal el nuevo plan empieza como una suscripción nueva, y la antigua se cancela con el reembolso de la parte no usada de su último pago.
- **Bajar de plan**, a uno más barato o de anual a mensual: cancela y luego suscríbete al otro plan cuando haya terminado el periodo pagado.
- **Reembolsos**: dentro de los 14 días posteriores al cargo más reciente, sin preguntas. Escribe a davidmonterocrespo24@gmail.com.

Cuando termina un plan de pago, la cuenta vuelve a Free: no se borra nada, y las placas STM32, Raspberry Pi y UNIHIKER vuelven a las sesiones de prueba que le queden a la cuenta.

Las instrucciones paso a paso están en [Suscripción y facturación](/docs/es/account/subscription/).

## Aulas e instituciones

[Velxio para el aula](https://velxio.dev/classroom/) da a cada estudiante de un curso una cuenta Pro completa bajo un contrato de institución: $40 por estudiante al año, menos un 15% de descuento educativo ($34), para 5 estudiantes o más, con descuentos por volumen bajo petición a partir de 100 plazas.

## Autoalojamiento

El editor y el simulador principal son de código abierto bajo la AGPLv3, y puedes ejecutarlos tú mismo gratis. La imagen autoalojada cubre las placas Arduino, Raspberry Pi Pico y ESP32 (clásica, S3 y C3); las placas STM32 y Raspberry Pi Linux, la micro:bit, la ESP32-C6, C5 y P4, la mayoría de las placas de socios y el asistente de IA solo se ejecutan en velxio.dev. Los planes de pago financian el servicio alojado, sus motores de simulación y los proveedores de IA que hay detrás.

Para ver los precios actuales y el pago, consulta la [página de precios](https://velxio.dev/pricing).
