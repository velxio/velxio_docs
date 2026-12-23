---
title: Free and paid plans
description: What Free, No AI, Maker and Pro include, with prices, AI credits, compile and run-time limits, the paid boards, sharing, libraries, integrations, CI minutes and billing.
sidebar:
  order: 8
---

Velxio is free to use, and the free plan is not a demo. The circuit
editor, the code editor, every part in the component catalog but one, the
examples gallery, WiFi with internet access on ESP32 and Pico W boards and
unlimited public projects cost nothing, and every board can be placed,
wired and saved on every plan.

Paid plans exist for what costs money to run and for what people who use
Velxio for work ask for: the STM32, Raspberry Pi and UNIHIKER M10 boards
with no trial limit, an AI assistant that builds and teaches on Maker and
Pro (every step it takes is a call to a model), unlisted and private
projects, exports, integrations and CI minutes.

There are four plans. **No AI** is the Maker workbench with every AI
feature taken out, for people who want no AI in their tools, and it costs
less than Maker. Apart from that the tiers are additive: **Pro includes
everything in Maker, which includes everything in Free.**

## The four plans

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Price, paid monthly | $0 | $4 / month | $7 / month | $19 / month |
| Price, paid yearly | $0 | $36 / year | $69 / year | $189 / year |
| AI assistant | Ask, Plan | None | Auto, Plan, Ask, Tutor | Auto, Plan, Ask, Tutor |
| AI messages per day | 300, in Ask and Plan | None | 300, in Ask | 300, in Ask |
| AI credits per day, for Auto, Plan and Tutor | None | None | 1,500 | 5,000 |
| AI credit ceiling per month | None | None | 15,000 | 60,000 |
| STM32, Raspberry Pi and UNIHIKER M10 | 3 trial sessions per family | Yes | Yes | Yes |
| ESP32 run time | 1 hour per run on ten boards | No limit | No limit | No limit |
| Compiles | 150 per day | Unlimited | Unlimited | Unlimited |
| Project visibility | Public | Public, unlisted | Public, unlisted | Public, unlisted, private |
| Storage for uploaded libraries | No uploads | 500 MB | 500 MB | 2 GB |
| CI minutes per month | None | 200 | 200 | 2,000 |

Paying yearly costs less than twelve monthly payments: $36 instead of $48
on No AI, $69 instead of $84 on Maker and $189 instead of $228 on Pro.
Checkout takes a card (Stripe) or PayPal, monthly or yearly.

## The AI assistant

The assistant has four modes. Two of them work on Free.

| Mode | What it does | Plans | What it uses |
| --- | --- | --- | --- |
| [**Auto**](/docs/ai/agent-mode/) | Wires the circuit, writes the code, runs it and corrects it until it works. | Maker and Pro | Credits |
| [**Plan**](/docs/ai/plan-mode/) | Studies the project and proposes the steps. It does not change your circuit or your code; **Build it** hands the plan to Auto. | Free, Maker and Pro | Credits on Maker and Pro, one of the day's messages on Free |
| [**Ask**](/docs/ai/chat/) | Answers and explains with your project in view: "why doesn't my LED light up?", "what does this compiler error mean?" It does not change your circuit or your code. | Free, Maker and Pro | Messages, no credits |
| [**Tutor**](/docs/ai/tutor-mode/) | Guides you while you build it yourself: proposes exercises, checks what you built, explains the theory. | Maker and Pro | Credits |

The No AI plan has no assistant, Ask included, and no code suggestions in
the editor.

### How messages are counted

Ask has **300 messages a day** of its own, on every plan with AI, and
spends no credits. On Free, a request in Plan is one of those 300. What
counts is your message: however many files the assistant opens, and however
often it reads the serial monitor before it answers, it is one. The count
starts again at 00:00 UTC.

### How AI credits are counted

Auto and Tutor use credits, and so does Plan on Maker and Pro. A request
uses what its work costs: everything it did, added up and rounded up once.

