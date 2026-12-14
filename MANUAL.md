# Uživatelský manuál: HR plugin (human-resources-cz)

Pro manažery a HR v českých firmách, kteří v Cowork řeší personální věci. Verze pluginu 0.8.1, manuál ke dni 10. 12. 2026.

Plugin pomáhá s náborem, nástupem, hodnocením i odměnami: připraví podklady, dokumenty a ověřené citace zákonů. Manuál je psaný podle situací: najdi tu svou, uvidíš, který skill použít, jak ho zadat, co dostaneš a na co si dát pozor.

Tento manuál je obecný. Firma, která plugin nasazuje, může mít vlastní verzi manuálu s konkrétními rolemi a kontakty.

Plugin je komunitní projekt ve vývojové verzi, ne profesionální nástroj, a jeho autor není právník. Co plugin připraví, ber jako koncept: před použitím vůči zaměstnanci nebo uchazeči ho zkontroluj, u právních otázek s HR nebo právníkem. Plugin je bez záruky a bez podpory, za rozhodnutí o lidech odpovídá firma. S problémy se obracej na admina, který plugin ve vaší firmě nasadil, ne na autora. Podrobnosti v README v části Upozornění.

## Kdo dělá to, co plugin označí „HR“

Skilly občas napíšou „zkontroluje HR“ nebo „konzultuj s HR“. Co to znamená, záleží na tom, jestli má vaše firma HR oddělení. Admin pluginu to nastaví jednou pro každou firmu a plugin pak sám uvádí správnou roli a kontakt.

| Plugin napíše | Firma s HR oddělením | Firma bez HR oddělení |
|---|---|---|
| „Rozhoduje [role]“ | Manažer, u mezd a výpovědí po dohodě s HR | Manažer, u mezd a výpovědí po dohodě s vedením |
| „Zkontroluje HR“ u smlouvy, výměru, dohody | HR, sporné body s právníkem | Manažer projde věcnou stránku, smlouvu před podpisem zkontroluje právník |
| Přihlášky na ČSSZ a pojišťovnu, odvody, daně, benefity | HR nebo mzdová účetní | Mzdová účetní (informuj ji o každém nástupu a odchodu) |
| „Konzultuj s HR nebo právníkem“ u výpovědi, sporů, konkurenční doložky | HR a právník, vždy před tím, než cokoli řekneš zaměstnanci | Vedení a právník, vždy před tím, než cokoli řekneš zaměstnanci |
| Firemní směrnice | Dokumenty ve firemní znalostní bázi, výklad HR | Dokumenty ve firemní znalostní bázi; když směrnice chybí, rozhoduje vedení |

Když admin nenastavil, jestli firma HR oddělení má, plugin píše „HR oddělení, pokud ho firma má, jinak vedení nebo právník“. Kontakty (HR, vedení, mzdová účetní, právník) uvádí přímo ve výstupech, pokud je admin vyplnil.

## Jak plugin spustit

Plugin ti do Cowork přidá admin vaší firmy, sám nic neinstaluješ. Poznáš to tak, že po napsání `/` v Cowork uvidíš mezi příkazy třeba `nastup` nebo `nabidka-prace`. Když je nevidíš, napiš adminovi. Admin je v celém manuálu ten, kdo vám plugin nasadil a vyplnil v něm firemní údaje.

