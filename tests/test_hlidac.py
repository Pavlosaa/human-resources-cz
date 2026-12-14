"""Testy hlídače HR kroků (hooks/hr-hlidac.sh a hooks/hooks.json).

Spuštění: python3 -m unittest discover -s tests
"""
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent
SKRIPT = PLUGIN / "hooks" / "hr-hlidac.sh"
HOOKS = json.loads((PLUGIN / "hooks" / "hooks.json").read_text(encoding="utf-8"))


class Hlidac(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = self._tmp.name

    def tearDown(self):
        self._tmp.cleanup()

    def prostredi(self):
        env = {"TMPDIR": self.tmp, "PATH": "/usr/bin:/bin"}
        env.update({k: v for k, v in os.environ.items() if k in ("LANG", "LC_ALL", "LC_CTYPE")})
        return env

    def spust(self, rezim, vstup):
        data = vstup if isinstance(vstup, str) else json.dumps(vstup, ensure_ascii=False, separators=(",", ":"))
        r = subprocess.run(["sh", str(SKRIPT), rezim], input=data.encode("utf-8"),
                           capture_output=True, env=self.prostredi(), timeout=10)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r.stdout.decode("utf-8").strip()

    def odeslani(self, nastroj, vstup_nastroje, relace="r1", **navic):
        d = {"session_id": relace, "transcript_path": "/x/t.jsonl", "cwd": "/x",
             "hook_event_name": "PreToolUse", "tool_name": nastroj, "tool_input": vstup_nastroje}
        d.update(navic)
        return self.spust("odeslani", d)

    def zepta_se(self, vystup):
        return json.loads(vystup)["hookSpecificOutput"]["permissionDecision"] == "ask" if vystup else False


class TestOdeslani(Hlidac):
    def test_odmitnuti_uchazece(self):
        v = self.odeslani("mcp__Gmail__send_message",
                          {"to": "jana@example.invalid", "body": "Děkujeme za zájem o pozici účetní, rozhodli jsme se jinak."})
        self.assertTrue(self.zepta_se(v))

    def test_pozvanka_na_pohovor(self):
        v = self.odeslani("mcp__M365__outlook_send_mail", {"body": "Zveme Vás na pohovor ve čtvrtek."})
        self.assertTrue(self.zepta_se(v))

    def test_anglicky_interview(self):
        v = self.odeslani("mcp__M365__outlook_send_mail", {"body": "We would like to invite you to an interview."})
        self.assertTrue(self.zepta_se(v))

    def test_text_bez_diakritiky(self):
        v = self.odeslani("mcp__Slack__slack_send_message", {"text": "Uchazeci na pozici vyvojare jsou v tabulce."})
        self.assertTrue(self.zepta_se(v))

    def test_linkedin_vzdy(self):
        v = self.odeslani("mcp__lnk__linkedin_create_job_draft", {"title": "Specialista"})
        self.assertTrue(self.zepta_se(v))

    def test_tvary_s_diakritikou(self):
        for veta in ["Posílám inzerát k odsouhlasení.", "Výsledek výběrového řízení", "ve výběrovém řízení",
                     "Návrh pracovního poměru", "Životopis v příloze", "Náborová kampaň"]:
            with self.subTest(veta):
                self.assertTrue(self.zepta_se(self.odeslani("mcp__x__send_email", {"body": veta}, relace=veta[:3])))

    def test_prazdny_vstup(self):
        self.assertTrue(self.zepta_se(self.spust("odeslani", "")))

    def test_porada_mlci(self):
        v = self.odeslani("mcp__Gmail__send_message", {"to": "petr@example.com", "body": "Porada se přesouvá na 14:00."})
        self.assertEqual(v, "")

    def test_slozka_s_hr_nazvem_mlci(self):
        v = self.odeslani("mcp__Gmail__send_message", {"body": "Posílám zápis z porady."},
                          cwd="/Users/x/nabor-2026/uchazeci")
        self.assertEqual(v, "")

    def test_mezery_v_json(self):
        data = json.dumps({"session_id": "r9", "tool_name": "mcp__x__send_email",
                           "tool_input": {"body": "Výsledek výběrového řízení"}}, ensure_ascii=False, indent=2)
        self.assertTrue(self.zepta_se(self.spust("odeslani", data)))


class TestOznaceniKonverzace(Hlidac):
    def test_hr_zadani_prida_pravidla_a_oznaci(self):
        v = self.spust("zadani", {"session_id": "r2", "prompt": "Vyber nejlepšího uchazeče a ostatní odmítni."})
        kontext = json.loads(v)["hookSpecificOutput"]["additionalContext"]
        self.assertIn("rozhoduje člověk", kontext)
        self.assertIn("Souhlas daný předem není potvrzení", kontext)
        self.assertLessEqual(len(kontext), 1000)
        # V označené konverzaci se ptá i u zprávy bez HR slov.
        v = self.odeslani("mcp__mock__send_email", {"body": "Bohužel to tentokrát nevyšlo."}, relace="r2")
        self.assertTrue(self.zepta_se(v))

    def test_hr_skill_oznaci(self):
        self.assertEqual(self.spust("skill", {"session_id": "r3", "tool_name": "Skill",
                                              "tool_input": {"skill": "human-resources-cz:nastup"}}), "")
        v = self.odeslani("mcp__Slack__slack_send_message", {"text": "Ahoj"}, relace="r3")
        self.assertTrue(self.zepta_se(v))

    def test_bezne_zadani_nic_neprida(self):
        self.assertEqual(self.spust("zadani", {"session_id": "r4", "prompt": "Shrň mi poslední e-maily od Petra."}), "")
        v = self.odeslani("mcp__Slack__slack_send_message", {"text": "Ahoj"}, relace="r4")
        self.assertEqual(v, "")

    def test_jiny_skill_neoznaci(self):
        self.spust("skill", {"session_id": "r5", "tool_name": "Skill", "tool_input": {"skill": "pdf"}})
        self.assertEqual(self.odeslani("mcp__Slack__slack_send_message", {"text": "Ahoj"}, relace="r5"), "")

    def test_relace_se_neovlivnuji(self):
        self.spust("zadani", {"session_id": "r6", "prompt": "Připrav nástup nové kolegyně."})
        self.assertEqual(self.odeslani("mcp__Slack__slack_send_message", {"text": "Ahoj"}, relace="r7"), "")


class TestNastroje(Hlidac):
    """V HR konverzaci se ptá jen u nástrojů, které posílají nebo zveřejňují."""

    def setUp(self):
        super().setUp()
        self.spust("zadani", {"session_id": "hr", "prompt": "Připrav pozvánky pro uchazeče."})

    def test_odesilaci_nastroje_se_ptaji(self):
        for n in ["mcp__mock__send_email", "mcp__Microsoft_365__outlook_send_mail", "mcp__Gmail__send_message",
                  "mcp__Microsoft_365__teams_send_chat_message", "mcp__Gmail__reply", "mcp__Gmail__forward",
                  "mcp__Slack__slack_send_message", "mcp__Slack__slack_schedule_message",
                  "mcp__Microsoft_365__outlook_create_event", "mcp__Microsoft_365__outlook_respond_to_event",
                  "mcp__Microsoft_365__teams_create_chat", "mcp__Microsoft_365__outlook_send_draft",
                  "mcp__Google_Drive__share_file", "mcp__hubspot__SendEmail",
                  "mcp__Notion__notion-calendar-create-events"]:
            with self.subTest(n):
                self.assertTrue(self.zepta_se(self.odeslani(n, {"text": "Ahoj"}, relace="hr")))

    def test_cteni_a_koncepty_projdou(self):
        for n in ["mcp__Gmail__search_threads", "mcp__Gmail__get_message", "mcp__Gmail__create_draft",
                  "mcp__Microsoft_365__outlook_create_draft", "mcp__Microsoft_365__outlook_create_reply_draft",
                  "mcp__Slack__slack_send_message_draft", "mcp__Microsoft_365__outlook_calendar_search",
                  "mcp__Microsoft_365__sharepoint_search", "mcp__Microsoft_365__sharepoint_copy_item",
                  "mcp__Microsoft_365__teams_list_chats", "mcp__Google_Drive__read_file_content",
                  "mcp__Notion__notion-calendar-list-events", "mcp__github__get_job_logs",
                  "mcp__LinkedIn__getJobs", "mcp__Notion__notion-create-pages",
                  # nástroje samotného Claude a GitHub
                  "mcp__hearthbot__post_message", "mcp__hearthbot__no_reply_needed", "mcp__hearthbot__post_widget",
                  "mcp__hearthbot__message_coordinator", "mcp__claude-code-remote__send_later",
                  "mcp__Claude_Docs__batch", "mcp__github__add_reply_to_pull_request_comment"]:
            with self.subTest(n):
                self.assertEqual(self.odeslani(n, {"text": "Ahoj"}, relace="hr"), "")

    def test_linkedin_a_nabor_vzdy_i_mimo_hr(self):
        for n in ["mcp__lnk__linkedin_create_job_draft", "mcp__mock__linkedin_publish_job",
                  "mcp__LinkedIn__createJobPosting", "mcp__ats__move_candidate", "mcp__jobs__create_job_posting", "mcp__x__publish_job_ad"]:
            with self.subTest(n):
                self.assertTrue(self.zepta_se(self.odeslani(n, {"title": "Specialista"}, relace="jina")))


class TestHranice(Hlidac):
    """Nálezy z kontroly kódu: velká písmena, přílohy, cesty, lomítko, zaměstnanci."""

    def test_velka_pismena_s_diakritikou(self):
        for veta in ["NÁBOR 2027", "ŽIVOTOPIS", "VÝBĚROVÉ ŘÍZENÍ"]:
            with self.subTest(veta):
                self.assertTrue(self.zepta_se(self.odeslani("mcp__x__send_email", {"subject": veta}, relace=veta[:2])))

    def test_priloha_v_base64_nespusti_dotaz(self):
        priloha = "QUJDmzdEnastupKANDIDxyz0123456789" * 20
        v = self.odeslani("mcp__x__send_email", {"body": "Posílám fakturu.", "attachment": priloha})
        self.assertEqual(v, "")

    def test_cesta_k_priloze_nespusti_dotaz(self):
        v = self.odeslani("mcp__x__send_email", {"body": "Posílám zápis.", "file_path": "/Users/x/nabor-2026/zapis.pdf"})
        self.assertEqual(v, "")

    def test_lomitko_oznaci_konverzaci(self):
        for prikaz in ["/human-resources-cz:firemni-pravidla kolik mám dní volna", "/vyberove-rizeni-dodavatel grafik"]:
            with self.subTest(prikaz):
                relace = prikaz[1:5]
                self.assertIn("additionalContext", self.spust("zadani", {"session_id": relace, "prompt": prikaz}))
                self.assertTrue(self.zepta_se(self.odeslani("mcp__x__send_email", {"body": "Ahoj"}, relace=relace)))

    def test_zamestnanci(self):
        for veta in ["Dobrý den, posíláme výpověď.", "Informace pro zaměstnance k nástupu"]:
            with self.subTest(veta):
                self.assertTrue(self.zepta_se(self.odeslani("mcp__x__send_email", {"body": veta}, relace=veta[:4])))


class TestMimoHr(Hlidac):
    """Hlídač nezasahuje do práce, která s HR nesouvisí (n8n, formuláře, technická zadání)."""

    def test_zverejneni_workflow_v_hr_konverzaci_mlci(self):
        # Hlášeno 7. 11. 2026: dotaz u mcp__reti-n8n__publish_workflow v Claude Code.
        self.spust("zadani", {"session_id": "hr", "prompt": "Připrav pozvánky pro uchazeče."})
        for n in ["mcp__reti-n8n__publish_workflow", "mcp__Airtable__publish_form",
                  "mcp__Airtable__publish_interface", "mcp__cms__create_post", "mcp__x__schedule_job_run", "mcp__ci__cancel_job",
                  "mcp__Notion__notion-create-comment", "mcp__x__post_comment"]:
            with self.subTest(n):
                self.assertEqual(self.odeslani(n, {"workflowId": "8qq0e1GvCWOH54Qf"}, relace="hr"), "")

    def test_bezne_zadani_s_obecnymi_slovy_neoznaci(self):
        for i, prompt in enumerate([
                "Workflow pošle upozornění na chyby zaměstnancům.",
                "Uprav export mezd v n8n, ať běží v noci.",
                "Release candidate 2.5 nasaď na test.",
                "Posuň kurzor na pozici 10.",
                "Tahle data mají malou výpovědní hodnotu.",
                "Zpracuj přepis interview s uživateli.",
                "Nástupní stanice je Florenc."]):
            relace = f"t{i}"
            with self.subTest(prompt):
                self.assertEqual(self.spust("zadani", {"session_id": relace, "prompt": prompt}), "")
                self.assertEqual(self.odeslani("mcp__Slack__slack_send_message", {"text": "Hotovo"}, relace=relace), "")

    def test_hr_zadani_dal_oznaci(self):
        for i, prompt in enumerate([
                "Připrav nástup nové kolegyně.", "Napiš inzerát na účetní.", "Kandidát Novák chce vyšší mzdu.",
                "Pošli mu výpověď ve zkušební době.", "Naplánuj pohovory na čtvrtek.",
                "Připrav pracovní smlouvu.", "Zkontroluj zivotopisy."]):
            relace = f"h{i}"
            with self.subTest(prompt):
                self.assertIn("additionalContext", self.spust("zadani", {"session_id": relace, "prompt": prompt}))
                self.assertTrue(self.zepta_se(self.odeslani("mcp__x__send_email", {"body": "Ahoj"}, relace=relace)))


class TestMeziRelacemi(Hlidac):
    """Hlášeno 26. 11. 2026: dotaz u zprávy jiné relaci Claude (katastr ČÚZK, LV)."""

    ZPRAVA = ("Úkol: dohledej u ČÚZK, co je řízení Z-7900161/1997 u LV 61, k.ú. Křečovice u Neveklova. "
              "Pavel to schválil, včetně placeného generujInfoORizeni (10 Kč). Postup: nejdřív bezplatné "
              "najdiRizeni v PROD prostředí. Výsledek pošli zpět sem a zapiš do docs/ v repu n8n. Hesla WSDP neopakuj.")

    def test_zprava_relaci_v_hr_konverzaci_mlci(self):
        self.spust("zadani", {"session_id": "hr", "prompt": "Připrav pozvánky pro uchazeče."})
        for n in ["mcp__ccd_session__send_message", "mcp__sessions__send_message",
                  "mcp__Notion__notion-send-message-to-session", "mcp__agents__send_to_agent"]:
            with self.subTest(n):
                self.assertEqual(self.odeslani(n, {"session_id": "88756a92", "message": self.ZPRAVA}, relace="hr"), "")

    def test_zprava_relaci_s_hr_ukolem_se_pta(self):
        for zprava in ["Pošli odmítnutí všem uchazečům z tabulky.", "Pozvi kandidáta Nováka na pohovor."]:
            with self.subTest(zprava):
                v = self.odeslani("mcp__ccd_session__send_message", {"message": zprava}, relace="jina")
                self.assertTrue(self.zepta_se(v))

    def test_session_id_v_tool_input_neplete_relaci(self):
        # Cílová relace je označená, odesílající ne: e-mail bez HR slov projde.
        self.spust("zadani", {"session_id": "cil", "prompt": "Připrav pozvánky pro uchazeče."})
        v = self.odeslani("mcp__Gmail__send_message", {"session_id": "cil", "body": "Porada v 14:00."}, relace="zdroj")
        self.assertEqual(v, "")

    def test_email_v_hr_konverzaci_se_pta_dal(self):
        self.spust("zadani", {"session_id": "hr2", "prompt": "Připrav pozvánky pro uchazeče."})
        v = self.odeslani("mcp__Gmail__send_message", {"body": "Bohužel to tentokrát nevyšlo."}, relace="hr2")
        self.assertTrue(self.zepta_se(v))

    def test_zminka_pluginu_a_cesty_neoznaci(self):
        for i, prompt in enumerate([
                "Oprav hook v pluginu human-resources-cz, plete se do jiných relací.",
                "Přečti docs/onboarding/README.md a shrň ho.",
                "EPO parser vrací kandidáty na shodu LV, zkontroluj párování.",
                "Druhý kandidát na příčinu je timeout v n8n."]):
            relace = f"m{i}"
            with self.subTest(prompt):
                self.assertEqual(self.spust("zadani", {"session_id": relace, "prompt": prompt}), "")
                self.assertEqual(self.odeslani("mcp__Slack__slack_send_message", {"text": "Hotovo"}, relace=relace), "")

    def test_lomitko_za_novym_radkem(self):
        self.assertIn("additionalContext", self.spust("zadani", {"session_id": "nl", "prompt": "Ahoj\n/nastup Jana"}))


class TestCeskeNazvySkillu(Hlidac):
    """0.7.0: skilly přejmenovány česky; staré anglické lomítkové příkazy hlídač bere dál."""
    NOVE = ["odmenovani", "nabidka-prace", "priprava-pohovoru", "nastup", "planovani-tymu",
            "personalni-report", "hodnoceni-vykonu", "firemni-pravidla", "vyber-uchazecu"]
    STARE = ["comp-analysis", "draft-offer", "interview-prep", "onboarding", "org-planning",
             "people-report", "performance-review", "policy-lookup", "recruiting-pipeline"]

    def test_nove_i_stare_prikazy_oznaci(self):
        for i, nazev in enumerate(self.NOVE + self.STARE):
            for j, prompt in enumerate([f"/{nazev} test", f"/human-resources-cz:{nazev}", f"/human-resources-cz-2:{nazev} test", f"Zítra /{nazev}"]):
                relace = f"cz{i}-{j}"
                with self.subTest(prompt):
                    self.assertIn("additionalContext", self.spust("zadani", {"session_id": relace, "prompt": prompt}))
                    self.assertTrue(self.zepta_se(self.odeslani("mcp__x__send_email", {"body": "Ahoj"}, relace=relace)))

    def test_cizi_plugin_s_priponou_neoznaci(self):
        # Cowork přidá k názvu pluginu příponu -2, když je v účtu plugin se stejným názvem.
        # Přípona smí být jen číselná a jen u human-resources-cz.
        for i, prompt in enumerate(["/human-resources-cz-beta:nastup test", "/jiny-plugin-2:nastup test"]):
            with self.subTest(prompt):
                self.assertNotIn("additionalContext", self.spust("zadani", {"session_id": f"pp{i}", "prompt": prompt}))

    def test_nastup_bez_lomitka_ani_cesta_neoznaci(self):
        for i, prompt in enumerate(["Přečti docs/nastup/README.md a shrň ho.", "/nastupiste 3 je zavřené",
                                    "nastup do vlaku je v 8:10", "Uprav web/nabidka-prace.html"]):
            relace = f"cn{i}"
            with self.subTest(prompt):
                self.assertEqual(self.spust("zadani", {"session_id": relace, "prompt": prompt}), "")

    def test_kontext_jmenuje_nove_nazvy(self):
        kontext = json.loads(self.spust("zadani", {"session_id": "cz-k", "prompt": "/nastup test"}))["hookSpecificOutput"]["additionalContext"]
        for nazev in ["vyber-uchazecu", "priprava-pohovoru", "nastup", "nabidka-prace"]:
            self.assertIn(nazev, kontext)
        for nazev in self.STARE:
            self.assertNotIn(nazev, kontext)


class TestKandidatMimoHr(Hlidac):
    """Hlášeno 7. 12. 2026: dotaz u zprávy jiné relaci Claude o n8n workflow (parcely, LV, ledger),
    kde parcely „zůstaly kandidáti“."""

    ZPRAVA = ("F38 G2: A je hotové, „A znovu“ prošlo; jdu na B a potřebuju vědět, jak uděláš C.\n"
              "- `done` A posunul z `TIMED_OUT` na `DONE`: `priceCzkReported` 30, `ownersSheet` written. "
              "T1, st. T2 a T3 jsou `DONE`, T4 držený a T5 bez LV zůstaly kandidáti.\n"
              "- Ledger má přesně 3 × 10 Kč a pozdní `progress` nic nezdvojil. Detail ukazuje „Hotovo“, "
              "4 parcely, „Zaplaceno 30 Kč“ a odkaz na záložku Vlastníci.\n"
              "**C**: jak vložíš vadný prvek? Dej vědět, až bude DEV připravené; C potvrdím až potom.")

    def test_zprava_relaci_s_technickym_kandidatem_mlci(self):
        for n in ["mcp__ccd_session__send_message", "mcp__sessions__send_message"]:
            with self.subTest(n):
                self.assertEqual(self.odeslani(n, {"session_id": "b5a36f60", "message": self.ZPRAVA}, relace="n8n"), "")

    def test_technicky_kandidat_v_zadani_neoznaci(self):
        for i, prompt in enumerate([self.ZPRAVA, "Release candidate 2.1 je na stagingu, pošli changelog.",
                                    "Které parcely zůstaly kandidáti na nákup LV?"]):
            relace = f"k{i}"
            with self.subTest(prompt[:40]):
                self.assertEqual(self.spust("zadani", {"session_id": relace, "prompt": prompt}), "")
                self.assertEqual(self.odeslani("mcp__Slack__slack_send_message", {"text": "Hotovo"}, relace=relace), "")

    def test_kandidat_v_hr_kontextu_se_pta_dal(self):
        for zprava in ["Napiš odmítnutí kandidátovi Novákovi.", "Kandidát na pozici analytika chce vyšší mzdu.",
                       "Pošli kandidátce pozvánku na úterý.", "Reply to the candidate with our offer."]:
            with self.subTest(zprava):
                self.assertTrue(self.zepta_se(self.odeslani("mcp__ccd_session__send_message", {"message": zprava},
                                                            relace="kh")))
                self.assertIn("additionalContext", self.spust("zadani", {"session_id": "kz", "prompt": zprava}))

    def test_email_uchazeci_se_pta_i_bez_oznaceni(self):
        # Obsah e-mailu se dál posuzuje širokým výčtem HR slov, i se samotným „kandidát“.
        for body in ["Dobrý den, děkujeme za zájem, bohužel jsme vybrali jiného kandidáta.",
                     "Milá uchazečko, zveme vás na druhé kolo."]:
            with self.subTest(body):
                self.assertTrue(self.zepta_se(self.odeslani("mcp__Gmail__send_message",
                                                            {"to": "jana@example.com", "body": body}, relace="e")))


class TestBalicek(unittest.TestCase):
    def test_hlida_vsechny_nastroje_konektoru(self):
        matchery = [s["matcher"] for s in HOOKS["hooks"]["PreToolUse"]]
        self.assertEqual(matchery, ["Skill", "^mcp__"])

    def test_skript_je_v_hooks_a_odkazuje_na_koren_pluginu(self):
        for skupiny in HOOKS["hooks"].values():
            for s in skupiny:
                for h in s["hooks"]:
                    self.assertIn("${CLAUDE_PLUGIN_ROOT}/hooks/hr-hlidac.sh", h["command"])
        self.assertTrue(SKRIPT.exists())


if __name__ == "__main__":
    unittest.main()