| What you ask for | Credits it usually takes |
| --- | --- |
| A question, or something it answers at once | 1 to 3 |
| A small change, such as one more value on the screen | 2 to 6 |
| A new part with its wires and its code, or a small project from nothing | 3 to 12 |
| A big piece, such as a new part of a large game | 15 to 40 |

Half of all requests take 4 credits or fewer, and nine in ten take 15 or
fewer. Under the last answer you see what it took, and under the chat's
message box how many you have used today.

- Credits pay for what the assistant reads for the first time and, even
  more, for what it writes. What it has already read in the chat it reads
  again at every step for almost nothing, so a long search through a big
  project takes little more than the files it opens.
- If you know what tokens are: a credit is 30,000 tokens read for the first
  time, 7,500 written, or 1,500,000 read again.
- The daily allowance **resets at 00:00 UTC**. Unused credits do not roll
  over.
- The monthly ceiling is a second limit on top of the daily one, counted
  over the calendar month in UTC.
- A task that is already running when you reach the daily number is
  allowed to finish, up to 110 credits past it. The next one waits for the
  reset, and the monthly ceiling never stretches. Ask goes on working in
  the meantime.
- Looking at a picture you attach, or at a display on the canvas, uses no
  credits, in any mode. It has a limit of its own: 200 looks a day on Maker
  and Pro, 20 on Free.
- Inline code suggestions in the editor (Maker and Pro) have their own
  pool of 500 a day and never spend credits.

See the [AI assistant section](/docs/ai/overview/) for what you can do in
each mode.

## Boards and simulation

**Every board in the catalog can be placed, wired and saved on every
plan**, and every microcontroller board, STM32 included, runs in your
browser by default: the simulator is a program in the tab. The Raspberry Pi
boards and the UNIHIKER M10 also have a Linux engine that runs on Velxio's
servers.

| Boards | Where they run | Free | Paid plans |
| --- | --- | --- | --- |
| ESP32 DevKit V1, ESP32 DevKit C V4, ESP32-CAM, Wemos Lolin32 Lite, ESP32-S3 DevKit, Arduino Nano ESP32, ESP32-C3 DevKit, ESP32-C3 SuperMini, XIAO ESP32-S3, XIAO ESP32-C3 | Your browser | Yes, 1 hour per run | Yes, no limit per run |
| Every other microcontroller board, such as the Arduino (AVR) boards, Raspberry Pi Pico and Pico W, the RP2350 boards, micro:bit, M5Stack and the other ESP32 and XIAO boards (ESP32-C6, C5 and P4 included) | Your browser | Yes, no time limit | Yes |
| **STM32** (Blue Pill, Black Pill, Nucleo-64, F4 Discovery, black F407, Maple Mini, Feather STM32F405, Olimex H405, Netduino) | Your browser | 3 trial sessions | Yes |
| **Raspberry Pi** (Zero, 1, 2, 3, 4, 5) | Your browser (instant engine) or Velxio's servers (Linux engine) | 3 trial sessions | Yes |
| **UNIHIKER M10** | Same two engines as the Pi | 3 trial sessions | Yes |

When the hour runs out on one of those ten ESP32 boards the simulation
stops, and Run starts a new hour.

The **paid boards**, the ones a free account can only run in trial
sessions, are the STM32 family, the Raspberry Pi family and the UNIHIKER
M10, and they carry a **PRO badge** in the component picker. Anyone can
still **place** them, wire a circuit around them and save the project;
only Run is limited. Partner boards such as the M5Stack Cardputer, the
Pimoroni Badger 2350, the XIAO family and the UNIHIKER K10 are not paid
boards: they run on Free too, the XIAO ESP32-S3 and ESP32-C3 with the hour
per run above.

### The paid-board trial

