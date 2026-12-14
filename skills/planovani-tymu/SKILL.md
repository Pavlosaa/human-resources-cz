---
name: planovani-tymu
description: Plánování počtu lidí, organizační struktury a týmů včetně nákladů na zaměstnance v Kč s odvody zaměstnavatele. Použij při „plán headcountu“, „struktura týmu“, „reorganizace“, „koho nabrat dál“, nebo když uživatel řeší velikost týmů, linie řízení či rozpočet na lidi.
---

# Plánování organizace

Převzato z původního pluginu, doplněno o české náklady. Pravidla: `../../reference/cz-hr-pravidla.md`.

U skupiny firem plánuj za jednu firmu (cz-hr-pravidla.md, oddíl 1). Plán přes víc firem jen na výslovnou žádost: každá role patří konkrétní firmě a náklady sčítej po firmách, protože zaměstnavatelem je vždy firma (`zp-7-zamestnavatel`).

## Rozměry plánu

- **Počet lidí**: kolik, v jakých rolích, kdy
- **Struktura**: linie řízení, rozpětí řízení, hranice týmů
- **Pořadí**: které nábory jsou nejdůležitější
- **Rozpočet**: náklady na lidi a kompromisy

## Orientační hodnoty zdravé organizace

Jde o manažerskou praxi, ne o právní normu.

| Metrika | Zdravé rozpětí | Varování |
|---|---|---|
| Rozpětí řízení | 5–8 přímých podřízených | < 3 nebo > 12 |
| Počet úrovní | 4–6 pro 500 lidí | mnoho = pomalé rozhodování |
| Poměr specialistů a manažerů | 6:1 až 10:1 | < 4:1 = příliš mnoho manažerů |
| Velikost týmu | 5–9 lidí | < 4 osaměle, > 12 těžko řiditelné |

## Náklady v ČR

- Počítej s **hrubou měsíční mzdou v Kč** a **celkovou cenou práce** = mzda + odvody zaměstnavatele na sociální a zdravotní pojištění. Sazbu odvodů zjisti přes `pravni-overeni` (`odvody-33-8`, zákony 589/1992 Sb. a 592/1992 Sb.); bez ní plán náklady podhodnotí.
- Rozliš formy vztahu (HPP, DPP, DPČ): u dohod se odvody řídí jinými pravidly, ověř přes `pravni-overeni` (`zp-74-77` a pojistné zákony).
- Pokud ověření selže, uveď náklady jen jako hrubé mzdy a výslovně napiš, že odvody nejsou započtené.

## Výstup

Textová organizační schémata, plán náboru s náklady (mzda, odvody s citací, celkem za měsíc a rok) a pořadí náborů. Upozorni na strukturální problémy (jediný nositel know-how, příliš mnoho řízení).

> Nejde o právní radu. Sazby odvodů jsou citovány z e-Sbírky k uvedenému datu.
