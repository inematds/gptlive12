# PLAYBOOK — de la carpeta vacía a la app con cámara en directo (gptlive12)

Manual para recrear el kit y la app desde cero con Claude Code o Codex. Cada paso incluye el comando y la prueba.

## Árbol final

```
gptlive12/
├── kit/
│   ├── __init__.py      versión
│   ├── __main__.py      comandos: custo, receitas, receita, sessao, conferir
│   ├── precos.py        tabla oficial (fecha y fuente al principio)
│   ├── custo.py         calculadora: audio, vídeo, standby + backend por separado
│   ├── receitas.py      8 usos × PT/EN/ES: prompt, cámara, precaución, backend
│   ├── conferir.py      puntuación de 0 a 5 del prompt de sesión (palabras en PT/EN/ES)
│   └── sessao.py        construye y valida el objeto session
├── tests/test_kit.py    23 pruebas
├── exemplos/app-web/    server.mjs + index.html + package.json
└── docs/                precos.md, dicas.md, aplicacoes.md
```

## Paso 1 — La tabla de precios con fecha

`kit/precos.py` guarda las cifras de la página oficial y la fecha de consulta. Regla: ninguna cifra de precios fuera de este archivo.

Prompt para el agente:
```text
Crea kit/precos.py con la tabla de GPT-Live-1.2 (US$ por minuto: audio 0.05, vídeo 0.07, standby 0.02; cobro por segundo) y de los modelos de backend (US$ por 1M de tokens, contexto corto: gpt-6-luna 0.05/0.25, gpt-6.1-terra 0.50/2.50, gpt-6.2-sol 1.00/5.00, gpt-6.3-astra 4.00/20.00). Al principio, incluye la URL de la página de precios y la fecha de consulta.
```

## Paso 2 — La calculadora

`kit/custo.py`: `Sessao(min_video, min_audio, min_standby, backend, tokens_entrada, tokens_saida, sessoes)` → total de la
sesión, del backend y por hora. Prueba: 60 min de vídeo = 4,20; 4 de vídeo + 6 de standby = 0,40; el coste del backend se suma por separado.

## Paso 3 — Las recetas

`kit/receitas.py`: un diccionario por uso, con `instrucoes` en pt/en/es, `video`, `eagerness`, `camera`, `cuidado`, `delegar`.
Cada prompt incluye las cinco partes que comprueba el verificador y tiene un máximo de 180 palabras.

## Paso 4 — El verificador

`kit/conferir.py`: normaliza el texto (en minúsculas y sin tildes) y busca cada parte mediante palabras de los tres idiomas.
Prueba con tres entradas por idioma: una correcta, una incorrecta y la correcta redactada de otra manera. Añade una prueba que exija que cada receta
del kit obtenga 5/5 en los tres idiomas (esa prueba detectó que a la receta de guitarra le faltaba la regla de interrupción).

## Paso 5 — La sesión

`kit/sessao.py`: construye `{"model": "gpt-live-1.2", "instructions", "speech_eagerness", "audio.output.voice",
"delegation"}` y lo valida (modelo correcto, eagerness low/medium/high, delegación responses/client, nunca `session.start`).

## Paso 6 — La app web

`exemplos/app-web/server.mjs` (Express + SDK `openai`): recibe la oferta SDP del navegador y llama a
`client.live.create({session, transport: {type: "webrtc", sdp}})`; devuelve `transport.sdp`.
`index.html`: micrófono, `addTransceiver("video", {direction: "sendonly"})` antes de `createOffer()`, canal `oai-events`,
espera de `session.started`, cámara con `replaceTrack`, transcripción mediante los eventos `*_transcript.delta`, coste por segundo
en pantalla y `session.close` al final.

Prueba local sin clave: `node --check server.mjs` y la prueba `Exemplo` del kit. Con clave, sigue los pasos de la guía oficial
(mostrar un papel con un total, cambiar el coste de envío y preguntar por qué subió el total).

## Paso 7 — Ejecutar todo

```bash
python3 -m unittest discover -s tests      # Se ejecutaron 23 pruebas … OK
python3 -m kit custo --cenario todos
python3 -m kit sessao treino --saida exemplos/app-web/sessao.json
cd exemplos/app-web && npm install && OPENAI_API_KEY=… node server.mjs
```

## Diagrama

```
tú (cámara + voz) ⇄ navegador ⇄ tu servidor (clave) ⇄ POST /v1/live/sessions ⇄ GPT-Live-1.2 ⇄ backend (luna o tu agente)
```