#!/usr/bin/env python3
"""Estrada 2036: a sua década, ano a ano, com o que foi previsto, quem disse e o sinal que prova.

Uso:
  python3 estrada.py minha --nasci 1988 --nome Marina --trabalho contadora --mora "Davi:2015" --mora "Célia:1955"
  python3 estrada.py conferir                                  lista o que já venceu e espera a sua marca
  python3 estrada.py conferir --marcar ID=aconteceu --prova URL
  python3 estrada.py placar                                    acerto por pessoa que previu

Só a biblioteca padrão do Python, sem internet. Nada sai do seu computador.
"""
import argparse
import base64
import datetime as dt
import html
import json
import re
import sys
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
INICIO, FIM = 2027, 2036
RESULTADOS = ("aconteceu", "atrasou", "nao_aconteceu")
ROTULO = {"aconteceu": "aconteceu", "atrasou": "atrasou", "nao_aconteceu": "não aconteceu"}
# Só quem afirmou uma data pode acertar ou errar. Plano é conselho, esperança não tem data, medido já passou.
CONTAM = ("PREVISÃO", "META")
COR = {"MEDIDO": "#7CE0C6", "PREVISÃO": "#38bdf8", "META": "#FACC15", "PLANO": "#c084fc", "ESPERANÇA": "#cbd5e1"}


class Erro(Exception):
    """Erro que a pessoa consegue corrigir; a mensagem diz como."""


def carregar(caminho=None):
    return json.loads(Path(caminho or AQUI / "estrada.json").read_text(encoding="utf-8"))


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def ano_valido(valor, hoje):
    try:
        ano = int(str(valor).strip())
    except ValueError:
        raise Erro(f"'{valor}' não é um ano. Use quatro algarismos, como 1988.")
    if not 1900 <= ano <= hoje.year:
        raise Erro(f"O ano {ano} está fora do intervalo de 1900 a {hoje.year}.")
    return ano


def ler_morador(texto, hoje):
    """'Davi:2015' -> {'nome': 'Davi', 'nasci': 2015}"""
    nome, sep, ano = texto.rpartition(":")
    if not sep or not nome.strip():
        raise Erro(f"Não entendi '{texto}'. Escreva nome e ano de nascimento com dois-pontos: \"Davi:2015\".")
    return {"nome": nome.strip(), "nasci": ano_valido(ano, hoje)}


def achar_trabalho(dados, texto):
    """Escolhe o grupo de trabalho pela palavra mais longa que casa com o começo de uma palavra do texto."""
    palavras = re.findall(r"[a-z0-9]+", sem_acento(texto or ""))
    frase = " ".join(palavras)
    melhor, tamanho = None, 0
    for chave, grupo in dados["trabalhos"].items():
        for p in [chave] + grupo["palavras"]:
            p = sem_acento(p)
            casa = p in palavras if len(p) <= 3 else (f" {p}" in f" {frase}")
            if casa and len(p) > tamanho:
                melhor, tamanho = chave, len(p)
    return melhor


def paradas_do_ano(dados, ano):
    """(paradas que começam neste ano, paradas de faixa que continuam valendo)"""
    novas = [p for p in dados["paradas"] if p.get("centro", p["de"]) == ano]
    seguem = [p for p in dados["paradas"] if p["de"] <= ano <= p["ate"] and p not in novas]
    return novas, seguem


def marcos(nome, idade):
    """Só conta de idade: nada aqui é previsão."""
    if idade == 18:
        return f"{nome}: maior de idade"
    if idade > 0 and idade % 10 == 0:
        return f"{nome}: {idade} anos redondos"
    return None


def montar(dados, pessoa):
    anos = []
    for ano in range(INICIO, FIM + 1):
        novas, seguem = paradas_do_ano(dados, ano)
        casa = [{"nome": m["nome"], "idade": ano - m["nasci"]} for m in pessoa["mora"]]
        avisos = [marcos(pessoa["nome"] or "Você", ano - pessoa["nasci"])] + [marcos(c["nome"], c["idade"]) for c in casa]
        anos.append({"ano": ano, "idade": ano - pessoa["nasci"], "casa": casa, "marcos": [a for a in avisos if a],
                     "novas": novas, "seguem": seguem})
    chave = achar_trabalho(dados, pessoa["trabalho"])
    return {"pessoa": pessoa, "anos": anos, "trabalho": dados["trabalhos"].get(chave), "dados": dados}


