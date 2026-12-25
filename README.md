# gptlive12 — a IA que te vê, te ouve e fala ao mesmo tempo (GPT-Live-1.2)

[![gptlive12](guia/assets/banner.jpg)](https://inematds.github.io/gptlive12/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O gptlive12 é um kit gratuito para usar o GPT-Live-1.2, o modelo de voz da OpenAI lançado em 18/12/2026 que ouve, fala e
agora também vê a sua câmera ao mesmo tempo (full duplex). Serve para quem quer usar no celular, pelo app do ChatGPT, e para
quem quer pôr isso dentro de um app próprio: personal trainer, aula de violão, conserto em casa, suporte por vídeo.
Traz oito receitas de prompt em português, inglês e espanhol, um conferidor que dá nota ao seu prompt, a calculadora de
custo com a tabela oficial (US$ 0,07 o minuto com vídeo, mais o backend) e um exemplo de página web com câmera.
Para as receitas basta copiar; para o kit, Python 3; para o exemplo web, Node e uma chave da API da OpenAI.

## 📖 Guia de uso

Guia completo: **https://inematds.github.io/gptlive12/guia/**

🎬 Vídeo: https://www.youtube.com/watch?v=s5V3fzRxXUk

Construir do zero: [PLAYBOOK.md](PLAYBOOK.md) · [EN](PLAYBOOK.en.md) · [ES](PLAYBOOK.es.md)

## Pedido para colar na sua IA

```text
Use o kit gptlive12 (https://github.com/inematds/gptlive12) para me ajudar a montar uma conversa ao vivo com o GPT-Live-1.2 (voz + câmera). Primeiro me pergunte: o que eu quero que ele acompanhe, se precisa ver (câmera) ou só ouvir, e quão rigoroso ele deve ser. Depois escreva o prompt da sessão com cinco partes: o papel ("você é…"), quando me interromper, quando ficar quieto e esperar, o que fazer se não enxergar (pedir para aproximar ou mudar o ângulo) e o que nunca afirmar sem ver. Até 180 palavras. Diga onde pôr a câmera, qual speech_eagerness usar (low, medium ou high) e quanto custa por hora pela tabela oficial (US$ 0,05/min só áudio, 0,07/min com vídeo, 0,02/min em standby, backend à parte). Se você puder rodar programas aqui, baixe o kit e confira com: python3 -m kit conferir "<o prompt>". Meu caso é:
```

## Quanto custa

O guia e o kit são gratuitos. No celular, a conversa entra no seu plano do ChatGPT; para usar a câmera, ele precisa ser Plus ou Pro. No seu app, a OpenAI cobra por uso: US$ 0,07 o minuto com vídeo, mais o backend (tabela consultada em 19/12/2026).

- **🧠 IA:** No app do ChatGPT, a IA ouve, fala e vê pela câmera. Usa o seu plano, sem cobrança por minuto. Free e Go têm só a voz.
- **⚙️ Programa, sem IA:** Receitas, nota do prompt, conta de custo e arquivo da sessão rodam no seu computador, sem IA e sem gastar nada.
- **🔌 Serviço externo:** Só para o seu app: a API da OpenAI cobra US$ 0,05/min só com áudio e US$ 0,07/min com vídeo. O backend é à parte (tabela de 19/12/2026).

## O que vem no kit

Este kit serve para você usar no celular, ou pôr no seu app, uma IA que ouve, fala e vê pela câmera, com prompts prontos e o custo estimado antes.

| Peça | Comando | O que faz |
|---|---|---|
| Receitas | `python3 -m kit receitas` · `python3 -m kit receita treino --lingua pt` | 8 usos prontos (treino, violão, desenho, leitura, conserto, cozinha, suporte, entrevista) com prompt, câmera, cuidado e backend |
| Conferidor | `python3 -m kit conferir "<prompt>"` | nota 0–5: papel, quando interromper, quando esperar, o que fazer sem enxergar, o que nunca afirmar |
| Custo | `python3 -m kit custo --cenario todos` · `--video 60 --humano 50` | conta com a tabela oficial, backend separado, compara com o preço de uma pessoa |
| Sessão | `python3 -m kit sessao conserto --saida exemplos/app-web/sessao.json` | gera o objeto `session` para `POST /v1/live/sessions` (modelo, prompt, eagerness, voz, delegação) |
| App web | `exemplos/app-web/` | página com microfone, botão de câmera, transcrição e custo correndo na tela |
| Docs | [preços](docs/precos.md) · [dicas](docs/dicas.md) · [formatos e aplicações](docs/aplicacoes.md) | tudo o que importa antes de usar ou vender |

## Preço em uma tabela

| Estado | Por minuto | Por hora |
|---|---|---|
| Só áudio | US$ 0,05 | US$ 3,00 |
| Com vídeo | US$ 0,07 | US$ 4,20 |
| Standby | US$ 0,02 | US$ 1,20 |

Cobra por segundo. O backend (o modelo que pensa e busca por trás) é cobrado à parte. Mutar o microfone não para a conta.
No app do ChatGPT entra no plano. Fonte: página oficial de preços, consultada em 19/12/2026.

## O processo, do início ao fim (6 passos)

🧠 = você · ⚙️ = script do kit (sem IA, sem internet) · 🤖 = a IA trabalhando por você

| # | Passo | Comando / o que acontece | Quem |
|---|---|---|---|
| 1 | Baixar o kit | `git clone https://github.com/inematds/gptlive12 && cd gptlive12` | 🧠 ou 🤖 |
| 2 | Testar | `python3 -m unittest discover -s tests` → `Ran 24 tests … OK` | ⚙️ |
| 3 | Escolher a receita | `python3 -m kit receitas` e `python3 -m kit receita conserto` | 🧠 |
| 4 | Conferir o seu prompt | `python3 -m kit conferir "<prompt>"` → nota 5/5 | ⚙️ |
| 5 | Ver o custo | `python3 -m kit custo --video 20 --backend gpt-6-luna --tokens-entrada 40000 --tokens-saida 4000` | ⚙️ |
| 6a | Usar no celular | app do ChatGPT → voz → ícone de vídeo → cole a receita | 🧠 + 🤖 |
| 6b | Pôr no seu app | `python3 -m kit sessao conserto --saida exemplos/app-web/sessao.json`, depois `cd exemplos/app-web && npm install && OPENAI_API_KEY=… node server.mjs` | 🧠 + 🤖 |

---

## Instalação técnica

### Pré-requisitos

- Python 3.8 ou mais novo (testado com 3.12 em Linux, 19/12/2026). Só biblioteca padrão. No Windows, troque `python3` por `py`.
- Exemplo web: Node 20+ e uma chave da API da OpenAI com acesso ao GPT-Live (paga por minuto).
- Uso pelo celular: app do ChatGPT no iOS ou Android, plano Plus ou Pro para câmera e tela (Free e Go: só áudio).

### O que testamos e o que não

- Testado aqui: o kit inteiro (24 testes), as contas de custo, o conferidor nas três línguas (certo, errado e certo escrito
  de outro jeito) e a sintaxe do exemplo web (`node --check`).
- **Não testado aqui:** a conversa com o GPT-Live. Não chamamos a API da OpenAI; o exemplo web segue o guia oficial de
  WebRTC (19/12/2026), mas você é a primeira pessoa a rodá-lo com uma chave. Se algo mudar na API, o guia oficial vence.

### Limites que a própria OpenAI avisa

Ele amostra e reduz os quadros do vídeo: pode perder movimento rápido, ler errado texto pequeno e dizer que você fez um
passo que pulou. Não use para gás, eletricidade, remédio ou qualquer passo de segurança sem conferência humana.

## Baseado em (documentação oficial da OpenAI)

O kit não é oficial da OpenAI: as receitas, o conferidor e as contas são nossos, a partir das páginas abaixo (consultadas em 19/12/2026). Se a documentação mudar, vale a documentação.


- Modelo: https://developers.openai.com/api/docs/models/gpt-live-1.2
- Preços: https://developers.openai.com/api/docs/pricing
- WebRTC, prompt, delegação e custo: guias oficiais em https://developers.openai.com/api/docs/guides/
- Notas do ChatGPT (18/12/2026): https://help.openai.com/en/articles/6825453-chatgpt-release-notes

## Licença

MIT. Projetos e cursos gratuitos: https://inema.club