- V Cowork napiš `/` a vyber skill (např. `nabidka-prace`), nebo situaci prostě popiš vlastními slovy. Claude si vhodný skill vybere sám.
- Čím víc konkrétních údajů dáš hned na začátku (pozice, mzda v Kč, den nástupu, forma vztahu), tím méně se bude doptávat.
- Pravidla platí, i když lomítko nenapíšeš. Když se zadání týká náboru nebo zaměstnanců, plugin si je připomene sám.
- Než Claude u HR věci něco odešle nebo zveřejní (e-mail uchazeči, pozvánka na pohovor, zpráva v Teams, inzerát na LinkedInu), Cowork se tě zeptá a hlídač pluginu ještě připojí upozornění na HR krok. Zkontroluj text a adresáta a teprve pak povol. U odesílání e-mailů a zpráv nikdy neklikej na **Always allow**, jinak se Cowork přestane ptát u běžných zpráv.
- Firemní údaje (dovolená v týdnech, stravování, home office, kontakty) nezadáváš ani neměníš. Jsou v pluginu už od admina a plugin je bere sám. Ptá se tě jen na údaje ke konkrétnímu případu (pozice, mzda, den nástupu). Když nějaký firemní údaj chybí, uvidíš ve výstupu `[doplnit: …]` (viz Když něco nefunguje).
- **Víc firem.** Když admin v pluginu nastaví víc firem (třeba skupinu s několika s.r.o.), plugin pozná z tvého zadání, které firmy se případ týká (název, zkratka nebo IČO). Když to z textu nepozná, jednou se zeptá. Dokument začne řádkem „Zaměstnavatel: …“, ten vždy zkontroluj. Benefity, směrnice ani kontakty jiné firmy plugin nepoužije.

### Názvy skillů do verze 0.6.x

Od verze 0.7.0 se skilly jmenují česky. Starý lomítkový příkaz po aktualizaci Cowork nenabídne; bez lomítka se nic nemění.

| Dřív | Teď |
|---|---|
| `/comp-analysis` | `/odmenovani` |
| `/draft-offer` | `/nabidka-prace` |
| `/interview-prep` | `/priprava-pohovoru` |
| `/onboarding` | `/nastup` |
| `/org-planning` | `/planovani-tymu` |
| `/people-report` | `/personalni-report` |
| `/performance-review` | `/hodnoceni-vykonu` |
| `/policy-lookup` | `/firemni-pravidla` |
| `/recruiting-pipeline` | `/vyber-uchazecu` |

## Tři pravidla, která platí vždy

1. **Rozhoduje člověk.** Plugin připravuje podklady, šablony a shrnutí. O přijetí, hodnocení, odměně ani výpovědi nerozhoduje a lidi neřadí do pořadí.
2. **Zákony jen z e-Sbírky** (EU jen z EUR-Lex). Každý právní údaj má citaci §, doslovný výňatek, datum účinnosti a odkaz. Co nejde ověřit, plugin označí „NEOVĚŘENO – doplní HR/právník“ a hodnotu nevyplní; dohledá to HR, právník nebo mzdová účetní. Nejde o právní radu.
3. **Šetrně s osobními údaji.** U tabulek se mzdami nebo hodnocením používej ID místo jmen a jen potřebné sloupce. Plugin nic neposílá do Teams, Slacku ani e-mailem bez výslovného pokynu, který dáš až nad konečným textem a adresátem.

---

## Nábor

### Potřebujeme nabrat nového člověka a nevíme, jak začít

- **Doporučený postup:** skill `/zahajeni-naboru`.
- **Příklad zadání:** „Potřebuju do týmu dalšího backend vývojáře, náhrada za Petra, který odchází v lednu. HPP, Praha, 2 dny home office, nástup co nejdřív.“
- **Co dostaneš:** definici pozice (proč ji otevíráme, výsledky, odpovědnosti, nutné a výhodné požadavky, kompetence), mzdové rozpětí, text inzerátu česky i anglicky, tabulku „Kontrola inzerátu“ s návrhy, kam inzerát dát, kritéria pro první třídění uchazečů a další kroky.
- **Pozor:**
  - Inzerát nesmí mít diskriminační charakter (§ 12 a § 4 zákona o zaměstnanosti). Plugin hlídá třeba věk („do 35 let“), pohlaví, „rodilého mluvčího“ nebo „bez závazků“ a navrhne náhradu.
  - **LinkedIn Hiring Pro:** když je v Cowork připojený konektor LinkedIn Hiring Pro, plugin ti nejdřív ukáže celý text a teprve na tvůj pokyn vytvoří koncept inzerátu přímo v LinkedInu. Zveřejní ho až na tvůj pokyn daný nad konečným textem; souhlas předem („zveřejni bez dalšího potvrzení“) nestačí a inzerát s nevyplněnými údaji (`[doplnit…]`) nezveřejní. Předtřídění uchazečů a doporučení kandidátů od LinkedInu vyžadují placenou propagaci a jsou jen podklad; koho pozvat, rozhoduješ ty.
  - **Pozor na dvě funkce LinkedInu:** Hiring Pro umí uchazeče automaticky odmítat podle otázek označených „Essential“ a vést s nimi první kolo pohovoru přes AI. Plugin doporučuje obě nechat vypnuté, dokud firma nemá jejich posouzení (GDPR, AI Act); obě by o uchazečích rozhodovaly bez tebe.
  - Ceny placených kanálů plugin nevymýšlí, zjisti je u poskytovatele.