def data_br(s):
    if not s:
        return ""
    meses = "jan fev mar abr mai jun jul ago set out nov dez".split()
    p = s.split("-")
    if len(p) == 3:
        return f"{p[2]}/{p[1]}/{p[0]}"
    if len(p) == 2:
        return f"{meses[int(p[1]) - 1]}/{p[0]}"
    return p[0]


def faixa(p):
    return str(p["de"]) if p["de"] == p["ate"] else f"{p['de']} a {p['ate']}"


def gerar_md(e):
    pes, d = e["pessoa"], e["dados"]
    quem = pes["nome"] or "você"
    s = [f"# A estrada de {quem} até {FIM}", "", f"> {d['aviso']} Fontes conferidas em {data_br(d['conferido_em'])}.", ""]
    if e["trabalho"]:
        t = e["trabalho"]
        s += [f"**Seu trabalho ({pes['trabalho']}), para começar já:** {t['agora']}", "", f"**O que continua com você:** {t['guarda']}.", ""]
    elif pes["trabalho"]:
        s += [f"**Seu trabalho ({pes['trabalho']}):** não está na lista do kit. Use o `PROMPT.md` para montar a parte do trabalho com a sua IA.", ""]
    for a in e["anos"]:
        s += [f"## {a['ano']} · {a['idade']} anos", ""]
        if a["casa"]:
            s += ["Em casa: " + ", ".join(f"{c['nome']}, {c['idade']}" if c["idade"] else f"{c['nome']}, menos de 1" for c in a["casa"]) + ".", ""]
        if a["marcos"]:
            s += ["Marco da idade: " + "; ".join(a["marcos"]) + ".", ""]
        for p in a["novas"]:
            s += [f"### [{p['tipo']}] {p['titulo']}", "", p["afirmacao"], "", f"- **Quem disse:** {p['quem']}, {data_br(p['dito_em'])}. [Fonte]({p['fonte']})",
                  f"- **Cuidado:** {p['cautela']}", f"- **O sinal que prova:** {p['sinal']}"]
            m = p.get("mudou_de_prazo")
            if m:
                s.append(f"- **Já mudou:** {m['antes']}; agora, {m['agora']}. [Fonte]({m['fonte']})")
            s += [f"- [ ] **Para fazer agora:** {p['acao']}", ""]
        if not a["novas"]:
            s += ["Ninguém desta lista marcou uma data só para este ano. Escreva a sua: ______________________", ""]
        if a["seguem"]:
            s += ["Ainda valendo neste ano: " + "; ".join(f"{p['titulo']} ({faixa(p)})" for p in a["seguem"]) + ".", ""]
    s += ["---", "", "Estrada 2036 · kit grátis do INEMA.CLUB · https://inematds.github.io/estrada-2036/guia/", ""]
    return "\n".join(s)


