# Konektory

Plugin nemá vlastní `.mcp.json`. Používá konektory, které má tým zapnuté v Cowork (Team plán).

| Kategorie | Typicky v ČR | Jak plugin pracuje |
|---|---|---|
| E-mail, kalendář | Microsoft 365 (Outlook) | Koncepty e-mailů a pozvánek; odesílá jen na pokyn daný nad konečným textem a adresátem |
| Chat | Microsoft Teams, Slack | Sdílí jen na pokyn a bez osobních údajů |
| Znalostní báze | SharePoint, Notion, Confluence | Firemní směrnice, pracovní řád, benefity |
| HRIS / mzdy | Sloneek, Arnold, Alveno, Vema, Helios, Pohoda, Money | Bez MCP konektoru: export do CSV nebo soubor na SharePointu / Drive |
| ATS | Teamio, Recruitis, Workable, LinkedIn | Konektor, je-li k dispozici, jinak export |
| Inzerce | LinkedIn Hiring Pro (konektor v adresáři Claude) | Koncept a zveřejnění jednoho bezplatného inzerátu; koncept i zveřejnění jen na pokyn manažera daný až nad konečným textem, nikdy s `[doplnit…]` (skill `zahajeni-naboru`, `cz-hr-pravidla.md` oddíl 8). Automatické odmítání uchazečů a AI pohovor v Hiring Pro plugin doporučuje nezapínat |
| Mzdová data | ISPV (MPSV), ČSÚ, Platy.cz, Paylab, mzdové průvodce | Web a nahrané soubory |

## Hlídač HR kroků

Plugin má hlídač (`hooks/`), který se před odesláním nebo zveřejněním přes konektor zeptá uživatele, když jde o HR krok: nástroj LinkedInu, konverzace o náboru nebo zaměstnancích, nebo HR slova v textu zprávy (uchazeč, pohovor, inzerát, nábor, nástup…). Prochází každý nástroj konektoru a ptá se jen u akcí, které posílají zprávu nebo pozvánku lidem (název obsahuje `send`, `reply`, `forward`, `invite`, `share`, `respond`, `post_message`, `schedule_message`, vytvoření chatu nebo události v kalendáři), a u nástrojů LinkedInu a náborových systémů (zveřejnění inzerátu). Obecné zveřejnění (`publish_workflow`, `publish_form`, `create_post`), čtení, hledání, koncepty zpráv, nástroje samotného Claude (chat, projekty, dokumenty, prohlížeč) ani GitHub nehlídá. Konverzaci označí jako HR jen podle jednoznačně HR zadání (uchazeč, pohovor, inzerát, nábor, výpověď, pracovní smlouva, nástup nového kolegy) nebo použitého skillu pluginu; obecná slova (zaměstnanci, mzdy, na pozici) rozhodují jen v textu odesílané zprávy. Mimo HR mlčí.

Hlídač pozná HR krok podle slov, takže zprávu bez HR slov v konverzaci, která HR nevypadá, nezachytí. Když hook nemůže běžet (chybí `sh`), Claude Code volání pustí.

**Cowork:** hlídač běží, když plugin rozdá admin organizace (Organization settings → Plugins & skills, s nastaveným okruhem uživatelů). Test 4. 11. 2026: model v novém úkolu viděl pět pravidel z hooku a značka konverzace vznikla v `/tmp` virtuálního stroje Cowork. U pluginu nahraného jen do vlastního účtu (Customize → Plugins) se hooky ve stejný den nespustily (Cowork na desktopu). V cloudové relaci Cowork hlídač 10. 12. 2026 běžel i u pluginu nahraného do vlastního účtu; desktop od 4. 11. znovu ověřen není. Plugin proto nasazuj přes organizaci, tím je hlídač zajištěný v obou případech. Bez hlídače chrání jen výchozí potvrzení Cowork u odesílacích nástrojů konektorů a pravidla ve skillech.

**Doporučení pro admina Cowork:** u odesílacích nástrojů konektorů (odeslat e-mail, poslat zprávu, zveřejnit) ponech „vždy se ptát“ a uživatelům řekni, ať u nich neklikají na „Always allow“. Je to pojistka nezávislá na pluginu i na modelu.

Po připojení nového konektoru (např. ATS nebo LinkedIn Hiring Pro) zkontroluj, že názvy jeho odesílacích nástrojů zachytí vzor `ODESLANI` (nebo `HR_NASTROJE`) v `hooks/hr-hlidac.sh`.

## Právní předpisy nejsou konektor

Zákony se **nikdy** neberou z konektorů (SharePoint, Notion, Drive…), ani když tam leží jejich kopie. Jediný zdroj je e-Sbírka (`e-sbirka.gov.cz`) a pro EU EUR-Lex (`eur-lex.europa.eu`; když automatům nic nevrátí, stejný dokument z Cellaru Úřadu pro publikace, `publications.europa.eu`) přes skill `pravni-overeni` a skript `scripts/esbirka.py`.

Aby skript v Cowork fungoval, musí admin Team plánu povolit síťový přístup na všechny tři domény (`e-sbirka.gov.cz`, `eur-lex.europa.eu`, `publications.europa.eu`). Bez toho plugin čte jen uložený snímek `reference/pravni-snimek.json`, a pokud je prázdný, právní údaje neuvádí.
