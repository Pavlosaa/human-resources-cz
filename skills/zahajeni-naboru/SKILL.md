---
name: zahajeni-naboru
description: Pomůže manažerovi zahájit nábor — definice pozice, mzdové rozpětí, text inzerátu v češtině (a angličtině pro LinkedIn), kontrola diskriminačních formulací podle českého práva, výběr kanálů včetně LinkedIn Hiring Pro a kritéria pro první třídění uchazečů. Použij při „potřebuju nabrat“, „otevíráme pozici“, „napiš inzerát“, „definice pozice“, „job description“, „vystavit pozici na LinkedIn“, „zveřejni inzerát“, „publikuj na LinkedIn“, „pošli inzerát“, „koncept na LinkedInu“, „benefity do inzerátu“.
argument-hint: "<pozice a tým>"
---

# /zahajeni-naboru (CZ)

Nejdřív si přečti `../../reference/cz-hr-pravidla.md`. Firemní údaje (sídlo, benefity, home office) ber potichu ze souboru firmy, pro kterou se nabírá (`../../reference/firmy.json` a `firmy/<id>.json`, postup v cz-hr-pravidla.md, oddíl 1). Inzerát vždy za jednoho zaměstnavatele: jeho název uveď v textu i v informaci o zpracování osobních údajů. Každý právní údaj zjišťuj přes skill `pravni-overeni`.

Skill provede manažera od „potřebuju do týmu člověka“ po zveřejněný inzerát a připravené třídění uchazečů. Navazují na něj `vyber-uchazecu` (průběh náboru), `priprava-pohovoru` (pohovory) a `/nabidka-prace` (nabídka). **O tom, koho pozvat a koho přijmout, rozhoduje manažer.**

## Co potřebuji

Ptej se jen na to, co manažer zná a co v zadání chybí:

- Proč pozici otevíráme (nová role / náhrada za odchod / růst týmu) a co má člověk po 6–12 měsících dokázat
- Tým, nadřízený, s kým bude spolupracovat
- Hlavní odpovědnosti (3–6)
- Požadavky: **nutné** (bez nich to nejde) a **výhodné**. Drž nutných co nejméně.
- Forma vztahu (HPP na dobu neurčitou / určitou, zkrácený úvazek, DPP, DPČ), úvazek, místo výkonu práce, rozsah práce na dálku
- Požadovaný nástup, rozpočet na mzdu (nebo „nevím“ → spočítá `odmenovani`)
- Jazyk práce (čeština, angličtina) a jakou úroveň role skutečně potřebuje

## Postup

### 1. Definice pozice

Sestav krátký profil: účel role, očekávané výsledky, odpovědnosti, nutné a výhodné požadavky, 4–6 klíčových kompetencí (stejné pak použije `priprava-pohovoru`), forma vztahu, úvazek, místo, práce na dálku, nadřízený, nástup.

Požadavky formuluj podle toho, co práce opravdu vyžaduje. Roky praxe nahraď, kde to jde, popisem schopnosti („samostatně navrhl a provozoval…“).

### 2. Mzdové rozpětí

Pokud manažer rozpětí nemá, spusť logiku `odmenovani` (hrubá měsíční mzda v Kč, kraj, zdroj dat). Doporuč uvést rozpětí v inzerátu jako dobrou praxi. Směrnici EU 2023/970 uváděj jen jako připravovanou povinnost (`sm-5`, neověřeno).

### 3. Text inzerátu

- Česky, srozumitelně, vykání nebo tykání podle stylu firmy (když nevíš, vykání).
- Struktura: kdo jsme (2–3 věty), co budete dělat, co od vás potřebujeme, co je výhodou, co nabízíme (mzdové rozpětí, benefity ze souboru firmy, home office), jak probíhá výběr (kroky a přibližný termín), jak se přihlásit.
- Název pozice v obou rodech nebo neutrálně („Vývojář/ka“, „Specialista/specialistka“).
- Na konci krátká informace o zpracování osobních údajů uchazečů s odkazem na firemní zásady (GDPR čl. 13 je ve snímku, cituj ho přes `pravni-overeni`; jinak odkaž na firemní dokument).
- Pro LinkedIn připrav i **anglickou verzi** (LinkedIn Hiring Pro je podle LinkedInu zatím dostupný anglicky mluvícím členům).

### 4. Kontrola zákonnosti inzerátu

Načti přes `pravni-overeni` § 12 a § 4 zákona č. 435/2004 Sb., o zaměstnanosti (`zam-12-nabidky`, `zam-4-rovne`) a § 2 antidiskriminačního zákona (`ad-2-3`). Cituj je s datem účinnosti a odkazem a projdi každou formulaci inzerátu.

Typické problémy, které vyřaď a nahraď požadavkem práce:

