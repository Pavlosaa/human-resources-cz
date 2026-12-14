---
name: vyber-uchazecu
description: Sledování a řízení náborového procesu od oslovení po přijetí nabídky, včetně metrik a pravidel pro údaje uchazečů (GDPR). Použij při „stav náboru“, „pipeline kandidátů“, „kolik máme uchazečů“, „vyber uchazeče“, „odmítni uchazeče“, „vyřaď“, „koho pozvat“, „koho přijmout“, „pošli odmítnutí“, „pošli pozvánku“, „odpověz uchazečům“, nebo když uživatel řeší vyhledávání, výběr, odmítnutí, pohovory a nabídky.
---

# Náborový proces

Převzato z původního pluginu, doplněno o české mantinely. Pravidla: `../../reference/cz-hr-pravidla.md`.

## Fáze

| Fáze | Popis | Hlavní kroky |
|---|---|---|
| Zahájení | Definice pozice, inzerát, kanály | Skill `zahajeni-naboru` |
| Oslovení | Vyhledán a osloven | Osobní oslovení, informace o zpracování údajů |
| Screening | Telefon / video | Základní shoda |
| Pohovor | Osobně nebo panel | Strukturované hodnocení (skill `priprava-pohovoru`) |
| Debrief | Rozhodnutí týmu | Kalibrace zpětné vazby; rozhoduje člověk |
| Nabídka | Předání nabídky | Mzda a podmínky (skill `nabidka-prace`) |
| Přijato | Nabídka přijata | Předání do `nastup` |

## Metriky

- **Rychlost**: dny ve fázi
- **Konverze**: úbytek mezi fázemi
- **Účinnost zdrojů**: které kanály přinášejí nástupy (LinkedIn, Jobs.cz/Teamio, doporučení…)
- **Míra přijetí nabídek**
- **Doba obsazení**: od otevření pozice po přijetí nabídky

## Mantinely

- **Údaje uchazečů**: zpracovávej jen potřebné. Dobu uchovávání údajů neúspěšných uchazečů ber z firemní směrnice (praxe bývá 3–6 měsíců, déle jen se souhlasem); není-li směrnice, upozorni na to. Právní základ ověř přes `pravni-overeni` (GDPR čl. 5, 6, 13; zákon 110/2019 Sb.).
- **Zakázané otázky** a diskriminace: viz `priprava-pohovoru` (§ 316 odst. 4 ZP, zákon 198/2009 Sb.).
- **Informace o mzdě uchazeči**: směrnice 2023/970 (zatím netransponováno, `sm-5`). Doporuč uvádět rozpětí mzdy v inzerátu nebo před vyjednáváním jako dobrou praxi.
- **Skupina firem**: uchazeč patří k firmě, u které se hlásil (cz-hr-pravidla.md, oddíl 1); ta je správcem jeho údajů. Jiné firmě skupiny ho nabídni nebo jeho údaje předej, jen když soubor firmy, u které se hlásil (správce), má `sdileniUchazecu: true`; nastavení cílové firmy o tom nerozhoduje (sdílení posoudilo právní oddělení skupiny a admin ho povolil v konfiguraci). Při `false` nebo `null` to nenabízej; na žádost uživatele vysvětli, že sdílení uchazečů ve skupině musí nejdřív posoudit právník a povolit admin.
- **Rozhodnutí**: Claude neřadí ani nevyřazuje uchazeče automaticky; připravuje přehledy pro člověka.

## Konektory

ATS (Teamio, Recruitis, Workable, LinkedIn): je-li připojen, načti stav uchazečů; jinak pracuj s exportem.
