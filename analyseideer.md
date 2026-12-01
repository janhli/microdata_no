# Analyseideer – mødre som har født i Akershus

Forslag til videre analyser basert på [skript/fodsler_akershus.txt](skript/fodsler_akershus.txt)
(fødsler 2021–2025 der mor var bosatt i Akershus, med mors kjennetegn ved fødselen).

Første versjon 2026-11-03. Oppdater status når en analyse starter eller er ferdig.

Metoder som finnes i microdata.no: `logit`, `mlogit`, `regress`, `regress-panel` (faste effekter),
`regress-panel-diff` (diff-in-diff), Kaplan-Meier og Cox (overlevelsesanalyse), `oaxaca`, `coefplot`.
Se `metadata/manual/brukermanual/Avansert analyse/` i microdata-no-skillen.

## Oversikt

| # | Analyse | Ekstra arbeid | Prioritet | Status |
|---|---|---|---|---|
| 1 | Flytting etter fødsel | Lite | Høy | Ikke startet |
| 2 | «Barnestraffen» – arbeid og inntekt etter fødsel | Middels | Høy | Ikke startet |
| 3 | Innvandrerkvinner: fødsel, intro og arbeid | Middels | Middels | Ikke startet |
| 4 | Lavinntekt rundt fødselen | Lite | Høy | Ikke startet |
| 5 | Tid til neste barn | Middels | Middels | Ikke startet |
| 6 | Fruktbarhet per kommune | Lite | Middels | Ikke startet |

Forslag til rekkefølge: start med **1** og **4**, som gir mye for lite ekstra arbeid. Ta deretter **2**,
som er mest interessant, men også mest arbeid.

---

## 1. Flytter småbarnsfamiliene etter fødselen?

**Problemstilling:** Flytter familiene fra de sentrale kommunene (Bærum, Asker, Lillestrøm) til mindre
sentrale kommuner, eller ut av fylket, de første årene etter fødselen? Hvem flytter inn fra Oslo like før
en fødsel?

- **Metode:** Sammenlign mors bosted før og etter fødselen, og lag flyttestrømmer mellom kommunene.
  Bruk `logit` for sannsynligheten for å flytte, forklart med paritet, inntekt, eie/leie og landbakgrunn.
- **Relevans:** Regional planlegging, boligpolitikk og dimensjonering av barnehager og skoler.
- **Tilrettelegging:** Bostedsvariablene finnes allerede. Legg til bosted 1–3 år etter fødselen.
  Fødsler i 2021–2023 kan følges i 2–3 år, fordi `BEFOLKNING_KOMMNR_FORMELL` går til 1.1.2026.
  Ta med `BOFORHOLD_EIE_LEIE`.

## 2. Arbeidstilknytning etter fødsel – «barnestraffen»

**Problemstilling:** Hvor mye faller mødrenes inntekt og sysselsetting etter en fødsel, og henter de seg inn
igjen? Er det forskjell mellom innvandrere og norskfødte, og etter utdanning? Hvordan er det for fedrene?

- **Metode:** Hendelsesstudie med paneldata (`import-panel`). Følg yrkesinntekten og sysselsettingen fra
  3 år før til 3 år etter fødselen, og bruk `regress-panel` med faste effekter. Hent fedrene via `fnr_far`.
- **Relevans:** Likestillings- og integreringspolitikk.
- **Tilrettelegging:** Inntektsdataene (`INNTEKT_WYRKINNT`) og `ARBSTATUS_PERS_STATUS8` går til 2024.
  For å få oppfølging etter fødselen bør analysen bruke fødsler fra 2017–2021, ikke 2021–2025.

## 3. Innvandrerkvinner: fødsel, introduksjonsprogram og veien til arbeid

**Problemstilling:** Hva betyr en fødsel kort tid etter bosetting for veien til arbeid? Er det forskjell på
kvinner som føder under introduksjonsprogrammet og kvinner som føder etter det?

- **Metode:** Bruk `logit` for om kvinnen er sysselsatt 2–3 år etter fødselen, forklart med intro-status,
  botid, innvandringsgrunn, utdanning og samlivsstatus. Bruk eventuelt overlevelsesanalyse for tiden fra
  bosetting til første jobb.
