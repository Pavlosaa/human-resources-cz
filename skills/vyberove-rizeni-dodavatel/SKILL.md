---
name: vyberove-rizeni-dodavatel
description: Malé výběrové řízení na dodavatele služeb (freelancer na IČO, OSVČ, malá firma, agentura). Použij, když potřebujeme vybrat dodavatele služby nebo externího specialistu, připravit poptávku, hodnoticí kritéria a srovnání nabídek, zdokumentovat výběr, oslovit neúspěšné uchazeče nebo připravit kostru smlouvy.
argument-hint: "<jakou službu poptáváme>"
---

# Malé výběrové řízení na dodavatele služeb

Nejdřív si přečti `../../reference/cz-hr-pravidla.md`. Každý právní údaj zjišťuj přes skill `pravni-overeni` (e-Sbírka); nikdy z paměti ani z webu.

Skill vede jednoduchý, férový a zdokumentovaný výběr dodavatele služby: zadání, poptávka, kritéria, srovnání nabídek, rozhodnutí, smlouva. Je určený pro soukromou firmu a menší zakázky. **Vybírá člověk**, Claude připravuje podklady.

Skill neslouží k náboru zaměstnanců; na ten jsou `/nabidka-prace` a `vyber-uchazecu`.

## Co potřebuji

- **Potřeba a výsledek**: co má dodavatel dodat (výstup, službu, rozsah), jak poznáme, že je hotovo
- Termíny, odhad rozsahu (dny, hodiny, milníky), rozpočet nebo strop ceny
- Kdo zadává a kdo rozhoduje; kdo další hodnotí
- Okruh oslovených dodavatelů (kolik, odkud, interní doporučení)
- Požadavky: kvalifikace, reference, portfolio, certifikace, jazyk, dostupnost
- Vzniká autorské dílo (kód, design, texty)? Jaká práva k němu firma potřebuje?
- Bude dodavatel pracovat s osobními údaji firmy nebo jejích klientů?
- Je firma veřejným zadavatelem nebo je zakázka financovaná z dotace? (Pak mohou platit zvláštní pravidla zadávání; skill je neřeší, posoudí právník.)

Co chybí, doptej se.

## Postup

### 1. Zadání

Sepiš zadání: výsledek, rozsah, termíny, rozpočet, kdo rozhoduje. Nejasnosti doptej před rozesláním poptávky.

### 2. Poptávka

Připrav text poptávky (e-mail nebo dokument):
- popis služby a očekávaného výsledku, rozsah, termíny
- co má nabídka obsahovat (cena a způsob jejího určení, harmonogram, reference, tým nebo osoba, podmínky)
- **hodnoticí kritéria a jejich váhy** předem (stejné pro všechny)
- lhůta pro nabídky, kontakt pro dotazy, termín rozhodnutí
- upozornění, že poptávka není závazkem k uzavření smlouvy a firma může řízení zrušit
- informace o zpracování osobních údajů uchazečů (u fyzických osob), stručně a s odkazem na firemní zásady

### 3. Kritéria a hodnocení

- Navrhni 3–6 kritérií s vahami (např. cena, kvalita řešení nebo přístup, reference a zkušenosti, termín, podmínky spolupráce). Váhy potvrdí zadavatel.
- Hodnoť jen podle zveřejněných kritérií a podkladů z nabídek. Nepoužívej údaje, které s dodávkou nesouvisejí (věk, pohlaví, rodinná situace, původ ap.).
- Výstup je **matice srovnání** s odůvodněním u každého bodu. Body jsou podklad, ne rozhodnutí; nepiš „vyberte dodavatele X“, ale „nejvyšší skóre podle kritérií má X, protože…“ a uveď rizika a otázky k doplnění.

### 4. Rozhodnutí a záznam

- Připrav **záznam o výběru**: zadání, oslovení dodavatelé, přijaté nabídky, kritéria a váhy, hodnocení, kdo rozhodl, datum, zdůvodnění.
- Připrav texty pro vybraného dodavatele a pro neúspěšné (krátce, slušně, bez zveřejnění cizích nabídek).

### 5. Kostra smlouvy (ke kontrole právníkem)

Typ smlouvy jen navrhni, volbu potvrdí právník: smlouva o dílo pro jasně určený výsledek (`oz-2586-dilo`, § 2586–2587 OZ), příkazní smlouva pro obstarání záležitosti (`oz-2430-prikaz`, § 2430 OZ), případně rámcová smlouva s dílčími objednávkami.

- Smluvní strany (IČO, sídlo, plátce DPH ano/ne)
- Předmět a výsledek, akceptace
- Cena, fakturace, splatnost; termíny a milníky
- Vlastní organizace práce dodavatele, vlastní prostředky, možnost subdodavatele
- **Práva k výsledkům**: u díla na objednávku licence nepřechází jako u zaměstnaneckého díla; rozsah licence (účel, výhradnost, převoditelnost, úpravy) sjednat výslovně (`az-58-zamestnanecke`, `az-61-objednavka`)
- Mlčenlivost, zpracovatelská doložka při práci s osobními údaji
- Odpovědnost za vady a škodu, doba trvání, ukončení, přiměřené vzájemné smluvní pokuty

Ve smlouvě nepoužívej pojmy z pracovní smlouvy (pracovní doba, dovolená, nadřízený, docházka).

## Právní body k ověření (`pravni-overeni`)

| Bod | Kde hledat (`predpisy.json`) |
|---|---|
| Smlouva o dílo, příkazní smlouva | `oz-2586-dilo`, `oz-2430-prikaz` (OZ) |
| Zaměstnanecké dílo vs. dílo na objednávku | `az-58-zamestnanecke`, `az-61-objednavka` (autorský zákon) |

Cituj doslovně s datem účinnosti a odkazem. Když ověření selže, napiš **„NEOVĚŘENO – doplní HR/právník“** a hodnotu neuváděj.

## Formát výstupu

```markdown
# Výběrové řízení: [služba]

Podklad pro rozhodnutí. Vybírá [role] po kontrole [HR / právník].

## Zadání
[výsledek, rozsah, termíny, rozpočet]

## Poptávka
[text]

## Kritéria
| Kritérium | Váha | Jak hodnotíme |
|---|---|---|

## Srovnání nabídek
| Dodavatel | [kritérium 1] | [kritérium 2] | ... | Vážené skóre | Rizika / otázky |
|---|---|---|---|---|---|

## Záznam o výběru
[kdo, kdy, koho, proč]

## Kostra smlouvy
[body výše]

## Právní kontrola
**§ 2586 odst. 1 zákona č. 89/2012 Sb., občanský zákoník**
> „{doslovný výňatek}“
Znění účinné od {datum} · {odkaz} · ověřeno {datum}

> Nejde o právní radu. Právní údaje jsou citovány z e-Sbírky k uvedenému datu. Smlouvu před podpisem zkontroluje právník.
```

## Mantinely

- Nehodnoť a neřaď uchazeče automaticky bez lidské kontroly; rozhodnutí a jeho zdůvodnění patří člověku.
- Nabídky jsou důvěrné: neposílej je do kanálů (Teams, Slack, e-mail) bez výslovného pokynu a nesdílej ceny jednoho uchazeče s jiným.
- U zahraničních dodavatelů a cizinců mimo EU upozorni, že daňové, pobytové a pracovní souvislosti posoudí HR nebo právník.
