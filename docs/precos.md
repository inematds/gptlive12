# Quanto custa o GPT-Live-1.2

Tabela oficial (https://developers.openai.com/api/docs/pricing, consultada em 19/12/2026). Confira antes de fechar orçamento.

| Estado da sessão | Por minuto | Por hora |
|---|---|---|
| Ativo, só áudio | US$ 0,05 | US$ 3,00 |
| Ativo com vídeo (câmera ou tela) | US$ 0,07 | US$ 4,20 |
| Standby (inferência pausada) | US$ 0,02 | US$ 1,20 |

- **Cobra por segundo.** Os US$ 0,07 são 0,05 de áudio + 0,02 de vídeo; os 2 centavos só correm enquanto o vídeo está ligado.
- **Backend é à parte.** Se a sessão passa perguntas difíceis para outro modelo (delegação) ou usa ferramentas
  (busca na web), isso entra na conta desse modelo. Quem diz "7 centavos o minuto" sem o backend está dando metade do preço.
- **Mutar o microfone NÃO para a cobrança.** A sessão segue ativa. Silêncio antes do tempo de inatividade também conta
  como ativo, e a espera do backend com o modelo rodando também.
- **Standby** é quando você configura a sessão WebRTC para pausar a inferência (ex.: espera a pessoa voltar a falar).
- **Abrir a sessão** cobra 15 s de voz na inicialização, creditados depois que ela começa: não é custo extra.
- **No app do ChatGPT** não há cobrança por minuto: entra no seu plano. A OpenAI diz que ligar o vídeo não gasta a
  cota mais rápido no Plus, Pro e Business.

## Backend (por 1 milhão de tokens, contexto curto, tabela oficial STANDARD)

É o preço normal. A tabela Batch, que custa a metade, é para processamento em lote e não vale para conversa ao vivo.

| Modelo | Entrada | Saída | Para quê |
|---|---|---|---|
| gpt-6-luna | US$ 0,10 | US$ 0,50 | o guia oficial sugere começar por ele (busca, consulta rápida) |
| gpt-6.1-terra | US$ 1,00 | US$ 5,00 | intermediário |
| gpt-6-sol | US$ 2,00 | US$ 10,00 | tarefas mais complexas |
| gpt-6.3-astra | US$ 8,00 | US$ 40,00 | o mais forte |

## Contas prontas (`python3 -m kit custo --cenario todos`)

| Cenário | Conta | Total |
|---|---|---|
| Personal trainer, 1 h de câmera | 60 × 0,07 | US$ 4,20 |
| Aula de violão, 30 min vídeo + 10 min áudio | 2,10 + 0,50 | US$ 2,60 |
| Plantão de 10 min: 4 ativos com vídeo + 6 em standby | 0,28 + 0,12 | US$ 0,40 (contra 0,70 tudo ativo) |
| Suporte por vídeo, 1.000 chamadas de 5 min | 5.000 × 0,07 = 350 + backend luna | ~US$ 353,00 |
| Treino de entrevista, 45 min só áudio + avaliação no sol | 2,25 + 0,18 | ~US$ 2,43 |

Os tokens do backend nos cenários são estimativa nossa para mostrar a ordem de grandeza; meça os seus no evento de uso
final da sessão (`session.closed` traz `usage`).

## Comparar com uma pessoa

`python3 -m kit custo --video 60 --humano 50` mostra lado a lado: 1 h de vídeo = US$ 4,20; um profissional a US$ 50/h = US$ 50.
Não é a mesma coisa: o modelo erra movimento rápido e texto pequeno, e um bom professor humano corrige melhor.
A conta mostra que dá para ter um acompanhante barato para treinar sozinho, não que ele substitui o profissional.

## Como economizar

1. Câmera só quando precisa ver: liga para mostrar, desliga para conversar (menos 2 centavos por minuto).
2. Standby nas esperas longas (a pessoa foi buscar a ferramenta).
3. Feche a sessão no fim (`session.close`); não deixe o app aberto contando.
4. Prompt curto na sessão, procedimento longo no backend barato (luna).
5. Só áudio quando a imagem não muda nada (treino de entrevista, tirar dúvida).