### Potřebujeme naplánovat pohovor nebo připravit otázky

- **Doporučený postup:** skill `priprava-pohovoru`.
- **Příklad zadání:** „Připrav strukturovaný pohovor na pozici Senior backend vývojář, panel 3 lidé, důraz na návrh systémů a spolupráci v týmu.“
- **Co dostaneš:** 4–6 kompetencí role, ke každé behaviorální a situační otázky, hodnoticí kartu se škálou 1–4, rozdělení panelu, šablonu debriefu a tabulku „Kontrola zákonnosti otázek“.
- **Pozor:** plugin hlídá otázky, které zaměstnavatel nesmí klást (§ 316 odst. 4 zákoníku práce, např. těhotenství, rodinné poměry, náboženství). O kandidátovi rozhoduje hiring manager a panel, ne Claude.

### Chci vědět, jestli je otázka na pohovoru v pořádku

- **Doporučený postup:** skill `priprava-pohovoru`.
- **Příklad zadání:** „Můžu se uchazečky zeptat, jestli plánuje děti? Pozice vyžaduje časté cestování.“
- **Co dostaneš:** odpověď s citací zákona a přípustnou alternativu zaměřenou na požadavky práce („Pozice vyžaduje cesty 2× měsíčně, je to pro vás v pořádku?“).

### Chceme přehled, kde je nábor a kolik máme uchazečů

- **Doporučený postup:** skill `vyber-uchazecu`.
- **Příklad zadání:** „Tady je export z Teamio. Udělej přehled pipeline na pozici Product designer: kolik lidí je v které fázi a kde odpadají.“
- **Co dostaneš:** fáze od oslovení po přijetí nabídky, konverze mezi fázemi, dny ve fázi, účinnost zdrojů (LinkedIn, Jobs.cz, doporučení), míru přijetí nabídek.
- **Pozor:** dobu uchování údajů neúspěšných uchazečů bere plugin z firemní směrnice; když chybí, upozorní na to. Uchazeče sám nevyřazuje.

### Vybrali jsme kandidáta a chceme mu poslat nabídku

- **Doporučený postup:** skill `/nabidka-prace`.
- **Příklad zadání:** „Nabídka pro Janu Novákovou, Senior QA, HPP na dobu neurčitou, 75 000 Kč hrubého, nástup 1. 12. 2026, 2 dny home office týdně, nadřízený Petr Svoboda.“
- **Co dostaneš:** shrnutí podmínek, zdvořilý text nabídky (vykání), kostru pracovní smlouvy, kostru mzdového výměru, seznam údajů pro informaci o obsahu pracovního poměru, podklady pro hiring managera a tabulku „Právní kontrola“.
- **Pozor:**
  - Závazná je pracovní smlouva, ne nabídka. Smlouvu před podpisem zkontroluje HR nebo právník; mzdovou účetní informuj o nástupu.
  - Náborový bonus s vracením nebo smluvní pokutou plugin sám neformuluje, označí ho „konzultovat s právníkem“.
  - E-mail s nabídkou jen připraví jako koncept, neodešle ho.
  - Celkovou cenu práce počítá s odvody zaměstnavatele 33,8 % u běžného pracovního poměru (24,8 % sociální pojištění podle § 7 zákona č. 589/1992 Sb., 9 % zdravotní podle § 2 zákona č. 592/1992 Sb. a § 9 zákona č. 48/1997 Sb.).

