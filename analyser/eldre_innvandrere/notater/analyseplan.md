# Helse, landbakgrunn og eldre innvandrere – analyseplan og resultater

Bakgrunn: Et arrangement om at befolkningen blir både mer mangfoldig og eldre. Spørsmålene var
hvordan helse og behov for helsetjenester varierer med landbakgrunn og oppholdstid, om alle får den
helsehjelpen de trenger, og hva som skjer når flere innvandrere blir eldre. Første versjon 2026-11-30. Flyttet fra `analyseideer.md` 2026-12-01.
Skript ligger i `../skript/`, resultater i `../resultat/`.

**Viktig begrensning:** Microdata.no har ingen helseregistre (KPR/KUHR, NPR, IPLOS, Reseptregisteret,
Dødsårsaksregisteret). Helse og bruk av tjenester må måles indirekte, gjennom trygdeytelser,
bosted/boform og dødelighet. Spørsmålet om alle får den hjelpen de trenger, kan bare belyses, ikke
besvares direkte.

Bakgrunnsvariabler i alle analysene: `BEFOLKNING_LANDBAK3GEN`, `BEFOLKNING_INVKAT`,
`BEFOLKNING_INNGRUNN1`, `BEFOLKNING_FORSTDATO` (botid) og `BEFOLKNING_INNALDER`.

| # | Analyse | Spørsmål i temaet | Prioritet | Status |
|---|---|---|---|---|
| H1 | Uføretrygd og AAP etter landbakgrunn, botid og innvandringsgrunn | Helse | Høy | **Kjørt v1:** `analyser/eldre_innvandrere/skript/ufore_aap_landbakgrunn.txt` |
| H2 | Sykefravær etter landbakgrunn og yrke | Helse | Middels | **Kjørt v1:** `analyser/eldre_innvandrere/skript/sykefravar_landbakgrunn.txt` |
| H3 | Dødelighet etter landbakgrunn og botid («healthy immigrant») | Helse | Middels | **Kjørt v1:** `analyser/eldre_innvandrere/skript/dodelighet_landbakgrunn.txt` |
| H4 | Institusjonsomsorg (sykehjem) blant eldre etter landbakgrunn | Helsehjelp | Høy | **Kjørt v1–v3:** `analyser/eldre_innvandrere/skript/eldre_innvandrere_sykehjem.txt` (hele landet) |
| H5 | Grunn- og hjelpestønad: får grupper med høyt behov ytelsene? | Helsehjelp | Lav | **v1 klar:** `analyser/eldre_innvandrere/skript/grunn_hjelpestonad_landbakgrunn.txt` |
| H6 | Eldre innvandrere i dag og om 10–20 år (antall, geografi) | Eldre innvandrere | Middels | **Kjørt v1:** `analyser/eldre_innvandrere/skript/eldre_innvandrere_framover.txt` |
| H7 | Levekår for eldre innvandrere: alene, flergenerasjon, lavinntekt, trangbodd | Eldre innvandrere | Høy | **Kjørt v1 og v2 (med formue):** `analyser/eldre_innvandrere/skript/eldre_innvandrere_levekar.txt` |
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

### H1 – resultat (2026-12-01)

Resultat: `analyser/eldre_innvandrere/resultat/res_ufore_aap_landbakgrunn.txt`.

- **Samlet lavere, men høyere blant de eldste fra Asia og Afrika:** 14,3 % av ikke-innvandrerne 30–66 år
  har uføretrygd, mot 10,8 % (Asia), 8,5 % (Afrika) og 3,9 % (Øst-Europa). Innvandrerne er yngre og har
  ofte kort botid. I alderen 60–66 år har 36,9 % fra Asia og 33,4 % fra Afrika uføretrygd, mot 25,0 %.
  Asia og Afrika har også mer AAP (6–7 % mot 4,2 %).
- **Uførheten øker kraftig med botid:** Innvandrere med under 5 års botid har nesten ingen uføretrygd
  (regelen om fem års medlemskap), 10–19 år 4,3 %, 20–29 år 15,6 % og 30 år eller mer 25,1 %. Med samme
  alder, kjønn, utdanning, landgruppe og innvandringsgrunn har de med 30+ års botid OR 12,9 sammenlignet
  med 5–9 år. Blant innvandrere 50–66 år med 30+ års botid har 34–36 % fra Øst-Europa, Asia og Afrika
  uføretrygd.
