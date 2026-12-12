#!/usr/bin/env python3
"""Gera os dados da estrada interativa do guia (PT/EN/ES) a partir do estrada.json e de traducoes/.

Uso: python3 gerar_dados_guia.py [--conferir]   (--conferir só diz se os arquivos estão em dia; sai 1 se não)
"""
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TEXTOS = ("titulo", "afirmacao", "cautela", "quem", "sinal", "acao")


def traduziveis(dados):
    """O que muda de idioma: {id: {campo: texto}}. É este dicionário que se traduz."""
    t = {}
    for p in dados["paradas"]:
        t[p["id"]] = {k: p[k] for k in TEXTOS}
        if p["mudou_de_prazo"]:
            t[p["id"]]["antes"] = p["mudou_de_prazo"]["antes"]
            t[p["id"]]["agora"] = p["mudou_de_prazo"]["agora"]
    return t


def montar(dados, lang):
    textos = traduziveis(dados)
    if lang != "pt":
        trad = json.loads((AQUI / "traducoes" / f"{lang}.json").read_text(encoding="utf-8"))
        if {k: set(v) for k, v in trad.items()} != {k: set(v) for k, v in textos.items()}:
            raise SystemExit(f"traducoes/{lang}.json não tem os mesmos campos do estrada.json")
        textos = trad
    paradas = []
    for p in dados["paradas"]:
        q = {k: p[k] for k in ("id", "de", "ate", "tipo", "dito_em", "fonte")}
        q["ano"] = p.get("centro", p["de"])
        q.update(textos[p["id"]])
        if p["mudou_de_prazo"]:
            q["fonte_antes"] = p["mudou_de_prazo"]["fonte"]
        paradas.append(q)
    return "/* Gerado por gerar_dados_guia.py a partir de estrada.json. Não editar à mão. */\nwindow.ESTRADA=" + json.dumps(paradas, ensure_ascii=False, separators=(",", ":")) + ";\n"


def main():
    dados = json.loads((AQUI / "estrada.json").read_text(encoding="utf-8"))
    ok = True
    for lang in ("pt", "en", "es"):
        arq = AQUI / "guia" / "assets" / f"estrada-dados-{lang}.js"
        novo = montar(dados, lang)
        if "--conferir" in sys.argv:
            igual = arq.exists() and arq.read_text(encoding="utf-8") == novo
            print(f"{arq.name}: {'em dia' if igual else 'DESATUALIZADO'}")
            ok = ok and igual
        else:
            arq.write_text(novo, encoding="utf-8")
            print(f"gravado {arq.name}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
