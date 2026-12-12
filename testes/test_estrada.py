import datetime as dt
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
import estrada as E  # noqa: E402

HOJE = dt.date(2026, 12, 12)
D = E.carregar()


def rodar(*a):
    return subprocess.run([sys.executable, str(RAIZ / "estrada.py"), *a], capture_output=True, text=True)


class Dados(unittest.TestCase):
    def test_campos_de_cada_parada(self):
        ids = set()
        for p in D["paradas"]:
            for k in ("id", "de", "ate", "tipo", "titulo", "afirmacao", "cautela", "quem", "dito_em", "fonte", "sinal", "estado", "acao"):
                self.assertTrue(p.get(k), f"{p['id']}: falta {k}")
            self.assertIn("mudou_de_prazo", p)
            self.assertIn(p["tipo"], D["tipos"])
            self.assertTrue(p["fonte"].startswith("https://"))
            self.assertLessEqual(p["de"], p["ate"])
            self.assertNotIn(p["id"], ids)
            ids.add(p["id"])

    def test_milhao_e_plano_nunca_previsao(self):
        for p in D["paradas"]:
            if "US$ 1 milhão" in p["titulo"] + p["afirmacao"] or "US$ 44 mil" in p["afirmacao"]:
                self.assertEqual(p["tipo"], "PLANO")
                self.assertIn("Estados Unidos", p["afirmacao"])


class Minha(unittest.TestCase):
    def pessoa(self, **k):
        return {"nome": "Marina", "nasci": 1988, "trabalho": "contadora", "mora": [{"nome": "Davi", "nasci": 2015}], **k}

    def test_idade_em_cada_ano(self):
        e = E.montar(D, self.pessoa())
        self.assertEqual([a["ano"] for a in e["anos"]], list(range(2027, 2037)))
        self.assertEqual(e["anos"][0]["idade"], 39)
        self.assertEqual(e["anos"][-1]["idade"], 48)
        self.assertEqual(e["anos"][-1]["casa"][0]["idade"], 21)
        self.assertIn("Davi: maior de idade", e["anos"][6]["marcos"])

    def test_toda_parada_ate_2036_aparece_uma_vez(self):
        e = E.montar(D, self.pessoa())
        vistos = [p["id"] for a in e["anos"] for p in a["novas"]]
        self.assertEqual(sorted(vistos), sorted(p["id"] for p in D["paradas"] if 2027 <= p["de"] <= 2036))

    def test_trabalho(self):
        for texto, grupo in (("contadora", "escritorio"), ("Técnica de enfermagem", "cuidado"), ("pedreiro", "maos"), ("dona de loja", "atendimento"), ("escritor", "criacao"), ("professor de matemática", "cuidado"), ("astronauta", None), ("", None)):
            self.assertEqual(E.achar_trabalho(D, texto), grupo, texto)

    def test_arquivos_e_texto_escapado(self):
        with tempfile.TemporaryDirectory() as t:
            r = rodar("minha", "--nasci", "1988", "--nome", "<b>Ana</b>", "--mora", "Davi:2015", "--saida", t)
            self.assertEqual(r.returncode, 0, r.stderr)
            h = (Path(t) / "estrada.html").read_text(encoding="utf-8")
            self.assertNotIn("<b>Ana</b>", h)
            self.assertIn("48 anos", h)
            self.assertIn("[PLANO] US$ 1 milhão", (Path(t) / "estrada.md").read_text(encoding="utf-8"))

    def test_entrada_errada(self):
        for a in (["--nasci", "oitenta"], ["--nasci", "1700"], ["--nasci", "2990"], ["--nasci", "1988", "--mora", "Davi"]):
            r = rodar("minha", *a)
            self.assertEqual(r.returncode, 2)
            self.assertIn("Erro:", r.stderr)


class ConferirEPlacar(unittest.TestCase):
    def test_hoje_so_a_lua_venceu(self):
        falta, feitas = E.vencidas(D, {}, HOJE)
        self.assertEqual(falta, [])
        self.assertEqual([p["id"] for p in feitas], ["lua-2026"])

    def test_em_2028_pede_marca(self):
        falta, _ = E.vencidas(D, {}, dt.date(2028, 1, 1))
        self.assertIn("usina-crane", [p["id"] for p in falta])
        self.assertNotIn("suleyman-tarefas", [p["id"] for p in falta])

    def test_marca_exige_prova_e_prazo(self):
        with self.assertRaises(E.Erro):
            E.marcar(D, {}, "usina-crane=aconteceu", None, HOJE)
        with self.assertRaises(E.Erro):
            E.marcar(D, {}, "usina-crane=nao_aconteceu", "https://x.org/a", HOJE)
        with self.assertRaises(E.Erro):
            E.marcar(D, {}, "nada=aconteceu", "https://x.org/a", HOJE)

    def test_marca_muda_o_placar(self):
        with tempfile.TemporaryDirectory() as t:
            arq = str(Path(t) / "m.json")
            r = rodar("--hoje", "2028-01-01", "--marcas", arq, "conferir", "--marcar", "usina-crane=aconteceu", "--prova", "https://x.org/a")
            self.assertEqual(r.returncode, 0, r.stderr)
            l = E.placar(D, json.loads(Path(arq).read_text()))["Constellation"]
            self.assertEqual((l["acertou"], l["resolvidas"], l["abertas"]), (1, 1, 0))

    def test_plano_e_faixa_de_chance_fora_do_placar(self):
        t = E.placar(D, {})
        self.assertFalse([q for q in t if "Plan A" in q or "(" in q])
        self.assertEqual(t["AI Futures Project"]["abertas"], 1)
        self.assertEqual((t["NASA"]["acertou"], t["NASA"]["resolvidas"], t["NASA"]["abertas"]), (0, 1, 1))


class TestGuia(unittest.TestCase):
    def test_dados_do_guia_em_dia(self):
        """Os dados da página (PT/EN/ES) são os mesmos do estrada.json."""
        r = subprocess.run([sys.executable, str(RAIZ / "gerar_dados_guia.py"), "--conferir"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_tabela_do_guia_tem_todas_as_paradas(self):
        dados = json.loads((RAIZ / "estrada.json").read_text(encoding="utf-8"))
        pagina = (RAIZ / "guia" / "index.html").read_text(encoding="utf-8")
        for p in dados["paradas"]:
            self.assertIn("<td>%s</td>" % p["titulo"], pagina)


if __name__ == "__main__":
    unittest.main()