A free account gets **three sessions of 15 minutes** for each paid family:
STM32, Raspberry Pi and UNIHIKER are three separate budgets. A session
opens when you press Run on a board of that family while no session of it
is open, and for its 15 minutes you can stop and start as often as you
like. The count is for the life of the account and does not reset, and a
session is spent whichever engine runs the board: an STM32 in your
browser, or a Raspberry Pi script run by the instant engine, spends one
just like a Linux boot does. When
the third session ends you can still edit the circuit and the code, but
Run asks for a plan. Without an account, Run asks you to sign in first.

There is no trial of Auto and Tutor that you can start yourself. A
promotional code, when you have one, is redeemed under **Have a code?** on
the [pricing page](https://velxio.dev/pricing).

What a simulated Raspberry Pi can and cannot do today (two engines, an
Alpine guest rather than Raspberry Pi OS, GPIO, I2C, SPI, 1-Wire, the
header UART and camera stills, and no analog input on a GPIO, which a real
Pi does not have either) is spelled out on the
[Raspberry Pi page](/docs/boards/raspberry-pi/); read it before spending
a trial session on a sensor project.

### Limits on every plan

Two limits apply to everyone, paid plans included:

- One of the ten ESP32 boards above, an STM32, a Raspberry Pi or a
  UNIHIKER M10 stops after **2 hours with no mouse or keyboard activity**
  in the tab. Press Run to start it again.
- A Raspberry Pi or UNIHIKER session in the **Linux engine** ends after
  **2 hours** at the latest, whatever the plan. Run boots a fresh one.

### Paid features in the simulator

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| WiFi with internet access for ESP32 and Pico W sketches, on the built-in networks | Yes | Yes | Yes | Yes |
| [Your own WiFi networks](/docs/wifi-iot/esp32-wifi/#your-own-networks) (the WiFi Access Point part) | No | Yes | Yes | Yes |
| Internet from a Raspberry Pi or UNIHIKER M10 script (`requests` in the instant engine, to sites on an allowlist) | No | Yes | Yes | Yes |
| Upload your own files to a simulated microSD card | No | Yes | Yes | Yes |
| [Custom chips](/docs/custom-chips/overview/) and programmable sensors, with live sliders | Yes | Yes | Yes | Yes |
| Have the AI write a custom chip for you | No | No | Yes | Yes |
| [My Chips](/docs/custom-chips/my-chips/): save your chips once and reuse them in every project | No | No | No | Yes |

The WiFi Access Point is the only part in the catalog that needs a paid
plan today; every other part places and simulates on Free. On Free, the
data files of the project are still copied onto the microSD card
automatically; only uploading your own files needs a plan.

## Projects and sharing

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Public projects (listed in the gallery) | Unlimited | Unlimited | Unlimited | Unlimited |
| Unlisted projects (link only, hidden from the gallery) | No | Yes | Yes | Yes |
| Private projects (only you) | No | No | No | Yes |
| Embed without the "Powered by Velxio" badge | No | Yes | Yes | Yes |
| Simulation history and replay | No | No | No | Yes |

If a paid plan lapses, **nothing is deleted**. Projects that are already
private or unlisted keep that visibility; you simply cannot set a project
to unlisted or private until you subscribe again.

## Libraries and compiling

Compiling and installing libraries through the Library Manager work on
every plan. What changes is how many builds a day, whether you can upload
libraries of your own and how much room they get:

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Library Manager + compile | Yes | Yes | Yes | Yes |
| Compiles per day | 150 | Unlimited | Unlimited | Unlimited |
| Upload your own library as a `.zip` | No | Yes | Yes | Yes |
| Storage for uploaded libraries | No uploads | 500 MB | 500 MB | 2 GB |
| Priority compile queue at busy times | No | Yes | Yes | Yes |

- **Without an account**, a browser gets 3 compiles. The fourth asks you
  to sign in, and what you were building comes back once you have.
- **On Free**, the 150 compiles a day count from 00:00 UTC. A notice
  appears from 100, and at 150 the next compile is refused until the
  reset. A build served from the cache does not count.
- **The priority queue** puts Pro builds first, then No AI and Maker
  builds, then free ones. It changes the order of the queue, never whether
  a build runs.
- **Library storage** counts only the `.zip` libraries you upload. A
  library installed through the Library Manager comes from a shared cache
  and counts on no plan. An account that goes back to Free keeps its
  uploads; while they add up to more than the Free plan's 100 MB, the
  Library Manager installs nothing more until you delete some of them.

[Using libraries](/docs/programming/libraries/) shows how to install and
pin libraries in a project.

## Exports and integrations

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| Private IoT gateway: open the web page your simulated board serves from outside the editor | No | Yes | Yes | Yes |
| [Local network gateway](/docs/wifi-iot/local-gateway/) (`velxiogw`): the board reaches your LAN and `localhost` | No | Yes | Yes | Yes |
| BOM export (CSV, ready for Mouser or Digi-Key) | No | No | No | Yes |
| Schematic export (PNG) | No | No | No | Yes |
| [GitHub Sync](/docs/getting-started/github-sync/) | No | No | No | Yes |
| [Connect your own AI agent](/docs/ai/connect-external-agent/) (Claude Code, Codex) over MCP | No | No | No | Yes |
| Direct support from the maintainer | No | No | No | Yes |

Velxio Desktop is no longer offered to new users; installs that already
exist keep working.

## Velxio CI

[Velxio CI](/docs/ci/) runs your compiled firmware on a simulated board from
a terminal or a CI job, and fails the build when the firmware misbehaves. It
comes with every paid plan: **No AI, Maker and Pro**.

| | Free | No AI | Maker | Pro |
| --- | --- | --- | --- | --- |
| CI minutes per month (simulated time) | None | 200 | 200 | 2,000 |
| CI jobs at once | None | 1 | 1 | 2 |
| Longest budget of one run (simulated) | None | 5 min | 5 min | 10 min |
| Longest wall time of one run | None | 30 min | 30 min | 60 min |

One more job than the plan runs at a time waits for a slot, up to 10
minutes, instead of failing. What a run costs and how long it may take:
[Velxio CI](/docs/ci/#what-it-costs).

## Billing

- **Payment methods**: card through Stripe Checkout, or PayPal. Both
  support monthly and yearly billing.
- **Cancel anytime** from **Manage subscription** in your user menu, which
  opens the billing portal of the processor that charges you. Cancelling
  stops the next renewal; you keep access until the end of the period you
  already paid for.
- **Upgrading**, to a higher plan or from monthly to yearly on the same
  plan, is done from the [pricing page](https://velxio.dev/pricing). On a
  card the subscription switches at once and you pay the prorated
  difference; on PayPal the new plan starts as a new subscription, and the
  old one is cancelled with the unused part of its last payment refunded.
- **Moving down**, to a cheaper plan or from yearly to monthly: cancel,
  then subscribe to the other plan once the paid period has ended.
- **Refunds**: within 14 days of the most recent charge, no questions
  asked. Email davidmonterocrespo24@gmail.com.

When a paid plan ends the account goes back to Free: nothing is deleted,
and the STM32, Raspberry Pi and UNIHIKER boards go back to whatever trial
sessions the account has left.

Step-by-step instructions live in
[Subscription and billing](/docs/account/subscription/).

## Classrooms and institutions

[Velxio for the classroom](https://velxio.dev/classroom/) gives every
student in a course a full Pro account under one institution contract:
$40 per student per year, less a 15% education discount ($34), for 5
students or more, with volume discounts on request from 100 seats.

## Self-hosting

The editor and the core simulator are open source under the AGPLv3, and
you can run them yourself for free. The self-hosted image covers the
Arduino, Raspberry Pi Pico and ESP32 (classic, S3 and C3) boards; the
STM32 and Raspberry Pi Linux boards, the micro:bit, the ESP32-C6, C5 and
P4, most partner boards and the AI assistant run only on velxio.dev. The
paid plans fund the hosted service, its simulation engines and the AI
providers behind it.

For current prices and checkout, see the
[pricing page](https://velxio.dev/pricing).
