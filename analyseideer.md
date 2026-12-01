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

Bakgrunn: Et arrangement om at befolkningen blir både mer mangfoldig og eldre. Spørsmålene var
hvordan helse og behov for helsetjenester varierer med landbakgrunn og oppholdstid, om alle får den
helsehjelpen de trenger, og hva som skjer når flere innvandrere blir eldre. Første versjon 2026-11-30.

**Viktig begrensning:** Microdata.no har ingen helseregistre (KPR/KUHR, NPR, IPLOS, Reseptregisteret,
Dødsårsaksregisteret). Helse og bruk av tjenester må måles indirekte, gjennom trygdeytelser,
bosted/boform og dødelighet. Spørsmålet om alle får den hjelpen de trenger, kan bare belyses, ikke
besvares direkte.

Bakgrunnsvariabler i alle analysene: `BEFOLKNING_LANDBAK3GEN`, `BEFOLKNING_INVKAT`,
`BEFOLKNING_INNGRUNN1`, `BEFOLKNING_FORSTDATO` (botid) og `BEFOLKNING_INNALDER`.

| # | Analyse | Spørsmål i temaet | Prioritet | Status |
|---|---|---|---|---|
| H1 | Uføretrygd og AAP etter landbakgrunn, botid og innvandringsgrunn | Helse | Høy | **v1 klar:** `analyser/eldre_innvandrere/skript/ufore_aap_landbakgrunn.txt` |
| H2 | Sykefravær etter landbakgrunn og yrke | Helse | Middels | **Kjørt v1:** `analyser/eldre_innvandrere/skript/sykefravar_landbakgrunn.txt` |
| H3 | Dødelighet etter landbakgrunn og botid («healthy immigrant») | Helse | Middels | Ikke startet |
| H4 | Institusjonsomsorg (sykehjem) blant eldre etter landbakgrunn | Helsehjelp | Høy | **Kjørt v1 og v2, v3 klar:** `analyser/eldre_innvandrere/skript/eldre_innvandrere_sykehjem.txt` (hele landet) |
| H5 | Grunn- og hjelpestønad: får grupper med høyt behov ytelsene? | Helsehjelp | Lav | Ikke startet |
| H6 | Eldre innvandrere i dag og om 10–20 år (antall, geografi) | Eldre innvandrere | Middels | **Kjørt v1:** `analyser/eldre_innvandrere/skript/eldre_innvandrere_framover.txt` |
| H7 | Levekår for eldre innvandrere: alene, flergenerasjon, lavinntekt, trangbodd | Eldre innvandrere | Høy | **v1 klar:** `analyser/eldre_innvandrere/skript/eldre_innvandrere_levekar.txt` |
| H8 | Innvandrere i helse- og omsorgsyrker | Eldre innvandrere | Middels | **Kjørt v1.1:** `analyser/eldre_innvandrere/skript/eldre_innvandrere_omsorgsyrker.txt` |

Forslag: **H1**, **H4** og **H7/H8** dekker til sammen alle tre spørsmålene i temaet.

## H1. Uføretrygd og AAP etter landbakgrunn og botid

- **Mål:** Andel 30–66 år med uføretrygd (`ARBSTATUS_AKT_VARIGUF`) eller AAP (`ARBSTATUS_AKT_ARBAP`)
  i november 2024, etter landgruppe × botid × innvandringsgrunn. Bruk `logit` med kontroll for alder.
- **Problemstilling:** Er forskjellene der fra starten, eller vokser de med botiden (slitasje i
  tunge yrker)? Alder ved første uføretrygd kan finnes med forløpet `UFOERP2011FDT_MOTTAK`.
- **v1 (2026-12-01):** `analyser/eldre_innvandrere/skript/ufore_aap_landbakgrunn.txt`. Del A: bosatte 30–66 år,
  uføretrygd og AAP november 2024 etter landgruppe, alder, kjønn, botid, innvandringsgrunn, utdanning og
  fylke (Akershus egen tabell). Logit med og uten utdanning, og for innvandrere med botid og
  innvandringsgrunn. Del B: sysselsatte 30–56 år i 2015, uføretrygd/AAP i 2024 etter yrke i 2015
  (H8-gruppene pluss renhold og bygg), logit med og uten kontroll for yrke.

