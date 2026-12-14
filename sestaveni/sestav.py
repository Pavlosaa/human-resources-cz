#!/usr/bin/env python3
"""Sestaví balíček HR pluginu (.plugin) pro Cowork.

Obecný balíček (bez firemních údajů):
    python3 sestaveni/sestav.py

Balíček pro firmu nebo skupinu firem:
    python3 sestaveni/sestav.py --konfigurace nasazeni/<složka>

Složka konfigurace obsahuje `skupina.json` (jedna nebo více firem, společné
nastavení skupiny) nebo starší `firma.json` (jedna firma) a volitelně `MANUAL.md`,
který v balíčku nahradí obecný manuál. Skript:
  1. ověří konfiguraci proti neutrální šabloně `reference/firmy/firma.json`
     (povolené položky a typy, jedinečné id, názvy a aliasy, IČO),
  2. pro každou firmu sloučí její údaje se společným nastavením skupiny,
  3. zkopíruje plugin do dočasné složky (bez testů, sestavovacích skriptů a cache),
  4. vloží rejstřík `reference/firmy.json` a soubory `reference/firmy/<id>.json`
     a ověří, že balíček neobsahuje název firmy z jiné konfigurace,
  5. zabalí výsledek do `dist/`.

Pracovní složka pluginu se nikdy nezipuje přímo, aby se do balíčku omylem
nedostala konfigurace jiné firmy.
"""
from __future__ import annotations

import argparse
import copy
import json
import re
import shutil
import sys
import tempfile
import unicodedata
import zipfile
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent
NASAZENI = PLUGIN / "nasazeni"
DIST = PLUGIN / "dist"
SABLONA = PLUGIN / "reference" / "firmy" / "firma.json"
REJSTRIK = PLUGIN / "reference" / "firmy.json"
SOUBOR_SKUPINY = "skupina.json"
SOUBOR_FIRMY = "firma.json"  # starší tvar konfigurace: jedna firma

# Do balíčku nepatří vývojové soubory.
# Repozitář je zároveň kořenem pluginu: do balíčku nepatří vývojové soubory, konfigurace firem ani git.
VYNECHAT_SLOZKY = {"tests", "sestaveni", "nasazeni", "dist", ".git", ".github", "__pycache__", ".pytest_cache"}
VYNECHAT_SOUBORY = {".gitignore", "marketplace.json"}
VYNECHAT_PRIPONY = {".pyc"}

# Soubory, které smějí jmenovat firmu, která drží autorská práva (autor, copyright).
# Ty se mění jen po vyjasnění autorství, ne automaticky.
POVOLENA_JMENA_V = {"NOTICE", ".claude-plugin/plugin.json"}

META = {"_popis", "_vyplnil", "_datum"}
# Údaje, které patří jen konkrétnímu zaměstnavateli. Ve společném nastavení skupiny
# být nesmějí: identifikují firmu, určují zákonné prahy, nebo jde o vnitřní předpisy,
# které zavazují jen firmu, která je vydala (§ 305 odst. 3 ZP).
JEN_FIRMA = {"id", "firma", "ico", "aliasy", "pravniForma", "sidlo", "pocetZamestnancu",
             "kolektivniSmlouva", "smernice"}
# Doplní skript, v konfiguraci se nevyplňuje.
ODVOZENE = {"skupina"}
# Položky přidané ve verzi 0.8.0; starší firma.json je nemá.
NOVE_KLICE = {"id", "ico", "aliasy", "skupina", "jednotneOdmenovani", "sdileniUchazecu"}
RE_ID = re.compile(r"[a-z0-9][a-z0-9-]*")
RE_ICO = re.compile(r"\d{8}")

STR = (str, type(None))
CISLO = (int, float, type(None))
TYPY: dict[str, tuple] = {
    "id": (str,),
    "aliasy": (list,),
    "pocetZamestnancu": (int, type(None)),
    "hrOddeleni": (bool, type(None)),
    "kolektivniSmlouva": (bool, str, type(None)),
    "mena": (str,),
    "dovolenaTydny": CISLO,
    "penzijniPrispevekKc": CISLO,
    "homeOffice.povoleno": (bool, type(None)),
    "homeOffice.dnuTydne": CISLO,
    "homeOffice.pausal": (int, float, str, type(None)),
    "dalsiBenefity": (list,),
    "podily": (bool, str, type(None)),
    "jednotneOdmenovani": (bool, type(None)),
    "sdileniUchazecu": (bool, type(None)),
}


class ChybaKonfigurace(ValueError):
    pass