- **Relevans:** Fylkeskommunens ansvar for voksenopplæring, karriereveiledning og integrering.
- **Tilrettelegging:** Legg til arbeidsstatus etter fødselen. Intro-status (`introgr`), botid og
  innvandringsgrunn finnes allerede.

## 4. Hvem havner i lavinntekt ved fødsel?

**Problemstilling:** Hva kjennetegner barnefamilier med lavinntekt rundt fødselen? Hvor mye forklarer
henholdsvis samlivsform, arbeidstilknytning og landbakgrunn?

- **Metode:** Bruk `logit` for lavinntekt (EU-60) med alle forklaringsvariablene samtidig, og vis resultatene
  med `coefplot`. Bruk `oaxaca` for å dele opp inntektsforskjellen mellom innvandrere og øvrige i
  forskjeller i utdanning, arbeid og andre forhold.
- **Tilrettelegging:** Lite. Alt finnes i datasettet (`lavinnt`, `ies`, `samliv`, `arbstatus`, `landbak`,
  `utdniv`).

## 5. Tid til neste barn

**Problemstilling:** Hvor lang tid går det fra første til andre barn, og hvem får et barn til? Varierer det
med utdanning, inntekt, bolig og kommune?

- **Metode:** Kaplan-Meier og Cox-regresjon for tiden fra første fødsel til neste.
- **Tilrettelegging:** Ta med førstefødsler (`BEFOLKNING_PARITET` = 1) fra rundt 2015, slik at
  oppfølgingen blir lang nok. Neste fødsel finnes via `fnr_mor`.

## 6. Fruktbarhet per kommune

**Problemstilling:** Hvordan varierer fruktbarheten mellom kommunene i Akershus, og hvordan utvikler den seg?

- **Metode:** Fødsler per 1000 kvinner 15–49 år, etter alder og kommune. Sammenlign med SSBs tall som
  kvalitetssjekk.
- **Tilrettelegging:** Lite. Kvinner 15–49 år per kommune må hentes som nevner.

---

## Egne småanalyser (startet)

| Analyse | Skript | Status |
|---|---|---|
| Julebarn: gir juler med mange fridager på hverdager flere fødsler i september? | `skript/julebarn.txt` | Ferdig: ingen støtte for hypotesen (se under) |
| Ukrainske flyktninger (2022+): fødsler etter bosetting og fars bakgrunn | `skript/ukrainske_fodsler.txt` | Kjørt, se under |

### Julebarn – resultat første kjøring (2026-11-03)

Resultat: `resultat/res_julebarn.txt`. Barn født i Norge 1990–2025, 2,1 mill. fødsler.

- **Microdata:** Septembers andel av fødslene i aug–okt øker med 0,09 prosentpoeng per ekstra fridag
  (p = 0,06, klyngerobuste standardfeil på år). Fra 1 til 5 fridager er det +0,37 prosentpoeng
  (33,2 % → 33,5 %), om lag 1 % flere septemberfødsler eller 50–60 barn per år i hele landet.
- **Ingen dose-respons:** Snittene for 1–5 fridager er 33,2 / 33,1 / 32,9 / 33,3 / 33,5 %.
  Jul med 3 fridager ligger lavest.
- **Kalendereffekt:** Ukedagen for julaften bestemmer også hvor mange hverdager september har året etter
  (korrelasjon 0,43). Planlagte fødsler (keisersnitt, igangsettinger) skjer mest på hverdager.
- **Lokal kontroll:** Regresjon på årstallene fra tabellen, med septembers andel av hverdagene i aug–okt
  som kontroll, halverer effekten. Den blir da langt fra signifikant (t = 0,77, mot 1,68 uten kontroll).
- **Konklusjon så langt:** Ingen støtte for hypotesen. Den svake sammenhengen skyldes i hovedsak antall
  hverdager i september.
- **Andre kjøring (kontroll og placebo):**
  - **3a:** Med kontroll for hverdager blir effekten av fridager +0,05 prosentpoeng per dag
    (p = 0,47), mot +0,09 (p = 0,06) uten kontroll. Effekten halveres og forsvinner, som i den
    lokale analysen.
  - **3b:** Fortsatt ingen dose-respons. Bare jul med 3 fridager skiller seg ut, og den ligger lavere.
  - **4a placebo:** Fridager «påvirker» junifødsler, som er unnfanget i september:
    −0,10 prosentpoeng per dag (p = 0,04). Effekten er like stor som den opprinnelige
    septembereffekten, men med motsatt fortegn. Med kontroll for hverdager i juni (4b) blir den −0,07
    (p = 0,12).