## H2. Sykefravær etter landbakgrunn og yrke

- **Mål:** Sykefraværsprosent per person: `SYKEFRAVAR_SYKEFRAVAR_DAGSVERK1` /
  `SYKEFRAVAR_AVTALTE_DAGSVERK1` (går til 2026-03).
- **Problemstilling:** Skyldes forskjellene landbakgrunn eller yrkessammensetning
  (`ARBLONN_ARB_YRKE_STYRK08`)?
- **v1 (2026-12-01):** `analyser/eldre_innvandrere/skript/sykefravar_landbakgrunn.txt`. Lønnstakere 16–69 år
  november 2025. Legemeldt sykefraværsprosent per person for hele 2025 (fire kvartaler, alle jobber,
  summert per person fra jobbdata). Tabeller etter landgruppe, botid, yrkesgruppe (som H8), alder og
  arbeidsfylke. Regresjoner med og uten kontroll for yrke på tosiffernivå.

### H2 – resultat (2026-12-01)

Resultat: `analyser/eldre_innvandrere/resultat/res_sykefravar_landbakgrunn.txt`. 2,64 mill. lønnstakere. Legemeldt
sykefravær 2025, snitt per person 4,95 % (menn 3,6 %, kvinner 6,4 %).

- **Litt høyere fravær uten kontroll for yrke:** Innvandrere fra Øst-Europa og Asia har 5,8 %, Afrika
  5,2 %, mot 4,8 % for ikke-innvandrere. Flere har noe legemeldt fravær (42–44 % mot 35 %), men nesten
  like mange har høyt fravær (9 % mot 8 %).
- **Yrket forklarer nesten hele forskjellen:** Med samme alder og kjønn har Øst-Europa +0,77 prosentpoeng,
  Asia +0,66 og Afrika +0,48. Med kontroll for yrke (40 grupper) blir det −0,01 (Øst-Europa), +0,19
  (Asia) og −0,48 (Afrika). Innenfor samme yrke har alle landgrupper lavere odds for høyt fravær
  (OR 0,82–0,98).
- **Lavere fravær i helse- og omsorgsyrkene:** Innvandrere som er helsefagarbeidere har 8,0 %, mot 9,7 %
  for andre helsefagarbeidere (høyt fravær 13 % mot 17 %). Innenfor helse og omsorg har alle
  landgrupper lavere fravær enn ikke-innvandrere, mest Afrika (−1,6 prosentpoeng).
- **Fraværet øker med botid:** Innvandrere med under 5 års botid har 1,9 prosentpoeng lavere fravær enn
  ikke-innvandrere i samme yrke. Med 20 års botid eller mer har de 1,1 prosentpoeng høyere. Blant
  asiatiske innvandrere går snittet fra 2,3 % til 7,6 %. Det kan være slitasje, men også at
  nyankomne er friskere (selektert), har midlertidige jobber eller ikke kjenner ordningene.
- **Eldre innvandrere:** 60–69 år har 7,3 % mot 5,7 % for ikke-innvandrere.
- **Geografi:** Forskjellen er størst i Oslo (5,4 % mot 3,8 %) og Akershus (6,1 % mot 4,7 %). I Nordland,
  Troms og Finnmark har innvandrere lavere fravær enn andre. I Akershus har innvandrere høyere fravær
  i de fleste yrkesgrupper, også utenfor helse og omsorg (5,8 % mot 4,4 %).
- **Forbehold:** Snittet er per person, ikke vektet etter dagsverk, og bare legemeldt fravær. Egenmeldinger
  er ikke med. Sammenhengen med botid kan skyldes hvem som blir værende i Norge og i arbeid.

## H3. Dødelighet etter landbakgrunn

