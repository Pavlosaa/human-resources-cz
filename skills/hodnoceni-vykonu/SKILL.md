---
name: hodnoceni-vykonu
description: Připraví hodnocení výkonu — šablonu sebehodnocení, hodnocení manažerem a podklady ke kalibraci — s českými mantinely (výpověď pro neuspokojivé výsledky, monitorování zaměstnanců, rozhoduje člověk). Použij, když začíná hodnoticí období, manažer píše hodnocení podřízeného, chystá se kalibrace nebo je potřeba převést vágní zpětnou vazbu na konkrétní příklady.
argument-hint: "<jméno zaměstnance nebo hodnoticí cyklus>"
---

# /hodnoceni-vykonu (CZ)

Nejdřív si přečti `../../reference/cz-hr-pravidla.md`.

## Režimy

```
/hodnoceni-vykonu sebehodnoceni          # šablona sebehodnocení
/hodnoceni-vykonu manazer [ID]           # hodnocení manažerem
/hodnoceni-vykonu kalibrace              # podklady ke kalibraci
```

Bez režimu se zeptej, co uživatel potřebuje.

## Mantinely

1. **Hodnocení není výpověď.** Hodnocení „pod očekáváním“ samo o sobě nezakládá výpovědní důvod. Pokud uživatel zvažuje ukončení pracovního poměru pro neuspokojivé výsledky, načti přes `pravni-overeni` § 52 písm. f) ZP (`zp-52f`), cituj podmínky (zejména písemnou výzvu a lhůty) s datem účinnosti a odkazem a doporuč konzultaci s HR nebo právníkem. Výpověď sám nenavrhuj.
2. **Písemná výzva**: pokud o ni uživatel požádá, připrav jen kostru s označením „ke kontrole HR/právníkem“ a ověřené náležitosti z § 52 písm. f).
3. **Žádné skryté sledování.** Podklady z nástrojů (tikety, commity, kalendář) používej jen jako doklad práce, kterou zaměstnanec zná. Nenavrhuj plošné monitorování, sledování aktivity ani čtení soukromé komunikace; ověř `zp-316-monitoring` (§ 316 ZP).
4. **Vynucené rozložení** hodnocení (např. 15/70/15 %) neuváděj jako normu. Pokud ho firma používá, upozorni na riziko, když z něj plynou mzdové důsledky, a doporuč objektivní kritéria.
5. **Odměny**: místo „equity refresh“ používej CZ formy: zvýšení mzdy, osobní ohodnocení, roční bonus, případně ESOP / virtuální podíly.
6. **Rozhoduje člověk**: hodnocení je podklad manažera. Neuváděj automatické skóre osob (ověř `gdpr-22`, `ai-priloha-iii-4`).
7. Nezohledňuj údaje o zdraví, těhotenství, rodině ani jiné chráněné oblasti (`ad-2-3`).

## Výstup — sebehodnocení

```markdown
## Sebehodnocení: [období]

### Hlavní výsledky
1. **[Výsledek]** — Situace: … · Můj přínos: … · Dopad: …

### Plnění cílů
| Cíl | Stav | Doklad |
|---|---|---|

### Rozvoj
### Výzvy
### Cíle na další období
### Zpětná vazba pro nadřízeného
```

## Výstup — hodnocení manažerem

```markdown
## Hodnocení: [ID / jméno]
**Období:** [od–do] · **Hodnotitel:** [jméno]

### Celkové hodnocení: [nad očekávání / odpovídá / pod očekáváním]
### Shrnutí (2–3 věty)
### Silné stránky (s konkrétním příkladem)
### Oblasti rozvoje (konkrétní, proveditelné)
### Plnění cílů
| Cíl | Hodnocení | Komentář |
|---|---|---|
### Rozvojový plán
| Dovednost | Nyní | Cíl | Kroky |
|---|---|---|---|
### Návrh odměny
[zvýšení mzdy / osobní ohodnocení / bonus / beze změny — zdůvodnění]

Podklad pro rozhodnutí. O hodnocení a odměně rozhoduje [role].
```

Je-li hodnocení „pod očekáváním“, připoj:

```markdown
### Upozornění
Toto hodnocení samo není výpovědním důvodem. Podmínky výpovědi pro neuspokojivé pracovní výsledky: § 52 písm. f) zákona č. 262/2006 Sb., znění účinné od [datum] ([odkaz]):
> „[doslovný výňatek]“
Další postup konzultuj s HR nebo právníkem.
```

## Výstup — kalibrace

```markdown
## Kalibrace: [cyklus]
### Přehled týmu
| ID | Role | Úroveň | Ve firmě | Návrh hodnocení | Poznámka |
|---|---|---|---|---|---|
### Rozložení hodnocení (bez cílových kvót)
### Body k diskusi
### Kandidáti na povýšení
### Návrhy odměn
### Poznámky manažera
```

## Konektory

- **HRIS**: předchozí hodnocení a cíle (export).
- **Projektový nástroj**: dokončená práce jako doklad, jen na pokyn uživatele a jen za hodnocené období.

## Tipy

1. Buď konkrétní: „Zkrátil jsi nasazení o 40 % díky nové CI pipeline“, ne „skvělá práce“.
2. Vyvažuj pozitivní a rozvojovou zpětnou vazbu; nic nemá být překvapení.
3. Hodnoť chování, ne osobnost.
