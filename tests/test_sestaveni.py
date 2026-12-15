"""Testy sestavení balíčku: validace konfigurace a oddělení firem.

Spuštění: python3 -m unittest discover -s tests
"""
import copy
import json
import re
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PLUGIN / "sestaveni"))
import sestav  # noqa: E402

NASAZENI = PLUGIN / "nasazeni"
SABLONA = json.loads((PLUGIN / "reference" / "firmy" / "firma.json").read_text(encoding="utf-8"))
REJSTRIK = json.loads((PLUGIN / "reference" / "firmy.json").read_text(encoding="utf-8"))


def nacti(slozka):
    return json.loads((NASAZENI / slozka / "skupina.json").read_text(encoding="utf-8"))


def firemni_konfigurace(koren: Path, nazev="alfa") -> Path:
    """Konfigurace firmy s vlastním autorem, NOTICE a manuálem (jako má nasazení konkrétní firmy)."""
    slozka = koren / nazev
    slozka.mkdir(parents=True)
    d = nacti("priklad-skupina")
    d["skupina"], d["autor"] = "Alfa Holding", "Alfa Holding a.s."
    (slozka / "skupina.json").write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    (slozka / "NOTICE").write_text("Copyright 2026 Alfa Holding a.s.\nOdvozeno od Anthropic human-resources.\n",
                                   encoding="utf-8")
    (slozka / "MANUAL.md").write_text("# Manuál pro Alfa Holding\n", encoding="utf-8")
    return slozka


def skupina(*firmy, spolecne=None, nazev="Testovací skupina"):
    return {"skupina": nazev, "spolecne": spolecne or {}, "firmy": list(firmy)}


def stara_firma(nazev):
    """Starší firma.json (do 0.7.x): úplný objekt bez položek z 0.8.0."""
    d = {k: copy.deepcopy(v) for k, v in SABLONA.items() if k not in sestav.NOVE_KLICE}
    d["firma"] = nazev
    return d