- **Mål:** Bosatte 50+ per 1.1.2015 følges til 1.1.2026 med `BEFOLKNING_DOEDS_DATO`. Kaplan-Meier/Cox
  etter landgruppe og botid.
- **Forbehold:** Noen flytter ut av landet før de dør (laks-bias), så dødeligheten blir for lav for
  innvandrere.

## H4. Hvem bor på sykehjem?

- **Mål:** Institusjon = ikke i privathusholdning (`INNTEKT_KODE_PRIVATHUSH1 = '0'`, 31.12.2023).
  Tilleggsmål: omsorgsbolig o.l. (`BOFORHOLD_BYGNINGSTYPE` 151/159/721/722/729) og bor med voksne
  barn (`BEFOLKNING_REGSTAT_HUSHTYP` 1.7.x / 2.x).
- **Behov:** alder, kjønn, sivilstand og død i 2024–2025 (siste leveår).
- **Merk:** `BOFORHOLD_*` gjelder bare privathusholdninger. Sykehjemsbeboere finnes derfor ikke der,
  og institusjon må hentes fra `INNTEKT_KODE_PRIVATHUSH1`.
- **Videre:** Hvis landsresultatet er interessant, kan det kjøres på fylkesnivå (Akershus mot landet).

### H4 – resultat første kjøring (2026-11-30)

Resultat: `analyser/eldre_innvandrere/resultat/res_eldre_innvandrere_sykehjem.txt`. 915 000 bosatte 67+, hvorav
59 000 innvandrere.

- **Målet fanger for få:** Bare 3,5 % av 80+ er «ikke i privathusholdning», noe som er altfor lavt for
  sykehjem. Ytterligere 3,9 % bor i omsorgsbygg, trolig mange i sykehjemsbygg. v2 bruker en bred
  definisjon (721/722/729).
- **Asylmottak forstyrrer:** Østeuropeere 67–74 år (3,2 %) og innvandrere med under 10 års botid
  (6,5 %) hadde høy andel på «institusjon». Dette er trolig ukrainske flyktninger fra 2022–2023 i
  mottak. v2 holder dem som kom i 2022 eller senere utenfor.
- **Familieomsorg (robust funn):** 27–34 % av innvandrere fra Øst-Europa, Asia og Afrika bor med voksne
  barn eller i en flerfamiliehusholdning, mot 8–9 % av andre eldre. Andelen er like høy i alle
  aldersgrupper.
- **Institusjon:** Asiatiske innvandrere 80+ har lavest andel (1,8 % mot 3,5 %). Etter kontroll for
  alder, kjønn, sivilstand og død er forskjellen ikke signifikant (OR 0,89). Sivilstand forklarer
  mye: å ikke ha ektefelle gir OR 6–12.
- **Mange nye eldre framover:** 34 000 innvandrere er 67–74 år, mot 12 600 som er 80+. Asia og
  Øst-Europa har 7 ganger så mange i den yngste gruppen.
- **Teknisk:** Andeler under ca. 1 % ble vist som 0 med `summarize(...) mean`. v2 bruker `rowpct`.

### H4 – resultat andre kjøring (2026-11-30, v2)

Resultat: `analyser/eldre_innvandrere/resultat/res_eldre_innvandrere_sykehjem_v2.txt` (avrundet).

- **Målet fanger fortsatt bare om lag halvparten.** Med den brede definisjonen er 4,9 % av alle 80+ på
  institusjon, og 12,8 % av alle 90+. SSB har langt flere på sykehjem. Mange beboere står trolig med
  hjemmeadresse. Bruk tallene til å sammenligne grupper, ikke til nivåer.
- **Mottak bekreftet:** Av innvandrere 67+ som kom i 2022–2023, er 9,6 % «ikke i privathusholdning», mot
  1,4 % av alle andre. 3 300 av de 3 900 kommer fra Øst-Europa, de fleste trolig fra Ukraina. Disse er holdt utenfor.
