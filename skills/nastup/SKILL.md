---
name: nastup
description: Připraví plán nástupu nového zaměstnance v ČR včetně zákonných povinností zaměstnavatele (vstupní prohlídka, BOZP, přihlášky na ČSSZ a zdravotní pojišťovnu, GDPR, cizinci). Použij, když se blíží den nástupu, sestavujeme checklist před nástupem, program prvního dne a týdne nebo cíle na 30/60/90 dní.
argument-hint: "<jméno a pozice nového kolegy>"
---

# /nastup (CZ)

Nejdřív si přečti `../../reference/cz-hr-pravidla.md`. Lhůty a povinnosti zjišťuj přes `pravni-overeni`; z paměti je neuváděj.

## Co potřebuji

- Jméno, pozice, tým, nadřízený, den nástupu
- Forma vztahu (HPP, DPP, DPČ) a úvazek
- Státní občanství: ČR / jiný stát EU / mimo EU
- **Kategorie práce** (1.–4., podle zákona o ochraně veřejného zdraví), zda jde o rizikovou práci, práci v noci nebo činnost se stanovenou zdravotní způsobilostí (např. řízení vozidla). Zeptej se na to dřív, než napíšeš cokoli o vstupní prohlídce. Když to manažer neví, kategorii nedomýšlej: nech `[doplnit: kategorie práce]` a prohlídku uveď jako podmíněnou.
- Práce na dálku ano/ne
- U skupiny firem: ke které firmě nastupuje (zaměstnavatel podle `cz-hr-pravidla.md`, oddíl 1)

## Zákonné povinnosti k ověření (`pravni-overeni`)

| Povinnost | `predpisy.json` |
|---|---|
| Vstupní lékařská prohlídka: kdy je povinná, kdo ji hradí | `zsz-vstupni`, `zsz-vstupni-uhrada` (§ 59 zákona 373/2011 Sb.), kategorie `ozvz-kategorie` (§ 37 zákona 258/2000 Sb.), vyhl. 79/2013 Sb. |
| Školení BOZP, zákaz práce bez zdravotní způsobilosti | `zp-103` (§ 103 ZP), zákon 309/2006 Sb. |
| Informace o obsahu pracovního poměru | `zp-37` (§ 37 ZP) |
| Přihláška na ČSSZ (evidence zaměstnanců) **před nástupem**, i u DPP a DPČ | `jmhz-prihlaska-pred-nastupem`, `jmhz-castecne-prihlaseni`, `jmhz-zamestnanec`, `jmhz-nenastoupil` (§ 3, § 19 zákona 323/2025 Sb.), `np-94-oznameni` (§ 94 zákona 187/2006 Sb.) |
| Oznámení nástupu zdravotní pojišťovně | `zp-oznameni-nastupu` (§ 10 zákona 48/1997 Sb.) |
| Cizinci: oprávnění k pobytu a práci, informační povinnost u občanů EU | `zam-informacni-karta` (zákon 435/2004 Sb.) |
| Informace o zpracování osobních údajů | `gdpr` čl. 13 (EUR-Lex) |
| Dohoda o práci na dálku | `zp-317` (§ 317 a § 190a ZP) |

Neověřené lhůty v checklistu označ „lhůtu ověř: {citace, odkaz}“.

## Termíny z data nástupu

Lhůty v checklistu vždy přepočítej na konkrétní data podle zadaného dne nástupu (a podle znění ověřeného přes `pravni-overeni`, ne z paměti). Podle snímku k 3. 11. 2026:

- **Přihláška na ČSSZ:** v okně od 8 dnů před předpokládaným dnem nástupu do okamžiku, kdy zaměstnanec v den nástupu začne pracovat. Je to úkol **před nástupem**, ne po něm. Příklad: nástup 18. 11. 2026 → přihlásit 10.–18. 11. 2026, nejpozději před začátkem práce. Podání den předem je doporučená praxe, ne zákonná lhůta; tak ho i označ.
- **Částečné přihlášení** (jen základní údaje, zbytek do 8 dnů od nástupu) nelze u zahraničního zaměstnance.
- **Zdravotní pojišťovna:** do 8 dnů od nástupu (nástup 18. 11. 2026 → do 26. 11. 2026). U DPP a DPČ do 20. dne měsíce následujícího po měsíci, kdy se zaměstnanec stal plátcem pojistného.
- **Nenastoupil:** oznámit bez zbytečného odkladu, nejpozději do 8 dnů od předpokládaného dne nástupu.

