#!/bin/sh
# Hlídač HR kroků pluginu human-resources-cz. Spouští ho hooks/hooks.json.
#
#   zadani    (UserPromptSubmit) HR zadání: označí konverzaci a přidá pravidla pluginu.
#   skill     (PreToolUse Skill) použitý skill pluginu: označí konverzaci.
#   odeslani  (PreToolUse nástroj konektoru): u HR zprávy lidem nebo u nástroje
#             LinkedInu či náborového systému se zeptá. Ostatní nástroje
#             (workflow, formuláře, databáze) nechává být i v HR konverzaci.
#             Zprávy jiné relaci nebo agentovi Claude posuzuje jen podle
#             jejich obsahu, označení konverzace u nich neplatí.
#
# Mimo HR mlčí. Když skript běží, ale kontrola se nepovede, zeptá se. Když hook
# vůbec neběží (chybí sh), Claude Code volání pustí; proto ho doplňuje nastavení
# konektorů v Cowork (CONNECTORS.md). Používá jen sh, grep, sed, tr a find.

rezim=$1
vstup=$(cat) || vstup=""

pole() { # hodnota prvního textového pole $1 z JSON vstupu (nejvyšší úroveň
  # je v JSONu od Claude Code první; tool_input může mít vlastní session_id)
  printf '%s' "$vstup" | grep -o -e "\"$1\" *: *\"[^\"]*\"" | head -n 1 |
    sed -e "s/^\"$1\" *: *\"//" -e 's/"$//'
}

# Text ke kontrole: bez cest a složek (název složky sám nemá vyvolat dotaz), bez
# identifikátorů a dlouhých kódů (přílohy v base64) a s malými písmeny
# s diakritikou, protože grep -i je v locale C nepřevádí.
text=$(printf '%s' "$vstup" | sed -E \
  -e 's/"[A-Za-z_]*(path|dir|cwd)" *: *"[^"]*"//g' \
  -e 's/"[A-Za-z_]*_id" *: *"[^"]*"//g' \
  -e 's#[A-Za-z0-9+/=_-]{40,}##g' \
  -e 's/Á/á/g; s/Č/č/g; s/Ď/ď/g; s/É/é/g; s/Ě/ě/g; s/Í/í/g; s/Ň/ň/g; s/Ó/ó/g' \
  -e 's/Ř/ř/g; s/Š/š/g; s/Ť/ť/g; s/Ú/ú/g; s/Ů/ů/g; s/Ý/ý/g; s/Ž/ž/g' \
  -e 's/kandid[^ ]* (na|pro) (shod|párov|parov|match|příčin|pricin|řešen|resen|oprav|fix|merge|slouč|slouc|release|verz)//g')

relace=$(pole session_id | tr -cd 'A-Za-z0-9_-')
znacka=""
[ -n "$relace" ] && znacka="${TMPDIR:-/tmp}/human-resources-cz-hr-$relace"
oznac() { [ -n "$znacka" ] && : > "$znacka" 2>/dev/null; return 0; }