- **Ufiltrert er forskjellene tydelige** (80+, bred definisjon): ikke-innvandrere 4,9 %, Asia 3,0 %,
  Afrika 3,8 %, Øst-Europa 5,4 %. Blant 75+ som døde i 2024–2025 var 12,1 % av ikke-innvandrerne på
  institusjon, mot 6,2 % av dem fra Asia. 32 % av de asiatiske innvandrerne bodde med voksne barn,
  mot 8,5 % av ikke-innvandrerne.
- **Kontrollert forsvinner de fleste forskjellene:** Med samme alder, kjønn, sivilstand og død i
  2024–2025 er det ingen signifikant forskjell for Asia (OR 0,97), Norden, Vest-Europa eller Øst-Europa.
  Asiatiske eldre er yngre, også innenfor 80+, og det forklarer det meste av det lave rånivået.
  Sivilstand ser ut til å bety mindre for forskjellen (andelen gifte er omtrent som hos andre). **Unntak: Afrika
  har OR 1,8** (p < 0,001), men gruppen er liten (ca. 50 på institusjon blant 75+).
- **Botid:** Blant innvandrere 75+ som kom før 2022, har de med under 10 års botid langt lavere
  sannsynlighet for institusjon (OR ca. 3 for alle med lengre botid). De som kom sent i livet, bor oftere med
  barn (34 %).
- **Feil i v2, rettet i v3:** Treveistabellene (4, 5, 7, 8, 10) viste aldersfordeling innen Ja/Nei,
  ikke andel Ja. Sivilstand «ukjent» ga OR 0 og 35 iterasjoner. Begge er rettet i v3, men
  hovedkonklusjonene står seg uten disse tabellene.
- **Fylkesnivå:** Gir trolig lite for institusjon. Bare ca. 50–300 innvandrere 80+ per landgruppe per fylke,
  og bare noen få av dem på institusjon. For «bor med voksne barn» og antall eldre innvandrere (H6) kan
  fylkesnivå fungere.

## H5. Grunn- og hjelpestønad

- `HJELPSTFDT_MOTTAK` / `GRUNNSTFDT_MOTTAK` etter landbakgrunn, sammenholdt med behov fra H1.
  Et gap kan tyde på at rettighetene er lite kjent.

## H6. Eldre innvandrere framover

- Antall innvandrere 55–66, 67–79 og 80+ etter landgruppe og fylke/kommune. Avklar om Gran skal være
  med hvis analysen gjelder Akershus.
- **Avklart 2026-12-01:** Akershus uten Gran.
- **v1 (2026-12-01):** `analyser/eldre_innvandrere/skript/eldre_innvandrere_framover.txt`. Bosatte 45+ 1.1.2026
  etter landgruppe, alder, fylke og kommune i Akershus. Utviklingen for 67+ 2011–2026. Tiårskohort
  2016–2026 (bosatt, død, utvandret) som grunnlag for et grovt anslag for 2036/2046 uten ny
  innvandring. Tilstrømming: 67+ i 2026 som ikke bodde i Norge i 2016.

### H6 – resultat første kjøring (2026-12-01)

Resultat og anslag: `analyser/eldre_innvandrere/resultat/res_eldre_innvandrere_framover.txt`.

- **I dag:** 69 400 innvandrere 67+ (7,2 % av alle 67+), hvorav 15 000 er 80+. 6 400 kom i 2022 eller
  senere, 5 300 av dem fra Øst-Europa (trolig Ukraina).
- **Rask vekst:** 24 800 i 2011, 33 800 i 2016, 45 900 i 2021 og 69 400 i 2026. Asia gikk fra 4 100 til
  18 300.
- **Anslag uten ny innvandring:** 124 000 i 2036 og 193 000 i 2046 (11 % og 16 % av alle 67+). Antallet 77+
  tredobles til 73 000 i 2046. Veksten kommer fra Asia og Øst-Europa, som hver går fra 18 000 til 60 000.
  Ikke-innvandrere 67+ øker bare 14 %.
- **Akershus (uten Gran):** 11 700 innvandrere 67+ i dag, anslagsvis 20 700 i 2036 og 33 100 i 2046.
  Asia er største gruppe (3 800 nå, 12 100 i 2046). Lørenskog har høyest andel: 30 % av 57–66-åringene
  og 18 % av 67–79-åringene er innvandrere. Lillestrøm, Ullensaker og Rælingen har 24 % blant 57–66.