Kdo přihlášku podává, určuje `hrOddeleni` a `kontakty.mzdovaUcetni` v souboru firmy, u které zaměstnanec nastupuje (viz `cz-hr-pravidla.md`, oddíl 1). Když kontakt chybí, napiš „[doplnit: kdo podává přihlášky]“.

## Přesun v rámci skupiny firem

Když zaměstnanec přechází k jiné firmě téže skupiny, jde o jiného zaměstnavatele (`zp-7-zamestnavatel`). Popiš manažerovi dvě cesty a volbu nech na něm, vedení nebo právníkovi:

| Cesta | Co z ní plyne |
|---|---|
| Skončení u dosavadní firmy a nová smlouva u druhé | U nové firmy projdi celý tento plán jako u nového nástupu (přihlášky, prohlídka, BOZP, informace o obsahu pracovního poměru). Skončení u dosavadní firmy řeší její kontakty ze souboru firmy. |
| Dočasné přidělení k druhé firmě (`zp-43a-pridel`, § 43a ZP) | Pracovní poměr u dosavadní firmy trvá a ta dál platí mzdu. Ověř a ocituj podmínky: nejdříve po 6 měsících trvání pracovního poměru, písemná dohoda s povinnými údaji, bez úplaty mezi firmami, podmínky ne horší než u srovnatelného zaměstnance druhé firmy. |

Dohodu o dočasném přidělení připrav jen jako koncept ke kontrole (podle `hrOddeleni` HR, nebo vedení a právník). Čí kontakty a směrnice platí, urči podle firmy, která je zaměstnavatelem.

## Vstupní prohlídka podle kategorie práce

Rozhodni podle odpovědí z „Co potřebuji“ a citace `zsz-vstupni`:

| Situace | Co napsat do checklistu |
|---|---|
| Pracovní poměr, práce 2., 2. rizikové, 3. nebo 4. kategorie, nebo činnost se stanovenou zdravotní způsobilostí | Prohlídka **povinná před vznikem pracovního poměru** |
| DPP nebo DPČ | Povinná jen u **rizikové** práce; jinak podle rozhodnutí zaměstnavatele |
| Práce zařazená zaměstnavatelem do 1. kategorie, bez zvláštní zdravotní způsobilosti | **Není povinná ze zákona**; zaměstnavatel ji může vyžadovat. Když ji nevyžaduje, uchazeč se považuje za způsobilého |
| Kategorie neurčena | Prohlídka **podmíněná**: „povinná, pokud jde o práci 2.–4. kategorie nebo se stanovenou zdravotní způsobilostí; kategorie [doplnit]“ |

Kancelářská práce není sama o sobě 1. kategorie: kategorii určuje zaměstnavatel (2. kategorie) nebo orgán ochrany veřejného zdraví (3. a 4.) podle `ozvz-kategorie`. Když ji manažer neuvede, použij řádek „Kategorie neurčena“.

Vždy připoj úhradu (`zsz-vstupni-uhrada`): hradí uchazeč, zaměstnavatel mu ji proplatí, když s ním uzavře vztah; prohlídku k práci v noci hradí zaměstnavatel vždy. Prohlídku nikdy neuváděj jako „vždy povinnou“.

## Výstup

