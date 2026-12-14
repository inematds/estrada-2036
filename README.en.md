# Estrada 2036

[![Estrada 2036: How old will you be at each AI milestone?](guia/assets/banner-en.jpg)](https://inematds.github.io/estrada-2036/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

**There are dates on the AI timeline through 2036. How old will you be?** Estrada 2036 puts key dates for AI,
robots, the Moon, and money on one timeline and shows how old you’ll be at each stop. Each stop labels the date as
measured, forecast, target, or plan. It also shows who gave the date, when they said it, the source, the sign to look for,
and one thing you can do now. Free, with no sign-up or API required.

**A forecast isn’t a fact.** This project shows who said what. None of the dates are guaranteed.

## 📖 User guide

**https://inematds.github.io/estrada-2036/guia/en/**: Enter your birth year to see your road in your browser.
Your birth year stays on your device.

**🎬 Video:** [How old will you be in 2036? Four dates for AI, from 2027 to 2036](https://www.youtube.com/watch?v=_TngrkXyg7Y) (45 seconds, in Portuguese)

**🎬 Video:** [$1 million per person in 2035? Are you included?](https://www.youtube.com/watch?v=T9HwioWdk6A) (43 seconds, in Portuguese)

- Make a 12-month plan with your AI assistant: [PROMPT.en.md](PROMPT.en.md)
- Build from scratch with different dates: [PLAYBOOK.en.md](PLAYBOOK.en.md)
- Example with a fictional family: [exemplo/estrada.md](exemplo/estrada.md) (in Portuguese) · [web page](https://inematds.github.io/estrada-2036/exemplo/estrada.html)

## Get started without coding

Open Claude Code or Codex in a folder of your own and paste this:

```text
Read the README, PROMPT.en.md, and estrada.json in https://github.com/inematds/estrada-2036. Explain in plain language what the project does and what it doesn't promise. Wait for me to say yes before you install or change anything. Once I say yes: 1) Download the project into a folder of my own and run the tests. 2) Ask me one question at a time about the year I was born, what I do for work, and who lives with me and what year each person was born. 3) Generate my road and open the page so I can look at it and print it. 4) Follow PROMPT.en.md and help me make a 12-month plan with one action per month. Use only the dates in estrada.json and always label each one as measured, forecast, target, or plan. Don't make up any numbers, dates, or sources. Keep my answers on my computer.
```

## What it doesn’t do

- It makes no forecasts of its own. It organizes other people’s forecasts and links to their sources.
- It can’t tell you whether your job will go away. A job includes many tasks.
- It covers 17 dates from publicly available sources reviewed through December 12, 2026. None of the sources singled out 2033 or 2034.
- It doesn’t send anything over the internet.

---

## Technical setup

Python 3.8 or later. Uses only the standard library. Tested on Linux with Python 3.12 on December 12, 2026.

```bash
git clone https://github.com/inematds/estrada-2036.git
cd estrada-2036
python3 -m unittest discover -s testes
```

### Your sheet

```bash
python3 estrada.py minha --nasci 1988 --nome Marina --trabalho contadora \
  --mora "Davi:2015" --mora "Célia:1955" --saida minha
```

This creates `minha/estrada.html` for viewing and printing, with images included, and `minha/estrada.md` for editing.
The `minha/` folder is listed in `.gitignore`, so your data stays out of the repository.

### Check which dates have passed

```bash
python3 estrada.py conferir                                               # o que venceu e espera marca
python3 estrada.py conferir --marcar ID=aconteceu --prova https://...     # ou atrasou, ou nao_aconteceu
python3 estrada.py placar                                                 # acerto por pessoa que previu
```

Only forecasts and targets count toward the scoreboard. Plans are recommendations. You need a link to evidence to record an outcome.

### Files

| File | What it does |
|---|---|
| `estrada.json` | Lists each date, its type, who gave it, when they gave it, the source, the sign, the status, and whether the deadline has changed |
| `estrada.py` | Creates the sheet, checks deadlines, and shows the scoreboard |
| `PROMPT.en.md` | The prompt that asks AI to create the 12-month plan |
| `gerar_dados_guia.py` + `traducoes/` | Bring `estrada.json` into the guide in PT, EN e ES |
| `testes/` | Automated tests |
| `guia/` | The user guide. The root `index.html` takes you there |

## The process from start to finish

Who does each step? 🧠 You · ⚙️ Script · 🤖 AI session.

1. 🧠 **Find the date.** Someone sets a deadline in an interview, a report, or on a website. Open the source and read the relevant passage.
2. 🧠 **Add the stop** to `estrada.json` and fill in every field. Only add it if you can open the source.
3. ⚙️ **Run the tests.** Use `python3 -m unittest discover -s testes`. The tests fail if a field is missing, a value is the wrong type, or the guide is out of date.
4. 🤖 **Translate** the new text in `traducoes/en.json` and `traducoes/es.json`.
5. ⚙️ **Update the guide.** Run `python3 gerar_dados_guia.py`. Add the new row to the table on each of the guide’s three pages.
6. ⚙️ **Publish.** Run `git commit` and `git push`. GitHub Pages updates automatically.
7. ⚙️ **Check the deadlines.** Run `python3 estrada.py conferir`. The next deadline is December 31, 2027.
8. 🧠 **Record the outcome with evidence.** Run `python3 estrada.py conferir --marcar ID=resultado --prova URL`, then `placar`.
9. 🧠 **Use the guide.** Open it, see how old you’ll be, generate your sheet, and use `PROMPT.en.md` to make your plan.

## Sources

Each stop in `estrada.json` includes a source link. The main sources are Epoch AI, Fortune, AI Futures Project, NASA, Constellation, 1X,
Decrypt, 24/7 Wall St. (Goldman Sachs report), Teslarati, and [AI 2040: Plan A](https://ai-2040.com).

## Related projects

[Placar 2027](https://inematds.github.io/placar-ia-2027/guia/en/) · [Relógio 2027](https://inematds.github.io/relogio-2027/guia/en/) ·
[Escada 2028](https://inematds.github.io/futuro2028/guia/en/) · [Pare e pense 2027](https://inematds.github.io/pare-e-pense-2027/guia/en/) ·
[Cinco futuros](https://github.com/inematds/cinco-futuros) (under construction)

## License

MIT. Made by [INEMA.CLUB](https://inema.club) and available free online.
