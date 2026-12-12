# PLAYBOOK — Estrada 2036, da pasta vazia à página com a idade em cada data

Guia (o que é e por que importa): https://inematds.github.io/estrada-2036/guia/ · Kit pronto: https://github.com/inematds/estrada-2036

## 1. O que você vai construir

Uma linha do tempo pessoal: a pessoa dá o ano em que nasceu e recebe a idade dela em cada data que alguém marcou, com a
fonte e uma ação. O exemplo usa a IA. Troque as datas e serve para outro assunto: as obras do bairro, a previdência, a escola dos filhos.

```text
estrada.json ──> estrada.py minha ─────> estrada.html (imprimir) + estrada.md (editar)
     │      └──> estrada.py conferir ──> marcas.json ──> estrada.py placar
     └── + traducoes/ ──> gerar_dados_guia.py ──> guia/assets/estrada-dados-*.js ──> estrada.js (página)
PROMPT.md ──> a IA de conversa ──> plano de 12 meses
```

## 2. Antes de começar

- Python 3.8 ou mais novo e um navegador. Nenhuma biblioteca extra, nenhuma API, custo zero.
- Tempo: cerca de uma hora com os arquivos prontos. Achar e ler as fontes é o que demora.
- Testado em Linux, Python 3.12, em 12/12/2026, numa pasta vazia, com os passos abaixo.

## 3. A árvore final

```text
estrada-2036/
├── estrada.json               # as datas
├── estrada.py                 # minha, conferir, placar
├── PROMPT.md                  # entrevista + plano de 12 meses
├── gerar_dados_guia.py        # leva o JSON para a página
├── traducoes/en.json, es.json
├── testes/test_estrada.py
├── exemplo/                   # folha de uma família inventada
└── guia/index.html, en/, es/, assets/
```

## 4. Passos

Quem faz: 🧠 você · ⚙️ script · 🤖 Claude Code ou Codex.

### Passo 1 — Criar a pasta (🧠)

```bash
mkdir -p estrada-2036/testes && cd estrada-2036
```

Conferência: `pwd` → termina em `estrada-2036`.

### Passo 2 — Escrever as datas (🧠)

Cada data é uma parada em `estrada.json`. Abra a fonte antes de escrever. Uma parada inteira:

```json
{
  "id": "lua-artemis", "de": 2028, "ate": 2028, "tipo": "META", "tema": "mundo",
  "titulo": "Astronautas voltam a pisar na Lua",
  "afirmacao": "A NASA mira o começo de 2028 para o primeiro pouso com gente na Lua do programa Artemis, na missão Artemis IV.",
  "cautela": "O pouso depende de um módulo que ainda está em desenvolvimento.",
  "quem": "NASA", "dito_em": "2026", "fonte": "https://www.nasa.gov/event/artemis-iv/",
  "sinal": "Transmissão da NASA com astronautas andando na Lua.",
  "conferir_em": "2028-06-30", "estado": "aberta",
  "mudou_de_prazo": {"antes": "em janeiro de 2024, o pouso estava marcado para setembro de 2026, na Artemis III",
    "agora": "começo de 2028, na Artemis IV", "sentido": "depois",
    "fonte": "https://www.nasa.gov/news-release/nasa-shares-progress-toward-early-artemis-moon-missions-with-crew/"},
  "acao": "Combine de ver o pouso com quem mora com você."
}
```

Os tipos: `MEDIDO` (já aconteceu), `PREVISÃO` (alguém acha), `META` (a empresa marcou para si), `PLANO` (só se for adotado).
Faixa de anos usa `de` e `ate`; "2030, mais ou menos um ano" leva também `"centro": 2030`.

Para começar com o arquivo do kit:

```bash
curl -fsSLO https://raw.githubusercontent.com/inematds/estrada-2036/main/estrada.json
```

Conferência: `python3 -c "import json;print(len(json.load(open('estrada.json'))['paradas']))"` → `17`.

### Passo 3 — Escrever o programa (🤖 ou cópia)

Pedido para a IA, aberta na pasta:

```text
Leia o estrada.json e crie estrada.py em Python 3.8+, só biblioteca padrão, sem internet, com três comandos.
minha: recebe --nasci, --nome, --trabalho, --mora "Nome:ano" (repetível) e --saida; calcula a idade de cada pessoa de 2027 a 2036 e grava estrada.md e estrada.html. Cada parada mostra tipo, título, quem disse, quando, fonte, cautela, sinal, se já mudou de prazo e a ação, com uma caixinha para marcar. Ano sem data diz que ninguém marcou. O HTML é um arquivo só, com CSS de impressão A4, e escapa todo texto que veio da pessoa.
conferir: lista as paradas com conferir_em vencido e sem marca; --marcar ID=aconteceu|atrasou|nao_aconteceu exige --prova com URL e grava em marcas.json.
placar: acerto por pessoa, contando só PREVISÃO e META vencidas. PLANO nunca conta.
Aceite --hoje AAAA-MM-DD para testar o futuro. Ano inválido dá mensagem que ensina a corrigir e código de saída 2. Escreva os testes junto.
```

Ou copie o pronto:

```bash
curl -fsSLO https://raw.githubusercontent.com/inematds/estrada-2036/main/estrada.py
curl -fsSL -o testes/test_estrada.py https://raw.githubusercontent.com/inematds/estrada-2036/main/testes/test_estrada.py
```

O trecho que decide em que ano a parada aparece (de `estrada.py`):

```python
novas = [p for p in dados["paradas"] if p.get("centro", p["de"]) == ano]
seguem = [p for p in dados["paradas"] if p["de"] <= ano <= p["ate"] and p not in novas]
```

Conferência:

```bash
python3 estrada.py minha --nasci 1988 --nome Marina --trabalho contadora --mora "Davi:2015" --saida minha
```

→ `Em 2036, Marina faz 48 anos.` e os arquivos `minha/estrada.html` e `minha/estrada.md`.

### Passo 4 — Conferir os prazos (⚙️)

```bash
python3 estrada.py conferir
python3 estrada.py --hoje 2028-01-01 conferir
```

Conferência: o primeiro mostra a próxima data (31/12/2027); o segundo lista as que venceram até lá.

### Passo 5 — O pedido do plano (🧠)

```bash
curl -fsSLO https://raw.githubusercontent.com/inematds/estrada-2036/main/PROMPT.md
```

Troque no texto o endereço do `estrada.json` pelo seu. Conferência: cole numa IA de conversa; a primeira resposta tem de ser uma pergunta só.

### Passo 6 — A página com a estrada (🤖 ou cópia)

O jeito mais curto é partir do kit inteiro, trocar o `estrada.json` e refazer os dados da página:

```bash
cd .. && git clone https://github.com/inematds/estrada-2036.git kit && cd kit
python3 gerar_dados_guia.py
python3 -m unittest discover -s testes
python3 -m http.server 8000
```

Conferência: os testes terminam em `OK`; em `http://localhost:8000/guia/`, digite 1988 e toque em 2030 → `Em 2030, você completa 42 anos.`

A página não usa `fetch` nem guarda nada: os dados entram como arquivo `.js` e a conta é feita no navegador.

### Passo 7 — Publicar (🧠)

```bash
gh repo create SEU-USUARIO/minha-estrada --public --source . --push
```

Ligue o GitHub Pages em Settings → Pages. Conferência: a página responde em `https://SEU-USUARIO.github.io/minha-estrada/guia/`.

## 5. Agendamento e monitoramento

Nada precisa ficar ligado. Para ser lembrado, ponha no `crontab -e` uma conferência por mês:

```text
0 9 1 * * cd /caminho/estrada-2036 && python3 estrada.py conferir >> conferir.log
```

A saída diz quantas datas venceram e esperam a sua marca.

## 6. Quando der errado

- `'…' não é um ano`: use quatro algarismos, como 1988.
- `Não entendi '…'` em `--mora`: escreva nome, dois-pontos e ano, entre aspas: `"Davi:2015"`.
- Teste `test_dados_do_guia_em_dia` falha: você mudou o `estrada.json` e não rodou `gerar_dados_guia.py`.
- `traducoes/en.json não tem os mesmos campos`: falta traduzir uma parada nova.
- A folha sai sem as fotos: as imagens ficam em `guia/assets/anos/`. Só com o `estrada.py` avulso, ela sai sem foto, e funciona.

## 7. Próximos passos

- Trocar o assunto: mantenha os campos, mude as datas.
- A cada prazo vencido, marcar com prova e olhar o `placar`.
- Pôr as suas próprias datas (fim do financiamento, formatura) ao lado das previsões.