### Chceme někoho na DPP nebo DPČ

- **Možný postup:** skill `/nabidka-prace`, ve formě vztahu uveď DPP nebo DPČ.
- **Pozor:** limity dohod plugin cituje ze zákoníku práce (DPP nejvýše 300 hodin v roce, DPČ v průměru nejvýše polovina týdenní pracovní doby, § 74–77). Odvody u dohod se řídí jinými pravidly než u pracovního poměru a v registru pluginu nejsou; ověř je u mzdové účetní.

---

## Nástup a péče o lidi

### Za dva týdny nastupuje nový kolega

- **Doporučený postup:** skill `/nastup`.
- **Příklad zadání:** „Plán nástupu pro Tomáše Dvořáka, DevOps inženýr, HPP, nástup 4. 11. 2026, občan Slovenska, kancelářská práce, 2 dny home office.“
- **Co dostaneš:** checklist zákonných povinností (vstupní prohlídka, smlouva a mzdový výměr, informace o obsahu pracovního poměru, školení BOZP, přihláška na ČSSZ a zdravotní pojišťovnu, GDPR, u cizinců oznámení úřadu práce, dohoda o práci na dálku), seznam podkladů od zaměstnance, program prvního dne a týdne, cíle na 30/60/90 dní a kontakty.
- **Pozor:**
  - **Přihláška na ČSSZ se podává před nástupem**, ne až po něm: nejdříve 8 dnů před dnem nástupu a nejpozději před začátkem práce v den nástupu, i u DPP a DPČ (§ 19 zákona č. 323/2025 Sb., od 1. 7. 2026). Zdravotní pojišťovně se nástup oznamuje do 8 dnů (§ 10 zákona č. 48/1997 Sb.). Plugin ti lhůty přepočítá na konkrétní data.
  - **Vstupní prohlídka není vždy povinná.** Povinná je u práce 2.–4. kategorie nebo se stanovenou zdravotní způsobilostí (u DPP a DPČ jen u rizikové práce); u kancelářské práce 1. kategorie ji zaměstnavatel vyžadovat může, ale nemusí (§ 59 zákona č. 373/2011 Sb.). Plugin se proto nejdřív zeptá na kategorii práce.
  - U cizinců (i občanů EU) plugin cituje § 87, 88 a 102 zákona o zaměstnanosti (č. 435/2004 Sb.): hlášení nástupu přes JMHZ, evidence a kopie dokladů o pobytu.
  - Pozvánky do kalendáře vytvoří jen po tvém potvrzení.
  - Hodnoticí schůzku si naplánuj před koncem zkušební doby.

### Zaměstnanec přechází k jiné firmě skupiny

- **Doporučený postup:** skill `/nastup`.
- **Příklad zadání:** „Jana Malá přechází od 1. 2. 2027 z výroby do služeb, chceme ji tam mít na půl roku.“
- **Co dostaneš:** dvě cesty vedle sebe: skončení a nová smlouva u druhé firmy (pak celý plán nástupu), nebo dočasné přidělení podle § 43a zákoníku práce, a k tomu koncept dohody ke kontrole.
- **Pozor:** jde o jiného zaměstnavatele. Dočasné přidělení jde nejdřív po 6 měsících pracovního poměru, písemně a bez úplaty mezi firmami; mzdu dál platí původní firma. Volbu cesty a dohodu prober s vedením nebo právníkem.

### Kolega se ptá na dovolenou, home office nebo benefity