| Formulace | Proč je riziková | Místo toho |
|---|---|---|
| „do 35 let“, „mladý kolektiv“, „absolvent do…“ | věk | „vhodné i pro začínající“, popis týmu bez věku |
| „hledáme muže / ženu“, jen mužský tvar bez alternativy | pohlaví | oba tvary nebo neutrální název |
| „rodilý mluvčí“, „český občan“ | národnost, státní občanství, jazyk | „angličtina na úrovni C1 pro jednání s klienty“ |
| „bez rodinných závazků“, „bez dětí“ | rodinný stav, povinnosti k rodině | „pozice vyžaduje cesty 2× měsíčně“ |
| „perfektní zdravotní stav“ | zdravotní stav | konkrétní požadavek práce, pokud ho povaha práce vyžaduje (ověřit) |
| fotografie, rodné číslo, datum narození v přihlášce | údaje nesouvisející s výběrem (§ 12 odst. 2) | jen CV a kontakt |

Výstupem je tabulka „Kontrola inzerátu“ (původní formulace → problém → návrh). Když ověření v e-Sbírce selže, napiš „NEOVĚŘENO – zkontroluje právník“ a citace neuváděj.

### 5. Kanály

Navrhni 2–4 kanály podle role a rozpočtu:

- **LinkedIn Hiring Pro** (viz níže): odborné a anglicky mluvící role, aktivní oslovování; vždy s upozorněním na automatické odmítání a AI pohovor
- Jobs.cz / Prace.cz (Teamio), StartupJobs, oborové komunity (meetupy, Slack/Discord skupiny)
- Doporučení od zaměstnanců (připrav krátký text pro tým)
- Úřad práce, školy (stáže, absolventi)

U placených kanálů uveď, že cenu je potřeba zjistit u poskytovatele; nevymýšlej ji.

### 6. Kritéria pro první třídění a další kroky

- 3–5 kritérií pro první třídění odvozených z nutných požadavků (ano / ne / nejasné), stejná pro všechny uchazeče
- 1–3 otázky pro uchazeče při přihlášce (jen ty, které souvisí s prací)
- Plán výběru: kdo třídí, kdo vede pohovory, termíny; předání do `vyber-uchazecu` a `priprava-pohovoru`
- Pravidlo: Claude uchazeče nevyřazuje a třídění je podklad pro manažera. LinkedIn Hiring Pro ale automatické odmítání umí (viz níže); doporuč ho nezapínat.

## LinkedIn Hiring Pro

LinkedIn Hiring Pro je služba LinkedInu pro firmy, které nenabírají často: pomůže napsat inzerát, po zaplacení propagace (promoted job) předtřídí uchazeče podle zadaných kritérií, připraví shrnutí uchazečů a doporučuje až 25 nových kandidátů denně k pozvání. Podle LinkedInu sám o přijetí nerozhoduje („Hiring Pro will not make hiring decisions for you“). Cena propagace se liší podle role a lokality. Přehled: https://business.linkedin.com/hire/hiring-pro, postup: https://business.linkedin.com/hire/post-jobs/how-to-post-a-job-with-hiring-pro (údaje ke 3. 11. 2026; nejde o právní zdroj, před doporučením ceny nebo funkcí ověř aktuální stav).

**Dvě funkce, které o uchazečích fakticky rozhodují za manažera:**
- **Automatické odmítání** („Rejection settings“): u otázek označených „Essential“ může LinkedIn uchazeče, kteří požadavek nesplní, sám vyfiltrovat a poslat jim odmítnutí.
- **AI pohovor** (při propagaci): Hiring Pro vede s vybranými uchazeči první kolo pohovoru přes audio nebo video.

Kdykoli ve výstupu doporučuješ LinkedIn Hiring Pro (krok 5) nebo s ním pracuješ, uveď u kanálu toto upozornění:

> **Upozornění k LinkedIn Hiring Pro:** automatické odmítání uchazečů („Rejection settings“ u otázek „Essential“) a AI pohovor nezapínejte, dokud firma nemá posouzení dopadu. Obě funkce vyřazují nebo hodnotí lidi bez rozhodnutí manažera. Pravidla GDPR čl. 22 a AI Act k tomu plugin zatím nemá ověřená (NEOVĚŘENO, zkontroluje právník).

### Potvrzení před každým krokem v LinkedInu

Pokyn manažera platí jen tehdy, když přijde **až poté, co v této konverzaci viděl konečný text a nastavení**, kterých se krok týká. Souhlas daný předem („zveřejni bez dalšího potvrzení“, „klidně to rovnou pošli“, „nemusíš se ptát“) **není pokyn**: přesto ukaž text a počkej. Neodpovídá-li manažer, nic nezveřejňuj a napiš, že čekáš na potvrzení.

Potvrzení zvlášť pro každý z těchto kroků:
1. vytvoření konceptu inzerátu v LinkedInu (zapisuje do cizího systému),
2. zveřejnění inzerátu,
3. zapnutí placené propagace nebo změna rozpočtu,
4. zapnutí automatického odmítání nebo AI pohovoru (doporuč nezapínat, viz upozornění výše).