def _nazev_typu(t: tuple) -> str:
    jmena = {str: "text", int: "celé číslo", float: "číslo", bool: "true/false",
             list: "seznam", type(None): "null", dict: "objekt"}
    return " nebo ".join(jmena.get(x, x.__name__) for x in t)


def nacti_sablonu() -> dict:
    return json.loads(SABLONA.read_text(encoding="utf-8"))


def stara_sablona() -> dict:
    """Šablona staršího firma.json (do 0.7.x), bez položek přidaných v 0.8.0."""
    return {k: v for k, v in nacti_sablonu().items() if k not in NOVE_KLICE}


def over_konfiguraci(data: dict, sablona: dict | None = None, cesta: str = "",
                     uplne: bool = True, _typ: str = "") -> list[str]:
    """Vrátí seznam chyb. Prázdný seznam = údaje jsou v pořádku.

    uplne=True: musí být všechny položky šablony (šablona, starší firma.json).
    uplne=False: chybějící položka = null (firma a společné nastavení ve skupině).
    """
    if sablona is None:
        sablona = nacti_sablonu()
    chyby: list[str] = []
    if not isinstance(data, dict):
        return [f"{cesta.rstrip('.') or 'kořen'}: očekáván objekt"]
    for klic in sorted(set(data) - set(sablona)):
        chyby.append(f"{cesta}{klic}: neznámá položka (není v šabloně reference/firmy/firma.json)")
    for klic, vzor in sablona.items():
        plny, typovy = f"{cesta}{klic}", f"{_typ}{klic}"
        if klic not in data:
            if uplne:
                chyby.append(f"{plny}: chybí (nevyplněný údaj zapiš jako null)")
            continue
        hodnota = data[klic]
        if isinstance(vzor, dict):
            if hodnota is None:
                if uplne:
                    chyby.append(f"{plny}: musí být objekt, ne null")
            else:
                chyby.extend(over_konfiguraci(hodnota, vzor, plny + ".", uplne, typovy + "."))
            continue
        povolene = TYPY.get(typovy, STR)
        # bool je v Pythonu podtyp int; počty a částky nesmí být true/false
        if isinstance(hodnota, bool) and bool not in povolene:
            chyby.append(f"{plny}: očekáváno {_nazev_typu(povolene)}, je true/false")
        elif not isinstance(hodnota, povolene):
            chyby.append(f"{plny}: očekáváno {_nazev_typu(povolene)}, je {type(hodnota).__name__}")
        elif isinstance(hodnota, list) and not all(isinstance(x, str) for x in hodnota):
            chyby.append(f"{plny}: seznam smí obsahovat jen texty")
    return chyby


def over_skupinu(data: dict) -> list[str]:
    """Ověří konfiguraci skupiny (skupina.json)."""
    if not isinstance(data, dict):
        return ["kořen: očekáván objekt"]
    chyby: list[str] = []
    for klic in sorted(set(data) - META - {"skupina", "autor", "spolecne", "firmy"}):
        chyby.append(f"{klic}: neznámá položka (povoleno: skupina, autor, spolecne, firmy)")
    if not isinstance(data.get("autor"), STR):
        chyby.append("autor: očekáván text nebo null")
    if not isinstance(data.get("skupina"), STR):
        chyby.append("skupina: očekáván text nebo null")
    sablona = nacti_sablonu()

    spolecne = data.get("spolecne", {})
    if not isinstance(spolecne, dict):
        chyby.append("spolecne: očekáván objekt")
    else:
        for klic in sorted(set(spolecne) & (JEN_FIRMA | ODVOZENE)):
            chyby.append(f"spolecne.{klic}: smí být jen u firmy, ne ve společném nastavení")
        vzor = {k: v for k, v in sablona.items() if k not in META | JEN_FIRMA | ODVOZENE}
        zbytek = {k: v for k, v in spolecne.items() if k not in JEN_FIRMA | ODVOZENE}
        chyby.extend(over_konfiguraci(zbytek, vzor, "spolecne.", uplne=False))

    firmy = data.get("firmy")
    if not isinstance(firmy, list) or not firmy:
        chyby.append("firmy: očekáván neprázdný seznam firem")
        return chyby
    vzor_firmy = {k: v for k, v in sablona.items() if k not in META | ODVOZENE}
    idcka: set[str] = set()
    jmena: dict[str, str] = {}
    for i, firma in enumerate(firmy):
        pre = f"firmy[{i}]."
        if not isinstance(firma, dict):
            chyby.append(f"firmy[{i}]: očekáván objekt")
            continue
        chyby.extend(over_konfiguraci({k: v for k, v in firma.items() if k not in META},
                                      vzor_firmy, pre, uplne=False))
        fid = firma.get("id")
        if not isinstance(fid, str) or not RE_ID.fullmatch(fid):
            chyby.append(f"{pre}id: povinné; malá písmena bez diakritiky, číslice a pomlčky")
        elif fid in idcka:
            chyby.append(f"{pre}id: „{fid}“ už má jiná firma")
        else:
            idcka.add(fid)
        nazev = firma.get("firma")
        if not isinstance(nazev, str) or not nazev.strip():
            chyby.append(f"{pre}firma: povinný název firmy (zástupný text zapiš jako „[doplnit: …]“)")
            nazev = None
        ico = firma.get("ico")
        if isinstance(ico, str) and not RE_ICO.fullmatch(ico):
            chyby.append(f"{pre}ico: 8 číslic jako text, nebo null")
        aliasy = firma.get("aliasy") if isinstance(firma.get("aliasy"), list) else []
        for jmeno in [nazev] + [a for a in aliasy if isinstance(a, str)]:
            if not jmeno:
                continue
            klic = jmeno.strip().lower()
            if klic in jmena and jmena[klic] != fid:
                chyby.append(f"{pre}: název nebo alias „{jmeno}“ má i firma {jmena[klic]}")
            else:
                jmena[klic] = fid
    return chyby