- **Doporučený postup:** skill `/firemni-pravidla`.
- **Příklad zadání:** „Můžu měsíc pracovat z Chorvatska?“ nebo „Jak u nás funguje stravenkový paušál?“ nebo „Kolik mám dovolené na zkrácený úvazek?“
- **Co dostaneš:** stručnou odpověď, podrobnosti z firemní směrnice (s názvem dokumentu a oddílem), oddíl „Co říká zákon“ s ověřenou citací, výjimky a koho kontaktovat.
- **Pozor:** směrnice hledá v připojené znalostní bázi (SharePoint, Notion, Confluence). Když směrnice chybí, řekne to a nic nevymýšlí. Práci z jiného státu EU (formulář A1, daně) vždy prober s HR nebo mzdovou účetní a vedením. Daňový režim benefitů cituje z § 6 odst. 9 písm. d) zákona o daních z příjmů; od 1. 1. 2027 platí jiné limity.

---

## Výkon a odměny

### Začíná hodnoticí období

- **Doporučený postup:** skill `/hodnoceni-vykonu` v režimu `sebehodnoceni` (šablona pro zaměstnance), `manazer` (hodnocení podřízeného) nebo `kalibrace` (podklady pro kalibrační schůzku).
- **Příklad zadání:** „/hodnoceni-vykonu manazer E-027. Tady jsou moje poznámky za první pololetí, převeď je na konkrétní příklady.“
- **Co dostaneš:** strukturované hodnocení (silné stránky s příklady, oblasti rozvoje, plnění cílů, rozvojový plán, návrh odměny), u kalibrace přehled týmu bez cílových kvót.
- **Pozor:** plugin nenavrhuje skryté sledování ani plošné monitorování aktivity. Nepoužívá údaje o zdraví, těhotenství ani rodině. Odměny navrhuje v českých formách (zvýšení mzdy, osobní ohodnocení, bonus, ESOP), ne jako „equity refresh“.

### Zaměstnanec dlouhodobě nepodává výkon a zvažujeme výpověď

- **Doporučený postup:** začni u `/hodnoceni-vykonu` (hodnocení „pod očekáváním“) a pak hned **HR nebo vedení a právník**, dřív než cokoli řekneš zaměstnanci.
- **Co dostaneš:** upozornění, že hodnocení samo není výpovědním důvodem, s citací § 52 písm. f) zákoníku práce. Na požádání kostru písemné výzvy s označením „ke kontrole HR/právníkem“; před předáním ji zkontroluje HR nebo právník.
- **Pozor:** výpověď plugin sám nenavrhuje. Ověřené znění: výpověď pro neuspokojivé pracovní výsledky jen tehdy, když byl zaměstnanec v posledních 12 měsících písemně vyzván k jejich odstranění a v přiměřené době je neodstranil.

### Kolik platit na pozici, jak nastavit mzdová pásma

- **Doporučený postup:** skill `/odmenovani`.
- **Příklad zadání:** „Kolik platit seniornímu vývojáři v Brně, firma do 100 lidí?“ nebo „Tady je pseudonymizovaná tabulka mezd týmu, spočítej compa-ratio a rozdíl mezi muži a ženami.“
- **Co dostaneš:** tržní srovnání v hrubé měsíční mzdě v Kč (25., 50., 75., 90. percentil) se zdrojem a omezením dat (ISPV, ČSÚ, Platy.cz, mzdové průvodce), polohu v pásmu, compa-ratio, rozdíl v odměňování mužů a žen a doporučení.
- **Pozor:** mzdové průzkumy nejsou zákon a plugin je tak neprezentuje. Směrnici EU o transparentnosti odměňování (2023/970) uvádí jen jako připravovanou povinnost: česká transpozice zatím není v e-Sbírce (lhůta uplynula 7. 6. 2026). Znění směrnice je ověřené.

---

## Plánování a reporty

### Plánujeme rozšíření týmu nebo reorganizaci

