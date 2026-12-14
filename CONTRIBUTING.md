# Přispívání

Plugin je komunitní projekt jednoho autora ve volném čase (viz [Upozornění](README.md#upozornění)). Pull requesty jsou vítané, ale autor nemá povinnost je posoudit, sloučit ani na ně odpovědět, a to v žádném termínu. Projekt nemá podporu: dotazy k nasazení ve vaší firmě a hlášení typu „nefunguje mi to“ se neřeší. Kdo potřebuje jiné chování, může si plugin podle licence upravit ve vlastní kopii (fork).

## Co má pull request splnit

1. **Jedna věc na jeden PR.** Malá, dobře popsaná změna má šanci, velký přepis bez předchozí domluvy ne.
2. **Popis v PR:** co měníš, proč, a jak jsi to ověřil (zadání, které jsi skillu dal, a co vrátil).
3. **Testy projdou:** `python3 -m unittest discover -s tests` a `python3 sestaveni/sestav.py`. Totéž pouští CI a bez zelené kontroly PR sloučit nejde.
4. **Právní údaje jen z e-Sbírky a EUR-Lex** (viz [Právní předpisy](README.md#právní-předpisy-jen-e-sbírka-a-eur-lex)): každé tvrzení s paragrafem, doslovným výňatkem, datem účinnosti a odkazem, zapsané v `reference/` a v [OVERENI.md](OVERENI.md). Komentáře, články, výklady advokátních kanceláří ani znalosti jazykového modelu nestačí.
5. **Žádné údaje skutečné firmy ani osob.** Repozitář je obecný: firemní údaje jsou `[doplnit: …]`, v příkladech a testech jen smyšlené firmy, jména a domény `example.com` / `.example`. Do repa nepatří osobní údaje uchazečů a zaměstnanců, ani anonymizované výstupy z reálného použití.
6. **Čeština** v textech skillů i dokumentaci, srozumitelná pro manažera bez právního vzdělání.
7. **Záznam v [CHANGELOG.md](CHANGELOG.md)**; u změny chování skillu i úprava [MANUAL.md](MANUAL.md).

## Co se nepřijme

- Změny, které z pluginu dělají rozhodovatele o lidech (automatické vyřazení uchazeče, hodnocení, výpověď). Plugin připravuje podklady, rozhoduje člověk; souvisí to i s AI Act.
- Oslabení hlídače HR kroků (`hooks/`) nebo pravidel pro odesílání zpráv bez doloženého důvodu.
- Právní tvrzení bez ověřeného zdroje.

## Licence příspěvků

Odesláním pull requestu souhlasíš, že příspěvek je pod licencí Apache 2.0 jako zbytek projektu (oddíl 5 [licence](LICENSE)) a že máš právo ho takto poskytnout.