- **Konklusjon:** Hypotesen får **ikke** støtte. Variabelen for fridager fanger opp hvordan kalenderen
  faller året etter, ikke unnfangelser i jula. Placebotesten viser at kalendermønsteret alene gir
  «signifikante» utslag av samme størrelse. Status: **Ferdig.** Begrensning: vi har bare fødselsmåned,
  ikke dato.

### Ukrainske flyktninger – resultat første kjøring (2026-11-03)

Resultat: `resultat/res_ukrainske_fodsler.txt`.

- **Kontroll av metoden:** SFT for alle kvinner blir 1,39 (2023), 1,42 (2024) og 1,46 (2025), nær SSBs
  offisielle tall. Metoden fungerer.
- **Fruktbarhet:** Ukrainske flyktninger har SFT ≈ 0,75 alle tre årene, omtrent halvparten av
  øvrige (1,38–1,48) og andre innvandrere (1,45–1,49). Ukrainere som kom før 2022 ligger på 1,15–1,23.
  Akershus ligger på samme nivå som resten av landet.
- **Har de født i Norge?** 5,5 % av flyktningkvinnene (15–49 år ved ankomst) har født etter ankomst.
  For dem som kom i 2022, har 5,3 % født et barn unnfanget i Norge, med topp i alderen 25–34 år ved
  ankomst (11–12 %).
- **Far:** 1532 barn er født etter mors ankomst. 64 % har en ukrainsk far som også kom i 2022 eller senere,
  2 % en ukrainsk far som bodde i Norge fra før, 5 % en norsk far og 16 % en far med annen landbakgrunn
  (om lag 2/3 europeisk). 13 % har ingen registrert far. I Akershus er andelen ukrainske fedre lavere (54 %)
  og andelen med annen landbakgrunn høyere (24 %).
- **Familiegjenforente** er bare 100–250 kvinner. Tallene er usikre. 60 % av barna deres har far med
  annen landbakgrunn.

### Fødsler i Akershus – merknader etter første kjøring (2026-11-03)

- **Datafeil:** `BEFOLKNING_PARITET` mangler for alle barn født i 2025. Tabellene med paritet er nå
  begrenset til 2021–2024.
- **Kvalitetssjekk:** Kommunetallene virker rimelige (6500–7300 fødsler per år).
- **Innvandrermødre:** 35 % av fødslene er til innvandrermødre (Lørenskog 45 %, Ullensaker 46 %).
- **Lavinntekt:** 7,6 % av fødslene, mot 25 % blant enslige og 24 % blant mødre med afrikansk landbakgrunn.
- **Foreldrepenger:** 96 % blant sysselsatte, 15–19 % blant mødre på tiltak eller under utdanning.
  Foreldrepenger følger altså arbeidstilknytningen tett og gir lite ny informasjon.

## Mindre analyser

- **Trangboddhet** blant familier med nyfødte, etter landbakgrunn og kommune (`BOFORHOLD_TRANGBODD`, går til
  1.1.2024).
- **Enslige mødre:** hvem de er, og bruk av overgangsstønad etter fødselen (`ENSLIGOVGFDT_MOTTAK`).
- **Fødemåned:** sesongmønster etter landbakgrunn. Lite viktig, men lett å få til.
- **Likekjønnede par:** små tall, så bare beskrivende tabeller på fylkesnivå.

---

# Helse, landbakgrunn og eldre innvandrere

Analyseplan, status og resultater for H1–H8 står i
[analyser/eldre_innvandrere/notater/analyseplan.md](analyser/eldre_innvandrere/notater/analyseplan.md).

---

## Forbehold

- **Prikking:** Små grupper undertrykkes. Regresjoner tåler det bedre enn detaljerte tabeller. Analyser på
  fylkesnivå eller med grove kommunegrupper.
- **Sammenheng og årsak:** Analyse 2 og 3 viser sammenhenger, ikke årsaker. Hendelsesstudien i analyse 2 er det
  nærmeste vi kommer en årsaksanalyse.
- **Dataslutt:** Mange variabler (inntekt, trygd, arbeidsstatus, utdanning) går bare til 2024. Analyser som
  trenger oppfølging etter fødselen, må bruke eldre fødselskull.