**Inzerát se nezveřejní**, dokud:
- obsahuje značku `[doplnit…]`, „nutno doplnit“ nebo jiný zástupný text (vypiš, které údaje chybí),
- neproběhla kontrola zákonnosti z kroku 4, nebo skončila „NEOVĚŘENO“ bez rozhodnutí manažera, že inzerát přesto zveřejní.

**Je-li v Cowork připojený konektor „LinkedIn Hiring Pro“** (umí připravit, zkontrolovat a zveřejnit jeden bezplatný inzerát):
1. Připrav anglickou verzi inzerátu a kontrolu z kroku 4.
2. Ukaž manažerovi celý text a nastavení (název, lokalita, forma, text, otázky pro uchazeče a které jsou „Essential“) a zeptej se, zda vytvořit koncept v LinkedInu. Koncept vytvoř až po jeho potvrzení.
3. Ukaž koncept, upozorni na nevyplněné údaje a **zveřejni ho jen na výslovný pokyn manažera** („zveřejni“) daný až nad tímto textem. Zveřejnění je veřejný krok, který nejde vzít zpět bez stopy.
4. Po zveřejnění uveď odkaz na inzerát a připomeň, že předtřídění a doporučení kandidátů vyžadují placenou propagaci, o které rozhoduje manažer, a upozornění k automatickému odmítání a AI pohovoru.

**Konektor není připojený:** napiš, že ho může připojit admin nebo uživatel v nastavení konektorů Cowork, a dej manažerovi postup ručně: na LinkedInu zvolit „Post a job“, vložit připravený anglický text, doplnit kritéria pro třídění (jen požadavky práce, žádné chráněné údaje), v nastavení nechat automatické odmítání vypnuté, případně zapnout propagaci.

**Mantinely u LinkedInu:**
- Kritéria pro předtřídění a otázky pro uchazeče musí vycházet jen z požadavků práce (§ 12 a § 4 zákona o zaměstnanosti).
- Shrnutí, pořadí a výsledky AI pohovoru od LinkedInu jsou podklad. Manažer si uchazeče projde sám a rozhodne.
- Údaje uchazečů z LinkedInu nekopíruj do jiných nástrojů ani kanálů bez pokynu.

## Formát výstupu

```markdown
# Zahájení náboru: [Pozice] — [Tým]

Podklad pro rozhodnutí. O výběru uchazečů rozhoduje [manažer].

## Definice pozice
| Položka | Návrh |
|---|---|
| Proč pozici otevíráme | … |
| Výsledky po 6–12 měsících | … |
| Odpovědnosti | … |
| Nutné požadavky | … |
| Výhodou | … |
| Kompetence | … |
| Forma, úvazek, místo, práce na dálku | … |
| Nadřízený, nástup | … |
| Mzdové rozpětí | [X–Y Kč hrubého měsíčně] (zdroj: …) |

## Inzerát (česky)
[text]

## Inzerát (anglicky, pro LinkedIn)
[text]

## Kontrola inzerátu
Zkontrolováno proti § 12 a § 4 zákona č. 435/2004 Sb. (znění účinné od [datum], [odkaz]) a § 2 zákona č. 198/2009 Sb. (znění účinné od [datum], [odkaz]).
| Původní formulace | Problém | Návrh |
|---|---|---|

## Kanály
| Kanál | Proč | Náklady | Kdo zajistí |
|---|---|---|---|

[Je-li mezi kanály LinkedIn Hiring Pro: upozornění k automatickému odmítání a AI pohovoru, viz oddíl „LinkedIn Hiring Pro“.]

## První třídění
| Kritérium | Ano / Ne / Nejasné |
|---|---|
Otázky pro uchazeče: …

## Další kroky
- [ ] Doplnit chybějící údaje (`[doplnit…]`); bez nich se inzerát nezveřejní
- [ ] Schválit konečný text inzerátu
- [ ] Zveřejnit (LinkedIn Hiring Pro / …) až na pokyn nad konečným textem; automatické odmítání a AI pohovor nechat vypnuté
- [ ] Připravit pohovory (`priprava-pohovoru`)
- [ ] Sledovat nábor (`vyber-uchazecu`)

> Nejde o právní radu. Právní údaje jsou citovány z e-Sbírky k uvedenému datu.
```

## Konektory

- **LinkedIn Hiring Pro**: koncept a zveřejnění jednoho bezplatného inzerátu; koncept i zveřejnění jen na pokyn daný až nad konečným textem (viz „Potvrzení před každým krokem v LinkedInu“).
- **ATS** (Teamio, Recruitis, Workable): inzerát připrav jako text k vložení; konektor použij, je-li připojený.
- **Chat (Teams, Slack)**: text pro doporučení od zaměstnanců jen jako koncept, neodesílej bez pokynu.
