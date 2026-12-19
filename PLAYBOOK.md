# PLAYBOOK — da pasta vazia ao app com câmera ao vivo (gptlive12)

Manual para refazer o kit e o app do zero, com Claude Code ou Codex. Cada passo tem o comando e o teste.

## Árvore final

```
gptlive12/
├── kit/
│   ├── __init__.py      versão
│   ├── __main__.py      comandos: custo, receitas, receita, sessao, conferir
│   ├── precos.py        tabela oficial (data e fonte no topo)
│   ├── custo.py         calculadora: áudio, vídeo, standby + backend separado
│   ├── receitas.py      8 usos × PT/EN/ES: prompt, câmera, cuidado, backend
│   ├── conferir.py      nota 0–5 do prompt de sessão (palavras PT/EN/ES)
│   └── sessao.py        monta e valida o objeto session
├── tests/test_kit.py    23 testes
├── exemplos/app-web/    server.mjs + index.html + package.json
└── docs/                precos.md, dicas.md, aplicacoes.md
```

## Passo 1 — A tabela de preços com data

`kit/precos.py` guarda os números da página oficial e a data da consulta. Regra: nenhum número de preço fora deste arquivo.

Prompt para o agente:
```text
Crie kit/precos.py com a tabela do GPT-Live-1.2 (US$ por minuto: audio 0.05, video 0.07, standby 0.02; cobrança por segundo) e dos modelos de backend (US$ por 1M tokens, contexto curto: gpt-6-luna 0.05/0.25, gpt-6.1-terra 0.50/2.50, gpt-6.2-sol 1.00/5.00, gpt-6.3-astra 4.00/20.00). No topo, a URL da página de preços e a data da consulta.
```

## Passo 2 — A calculadora

`kit/custo.py`: `Sessao(min_video, min_audio, min_standby, backend, tokens_entrada, tokens_saida, sessoes)` → total da
sessão, do backend e por hora. Teste: 60 min de vídeo = 4,20; 4 de vídeo + 6 de standby = 0,40; backend somado à parte.

## Passo 3 — As receitas

`kit/receitas.py`: um dicionário por uso, com `instrucoes` em pt/en/es, `video`, `eagerness`, `camera`, `cuidado`, `delegar`.
Cada prompt tem as cinco partes do conferidor e até 180 palavras.

## Passo 4 — O conferidor

`kit/conferir.py`: normaliza o texto (minúsculas, sem acento) e procura cada parte com palavras das três línguas.
Teste com três entradas por língua: a certa, a errada e a certa escrita de outro jeito. E um teste que obriga toda receita
do kit a tirar 5/5 nas três línguas (foi ele que pegou o violão sem regra de interrupção).

## Passo 5 — A sessão

`kit/sessao.py`: monta `{"model": "gpt-live-1.2", "instructions", "speech_eagerness", "audio.output.voice",
"delegation"}` e valida (modelo certo, eagerness low/medium/high, delegação responses/client, nunca `session.start`).

## Passo 6 — O app web

`exemplos/app-web/server.mjs` (Express + SDK `openai`): recebe a oferta SDP do navegador e chama
`client.live.create({session, transport: {type: "webrtc", sdp}})`; devolve `transport.sdp`.
`index.html`: microfone, `addTransceiver("video", {direction: "sendonly"})` antes de `createOffer()`, canal `oai-events`,
espera `session.started`, câmera com `replaceTrack`, transcrição pelos eventos `*_transcript.delta`, custo por segundo
na tela, `session.close` no fim.

Teste local sem chave: `node --check server.mjs` e o teste `Exemplo` do kit. Com chave: siga o roteiro do guia oficial
(mostrar um papel com um total, mudar o frete, perguntar por que subiu).

## Passo 7 — Rodar tudo

```bash
python3 -m unittest discover -s tests      # Ran 23 tests … OK
python3 -m kit custo --cenario todos
python3 -m kit sessao treino --saida exemplos/app-web/sessao.json
cd exemplos/app-web && npm install && OPENAI_API_KEY=… node server.mjs
```

## Diagrama

```
você (câmera + voz) ⇄ navegador ⇄ seu servidor (chave) ⇄ POST /v1/live/sessions ⇄ GPT-Live-1.2 ⇄ backend (luna ou o seu agente)
```
