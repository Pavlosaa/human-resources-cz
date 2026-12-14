"""Offline testy logiky esbirka.py nad syntetickými odpověďmi.

Skutečný tvar odpovědí sbr-cache zatím nebyl ověřen (síť v době vzniku
blokovaná). Tyto testy hlídají jen výběr znění, stránkování a seskupení
fragmentů podle ELI. Spuštění: python3 -m unittest discover -s tests
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import esbirka  # noqa: E402

ELI = "/eli/cz/sb/2006/262/2026-08-29/dokument/norma"


class TestZneni(unittest.TestCase):
    def test_vybere_nejnovejsi_ucinne_k_datu(self):
        meta = {"typZneni": "AKTUALNI", "zneni": [
            {"staleUrl": "/sb/2006/262/0000-00-00"},
            {"staleUrl": "/sb/2006/262/2025-06-01"},
            {"staleUrl": "/sb/2006/262/2026-08-29"},
            {"staleUrl": "/sb/2006/262/2027-01-01"},
        ]}
        z = esbirka.najdi_zneni(meta, "2006", "262", "2026-10-27")
        self.assertEqual(z["zneni_ucinne_od"], "2026-08-29")
        self.assertEqual(z["typ_zneni"], "AKTUALNI")
        self.assertEqual(z["odkaz"], "https://e-sbirka.gov.cz/sb/2006/262/2026-08-29")

    def test_bez_data_chyba(self):
        with self.assertRaises(esbirka.NeznamyFormat):
            esbirka.najdi_zneni({"x": 1}, "2006", "262", "2026-10-27")


class TestFragmenty(unittest.TestCase):
    STRANKY = {
        0: {"pocetStranek": 2, "seznam": [
            {"eli": ELI + "/cast_2/hlava_1/par_34", "xhtml": "<p>§ 34</p>"},
            {"eli": ELI + "/cast_2/hlava_1/par_34/odst_1", "xhtml": "<p>(1) Text 34/1</p>"},
            {"eli": ELI + "/cast_2/hlava_1/par_35", "xhtml": "<p>§ 35</p>", "citace": "§ 35 zákona č. 262/2006 Sb."},
        ]},
        1: {"pocetStranek": 2, "seznam": [
            {"eli": ELI + "/cast_2/hlava_1/par_35/odst_1", "xhtml": "<p>(1) Text&nbsp;35/1</p>"},
            {"xhtml": "<p>pokračování bez ELI</p>"},
            {"eli": ELI + "/cast_2/hlava_2", "xhtml": "<p>HLAVA II</p>"},
            {"eli": ELI + "/cast_2/hlava_2/par_35a", "xhtml": "<p>§ 35a</p>"},
        ]},
    }

    def setUp(self):
        self._puvodni = esbirka.stahni
        self.volano = []

        def falesne(url, **kw):
            self.volano.append(url)
            if url.endswith("/fragmenty?cisloStranky=" + url.rsplit("=", 1)[-1]) and "fragmenty" in url:
                n = int(url.rsplit("=", 1)[1])
                if n in self.STRANKY:
                    return self.STRANKY[n]
                return {"seznam": []}
            return {"staleUrl": "/sb/2006/262/2026-08-29"}

        esbirka.stahni = falesne

    def tearDown(self):
        esbirka.stahni = self._puvodni

    def test_strankovani_a_vyber(self):
        out = esbirka.paragrafy("262/2006", ["35", "52"], k_datu="2026-10-27")
        p35 = out["paragrafy"]["35"]
        self.assertIsNone(out["paragrafy"]["52"])
        self.assertEqual(p35["eli"], ELI + "/cast_2/hlava_1/par_35")
        self.assertEqual(p35["citace"], "§ 35 zákona č. 262/2006 Sb.")
        self.assertIn("(1) Text 35/1", p35["text"])
        self.assertIn("pokračování bez ELI", p35["text"])
        self.assertNotIn("HLAVA II", p35["text"])
        self.assertNotIn("§ 35a", p35["text"])
        self.assertFalse(any("cisloStranky=2" in u for u in self.volano))

    def test_kodovani_cesty(self):
        self.assertEqual(esbirka.kodovat_cestu("2006", "262", "2026-10-27"), "%2Fsb%2F2006%2F262%2F2026-10-27")


class TestParse(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(esbirka.parse_predpis("262/2006 Sb."), ("2006", "262"))


TEXT_KONSOLIDACE = """▼B
Článek 5
Zásady
1. Osobní údaje musí být:
▼M1
Článek 5a
Vložený článek
▼B
Článek 6
Zákonnost
PŘÍLOHA III
Vysoce rizikové systémy AI
4. Zaměstnávání
PŘÍLOHA IV
Technická dokumentace
"""


class TestEurlexCellar(unittest.TestCase):
    def test_vyber_clanku_konci_dalsim_clankem(self):
        usek = esbirka.vyber_cast(TEXT_KONSOLIDACE, "5")
        self.assertTrue(usek.startswith("Článek 5\nZásady"))
        self.assertNotIn("Vložený", usek)

    def test_vyber_clanku_s_pismenem(self):
        self.assertIn("Vložený", esbirka.vyber_cast(TEXT_KONSOLIDACE, "5a"))

    def test_vyber_prilohy(self):
        usek = esbirka.vyber_cast(TEXT_KONSOLIDACE, "příloha III")
        self.assertIn("4. Zaměstnávání", usek)
        self.assertNotIn("Technická", usek)

    def test_nenalezeno(self):
        self.assertIsNone(esbirka.vyber_cast(TEXT_KONSOLIDACE, "99"))

    def test_prazdny_eurlex_prepne_na_cellar_s_odkazem_na_eurlex(self):
        volani = []

        def falesne_stahni(url, **kw):
            volani.append(url)
            if "eur-lex" in url:
                return ""
            if "sparql" in url:
                return {"results": {"bindings": [
                    {"c": {"value": "02024R1689-20240712"}},
                    {"c": {"value": "02024R1689-20260727"}}]}}
            return "<html><body><p>Článek 6</p><p>Zákonnost</p><p>Článek 7</p></body></html>"

        puvodni = esbirka.stahni
        esbirka.stahni = falesne_stahni
        try:
            out = esbirka.eurlex_clanek("32024R1689", "6")
        finally:
            esbirka.stahni = puvodni
        self.assertEqual(out["celex_zneni"], "02024R1689-20260727")
        self.assertEqual(out["zneni_ke_dni"], "2026-07-27")
        self.assertIn("eur-lex.europa.eu", out["odkaz"])
        self.assertIn("Cellar", out["zdroj"])
        self.assertTrue(any("publications.europa.eu/resource/celex/02024R1689-20260727" in u for u in volani))


if __name__ == "__main__":
    unittest.main()
