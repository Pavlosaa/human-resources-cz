# Vzory konfigurace pro nasazení ve firmě

Vzory pro toho, kdo plugin ve firmě nebo skupině firem zavádí. Postup krok za krokem je v [README](../README.md#nasazení-ve-firmě). Každá složka je jedno nasazení = jeden balíček.

| Složka | Firmy | Obsah |
|---|---|---|
| `priklad-s-hr/` | Vzorová firma (fiktivní) | `skupina.json` s jednou firmou s HR oddělením; vzor pro jednu firmu a testy |
| `priklad-bez-hr/` | Vzorová dílna (fiktivní) | `skupina.json` s jednou firmou bez HR oddělení (`hrOddeleni: false`, kontakty na jednatele, mzdovou účetní a advokáta); vzor pro malou firmu a testy |
| `priklad-skupina/` | Vzorová skupina, dvě fiktivní firmy | `skupina.json` se společným nastavením a sdíleným HR; vzor pro skupinu a testy |

Složka obsahuje `skupina.json`: název skupiny (`skupina`), volitelně autora balíčku (`autor`, přepíše autora v `plugin.json`; bez něj zůstane autor obecné verze), společné nastavení (`spolecne`) a seznam firem (`firmy`). Položky jsou popsané v [README](../README.md#nastavení-firmy-a-skupiny-firem). Starší `firma.json` (jedna firma) skript dál přijme. Volitelný `MANUAL.md` ve složce nahradí v balíčku obecný manuál, volitelný `NOTICE` obecný NOTICE (držitel autorských práv balíčku).

Balíček pro firmu nebo skupinu (z kořene repozitáře):

```bash
cp -r nasazeni/priklad-skupina ../moje-firma          # vlastní konfigurace mimo repozitář
python3 sestaveni/sestav.py --konfigurace ../moje-firma --jen-over   # kontrola a výsledné nastavení firem
python3 sestaveni/sestav.py --konfigurace ../moje-firma              # balíček do dist/
```

Do tohoto repozitáře patří jen fiktivní vzory. Konfiguraci skutečné firmy s interními směrnicemi a kontakty drž mimo něj, například v soukromém repozitáři, a skriptu předej cestu k ní.
