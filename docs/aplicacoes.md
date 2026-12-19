# Formatos e exemplos de aplicação com o GPT-Live-1.2

## Quatro formatos

| Formato | Para quem | Como liga | Paga |
|---|---|---|---|
| 1. App do ChatGPT | você, sem programar | voz + ícone de vídeo (iOS/Android, Plus/Pro) | o plano |
| 2. Página web | seu cliente, no navegador | WebRTC: navegador ↔ seu servidor ↔ `POST /v1/live/sessions` (`exemplos/app-web`) | por minuto |
| 3. App de celular | seu cliente, no app | WebRTC igual, com a câmera traseira | por minuto |
| 4. Telefone | quem liga para um número | SIP (só voz; a OpenAI cita parceiros de telefonia) | por minuto |

Servidor no meio é obrigatório: a chave da API fica no servidor, nunca no navegador. O servidor também é quem cuida de
login, limite de uso, permissão e registro (a OpenAI diz que permissões, confirmações e registros são do seu app).

## Como uma sessão funciona

```
navegador/app ── microfone + câmera (WebRTC) ──▶ GPT-Live-1.2 (ouve, fala, vê)
      ▲                                              │ pergunta difícil / ferramenta
      │ voz da IA + transcrição                      ▼
      └──────────────────────────────── backend: gpt-6-luna (busca) ou o SEU agente
```

- **Delegação `responses`**: a OpenAI roda um modelo Responses que você escolhe (ex.: gpt-6-luna com `web_search`) e
  devolve o resultado para a conversa.
- **Delegação `client`**: o seu próprio agente, sistema ou modelo faz o trabalho e devolve o resultado verificado.
- Os eventos `session.input_transcript.delta` e `session.output_transcript.delta` dão a transcrição com tempos
  (bom para guardar a aula, auditar o atendimento ou disparar uma checagem).

`python3 -m kit sessao conserto --saida exemplos/app-web/sessao.json` gera o objeto `session` pronto.

## Exemplos por área (com o custo de cada um)

| Área | App | Receita do kit | Custo da sessão (sem backend) |
|---|---|---|---|
| Academia / saúde | treino guiado em casa que conta e corrige repetições | `treino` | 30 min de vídeo = US$ 2,10 |
| Música | professor de violão que vê os dedos e ouve o acorde | `instrumento` | 30 min = US$ 2,10 |
| Arte / escola | aula de desenho passo a passo olhando a folha | `desenho` | 20 min = US$ 1,40 |
| Acessibilidade / estudo | ler página, rótulo, gráfico em voz alta | `leitura` | 5 min = US$ 0,35 |
| Casa / varejo | loja de material de construção que guia o conserto pelo vídeo | `conserto` | 20 min = US$ 1,40 |
| Alimentação | receita guiada com as mãos sujas | `cozinha` | 40 min = US$ 2,80 |
| Suporte técnico | o cliente mostra o roteador e a luz que pisca | `suporte` | 5 min = US$ 0,35 |
| Vendas / RH / cursos | treino de conversa difícil (cliente, recrutador) | `entrevista` | 45 min só áudio = US$ 2,25 |

Mais ideias que seguem o mesmo molde: inspeção de obra ou de veículo com checklist (o modelo pergunta, a pessoa mostra,
o backend grava), idiomas (corrigir a pronúncia e ler o que você escreveu no quadro), cuidado com plantas (mostra a folha),
montagem de móvel (mostra a peça e o manual), primeiros passos de um app (compartilha a tela do celular).

## Antes de pôr no ar (lista curta)

1. Chave só no servidor; `/api/session` com login, limite por usuário e HTTPS.
2. Prompt com nota 5/5 no `python3 -m kit conferir`.
3. Botão de câmera separado do de começar (a pessoa decide quando mostrar).
4. Feche a sessão com `session.close` e grave o `usage` final (é o que você vai pagar).
5. Aviso claro de que é IA e de onde ela não deve ser usada (segurança, saúde).
6. Teste com o pior caso: luz ruim, mão na frente, movimento rápido, texto pequeno.