CSS = """
:root{--am:#FACC15}*{box-sizing:border-box}html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;background:#0c0c10;color:#f2f2f5;font:400 18px/1.55 Inter,system-ui,-apple-system,"Segoe UI",sans-serif}
h1,h2,h3,.ano,.id b{font-family:Sora,Inter,system-ui,sans-serif;font-weight:800;letter-spacing:-.03em;line-height:1.05;margin:0}
a{color:inherit}p{margin:0}.w{max-width:1120px;margin:auto;padding:0 28px}
header{padding:72px 0 40px}header h1{font-size:clamp(2.6rem,7.6vw,5.6rem)}header h1 em{font-style:normal;color:var(--am)}
.av{color:#a9a9b5;margin-top:18px;max-width:44em}
.tr{margin-top:28px;border-left:6px solid var(--am);padding:4px 0 4px 20px;font-size:1.15rem;max-width:44em}.tr p+p{margin-top:8px}
.trilho{position:sticky;top:0;z-index:3;background:#0c0c10f2;border-block:1px solid #2b2b35}.trilho .w{display:flex;justify-content:space-between;overflow-x:auto;gap:8px}
.trilho a{font:700 1rem Sora,system-ui;padding:12px 4px;text-decoration:none;color:#b9b9c4}
section{position:relative;border-bottom:1px solid #2b2b35;overflow:hidden}
.topo{position:relative;min-height:400px;display:flex;align-items:flex-end;background:#15151c center/cover}
.topo::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#0c0c1000 35%,#0c0c10 100%)}
.topo .w{position:relative;z-index:1;width:100%;display:flex;flex-wrap:wrap;gap:6px 40px;align-items:last baseline;padding-top:40px;padding-bottom:22px}
.ano{font-size:clamp(6.4rem,24vw,17rem);line-height:.8;color:var(--am)}.cena{display:block;width:100%;max-height:92vh;object-fit:cover;object-position:50% 10%}.foto{min-height:0;background:none}.foto::after{display:none}.foto .ano{font-size:clamp(2.8rem,7vw,5rem);line-height:1}
.id b{display:block;font-size:clamp(2.8rem,7vw,5rem)}.id span{font-size:1.2rem}
.casa{display:flex;flex-wrap:wrap;gap:8px;padding:8px 0 0}.casa li,.marco{list-style:none;border:1px solid #4b4b5a;border-radius:8px;padding:5px 12px;font-weight:600}
.marco{border-color:var(--am);color:var(--am);display:inline-block;margin:0 8px 8px 0}
.paradas{display:grid;gap:34px;padding-top:26px;padding-bottom:54px}.p{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:16px 40px;border-top:5px solid var(--c);padding-top:18px}
.selo{display:inline-block;background:var(--c);color:#111;font:800 .86rem Sora,system-ui;letter-spacing:.08em;padding:5px 12px;border-radius:6px;margin-bottom:12px}
.p h3{font-size:clamp(1.6rem,3.4vw,2.5rem);margin-bottom:12px}.quem{color:#b9b9c4;margin-top:12px;font-size:1rem}
dl{margin:0;display:grid;gap:12px;align-content:start}dt{font:700 .9rem Sora,system-ui;color:var(--c)}dd{margin:2px 0 0;font-size:1.02rem}
.agora{grid-column:1/-1;background:#FACC15;color:#17130a;border-radius:12px;padding:16px 20px;font-size:1.14rem}.agora b{font-family:Sora,system-ui}.q{display:inline-block;width:1.05em;height:1.05em;border:2.5px solid #17130a;border-radius:4px;background:#fff;vertical-align:-.15em;margin-right:.6em}
.vazio{font-size:1.3rem;padding:20px 0}.vazio i{display:block;border-bottom:2px dashed #6b6b78;height:58px}.seg{color:#b9b9c4}
footer{padding:36px 0 60px;color:#b9b9c4}
@media(max-width:760px){.p{grid-template-columns:1fr}.w{padding:0 18px}.topo{min-height:300px}header{padding-top:44px}}
@media print{@page{size:A4;margin:12mm}body{background:#fff;color:#111;font-size:11pt}.trilho{display:none}section{break-inside:auto;border-color:#ccc}.topo{min-height:0;background:none!important}.topo::after{display:none}
.ano,.foto .ano{font-size:64pt;color:#111}header h1{font-size:34pt}header h1 em{color:#111;background:linear-gradient(transparent 60%,#FACC15 60%)}.id b{font-size:28pt}.p{break-inside:avoid}.p h3{font-size:14pt}dt{color:#111}.quem,.seg,.av,footer{color:#444}.marco{color:#111}.paradas{padding:8pt 0 18pt}.cena{width:auto;max-width:100%;height:66mm;max-height:none;border-radius:3mm;break-after:avoid}.topo{break-inside:avoid;break-after:avoid}.paradas{gap:12pt!important;font-size:9.5pt}.p{gap:6pt 18pt;padding-top:8pt}.selo{font-size:7.5pt;margin-bottom:5pt;padding:2pt 6pt}.p h3{margin-bottom:5pt}.quem,dd,dt{font-size:8.8pt}.quem{margin-top:5pt}dl{gap:5pt}.agora{font-size:10pt;padding:6pt 10pt;break-before:avoid}section{padding-bottom:4pt;overflow:visible}header{padding:0 0 12pt}.topo .w{padding:14pt 0 4pt}.w{padding:0}}
"""


