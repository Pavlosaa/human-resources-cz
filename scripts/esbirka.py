#!/usr/bin/env python3
"""Načítání právních předpisů ČR z e-Sbírky (a předpisů EU z EUR-Lex).

Jediný povolený zdroj českých předpisů pro plugin human-resources-cz je
e-Sbírka (https://e-sbirka.gov.cz/), pro předpisy EU jen EUR-Lex.
EUR-Lex vrací automatizovaným klientům prázdnou odpověď 202 (ochrana AWS WAF),
kterou neobcházíme. Skript pak čte stejný dokument (stejný CELEX) z Cellaru
Úřadu pro publikace (publications.europa.eu), odkud texty EUR-Lex pocházejí.
Cellar jako rovnocenný zdroj schválil Pavel 10. 12. 2026. Odkaz ve výstupu
vede vždy na EUR-Lex.
Skript používá jen standardní knihovnu Pythonu 3.9+.

Příkazy:
  aktualni   262/2006                 aktuální znění a datum účinnosti
  paragrafy  262/2006 35 52 316       text paragrafů v aktuálním znění (JSON)
  snimek     [--predpisy F] [--out F] vytvoří/obnoví pravni-snimek.json
  zkontroluj [--snimek F]             změnilo se znění proti snímku?
  eurlex     32016R0679 22            text článku předpisu EU z EUR-Lex (záložně z Cellaru)
  eurlex     32024R1689 "příloha III"  text přílohy
  snimek --jen-eu                     obnoví ve snímku jen předpisy EU

Návratové kódy: 0 = OK, 1 = znění se změnilo / paragraf nenalezen,
2 = zdroj nedostupný, 3 = neočekávaný formát odpovědi.

Rozhraní sbr-cache je neoficiální (portál ho používá interně) a může se
změnit. Struktura jeho JSON odpovědí se proto čte obranně; při chybě
formátu skript skončí kódem 3 a s --ladit vypíše surovou odpověď.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import html.parser
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ESBIRKA = "https://e-sbirka.gov.cz"
SBR_CACHE = ESBIRKA + "/sbr-cache/dokumenty-sbirky/"
EURLEX_HTML = "https://eur-lex.europa.eu/legal-content/CS/TXT/HTML/?uri=CELEX:{celex}"
EURLEX_ODKAZ = "https://eur-lex.europa.eu/legal-content/CS/TXT/?uri=CELEX:{celex}"
CELLAR_CELEX = "https://publications.europa.eu/resource/celex/{celex}"
CELLAR_SPARQL = "https://publications.europa.eu/webapi/rdf/sparql"
UA = "human-resources-cz/0.4 (HR plugin pro ceske firmy)"
PLUGIN_ROOT = Path(__file__).resolve().parent.parent
MAX_STRANEK = 400

ZNENI_RE = re.compile(r"/sb/(\d{4})/(\d+[a-z]?)/(\d{4}-\d{2}-\d{2})")
PAR_RE = re.compile(r"(?:^|/)par_(\d+[a-z]?)(?=/|$)")
TEXT_KLICE = ("xhtml", "html", "textHtml", "obsahHtml", "text", "obsah", "textFragmentu")


class ZdrojNedostupny(Exception):
    pass


class NeznamyFormat(Exception):
    pass


# --------------------------------------------------------------------- HTTP

def stahni(url: str, *, json_odpoved: bool = True, pokusy: int = 3, timeout: int = 30, hlavicky: dict | None = None):
    posledni = None
    for i in range(pokusy):
        try:
            h = {"User-Agent": UA, "Accept": "application/json, text/html"}
            h.update(hlavicky or {})
            req = urllib.request.Request(url, headers=h)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read().decode("utf-8", errors="replace")
            return json.loads(data) if json_odpoved else data
        except urllib.error.HTTPError as e:
            if e.code == 404:
                raise ZdrojNedostupny(f"{url} → 404 (nenalezeno)") from e
            posledni = e
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
            posledni = e
        except json.JSONDecodeError as e:
            raise NeznamyFormat(f"{url} nevrátil JSON: {e}") from e
        time.sleep(2 ** i)
    raise ZdrojNedostupny(f"{url} → {posledni}")


def kodovat_cestu(rok: str, cislo: str, datum: str) -> str:
    return urllib.parse.quote(f"/sb/{rok}/{cislo}/{datum}", safe="")


def parse_predpis(s: str) -> tuple[str, str]:
    """'262/2006' nebo '262/2006 Sb.' → ('2006', '262')."""
    m = re.match(r"\s*(\d+[a-z]?)\s*/\s*(\d{4})", s)
    if not m:
        raise SystemExit(f"Neplatné označení předpisu: {s!r} (čekám např. 262/2006)")
    return m.group(2), m.group(1)


# ----------------------------------------------------------- pomocné průchody

def _prochazej(obj, cesta=()):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield cesta + (k,), k, v
            yield from _prochazej(v, cesta + (k,))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from _prochazej(v, cesta + (i,))


class _BezTagu(html.parser.HTMLParser):
    BLOK = {"p", "div", "br", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.casti: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag in self.BLOK:
            self.casti.append("\n")

    def handle_data(self, data):
        self.casti.append(data)


def bez_html(s: str) -> str:
    if "<" not in s:
        return html.unescape(s).strip()
    p = _BezTagu()
    p.feed(s)
    text = "".join(p.casti)
    text = re.sub(r"[ \t\xa0]+", " ", text)
    return re.sub(r"\n\s*\n+", "\n", text).strip()


# --------------------------------------------------------------- metadata

def najdi_zneni(meta, rok: str, cislo: str, k_datu: str) -> dict:
    """Z metadat vybere aktuální znění: nejpozdější datum účinnosti ≤ k_datu."""
    kandidati, z_klicu = set(), set()
    for _, k, v in _prochazej(meta):
        if isinstance(v, str):
            for m in ZNENI_RE.finditer(v):
                if m.group(1) == rok and m.group(2) == cislo and m.group(3) != "0000-00-00":
                    kandidati.add(m.group(3))
        if isinstance(k, str) and "ucinnost" in k.lower() and isinstance(v, str):
            m = re.match(r"(\d{4}-\d{2}-\d{2})", v)
            if m and ("od" in k.lower() or k.lower().endswith("ucinnosti")):
                z_klicu.add(m.group(1))
    # Odkaz na znění (/sb/RRRR/Č/datum) je spolehlivější než volná data účinnosti.
    kandidati = kandidati or z_klicu
    platne = sorted(d for d in kandidati if d <= k_datu)
    if not platne:
        raise NeznamyFormat("V metadatech jsem nenašel datum účinnosti znění.")
    typ = None
    for _, k, v in _prochazej(meta):
        if k == "typZneni" and isinstance(v, str):
            typ = v
            break
    datum = platne[-1]
    return {
        "predpis": f"{cislo}/{rok} Sb.",
        "zneni_ucinne_od": datum,
        "typ_zneni": typ,
        "odkaz": f"{ESBIRKA}/sb/{rok}/{cislo}/{datum}",
        "zdroj_metadat": SBR_CACHE + kodovat_cestu(rok, cislo, k_datu),
    }


def aktualni_zneni(predpis: str, k_datu: str | None = None, ladit: bool = False) -> dict:
    rok, cislo = parse_predpis(predpis)
    k_datu = k_datu or dt.date.today().isoformat()
    url = SBR_CACHE + kodovat_cestu(rok, cislo, k_datu)
    meta = stahni(url)
    if ladit:
        print(json.dumps(meta, ensure_ascii=False, indent=1)[:4000], file=sys.stderr)
    return najdi_zneni(meta, rok, cislo, k_datu)


# -------------------------------------------------------------- fragmenty

def fragmenty_ze_stranky(stranka) -> list[dict]:
    """Najde v odpovědi seznam fragmentů (dictů s ELI nebo textem)."""
    nejlepsi: list = []
    for _, _, v in _prochazej({"_": stranka}):
        if isinstance(v, list) and v and all(isinstance(x, dict) for x in v):
            skore = sum(1 for x in v if any(isinstance(x.get(k), str) for k in TEXT_KLICE) or _eli(x))
            if skore > len(nejlepsi):
                nejlepsi = v
    return nejlepsi


def _eli(frag: dict) -> str | None:
    for k, v in frag.items():
        if isinstance(v, str) and "/eli/cz/" in v and ("eli" in k.lower() or v.startswith("/eli/") or v.startswith("http")):
            return v
    return None


def _text(frag: dict) -> str:
    for k in TEXT_KLICE:
        v = frag.get(k)
        if isinstance(v, str) and v.strip():
            return bez_html(v)
    return ""


def _citace(frag: dict) -> str | None:
    for k, v in frag.items():
        if "citace" in k.lower() and isinstance(v, str) and v.strip():
            return v.strip()
    return None


def _pocet_stranek(stranka) -> int | None:
    for _, k, v in _prochazej(stranka):
        if isinstance(k, str) and k.lower() in ("pocetstranek", "celkovypocetstranek", "totalpages") and isinstance(v, int):
            return v
    return None


def vsechny_fragmenty(rok: str, cislo: str, datum: str, cache: Path | None = None, ladit: bool = False):
    zaklad = SBR_CACHE + kodovat_cestu(rok, cislo, datum) + "/fragmenty?cisloStranky="
    cache_soubor = cache / f"{rok}-{cislo}-{datum}.json" if cache else None
    if cache_soubor and cache_soubor.exists():
        return json.loads(cache_soubor.read_text(encoding="utf-8"))
    vysledek: list[dict] = []
    start = None
    for n in range(0, MAX_STRANEK):
        try:
            stranka = stahni(zaklad + str(n))
        except ZdrojNedostupny:
            if n == 0:
                continue  # číslování může začínat od 1
            break
        if ladit and n <= 1:
            print(json.dumps(stranka, ensure_ascii=False, indent=1)[:4000], file=sys.stderr)
        frag = fragmenty_ze_stranky(stranka)
        if start is None:
            start = n
        if not frag:
            break
        vysledek.extend(frag)
        pocet = _pocet_stranek(stranka)
        if pocet is not None and n - start + 1 >= pocet:
            break
    if not vysledek:
        raise NeznamyFormat("Stránky fragmentů neobsahují žádné rozpoznatelné fragmenty.")
    if cache_soubor:
        cache_soubor.parent.mkdir(parents=True, exist_ok=True)
        cache_soubor.write_text(json.dumps(vysledek, ensure_ascii=False), encoding="utf-8")
    return vysledek


def vyber_paragrafy(fragmenty: list[dict], paragrafy: list[str]) -> dict[str, dict]:
    """Seskupí fragmenty podle paragrafu (podle ELI); fragment bez ELI patří k předchozímu."""
    chci = {p.lower().lstrip("§ ").strip() for p in paragrafy}
    vysledek: dict[str, dict] = {}
    aktualni = None
    for f in fragmenty:
        eli = _eli(f)
        if eli:
            m = None
            for m in PAR_RE.finditer(eli):
                pass
            aktualni = m.group(1) if m else None
        if aktualni and aktualni in chci:
            zaznam = vysledek.setdefault(aktualni, {"paragraf": aktualni, "eli": None, "citace": None, "casti": []})
            if eli and (zaznam["eli"] is None or len(eli) < len(zaznam["eli"])):
                zaznam["eli"] = eli
            if zaznam["citace"] is None:
                zaznam["citace"] = _citace(f)
            t = _text(f)
            if t:
                zaznam["casti"].append({"eli": eli, "text": t})
    for z in vysledek.values():
        z["text"] = "\n".join(c["text"] for c in z["casti"])
    return vysledek


def paragrafy(predpis: str, cisla: list[str], k_datu: str | None = None, cache: Path | None = None, ladit: bool = False) -> dict:
    zneni = aktualni_zneni(predpis, k_datu, ladit)
    rok, cislo = parse_predpis(predpis)
    frag = vsechny_fragmenty(rok, cislo, zneni["zneni_ucinne_od"], cache, ladit)
    nalez = vyber_paragrafy(frag, cisla)
    return {
        **zneni,
        "overeno": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "paragrafy": {p: nalez.get(p.lower()) for p in cisla},
    }


# ---------------------------------------------------------------- EUR-Lex

CLANEK_RE = r"\n\s*(?:▼\S+\s*)?Článek {}\s*\n"
DALSI_CLANEK_RE = re.compile(r"\n\s*(?:▼\S+\s*)?(?:Článek \d+[a-z]?|PŘÍLOHA [IVXLC]+)\s*\n")
PRILOHA_RE = re.compile(r"^p[řr]íloha\s+([IVXLC]+)$", re.I)


def vyber_cast(text: str, clanek: str) -> str | None:
    """Z prostého textu předpisu vybere článek („22“) nebo přílohu („příloha III“)."""
    text = "\n" + text + "\n"
    m_pr = PRILOHA_RE.match(clanek.strip())
    if m_pr:
        m = re.search(rf"\n\s*(?:▼\S+\s*)?PŘÍLOHA {m_pr.group(1)}\s*\n", text)
    else:
        m = re.search(CLANEK_RE.format(re.escape(clanek)), text)
    if not m:
        return None
    dalsi = DALSI_CLANEK_RE.search(text, m.end())
    konec = dalsi.start() if dalsi else min(len(text), m.end() + 20000)
    return re.sub(r"^▼\S+\s*", "", text[m.start():konec].strip())


def cellar_posledni_konsolidace(celex: str) -> str | None:
    """Nejnovější konsolidované znění (CELEX 0…-RRRRMMDD) podle SPARQL Cellaru, jinak None."""
    if not re.fullmatch(r"3\d{4}[A-Z]\d{4}", celex):
        return None
    prefix = "0" + celex[1:] + "-"
    dotaz = (
        "PREFIX cdm: <http://publications.europa.eu/ontology/cdm#> "
        "SELECT DISTINCT ?c WHERE { ?w cdm:resource_legal_id_celex ?c . "
        f'FILTER(STRSTARTS(STR(?c), "{prefix}")) }}'
    )
    url = CELLAR_SPARQL + "?" + urllib.parse.urlencode({"query": dotaz})
    data = stahni(url, hlavicky={"Accept": "application/sparql-results+json"})
    try:
        hodnoty = [b["c"]["value"] for b in data["results"]["bindings"]]
    except (KeyError, TypeError) as e:
        raise NeznamyFormat(f"SPARQL Cellaru vrátil nečekaný formát: {e}") from e
    hodnoty = [h for h in hodnoty if re.fullmatch(re.escape(prefix) + r"\d{8}", h)]
    return max(hodnoty) if hodnoty else None


def cellar_text(celex: str) -> str:
    """Český XHTML dokument z Cellaru převedený na prostý text."""
    stranka = stahni(
        CELLAR_CELEX.format(celex=celex),
        json_odpoved=False,
        timeout=120,
        hlavicky={"Accept": "application/xhtml+xml", "Accept-Language": "ces"},
    )
    if not stranka.strip():
        raise ZdrojNedostupny(f"Cellar vrátil prázdnou odpověď pro {celex}")
    stranka = re.sub(r"<(script|style)\b.*?</\1>", "", stranka, flags=re.S | re.I)
    return bez_html(stranka)


def eurlex_clanek(celex: str, clanek: str, *, _texty: dict | None = None) -> dict:
    ted = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    try:
        stranka = stahni(EURLEX_HTML.format(celex=celex), json_odpoved=False, pokusy=1)
    except ZdrojNedostupny:
        stranka = ""
    if stranka.strip() and not PRILOHA_RE.match(clanek.strip()):
        # Konsolidované i původní HTML EUR-Lex označuje články id="art_N".
        m = re.search(rf'<div[^>]+id="art_{re.escape(clanek)}"[^>]*>', stranka)
        if not m:
            raise NeznamyFormat(f"Článek {clanek} jsem v {celex} nenašel (id=art_{clanek}).")
        zbytek = stranka[m.start():]
        dalsi = re.search(r'<div[^>]+id="art_\d+[a-z]?"', zbytek[10:])
        usek = zbytek[: dalsi.start() + 10] if dalsi else zbytek[:20000]
        return {"predpis": f"CELEX {celex}", "clanek": clanek, "text": bez_html(usek),
                "zdroj": "EUR-Lex", "odkaz": EURLEX_ODKAZ.format(celex=celex), "overeno": ted}
    # EUR-Lex nic nevrátil (ochrana proti botům): stejný CELEX z Cellaru.
    texty = _texty if _texty is not None else {}
    if celex not in texty:
        konsolidace = cellar_posledni_konsolidace(celex)
        try:
            if not konsolidace:
                raise ZdrojNedostupny("bez konsolidace")
            texty[celex] = (konsolidace, cellar_text(konsolidace))
        except ZdrojNedostupny:
            # Konsolidace nemusí existovat v češtině (např. 02023L0970); pak původní znění z Úředního věstníku.
            texty[celex] = (celex, cellar_text(celex))
    zdroj_celex, text = texty[celex]
    usek = vyber_cast(text, clanek)
    if usek is None:
        raise NeznamyFormat(f"{clanek} jsem v {zdroj_celex} (Cellar) nenašel.")
    out = {"predpis": f"CELEX {celex}", "clanek": clanek, "text": usek,
           "zdroj": "Cellar Úřadu pro publikace (EUR-Lex nevrátil obsah)",
           "celex_zneni": zdroj_celex,
           "odkaz": EURLEX_ODKAZ.format(celex=zdroj_celex), "overeno": ted}
    m = re.search(r"-(\d{4})(\d{2})(\d{2})$", zdroj_celex)
    if m:
        out["zneni_ke_dni"] = f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
        out["poznamka"] = "Konsolidované znění je informativní; závazné je znění v Úředním věstníku."
    return out


# ------------------------------------------------------------ snímek

def nacti_json(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def udelej_snimek(predpisy_soubor: Path, out: Path, cache: Path | None, ladit: bool, jen_eu: bool = False) -> int:
    seznam = nacti_json(predpisy_soubor)
    snimek = {
        "popis": "Texty paragrafů stažené z e-Sbírky (ČR) a EUR-Lex / Cellaru (EU). Neupravovat ručně, generuje scripts/esbirka.py snimek.",
        "vytvoreno": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "stav": "overeno",
        "predpisy": {},
        "chyby": [],
    }
    if jen_eu:
        puvodni = nacti_json(out)
        snimek["vytvoreno"] = puvodni.get("vytvoreno")
        snimek["eu_obnoveno"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        snimek["predpisy"] = {k: v for k, v in puvodni.get("predpisy", {}).items() if "clanky" not in v}
        snimek["chyby"] = [c for c in puvodni.get("chyby", []) if not any(c.startswith(p["id"] + ":") for p in seznam["predpisy"] if p.get("zdroj") == "eurlex")]
    kod = 0
    for p in seznam["predpisy"]:
        pid = p["id"]
        if jen_eu and p.get("zdroj") != "eurlex":
            continue
        try:
            if p.get("zdroj") == "eurlex":
                texty: dict = {}
                clanky = {c: eurlex_clanek(p["celex"], c, _texty=texty) for c in p.get("clanky", [])}
                prvni = next(iter(clanky.values()), {})
                snimek["predpisy"][pid] = {"predpis": p["nazev"], "odkaz": EURLEX_ODKAZ.format(celex=p["celex"]),
                                           "celex_zneni": prvni.get("celex_zneni", p["celex"]),
                                           "zdroj": prvni.get("zdroj", "EUR-Lex"), "clanky": clanky}
            elif p.get("zdroj") == "esbirka-rucne":
                continue  # sdělení bez data účinnosti, ověřeno ručně (viz poznámka v predpisy.json)
            elif p.get("cislo"):
                data = paragrafy(p["cislo"], p.get("paragrafy", []), cache=cache, ladit=ladit)
                chybi = [k for k, v in data["paragrafy"].items() if not v]
                if chybi:
                    snimek["chyby"].append(f"{p['cislo']}: nenalezeny § {', '.join(chybi)}")
                    kod = max(kod, 1)
                snimek["predpisy"][pid] = data
            else:
                snimek["chyby"].append(f"{pid}: chybí číslo předpisu, dohledat v e-Sbírce")
        except ZdrojNedostupny as e:
            snimek["chyby"].append(f"{pid}: zdroj nedostupný: {e}")
            kod = max(kod, 2)
        except NeznamyFormat as e:
            snimek["chyby"].append(f"{pid}: neočekávaný formát: {e}")
            kod = max(kod, 3)
    if not snimek["predpisy"]:
        snimek["stav"] = "neovereno"
        print("Snímek nevznikl, žádný předpis se nepodařilo načíst:", *snimek["chyby"], sep="\n  ", file=sys.stderr)
        return kod or 2
    if snimek["chyby"]:
        snimek["stav"] = "castecne"
    out.write_text(json.dumps(snimek, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Zapsáno {out} (stav: {snimek['stav']})")
    for c in snimek["chyby"]:
        print("  !", c, file=sys.stderr)
    return kod


def zkontroluj(snimek_soubor: Path) -> int:
    snimek = nacti_json(snimek_soubor)
    if snimek.get("stav") == "neovereno" or not snimek.get("predpisy"):
        print("Snímek je prázdný (neověřený). Spusť: esbirka.py snimek")
        return 1
    kod = 0
    for pid, data in snimek["predpisy"].items():
        if "zneni_ucinne_od" not in data:
            continue
        try:
            nyni = aktualni_zneni(data["predpis"])
        except ZdrojNedostupny as e:
            print(f"{data['predpis']}: e-Sbírka nedostupná ({e}); snímek ověřen {data.get('overeno')}")
            kod = max(kod, 2)
            continue
        if nyni["zneni_ucinne_od"] != data["zneni_ucinne_od"]:
            print(f"ZMĚNA {data['predpis']}: snímek {data['zneni_ucinne_od']} → e-Sbírka {nyni['zneni_ucinne_od']}  {nyni['odkaz']}")
            kod = max(kod, 1)
        else:
            print(f"OK    {data['predpis']}: znění od {nyni['zneni_ucinne_od']}")
    return kod


# ------------------------------------------------------------------- CLI

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ladit", action="store_true", help="vypsat surové odpovědi na stderr")
    ap.add_argument("--cache", type=Path, default=None, help="adresář pro mezipaměť stránek fragmentů")
    sub = ap.add_subparsers(dest="prikaz", required=True)

    a = sub.add_parser("aktualni")
    a.add_argument("predpis")
    a.add_argument("--k-datu")

    b = sub.add_parser("paragrafy")
    b.add_argument("predpis")
    b.add_argument("cisla", nargs="+")
    b.add_argument("--k-datu")

    c = sub.add_parser("snimek")
    c.add_argument("--predpisy", type=Path, default=PLUGIN_ROOT / "reference" / "predpisy.json")
    c.add_argument("--out", type=Path, default=PLUGIN_ROOT / "reference" / "pravni-snimek.json")
    c.add_argument("--jen-eu", action="store_true", help="obnovit jen předpisy EU, české nechat beze změny")

    d = sub.add_parser("zkontroluj")
    d.add_argument("--snimek", type=Path, default=PLUGIN_ROOT / "reference" / "pravni-snimek.json")

    e = sub.add_parser("eurlex")
    e.add_argument("celex")
    e.add_argument("clanek")

    args = ap.parse_args(argv)
    try:
        if args.prikaz == "aktualni":
            out = aktualni_zneni(args.predpis, args.k_datu, args.ladit)
        elif args.prikaz == "paragrafy":
            out = paragrafy(args.predpis, args.cisla, args.k_datu, args.cache, args.ladit)
            for k, v in out["paragrafy"].items():
                if v:
                    v.pop("casti", None)
        elif args.prikaz == "snimek":
            return udelej_snimek(args.predpisy, args.out, args.cache, args.ladit, args.jen_eu)
        elif args.prikaz == "zkontroluj":
            return zkontroluj(args.snimek)
        else:
            out = eurlex_clanek(args.celex, args.clanek)
    except ZdrojNedostupny as e:
        print(f"Zdroj nedostupný: {e}", file=sys.stderr)
        return 2
    except NeznamyFormat as e:
        print(f"Neočekávaný formát odpovědi: {e}. Spusť znovu s --ladit.", file=sys.stderr)
        return 3
    print(json.dumps(out, ensure_ascii=False, indent=1))
    if args.prikaz == "paragrafy" and any(v is None for v in out["paragrafy"].values()):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