class TestValidace(unittest.TestCase):
    def test_sablona_je_neutralni_a_platna(self):
        self.assertIsNone(SABLONA["firma"])
        self.assertIsNone(SABLONA["hrOddeleni"])
        self.assertEqual(sestav.over_konfiguraci(SABLONA), [])

    def test_neutralni_rejstrik_odpovida_sablone(self):
        self.assertEqual(len(REJSTRIK["firmy"]), 1)
        self.assertEqual(REJSTRIK["firmy"][0]["id"], SABLONA["id"])
        self.assertIsNone(REJSTRIK["firmy"][0]["firma"])
        self.assertEqual(sorted(REJSTRIK["firmy"][0]), ["aliasy", "firma", "ico", "id"])

    def test_konfigurace_v_repozitari_jsou_platne(self):
        slozky = sorted(NASAZENI.glob("*/skupina.json"))
        self.assertGreaterEqual(len(slozky), 3)
        self.assertEqual(sorted(NASAZENI.glob("*/firma.json")), [])
        for f in slozky:
            with self.subTest(f.parent.name):
                self.assertEqual(sestav.over_skupinu(json.loads(f.read_text(encoding="utf-8"))), [])

    def test_priklad_s_hr(self):
        d = nacti("priklad-s-hr")
        self.assertEqual(len(d["firmy"]), 1)
        self.assertIs(d["firmy"][0]["hrOddeleni"], True)
        self.assertTrue(d["firmy"][0]["kontakty"]["hr"])

    def test_priklad_bez_hr(self):
        d = nacti("priklad-bez-hr")
        self.assertEqual(len(d["firmy"]), 1)
        firma = d["firmy"][0]
        self.assertIs(firma["hrOddeleni"], False)
        self.assertIsNone(firma["kontakty"]["hr"])
        self.assertTrue(firma["kontakty"]["vedeni"])
        self.assertTrue(firma["kontakty"]["pravnik"])

    def test_neznama_polozka(self):
        d = copy.deepcopy(SABLONA)
        d["hrOdeleni"] = True
        self.assertTrue(any("hrOdeleni: neznámá" in c for c in sestav.over_konfiguraci(d)))
        chyby = sestav.over_skupinu(skupina({"id": "a", "firma": "A", "hrOdeleni": True}))
        self.assertTrue(any("firmy[0].hrOdeleni: neznámá" in c for c in chyby))

    def test_chybejici_polozka_v_uplne_sablone(self):
        d = copy.deepcopy(SABLONA)
        del d["kontakty"]["pravnik"]
        self.assertTrue(any("kontakty.pravnik: chybí" in c for c in sestav.over_konfiguraci(d)))

    def test_firma_ve_skupine_smi_byt_neuplna(self):
        self.assertEqual(sestav.over_skupinu(skupina({"id": "a", "firma": "Alfa"})), [])

    def test_spatny_typ(self):
        d = copy.deepcopy(SABLONA)
        d["hrOddeleni"] = "ne"
        d["pocetZamestnancu"] = True
        chyby = sestav.over_konfiguraci(d)
        self.assertTrue(any(c.startswith("hrOddeleni:") for c in chyby))
        self.assertTrue(any(c.startswith("pocetZamestnancu:") for c in chyby))
        chyby = sestav.over_skupinu(skupina({"id": "a", "firma": "A", "homeOffice": {"povoleno": "ano"}}))
        self.assertTrue(any(c.startswith("firmy[0].homeOffice.povoleno:") for c in chyby))

    def test_polozky_jen_pro_firmu_nejsou_ve_spolecnem(self):
        for klic, hodnota in (("ico", "12345678"), ("smernice", {}), ("pocetZamestnancu", 10), ("firma", "X")):
            with self.subTest(klic):
                chyby = sestav.over_skupinu(skupina({"id": "a", "firma": "A"}, spolecne={klic: hodnota}))
                self.assertTrue(any(f"spolecne.{klic}: smí být jen u firmy" in c for c in chyby), chyby)

    def test_id_nazev_ico_a_aliasy(self):
        pripady = {
            "id povinné": skupina({"firma": "A"}),
            "id s diakritikou": skupina({"id": "výroba", "firma": "A"}),
            "stejné id": skupina({"id": "a", "firma": "A"}, {"id": "a", "firma": "B"}),
            "bez názvu": skupina({"id": "a", "firma": ""}),
            "IČO 7 číslic": skupina({"id": "a", "firma": "A", "ico": "1234567"}),
            "alias jiné firmy": skupina({"id": "a", "firma": "Alfa", "aliasy": ["AB"]},
                                        {"id": "b", "firma": "Beta", "aliasy": ["ab"]}),
            "alias = název jiné firmy": skupina({"id": "a", "firma": "Alfa"},
                                                {"id": "b", "firma": "Beta", "aliasy": ["alfa"]}),
            "prázdné firmy": skupina(),
        }
        for popis, data in pripady.items():
            with self.subTest(popis):
                self.assertNotEqual(sestav.over_skupinu(data), [])
        self.assertEqual(sestav.over_skupinu(skupina({"id": "a", "firma": "Alfa", "ico": "12345678",
                                                      "aliasy": ["Alfa", "AL"]})), [])

    def test_upozorneni_na_chybejici_hodnoty(self):
        self.assertTrue(any("hrOddeleni" in u for u in sestav.upozorneni(SABLONA)))
        d = copy.deepcopy(SABLONA)
        d["hrOddeleni"] = True
        self.assertTrue(any("kontakty.hr" in u for u in sestav.upozorneni(d)))

    def test_skloneni_jmena(self):
        v = sestav.vzor_jmena("Alfaholding")
        for tvar in ("Alfaholding", "v Alfaholdingu", "Alfaholdingem", "alfaholding"):
            self.assertTrue(v.search(tvar), tvar)