# A mesma rua envelhecendo; algumas imagens valem para mais de um ano.
CENAS = {2031: "2031-32", 2032: "2031-32", 2033: "2033-35", 2034: "2033-35", 2035: "2033-35"}


def foto(ano):
    """Imagem do ano, se o kit trouxer uma, embutida para o arquivo funcionar sozinho."""
    f = AQUI / "guia" / "assets" / "anos" / f"{CENAS.get(ano, ano)}.jpg"
    return "data:image/jpeg;base64," + base64.b64encode(f.read_bytes()).decode() if f.exists() else None


def gerar_html(e):
    x = lambda v: html.escape(str(v), quote=True)
    pes, d = e["pessoa"], e["dados"]
    quem = pes["nome"]
    tit = f"A estrada de {quem} até {FIM}" if quem else f"A minha estrada até {FIM}"
    o = [f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{x(tit)}</title><style>{CSS}</style></head><body>',
         f'<header><div class="w"><h1>{x(tit).replace(str(FIM), f"<em>{FIM}</em>")}</h1><p class="av">{x(d["aviso"])} Fontes conferidas em {data_br(d["conferido_em"])}.</p>']
    if e["trabalho"]:
        o.append(f'<div class="tr"><p><b>Para começar já no seu trabalho ({x(pes["trabalho"])}):</b> {x(e["trabalho"]["agora"])}</p><p><b>O que continua com você:</b> {x(e["trabalho"]["guarda"])}.</p></div>')
    elif pes["trabalho"]:
        o.append(f'<div class="tr"><p>O trabalho "{x(pes["trabalho"])}" não está na lista do kit. Cole o PROMPT.md na sua IA para montar essa parte.</p></div>')
    o.append('</div></header><nav class="trilho" aria-label="Anos"><div class="w">' + "".join(f'<a href="#a{a["ano"]}">{a["ano"]}</a>' for a in e["anos"]) + "</div></nav><main>")
    for a in e["anos"]:
        f = foto(a["ano"]) if CENAS.get(a["ano"], a["ano"]) != CENAS.get(a["ano"] - 1) else None
        o.append(f'<section id="a{a["ano"]}">' + (f'<img class="cena" src="{f}" alt="A mesma rua brasileira em {a["ano"]}">' if f else "") + f'<div class="topo{" foto" if f else ""}"><div class="w"><h2 class="ano">{a["ano"]}</h2><p class="id"><b>{a["idade"]} anos</b><span>{x(quem) if quem else "você"}</span></p>')
        if a["casa"]:
            o.append('<ul class="casa">' + "".join(f'<li>{x(c["nome"])}, {c["idade"] or "menos de 1"}</li>' if c["idade"] >= 0 else "" for c in a["casa"]) + "</ul>")
        o.append('</div></div><div class="w paradas">')
        if a["marcos"]:
            o.append("<div>" + "".join(f'<span class="marco">{x(m)}</span>' for m in a["marcos"]) + "</div>")
        for p in a["novas"]:
            m = p.get("mudou_de_prazo")
            o.append(f'<article class="p" style="--c:{COR[p["tipo"]]}"><div><span class="selo">{x(p["tipo"])}</span><h3>{x(p["titulo"])}</h3><p>{x(p["afirmacao"])}</p><p class="quem">{x(p["quem"])}, {data_br(p["dito_em"])} · <a href="{x(p["fonte"])}">fonte</a></p></div>'
                     f'<dl><div><dt>O sinal que prova</dt><dd>{x(p["sinal"])}</dd></div><div><dt>Cuidado</dt><dd>{x(p["cautela"])}</dd></div>'
                     + (f'<div><dt>Já mudou</dt><dd>{x(m["antes"][0].upper() + m["antes"][1:])}; agora, {x(m["agora"])}. <a href="{x(m["fonte"])}">fonte</a></dd></div>' if m else "")
                     + f'</dl><p class="agora"><i class="q"></i><b>Para fazer agora:</b> {x(p["acao"])}</p></article>')
        if not a["novas"]:
            o.append('<p class="vazio">Ninguém desta lista marcou uma data só para este ano. Escreva a sua:<i></i></p>')
        if a["seguem"]:
            o.append('<p class="seg"><b>Ainda valendo:</b> ' + "; ".join(f'{x(p["titulo"])} ({faixa(p)})' for p in a["seguem"]) + ".</p>")
        o.append("</div></section>")
    o.append('</main><footer><div class="w">Estrada 2036 · kit grátis do INEMA.CLUB, direto na internet · <a href="https://inematds.github.io/estrada-2036/guia/">guia</a></div></footer></body></html>')
    return "".join(o)