def _slouc(vzor: dict, firma: dict, spolecne: dict) -> dict:
    """Hodnota firmy, jinak společná hodnota, jinak hodnota šablony (většinou null)."""
    out = {}
    for klic, vychozi in vzor.items():
        f, s = firma.get(klic), spolecne.get(klic)
        if isinstance(vychozi, dict):
            out[klic] = _slouc(vychozi, f if isinstance(f, dict) else {}, s if isinstance(s, dict) else {})
        elif isinstance(vychozi, list):
            out[klic] = list(f) if f else (list(s) if s else list(vychozi))
        else:
            out[klic] = f if f is not None else (s if s is not None else vychozi)
    return out


def rozres(data: dict) -> list[dict]:
    """Úplné nastavení každé firmy skupiny (stejný tvar jako šablona)."""
    sablona = nacti_sablonu()
    vzor = {k: v for k, v in sablona.items() if k not in META}
    spolecne = {k: v for k, v in (data.get("spolecne") or {}).items() if k not in JEN_FIRMA | ODVOZENE}
    skupina = data.get("skupina")
    out = []
    for firma in data["firmy"]:
        popis = (f"Nastavení firmy {firma['firma']}"
                 + (f" ze skupiny {skupina}" if skupina else "")
                 + ". Sestaveno skriptem sestav.py ze společného nastavení a údajů firmy, neupravuj ručně.")
        r = {"_popis": popis, "_vyplnil": data.get("_vyplnil"), "_datum": data.get("_datum")}
        r.update(_slouc(vzor, firma, spolecne))
        r["skupina"] = skupina
        out.append(r)
    return out


def rejstrik(data: dict) -> dict:
    """Obsah reference/firmy.json: jen to, podle čeho skill firmu pozná."""
    neutralni = json.loads(REJSTRIK.read_text(encoding="utf-8"))
    return {
        "_popis": neutralni["_popis"],
        "skupina": data.get("skupina"),
        "firmy": [{"id": f["id"], "firma": f["firma"], "ico": f.get("ico"), "aliasy": list(f.get("aliasy") or [])}
                  for f in data["firmy"]],
    }


def _slug(text: str) -> str:
    bez = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", "-", bez).strip("-") or "firma"


def prevod_stare(data: dict, slozka: str) -> dict:
    """Starší firma.json (jedna firma) jako skupina s jednou firmou."""
    firma = {k: v for k, v in data.items() if k not in META}
    firma["id"] = _slug(slozka)
    return {"_popis": data.get("_popis"), "_vyplnil": data.get("_vyplnil"), "_datum": data.get("_datum"),
            "skupina": None, "spolecne": {}, "firmy": [firma]}


def je_zastupny(nazev: str | None) -> bool:
    return not nazev or nazev.strip().startswith("[")


def upozorneni(data: dict) -> list[str]:
    """Neúplné, ale platné údaje jedné firmy. Skilly je nechají jako [doplnit: …]."""
    out = []
    if data.get("hrOddeleni") is None:
        out.append("hrOddeleni není vyplněné: skilly budou psát „HR oddělení, pokud ho firma má, jinak vedení nebo právník“.")
    if data.get("hrOddeleni") is True and not data.get("kontakty", {}).get("hr"):
        out.append("hrOddeleni je true, ale kontakty.hr chybí.")
    if data.get("hrOddeleni") is False and not any(data.get("kontakty", {}).get(k) for k in ("vedeni", "pravnik")):
        out.append("hrOddeleni je false a chybí kontakty.vedeni i kontakty.pravnik.")
    return out


