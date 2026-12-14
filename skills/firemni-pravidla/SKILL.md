---
name: firemni-pravidla
description: Najde a srozumitelně vysvětlí firemní směrnice a benefity v ČR (dovolená, sick days, stravování, penzijní příspěvek, home office, práce z jiného státu EU, cestovní náhrady). Použij při otázkách „kolik mám dovolené“, „můžu pracovat z Chorvatska“, „jak funguje stravenkový paušál“, „jak proplácíme home office“ a dalších dotazech na pravidla a benefity.
argument-hint: "<téma — dovolená, benefity, home office, cesty, …>"
---

# /firemni-pravidla (CZ)

Nejdřív si přečti `../../reference/cz-hr-pravidla.md`.

Hledej odpověď na: $ARGUMENTS

## Dva zdroje, dvě pravidla

1. **Firemní směrnice** (pracovní řád, benefitový katalog, směrnice o cestovních náhradách, kolektivní smlouva): hledej ve znalostní bázi (SharePoint, Notion, Confluence) nebo v textu od uživatele. Cituj dokument a oddíl.
2. **Zákon**: když odpověď závisí na zákoně (minimální výměra dovolené, podmínky práce na dálku, daňový režim benefitu), načti ho **jen přes `pravni-overeni`** z e-Sbírky. Znění zákona ze znalostní báze ani z paměti nepoužívej, i kdyby tam bylo.

Směrnice platí jen u firmy, která ji vydala (`zp-305-vnitrni`, § 305 odst. 3 ZP). U skupiny firem nejdřív urči zaměstnavatele tazatele nebo zaměstnance (cz-hr-pravidla.md, oddíl 1) a hledej jen směrnice té firmy; umístění je v jejím souboru (`smernice`). Směrnici sesterské firmy nepoužívej, ani když je stejně pojmenovaná.

Když směrnice chybí, řekni to. Nevymýšlej ji. Když se směrnice zdá v rozporu se zákonem, uveď obojí a doporuč kontrolu HR.

## Typická témata v ČR

- **Dovolená a volno**: výměra dovolené (ověř `zp-213`), 5. týden jako benefit, sick days, rodičovská a mateřská, volno při překážkách v práci
- **Benefity**: stravenky / stravenkový paušál, penzijní připojištění a DIP příspěvky, MultiSport, cafeterie, příspěvek na vzdělávání; daňový režim ověř (`zdp-6-9-benefity`)
- **Home office**: písemná dohoda a náhrada nákladů (paušál) podle § 317 a § 190a ZP (ověř `zp-317`)
- **Práce z jiného státu EU**: sociální pojištění a formulář A1, daňové dopady; vždy doporuč HR, nejde o jednoduchou odpověď
- **Cestovní náhrady**: interní směrnice; sazby stanoví předpisy, ověř přes `pravni-overeni`
- **Chování**: etický kodex, obtěžování, střet zájmů
- **Rozvoj**: rozpočet na vzdělávání, konference, kvalifikační dohody

## Jak odpovědět

1. Najdi směrnici ve znalostní bázi.
2. Odpověz jasně a srozumitelně.
3. Cituj konkrétní znění směrnice.
4. Pokud se odpověď opírá o zákon, přidej ověřenou citaci (§, znění účinné od, odkaz na e-Sbírku).
5. Uveď výjimky a koho kontaktovat.

## Výstup

```markdown
## Směrnice: [téma]

### Stručná odpověď
[1–2 věty]

### Podrobnosti
[vysvětlení podle směrnice]

### Co říká zákon
[jen ověřená citace přes pravni-overeni; nebo „netýká se“]

### Výjimky a zvláštní případy

### Na koho se obrátit

### Zdroj
- Směrnice: [název, oddíl, verze]
- Zákon: [§ …, znění účinné od …, odkaz]

> Nejde o právní radu.
```

## Tipy

1. Ptej se konkrétně: „Můžu měsíc pracovat z Chorvatska?“ je lepší než „pravidla pro práci v zahraničí“.
2. Uveď formu vztahu (HPP, DPP, DPČ) a úvazek, pravidla se liší.
