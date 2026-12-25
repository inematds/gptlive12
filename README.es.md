# gptlive12 — la IA que te ve, te oye y habla al mismo tiempo (GPT-Live-1.2)

[![gptlive12](guia/assets/banner-es.jpg)](https://inematds.github.io/gptlive12/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

gptlive12 es un kit gratuito para usar GPT-Live-1.2, el modelo de voz de OpenAI lanzado el 18/12/2026 que oye, habla y
ahora también ve lo que muestra tu cámara al mismo tiempo (full duplex). Sirve tanto para quienes quieren usarlo en el móvil con la app de ChatGPT como para
quienes quieren integrarlo en su propia app para entrenamiento personal, clases de guitarra, reparaciones en casa o asistencia por vídeo.
Incluye ocho recetas de prompt en portugués, inglés y español, un evaluador que puntúa tu prompt, una calculadora de
costes con las tarifas oficiales (US$ 0,07 por minuto con vídeo, más el backend) y un ejemplo de página web con cámara.
Las recetas se pueden copiar directamente. Para usar el kit necesitas Python 3 y para el ejemplo web, Node y una clave de la API de OpenAI.

## 📖 Guía de uso

Consulta la guía completa en **https://inematds.github.io/gptlive12/guia/es/**

🎬 Video (en portugués): https://www.youtube.com/watch?v=s5V3fzRxXUk

Para construirlo desde cero, consulta [PLAYBOOK.md](PLAYBOOK.md) · [EN](PLAYBOOK.en.md) · [ES](PLAYBOOK.es.md)

## Solicitud para pegar en tu IA

```text
Usa el kit gptlive12 (https://github.com/inematds/gptlive12) para ayudarme a preparar una conversación en directo con GPT-Live-1.2 (voz + cámara). Primero pregúntame qué quiero que observe, si necesita ver (cámara) o solo escuchar y cuán riguroso debe ser. Luego escribe el prompt de la sesión en cinco partes: el rol («eres…»), cuándo interrumpirme, cuándo guardar silencio y esperar, qué hacer si no logra ver (pedirme que acerque la cámara o cambie el ángulo) y qué no debe afirmar nunca sin haberlo visto. Hasta 180 palabras. Dime dónde colocar la cámara, qué valor de speech_eagerness usar (low, medium o high) y cuánto cuesta por hora según las tarifas oficiales (US$ 0,05/min solo audio, 0,07/min con vídeo, 0,02/min en standby, backend aparte). Si puedes ejecutar programas aquí, descarga el kit y compruébalo con: python3 -m kit conferir "<o prompt>". Mi caso es:
```

## Cuánto cuesta

La guía y el kit son gratuitos. En el celular, la conversación entra en tu plan de ChatGPT; para usar la cámara, tiene que ser Plus o Pro. En tu app, OpenAI cobra por uso: US$ 0,07 el minuto con video, más el backend (tabla consultada el 19/12/2026).

- **🧠 IA:** En la app de ChatGPT, la IA escucha, habla y ve por la cámara. Usa tu plan, sin cobro por minuto. Free y Go solo tienen la voz.
- **⚙️ Programa, sin IA:** Las recetas, la nota de tus instrucciones, el cálculo de costo y el archivo de la sesión funcionan en tu computadora, sin IA y sin gastar nada.
- **🔌 Servicio externo:** Solo para tu app: la API de OpenAI cobra US$ 0,05/min solo con audio y US$ 0,07/min con video. El backend va por separado (tabla del 19/12/2026).

## Qué incluye el kit

Este kit te ayuda a usar en tu celular o integrar en tu app una IA que escucha, habla y ve lo que muestra tu cámara, con instrucciones listas para usar y una estimación del costo por adelantado.

| Componente | Comando | Qué hace |
|---|---|---|
| Recetas | `python3 -m kit receitas` · `python3 -m kit receita treino --lingua pt` | 8 casos listos para usar (entrenamiento, guitarra, dibujo, lectura, reparaciones, cocina, asistencia y entrevistas), con prompt, indicaciones para la cámara, precauciones y backend |
| Evaluador | `python3 -m kit conferir "<prompt>"` | puntúa de 0 a 5 el rol, cuándo interrumpir, cuándo esperar, qué hacer si no logra ver y qué no debe afirmar nunca |
| Coste | `python3 -m kit custo --cenario todos` · `--video 60 --humano 50` | calcula el coste con las tarifas oficiales, desglosa el backend y lo compara con el precio de contratar a una persona |
| Sesión | `python3 -m kit sessao conserto --saida exemplos/app-web/sessao.json` | genera el objeto `session` para `POST /v1/live/sessions` (modelo, prompt, eagerness, voz y delegación) |
| App web | `exemplos/app-web/` | página con micrófono, botón de cámara, transcripción y coste actualizado en pantalla |
| Documentación | [precios](docs/precos.md) · [consejos](docs/dicas.md) · [formatos y aplicaciones](docs/aplicacoes.md) | todo lo que importa antes de usarlo o venderlo |

## Tabla de precios

| Estado | Por minuto | Por hora |
|---|---|---|
| Solo audio | US$ 0,05 | US$ 3,00 |
| Con vídeo | US$ 0,07 | US$ 4,20 |
| Standby | US$ 0,02 | US$ 1,20 |

La facturación se calcula por segundo. El backend (el modelo que razona y hace búsquedas en segundo plano) se cobra aparte. El coste sigue acumulándose con el micrófono silenciado.
En la app de ChatGPT, el uso está incluido en el plan. La fuente es la página oficial de precios, consultada el 19/12/2026.

## El proceso de principio a fin (6 pasos)

🧠 = tú · ⚙️ = script del kit (sin IA, sin internet) · 🤖 = la IA trabajando por ti

| # | Paso | Comando / qué ocurre | Quién |
|---|---|---|---|
| 1 | Descargar el kit | `git clone https://github.com/inematds/gptlive12 && cd gptlive12` | 🧠 o 🤖 |
| 2 | Ejecutar las pruebas | `python3 -m unittest discover -s tests` → `Ran 24 tests … OK` | ⚙️ |
| 3 | Elegir la receta | `python3 -m kit receitas` y `python3 -m kit receita conserto` | 🧠 |
| 4 | Evaluar tu prompt | `python3 -m kit conferir "<prompt>"` → puntuación de 5/5 | ⚙️ |
| 5 | Consultar el coste | `python3 -m kit custo --video 20 --backend gpt-6-luna --tokens-entrada 40000 --tokens-saida 4000` | ⚙️ |
| 6a | Usarlo en el móvil | app de ChatGPT → voz → icono de vídeo → pega la receta | 🧠 + 🤖 |
| 6b | Integrarlo en tu app | `python3 -m kit sessao conserto --saida exemplos/app-web/sessao.json`, luego `cd exemplos/app-web && npm install && OPENAI_API_KEY=… node server.mjs` | 🧠 + 🤖 |

---

## Instalación técnica

### Requisitos previos

- Python 3.8 o posterior (probado con 3.12 en Linux el 19/12/2026). Solo se usa la biblioteca estándar. En Windows, cambia `python3` por `py`.
- Para el ejemplo web necesitas Node 20+ y una clave de la API de OpenAI con acceso a GPT-Live (de pago por minuto).
- Para usarlo en el móvil, necesitas la app de ChatGPT en iOS o Android. Los planes Plus y Pro incluyen cámara y pantalla. Free y Go incluyen solo audio.

### Alcance de las pruebas

- Probamos todo el kit (24 pruebas), los cálculos de costes, el evaluador en los tres idiomas (con prompts correctos, incorrectos y correctos
  redactados de otra forma) y la sintaxis del ejemplo web (`node --check`).
- **Quedó pendiente probar la conversación con GPT-Live.** El ejemplo web sigue la guía oficial de
  WebRTC (19/12/2026) y serás la primera persona en ejecutarlo con una clave. Las pruebas se hicieron sin llamar a la API de OpenAI. Si la API cambia, prevalece la guía oficial.

### Limitaciones que señala la propia OpenAI

El modelo usa una muestra de los fotogramas del vídeo y los reduce. Puede pasar por alto movimientos rápidos, leer mal texto pequeño y decir que realizaste un
paso que omitiste. Evita usarlo para tareas con gas, electricidad, medicamentos o cualquier paso que afecte a la seguridad sin verificación humana.

## Basado en (documentación oficial de OpenAI)

El kit no es un producto oficial de OpenAI. Elaboramos las recetas, el verificador y los cálculos a partir de las páginas que figuran abajo (consultadas el 19 de diciembre de 2026). Si la documentación cambia, se debe seguir la versión actualizada.


- Modelo de OpenAI — https://developers.openai.com/api/docs/models/gpt-live-1.2
- Tarifas oficiales — https://developers.openai.com/api/docs/pricing
- Guías oficiales sobre WebRTC, prompt, delegación y coste — https://developers.openai.com/api/docs/guides/
- Notas de ChatGPT (18/12/2026) — https://help.openai.com/en/articles/6825453-chatgpt-release-notes

## Licencia

MIT. Encuentra proyectos y cursos gratuitos en https://inema.club