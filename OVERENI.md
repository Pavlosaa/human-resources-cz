# Ověření právních údajů z analýzy proti e-Sbírce

**Stav k 10. 12. 2026: české předpisy ověřeny ve znění od 1. 11. 2026 (snímek 10. 12. 2026), předpisy EU ověřeny z Cellaru.**

- Zdroj: e-Sbírka, zákon č. 262/2006 Sb., zákoník práce, znění účinné od **1. 11. 2026**: https://e-sbirka.gov.cz/sb/2006/262/2026-11-01 (první ověření 27. 10. 2026 proti znění od 29. 8. 2026, viz oddíly níže).
- Texty paragrafů: `reference/pravni-snimek.json` (vygenerováno `scripts/esbirka.py snimek` 10. 12. 2026).
- Analýza: [HR plugin od Anthropicu: použitelnost v CZ/CEE](https://claude.ai/artifact/5qzpvkCTuz35hu53WrXKTq) (27. 10. 2026). Při rozporu platí e-Sbírka.

## Rozdíly analýzy proti e-Sbírce

| § | Analýza tvrdí | e-Sbírka (znění od 29. 8. 2026) | Výsledek |
|---|---|---|---|
| [§ 52 písm. f) a g)](https://e-sbirka.gov.cz/sb/2006/262/2026-08-29#par_52) | Výpověď pro neuspokojivé výsledky je § 52 **písm. g)**; písemná výzva v posledních 12 měsících a přiměřená lhůta | Neuspokojivé pracovní výsledky jsou **písm. f)**: výpověď „jen jestliže byl zaměstnavatelem v době posledních 12 měsíců písemně vyzván k jejich odstranění a zaměstnanec je v přiměřené době neodstranil“. Písm. g) je porušení povinností (u soustavného méně závažného porušování písemné upozornění na možnost výpovědi v posledních **6 měsících**). | **Chyba v analýze**: špatné písmeno. Opraveno v `hodnoceni-vykonu`, `README.md` a `predpisy.json` (`zp-52f`). |
| [§ 103](https://e-sbirka.gov.cz/sb/2006/262/2026-08-29#par_103) | Školení **BOZP a PO** první den | § 103 odst. 2: školení o předpisech **BOZP** „při nástupu zaměstnance do práce“ (a dále při změně zařazení, druhu práce, technologie…). Požární ochrana v § 103 není. | **Nepřesné**: PO patří do jiného předpisu (neověřeno), „první den“ zákon neříká. Opraveno v `nastup`. |
| [§ 316 odst. 4](https://e-sbirka.gov.cz/sb/2006/262/2026-08-29#par_316) | Nesmí **zjišťovat** těhotenství, rodinné a majetkové poměry, sexuální orientaci, původ, odbory, politické strany, náboženství, bezúhonnost (**pokud ji nevyžaduje povaha práce nebo zákon**) | Nesmí **vyžadovat** informace bezprostředně nesouvisející s výkonem práce, zejména a) těhotenství, b) rodinné a majetkové poměry, c) sexuální orientace, d) původ, e) členství v odborové organizaci, f) členství v politických stranách nebo hnutích, g) **příslušnost k církvi nebo náboženské společnosti**, h) trestněprávní bezúhonnost. Výjimka (věcný důvod v povaze práce a přiměřenost, nebo zákon) platí pro **a), b) i h)**, nikdy pro c) až g). Zákaz platí i pro získávání přes třetí osoby. | **Nepřesné**: výjimka se netýká jen bezúhonnosti; chybí zákaz přes třetí osoby. Výčet sedí. |
| [§ 317](https://e-sbirka.gov.cz/sb/2006/262/2026-08-29#par_317), [§ 190a](https://e-sbirka.gov.cz/sb/2006/262/2026-08-29#par_190a) | Home office podle § 317: písemná dohoda, **paušál** na náklady | § 317 odst. 1: práce na dálku jen na základě písemné dohody (výjimka: nařízení na základě opatření orgánu veřejné moci, odst. 3). Náhrada nákladů a paušál jsou v **§ 190a**: prokázané náklady nebo paušál za každou započatou hodinu, je-li písemně sjednán nebo stanoven vnitřním předpisem; náhradu lze předem písemně vyloučit (odst. 2). | **Nepřesné**: paušál není v § 317, ale v § 190a, a není automatický. `predpisy.json` a skilly odkazují na oba paragrafy. |
| [§ 213](https://e-sbirka.gov.cz/sb/2006/262/2026-08-29#par_213), [§ 212](https://e-sbirka.gov.cz/sb/2006/262/2026-08-29#par_212) | K § 213 nic konkrétního (jen „5. týden dovolené“ jako benefit) | § 213: nárok na dovolenou za kalendářní rok (52 týdnů práce) a poměrnou část (alespoň 4 týdny). Výměra je v § 212: **nejméně 4 týdny**, 5 týdnů povinně jen u zaměstnavatelů podle § 109 odst. 3. | **Souhlasí**: u soukromé firmy je 5. týden benefit. Výměra je v § 212, ne § 213. |
| [§ 35](https://e-sbirka.gov.cz/sb/2006/262/2026-08-29#par_35) | Zkušební doba max. 4 měsíce, u vedoucích 8 měsíců, písemně | Odst. 2: nejvýše 4 měsíce po sobě jdoucí ode dne vzniku pracovního poměru, u vedoucího zaměstnance 8 měsíců; odst. 1: sjednat nejpozději v den vzniku, písemně. Navíc: u doby určité max. polovina sjednané doby (odst. 3), prodloužení o dny překážek a dovolené (odst. 5). | **Souhlasí** (analýza neuvádí odst. 3 a 5). |
| [§ 34](https://e-sbirka.gov.cz/sb/2006/262/2026-08-29#par_34) | Smlouva: druh práce, místo výkonu, den nástupu | Odst. 1 písm. a) až c) shodně; odst. 2: smlouva musí být uzavřena písemně. | **Souhlasí**. |
| [§ 37](https://e-sbirka.gov.cz/sb/2006/262/2026-08-29#par_37) | Informace o obsahu pracovního poměru | Písemná informace o údajích podle odst. 1 písm. a) až k), pokud nejsou ve smlouvě, **nejpozději do 7 dnů** od vzniku pracovního poměru; při nástupu seznámení s pracovním řádem, BOZP, kolektivní smlouvou a vnitřními předpisy (odst. 5). | **Souhlasí** (analýza neuvádí lhůtu 7 dnů). |

Ověřeno i mimo seznam: § 51 (výpovědní doba běží ode dne doručení, nejméně 2 měsíce) a § 113 odst. 4 (písemný mzdový výměr před začátkem výkonu práce, pokud údaje nejsou ve smlouvě) souhlasí s analýzou. Antidiskriminační zákon 198/2009 Sb., § 2 odst. 3 (znění od 1. 1. 2018): výčet důvodů souhlasí, navíc státní příslušnost (vztahy podle předpisů EU) a těhotenství, mateřství, otcovství a pohlavní identifikace jako diskriminace z důvodu pohlaví (odst. 4).

## Výběrové řízení na dodavatele (skill `vyberove-rizeni-dodavatel`, doplněno 27. 10. 2026)

Ověřeno v e-Sbírce a uloženo ve snímku (stav `overeno` v `predpisy.json`):

| Ustanovení | Znění účinné od | Odkaz |
|---|---|---|
| § 2430, § 2586, § 2587 zákona č. 89/2012 Sb. (příkazní smlouva, smlouva o dílo) | 1. 1. 2026 | https://e-sbirka.gov.cz/sb/2012/89/2026-01-01 |
| § 58, § 61 zákona č. 121/2000 Sb. (zaměstnanecké dílo, dílo na objednávku) | 1. 7. 2025 | https://e-sbirka.gov.cz/sb/2000/121/2025-07-01 |

Ve snímku jsou ověřené i § 2 a § 3 zákoníku práce a § 5 písm. e), § 139 a § 140 zákona č. 435/2004 Sb. (závislá a nelegální práce); žádný skill je teď nepoužívá.

## Zahájení náboru (skill `zahajeni-naboru`, doplněno 31. 10. 2026)

Ověřeno v e-Sbírce a uloženo ve snímku (stav `overeno` v `predpisy.json`):

| Ustanovení | Znění účinné od | Odkaz |
|---|---|---|
| § 4 zákona č. 435/2004 Sb. (rovné zacházení a zákaz diskriminace při uplatňování práva na zaměstnání) | 1. 7. 2026 | https://e-sbirka.gov.cz/sb/2004/435/2026-07-01 |
| § 12 zákona č. 435/2004 Sb. (zákaz diskriminačních nabídek zaměstnání; údaje, které nesmí zaměstnavatel při výběru vyžadovat) | 1. 7. 2026 | https://e-sbirka.gov.cz/sb/2004/435/2026-07-01 |

Snímek obnoven 31. 10. 2026; znění ostatních českých předpisů se proti 27. 10. 2026 nezměnilo.

## Nástup zaměstnance (verze 0.5.0, ověřeno 3. 11. 2026)

Ověřeno v e-Sbírce a uloženo ve snímku (stav `overeno` v `predpisy.json`). Nahrazuje chybné tvrzení `prihlaska-8-dni` („přihláška na ČSSZ do 8 dnů od nástupu“).

| Ustanovení | Znění účinné od | Odkaz |
|---|---|---|
| § 3 a § 19 zákona č. 323/2025 Sb. (jednotné měsíční hlášení: kdo je zaměstnanec, přihlášení do evidence před nástupem, částečné přihlášení, nenastoupení) | 1. 7. 2026 | https://e-sbirka.gov.cz/sb/2025/323/2026-07-01 |
| § 10 zákona č. 48/1997 Sb. (oznámení nástupu zdravotní pojišťovně) | 1. 10. 2026 | https://e-sbirka.gov.cz/sb/1997/48/2026-10-01 |
| § 94 zákona č. 187/2006 Sb. (oznámení nástupu ČSSZ přihlášením podle zákona o JMHZ) | 1. 7. 2026 | https://e-sbirka.gov.cz/sb/2006/187/2026-07-01 |
| § 59 zákona č. 373/2011 Sb. (vstupní prohlídka uchazeče, úhrada) | 1. 1. 2026 | https://e-sbirka.gov.cz/sb/2011/373/2026-01-01 |
| § 37 zákona č. 258/2000 Sb. (kategorizace prací) | 12. 6. 2026 | https://e-sbirka.gov.cz/sb/2000/258/2026-06-12 |

Snímek obnoven 3. 11. 2026; znění ostatních českých předpisů se proti 31. 10. 2026 nezměnilo.

## Obnova snímku na znění od 1. 11. 2026 (verze 0.6.5, 10. 12. 2026)

`esbirka.py zkontroluj` hlásil u devíti předpisů novější znění, než bylo ve snímku z 3. 11. 2026. Snímek jsem obnovil (`esbirka.py snimek`) a texty všech 40 sledovaných paragrafů porovnal se starým snímkem: **žádný text se nezměnil**. Změnila se jen data znění, ELI a odkazy; u § 59 zákona č. 373/2011 Sb. a § 94 zákona č. 187/2006 Sb. přibyla v citaci novela č. 197/2026 Sb. U 23 tvrzení se stavem `overeno` v `predpisy.json` je teď datum znění a odkaz na verzi od 1. 11. 2026.

| Předpis | Znění ve snímku 3. 11. 2026 | Znění nyní |
|---|---|---|
| 262/2006 Sb., zákoník práce | 29. 8. 2026 | [1. 11. 2026](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01) |
| 110/2019 Sb., zpracování osobních údajů | 1. 8. 2025 | [1. 11. 2026](https://e-sbirka.gov.cz/sb/2019/110/2026-11-01) |
| 373/2011 Sb., specifické zdravotní služby | 1. 1. 2026 | [1. 11. 2026](https://e-sbirka.gov.cz/sb/2011/373/2026-11-01) |
| 258/2000 Sb., ochrana veřejného zdraví | 12. 6. 2026 | [1. 11. 2026](https://e-sbirka.gov.cz/sb/2000/258/2026-11-01) |
| 589/1992 Sb., pojistné na sociální zabezpečení | 1. 7. 2026 | [1. 11. 2026](https://e-sbirka.gov.cz/sb/1992/589/2026-11-01) |
| 592/1992 Sb., pojistné na zdravotní pojištění | 27. 5. 2026 | [1. 11. 2026](https://e-sbirka.gov.cz/sb/1992/592/2026-11-01) |
| 48/1997 Sb., veřejné zdravotní pojištění | 1. 10. 2026 | [1. 11. 2026](https://e-sbirka.gov.cz/sb/1997/48/2026-11-01) |
| 187/2006 Sb., nemocenské pojištění | 1. 7. 2026 | [1. 11. 2026](https://e-sbirka.gov.cz/sb/2006/187/2026-11-01) |
| 323/2025 Sb., jednotné měsíční hlášení | 1. 7. 2026 | [1. 11. 2026](https://e-sbirka.gov.cz/sb/2025/323/2026-11-01) |

Tabulka rozdílů výše (z 27. 10. 2026) odkazuje na znění od 29. 8. 2026; její závěry platí i pro znění od 1. 11. 2026.

## Předpisy EU (verze 0.6.5, ověřeno 10. 12. 2026)

EUR-Lex (`eur-lex.europa.eu`) vrací automatizovaným klientům HTTP 202 s prázdným tělem a hlavičkou `x-amzn-waf-action: challenge` (ochrana AWS WAF). Neobcházíme ji. Texty jsou z Cellaru Úřadu pro publikace (`publications.europa.eu/resource/celex/…`, český XHTML), což je úložiště, ze kterého EUR-Lex čerpá, pod stejným číslem CELEX. Cellar jako rovnocenný zdroj schválil Pavel 10. 12. 2026. Texty jsou ve snímku (`scripts/esbirka.py snimek --jen-eu`), odkazy vedou na EUR-Lex. Konsolidovaná znění jsou informativní; datum použitelnosti AI Act pro přílohu III je ověřené i v závazném znění nařízení (EU) 2026/1744 v Úředním věstníku.

| Tvrzení | Ustanovení a znění | Výsledek |
|---|---|---|
| `gdpr-9` Rasa a etnický původ jsou zvláštní kategorie | [GDPR čl. 9 odst. 1 a 2](https://eur-lex.europa.eu/legal-content/CS/TXT/?uri=CELEX:02016R0679-20160504), konsolidace 02016R0679-20160504 (s opravou C2) | **Souhlasí.** Zákaz zpracování s výjimkami odst. 2, pro HR hlavně písm. b) (pracovní právo) a a) (výslovný souhlas). |
| `gdpr-22` Zákaz rozhodování výhradně automatizovaně s právními účinky | GDPR čl. 22 | **Upřesněno.** Je to právo nebýt předmětem takového rozhodnutí, týká se i rozhodnutí, která se osoby „obdobným způsobem významně dotýkají“. Výjimky: smlouva, právní předpis, výslovný souhlas; u smlouvy a souhlasu nejméně právo na lidský zásah, vyjádřit názor a napadnout rozhodnutí. |
| `ai-priloha-iii-4` AI pro nábor, výběr, hodnocení a propouštění je vysoce riziková; povinnosti od 2. 12. 2027 | [AI Act příloha III bod 4, čl. 6 odst. 2 a 3, čl. 113 písm. c) bod i)](https://eur-lex.europa.eu/legal-content/CS/TXT/?uri=CELEX:02024R1689-20260727), konsolidace 02024R1689-20260727; [nařízení (EU) 2026/1744](https://eur-lex.europa.eu/legal-content/CS/TXT/?uri=CELEX:32026R1744) | **Souhlasí.** Bod 4 a) nábor a výběr (cílené inzeráty, třídění žádostí, hodnocení uchazečů), b) podmínky, povýšení, ukončení, přidělování úkolů, sledování a hodnocení výkonu. Výjimky čl. 6 odst. 3 neplatí při profilování. |
| `ai-4` AI gramotnost platí již nyní | AI Act čl. 4 a čl. 113 písm. a) | **Upřesněno.** Platí od 2. 2. 2025, ale po omnibusu jen „přijímají opatření na podporu zlepšení gramotnosti“, bez povinnosti zaručit konkrétní úroveň. |
| `sm-transpozice` Lhůta pro transpozici 7. 6. 2026 | [směrnice 2023/970 čl. 34](https://eur-lex.europa.eu/legal-content/CS/TXT/?uri=CELEX:32023L0970) (původní znění z Úředního věstníku, česká konsolidace v Cellaru není) | **Souhlasí.** |
| `sm-5` Informace o nástupní mzdě nebo rozpětí před pohovorem | směrnice 2023/970 čl. 5 | **Souhlasí a doplněno**: „například v inzerátu, před pohovorem nebo jiným způsobem“; navíc zákaz ptát se na historii odměňování (odst. 2) a genderově neutrální inzeráty (odst. 3). |

Česká transpozice směrnice 2023/970: v zákoníku práce ve znění účinném od 1. 11. 2026 (e-Sbírka) jsme 10. 12. 2026 nenašli ustanovení o rozpětí mzdy pro uchazeče ani o historii odměňování. Jiný transpoziční předpis jsme nehledali. Skilly ji dál uvádějí jako připravovanou povinnost.

## Zbylé české údaje (verze 0.6.5, ověřeno 10. 12. 2026)

| Tvrzení | Ustanovení | Výsledek |
|---|---|---|
| `zp-74-77` Limity a podmínky DPP a DPČ | [§ 74–77 ZP](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01) | **Doplněno**: DPP nejvýše 300 h/rok u zaměstnavatele, DPČ v průměru nejvýše polovina týdenní pracovní doby (posuzuje se nejdéle za 52 týdnů), písemná forma, rozvrh směn 3 dny předem. |
| `zp-mlcenlivost-mzda` Zákaz mlčenlivosti o vlastní mzdě od 1. 6. 2025 | [§ 346a ZP](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_346a) | **Souhlasí, širší**: zaměstnavatel nesmí omezovat nakládání s informacemi o výši a struktuře mzdy. Ve znění od 1. 1. 2025 není, ve znění od 1. 6. 2025 je. |
| `zp-smluvni-pokuta` Smluvní pokuta jen v zákonem stanovených případech | [§ 346d odst. 7 ZP](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_346d) | **Souhlasí.** |
| `odvody-33-8` Odvody zaměstnavatele 33,8 % | [§ 7 odst. 1 písm. a) z. 589/1992](https://e-sbirka.gov.cz/sb/1992/589/2026-11-01), [§ 2 odst. 1 z. 592/1992](https://e-sbirka.gov.cz/sb/1992/592/2026-11-01), [§ 9 odst. 2 z. 48/1997](https://e-sbirka.gov.cz/sb/1997/48/2026-11-01) | **Souhlasí** (24,8 % + 2/3 z 13,5 %) pro běžné zaměstnance; vyšší sazby u rizikového zaměstnání, záchranářů a hasičů podniku. Slevy, minimální vyměřovací základ a odvody z DPP neověřeny. |
| `zdp-6-9-benefity` Limit benefitů polovina průměrné mzdy | [§ 6 odst. 9 písm. d) ZDP](https://e-sbirka.gov.cz/sb/1992/586/2026-08-01) | **Souhlasí do 31. 12. 2026.** [Od 1. 1. 2027](https://e-sbirka.gov.cz/sb/1992/586/2027-01-01) limit u bodu 2 odpadá, rekreace a zájezd mají samostatný limit 20 000 Kč za rok, společenské akce jsou osvobozené, jen jsou-li obvyklé a přiměřené. |
| `zam-informacni-karta` Informační povinnost u občanů EU a cizinců | [§ 87, 88, 102 z. 435/2004](https://e-sbirka.gov.cz/sb/2004/435/2026-07-01) | **Upřesněno**: hlášení nástupu a skončení krajské pobočce ÚP přes JMHZ; u cizinců s povolením či kartou i nenastoupení (10, resp. 45 dnů) a předčasné skončení (10 dnů); evidence a kopie dokladů o pobytu po dobu zaměstnání a 3 roky. „Informační karta“ jako pojem zákon nepoužívá. |
| `minimalni-mzda` | § 111 ZP, [sdělení MPSV 356/2025 Sb.](https://e-sbirka.gov.cz/sb/2025/356), [171/2026 Sb.](https://e-sbirka.gov.cz/sb/2026/171) | **Doplněno**: minimální mzdu od 2025 vyhlašuje MPSV sdělením, ne nařízení vlády. 2026: 22 400 Kč / 134,40 Kč za hodinu; 2027: 24 900 Kč / 148,30 Kč. Sdělení skript neumí stáhnout (cesta bez data), ověřeno přímo v sbr-cache e-Sbírky. |

Kontrola budoucího znění od 1. 1. 2027 (vše sledované): mění se jen § 316 odst. 4 ZP (nové písm. i) záznam v evidenci pro práci s dětmi) a § 6 ZDP (benefity, viz výše). Ostatní sledované paragrafy zákoníku práce, § 7 zákona 589/1992 Sb. a § 87, 88, 102 zákona 435/2004 Sb. zůstávají beze změny.

## Skupina firem (verze 0.8.0, ověřeno 10. 12. 2026)

Nová tvrzení pro pravidlo „Zaměstnavatel případu“ a skilly pro skupinu firem. Snímek obnoven 10. 12. 2026; texty dříve sledovaných ustanovení beze změny, přibyly jen tyto čtyři.

| Tvrzení | Ustanovení | Výsledek |
|---|---|---|
| `zp-7-zamestnavatel` Zaměstnavatelem je konkrétní osoba | [§ 7 ZP](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_7), znění od 1. 11. 2026 | „Zaměstnavatelem je osoba, pro kterou se fyzická osoba zavázala k výkonu závislé práce v základním pracovněprávním vztahu.“ |
| `zp-43a-pridel` Dočasné přidělení k jinému zaměstnavateli | [§ 43a ZP](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_43a), znění od 1. 11. 2026 | Nejdříve po 6 měsících pracovního poměru (odst. 1), bez úplaty (odst. 2), písemně s povinnými údaji (odst. 3), mzdu platí přidělující (odst. 5), podmínky ne horší (odst. 6), konec a výpověď 15 dnů (odst. 7), ne agenturní zaměstnávání (odst. 8). |
| `zp-305-vnitrni` Vnitřní předpis zavazuje jen svého zaměstnavatele | [§ 305 odst. 2–3 ZP](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_305), znění od 1. 11. 2026 | „Vnitřní předpis je závazný pro zaměstnavatele a pro všechny jeho zaměstnance.“ |
| `sm-9-zpravy` Prahy pro zprávy o rozdílech v odměňování | [čl. 9 odst. 2–4 směrnice 2023/970](https://eur-lex.europa.eu/legal-content/CS/TXT/?uri=CELEX:32023L0970) (Cellar, Úřední věstník) | 250+ pracovníků do 7. 6. 2027 a ročně; 150–249 do 7. 6. 2027 a po třech letech; 100–149 do 7. 6. 2031 a po třech letech. Práh je u zaměstnavatele. |
| `sm-19-jediny-zdroj` Srovnání přes „jediný zdroj“ odměňování | [čl. 19 odst. 1–2 směrnice 2023/970](https://eur-lex.europa.eu/legal-content/CS/TXT/?uri=CELEX:32023L0970) (Cellar, Úřední věstník) | Srovnání stejné práce „se neomezuje na situace, kdy ženy a muži pracují pro stejného zaměstnavatele, ale je rozšířeno na jediný zdroj, který stanoví podmínky odměňování“. |

Výklad pro skupinu firem (který skill na co reaguje) je v cz-hr-pravidla.md, oddíl 1; není to právní posudek. Zda a jak smějí firmy skupiny sdílet uchazeče a jestli je sdílené HR zpracovatelem, nebo jsou firmy společnými správci (čl. 26 GDPR), plugin nerozhoduje.

## Co zůstává neověřené

- V `reference/predpisy.json` žádné tvrzení se stavem `neovereno` k 10. 12. 2026.
- Česká transpozice směrnice 2023/970 mimo zákoník práce nehledána.
- Novela zákoníku práce (sněmovní tisk 300, navrhovaná účinnost 1. 1. 2027, mj. zrušení § 112) podle e-Sbírky k 10. 12. 2026 nevyšla (§ 112 ve znění od 1. 1. 2027 dál platí); až vyjde, obnovit snímek.

## Jak ověření zopakovat

```bash
cd human-resources-cz
python3 scripts/esbirka.py zkontroluj          # změnilo se znění proti snímku?
python3 scripts/esbirka.py --cache /tmp/esbirka snimek
python3 scripts/esbirka.py snimek --jen-eu    # jen předpisy EU (EUR-Lex, záložně Cellar)
```