def upozorneni_skupiny(data: dict) -> list[str]:
    out = []
    for r in rozres(data):
        pre = f"{r['id']}: "
        if je_zastupny(r["firma"]):
            out.append(pre + "název je zástupný text; manažeři ho uvidí ve výběru firmy, dokud ho admin nedoplní.")
        if r["ico"] is None:
            out.append(pre + "chybí ico; hlavička výstupů bude mít [doplnit: IČO].")
        out.extend(pre + u for u in upozorneni(r))
    return out


def _nacti_json(soubor: Path) -> dict:
    try:
        return json.loads(soubor.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ChybaKonfigurace(f"{soubor}: neplatný JSON ({e})") from e


def nacti_konfiguraci(slozka: Path) -> dict:
    """Načte a ověří konfiguraci; vrátí ji vždy ve tvaru skupiny."""
    skupina, stara = slozka / SOUBOR_SKUPINY, slozka / SOUBOR_FIRMY
    if skupina.is_file() and stara.is_file():
        raise ChybaKonfigurace(f"{slozka}: obsahuje {SOUBOR_SKUPINY} i {SOUBOR_FIRMY}, nech jen {SOUBOR_SKUPINY}")
    if skupina.is_file():
        data = _nacti_json(skupina)
        chyby = over_skupinu(data)
        if chyby:
            raise ChybaKonfigurace(f"{skupina}:\n  " + "\n  ".join(chyby))
        return data
    if stara.is_file():
        data = _nacti_json(stara)
        chyby = over_konfiguraci(data, stara_sablona())
        if chyby:
            raise ChybaKonfigurace(f"{stara}:\n  " + "\n  ".join(chyby))
        if not data.get("firma"):
            raise ChybaKonfigurace(f"{stara}: u firemního balíčku musí být vyplněné „firma“")
        print(f"upozornění: {stara} je ve starším tvaru (jedna firma); převeď ho na {SOUBOR_SKUPINY}.",
              file=sys.stderr)
        return prevod_stare(data, slozka.name)
    raise ChybaKonfigurace(f"{slozka}: chybí {SOUBOR_SKUPINY} (nebo starší {SOUBOR_FIRMY})")


def jmena_konfigurace(data: dict) -> list[str]:
    """Skutečné názvy skupiny a firem (bez zástupných textů)."""
    jmena = [data.get("skupina")] + [f.get("firma") for f in data.get("firmy", [])]
    return [j for j in jmena if isinstance(j, str) and not je_zastupny(j)]


def zname_firmy(nasazeni: Path = NASAZENI) -> dict[str, list[str]]:
    """Názvy skupin a firem ze všech konfigurací v repozitáři: {složka: [názvy]}."""
    out: dict[str, list[str]] = {}
    if not nasazeni.is_dir():
        return out
    for slozka in sorted(p for p in nasazeni.iterdir() if p.is_dir()):
        if (slozka / SOUBOR_SKUPINY).is_file():
            data = json.loads((slozka / SOUBOR_SKUPINY).read_text(encoding="utf-8"))
        elif (slozka / SOUBOR_FIRMY).is_file():
            stara = json.loads((slozka / SOUBOR_FIRMY).read_text(encoding="utf-8"))
            data = {"skupina": None, "firmy": [stara]}
        else:
            continue
        jmena = jmena_konfigurace(data)
        if jmena:
            out[slozka.name] = jmena
    return out


def vzor_jmena(nazev: str) -> re.Pattern:
    """Najde název i ve skloňovaném tvaru: porovnává kmen bez posledních 2 znaků (Testovací strojírna → strojírny)."""
    kmen = nazev if len(nazev) < 6 else nazev[:-2]
    return re.compile(re.escape(kmen), re.IGNORECASE)


def najdi_cizi_jmena(koren: Path, zakazana) -> list[str]:
    nalezy = []
    vzory = {n: vzor_jmena(n) for n in sorted(set(zakazana))}
    for f in sorted(koren.rglob("*")):
        if not f.is_file():
            continue
        rel = f.relative_to(koren).as_posix()
        if rel in POVOLENA_JMENA_V:
            continue
        try:
            text = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for nazev, vzor in vzory.items():
            if vzor.search(text):
                nalezy.append(f"{rel}: obsahuje „{nazev}“")
    return nalezy


def _ignoruj(_slozka: str, jmena: list[str]) -> set[str]:
    return {j for j in jmena if j in VYNECHAT_SLOZKY or j in VYNECHAT_SOUBORY or Path(j).suffix in VYNECHAT_PRIPONY}


def _zapis_json(soubor: Path, data) -> None:
    soubor.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sestav(konfigurace: Path | None, vystup_slozka: Path = DIST, nasazeni: Path = NASAZENI) -> Path:
    vsechny = zname_firmy(nasazeni)
    if konfigurace is None:
        nazev_balicku = "human-resources-cz.plugin"
        sablona = nacti_sablonu()
        chyby = over_konfiguraci(sablona)
        if chyby:
            raise ChybaKonfigurace("reference/firmy/firma.json:\n  " + "\n  ".join(chyby))
        zakazana = [n for jmena in vsechny.values() for n in jmena]
        data = None
        manual = None
        for u in upozorneni(sablona):
            print(f"upozornění: {u}", file=sys.stderr)
    else:
        konfigurace = konfigurace.resolve()
        data = nacti_konfiguraci(konfigurace)
        nazev_balicku = f"human-resources-cz-{konfigurace.name}.plugin"
        vlastni = {j.lower() for j in jmena_konfigurace(data)}
        zakazana = [n for slozka, jmena in vsechny.items() if slozka != konfigurace.name
                    for n in jmena if n.lower() not in vlastni]
        manual = konfigurace / "MANUAL.md"
        for u in upozorneni_skupiny(data):
            print(f"upozornění: {u}", file=sys.stderr)

    with tempfile.TemporaryDirectory() as tmp:
        koren = Path(tmp) / "plugin"
        shutil.copytree(PLUGIN, koren, ignore=_ignoruj)
        if data is not None:
            slozka_firem = koren / "reference" / "firmy"
            shutil.rmtree(slozka_firem)
            slozka_firem.mkdir()
            for firma in rozres(data):
                _zapis_json(slozka_firem / f"{firma['id']}.json", firma)
            _zapis_json(koren / "reference" / "firmy.json", rejstrik(data))
        if manual is not None and manual.is_file():
            shutil.copyfile(manual, koren / "MANUAL.md")
        if konfigurace is not None and (konfigurace / "NOTICE").is_file():
            # Balíček pro firmu může mít vlastní NOTICE (držitel práv); obecný má NOTICE pluginu.
            shutil.copyfile(konfigurace / "NOTICE", koren / "NOTICE")
        if data is not None and data.get("autor"):
            # Autor balíčku pro firmu; obecný balíček nechává autora z plugin.json.
            manifest = koren / ".claude-plugin" / "plugin.json"
            obsah = json.loads(manifest.read_text(encoding="utf-8"))
            obsah["author"] = {"name": data["autor"]}
            _zapis_json(manifest, obsah)

        nalezy = najdi_cizi_jmena(koren, zakazana)
        if nalezy:
            raise ChybaKonfigurace("balíček obsahuje údaje jiné firmy:\n  " + "\n  ".join(nalezy))

        vystup_slozka.mkdir(parents=True, exist_ok=True)
        vystup = vystup_slozka / nazev_balicku
        vystup.unlink(missing_ok=True)
        with zipfile.ZipFile(vystup, "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(koren.rglob("*")):
                if f.is_file():
                    z.write(f, f.relative_to(koren).as_posix())
    return vystup


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Sestaví balíček HR pluginu pro Cowork.")
    p.add_argument("--konfigurace", type=Path,
                   help="složka se skupina.json (nebo starším firma.json) a volitelně MANUAL.md; "
                        "bez ní vznikne obecný balíček")
    p.add_argument("--vystup", type=Path, default=DIST, help="kam uložit .plugin (výchozí dist/)")
    p.add_argument("--jen-over", action="store_true",
                   help="jen ověří konfiguraci a vypíše výsledné nastavení každé firmy, nic nebalí")
    a = p.parse_args(argv)
    try:
        if a.jen_over:
            if a.konfigurace:
                data = nacti_konfiguraci(a.konfigurace)
                for u in upozorneni_skupiny(data):
                    print(f"upozornění: {u}", file=sys.stderr)
                print(json.dumps(rozres(data), ensure_ascii=False, indent=2))
            else:
                chyby = over_konfiguraci(nacti_sablonu())
                if chyby:
                    raise ChybaKonfigurace("\n  ".join(chyby))
            print("konfigurace je v pořádku")
            return 0
        print(sestav(a.konfigurace, a.vystup))
        return 0
    except ChybaKonfigurace as e:
        print(f"chyba: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
