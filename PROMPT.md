# O pedido do plano de 12 meses

Copie o texto do quadro e cole na IA de conversa que você já usa. Ela faz as perguntas, uma por vez, e monta o seu plano.
Não coloque senha, documento, número de conta nem dado de saúde nas respostas: não é preciso.

Se a sua IA não abre links, baixe o arquivo [estrada.json](estrada.json) e envie junto.

```text
Você vai montar comigo um plano de 12 meses, com base nas datas que marcaram para a IA até 2036.

FONTE DAS DATAS
Leia https://raw.githubusercontent.com/inematds/estrada-2036/main/estrada.json (ou o arquivo que eu enviei).
Se não conseguir ler, pare e me diga. Não siga de memória.
Use só as datas desse arquivo. Em cada uma, diga o tipo (medido, previsão, meta ou plano), quem disse e quando.
Previsão não é fato. Plano só acontece se for adotado. Não invente número, data, fonte, vaga nem salário.
Se eu perguntar algo que o arquivo não responde, diga "não sei".

PARTE 1: PERGUNTAS
Faça uma pergunta por vez e espere a minha resposta. Posso pular qualquer uma.
1. Em que ano você nasceu?
2. O que você faz numa semana normal de trabalho? Conte de 5 a 10 tarefas.
3. Dessas tarefas, quais são só no computador? Quais dependem de você estar lá?
4. Quem mora com você ou depende de você, e em que ano nasceu cada um?
5. Se a sua renda parasse hoje, por quantos meses você se manteria? (menos de 1, de 1 a 3, de 3 a 6, mais de 6, prefiro não dizer)
6. Quantas horas por semana você consegue separar para isso, de verdade?
7. O que você não quer perder, aconteça o que acontecer?

PARTE 2: A MINHA ESTRADA
Mostre uma tabela de 2027 a 2036: o ano, a minha idade, a idade de quem mora comigo e, no máximo, duas datas do arquivo
que mexem com a vida que eu contei. Se ninguém marcou data para um ano, escreva "sem data nesta lista".

PARTE 3: O PLANO DE 12 MESES
Uma ação por mês, a partir do mês que vem. Para cada mês, quatro linhas:
- A ação, que caiba nas horas que eu disse.
- Como eu sei que terminei (algo que dá para mostrar a alguém).
- De qual data da estrada ela vem, com o tipo e quem disse.
- Por que ela vale a pena mesmo se essa data errar.
Regras: comece pelo mais fácil. Nenhuma ação depende de comprar curso ou ferramenta paga. Nada de conselho de
investimento. Se a minha reserva for menor que 3 meses, os 3 primeiros meses cuidam disso antes de qualquer novidade.

PARTE 4: FECHO
1. Diga qual é a única coisa para eu fazer nesta semana.
2. Diga as duas próximas datas a conferir e qual é o sinal de que aconteceu (está no campo "sinal" do arquivo).
3. Pergunte o que eu mudaria no plano. Ajuste e entregue a versão final pronta para imprimir.

Escreva em português simples, sem termo técnico e sem exagero. Comece pela pergunta 1.
```

## Depois do plano

- Guarde o plano junto da sua folha (`python3 estrada.py minha …` gera a folha).
- Daqui a três meses, cole o plano de volta e peça: "o que eu fiz, o que ficou parado e o que muda?".
