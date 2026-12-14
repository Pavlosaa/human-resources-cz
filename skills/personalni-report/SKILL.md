---
name: personalni-report
description: Připraví personální reporty — stav zaměstnanců, fluktuace, zastoupení podle pohlaví a věku, rozdíly v odměňování mužů a žen, zdraví organizace — s ohledem na GDPR. Použij pro přehled pro vedení, analýzu odchodů po týmech, gender pay gap, rozpětí řízení nebo riziko odchodu.
argument-hint: "<typ reportu — stav, fluktuace, rovnost, zdraví organizace>"
---

# /personalni-report (CZ)

Nejdřív si přečti `../../reference/cz-hr-pravidla.md`.

## Typy reportů

- **Stav zaměstnanců**: podle týmu, lokality, úrovně, délky zaměstnání, formy vztahu (HPP, DPP, DPČ)
- **Fluktuace**: dobrovolná / nedobrovolná, po týmech, trend, odchody ve zkušební době
- **Rovnost**: zastoupení podle pohlaví a věkových skupin, **rozdíl v odměňování mužů a žen**, povýšení
- **Zdraví organizace**: rozpětí řízení, počet úrovní, velikost týmů, riziko odchodu

## Více firem

U skupiny firem dělej report za jednu firmu (cz-hr-pravidla.md, oddíl 1). Souhrn za skupinu jen na výslovnou žádost, s oddílem pro každou firmu a součtem zvlášť. Zákonné prahy (počet zaměstnanců) posuzuj u každé firmy zvlášť (`zp-7-zamestnavatel`, `sm-9-zpravy`).

## Ochrana osobních údajů

- Před analýzou požádej o **pseudonymizovaná data** (ID místo jmen) a jen potřebné sloupce.
- **Nepracuj s rasou, etnickým původem, náboženstvím, zdravím, sexuální orientací ani členstvím v odborech.** Jde o zvláštní kategorie osobních údajů (ověř `gdpr-9`, GDPR čl. 9 na EUR-Lex). US reporting EEO-1 v ČR nepoužívej. Pokud data takové sloupce obsahují, upozorni uživatele a nepoužij je.
- Malé skupiny (méně než 5 osob) nezobrazuj zvlášť, aby nešlo identifikovat jednotlivce.
- Report nesdílej do kanálů bez výslovného pokynu.

## Rozdíl v odměňování mužů a žen

- Spočítej rozdíl mediánu i průměru hrubé mzdy, celkově i po skupinách srovnatelné práce.
- Reportingová povinnost podle směrnice 2023/970 závisí na české transpozici, která zatím není v e-Sbírce. Před uvedením prahů a termínů je ověř přes `pravni-overeni` (`smernice-2023-970`, `sm-9-zpravy`) a zkontroluj, zda už vyšel český zákon. Neověřené prahy (např. počet zaměstnanců) neuváděj jako povinnost.

## Metriky

- **Retence**: míra fluktuace, nechtěné odchody, průměrná délka zaměstnání
- **Rovnost**: zastoupení podle pohlaví a věku, gender pay gap, míra povýšení
- **Angažovanost**: výsledky průzkumů, eNPS, účast
- **Produktivita**: tržby na zaměstnance, doba do plné produktivity

## Výstup

```markdown
## Personální report: [typ] — [datum]

### Shrnutí pro vedení
[2–3 hlavní zjištění]

### Klíčové metriky
| Metrika | Hodnota | Trend |
|---|---|---|

### Podrobná analýza
[tabulky, grafy, komentář]

### Doporučení
- [doporučení podložené daty]

### Metodika
[výpočty, zdroje, omezení; jaké sloupce byly z důvodu GDPR vynechány]

> Nejde o právní radu.
```

## Konektory

- **HRIS**: v ČR obvykle export do CSV (Sloneek, Arnold, Alveno, Vema, Helios, Pohoda, Money).
- **Chat (Teams)**: shrnutí sdílej jen na pokyn a bez osobních údajů.