- **Doporučený postup:** skill `planovani-tymu`.
- **Příklad zadání:** „Plán headcountu pro vývoj na rok 2027: dnes 12 lidí, chceme 18. Navrhni strukturu a pořadí náborů.“
- **Co dostaneš:** textové organizační schéma, plán náboru s náklady, pořadí náborů a upozornění na strukturální problémy (rozpětí řízení, jediný nositel know-how).
- **Pozor:** náklady počítá s odvody zaměstnavatele 33,8 % u běžného pracovního poměru; u dohod je uvede jen jako hrubé odměny. U skupiny firem plánuje za jednu firmu, souhrn za víc firem udělá na požádání s oddílem pro každou.

### Vedení chce personální report

- **Doporučený postup:** skill `/personalni-report` (typ: stav, fluktuace, rovnost, zdraví organizace).
- **Příklad zadání:** „Report fluktuace za 2026 po týmech z přiloženého exportu ze Sloneeku.“
- **Co dostaneš:** shrnutí pro vedení, klíčové metriky s trendem, podrobnou analýzu, doporučení a metodiku (včetně toho, které sloupce kvůli GDPR vynechal).
- **Pozor:** rovnost jen podle pohlaví a věku. Skupiny menší než 5 lidí nezobrazuje zvlášť. Rasu, zdraví, náboženství ani členství v odborech neanalyzuje.

---

## Dodavatelé

### Potřebujeme vybrat freelancera, agenturu nebo jiného dodavatele služby

- **Doporučený postup:** skill `/vyberove-rizeni-dodavatel`.
- **Příklad zadání:** „Potřebujeme UX audit e-shopu, rozpočet do 150 000 Kč, hotovo do konce ledna. Osloví se 3 agentury.“
- **Co dostaneš:** zadání, text poptávky, hodnoticí kritéria s vahami, matici srovnání nabídek, záznam o výběru, texty pro vybraného i neúspěšné uchazeče a kostru smlouvy (smlouva o dílo nebo příkazní smlouva) s ověřenými citacemi občanského a autorského zákona.
- **Pozor:**
  - Vybírá člověk. Plugin napíše „nejvyšší skóre podle kritérií má X, protože…“, ne „vyberte X“.
  - Práva k výsledku (kód, design, texty) je potřeba sjednat ve smlouvě výslovně, u díla na objednávku nepřechází automaticky jako u zaměstnance.
  - Veřejné zakázky a projekty z dotací plugin neřeší, ty posoudí právník.
  - Nabídky jsou důvěrné: ceny jednoho uchazeče se neukazují jinému.

---

## Právo

### Co říká zákoník práce, platí ještě § …, změnil se zákon?

- **Doporučený postup:** skill `pravni-overeni`.
- **Příklad zadání:** „Jak dlouhá může být zkušební doba u vedoucího?“ nebo „Změnil se zákoník práce od posledního ověření?“
- **Co dostaneš:** citaci paragrafu, doslovný výňatek, datum účinnosti znění, datum ověření a odkaz na e-Sbírku. Když se zákon od posledního ověření změnil, plugin na to upozorní.
- **Pozor:** plugin cituje, nevykládá. Sporné věci (konkurenční doložka, odstupné, ESOP, výpověď) posílá k právníkovi. Když e-Sbírka není dostupná, použije uložený snímek a napíše, k jakému datu je ověřený.

---

## Co je ověřené a co ne

Ověřeno v e-Sbírce 27. 10. 2026 (zákon o zaměstnanosti 31. 10. 2026), znovu porovnáno 10. 12. 2026 se zákoníkem práce (zákon č. 262/2006 Sb.) ve znění účinném od 1. 11. 2026. Podrobnosti v [OVERENI.md](OVERENI.md).