- **Flyktninger høyest:** 10,4 % uføretrygd, mot 7,0 % (familie), 1,7 % (arbeid) og 1,4 % (utdanning).
  Med kontroll for botid og alder har arbeidsinnvandrere OR 0,23 og familieinnvandrere 0,47 mot flyktninger.
- **Utdanning forklarer en del:** Med utdanning i modellen synker oddsratioen for Asia fra 0,85 til 0,57 og
  for Afrika fra 0,72 til 0,40. Grunnskole som høyeste utdanning gir OR 3,4.
- **Ikke slitasje i tunge yrker blant dem som var i arbeid i 2015:** I samme yrke er innvandrere sjeldnere
  uføre eller på AAP ni år senere. Helsefagarbeidere 14,5 % mot 23,1 %, andre pleie 14,8 % mot 27,1 %,
  renholdere 17,1 % mot 28,2 %. Asia har litt høyere risiko uten kontroll for yrke (OR 1,16). Med kontroll
  for yrke er den 1,04 for uføre eller AAP (B5), og alle andre landgrupper ligger under 1.
- **Tolkning:** Den høye uføreandelen blant eldre innvandrere med lang botid kommer trolig særlig fra dem
  med svak tilknytning til arbeidslivet, ikke fra dem som var i arbeid i tunge yrker. Kohorten er betinget
  på arbeid i 2015 og bosatt i 2025, så de som falt ut tidligere eller flyttet ut, er ikke med.
- **Geografi:** Bare i Oslo har innvandrere høyere andel med uføretrygd eller AAP enn ikke-innvandrere
  (14,7 % mot 11,0 %). I Akershus 11,0 % mot 14,3 %.
- **Teknisk:** B4 (uføre med yrkeskontroll) brukte 35 iterasjoner og har trolig ikke konvergert. Bruk B5.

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

- **Mål:** Bosatte 50+ per 1.1.2016 følges til 1.1.2026 med `BEFOLKNING_DOEDS_DATO`. Kaplan-Meier/Cox
  etter landgruppe og botid.
- **Forbehold:** Noen flytter ut av landet før de dør (laks-bias), så dødeligheten blir for lav for
  innvandrere.
- **v1 (2026-12-01):** `analyser/eldre_innvandrere/skript/dodelighet_landbakgrunn.txt`. Bosatte 50+ 1.1.2016,
  fulgt til 1.1.2026, sensurert ved utvandring (kodesnutten overlevelse.txt). Andel døde etter landgruppe,
  alder, kjønn og botid, Kaplan-Meier for 70–79 år, Cox med og uten utdanning, botid blant innvandrere,
  og robusthet for 50–79 år. Landgruppe og botid er 0/1-dummyer fordi `i.` ikke er testet i `cox`.

### H3 – resultat (2026-12-01)

- Med alder og kjønn i Cox-modellen (C5) var hasardratioen mot ikke-innvandrere 0,75 for Asia og 0,81
  for Afrika. Blant 50–79-åringer ved oppstart (C8) var de tilsvarende estimatene 0,85 og 0,93.
- Innenfor innvandrergruppen (C7) var hasardratioen 1,14 ved 20–29 års botid og 1,20 ved 30+ år,
  sammenlignet med under 10 år, justert for alder, kjønn og landgruppe. Dette er en sammenligning av
  grupper med ulik botid ved oppstart.
- I C0 ble 18,8 % fra Øst-Europa og 0,3 % av ikke-innvandrerne sensurert ved registrert utvandring.
  Etterprøv følsomheten for utvandring og mulig manglende registrering av dødsfall i utlandet.
  Kaplan–Meier-kurvene for 70–79-åringer kan hentes separat fra microdata.no.

[Resultatutskrift](../resultat/res_dodelighet_landbakgrunn) · [Samlet arbeidsnotat](arbeidsnotat.md)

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
- **v1 (2026-12-04):** `analyser/eldre_innvandrere/skript/grunn_hjelpestonad_landbakgrunn.txt`. Bosatte
  1.1.2025, alle aldre. Mottak 1.12.2024 (`GRUNNSTFDT_MOTTAK`, `HJELPSTFDT_MOTTAK`), kontrollert mot utbetalt
  beløp 2024 (`INNTEKT_GRUNN_HJELP`). Behov holdes omtrent likt ved å se på barn 0–17 år (hjelpestønad)
  og uføretrygdede 18–66 år (grunnstønad). Barn med innvandrerforeldre er gruppert etter foreldrenes
  landbakgrunn.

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
