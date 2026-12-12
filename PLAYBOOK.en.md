# PLAYBOOK — Estrada 2036, from an empty folder to a page that shows your age on each date

Guide (what it is and why it matters): https://inematds.github.io/estrada-2036/guia/en/ · Ready-to-use kit: https://github.com/inematds/estrada-2036

## 1. What you’ll build

A personal timeline. Enter your birth year to see how old you’ll be at each milestone, along with a source and an action you can take. This example is about AI. Change the dates to use it for any topic, from neighborhood construction to retirement benefits or your kids’ schooling.

```text
estrada.json ──> estrada.py minha ─────> estrada.html (print) + estrada.md (edit)
     │      └──> estrada.py conferir ──> marcas.json ──> estrada.py placar
     └── + traducoes/ ──> gerar_dados_guia.py ──> guia/assets/estrada-dados-*.js ──> estrada.js (web page)
PROMPT.en.md ──> AI chatbot ──> 12-month plan
```

## 2. Before you start

- You’ll need Python 3.8 or later and a web browser. It’s free and requires no extra libraries or APIs.
- Allow about an hour once your files are ready. Finding and reading the sources takes the most time.
- The steps below were tested in an empty folder on Linux with Python 3.12 on December 12, 2026.

## 3. Final folder structure

```text
estrada-2036/
├── estrada.json               # the dates
├── estrada.py                 # minha, conferir, placar
├── PROMPT.en.md                  # interview and 12-month plan
├── gerar_dados_guia.py        # loads the JSON data into the page
├── traducoes/en.json, es.json
├── testes/test_estrada.py
├── exemplo/                   # sample sheet for a fictional family
└── guia/index.html, en/, es/, assets/
```

## 4. Steps

Who does what? 🧠 You · ⚙️ Script · 🤖 Claude Code or Codex.

### Step 1 — Create the folder (🧠)

```bash
mkdir -p estrada-2036/testes && cd estrada-2036
```

Check that the path printed by `pwd` ends in `estrada-2036`.

### Step 2 — Add the dates (🧠)

Each date is a stop in `estrada.json`. Open the source before adding a stop. Here's a complete example.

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

The four types are `MEDIDO` (measured, already happened), `PREVISÃO` (forecast, someone expects it to happen), `META` (target, the company set it for itself), and `PLANO` (plan, depends on whether it's adopted).
Use `de` and `ate` for a range of years. For “2030, give or take a year,” also add `"centro": 2030`.

To start with the file from the kit, run this command.

```bash
curl -fsSLO https://raw.githubusercontent.com/inematds/estrada-2036/main/estrada.json
```

Check that `python3 -c "import json;print(len(json.load(open('estrada.json'))['paradas']))"` prints `17`.

### Step 3 — Write the program (🤖 or copy it)

Open the AI tool in the project folder and give it this prompt.

```text
Read estrada.json and create estrada.py in Python 3.8 or later. Use only the standard library and run offline. Include three commands.
minha: Accept --nasci, --nome, --trabalho, --mora "Nome:ano" (can be used more than once), and --saida. Calculate each person's age for every year from 2027 through 2036 and write estrada.md and estrada.html. For each stop, show the type, title, who said it, when they said it, the source, what to watch out for, the sign, whether the date has already changed, and the action. Include a checkbox. If a year has no dates, say that no one has set a date for that year. Make the HTML a single file with CSS for printing on A4 paper, and escape all text entered by the user.
conferir: List stops whose conferir_em date has passed and whose outcome has yet to be recorded. When given --marcar ID=aconteceu|atrasou|nao_aconteceu, require a URL via --prova and save the outcome in marcas.json.
placar: Show how often each person got it right. Count only PREVISÃO and META entries whose deadlines have passed. PLANO never counts.
Accept --hoje AAAA-MM-DD so future dates can be tested. If a year is invalid, print a message explaining how to fix it and exit with code 2. Write the tests as well.
```

Or copy the finished program and its tests.

```bash
curl -fsSLO https://raw.githubusercontent.com/inematds/estrada-2036/main/estrada.py
curl -fsSL -o testes/test_estrada.py https://raw.githubusercontent.com/inematds/estrada-2036/main/testes/test_estrada.py
```

This snippet from `estrada.py` decides which year each stop appears in.

```python
novas = [p for p in dados["paradas"] if p.get("centro", p["de"]) == ano]
seguem = [p for p in dados["paradas"] if p["de"] <= ano <= p["ate"] and p not in novas]
```

Run this command to check the program.

```bash
python3 estrada.py minha --nasci 1988 --nome Marina --trabalho contadora --mora "Davi:2015" --saida minha
```

It prints `Em 2036, Marina faz 48 anos.` and creates `minha/estrada.html` and `minha/estrada.md`.

### Step 4 — Check the deadlines (⚙️)

```bash
python3 estrada.py conferir
python3 estrada.py --hoje 2028-01-01 conferir
```

The first command shows the next date (12/31/2027). The second lists the stops whose deadlines have passed by January 1, 2028.

### Step 5 — Ask for a plan (🧠)

```bash
curl -fsSLO https://raw.githubusercontent.com/inematds/estrada-2036/main/PROMPT.en.md
```

In the prompt, replace the address for `estrada.json` with your own. Paste the prompt into an AI chat and check that the first reply contains just one question.

### Step 6 — Set up the road page (🤖 or copy it)

The quickest way is to start with the full kit, replace `estrada.json`, and rebuild the page data.

```bash
cd .. && git clone https://github.com/inematds/estrada-2036.git kit && cd kit
python3 gerar_dados_guia.py
python3 -m unittest discover -s testes
python3 -m http.server 8000
```

Check that the tests end with `OK`. At `http://localhost:8000/guia/`, enter 1988 and tap 2030. The page should show `Em 2030, você completa 42 anos.`

The page loads its data from a `.js` file and does the math in your browser. It runs without `fetch` or any storage.

### Step 7 — Publish (🧠)

```bash
gh repo create SEU-USUARIO/minha-estrada --public --source . --push
```

Enable GitHub Pages under Settings → Pages. Check that the page loads at `https://SEU-USUARIO.github.io/minha-estrada/guia/en/`.

## 5. Scheduling and monitoring

Nothing needs to stay running. For a monthly reminder, add this check to your `crontab -e`:

```text
0 9 1 * * cd /caminho/estrada-2036 && python3 estrada.py conferir >> conferir.log
```

The output tells you how many dates have passed and still need you to mark them.

## 6. Troubleshooting

- `'…' não é um ano`: Use a four-digit year, such as 1988.
- `Não entendi '…'` with `--mora`: Put the name and year in quotes, separated by a colon, like `"Davi:2015"`.
- The `test_dados_do_guia_em_dia` test fails. You changed `estrada.json` without running `gerar_dados_guia.py`.
- `traducoes/en.json não tem os mesmos campos`: A new stop still needs to be translated.
- The sheet has no photos. The images are in `guia/assets/anos/`. If you run `estrada.py` on its own, it still creates the sheet without photos.

## 7. Next steps

- Change the topic. Keep the fields and update the dates.
- As each deadline passes, record what happened with evidence and check the `placar`.
- Add your own dates, like when you’ll pay off a loan or graduate, alongside the forecasts.
