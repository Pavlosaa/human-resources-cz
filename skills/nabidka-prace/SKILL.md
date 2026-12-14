---
name: nabidka-prace
description: Připraví nabídku zaměstnání pro uchazeče v ČR a k ní kostru pracovní smlouvy, mzdového výměru a informace o obsahu pracovního poměru. Použij, když je kandidát vybraný a chceme mu poslat nabídku, sestavit mzdu a benefity v Kč, zvolit formu vztahu (HPP, zkrácený úvazek, DPP, DPČ), nastavit zkušební dobu nebo připravit podklady pro hiring managera k vyjednávání.
argument-hint: "<pozice a úroveň>"
---

# /nabidka-prace (CZ)

Nejdřív si přečti `../../reference/cz-hr-pravidla.md`. Každý právní údaj zjišťuj přes skill `pravni-overeni`.

V ČR je rozhodujícím dokumentem **pracovní smlouva**, ne nabídkový dopis. Nabídka je předsmluvní krok; výstup proto obsahuje nabídku i kostru dokumentů, které musí následovat.

## Co potřebuji

- Pozice, úroveň, zda jde o **vedoucího zaměstnance** (mění zkušební dobu)
- Forma vztahu: HPP na dobu neurčitou / určitou (do kdy), zkrácený úvazek (hodin týdně), DPP, DPČ. Výběr externího dodavatele služeb (OSVČ, firma): skill `vyberove-rizeni-dodavatel`.
- Místo výkonu práce, práce na dálku (ano/ne, kolik dní)
- **Hrubá měsíční mzda v Kč**, případně osobní ohodnocení, roční bonus (cílová výše, kritéria)
- Den nástupu, nadřízený
- Benefity podle souboru firmy (`../../reference/firmy/<id>.json`) (stravování, penzijní příspěvek, dovolená v týdnech, home office paušál, MultiSport, cafeterie). Jen benefity zaměstnavatele případu; benefit jiné firmy skupiny do nabídky nepiš ani jako `[doplnit: …]` nebo položku k potvrzení (cz-hr-pravidla.md, oddíl 1, bod 3).
- Podíly (ESOP, virtuální/fantomové), náborový bonus, pokud jsou

Údaje k tomuto případu (pozice, mzda, nástup…), které chybí, doptej se. Zaměstnavatele urči podle cz-hr-pravidla.md (oddíl 1, Zaměstnavatel případu): nabídka i kostra smlouvy uvádí jeho název, právní formu, sídlo a IČO ze souboru firmy. Firemní nastavení ber potichu ze souboru té firmy; chybějící firemní údaj nech jako `[doplnit: …]` a uživatele kvůli němu neobtěžuj.

## Právní body, které musíš ověřit (`pravni-overeni`)

Neuváděj hodnoty z paměti. Pro každý bod si vyžádej citaci a vlož ji do oddílu „Právní kontrola“:

| Bod | Kde hledat (`predpisy.json`) |
|---|---|
| Povinné náležitosti pracovní smlouvy | `zp-34` (§ 34 ZP) |
| Maximální délka a forma zkušební doby, odlišnost pro vedoucí | `zp-35-delka`, `zp-35-forma` (§ 35 ZP) |
| Informace o obsahu pracovního poměru | `zp-37` (§ 37 ZP) |
| Mzdový výměr | `zp-113` (§ 113 ZP) |
| Výpovědní doba a její běh | `zp-51-vypovedni` (§ 51 ZP) |
| Limity DPP / DPČ | `zp-74-77` (§ 74–77 ZP) |
| Výměra dovolené | `zp-213` (§ 213 ZP) |
| Práce na dálku: dohoda, náhrada nákladů | `zp-317` (§ 317 a § 190a ZP) |
| Mlčenlivost o mzdě, smluvní pokuty vůči zaměstnanci | `zp-mlcenlivost-mzda`, `zp-smluvni-pokuta` |
| Minimální mzda | `minimalni-mzda` |
| Daňový režim benefitů | `zdp-6-9-benefity` (§ 6 odst. 9 ZDP) |
| Odvody zaměstnavatele (pro celkovou cenu práce) | `odvody-33-8` |
| Informace o mzdě pro uchazeče (transparentnost) | `sm-5` (směrnice 2023/970, zatím netransponováno) |
| Přihláška na ČSSZ před nástupem, údaje od uchazeče předem | `jmhz-prihlaska-pred-nastupem`, `jmhz-castecne-prihlaseni` (§ 19 zákona 323/2025 Sb.) |

Pokud ověření selže, nech v dokumentu u bodu značku **„NEOVĚŘENO – doplní HR/právník“** a hodnotu nevyplňuj.

