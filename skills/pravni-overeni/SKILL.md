---
name: pravni-overeni
description: Ověří znění českého pracovněprávního předpisu v e-Sbírce (nebo předpisu EU v EUR-Lex) a vrátí citaci paragrafu, text, datum účinnosti a odkaz. Použij vždy, když ostatní HR skilly potřebují právní údaj (zkušební doba, výpověď, dovolená, BOZP, odvody, GDPR, AI Act), nebo když se uživatel ptá „co říká zákoník práce“, „platí ještě § …“, „změnil se zákon“.
argument-hint: "<předpis a paragraf, např. 262/2006 § 35>"
---

# Právní ověření (e-Sbírka, EUR-Lex)

Jediný zdroj práva pro celý plugin. Ostatní skilly sem posílají každý dotaz na právní údaj.

## Závazná pravidla

1. **Předpisy ČR ber výhradně z e-Sbírky** (`https://e-sbirka.gov.cz/`). **Předpisy EU výhradně z EUR-Lex**, nebo stejného dokumentu (stejný CELEX) z Cellaru Úřadu pro publikace, který skript použije, když EUR-Lex nic nevrátí. Odkaz uváděj vždy na EUR-Lex; u konsolidovaného znění uveď, že je informativní.
2. **Nikdy** neber znění zákona z konektorů (Notion, Google Drive, SharePoint, Confluence, e-mail), z webových článků, komentářů, AI shrnutí ani z vlastní paměti. Interní směrnice firmy z konektorů číst smíš, ale nikdy jako zdroj zákona.
3. Každý právní údaj ve výstupu musí mít:
   - citaci: `§ 35 odst. 1 zákona č. 262/2006 Sb., zákoník práce`
   - doslovné znění dotčené části (krátký výňatek, ne parafrázi)
   - datum účinnosti znění: `znění účinné od 1. 11. 2026`
   - odkaz: `https://e-sbirka.gov.cz/sb/2006/262/2026-11-01`
   - datum ověření (kdy byl text stažen)
4. Necituj, nevykládej. Pokud odpověď vyžaduje výklad (judikatura, sporný případ), řekni to a doporuč kontrolu HR nebo právníkem.
5. Pokud údaj nelze ověřit, **neuváděj ho jako platné právo**. Napiš, co ověřit, kde (citace a odkaz) a proč se to nepodařilo.

## Postup

Skript je v kořeni pluginu: `scripts/esbirka.py` (dvě úrovně nad složkou tohoto skillu; v Claude Code `${CLAUDE_PLUGIN_ROOT}/scripts/esbirka.py`). Potřebuje jen Python 3.

1. **Najdi předpis** v `reference/predpisy.json` (číslo, paragrafy, rozpracovaná tvrzení).
2. **Zjisti aktuální znění:**
   ```bash
   python3 scripts/esbirka.py aktualni 262/2006
   ```
   Pozor: datum `0000-00-00` v adrese e-Sbírky vrací původní znění z roku 2006, ne aktuální. Skript se vždy ptá k dnešnímu datu.
3. **Porovnej se snímkem** `reference/pravni-snimek.json`:
   - shodné datum znění → použij text ze snímku;
   - jiné datum → stáhni paragrafy znovu a upozorni: „Zákon se od posledního ověření změnil (snímek: X, e-Sbírka: Y). Zkontroluj.“
4. **Stáhni paragrafy** (skript stránkuje fragmenty a vybírá je podle ELI; prosté webové načtení stránku zákoníku práce ořízne):
   ```bash
   python3 scripts/esbirka.py --cache /tmp/esbirka paragrafy 262/2006 35 52 316
   ```
5. **Předpis EU:**
   ```bash
   python3 scripts/esbirka.py eurlex 32016R0679 22
   ```
6. **Odpověz** ve formátu níže.

Návratové kódy skriptu: `0` OK, `1` změna znění nebo paragraf nenalezen, `2` zdroj nedostupný, `3` neočekávaný formát (rozhraní `sbr-cache` je neoficiální a může se změnit; spusť s `--ladit` a nahlas to správci pluginu).

## Budoucí znění a údaje vázané na rok

- Má-li tvrzení v `predpisy.json` pole `zmena_od` nebo `poznamka` se změnou od určitého data, a věc se týká doby po tomto datu (nástup, nabídka, benefit na příští rok), uveď obě znění a odkaz na budoucí znění. Budoucí znění načteš přes `paragrafy … --k-datu RRRR-MM-DD`.
- Tvrzení s `plati_od` / `plati_do` (např. minimální mzda pro konkrétní rok) použij jen pro jeho období.
- Předpis se `"zdroj": "esbirka-rucne"` v `predpisy.json` (sdělení MPSV o minimální mzdě) skript nestahuje, takže ve snímku nemá text. Jeho tvrzení se stavem `overeno` jsou ověřená ručně z e-Sbírky: uveď text tvrzení, odkaz a datum z pole `overeno` a označ ho jako ověřený, ne jako neověřený.
- Datum ověření ber jen z pole `overeno` tvrzení nebo `vytvoreno` ve snímku, nikdy z paměti nebo z konverzace.

## Když e-Sbírka neodpovídá

- Je-li ve snímku text: použij ho a napiš „Ověřeno k {datum ověření} ze snímku; aktuálnost teď nešlo potvrdit, e-Sbírka nebyla dostupná.“
- Je-li snímek prázdný (`"stav": "neovereno"`): **právní údaj neuváděj**. Vypiš citaci a odkaz, ať si to uživatel ověří sám, a upozorni, že plugin nemá přístup na `e-sbirka.gov.cz` (v Cowork musí admin povolit doménu).
- Nikdy nedoplňuj chybějící text z paměti, ani „orientačně“.

## Formát výstupu

```markdown
**§ 35 odst. 1 zákona č. 262/2006 Sb., zákoník práce**
> „{doslovný výňatek}“

Znění účinné od 1. 11. 2026 · ověřeno 10. 12. 2026 · [e-Sbírka](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01)
ELI: /eli/cz/sb/2006/262/2026-11-01/…/par_35
```

Na konec každé odpovědi s právním údajem připoj: „Nejde o právní radu. Sporné případy konzultuj s HR nebo právníkem.“

## Údržba snímku

- Obnova celého snímku: `python3 scripts/esbirka.py snimek` (zapíše `reference/pravni-snimek.json`).
- Měsíční kontrola, zda se něco změnilo: `python3 scripts/esbirka.py zkontroluj`.
- Tvrzení v `predpisy.json` se stavem `neovereno` po ověření přepni na `overeno`, nebo oprav text podle e-Sbírky. Při rozporu platí e-Sbírka.