| Téma | Co plugin cituje | Odkaz |
|---|---|---|
| Náležitosti pracovní smlouvy | § 34: druh práce, místo výkonu, den nástupu; smlouva písemně | [§ 34](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_34) |
| Zkušební doba | § 35: nejvýše 4 měsíce, u vedoucího 8 měsíců; sjednat písemně nejpozději v den vzniku; u doby určité nejvýše polovina sjednané doby | [§ 35](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_35) |
| Informace o obsahu pracovního poměru | § 37: písemně, pokud údaje nejsou ve smlouvě, nejpozději do 7 dnů od vzniku pracovního poměru | [§ 37](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_37) |
| Výpovědní doba | § 51: nejméně 2 měsíce, běží ode dne doručení výpovědi | [§ 51](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_51) |
| Výpověď pro neuspokojivé výsledky | § 52 písm. f): písemná výzva v posledních 12 měsících a neodstranění v přiměřené době | [§ 52](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_52) |
| Školení BOZP | § 103 odst. 2: při nástupu do práce (požární ochrana je v jiném předpisu) | [§ 103](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_103) |
| Mzdový výměr | § 113 odst. 4: písemně před začátkem výkonu práce, pokud údaje nejsou ve smlouvě | [§ 113](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_113) |
| Dovolená | § 212: nejméně 4 týdny (5. týden je u soukromé firmy benefit) | [§ 212](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_212) |
| Nabídky zaměstnání (inzeráty) | § 12 zákona o zaměstnanosti (č. 435/2004 Sb.): zákaz nabídek s diskriminačním charakterem; § 4: výčet zakázaných důvodů, znění od 1. 7. 2026 | [e-Sbírka](https://e-sbirka.gov.cz/sb/2004/435/2026-07-01) |
| Zakázané otázky | § 316 odst. 4: výčet informací, které zaměstnavatel nesmí vyžadovat, i přes třetí osoby | [§ 316](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_316) |
| Home office | § 317: písemná dohoda; § 190a: náhrada nákladů nebo paušál, jen je-li sjednán písemně nebo vnitřním předpisem | [§ 317](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_317), [§ 190a](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_190a) |
| Diskriminační důvody | § 2 odst. 3 antidiskriminačního zákona (č. 198/2009 Sb.) | [e-Sbírka](https://e-sbirka.gov.cz/sb/2009/198) |
| Smlouva o dílo, příkazní smlouva | § 2586–2587 a § 2430 občanského zákoníku, znění od 1. 1. 2026 | [e-Sbírka](https://e-sbirka.gov.cz/sb/2012/89/2026-01-01) |
| Zaměstnanecké dílo, dílo na objednávku | § 58 a § 61 autorského zákona, znění od 1. 7. 2025 | [e-Sbírka](https://e-sbirka.gov.cz/sb/2000/121/2025-07-01) |
| Zvláštní kategorie údajů, automatizované rozhodování, informace uchazečům | GDPR čl. 5, 6, 9, 13, 22 (ověřeno 10. 12. 2026) | [EUR-Lex](https://eur-lex.europa.eu/legal-content/CS/TXT/?uri=CELEX:02016R0679-20160504) |
| AI v náboru a řízení lidí, AI gramotnost | AI Act čl. 4, 6, 113 a příloha III bod 4, znění po nařízení 2026/1744 (od 27. 7. 2026) | [EUR-Lex](https://eur-lex.europa.eu/legal-content/CS/TXT/?uri=CELEX:02024R1689-20260727) |
| Transparentnost odměňování | směrnice 2023/970 čl. 5, 7, 9, 19, 34 (v ČR zatím netransponována); prahy pro zprávy podle počtu pracovníků zaměstnavatele, srovnání stejné práce i přes firmy, které mají jeden zdroj odměňování | [EUR-Lex](https://eur-lex.europa.eu/legal-content/CS/TXT/?uri=CELEX:32023L0970) |
| Zaměstnavatel ve skupině firem | § 7: zaměstnavatelem je osoba, pro kterou se zaměstnanec zavázal k závislé práci, tedy konkrétní firma | [§ 7](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_7) |
| Dočasné přidělení k jiné firmě | § 43a: nejdříve po 6 měsících pracovního poměru, písemná dohoda, bez úplaty, mzdu platí přidělující firma | [§ 43a](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_43a) |
| Vnitřní předpisy (směrnice) | § 305 odst. 3: závazné pro zaměstnavatele a jeho zaměstnance, ne pro jiné firmy skupiny | [§ 305](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_305) |
| Dohody DPP a DPČ | § 74–77: DPP nejvýše 300 hodin v roce; DPČ v průměru nejvýše polovina týdenní pracovní doby; obě písemně | [§ 75](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_75) |
| Mlčenlivost o mzdě | § 346a: zaměstnavatel nesmí omezovat zaměstnance v nakládání s informacemi o vlastní mzdě (od 1. 6. 2025) | [§ 346a](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_346a) |
| Smluvní pokuta | § 346d odst. 7: jen tam, kde to stanoví zákoník práce | [§ 346d](https://e-sbirka.gov.cz/sb/2006/262/2026-11-01#par_346d) |
| Odvody zaměstnavatele | 24,8 % sociální (§ 7 zákona 589/1992 Sb.) + 9 % zdravotní (2/3 z 13,5 %), celkem 33,8 % | [589/1992](https://e-sbirka.gov.cz/sb/1992/589/2026-11-01) |
| Benefity | § 6 odst. 9 písm. d) ZDP: rekreace, kultura, sport do poloviny průměrné mzdy ročně; **od 1. 1. 2027 jinak** (rekreace a zájezd do 20 000 Kč, u ostatního limit odpadá) | [ZDP](https://e-sbirka.gov.cz/sb/1992/586/2027-01-01) |
| Minimální mzda | 2026: 22 400 Kč měsíčně (sdělení 356/2025 Sb.); 2027: 24 900 Kč (sdělení 171/2026 Sb.) | [171/2026](https://e-sbirka.gov.cz/sb/2026/171) |
| Cizinci a občané EU | § 87, 88 a 102 zákona o zaměstnanosti: hlášení nástupu a skončení přes JMHZ, evidence, kopie dokladů o pobytu 3 roky | [435/2004](https://e-sbirka.gov.cz/sb/2004/435/2026-07-01) |

Neověřené právní údaje plugin k 10. 12. 2026 nemá. Od 1. 1. 2027 přibývá v § 316 odst. 4 zákaz vyžadovat informaci o záznamu v evidenci pro práci s dětmi; plugin to uvádí u pohovorů s nástupem od 2027.

## Co plugin nedělá

- Nedává právní rady a nevykládá zákony.
- Nerozhoduje o lidech (nábor, hodnocení, odměny, výpověď).
- Nebere zákony z Notion, SharePointu, Drive, webu ani z paměti.
- Nesbírá zvláštní kategorie osobních údajů (zdraví, náboženství, původ, odbory…).
- Nic neodesílá bez tvého pokynu.

## Když něco nefunguje

- **Cowork se ptá, jestli smí odeslat zprávu, která s HR nesouvisí:** v textu nebo dřívějším zadání bylo slovo jako „pohovor“, „na pozici“ nebo „nástup“. Odeslání prostě povol. Když se to opakuje u běžné agendy, dej vědět adminovi pluginu.

- **Plugin píše, že nemá přístup k e-Sbírce:** admin Cowork musí povolit síťový přístup na `e-sbirka.gov.cz`, `eur-lex.europa.eu` a `publications.europa.eu`. Do té doby plugin čte uložený snímek.
- **Ve výstupu je `[doplnit: …]` u firemního údaje** (např. výše stravenkového paušálu): tenhle údaj v pluginu zatím chybí. Doplň ho v dokumentu ručně a dej vědět adminovi pluginu, ať ho nastaví pro všechny.
- **Nenajde firemní směrnici:** zkontroluj, že je připojená znalostní báze (SharePoint, Notion) a směrnice v ní je, nebo ji nahraj jako soubor.