## Mantinely

- Zkušební dobu navrhuj jen do zákonného maxima zjištěného z e-Sbírky; upozorni, že musí být sjednána písemně, pokud to § 35 vyžaduje.
- Náborový bonus s povinností vrácení nebo smluvní pokutou neformuluj sám: označ ho „konzultovat s právníkem“.
- Do nabídky nedávej doložku o mlčenlivosti o vlastní mzdě.
- Podíly popisuj jako záměr („bude nabídnuta účast v ESOP podle samostatné smlouvy“), ne jako hotové podmínky.
- Nepoužívej US pojmy (RSU, vesting cliff, 401k, Exempt). Pokud je uživatel zadá, převeď je na CZ ekvivalent a vysvětli rozdíl.

## Výstup

```markdown
## Nabídka zaměstnání: [Pozice] — [Úroveň]

### Shrnutí podmínek
| Položka | Návrh |
|---|---|
| Forma vztahu | [HPP na dobu neurčitou / určitou do … / DPP / DPČ], úvazek [40 h/týden] |
| Hrubá měsíční mzda | [X Kč] |
| Osobní ohodnocení / bonus | [X Kč / cíl a kritéria] |
| Zkušební doba | [N měsíců] (limit dle § 35 ZP, viz Právní kontrola) |
| Den nástupu | [datum] |
| Místo výkonu práce | [adresa], práce na dálku [ano/ne, rozsah] |
| Nadřízený | [jméno, role] |
| Dovolená | [N týdnů] |
| Benefity | [stravování, penzijní příspěvek, …] |
| Podíly | [ESOP / virtuální podíly / —] |

### Text nabídky
Vážená paní / Vážený pane [příjmení],

děkujeme za Váš čas během výběrového řízení. Rádi bychom Vám nabídli pozici [pozice] ve společnosti [firma]…

[Celý text, zdvořilý český styl, vykání. Uveď, že závazné podmínky stanoví pracovní smlouva.]

### Kostra pracovní smlouvy (k doplnění HR/právníkem)
1. Smluvní strany
2. Druh práce
3. Místo výkonu práce
4. Den nástupu do práce
5. Doba trvání (neurčitá / určitá do …)
6. Zkušební doba
7. Pracovní doba a úvazek
8. Odkaz na mzdový výměr
9. Práce na dálku (odkaz na samostatnou dohodu)
10. Závěrečná ustanovení

### Kostra mzdového výměru
- Základní mzda [X Kč], osobní ohodnocení, příplatky, termín výplaty

### Informace o obsahu pracovního poměru
- Body podle § 37 ZP (výčet z `pravni-overeni`), které musí zaměstnanec dostat

### Pro hiring managera
- Celková měsíční cena práce: [mzda + odvody dle ověřené sazby] Kč
- Pozice v mzdovém pásmu, prostor pro vyjednávání
- Rizika a body ke konzultaci

### Další kroky po přijetí nabídky
- [ ] Podpis pracovní smlouvy / dohody a mzdového výměru **před** dnem nástupu
- [ ] Vyžádat od uchazeče údaje pro přihlášku do evidence zaměstnanců (ČSSZ) a předat je [mzdová účetní / doplnit]; zaměstnavatel je smí použít jen k přihlášce — [citace § 19 odst. 3 zákona 323/2025 Sb.]
- [ ] Přihláška na ČSSZ **před nástupem**: od [den nástupu − 8 dnů] nejpozději před začátkem práce v den nástupu, i u DPP a DPČ — [citace § 19 odst. 1 písm. a)]
- [ ] Plán nástupu: skill `nastup` (vstupní prohlídka, BOZP, oznámení zdravotní pojišťovně)

### Právní kontrola
| Bod | Citace | Znění účinné od | Odkaz | Stav |
|---|---|---|---|---|
| Zkušební doba | § 35 odst. … zákona č. 262/2006 Sb. | [datum] | [e-Sbírka] | ověřeno / NEOVĚŘENO |

> Nejde o právní radu. Právní údaje jsou citovány z e-Sbírky / EUR-Lex k uvedenému datu. Dokumenty před podpisem zkontroluje HR nebo právník.
```

## Konektory

- **HRIS / mzdový systém** (Sloneek, Arnold, Alveno, Vema, Helios, Pohoda, Money): obvykle bez MCP; ber data z exportu (CSV) nebo souboru na SharePointu.
- **ATS** (Teamio, Recruitis, Workable, LinkedIn): údaje o kandidátovi z exportu nebo konektoru, je-li připojen.
- **E-mail (M365/Outlook)**: nabídku jen připrav jako koncept, neodesílej bez pokynu.