```markdown
## Plán nástupu: [Jméno] — [Pozice]
**Nástup:** [datum] · **Tým:** [tým] · **Nadřízený:** [jméno] · **Forma:** [HPP/DPP/DPČ]

### Zákonné povinnosti (před nástupem a v den nástupu)
- [ ] Vstupní lékařská prohlídka — [povinná před vznikem poměru / není povinná ze zákona, zaměstnavatel ji [vyžaduje/nevyžaduje] / podmíněná, kategorie [doplnit]] — úhrada podle § 59 odst. 2 — [citace, datum účinnosti, odkaz]
- [ ] Podepsaná pracovní smlouva / dohoda, mzdový výměr
- [ ] Informace o obsahu pracovního poměru — [citace]
- [ ] Školení BOZP při nástupu do práce (§ 103 odst. 2 ZP), záznam o školení — [citace]. Školení PO je v jiném předpisu, ověř zvlášť.
- [ ] **Před nástupem:** přihláška do evidence zaměstnanců ČSSZ — od [datum nástupu − 8 dnů] nejpozději před začátkem práce [datum nástupu] — podává [mzdová účetní / doplnit] — [citace § 19 odst. 1 písm. a) zákona 323/2025 Sb., datum účinnosti, odkaz]
- [ ] Oznámení nástupu zdravotní pojišťovně — do [datum nástupu + 8 dnů] (DPP/DPČ: do 20. dne následujícího měsíce) — [citace § 10 odst. 1 písm. a) zákona 48/1997 Sb.]
- [ ] Informace o zpracování osobních údajů — [GDPR čl. 13, odkaz EUR-Lex]
- [ ] [Cizinec] kontrola oprávnění / informační povinnost vůči úřadu práce — [citace]
- [ ] [Práce na dálku] písemná dohoda — [citace]

### Podklady od zaměstnance
- [ ] Prohlášení poplatníka daně, číslo účtu
- [ ] Zápočtový list od předchozího zaměstnavatele
- [ ] Zdravotní pojišťovna, kontakt pro případ nouze
- [ ] Seznámení s vnitřními předpisy (pracovní řád, směrnice) — potvrzení

### Před nástupem (provozní)
- [ ] Uvítací e-mail s časem, místem a programem prvního dne
- [ ] Účty: M365 / e-mail, Teams, [nástroje pro roli]
- [ ] Notebook a vybavení, přístupová karta
- [ ] Pozvánky do týmových schůzek
- [ ] Buddy: [návrh]

### Den 1
| Čas | Program | S kým |
|---|---|---|
| 9:00 | Přivítání, organizační věci | Nadřízený |
| 9:30 | Školení BOZP (a PO, je-li třeba) | Bezpečnostní technik / HR |
| 10:30 | IT a nástroje | IT / Buddy |
| 11:30 | Představení týmu | Tým |
| 12:00 | Oběd s týmem | Nadřízený + tým |
| 13:30 | Firma, hodnoty, vnitřní předpisy | HR |
| 15:00 | Očekávání role, plán 30/60/90 | Nadřízený |

### Týden 1
- [ ] Povinná školení (BOZP, GDPR, IT bezpečnost)
- [ ] Klíčová dokumentace pro roli
- [ ] 1:1 s členy týmu
- [ ] První malý úkol
- [ ] Kontrolní schůzka na konci týdne

### Cíle 30 / 60 / 90 dní
[2–3 cíle na každé období podle role. Zohledni délku zkušební doby: hodnoticí schůzku naplánuj před jejím koncem.]

### Kontakty
| Kdo | Role | Na co |
|---|---|---|
| [Nadřízený] | Nadřízený | Každodenní vedení |
| [Buddy] | Buddy | Otázky, kultura |
| [IT] | IT | Přístupy, technika |
| [HR] | HR | Smlouva, mzda, benefity |

> Nejde o právní radu. Právní údaje jsou citovány z e-Sbírky / EUR-Lex k uvedenému datu.
```

## Konektory

- **Kalendář (M365)**: pozvánky na den 1 a týden 1 vytvoř jen po potvrzení uživatelem.
- **Znalostní báze (SharePoint, Notion)**: firemní onboarding checklist a směrnice; použij jako základ a doplň chybějící zákonné body.
- **HRIS**: obvykle export; nenahrávej víc osobních údajů, než plán potřebuje.