- **Geografi:** Andelen innvandrere blant 67–79 er 20,5 % i Oslo og 11,1 % i Akershus, mot 4–5 % i
  Nordland, Troms, Trøndelag og Møre og Romsdal.
- **Utvandring:** 14–24 % av europeiske innvandrere 47–66 år flyttet ut i løpet av ti år, mot 4–7 % fra
  Asia og Afrika. Asiatiske og afrikanske innvandrere blir altså i Norge når de blir gamle.
- **Datafeil:** 32–35 % av asiatiske og afrikanske innvandrere som var 87+ i 2016, står som bosatt i 2026
  (97+ år). Trolig dødsfall i utlandet som ikke er registrert. Påvirker anslaget lite.
- **Forbehold:** Anslaget er ikke en framskriving. Det forutsetter dødelighet og utvandring som i
  2016–2026 og ingen ny innvandring. Uten 2022+ kom bare 5 % av dagens innvandrere 67+ de siste ti årene,
  så ny innvandring betyr lite for de eldste. Ukrainerne kan reise hjem. Sammenlign med SSBs
  befolkningsframskrivinger for innvandrere før tallene brukes utad.

## H7. Levekår for eldre innvandrere

- 67+: aleneboende, bor med voksne barn eller i flerfamiliehusholdning, supplerende stønad
  (`ARBSTATUS_AKT_SUPPL`), lavinntekt EU-60 og trangboddhet (`BOFORHOLD_TRANGBODD`).
- **v1 (2026-11-30):** `analyser/eldre_innvandrere/skript/eldre_innvandrere_levekar.txt`. Privathusholdninger
  1.1.2024, uten dem som kom 2022+. Lavinntekt 2023, supplerende stønad og alderspensjon (nov. 2023),
  trangbodd og eie/leie (1.1.2024). Logit for lavinntekt med og uten boform (skjuler det å bo med
  voksne barn lav egen inntekt?), aleneboende, og supplerende stønad etter botid.

### H7 – resultat første kjøring (2026-11-30)

Resultat: `analyser/eldre_innvandrere/resultat/res_eldre_innvandrere_levekar.txt` (avrundet). 899 000 bosatte 67+
i privathusholdning, hvorav 55 000 innvandrere (uten dem som kom 2022+).

- **Lavinntekt er hovedfunnet:** 41 % av eldre innvandrere fra Øst-Europa og Afrika og 35 % fra Asia har
  lavinntekt (EU-60), mot 8,7 % av ikke-innvandrerne. Med samme alder, kjønn, sivilstand og boform er
  oddsratioen 15–17. Innvandrere fra Norden ligger likt med ikke-innvandrerne.
- **Aleneboende er mest utsatt:** 60–65 % av de aleneboende fra Øst-Europa, Asia og Afrika har
  lavinntekt, mot 22 % av aleneboende ikke-innvandrere. Blant 80+ er 22–27 % av disse gruppene
  aleneboende med lavinntekt, mot 14,5 %.
- **Det å bo med barna skjuler noe av forskjellen:** For Asia øker oddsratioen fra 11,7 til 15,1 når
  boform er med, og for Øst-Europa fra 14,4 til 16,7. For Afrika er den uendret (17). Blant asiatiske
  innvandrere som bor med voksne barn, har 18 % lavinntekt, mot 62 % av dem som bor alene.
- **Botid:** Lavinntekt faller fra 45–53 % ved under 20 års botid til 12,5 % ved 40+ (OR 0,10).
  Supplerende stønad er hyppigst ved 20–29 års botid (14 %). Flyktninger har 23 %.
- **Kort botid gir verken pensjon eller stønad:** 71 % av innvandrerne med under 10 års botid mottar ikke
  alderspensjon, og bare 8 % har supplerende stønad. De fleste av dem bor trolig med barna. Det
  kan henge sammen med forsørgelseskravet ved familiegjenforening (ikke kontrollert). 13 % mangler
  lavinntektsstatus.
