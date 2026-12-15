# human-resources-cz

Obecný HR plugin pro české firmy v Cowork, postavený na pluginu [Human Resources od Anthropicu](https://github.com/anthropics/knowledge-work-plugins/tree/main/human-resources) (v1.3.0, Apache 2.0). Česká varianta: české právo a praxe, Kč, čeština.

**Stav: 0.8.1.** Právní snímek z e-Sbírky ze dne 10. 12. 2026 (zákoník práce ve znění účinném od 1. 11. 2026). Předpisy EU (GDPR, AI Act ve znění nařízení 2026/1744, směrnice 2023/970) ověřeny 10. 12. 2026 z Cellaru Úřadu pro publikace, protože EUR-Lex automatické stažení blokuje. Viz [OVERENI.md](OVERENI.md).

## Upozornění

Plugin je komunitní projekt, ne profesionální produkt. Vznikl z praxe a pro praxi, napsal ho autor, který není právník ani HR specialista, a velkou část textu skillů vytvořil jazykový model. Je ve vývojové verzi 0.x: testovaný jen v omezeném rozsahu, v reálném provozu ověřený málo a čekají ho další opravy a ladění.

Co z toho plyne pro použití:

- Výstupy jsou podklady a koncepty. Než je použiješ vůči zaměstnanci nebo uchazeči (smlouva, nabídka, odmítnutí, hodnocení, výpověď), zkontroluje je člověk, a u právních otázek HR, mzdová účetní nebo právník.
- Citace předpisů pochází z e-Sbírky a EUR-Lex ke dni uvedenému v [OVERENI.md](OVERENI.md). Zákony se mění, plugin to pozná jen při novém ověření.
- Plugin nedává právní rady a nenahrazuje odborníka. Za rozhodnutí o lidech i za soulad s předpisy (zákoník práce, GDPR, AI Act) odpovídá firma, která plugin používá.
- Plugin je poskytován „tak, jak je“, bez jakékoli záruky a bez odpovědnosti autora za škodu, v rozsahu podle oddílů 7 a 8 [licence Apache 2.0](LICENSE).

Projekt nemá podporu, helpdesk ani garantovanou dobu odpovědi a autor neřeší problémy s konkrétním nasazením. Kdo plugin použije, dělá to na vlastní odpovědnost; když něco nefunguje tak, jak potřebuješ, můžeš si ho podle licence upravit ve vlastní kopii.

## Kde začít

| Kdo jsi | Co děláš | Čti |
|---|---|---|
| Manažer nebo HR, plugin používáš | Nic neinstaluješ ani nenastavuješ. Plugin ti do Cowork přidá admin vaší firmy, ty jen popíšeš situaci nebo napíšeš `/` a vybereš skill. | [MANUAL.md](MANUAL.md) |
| Zavádíš plugin ve své firmě (admin Cowork, IT) | Z tohoto repozitáře si sestavíš balíček `.plugin` s údaji své firmy a nahraješ ho do Cowork. | [Nasazení ve firmě](#nasazení-ve-firmě) |
| Upravuješ plugin nebo přispíváš | Měníš skilly, pravidla nebo ověřené předpisy, pouštíš testy a posíláš pull request. | [CONTRIBUTING.md](CONTRIBUTING.md), [Právní předpisy](#právní-předpisy-jen-e-sbírka-a-eur-lex), [Sestavení](#sestavení), [Údržba](#údržba) |

Jak to do sebe zapadá: repozitář je obecný plugin bez údajů konkrétní firmy (firemní údaje v něm jsou `[doplnit: …]`). Údaje firmy (benefity, kontakty, případně vlastní manuál a NOTICE) patří do jedné složky se `skupina.json`; vzory jsou v [`nasazeni/`](nasazeni/). Skript [`sestaveni/sestav.py`](sestaveni/sestav.py) z obojího sestaví soubor `human-resources-cz-<firma>.plugin`, který nahraješ do Cowork. Každá firma si balíček sestavuje sama.

## Co plugin dělá

| Skill | Co dělá | Změna proti originálu |
|---|---|---|
| `/zahajeni-naboru` | Definice pozice, mzdové rozpětí, inzerát (CZ + EN), kontrola diskriminačních formulací, kanály vč. LinkedIn Hiring Pro, první třídění | nové |
| `/nabidka-prace` | Nabídka + kostra pracovní smlouvy, mzdového výměru a informace o obsahu pracovního poměru | přepsáno |
| `/nastup` | Plán nástupu se zákonnými povinnostmi (prohlídka, BOZP, ČSSZ, ZP, GDPR, cizinci) | přepsáno |
| `/odmenovani` | Mzdy v Kč podle kraje, pásma, gender pay gap, transparentnost | přepsáno |
| `/priprava-pohovoru` | Strukturovaný pohovor + kontrola zakázaných otázek | doplněno |
| `/hodnoceni-vykonu` | Hodnocení, kalibrace; upozornění k § 52 písm. f), zákaz skrytého sledování | doplněno |
| `/personalni-report` | Stav, fluktuace, rovnost (jen pohlaví a věk), GDPR | doplněno |
| `/firemni-pravidla` | Firemní směrnice a CZ benefity | doplněno |
| `/planovani-tymu` | Struktura a náklady včetně odvodů | převzato + odvody |
| `/vyber-uchazecu` | Fáze a metriky náboru | převzato + GDPR |
| `/vyberove-rizeni-dodavatel` | Malé výběrové řízení na dodavatele služeb: poptávka, kritéria, srovnání nabídek, záznam o výběru, kostra smlouvy | nové |
| `/pravni-overeni` | Načtení předpisu z e-Sbírky / EUR-Lex s citací | nové |

**Hlídač HR kroků** (`hooks/`): pravidla pluginu platí i tehdy, když se skill nespustí (uživatel nenapíše lomítko). U HR zadání (uchazeč, pohovor, inzerát, nábor, nástup…) přidá do konverzace pět vět pravidel a doporučí skill. Před odesláním nebo zveřejněním přes konektor (e-mail, Teams, Slack, LinkedIn, pozvánka v kalendáři) se zeptá uživatele, když jde o HR krok: nástroj LinkedInu, HR konverzace nebo HR slova v textu zprávy. Čtení a koncepty zpráv nehlídá, mimo HR mlčí. Potřebuje `sh` (macOS, Linux; Claude Code na Windows s Git Bash); bez něj hlídač neběží. Běží v Claude Code, v Projektech a v Cowork, když plugin rozdá admin organizace (ověřeno 4. 11. 2026). U pluginu nahraného jen do vlastního účtu se v Cowork na desktopu v testu 4. 11. 2026 nespustil; v cloudové relaci Cowork běží i tak (ověřeno 10. 12. 2026), desktop to znovu ověřen není. Kde hlídač neběží, chrání výchozí potvrzení odesílání u konektorů a pravidla ve skillech, které se bez lomítka načítají díky spouštěčům v popisech. Podrobnosti v [CONNECTORS.md](CONNECTORS.md).

## Co plugin nedělá

- Nedává právní rady a nevykládá zákony. Cituje je.
- Nerozhoduje o lidech (nábor, hodnocení, odměny, výpověď). Připravuje podklady.
- Nebere zákony z Notion, SharePointu, Drive, webu ani z paměti modelu.
- Nesbírá zvláštní kategorie osobních údajů.

## Právní předpisy: jen e-Sbírka a EUR-Lex

- `reference/predpisy.json`: které předpisy a paragrafy plugin potřebuje a které údaje z analýzy čekají na ověření.
- `reference/pravni-snimek.json`: texty paragrafů stažené z e-Sbírky s datem znění a datem ověření.
- `scripts/esbirka.py`: stáhne aktuální znění, stránkuje fragmenty a vybere paragrafy podle ELI (prosté webové načtení zákoník práce ořízne asi za § 20).

```bash
python3 scripts/esbirka.py aktualni 262/2006            # datum aktuálního znění
python3 scripts/esbirka.py paragrafy 262/2006 35 316    # text paragrafů
python3 scripts/esbirka.py snimek                       # obnoví pravni-snimek.json
python3 scripts/esbirka.py zkontroluj                   # změnil se zákon?
python3 scripts/esbirka.py eurlex 32016R0679 22         # článek GDPR z EUR-Lex (záložně z Cellaru)
python3 scripts/esbirka.py snimek --jen-eu              # obnoví ve snímku jen předpisy EU
python3 -m unittest discover -s tests                   # offline testy
```

Skript používá neoficiální rozhraní `e-sbirka.gov.cz/sbr-cache/…`, které funguje bez registrace, ale může se změnit. Oficiální REST API vyžaduje registraci přes datovou schránku MV (ID `6bnaawp`).

## Nasazení ve firmě

Potřebuješ Python 3 (stačí standardní knihovna) a přístup admina ke Cowork vaší organizace. Kroky 1 až 3 umí udělat i Claude: otevři repozitář v Claude Code nebo Cowork a zadej mu je.

1. Naklonuj repozitář (`git clone`) nebo si ho stáhni jako ZIP.
2. Zkopíruj vzor, který se vaší firmě nejvíc podobá: [`nasazeni/priklad-s-hr/`](nasazeni/priklad-s-hr/) (jedna firma s HR oddělením), [`nasazeni/priklad-bez-hr/`](nasazeni/priklad-bez-hr/) (jedna firma bez HR oddělení, HR věci řeší vedení s externí mzdovou účetní a právníkem) nebo [`nasazeni/priklad-skupina/`](nasazeni/priklad-skupina/) (skupina firem se sdíleným HR) do nové složky, třeba `nasazeni/nase-firma/`, a vyplň v ní `skupina.json` (položky popisuje [Nastavení firmy](#nastavení-firmy-a-skupiny-firem)). Co nevíš, nech `null`; plugin pak ve výstupech napíše `[doplnit: …]`. Volitelně do složky přidej vlastní `MANUAL.md` (nahradí obecný manuál) a `NOTICE` (držitel práv vašeho balíčku). Konfiguraci s interními údaji do veřejného forku necommituj; složka může ležet i mimo repozitář.
3. Ověř a sestav balíček:
   ```bash
   python3 sestaveni/sestav.py --konfigurace nasazeni/nase-firma --jen-over   # kontrola, vypíše nastavení každé firmy
   python3 sestaveni/sestav.py --konfigurace nasazeni/nase-firma              # vznikne dist/human-resources-cz-nase-firma.plugin
   ```
   Jen na vyzkoušení stačí `python3 sestaveni/sestav.py` bez konfigurace: obecný balíček `dist/human-resources-cz.plugin` s `[doplnit: …]` místo firemních údajů.
4. V Cowork otevři Organization settings → Plugins & skills, zvol Add → Upload a plugin, nahraj soubor a nastav, kterým lidem se plugin rozdá. Nasazuj přes organizaci, ne jen do vlastního účtu: jen tak je zajištěné, že běží hlídač HR kroků (viz [CONNECTORS.md](CONNECTORS.md)).
5. Povol síťový přístup na `e-sbirka.gov.cz`, `eur-lex.europa.eu` a `publications.europa.eu`. Bez nich plugin funguje dál, právní údaje ale čte jen ze snímku v balíčku (ověřený k datu uvedenému nahoře ve Stavu) a aktuálnost nepotvrdí.
6. U odesílacích nástrojů konektorů (e-mail, Teams, Slack, LinkedIn) nech nastavené „vždy se ptát“.
7. Lidem, kterým plugin rozdáš, pošli manuál. Je v balíčku jako `MANUAL.md`.

Novou verzi nasadíš stejně: stáhni aktuální repozitář, sestav balíček ze své složky znovu (krok 3) a nahraj ho (krok 4). Starou verzi předem neodebírej. Cowork uloží balíček se stejným názvem jako novou verzi téhož pluginu a starší nechá v historii verzí ([návod Anthropicu](https://support.claude.com/en/articles/13837433-manage-cowork-plugins-for-your-organization)). Pokud jsi někdy vrátil starší verzi (Revert to this version), lidé na ní zůstanou i po nahrání nové, dokud novou neoznačíš Make this the current version.

Obecnou verzi bez firemních údajů jde v Claude Code (2.1.275 a novější) nainstalovat přímo z repozitáře, bez sestavování:

```
/plugin install human-resources-cz --marketplace Pavlosaa/human-resources-cz
```

## Nastavení firmy a skupiny firem

Tento oddíl popisuje údaje v `skupina.json` pro toho, kdo plugin ve firmě zavádí; další oddíly jsou pro údržbu pluginu. Firemní údaje jsou v balíčku ve dvou místech: `reference/firmy.json` je rejstřík firem (id, název, IČO, aliasy) a `reference/firmy/<id>.json` úplné nastavení jedné firmy. V repozitáři jsou oba soubory **neutrální** (jedna firma, všechny údaje `null`); `reference/firmy/firma.json` slouží jako šablona položek. Uživatelé (manažeři) nic nenastavují.

Obsah nastavení firmy: název, IČO, aliasy, právní forma, sídlo, počet zaměstnanců, zda má firma HR oddělení (`hrOddeleni`), kolektivní smlouva, dovolená v týdnech, stravování, penzijní příspěvek, home office a paušál, další benefity, podíly, zda skupina určuje mzdy jednotně (`jednotneOdmenovani`), zda si firmy smějí předávat uchazeče (`sdileniUchazecu`), kontakty (HR, vedení, mzdová účetní, právník, BOZP, pracovnělékařské služby) a umístění firemních směrnic.

Konfigurace firmy nebo skupiny je `skupina.json` ve vlastní složce (vzory v [`nasazeni/`](nasazeni/)):

| Část | Obsah |
|---|---|
| `skupina` | Název skupiny, u jedné firmy `null` |
| `autor` | Volitelně autor balíčku pro `plugin.json`; bez něj zůstane autor obecné verze |
| `spolecne` | Hodnoty sdílené firmami skupiny: `hrOddeleni`, `kontakty`, `mena`, `dovolenaTydny`, `stravovani`, `penzijniPrispevekKc`, `homeOffice`, `dalsiBenefity`, `podily`, `jednotneOdmenovani`, `sdileniUchazecu` (smějí si firmy předávat uchazeče; vyplnit až po posouzení právním oddělením skupiny) |
| `firmy` | Seznam firem; každá má povinné `id` (malá písmena bez diakritiky, číslice, pomlčky) a `firma` (název). Jen u firmy smějí být `ico`, `aliasy`, `pravniForma`, `sidlo`, `pocetZamestnancu`, `kolektivniSmlouva` a `smernice` (vnitřní předpis zavazuje jen firmu, která ho vydala, § 305 odst. 3 ZP) |

Hodnota firmy přepíše společnou hodnotu, u `kontakty` a `homeOffice` po jednotlivých položkách. `null` nebo prázdný seznam u firmy znamená „převezmi společnou hodnotu“; firma, která benefit nemá, ho zapíše jako `false` nebo `0`. Zástupný název firmy piš v hranatých závorkách, např. `[doplnit: název 2. firmy]`. Starší `firma.json` (jedna firma, do verze 0.7.x) skript dál přijme a převede.

`hrOddeleni` řídí, komu plugin posílá schvalování a eskalace:

| Hodnota | Kam plugin odkazuje u „HR“ |
|---|---|
| `true` | Na HR oddělení (`kontakty.hr`), sporné právní věci na HR a právníka |
| `false` | Na vedení, právníka a mzdovou účetní podle kontaktů |
| `null` | „HR oddělení, pokud ho firma má, jinak vedení nebo právník“ a upozorní, že údaj chybí |

Skilly čtou soubory potichu. Při jedné firmě se na firmu neptají. Při více firmách určí zaměstnavatele případu z textu (název, alias, IČO), při nejistotě se jednou zeptají, čtou jen soubor té firmy a zaměstnavatele uvedou v hlavičce dokumentu (cz-hr-pravidla.md, oddíl 1). Chybějící údaj (`null`) nechají ve výstupu jako `[doplnit: …]` a na konci uvedou, co chybělo.

## Sestavení

Balíček vždy sestavuj skriptem, nikdy nezipuj pracovní složku ručně:

```bash
python3 sestaveni/sestav.py                                                   # obecný balíček bez firemních údajů
python3 sestaveni/sestav.py --konfigurace nasazeni/<složka>                    # balíček pro firmu nebo skupinu
python3 sestaveni/sestav.py --konfigurace <složka> --jen-over                  # ověří konfiguraci a vypíše nastavení firem
python3 -m unittest discover -s tests                                         # testy
```

Skript ověří konfiguraci proti šabloně (neznámé a špatně zadané položky, duplicitní `id`, název nebo alias u dvou firem, IČO jinak než 8 číslic, položky jen pro firmu ve `spolecne` jsou chyba), pro každou firmu sloučí její údaje se společnými, sestaví balíček v dočasné složce bez testů a sestavovacích skriptů, vloží rejstřík, soubory firem a případný `MANUAL.md` a zkontroluje, že v balíčku není název firmy z jiné konfigurace v `nasazeni/`. Výsledek uloží do `dist/` (složka není v gitu). Jedna skupina = jeden balíček.

Nová firma: postup je v [Nasazení ve firmě](#nasazení-ve-firmě), krok 1. Interní směrnice, osobní kontakty a jiné citlivé údaje do konfigurace v repozitáři nepatří; u takových firem drž konfiguraci v samostatném soukromém repozitáři a předej skriptu cestu k ní.

## Údržba

- Měsíčně `esbirka.py zkontroluj` (stačí metadata). Když hlásí změnu, obnov snímek `esbirka.py snimek`, nech ho zkontrolovat (viz OVERENI.md) a sestav nové balíčky.
- Hlídat českou transpozici směrnice 2023/970 a AI Act pro HR.
- Změny zapisovat do [CHANGELOG.md](CHANGELOG.md).
- Pravidla pro pull requesty jsou v [CONTRIBUTING.md](CONTRIBUTING.md).

## Changelog

Historie verzí je v [CHANGELOG.md](CHANGELOG.md).

## Licence

Apache License 2.0, viz `LICENSE` a `NOTICE`.
