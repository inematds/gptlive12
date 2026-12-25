# gptlive12 — the AI that sees you, hears you, and talks at the same time (GPT-Live-1.2)

[![gptlive12](guia/assets/banner-en.jpg)](https://inematds.github.io/gptlive12/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

gptlive12 is a free kit for using GPT-Live-1.2, the OpenAI voice model released on December 18, 2026, that listens, talks, and
now also sees your camera feed at the same time (full duplex). You can use it on your phone through the ChatGPT app or build it
into your own app for personal training, guitar lessons, home repairs, or video support.
It includes eight prompt recipes in Portuguese, English, and Spanish, a checker that scores your prompt, a cost calculator
based on official rates (US$0.07 per minute with video, plus backend costs), and a sample web page with camera support.
Just copy a recipe to use it. The kit requires Python 3, and the web example requires Node and an OpenAI API key.

## 📖 User guide

Full guide **https://inematds.github.io/gptlive12/guia/en/**

🎬 Video (in Portuguese): https://www.youtube.com/watch?v=s5V3fzRxXUk

Build from scratch with [PLAYBOOK.md](PLAYBOOK.md) · [EN](PLAYBOOK.en.md) · [ES](PLAYBOOK.es.md)

## Request to paste into your AI

```text
Use o kit gptlive12 (https://github.com/inematds/gptlive12) para me ajudar a montar uma conversa ao vivo com o GPT-Live-1.2 (voz + câmera). Primeiro me pergunte: o que eu quero que ele acompanhe, se precisa ver (câmera) ou só ouvir, e quão rigoroso ele deve ser. Depois escreva o prompt da sessão com cinco partes: o papel ("você é…"), quando me interromper, quando ficar quieto e esperar, o que fazer se não enxergar (pedir para aproximar ou mudar o ângulo) e o que nunca afirmar sem ver. Até 180 palavras. Diga onde pôr a câmera, qual speech_eagerness usar (low, medium ou high) e quanto custa por hora pela tabela oficial (US$ 0,05/min só áudio, 0,07/min com vídeo, 0,02/min em standby, backend à parte). Se você puder rodar programas aqui, baixe o kit e confira com: python3 -m kit conferir "<o prompt>". Meu caso é:
```

## How much it costs

The guide and the kit are free. On your phone, the conversation is covered by your ChatGPT plan; to use the camera, you need Plus or Pro. In your app, OpenAI charges for what you use: $0.07 per minute with video, plus the backend (pricing table checked on 12/19/2026).

- **🧠 AI:** In the ChatGPT app, the AI listens, talks, and sees through your camera. It uses your plan, with no per-minute charge. Free and Go offer voice only.
- **⚙️ Software, no AI:** The recipes, prompt score, cost calculation, and session file all run on your computer, with no AI and at no cost.
- **🔌 External service:** Only for your own app: the OpenAI API charges $0.05/min for audio only and $0.07/min with video. The backend is a separate cost (pricing table from 12/19/2026).

## What's in the kit

This kit helps you use an AI on your phone or add it to your app. It listens, talks, and sees through the camera, and the kit gives you ready-to-use prompts and an upfront cost estimate.

| Component | Command | What it does |
|---|---|---|
| Recipes | `python3 -m kit receitas` · `python3 -m kit receita treino --lingua pt` | 8 ready-to-use recipes (workouts, guitar, drawing, reading, repairs, cooking, support, and interviews) with a prompt, camera guidance, precautions, and backend settings |
| Checker | `python3 -m kit conferir "<prompt>"` | Scores the prompt from 0 to 5 based on the role, when to interrupt, when to wait, what to do when the model can't see, and what it should never claim |
| Cost | `python3 -m kit custo --cenario todos` · `--video 60 --humano 50` | Calculates costs using official rates, shows backend costs separately, and compares the total with the cost of hiring a person |
| Session | `python3 -m kit sessao conserto --saida exemplos/app-web/sessao.json` | Generates the `session` object for `POST /v1/live/sessions` (model, prompt, eagerness, voice, and delegation) |
| Web app | `exemplos/app-web/` | Page with a microphone, a camera button, a transcript, and a running cost display |
| Docs | [pricing](docs/precos.md) · [tips](docs/dicas.md) · [formats and applications](docs/aplicacoes.md) | What to know before using or selling it |

## Pricing at a glance

| Mode | Per minute | Per hour |
|---|---|---|
| Audio only | US$0.05 | US$3.00 |
| With video | US$0.07 | US$4.20 |
| Standby | US$0.02 | US$1.20 |

Billing is per second. The backend (the model that handles reasoning and retrieval) is billed separately. Billing continues while the microphone is muted.
Usage in the ChatGPT app is covered by your plan. The rates come from the official pricing page, accessed December 19, 2026.

## The process from start to finish (6 steps)

🧠 = you · ⚙️ = kit script (runs without AI or internet access) · 🤖 = AI working for you

| # | Step | Command / what happens | Who |
|---|---|---|---|
| 1 | Download the kit | `git clone https://github.com/inematds/gptlive12 && cd gptlive12` | 🧠 or 🤖 |
| 2 | Run the tests | `python3 -m unittest discover -s tests` → `Ran 24 tests … OK` | ⚙️ |
| 3 | Choose a recipe | `python3 -m kit receitas` and `python3 -m kit receita conserto` | 🧠 |
| 4 | Check your prompt | `python3 -m kit conferir "<prompt>"` → score of 5/5 | ⚙️ |
| 5 | Check the cost | `python3 -m kit custo --video 20 --backend gpt-6-luna --tokens-entrada 40000 --tokens-saida 4000` | ⚙️ |
| 6a | Use it on your phone | ChatGPT app → voice → video icon → paste the recipe | 🧠 + 🤖 |
| 6b | Add it to your app | `python3 -m kit sessao conserto --saida exemplos/app-web/sessao.json`, then `cd exemplos/app-web && npm install && OPENAI_API_KEY=… node server.mjs` | 🧠 + 🤖 |

---

## Installation

### Prerequisites

- Python 3.8 or later (tested with 3.12 on Linux on December 19, 2026). Uses only the standard library. On Windows, replace `python3` with `py`.
- The web example requires Node 20+ and an OpenAI API key with access to GPT-Live, which is billed per minute.
- On mobile, use the ChatGPT app on iOS or Android. Plus and Pro support camera and screen sharing. Free and Go support audio only.

### What we tested

- We ran all 24 kit tests, checked the cost calculations, tried the prompt checker in all three languages with valid, invalid, and
  rephrased valid prompts, and checked the web example's syntax (`node --check`).
- **A live GPT-Live conversation remains untested.** We made no calls to the OpenAI API. The web example follows the official
  WebRTC guide as of December 19, 2026, and you'll be the first to run it with an API key. If the API changes, follow the official guide.

### Limitations OpenAI flags

The model samples video frames and lowers their resolution. It can miss fast movement, misread small text, or say you completed a
step you skipped. Use it for gas, electrical work, medication, or any safety-critical step only with human verification.

## Based on (official OpenAI documentation)

The kit is not an official OpenAI product. We created the recipes, the checker, and the calculations based on the pages below (accessed December 19, 2026). If the documentation changes, follow the updated documentation.


- Model https://developers.openai.com/api/docs/models/gpt-live-1.2
- Pricing https://developers.openai.com/api/docs/pricing
- Official guides for WebRTC, prompts, delegation, and costs https://developers.openai.com/api/docs/guides/
- ChatGPT release notes (December 18, 2026) https://help.openai.com/en/articles/6825453-chatgpt-release-notes

## License

MIT. Free projects and courses at https://inema.club