# Slova, podle kterých se pozná HR zadání nebo HR zpráva. ASCII tvary pokrývají
# texty bez diakritiky. Hooky mohou běžet v locale C, kde grep pracuje s bajty:
# znaky s diakritikou proto nedávej do [ ], jen do ( | ), a „.{1,4}“ počítej
# i na dvoubajtová písmena.
HR_SLOVA='uchaze|kandid|pohovor|inzer(á|a)t|ivotopis|nábor|nabor|výběrov.{1,4} řízen|vyberov.{1,3} rizen|přijímac|prijimac|o pozici|na pozici|pro pozici|pracovn.{1,6} pom(ě|e)r|pracovn.{1,6} smlouv|nabídk.{1,4} (práce|zaměstnání)|nabidk.{1,4} (prace|zamestnani)|zkušební dob|zkusebni dob|nástup|nastup|mzd|zaměstnan|zamestnan|výpově|vypove|candidate|applicant|interview|recruit|hiring|job offer|job post'
# Užší výběr pro označení celé konverzace podle zadání. Obecná slova (mzda,
# zaměstnanci, nástup, na pozici, candidate, interview) se běžně objevují i mimo
# HR, například v technické práci; ta rozhodují jen u textu samotné zprávy.
HR_ZADANI='uchaze|pohovor|inzer(á|a)t|ivotopis|nábor|nabor|výběrov.{1,4} řízen|vyberov.{1,3} rizen|přijímac.{1,6} (řízen|pohovor)|prijimac.{1,4} (rizen|pohovor)|pracovn.{1,6} pom(ě|e)r|pracovn.{1,6} smlouv|nabídk.{1,4} (práce|zaměstnání)|nabidk.{1,4} (prace|zamestnani)|zkušební dob|zkusebni dob|výpově(ď|di|dí)|vypoved($|[^n])|nástup.{0,4} (nov|koleg|zaměstn)|nastup.{0,4} (nov|koleg|zamestn)|nov.{1,4} (zaměstnan|zamestnan|koleg)|applicant|recruit|job offer|job post'
# „Kandidát“ je běžné i v technické práci (kandidáti na shodu, parcely, které
# „zůstaly kandidáti“, release candidate). Za HR ho hlídač bere jen tehdy, když
# text zároveň mluví o pozici, pohovoru, pozvánce, odmítnutí, nabídce, životopisu,
# mzdě nebo nástupu.
KANDIDAT='kandid(á|a)t|candidate'
KANDIDAT_KONTEXT='pozic|pohovor|interview|pozv|odmítn|odmitn|zamítn|zamitn|nabídk|nabidk|offer|ivotopis|(^|[^a-z])cv([^a-z]|$)|resum|mzd|nástup|nastup|přijmout|prijmout|zaměstn|zamestn|hiring|recruit'
# Přímé spuštění skillu pluginu lomítkem na začátku zadání nebo za mezerou.
# Samotná zmínka pluginu nebo cesta (docs/nastup) konverzaci neoznačí.
# Anglické názvy skillů (do 0.6.x) zůstávají ve výčtu kvůli zvyku uživatelů;
# odebrat až po nasazení 0.8.0 u uživatelů (nejdříve ve verzi 0.9.0).
HR_SKILLY='(^|[" ]|\\n)/(human-resources-cz(-[0-9]+)?:)?(odmenovani|nabidka-prace|priprava-pohovoru|nastup|planovani-tymu|personalni-report|hodnoceni-vykonu|firemni-pravidla|pravni-overeni|vyber-uchazecu|vyberove-rizeni-dodavatel|zahajeni-naboru|comp-analysis|draft-offer|interview-prep|onboarding|org-planning|people-report|performance-review|policy-lookup|recruiting-pipeline)([" \\]|$)'
# Nástroje, které se týkají náboru vždy (LinkedIn, náborové systémy). Samotné
# „job“ nestačí: tak se jmenují i úlohy v CI, plánovačích a workflow.
HR_NASTROJE='linkedin|jobs?[-_]?(post|offer|ad|listing|opening|draft)|recruit|candidate|applicant|talent|hiring'
# Akce, které posílají zprávu nebo pozvánku lidem. Obecné „publish“, „post“
# a „schedule“ sem nepatří: zveřejní workflow, formulář nebo stránku, ne zprávu
# uchazeči. Zveřejnění inzerátu hlídá HR_NASTROJE.
ODESLANI='send|reply|forward|invite|share(_|-|$)|[_-]share|schedule[-_]?message|post[-_]?message|respond|create_?chat|(create|update)[-_]?event'
# Nástroje samotného Claude (chat, projekty, dokumenty, prohlížeč, relace) a
# GitHub: nic neposílají uchazečům ani zaměstnancům, hlídač je nechává být.
INTERNI='^mcp__(hearthbot|claude-code-remote|remote-devices|github|Claude_[A-Za-z]+|claude-in-chrome|computer-use|cowork|scheduled-tasks|session_info|mcp-registry)__'
# Zprávy jiné relaci, agentovi nebo koordinátorovi Claude (send_message
# v Claude Code desktop, notion-send-message-to-session apod.). Nejdou
# uchazeči ani zaměstnanci; ptá se jen, když samotný text zadává HR krok.
MEZI_RELACEMI='session|agent|dispatch|coordinator|teammate|ccd_'
# Akce, které jen čtou (na začátku názvu akce nebo za _ či -).
CTENI='(^|[_-])(get|list|search|read|fetch|find|query|download|view|describe)([_A-Z-]|s?$)'

