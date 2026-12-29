# Exemplo de resposta

Caso inventado, para mostrar a densidade. O produto é um aplicativo de exercícios, e o usuário escreveu: "li que dá para a IA escolher o melhor lembrete para cada pessoa e ir aprendendo sozinha. Quero isso." As fontes são reais. O código e os números do aplicativo não existem.

---

**Dá para fazer, e eu começaria por escolher entre lembretes prontos, sem a IA escrever o texto.** O artigo que você leu explica como o sistema escolhe. O que ele não conta é que o lembrete que ganha hoje perde a graça se for repetido, e essa é a parte difícil.

## Um caso

A Bia treina às 7h e parou há quatro dias. O aplicativo tem três lembretes:

- **A:** "Seu treino de hoje leva 12 minutos."
- **B:** "Você treinou 9 dias em novembro. Bora para o décimo?"
- **C:** "Sentimos sua falta!"

O B traz mais gente de volta. Um sistema simples aprende isso e manda o B para a Bia todo dia. Na terceira vez, ela nem lê. O número piora, e parece que o B é ruim, quando o problema foi a repetição.

## Como os profissionais chamam isso

- **Multi-armed bandit:** um método que testa as opções e manda mais vezes a que funciona, sem parar de testar as outras.
- **Efeito de novidade:** a mensagem funciona melhor quando a pessoa não a viu há pouco tempo.

O Duolingo tratou exatamente disso. Eles descontam pontos do lembrete que a pessoa viu há pouco, e o desconto some com o tempo. No teste, os usuários ativos por dia subiram 0,5%, e a retenção de quem era novo, 2% ([Yancey e Settles, KDD 2020](https://research.duolingo.com/papers/yancey.kdd20.pdf)).

Repare no tamanho: 0,5%, com milhões de lembretes por dia. Com 8 mil pessoas, um ganho desses não se distingue da sorte.

## O que você já tem

| Parte | Hoje |
| --- | --- |
| Enviar no horário da pessoa | Pronto, em `src/lembretes/agenda.ts` |
| Vários textos por lembrete | Falta: o texto é fixo no código |
| Saber se a pessoa voltou por causa do lembrete | Pela metade: grava o toque na notificação, mas não o treino que veio depois |

A terceira linha vem antes de qualquer IA. Sem ela, o sistema aprenderia a ganhar toques, e não treinos.

## O que eu faria

1. Gravar, para cada lembrete, se houve treino nas 24 horas seguintes.
2. Escrever de quatro a seis textos e sortear entre eles, sem repetir o último que a pessoa viu. O sorteio já resolve boa parte da repetição.
3. Deixar uma parte pequena das pessoas sem lembrete nenhum. É o único jeito de saber quem voltaria de qualquer forma.
4. Só trocar o sorteio pelo bandit se os textos mostrarem diferença entre si.

**Descartei a IA escrevendo cada mensagem.** Cada texto novo começa do zero, então nunca haveria repetição suficiente para saber qual funciona. Ela serve para propor os seis textos, que você aprova.

## Onde isso falha

- Se quase todos já voltam sozinhos, o lembrete só incomoda. O grupo sem lembrete mostra isso, e aí o certo é mandar menos.
- O resultado do Duolingo é de um aplicativo de idiomas. Que valha para exercício é suposição minha.

## O que preciso de você

1. **O que é "voltou"?** Recomendo um treino concluído em 24 horas. Abrir o aplicativo é fácil de medir, mas não é o que você vende.
2. **Aceita deixar 5% das pessoas sem lembrete por dois meses?** Recomendo que sim. Sem isso, qualquer melhora pode ser só janeiro.

**Depois:** o horário do lembrete também dá para aprender, mas muda outra parte do sistema.