- **Trangbodd:** 9–12 % av eldre fra Asia og Afrika, mot 0,8 %. Nesten bare de som bor med voksne
  barn (20–27 %).
- **Leie:** 33 % av eldre fra Afrika og 18–21 % fra Asia og Øst-Europa leier, mot 10 %.
- **Aleneboende:** Med samme sivilstand bor asiatiske eldre sjeldnere alene (OR 0,50), afrikanske
  oftere (OR 1,38). De andre gruppene er som ikke-innvandrerne.
- **Forbehold:** Lavinntekt tar ikke hensyn til formue. Ikke-innvandrere eier oftere bolig, så
  forskjellen i økonomisk handlingsrom er trolig enda større.

### H7 – resultat andre kjøring med formue (2026-12-01, v2)

Resultat: `analyser/eldre_innvandrere/resultat/res_eldre_innvandrere_levekar_v2.txt`. Formue i husholdningen
(beregnet bruttoformue med bolig til markedsverdi, minus gjeld, summert over alle i husholdningen) og
bankinnskudd, ved utgangen av 2023. Tabell 0–19 er som i v1.

- **Formuen forsterker forskjellen:** Når lavinntekt kombineres med nettoformue under 1 mill., øker
  oddsratioene mot ikke-innvandrere: Afrika fra 17,5 til 32,8, Øst-Europa fra 16,7 til 20,7 og Asia
  fra 15,1 til 18,3. Innvandrere fra Norden går fra 0,86 til 1,15. Lavinntekt alene undervurderer
  forskjellen i økonomisk handlingsrom.
- **Ikke-innvandrere med lavinntekt har ofte formue:** 63 % av dem har over 1 mill. i nettoformue,
  33 % over 3 mill. (typisk en nedbetalt bolig). Blant innvandrere med lavinntekt har 53 % fra
  Øst-Europa, 50 % fra Asia og 72 % fra Afrika under 250 000 kr.
- **Aleneboende har nesten ingenting:** Median nettoformue i husholdningen er 3,1 mill. for aleneboende
  ikke-innvandrere, mot 222 000 kr (Øst-Europa), 166 000 kr (Asia) og 24 000 kr (Afrika). Median
  bankinnskudd er 382 000 kr mot 23 000–50 000 kr. 44–55 % av de aleneboende fra disse gruppene
  har både lavinntekt og formue under 1 mill., mot 8,7 % av aleneboende ikke-innvandrere.
- **Par og de som bor med barna har formue:** Median 3,7–4,5 mill. for par fra Øst-Europa, Asia og
  Afrika, mot 5,2 mill. for ikke-innvandrere. Forskjellen er altså størst for dem som bor alene.
- **Ingen buffer:** 16–26 % av eldre fra Øst-Europa, Asia og Afrika har lavinntekt og under 50 000 kr i
  bankinnskudd, mot 1,8 % av ikke-innvandrerne.
- **Botid:** Sjansen for både lavinntekt og lav formue faller jevnt med botiden (OR 0,05 ved 40+ år mot
  under 10 år). Kvinnelige innvandrere har lavere risiko enn menn (OR 0,76).
- **Forbehold:** 4–6 % av innvandrerne fra Øst-Europa, Asia og Afrika mangler formuesdata. Formue i
  utlandet er ikke med. Grensene (1 mill., 50 000 kr) er egne valg, ikke SSB-definisjoner.

## H8. Hvem gir omsorgen?

- Andel innvandrere blant sykepleiere, helsefagarbeidere og pleiemedarbeidere (STYRK08 2221, 5321,
  5322 o.l.), etter landbakgrunn, med utvikling 2015–2026. Se også helsearbeider-skriptene i
  JOSliper-repoet.