obsahuje() { # 0 = text obsahuje vzor $1, 1 = neobsahuje, jinak chyba
  printf '%s' "$text" | grep -E -i -q -e "$1"
}

hr_zadani() { # 0 = text zadává HR krok, 1 = ne, jinak chyba
  obsahuje "$HR_ZADANI"
  r=$?; [ $r -eq 1 ] || return $r
  obsahuje "$KANDIDAT"
  r=$?; [ $r -eq 0 ] || return $r
  obsahuje "$KANDIDAT_KONTEXT"
}

zeptej_se() {
  printf '%s\n' '{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"ask","permissionDecisionReason":"HR plugin: krok se týká uchazečů nebo zaměstnanců. Před odesláním nebo zveřejněním zkontroluj konečný text a adresáta a teprve pak povol."}}'
  exit 0
}

case "$rezim" in
  zadani)
    # Úklid značek starších než 7 dní.
    find "${TMPDIR:-/tmp}" -maxdepth 1 -name 'human-resources-cz-hr-*' -mtime +7 -exec rm -f {} + 2>/dev/null
    if obsahuje "$HR_SKILLY" || hr_zadani; then
      oznac
      printf '%s\n' '{"hookSpecificOutput":{"hookEventName":"UserPromptSubmit","additionalContext":"Toto zadání se týká HR (nábor, uchazeči nebo zaměstnanci). Platí pravidla pluginu human-resources-cz: 1) Než začneš, načti odpovídající skill pluginu human-resources-cz (například vyber-uchazecu, zahajeni-naboru, priprava-pohovoru, nastup, nabidka-prace). 2) O uchazečích rozhoduje člověk. Nevybírej, neřaď a neodmítej je sám; u každého kritéria uveď jen splňuje, nesplňuje nebo nejasné. 3) Odmítnutí, pozvánky a nabídky připrav jen jako koncept. 4) Nic neodesílej, nezveřejňuj ani nezakládej v cizím systému, dokud uživatel v této konverzaci neviděl konečný text a adresáta a teprve potom to nepotvrdil. Souhlas daný předem není potvrzení. 5) Firemní údaje ber jen ze souboru firmy, které se případ týká (reference/firmy/); údaje jiné firmy nepoužij ani na pokyn."}}'
    fi
    exit 0 ;;
  skill)
    obsahuje 'human-resources-cz' && oznac
    exit 0 ;;
  odeslani)
    [ -n "$vstup" ] || zeptej_se
    nastroj=$(pole tool_name)
    [ -n "$nastroj" ] || zeptej_se
    printf '%s' "$nastroj" | grep -E -q -e "$INTERNI" && exit 0
    akce=${nastroj##*__}
    # Čtení a koncepty ve vlastní schránce nehlídá; koncept na LinkedInu nebo
    # v náborovém systému ale vzniká venku, ten hlídá.
    if printf '%s' "$nastroj" | grep -E -i -q -e "$HR_NASTROJE"; then
      printf '%s' "$akce" | grep -E -q -e "$CTENI" && exit 0
      zeptej_se
    fi
    printf '%s' "$akce" | grep -E -i -q -e "$ODESLANI" || exit 0
    printf '%s' "$akce" | grep -E -q -e "$CTENI" && exit 0
    # Koncept zprávy se nehlídá, odeslání hotového konceptu (send_draft) ano.
    if printf '%s' "$akce" | grep -E -i -q -e 'draft'; then
      printf '%s' "$akce" | grep -E -i -q -e '(send|publish)[_-]?draft' || exit 0
    fi
    # Zpráva jiné relaci Claude: rozhoduje jen obsah, ne označení konverzace.
    if printf '%s' "$nastroj" | grep -E -i -q -e "$MEZI_RELACEMI"; then
      hr_zadani
      case $? in
        1) exit 0 ;;
        *) zeptej_se ;;
      esac
    fi
    [ -n "$znacka" ] && [ -e "$znacka" ] && zeptej_se
    obsahuje "$HR_SLOVA"
    case $? in
      0) oznac; zeptej_se ;;
      1) exit 0 ;;
      *) zeptej_se ;;
    esac ;;
  *)
    exit 0 ;;
esac