class TestSlucovani(unittest.TestCase):
    def test_firma_prepise_spolecne_po_polozkach(self):
        d = nacti("priklad-skupina")
        firmy = {f["id"]: f for f in sestav.rozres(d)}
        vyroba, sluzby = firmy["vyroba"], firmy["sluzby"]
        self.assertEqual(vyroba["stravovani"], "stravenkový paušál")
        self.assertEqual(sluzby["stravovani"], "závodní jídelna")
        self.assertEqual(vyroba["homeOffice"]["dnuTydne"], 2)
        self.assertEqual(sluzby["homeOffice"]["dnuTydne"], 3)
        self.assertIs(sluzby["homeOffice"]["povoleno"], True)
        self.assertEqual(sluzby["kontakty"]["mzdovaUcetni"], "externí účetní kancelář")
        self.assertEqual(sluzby["kontakty"]["hr"], vyroba["kontakty"]["hr"])
        self.assertEqual(vyroba["skupina"], "Vzorová skupina")
        self.assertIs(vyroba["jednotneOdmenovani"], True)
        self.assertNotEqual(vyroba["smernice"], sluzby["smernice"])

    def test_vysledek_ma_tvar_sablony_a_je_platny(self):
        for slozka in ("priklad-s-hr", "priklad-bez-hr", "priklad-skupina"):
            for firma in sestav.rozres(nacti(slozka)):
                with self.subTest(f"{slozka}/{firma['id']}"):
                    self.assertEqual(list(firma), list(SABLONA))
                    self.assertEqual(sestav.over_konfiguraci(firma), [])

    def test_false_a_nula_se_nededi(self):
        d = skupina({"id": "a", "firma": "A", "penzijniPrispevekKc": 0, "hrOddeleni": False},
                    spolecne={"penzijniPrispevekKc": 1000, "hrOddeleni": True})
        firma = sestav.rozres(d)[0]
        self.assertEqual(firma["penzijniPrispevekKc"], 0)
        self.assertIs(firma["hrOddeleni"], False)

    def test_prevod_stare_konfigurace(self):
        data = sestav.prevod_stare(stara_firma("Gama"), "gama-cz")
        self.assertEqual(sestav.over_skupinu(data), [])
        firma = sestav.rozres(data)[0]
        self.assertEqual((firma["id"], firma["firma"], firma["skupina"]), ("gama-cz", "Gama", None))

    def test_rejstrik_obsahuje_jen_identifikaci(self):
        r = sestav.rejstrik(nacti("priklad-skupina"))
        self.assertEqual([f["id"] for f in r["firmy"]], ["vyroba", "sluzby"])
        for f in r["firmy"]:
            self.assertEqual(sorted(f), ["aliasy", "firma", "ico", "id"])