- **v1 (2026-12-01):** `analyser/eldre_innvandrere/skript/eldre_innvandrere_omsorgsyrker.txt`. Sysselsatte
  november 2025 (yrke i hovedarbeidsforholdet): andel innvandrere i seks helse- og omsorgsyrkesgrupper,
  landbakgrunn, største land, botid, alder og arbeidssted (fylke, kommune i Akershus). Utvikling 2015–2025
  for hele landet. Eldreomsorg og sykehus bare for 2019, siste år med næring.
- v1 stoppet ved tabell 4: `rowsort` må skrives `rowsort()` med parenteser. Rettet i v1.1.

### H8 – resultat (2026-12-01, v1.1)

Resultat: `analyser/eldre_innvandrere/resultat/res_eldre_innvandrere_omsorgsyrker.txt`.

- **Pleieyrkene har flest innvandrere:** 26,5 % av helsefagarbeiderne og 25,2 % av andre pleie- og
  omsorgsarbeidere er innvandrere (46 000 personer), mot 19,6 % i andre yrker. Sykepleiere 14,5 %, leger
  22,5 %, vernepleiere 9,2 %.
- **Innvandrerne erstatter dem som slutter:** Fra 2015 til 2025 ble det 9 800 færre helsefagarbeidere uten
  innvandrerbakgrunn og 12 000 flere innvandrere. Andelen innvandrere økte fra 14,3 % til 26,5 %. Blant
  sykepleiere fra 11,0 % til 14,5 %. Andelen leger med innvandrerbakgrunn har stått stille på 22 %.
- **Pensjonsbølgen forsterker det:** 34,6 % av helsefagarbeiderne uten innvandrerbakgrunn er 55 år eller
  eldre, mot 15,8 % av innvandrerne. Andelen innvandrere vil fortsette å øke.
- **Fra Asia og Afrika:** I pleieyrkene kommer 32–36 % av innvandrerne fra Asia og 28–32 % fra Afrika
  (i andre yrker 26 % og 9 %). Største land: Eritrea (4 900), Filippinene (4 600), Somalia (3 000),
  Polen (2 200), Thailand (2 000). Blant sykepleiere: Filippinene, Polen, Sverige, Litauen, Spania.
  Det er de samme landgruppene som får mange flere eldre (H6).
- **Lang botid:** Halvparten av innvandrerne blant helsefagarbeiderne har bodd i Norge i 10–19 år,
  bare 4 % under 5 år. Veien går trolig via utdanning i Norge. I andre pleieyrker har 35 % under ti års botid.
- **Akershus og Oslo høyest:** Innvandrere er 38,5 % av pleie- og omsorgsarbeiderne med arbeidssted i
  Akershus og 40,8 % i Oslo, mot 18 % i Trøndelag og Innlandet. Blant sykepleiere har Akershus høyere
  andel (25,4 %) enn Oslo (22,8 %). I Bærum er over halvparten (51 %) av pleie- og omsorgsarbeiderne
  innvandrere, i Rælingen 49 %, i Nordre Follo 45 %.
- **Eldreomsorgen mer enn sykehusene (2019):** 19,7 % av alle ansatte i eldreomsorgen var innvandrere,
  mot 11,9 % på sykehus. Sykepleiere: 17,7 % mot 8,9 %. Helsefagarbeidere: 21,1 % mot 10,8 %.
- **Forbehold:** Yrke gjelder hovedarbeidsforholdet. Næring finnes ikke etter 2019, så eldreomsorgen
  kan ikke følges etter det. Andelene for Akershus gjelder arbeidssted, ikke bosted.

---

## Forbehold

- **Prikking:** Små grupper undertrykkes. Regresjoner tåler det bedre enn detaljerte tabeller. Analyser på
  fylkesnivå eller med grove kommunegrupper.
- **Sammenheng og årsak:** Analyse 2 og 3 viser sammenhenger, ikke årsaker. Hendelsesstudien i analyse 2 er det
  nærmeste vi kommer en årsaksanalyse.
- **Dataslutt:** Mange variabler (inntekt, trygd, arbeidsstatus, utdanning) går bare til 2024. Analyser som
  trenger oppfølging etter fødselen, må bruke eldre fødselskull.
