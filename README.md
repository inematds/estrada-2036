# Estrada 2036

[![Estrada 2036: que idade você vai ter em cada data da IA?](guia/assets/banner.jpg)](https://inematds.github.io/estrada-2036/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

**A IA tem datas até 2036. Que idade você vai ter?** A Estrada 2036 junta numa linha só as datas que marcaram para a IA,
os robôs, a Lua e o dinheiro, com a sua idade em cada uma. Cada parada diz o tipo da data (medido, previsão, meta ou
plano), quem falou, quando, a fonte, o sinal que prova e uma coisa para fazer agora. Grátis, sem cadastro, sem API.

**Previsão não é fato.** Este projeto mostra quem disse o quê; não garante nenhuma data.

## 📖 Guia de uso

**https://inematds.github.io/estrada-2036/guia/**: digite o ano em que nasceu e veja a sua estrada, no navegador.
O ano que você digita não sai do seu aparelho.

**🎬 Vídeo:** [Quantos anos você vai ter em 2036? 4 datas da IA, de 2027 até lá](https://www.youtube.com/watch?v=_TngrkXyg7Y) (45 segundos)

**🎬 Vídeo:** [US$ 1 milhão por pessoa em 2035? Você entra nessa conta?](https://www.youtube.com/watch?v=T9HwioWdk6A) (43 segundos)

**🎬 Vídeo:** [Renda sem emprego até 2036? Quem prometeu, e o que já tem contrato](https://www.youtube.com/watch?v=NGaUAvkGERE) (3 min 27 s)

- Plano de 12 meses com a sua IA: [PROMPT.md](PROMPT.md)
- Construir do zero, com outras datas: [PLAYBOOK.md](PLAYBOOK.md)
- Exemplo com uma família inventada: [exemplo/estrada.md](exemplo/estrada.md) · [página](https://inematds.github.io/estrada-2036/exemplo/estrada.html)

## Para começar sem programar

Abra o Claude Code ou o Codex numa pasta sua e cole:

```text
Leia o projeto https://github.com/inematds/estrada-2036 (o README, o PROMPT.md e o estrada.json) e me explique em linguagem simples o que ele faz e o que ele não promete. Não instale nem mude nada antes do meu sim. Com o meu sim: 1) baixe o projeto numa pasta minha e rode os testes; 2) me pergunte, uma coisa por vez, em que ano eu nasci, qual é o meu trabalho e quem mora comigo, com o ano em que cada um nasceu; 3) gere a minha estrada e abra a página para eu ver e imprimir; 4) siga o PROMPT.md e monte comigo um plano de 12 meses, com uma ação por mês. Use só as datas do estrada.json, dizendo sempre se é medido, previsão, meta ou plano. Não invente número, data nem fonte. O que eu responder fica no meu computador.
```

## O que ele não faz

- Não prevê nada: só organiza o que outras pessoas previram, com a fonte.
- Não diz se o seu emprego acaba. Tarefa não é emprego.
- Não tem todas as previsões: são 17 datas, com fonte aberta e lida até 12/12/2026. Ninguém desta lista marcou uma data só para 2033 ou 2034.
- Não envia nada pela internet.

---

## Instalação técnica

Python 3.8 ou mais novo, só a biblioteca padrão. Testado em Linux com Python 3.12, em 12/12/2026.

```bash
git clone https://github.com/inematds/estrada-2036.git
cd estrada-2036
python3 -m unittest discover -s testes
```

### A sua folha

```bash
python3 estrada.py minha --nasci 1988 --nome Marina --trabalho contadora \
  --mora "Davi:2015" --mora "Célia:1955" --saida minha
```

Gera `minha/estrada.html` (para ver e imprimir, com as imagens dentro) e `minha/estrada.md` (para editar).
A pasta `minha/` está no `.gitignore`: os seus dados não vão para o repositório.

### Conferir o que venceu

```bash
python3 estrada.py conferir                                               # o que venceu e espera marca
python3 estrada.py conferir --marcar ID=aconteceu --prova https://...     # ou atrasou, ou nao_aconteceu
python3 estrada.py placar                                                 # acerto por pessoa que previu
```

Só previsão e meta contam no placar. Plano é recomendação e fica de fora. Sem link de prova, a marca não entra.

### Os arquivos

| Arquivo | O que é |
|---|---|
| `estrada.json` | as datas: tipo, quem, quando disse, fonte, sinal, estado e se já mudou de prazo |
| `estrada.py` | gera a folha, confere prazos e mostra o placar |
| `PROMPT.md` | o pedido para a IA montar o plano de 12 meses |
| `gerar_dados_guia.py` + `traducoes/` | levam o `estrada.json` para o guia em PT, EN e ES |
| `testes/` | testes automáticos |
| `guia/` | a página de uso (o `index.html` da raiz só leva até ela) |

## O processo, do início ao fim

Quem faz: 🧠 você · ⚙️ script · 🤖 sessão de IA.

1. 🧠 **Achar a data.** Alguém marca um prazo numa entrevista, num relatório ou num site. Abra a fonte e leia o trecho.
2. 🧠 **Escrever a parada** em `estrada.json`, com todos os campos. Sem fonte aberta, não entra.
3. ⚙️ **Testar**: `python3 -m unittest discover -s testes`. Falta de campo, tipo errado ou guia desatualizado reprova.
4. 🤖 **Traduzir** os textos novos em `traducoes/en.json` e `traducoes/es.json`.
5. ⚙️ **Atualizar o guia**: `python3 gerar_dados_guia.py`. Acrescente a linha nova na tabela das três páginas do guia.
6. ⚙️ **Publicar**: `git commit` e `git push`. O GitHub Pages atualiza sozinho.
7. ⚙️ **Conferir os prazos**: `python3 estrada.py conferir`. Próxima data: 31/12/2027.
8. 🧠 **Marcar com prova**: `python3 estrada.py conferir --marcar ID=resultado --prova URL`, e depois `placar`.
9. 🧠 **Quem usa**: abre o guia, vê a idade, gera a folha e monta o plano com o `PROMPT.md`.

## Fontes

Cada parada do `estrada.json` traz o link. As principais: Epoch AI, Fortune, AI Futures Project, NASA, Constellation, 1X,
Decrypt, 24/7 Wall St. (relatório do Goldman Sachs), Teslarati e [AI 2040: Plan A](https://ai-2040.com).

## Vizinhos

[Placar 2027](https://inematds.github.io/placar-ia-2027/guia/) · [Relógio 2027](https://inematds.github.io/relogio-2027/guia/) ·
[Escada 2028](https://inematds.github.io/futuro2028/guia/) · [Pare e pense 2027](https://inematds.github.io/pare-e-pense-2027/guia/) ·
[Cinco futuros](https://github.com/inematds/cinco-futuros) (em construção)

## Licença

MIT. Feito pelo [INEMA.CLUB](https://inema.club), grátis, direto na internet.