# ---------- conferir e placar ----------

def ler_marcas(caminho):
    return json.loads(caminho.read_text(encoding="utf-8")) if caminho.exists() else {}


def com_data(dados):
    """Tudo que pode vencer: as paradas da estrada e os prazos antigos."""
    return [p for p in dados["paradas"] + dados.get("prazos_vencidos", []) if p.get("conferir_em")]


def estado_de(p, marcas):
    return marcas.get(p["id"], {}).get("estado") or p.get("estado", "aberta")


def vencidas(dados, marcas, hoje):
    """(sem marca, já marcadas) entre as que passaram da data."""
    v = [p for p in com_data(dados) if dt.date.fromisoformat(p["conferir_em"]) < hoje]
    return [p for p in v if estado_de(p, marcas) not in RESULTADOS], [p for p in v if estado_de(p, marcas) in RESULTADOS]


def marcar(dados, marcas, pedido, prova, hoje):
    ident, sep, res = pedido.partition("=")
    res = sem_acento(res.strip()).replace(" ", "_")
    p = next((q for q in com_data(dados) if q["id"] == ident.strip()), None)
    if not p:
        raise Erro(f"Não achei a parada '{ident}'. Os nomes aparecem em: python3 estrada.py conferir --todas")
    if not sep or res not in RESULTADOS:
        raise Erro("Diga o resultado: aconteceu, atrasou ou nao_aconteceu. Exemplo: --marcar lua-artemis=aconteceu")
    if not prova or not re.match(r"https?://\S+$", prova):
        raise Erro("Falta a prova. Cole o endereço da página que mostra o resultado: --prova https://...")
    if res != "aconteceu" and dt.date.fromisoformat(p["conferir_em"]) >= hoje:
        raise Erro(f"O prazo de '{p['id']}' só vence em {data_br(p['conferir_em'])}. Antes disso, só dá para marcar 'aconteceu'.")
    marcas[p["id"]] = {"estado": res, "prova": prova, "marcado_em": hoje.isoformat()}
    return p, res


def placar(dados, marcas):
    """Acerto por quem previu. Faixa de probabilidade, plano e esperança ficam fora da conta."""
    t = {}
    for p in com_data(dados):
        if p["tipo"] not in CONTAM or p.get("probabilidade"):
            continue
        l = t.setdefault(re.sub(r"\s*\(.*\)$", "", p["quem"]), {"acertou": 0, "resolvidas": 0, "abertas": 0, "mudou": 0})
        est = estado_de(p, marcas)
        if est in RESULTADOS:
            l["resolvidas"] += 1
            l["acertou"] += est == "aconteceu"
        else:
            l["abertas"] += 1
        l["mudou"] += bool(p.get("mudou_de_prazo"))
    return t