class TestSestaveni(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def obsah(self, balicek):
        with zipfile.ZipFile(balicek) as z:
            return {n: z.read(n) for n in z.namelist()}

    def test_obecny_balicek_bez_firemnich_dat(self):
        soubory = self.obsah(sestav.sestav(None, self.tmp))
        self.assertNotIn("reference/firma.json", soubory)
        firma = json.loads(soubory["reference/firmy/firma.json"])
        self.assertIsNone(firma["firma"])
        self.assertIsNone(firma["hrOddeleni"])
        self.assertEqual(json.loads(soubory["reference/firmy.json"]), REJSTRIK)
        for jmeno, data in soubory.items():
            if jmeno in sestav.POVOLENA_JMENA_V:
                continue
            text = data.decode("utf-8", errors="ignore").lower()
            for jmena in sestav.zname_firmy().values():
                for nazev in jmena:
                    self.assertNotIn(nazev.lower()[:-2], text, f"{jmeno} obsahuje {nazev}")

    def test_balicek_bez_vyvojovych_souboru(self):
        jmena = self.obsah(sestav.sestav(None, self.tmp)).keys()
        self.assertFalse(any(j.startswith(("tests/", "sestaveni/", "nasazeni/", "dist/", ".git/", ".github/"))
                             or "__pycache__" in j or j in (".gitignore", ".claude-plugin/marketplace.json")
                             for j in jmena))
        for nutne in ("skills/zahajeni-naboru/SKILL.md", "reference/cz-hr-pravidla.md",
                      "reference/firmy.json", "reference/firmy/firma.json",
                      "scripts/esbirka.py", "hooks/hooks.json", "hooks/hr-hlidac.sh",
                      "LICENSE", "NOTICE", "MANUAL.md"):
            self.assertIn(nutne, jmena)
        self.assertEqual(len([j for j in jmena if j.endswith("/SKILL.md")]), 12)

    def test_balicek_firmy_s_vlastnim_manualem(self):
        konfigurace = firemni_konfigurace(self.tmp / "konfigurace")
        soubory = self.obsah(sestav.sestav(konfigurace, self.tmp))
        rejstrik = json.loads(soubory["reference/firmy.json"])
        self.assertEqual([f["id"] for f in rejstrik["firmy"]], ["vyroba", "sluzby"])
        self.assertEqual(soubory["MANUAL.md"], (konfigurace / "MANUAL.md").read_bytes())
        self.assertEqual(soubory["NOTICE"], (konfigurace / "NOTICE").read_bytes())

    def test_balicek_skupiny_ma_soubor_pro_kazdou_firmu(self):
        soubory = self.obsah(sestav.sestav(NASAZENI / "priklad-skupina", self.tmp))
        self.assertNotIn("reference/firmy/firma.json", soubory)
        sluzby = json.loads(soubory["reference/firmy/sluzby.json"])
        self.assertEqual(sluzby["firma"], "Vzorové služby a.s.")
        self.assertEqual(soubory["MANUAL.md"], (PLUGIN / "MANUAL.md").read_bytes())
        for jmeno, data in soubory.items():
            if jmeno not in sestav.POVOLENA_JMENA_V:
                self.assertNotIn("Vzorová firma".encode(), data, jmeno)

    def test_balicek_firmy_s_hr_neobsahuje_jinou_firmu(self):
        soubory = self.obsah(sestav.sestav(NASAZENI / "priklad-s-hr", self.tmp))
        self.assertIs(json.loads(soubory["reference/firmy/vzorova-firma.json"])["hrOddeleni"], True)
        for jmeno, data in soubory.items():
            if jmeno not in sestav.POVOLENA_JMENA_V:
                self.assertNotIn("Vzorová výroba".encode(), data, jmeno)

    def test_balicek_firmy_bez_hr_neobsahuje_jinou_firmu(self):
        soubory = self.obsah(sestav.sestav(NASAZENI / "priklad-bez-hr", self.tmp))
        self.assertIs(json.loads(soubory["reference/firmy/vzorova-dilna.json"])["hrOddeleni"], False)
        for jmeno, data in soubory.items():
            if jmeno not in sestav.POVOLENA_JMENA_V:
                self.assertNotIn("Vzorová firma".encode(), data, jmeno)
                self.assertNotIn("Vzorová výroba".encode(), data, jmeno)

    def test_stara_konfigurace_se_prevede(self):
        slozka = self.tmp / "gama"
        slozka.mkdir()
        (slozka / "firma.json").write_text(json.dumps(stara_firma("Gama")), encoding="utf-8")
        soubory = self.obsah(sestav.sestav(slozka, self.tmp / "out"))
        self.assertEqual(json.loads(soubory["reference/firmy/gama.json"])["firma"], "Gama")
        self.assertEqual(json.loads(soubory["reference/firmy.json"])["firmy"][0]["id"], "gama")

    def test_cizi_firma_v_balicku_zastavi_sestaveni(self):
        nasazeni = self.tmp / "nasazeni"
        for slozka, nazev in (("a", "Alfa Holding"), ("b", "Beta Servis")):
            (nasazeni / slozka).mkdir(parents=True)
            (nasazeni / slozka / "skupina.json").write_text(
                json.dumps(skupina({"id": slozka, "firma": nazev}, nazev=None)), encoding="utf-8")
        # manuál firmy A omylem jmenuje firmu B
        (nasazeni / "a" / "MANUAL.md").write_text("Manuál pro Beta Servis", encoding="utf-8")
        with self.assertRaises(sestav.ChybaKonfigurace):
            sestav.sestav(nasazeni / "a", self.tmp / "out", nasazeni)

    def test_firmy_vlastni_skupiny_v_balicku_smeji_byt(self):
        nasazeni = self.tmp / "nasazeni"
        (nasazeni / "s").mkdir(parents=True)
        (nasazeni / "s" / "skupina.json").write_text(json.dumps(skupina(
            {"id": "a", "firma": "Alfa Holding"}, {"id": "b", "firma": "Beta Servis"}, nazev="Skupina AB")),
            encoding="utf-8")
        (nasazeni / "s" / "MANUAL.md").write_text("Manuál pro Alfa Holding a Beta Servis", encoding="utf-8")
        (nasazeni / "x").mkdir()
        (nasazeni / "x" / "skupina.json").write_text(
            json.dumps(skupina({"id": "x", "firma": "Xeno Trade"}, nazev=None)), encoding="utf-8")
        self.assertTrue(sestav.sestav(nasazeni / "s", self.tmp / "out", nasazeni).is_file())
        (nasazeni / "s" / "MANUAL.md").write_text("Manuál, viz také Xeno Trade", encoding="utf-8")
        with self.assertRaises(sestav.ChybaKonfigurace):
            sestav.sestav(nasazeni / "s", self.tmp / "out", nasazeni)

    def test_firemni_balicek_vyzaduje_nazev(self):
        slozka = self.tmp / "bez-nazvu"
        slozka.mkdir()
        (slozka / "firma.json").write_text(json.dumps(stara_firma(None)), encoding="utf-8")
        with self.assertRaises(sestav.ChybaKonfigurace):
            sestav.sestav(slozka, self.tmp / "out")
        (slozka / "firma.json").unlink()
        (slozka / "skupina.json").write_text(json.dumps(skupina({"id": "a", "firma": None})), encoding="utf-8")
        with self.assertRaises(sestav.ChybaKonfigurace):
            sestav.sestav(slozka, self.tmp / "out")

    def test_neplatna_konfigurace_zastavi_sestaveni(self):
        slozka = self.tmp / "spatna"
        slozka.mkdir()
        d = stara_firma("Gama")
        d["neco"] = 1
        (slozka / "firma.json").write_text(json.dumps(d), encoding="utf-8")
        with self.assertRaises(sestav.ChybaKonfigurace):
            sestav.sestav(slozka, self.tmp / "out")

    def test_obe_konfigurace_naraz_jsou_chyba(self):
        slozka = self.tmp / "obe"
        slozka.mkdir()
        (slozka / "firma.json").write_text(json.dumps(stara_firma("Gama")), encoding="utf-8")
        (slozka / "skupina.json").write_text(json.dumps(skupina({"id": "g", "firma": "Gama"})), encoding="utf-8")
        with self.assertRaises(sestav.ChybaKonfigurace):
            sestav.nacti_konfiguraci(slozka)

    def test_jen_over_vypise_firmy(self):
        import contextlib
        import io
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            kod = sestav.main(["--konfigurace", str(NASAZENI / "priklad-skupina"), "--jen-over"])
        self.assertEqual(kod, 0)
        vystup = out.getvalue()
        self.assertIn("Vzorové služby a.s.", vystup)
        self.assertTrue(vystup.rstrip().endswith("konfigurace je v pořádku"))


STARE_NAZVY = ["comp-analysis", "draft-offer", "interview-prep", "onboarding", "org-planning",
               "people-report", "performance-review", "policy-lookup", "recruiting-pipeline"]


class TestAutor(unittest.TestCase):
    """Autor v plugin.json: obecná verze má autora pluginu, konfigurace ho smí přepsat položkou autor."""

    def _autor(self, konfigurace):
        with tempfile.TemporaryDirectory() as tmp:
            balicek = sestav.sestav(konfigurace, Path(tmp))
            with zipfile.ZipFile(balicek) as z:
                return json.loads(z.read(".claude-plugin/plugin.json"))["author"]["name"]

    def test_obecny_balicek_ma_autora_pluginu(self):
        zdroj = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(zdroj["author"]["name"], "Pavel Vysloužil")
        self.assertEqual(self._autor(None), "Pavel Vysloužil")

    def test_konfigurace_prepise_autora(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(self._autor(firemni_konfigurace(Path(tmp))), "Alfa Holding a.s.")

    def test_bez_polozky_autor_zustane_autor_pluginu(self):
        self.assertEqual(self._autor(NASAZENI / "priklad-skupina"), "Pavel Vysloužil")

    def test_notice_obecny_a_firemni(self):
        with tempfile.TemporaryDirectory() as tmp:
            with zipfile.ZipFile(sestav.sestav(None, Path(tmp))) as z:
                obecny = z.read("NOTICE").decode("utf-8")
            with zipfile.ZipFile(sestav.sestav(firemni_konfigurace(Path(tmp) / "k"), Path(tmp))) as z:
                firemni = z.read("NOTICE").decode("utf-8")
        self.assertIn("Copyright (c) 2026 Pavel Vysloužil", obecny)
        self.assertIn("Anthropic", obecny)
        self.assertIn("Alfa Holding", firemni)
        self.assertIn("Anthropic", firemni)

    def test_autor_musi_byt_text(self):
        d = json.loads((NASAZENI / "priklad-skupina" / "skupina.json").read_text(encoding="utf-8"))
        d["autor"] = 5
        self.assertTrue(any(c.startswith("autor:") for c in sestav.over_skupinu(d)))


class TestKonzistence(unittest.TestCase):
    """Hlídá, aby se názvy skillů, manuály, verze a odkazy na firemní údaje nerozjely."""

    def test_nazev_skillu_odpovida_slozce(self):
        # claude plugin validate ani validate-skills.sh tohle nekontrolují.
        for skill in sorted((PLUGIN / "skills").glob("*/SKILL.md")):
            with self.subTest(skill.parent.name):
                hlava = skill.read_text(encoding="utf-8").split("---")[1]
                jmeno = re.search(r"^name:\s*(\S+)\s*$", hlava, re.M)
                self.assertIsNotNone(jmeno)
                self.assertEqual(jmeno.group(1), skill.parent.name)

    def test_zadny_stary_nazev_skillu(self):
        # Staré anglické názvy smí zůstat jen v NOTICE, v changelogu README,
        # v převodní tabulce MANUAL, ve výčtu lomítkových příkazů hlídače a v testech.
        vzor = re.compile(r"(?<![\w/.:-])/?(" + "|".join(map(re.escape, STARE_NAZVY)) + r")(?![\w-])")
        povolene = {"NOTICE", "tests", ".git", "dist", ".github"}
        nalezy = []
        for koren in (PLUGIN,):
            for soubor in koren.rglob("*"):
                if not soubor.is_file() or soubor.suffix not in {".md", ".json", ".sh", ".py", ""}:
                    continue
                rel = soubor.relative_to(koren)
                if rel.parts[0] in povolene or soubor.name == "NOTICE" or "__pycache__" in rel.parts:
                    continue
                text = soubor.read_text(encoding="utf-8", errors="replace")
                if soubor.name == "CHANGELOG.md" and koren == PLUGIN:
                    continue  # historie verzí jmenuje i staré názvy skillů
                v_prevodni_tabulce = False
                for cislo, radek in enumerate(text.splitlines(), 1):
                    if radek.startswith("#"):
                        v_prevodni_tabulce = radek.strip() == "### Názvy skillů do verze 0.6.x"
                    if v_prevodni_tabulce:
                        continue
                    if soubor.name == "hr-hlidac.sh" and radek.startswith("HR_SKILLY="):
                        continue
                    if "firemní onboarding checklist" in radek:
                        continue
                    if vzor.search(radek):
                        nalezy.append(f"{rel}:{cislo}: {radek.strip()[:80]}")
        self.assertEqual(nalezy, [])

    def test_skilly_ctou_soubory_firem(self):
        # Od 0.8.0 jsou firemní údaje v reference/firmy.json a reference/firmy/<id>.json.
        for soubor in [*sorted((PLUGIN / "skills").glob("*/SKILL.md")), PLUGIN / "reference" / "cz-hr-pravidla.md",
                       PLUGIN / "hooks" / "hr-hlidac.sh"]:
            with self.subTest(str(soubor.relative_to(PLUGIN))):
                text = soubor.read_text(encoding="utf-8")
                self.assertNotIn("reference/firma.json", text)
                self.assertNotRegex(text, r"z `?firma\.json`?|ve `?firma\.json`?")
        pravidla = (PLUGIN / "reference" / "cz-hr-pravidla.md").read_text(encoding="utf-8")
        self.assertIn("Zaměstnavatel případu", pravidla)
        self.assertIn("firmy/<id>.json", pravidla)

    def test_tvrzeni_v_pravidlech_a_skillech_existuji(self):
        registr = json.loads((PLUGIN / "reference" / "predpisy.json").read_text(encoding="utf-8"))
        idcka = {t["id"] for p in registr["predpisy"] for t in p.get("tvrzeni", [])}
        for nove in ("zp-7-zamestnavatel", "zp-43a-pridel", "zp-305-vnitrni", "sm-9-zpravy", "sm-19-jediny-zdroj"):
            self.assertIn(nove, idcka)
        for soubor in [*sorted((PLUGIN / "skills").glob("*/SKILL.md")), PLUGIN / "reference" / "cz-hr-pravidla.md"]:
            for odkaz in re.findall(r"`((?:zp|sm)-[0-9a-z-]+)`", soubor.read_text(encoding="utf-8")):
                with self.subTest(f"{soubor.parent.name}: {odkaz}"):
                    self.assertIn(odkaz, idcka)

    def test_manualy_maji_verzi_pluginu(self):
        verze = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
        for manual in [PLUGIN / "MANUAL.md", *sorted(NASAZENI.glob("*/MANUAL.md"))]:
            with self.subTest(str(manual.relative_to(PLUGIN.parent))):
                self.assertIn(f"Verze pluginu {verze},", manual.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
