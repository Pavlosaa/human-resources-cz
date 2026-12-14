---
name: odmenovani
description: Analyzuje odměňování v ČR — benchmark mezd v Kč podle kraje, mzdová pásma, compa-ratio, odlehlé hodnoty, rozdíly v odměňování mužů a žen a připravenost na transparentnost odměňování. Použij při otázkách „kolik platit [pozici]“, „je nabídka konkurenceschopná“, „jak nastavit pásma“, nebo když uživatel nahraje mzdová data.
argument-hint: "<pozice, úroveň nebo datová sada>"
---

# /odmenovani (CZ)

Nejdřív si přečti `../../reference/cz-hr-pravidla.md`.

## Co potřebuji

**A. Jedna pozice:** „Kolik platit seniornímu vývojáři v Brně?“ (pozice, úroveň, kraj, velikost firmy, obor)
**B. Mzdová data:** CSV nebo tabulka pásem. Před analýzou požádej o pseudonymizaci (ID místo jmen) a odstranění nepotřebných sloupců.
**C. Podíly a bonusy:** ESOP, virtuální/fantomové podíly, roční bonus.

## Rámec

- **Hrubá měsíční mzda v Kč** (ne roční USD). Volitelně roční přepočet a celková cena práce (odvody přes `pravni-overeni`, `odvody-33-8`).
- Složky: základní mzda, osobní ohodnocení, bonusy, benefity (stravování, penzijní příspěvek, …), podíly.
- Lokalita: Praha / Brno / krajská města / regiony, ne „SF vs. Austin“.
- Minimální mzda jako spodní hranice: ověř přes `pravni-overeni` (`minimalni-mzda`).

## Zdroje dat

- **ISPV (MPSV)** — Informační systém o průměrném výdělku, podle CZ-ISCO a kraje
- **ČSÚ** — průměrné a mediánové mzdy
- Platy.cz, Paylab, mzdové průvodce (Hays, Grafton, Randstad), Mercer TRS u velkých firem
- Data od uživatele
- Pave, Radford, Levels.fyi pro ČR nepoužívej, nemají reprezentativní data.

U každého čísla uveď zdroj, období a omezení (vzorek, kraj, medián vs. průměr). Mzdové průzkumy nejsou právní předpisy; e-Sbírka pro ně není potřeba, ale nesmíš je vydávat za zákonné hodnoty.

## Transparentnost a rovné odměňování

- Spočítej **rozdíl v odměňování mužů a žen** (gender pay gap) v rámci stejné nebo srovnatelné práce, pokud data obsahují pohlaví.
- Upozorni na odlehlé hodnoty bez objektivního důvodu (kritéria: náročnost, odpovědnost, výsledky, praxe).
- Směrnice EU 2023/970: česká transpozice zatím není v e-Sbírce. Uváděj ji jako připravovanou povinnost a ověř přes `pravni-overeni` (EUR-Lex, `smernice-2023-970`). Před každým použitím zkontroluj v e-Sbírce, zda už transpoziční zákon vyšel.
- Skupina firem: rozdíl v odměňování počítej za každou firmu zvlášť. Když soubor firmy má `jednotneOdmenovani: true` (mzdy určuje jeden zdroj pro víc firem), nabídni i srovnání přes firmy skupiny a ocituj `sm-19-jediny-zdroj` (čl. 19 odst. 1 směrnice 2023/970). Když je `null`, napiš, že srovnání může přesáhnout jednu firmu, pokud skupina určuje mzdy jednotně, a že to potvrdí admin nebo vedení.
- Zákaz mlčenlivosti o vlastní mzdě: ověř `zp-mlcenlivost-mzda`.
- Diskriminační důvody (198/2009 Sb.): ověř `ad-2-3`. Do analýzy nezahrnuj zvláštní kategorie osobních údajů.

## Výstup

```markdown
## Analýza odměňování: [Pozice / rozsah]

### Tržní srovnání (hrubá měsíční mzda, Kč)
| Percentil | Základní mzda | Bonusy | Celkem |
|---|---|---|---|
| 25. | [X] | [X] | [X] |
| 50. (medián) | [X] | [X] | [X] |
| 75. | [X] | [X] | [X] |
| 90. | [X] | [X] | [X] |

**Zdroje:** [ISPV 2026/Q2, kraj …; Platy.cz …] · **Omezení:** [vzorek, období]

### Pásma (pokud jsou data)
| ID | Mzda | Min | Střed | Max | Compa-ratio | Poloha |
|---|---|---|---|---|---|---|
| [E-014] | [X Kč] | [X] | [X] | [X] | [0,95] | [pod/v/nad] |

### Rovné odměňování
| Skupina práce | Medián muži | Medián ženy | Rozdíl | Vysvětlení |
|---|---|---|---|---|

### Doporučení
- [konkrétní úpravy pásem nebo mezd]
- [rizika odchodu]
- [příprava na transparentnost: rozpětí v inzerátech, kritéria]

Podklad pro rozhodnutí. O mzdách rozhoduje [role].

> Nejde o právní radu. Právní údaje jsou citovány z e-Sbírky / EUR-Lex k uvedenému datu.
```

## Tipy

1. Vždy uveď kraj a velikost firmy, rozdíly v ČR jsou velké.
2. Porovnávej celkovou odměnu, ne jen základní mzdu.
3. Mzdová data jsou citlivá: pracuj s ID, výsledky nesdílej do kanálů bez pokynu.
