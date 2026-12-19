# Dicas para o GPT-Live-1.2 funcionar bem

## O que mudou, em uma frase

Antes a voz da IA era walkie-talkie: você fala, para, ela responde. O GPT-Live é full duplex, como telefone: ouve e fala
ao mesmo tempo, e na versão 1.2 também **vê** (câmera ou tela). Por isso ele consegue te interromper no meio do
movimento ("pare, essa não valeu") em vez de esperar você terminar.

## O prompt manda no rigor

1. **Dê um papel.** "Você é meu personal trainer" muda o vocabulário e o foco.
2. **Diga quando te interromper.** Sem regra, ele é gentil demais e aceita qualquer coisa. Com "me interrompa na hora se a
   postura sair errada", ele corta. É a diferença entre um professor que elogia tudo e um que corrige.
3. **Diga quando ficar quieto.** "Fique em silêncio enquanto eu estiver fazendo certo" e "espere eu dizer pronto".
4. **Diga o que fazer quando não enxerga.** "Se não conseguir ver, peça para eu aproximar ou mudar o ângulo."
   Sem isso ele chuta.
5. **Diga o que nunca afirmar.** "Nunca diga que um passo foi feito sem ver." A OpenAI avisa que ele pode dizer que você
   concluiu um passo que pulou.
6. **Diga o nível.** "Quero um desenho realista" faz ele mandar apagar e refazer; "me ajude a desenhar" aceita um retângulo.
7. **Prompt curto.** O guia oficial pede o prompt da conversa curto; procedimento longo (manual, catálogo) vai para o backend.

`python3 -m kit conferir "<seu prompt>"` dá nota 0–5 nesses cinco pontos (1 a 5) e avisa se passou de 180 palavras.

## Câmera

- **Enquadramento:** o que importa precisa estar inteiro e sem nada na frente. Mão tapando as cordas = ele diz que não vê.
- **Luz de frente**, sem sombra da sua mão sobre o papel.
- **Papel parado e perto** (20–30 cm). Texto pequeno ele pode ler errado (aviso da OpenAI).
- **Apoie o celular** (suporte, pilha de livros, copo): mãos livres é o ponto todo.
- **Câmera traseira** para mostrar objetos; frontal para corpo e postura.
- Espelhado? A câmera frontal mostra invertido para você, mas o modelo lê o texto normal.

## Velocidade

- `speech_eagerness`: `low` dá tempo para você terminar (números ditados em partes, treino de entrevista); `medium` é o
  padrão; `high` responde mais cedo (contagem, sim/não). Só muda com sessão nova.
- Para falar mais rápido ou mais devagar, peça no prompt ("fale rápido, frases de até 6 palavras").
- Existe atraso. Para coisa que dura menos de um segundo (dedos trocando rápido, lance de jogo), ele pode ficar para trás
  ou perder o movimento. Narração esportiva ao vivo, por exemplo, sai atrasada.

## Onde NÃO confiar

- Passo de segurança: gás, eletricidade, altura, remédio, carro. Use como ajudante, com conferência humana.
- Dose, valor de contrato, número de documento: ele repete, você confere.
- Movimento muito rápido e texto pequeno (palavras da própria OpenAI).

## No celular, sem programar

App do ChatGPT (iOS ou Android, plano Plus ou Pro): comece uma conversa de voz e toque no ícone de vídeo no canto de cima,
ou abra o "+" e escolha compartilhar a tela. Free e Go usam o Live 1.2 só no áudio. Cole como primeira fala uma receita do
kit (`python3 -m kit receita treino`) ou a do guia.
