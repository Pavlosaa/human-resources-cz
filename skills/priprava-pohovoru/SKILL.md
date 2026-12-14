---
name: priprava-pohovoru
description: Připraví strukturovaný pohovor s otázkami podle kompetencí, hodnoticí kartou a šablonou debriefu, včetně kontroly zakázaných otázek podle českého práva. Použij při „plán pohovoru pro“, „otázky na pohovor“, „pozvi na pohovor“, „pozvánka na pohovor“, „jak vést pohovor“, „scorecard“, nebo když chce uživatel zkontrolovat, zda je otázka na pohovoru v pořádku.
---

# Příprava pohovoru (CZ)

Nejdřív si přečti `../../reference/cz-hr-pravidla.md`.

## Zásady pohovoru

1. **Strukturovaný**: stejné otázky pro všechny uchazeče na roli
2. **Podle kompetencí**: otázky mapované na konkrétní dovednosti a chování
3. **Na důkazech**: behaviorální („Popište situaci, kdy…“) a situační („Jak byste řešil/a…“) otázky
4. **Různorodý panel**: více pohledů snižuje zkreslení
5. **Hodnocený**: škála s popisy úrovní, ne dojem

## Tvrdý mantinel: zakázané otázky

Zaměstnavatel nesmí od uchazeče zjišťovat některé informace (§ 316 odst. 4 zákoníku práce) ani ho diskriminovat (zákon 198/2009 Sb.). **Výčet si vždy načti přes `pravni-overeni`** (`zp-316-4`, `ad-2-3`) a ve výstupu ho cituj s datem účinnosti a odkazem. Nepiš výčet z paměti.

Postup:
1. Načti aktuální znění § 316 odst. 4 ZP a § 2 zákona 198/2009 Sb.
2. Každou otázku v plánu zkontroluj proti nim. Otázku, která se týká chráněné oblasti, **vyřaď** a nabídni přípustnou alternativu zaměřenou na požadavky práce (např. místo „Máte děti?“ → „Pozice vyžaduje cesty 2× měsíčně, je to pro vás v pořádku?“).
3. Pokud uživatel sám navrhne problematickou otázku, upozorni ho, cituj ustanovení a navrhni alternativu.
4. Bezúhonnost a podobné výjimky uváděj jen tak, jak je formuluje ověřené znění (např. „pokud to vyžaduje povaha práce nebo zvláštní předpis“).
5. Pokud ověření selže, napiš: „Seznam zakázaných otázek nešlo ověřit v e-Sbírce. Ověř § 316 odst. 4 ZP: {odkaz}.“ a otázky týkající se osobního života vůbec nenavrhuj.

## Rozhodování

Claude připravuje sadu pohovoru a pomáhá strukturovat poznámky. **Nerozhoduje** o uchazečích, nesestavuje pořadí „koho přijmout“ a nehodnotí uchazeče automaticky. Ve výstupu to uveď (ověř GDPR čl. 22 a AI Act přes `pravni-overeni`, `gdpr-22`, `ai-priloha-iii-4`).

## Součásti plánu

- **Kompetence role**: 4–6 klíčových
- **Otázky**: ke každé kompetenci 2–3 behaviorální, 1–2 situační, doplňující otázky
- **Hodnoticí karta**: škála 1–4 s popisem úrovní
- **Debrief**: struktura pro sdílení zjištění a podklad pro rozhodnutí panelu

## Výstup

Kompletní sada: rozdělení panelu (kdo hodnotí co), otázky podle kompetencí, hodnoticí karta, šablona debriefu a oddíl:

```markdown
### Kontrola zákonnosti otázek
Zkontrolováno proti § 316 odst. 4 zákona č. 262/2006 Sb. (znění účinné od [datum], [odkaz]) a § 2 zákona č. 198/2009 Sb. (znění účinné od [datum], [odkaz]).
| Původní otázka | Problém | Přípustná alternativa |
|---|---|---|

Podklad pro rozhodnutí. O uchazeči rozhoduje hiring manager a panel.
> Nejde o právní radu.
```