def main(argv=None):
    a = argparse.ArgumentParser(description="A sua década, ano a ano, com o que foi previsto e quem disse.")
    a.add_argument("--hoje", help="data para testes, AAAA-MM-DD")
    a.add_argument("--marcas", default=str(AQUI / "marcas.json"), help="arquivo das suas marcas")
    s = a.add_subparsers(dest="cmd", required=True)
    m = s.add_parser("minha", help="gera a sua estrada em .md e .html")
    m.add_argument("--nasci", required=True, help="ano em que você nasceu")
    m.add_argument("--nome", default="")
    m.add_argument("--trabalho", default="")
    m.add_argument("--mora", action="append", default=[], metavar="NOME:ANO", help="quem mora com você; repita para cada pessoa")
    m.add_argument("--saida", default="minha-estrada", help="pasta onde salvar")
    c = s.add_parser("conferir", help="mostra o que venceu e guarda a sua marca")
    c.add_argument("--marcar", metavar="ID=RESULTADO")
    c.add_argument("--prova", metavar="URL")
    c.add_argument("--todas", action="store_true", help="lista todas as paradas com a data de conferir")
    s.add_parser("placar", help="acerto por quem previu")
    n = a.parse_args(argv)
    try:
        hoje = dt.date.fromisoformat(n.hoje) if n.hoje else dt.date.today()
        dados, arq = carregar(), Path(n.marcas)
        if n.cmd == "minha":
            pessoa = {"nome": n.nome.strip(), "nasci": ano_valido(n.nasci, hoje), "trabalho": n.trabalho.strip(),
                      "mora": [ler_morador(t, hoje) for t in n.mora]}
            e = montar(dados, pessoa)
            pasta = Path(n.saida)
            pasta.mkdir(parents=True, exist_ok=True)
            (pasta / "estrada.md").write_text(gerar_md(e), encoding="utf-8")
            (pasta / "estrada.html").write_text(gerar_html(e), encoding="utf-8")
            print(f"Em {FIM}, {pessoa['nome'] or 'você'} faz {FIM - pessoa['nasci']} anos.")
            print(f"Abra no navegador: {pasta / 'estrada.html'}\nPara editar: {pasta / 'estrada.md'}")
            return 0
        marcas = ler_marcas(arq)
        if n.cmd == "conferir":
            if n.marcar:
                p, res = marcar(dados, marcas, n.marcar, n.prova, hoje)
                arq.write_text(json.dumps(marcas, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                print(f"Marcado: {p['titulo']} -> {ROTULO[res]}")
                return 0
            if n.todas:
                for p in sorted(com_data(dados), key=lambda q: q["conferir_em"]):
                    est = estado_de(p, marcas)
                    print(f"{data_br(p['conferir_em'])}  {p['id']:<20} {ROTULO.get(est, est):<14} {p['titulo']}")
                return 0
            falta, feitas = vencidas(dados, marcas, hoje)
            print(f"Hoje é {data_br(hoje.isoformat())}. Esperando a sua marca: {len(falta)}. Já marcadas: {len(feitas)}.")
            for p in falta:
                print(f"\n{p['id']} (venceu em {data_br(p['conferir_em'])})\n  {p['quem']}: {p['titulo']}\n  Sinal: {p['sinal']}\n  Marque: python3 estrada.py conferir --marcar {p['id']}=aconteceu --prova https://...")
            for p in feitas:
                print(f"  {ROTULO[estado_de(p, marcas)]}: {p['titulo']} ({p['quem']})")
            prox = sorted((p for p in com_data(dados) if dt.date.fromisoformat(p["conferir_em"]) >= hoje and estado_de(p, marcas) not in RESULTADOS), key=lambda q: q["conferir_em"])
            if prox:
                print(f"\nPróxima data: {data_br(prox[0]['conferir_em'])}, {prox[0]['titulo']}.")
            return 0
        linhas = placar(dados, marcas)
        print(f"{'Quem previu':<32} {'Acertou':>8} {'Vencidas':>9} {'Abertas':>8} {'Mudou':>6}")
        for q, l in sorted(linhas.items(), key=lambda i: (-i[1]["resolvidas"], i[0])):
            print(f"{q:<32} {l['acertou'] if l['resolvidas'] else '-':>8} {l['resolvidas']:>9} {l['abertas']:>8} {l['mudou']:>6}")
        print("\nFora da conta: planos, esperanças sem data e previsões dadas em faixa de chance.")
        return 0
    except Erro as erro:
        print(f"Erro: {erro}", file=sys.stderr)
        return 2
    except ValueError:
        print("Erro: use a data no formato AAAA-MM-DD.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
