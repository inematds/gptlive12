# PLAYBOOK — from an empty folder to a live camera app (gptlive12)

A manual for rebuilding the kit and app from scratch with Claude Code or Codex. Each step includes the command and the test.

## Final directory tree

```
gptlive12/
├── kit/
│   ├── __init__.py      version
│   ├── __main__.py      commands: custo, receitas, receita, sessao, conferir
│   ├── precos.py        official price table (date and source at the top)
│   ├── custo.py         calculator: audio, video, standby + separate backend costs
│   ├── receitas.py      8 use cases × PT/EN/ES: prompt, camera, caution, backend
│   ├── conferir.py      session prompt score from 0 to 5 (PT/EN/ES keywords)
│   └── sessao.py        builds and validates the session object
├── tests/test_kit.py    23 tests
├── exemplos/app-web/    server.mjs + index.html + package.json
└── docs/                precos.md, dicas.md, aplicacoes.md
```

## Step 1 — The dated price table

`kit/precos.py` stores the prices from the official page and the date they were checked. Keep all price figures in this file.

Prompt for the agent:
```text
Create kit/precos.py with the price table for GPT-Live-1.2 (US$ per minute: audio 0.05, video 0.07, standby 0.02; billed per second) and the backend models (US$ per 1M tokens, short context: gpt-6-luna 0.05/0.25, gpt-6.1-terra 0.50/2.50, gpt-6.2-sol 1.00/5.00, gpt-6.3-astra 4.00/20.00). At the top, include the pricing page URL and the date you checked it.
```

## Step 2 — The calculator

`kit/custo.py` uses `Sessao(min_video, min_audio, min_standby, backend, tokens_entrada, tokens_saida, sessoes)` to calculate
the session total, backend cost, and hourly cost. Check that 60 min of video costs 4.20 and 4 min of video plus 6 min of standby costs 0.40, with backend costs added separately.

## Step 3 — The recipes

`kit/receitas.py` defines one dictionary per use case, with `instrucoes` in pt/en/es and the fields `video`, `eagerness`, `camera`, `cuidado`, and `delegar`.
Each prompt includes all five parts the checker looks for and is at most 180 words long.

## Step 4 — The checker

`kit/conferir.py` normalizes the text (lowercase, accents removed) and looks for each part using keywords from all three languages.
Test with three inputs per language: a correct input, an incorrect input, and a reworded version of the correct input. Add a test that requires every recipe
in the kit to score 5/5 in all three languages. This test caught the acoustic guitar recipe's missing interruption rule.

## Step 5 — The session

`kit/sessao.py` builds `{"model": "gpt-live-1.2", "instructions", "speech_eagerness", "audio.output.voice",
"delegation"}` and validates it. It checks for the correct model, low/medium/high eagerness, and responses/client delegation. Never use `session.start`.

## Step 6 — The web app

`exemplos/app-web/server.mjs` (Express + `openai` SDK) receives the browser's SDP offer, calls
`client.live.create({session, transport: {type: "webrtc", sdp}})`, and returns `transport.sdp`.
`index.html` handles the microphone, calls `addTransceiver("video", {direction: "sendonly"})` before `createOffer()`, uses the `oai-events` channel,
waits for `session.started`, manages the camera with `replaceTrack`, transcribes using `*_transcript.delta` events, displays the cost per second
on screen, and sends `session.close` at the end.

To test locally without a key, run `node --check server.mjs` and the kit's `Exemplo` test. With a key, follow the scenario in the official guide
(show a piece of paper with a total, change the shipping cost, and ask why the total went up).

## Step 7 — Run everything

```bash
python3 -m unittest discover -s tests      # Ran 23 tests … OK
python3 -m kit custo --cenario todos
python3 -m kit sessao treino --saida exemplos/app-web/sessao.json
cd exemplos/app-web && npm install && OPENAI_API_KEY=… node server.mjs
```

## Diagram

```
you (camera + voice) ⇄ browser ⇄ your server (key) ⇄ POST /v1/live/sessions ⇄ GPT-Live-1.2 ⇄ backend (luna or your own agent)
```