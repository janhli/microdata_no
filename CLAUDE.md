# Microdata.no – analyseprosjekt

Prosjekt for analyser i [microdata.no](https://www.microdata.no/) (SSB/Sikt). Microdata.no har eget
skriptspråk (Stata-lignende). Selve analysemiljøet krever innlogging og er ikke tilgjengelig for Claude –
skript skrives her og kjøres manuelt av brukeren, som limer inn feilmeldinger/resultater.

## Metadata, manual og fallgruver: bruk `microdata-no`-skillen

Last alltid `microdata-no`-skillen og bruk metadataene der. Prosjektet har ingen egen kopi lenger
(`metadata/` og `verktoy/` ble fjernet 2026-11-30, og finnes i git-historikken). Skillen har variabelkatalog,
kodelister, versjonshistorikk, hele manualen, kodesnutter og `referanser/fallgruver.md`. Stiene står i
skillens SKILL.md og er relative til skillmappen.

- **Kilden** er repoet `microdata-no-hjelper/` i denne mappen (github.com/janhli/microdata-no-hjelper).
  En GitHub Action henter metadata hver uke og åpner en pull request. Rediger ikke metadatafilene for hånd.
- **Installert versjon** ligger i plugin-cachen og kan være eldre enn repoet. Sjekk `metadata/HENTET` og
  første versjon i `metadata/datalager.json`. Oppdater med
  `claude plugin marketplace update microdata-no-hjelper` og
  `claude plugin update microdata-no@microdata-no-hjelper`, og start Claude Code på nytt.
- **Nye fallgruver** fra prosjektet hører hjemme i skillens `fallgruver.md` (se CONTRIBUTING.md i repoet),
  ikke bare i denne filen.

## Kilder på nett (via WebFetch)

| Hva | URL | Merknad |
|---|---|---|
| Variabelliste | https://microdata.no/discovery/variables | 730 variabler (nov. 2026), 20 per side |
| Paginering | https://microdata.no/discovery/variables?pageIndex={N} | Nullbasert: side 2 = `pageIndex=1` |
| Sortering | `?sortBy={NAME\|LABEL\|COVERAGE_START\|COVERAGE_STOP\|UPDATED_AT}&sortType={ASC\|DESC}` | |
| Variabeldetaljer | https://microdata.no/discovery/variable/no.ssb.fdb/60/{VARIABELNAVN} | Beskrivelse, temporalitet, dekningsperiode, enhetstype, kodeliste |
| Kommandoreferanse | https://microdata.no/manual/kommandoer_og_funksjoner/kommandoer | Lang side (~126 000 tegn) – les videre med `offset: 100000` |
| Manual (forside) | https://microdata.no/manual/ | Bruk avsluttende `/` (ellers 301-redirect) |
| Dokumentasjon | https://www.microdata.no/dokumentasjon/ | |

Fungerer **ikke**:
- `https://microdata.no/discovery/` – rendres med JavaScript, kommer tom tilbake.
- `https://microdata.no/variable/...` (uten `/discovery/`) – gir 404.
- Søk/filter i variabellisten har ingen URL – finn variabler ved å bla i listesidene (gjerne sortert på `LABEL`).

Datalager: `no.ssb.fdb`. Bruk **`require no.ssb.fdb:60 as fdb`** i skript (siste versjon per 2026-11-30).
Bruk alltid siste versjon, ikke eldre. Den står først i skillens `metadata/datalager.json`. Alle skript i
`skript/` ble oppdatert til 60 den 2026-11-30, men eldre resultatfiler er kjørt på 57. Versjon 60 innførte
anonymiseringstiltak versjon 2 (se Konfidensialitet). Gir detalj-URL-en 404, henter du oppdatert lenke fra
variabellisten.

## Kodeeksempler: github.com/JOSliper/Microdata-skript

https://github.com/JOSliper/Microdata-skript (gren `main`) inneholder microdata-skript fra Trøndelag.
Filene har ingen filendelse og er ren tekst. Les dem med:

```bash
gh api "repos/JOSliper/Microdata-skript/git/trees/HEAD?recursive=1" --jq '.tree[].path'   # filliste
gh api "repos/JOSliper/Microdata-skript/contents/<URL-kodet sti>" -H "Accept: application/vnd.github.raw"
```

Nyttige deler:
- `Kodesnutter/`: gjenbrukbare biter for alder, aldersgrupper, arbeidssted, arbeidstid, familietype,
  fylker (2020 og 2024), grunnskolepoeng, byggeår, innvandringskategori, landgrupper, NAV-yrkesgrupper,
  pendling, tilknytning til arbeid/utdanning/velferd og utdanningsnivå
- Hele analyser, blant annet NEETs/utenforskap, integrering, inntektsmobilitet, sykefravær, pendling,
  helsearbeidere (paneldata og forløp), sommerjobb, valgdeltakelse og hjemmekontor

Når du bruker eksemplene, legg merke til dette:
- Mange skript bruker eldre versjoner av datalageret (f.eks. `require no.ssb.fdb:19 as fdb`). Bruk
  gjeldende versjon og sjekk at variabelnavnene fortsatt finnes i variabellisten.
- Skriptene bruker aliaset `fdb` for datalageret (`import fdb/VARIABEL dato as navn`).
- Alder beregnes som `år - 1 - int(BEFOLKNING_FOEDSELS_AAR_MND/100)` for å treffe Statistikkbanken
  (alder ved utgangen av året før).
- Fylke hentes med `substr(BEFOLKNING_KOMMNR_FORMELL, 1, 2)`. Fylkesnumrene fra 2024 gjelder:
  31 Østfold, 32 Akershus, 33 Buskerud osv.
- Snuttene er ikke feilfrie. I `Kodesnutter/Fylker` lages for eksempel `BFylke2002`, men det er
  `BFylke2020` som får etiketter. Sjekk dem før du bruker dem.

## Pågående arbeid

- `skript/fodsler_akershus.txt`: fødsler i Akershus 2021–2025 med mors kjennetegn (beskrivende).
- `skript/julebarn.txt`: tester om juler med mange fridager på hverdager gir flere septemberfødsler
  (hele landet, 1990–2025).
- `skript/ukrainske_fodsler.txt`: fruktbarhet blant ukrainske flyktninger som kom 2022 eller senere,
  sammenlignet med andre grupper (hele landet og Akershus), og fars bakgrunn.
- `skript/sekundaerflytting_forsok.txt`: første forsøk på sekundærflytting blant flyktninger i Akershus (inkl. Gran).
  `skript/sekundaerflytting_2022.txt` (kom 2022+, flyttetype fra IMDis første bosettingskommune) og
  `skript/sekundaerflytting_2015_2021.txt` (registrert flytting) er oppfølgingen.
- `analyser/eldre_innvandrere/skript/eldre_innvandrere_sykehjem.txt`: institusjonsomsorg blant eldre etter landbakgrunn og botid
  (hele landet, 1.1.2024). Analyse H4, for et arrangement om helse og eldre innvandrere.
- `analyser/eldre_innvandrere/skript/eldre_innvandrere_levekar.txt`: levekår for eldre innvandrere 67+ (boform,
  lavinntekt, supplerende stønad, trangbodd, eie/leie). Analyse H7.
- `analyser/eldre_innvandrere/skript/eldre_innvandrere_framover.txt`: antall eldre innvandrere i dag og om 10–20 år,
  hele landet etter fylke og Akershus (uten Gran) etter kommune. Analyse H6.
- `analyser/eldre_innvandrere/skript/eldre_innvandrere_omsorgsyrker.txt`: innvandrere i helse- og omsorgsyrker
  2015–2025, hele landet og Akershus (arbeidssted). Analyse H8.
- `analyser/eldre_innvandrere/skript/sykefravar_landbakgrunn.txt`: legemeldt sykefravær 2025 etter landbakgrunn
  og yrke, fra jobbdata summert per person. Analyse H2.
- `analyser/eldre_innvandrere/skript/ufore_aap_landbakgrunn.txt`: uføretrygd og AAP 2024 etter landbakgrunn,
  botid og innvandringsgrunn, og en kohort sysselsatte 2015 fulgt til 2024 etter yrke. Analyse H1.
- `analyser/eldre_innvandrere/skript/dodelighet_landbakgrunn.txt`: dødelighet 2016–2025 for bosatte 50+
  etter landbakgrunn og botid (Cox, sensurert ved utvandring). Analyse H3.
- `analyser/eldre_innvandrere/skript/grunn_hjelpestonad_landbakgrunn.txt`: grunn- og hjelpestønad 2024 etter
  landbakgrunn, blant barn og uføretrygdede (behov holdt omtrent likt). Analyse H5.
- `analyseideer.md`: generelle analyseideer (bl.a. basert på fødselsdatasettet), med status. Oppdater
  statusen når en analyse starter eller er ferdig.
- `analyser/eldre_innvandrere/notater/analyseplan.md`: plan, status og resultater for analysene H1–H8 om
  helse og eldre innvandrere. Oppdater den når en H-analyse er kjørt.

## Arbeidsflyt

1. Avklar tema, populasjon, år og geografi.
2. Last `microdata-no`-skillen. Finn kandidatvariabler i skillens `metadata/variabler.csv`, sjekk koder i
   `metadata/kodelister.csv` og syntaks i `metadata/manual/`, og les `referanser/fallgruver.md`.
3. Skriv skript i `skript/` (filendelse `.txt`), kommentert, med kilde-URL for variablene som brukes.
   Analyser med eget tema samles i `analyser/<tema>/`, med undermappene `skript/`, `resultat/`
   (avrundede resultater, `res_<skriptnavn>.txt`), `notater/` (analysenotater for temaet: plan,
   status og funn) og `verktoy/` (hjelpeskript, f.eks. Python). Generelle analyseideer står i
   `analyseideer.md` på toppnivå.
   Eldre analyser ligger fortsatt i `skript/` og `resultat/` på toppnivå.
   Sett en `textblock` ... `endblock` (Markdown) med tittel og en kort lesehjelp foran hver
   `tabulate`, `summarize` og `regress`. Da blir resultatet lesbart. Ikke legg tabeller med
   tittel inne i `for`-løkker. Skriv dem ut for hvert år, så årstallet kan stå i tittelen.
4. Brukeren kjører i microdata.no og melder tilbake; juster.

## Nyttige variabler og fallgruver

- **Pseudonymiserte ID-variabler** (format RandomUInt48, f.eks. `BEFOLKNING_MOR_FNR`, `*_FNR`,
  `ARBEIDSFORHOLD_PERSON`) kan **bare** brukes i `by()` i `collapse`/`aggregate`, i `on` i `merge` og i
  `values_from()`. `drop if sysmiss(fnr_mor)` og annen bruk i uttrykk gir feilen «Ulovlig bruk av
  pseudonymvariabel» (se `metadata/manual/faq.md` i skillen).

- Statsborgerskap (`ARBLONN_PERS_STATSBORGERSKAP`) finnes bare for arbeidsforhold i a-ordningen. For hele
  befolkningen bruker du `BEFOLKNING_LANDBAK3GEN`, `BEFOLKNING_FODELAND` og `BEFOLKNING_INVKAT`.
- Mor-barn-kobling: `BEFOLKNING_MOR_FNR` (fast) og `BEFOLKNING_PARITET` (barnets nummer i rekken av barn
  mor har født). Koble med `merge ... into barn on fnr_mor` (se kursmaterialet om familiedata i manualen).
- `REGSYS_YRKSTAT` gjelder bare til og med 2014. Fra 2015 brukes `REGSYS_ARB_ARBMARK_STATUS`, eller
  `ARBSTATUS_PERS_STATUS8` for prioritert status for alle bosatte 15+ (4. kvartal, siste 2024-11-16).
- `NUDB_BU` er en forløpsvariabel (siste 2024-08-01). Første siffer i NUS-koden angir nivå.

## Mønstre fra fødselsanalysen (skript/fodsler_akershus.txt)

- **Verdi ved hendelsesdato**: importer variabelen for flere år i en `for`-løkke (`bo2021`, `bo2022` ...)
  på personnivå. Koble alt til hendelsesdatasettet med `merge ... on fnr_mor`, og velg riktig år med
  `replace x = $var if fodeaar == $aar`.
- **Lavinntekt EU-60**: i et eget datasett per år bruker du `INNTEKT_HUSH_IES_EU`, deretter
  `keep if INNTEKT_KODE_PRIVATHUSH2 == '1'`, `generate alle = 1` og
  `aggregate (median) ... , by(alle)`. Merk personer under 0,6 × median, og koble flagget til persondatasettet.
- **Forløp til personnivå**: bruk `import-event ...` i et eget datasett og deretter
  `collapse (min) START@x -> ... (max) STOP@x -> ..., by(PERSONID_1)`. Koble resultatet med `merge`.
- **Statistikkvalg i `tabulate ..., summarize(x)`**: `mean` (standard), `std`, `sum`, `p25`, `p50`
  (median), `p75`, `gini` og `iqr`. `median` er ikke et gyldig valg her, selv om `collapse` og
  `aggregate` bruker `(median)`.
- **I `tabulate gr, summarize(x) mean freq` er `Frekvens` antall enheter i datasettet**, f.eks. kvinner,
  ikke summen av x. Ta med `sum` når x er en telling, f.eks. fødsler, og forklar radene i en `textblock`.
- **`BEFOLKNING_PARITET` mangler for barn født i 2025** (100 % ukjent i fødselsanalysen per nov. 2026).
  For 2025 må paritet utledes av mors tidligere fødsler, eller holdes utenfor.
- **Datasett og variabler kan ikke ha samme navn.** `create-dataset intro` + `... as intro` gir feilen
  «Navnet er allerede brukt som et datasett». Gi datasett navn som `introdata`.
- **Datoer ved import må ligge innenfor dekningen.** Sjekk `fra` og `til` i skillens `metadata/variabler.csv`.
  Månedlige FDT-variabler (`*FDT_*`) slutter som regel den første i måneden, f.eks. 2024-12-01,
  ikke 2024-12-31.
- **Andeler under 1 % blir 0** i `tabulate ..., summarize(x) mean`, fordi 0/1-variabler winsoriseres per
  undergruppe (fra versjon 60). Det slo inn i sykehjemsanalysen. Vis andeler som
  `tabulate gr dummy, rowpct`. Se skillens `fallgruver.md` for hva det betyr for regresjoner.
- **Institusjonsbeboere:** `INNTEKT_KODE_PRIVATHUSH1 = '0'` fanger bare en del av sykehjemsbeboerne
  (3,5 % av 80+). Mange er registrert som privathusholdning med adresse i et sykehjemsbygg
  (`BOFORHOLD_BYGNINGSTYPE` 721/722/729). `BOFORHOLD_*` gjelder bare privathusholdninger. Personer i
  asylmottak regnes også som «ikke privathusholdning», så nyankomne flyktninger må holdes utenfor.
  Dette står ikke i skillen ennå, og bør meldes inn der.
- **Manglende verdier i sammenligninger:** sammenligninger med manglende verdi er usanne, unntatt `!=`, som
  er sann. Avslutt alltid grupperinger med `replace gr = 'ukjent' if sysmiss(x)`.
- Kommunenumre fra Viken (30xx) i perioden 2020–2023 må omkodes til 32xx (se `recode` i skriptet).

## Importfiltre (nye fra juli 2026). Bruk dem.

- `import ... , values("0301", "4601")` importerer bare enheter med disse kodene. Brukes på den første
  importen i et datasett, der den bestemmer populasjonen. Ved senere import er det uklart om den
  filtrerer eller bare gir manglende verdier, så der brukes `keep if`.
- `import <nøkkelvariabel>, values_from(datasett)` importerer bare rader der nøkkelverdien finnes som
  enhet i det oppgitte datasettet. Det fungerer for variabler med keyType PERSON, for eksempel
  `BEFOLKNING_MOR_FNR`, `BEFOLKNING_FAR_FNR` og `ARBEIDSFORHOLD_PERSON`. Barn av en mødrepopulasjon:
  `import fdb/BEFOLKNING_MOR_FNR as fnr_mor, values_from(mor)`.
- Manual (i skillen): `metadata/manual/brukermanual/Oppretting og endring av datasett/2.6 Filtrering av datasettutvalg.md`.

## Språket – sentrale kommandoer

- `require no.ssb.fdb:60 as fdb` – koble til datalager
- `create-dataset navn` / `use navn`
- `import db/VARIABEL 2024-01-01 as alias` – tverrsnittsvariabel på dato
- `import-event`, `import-panel` – hendelser og paneldata
- `generate`, `replace`, `recode`, `destring`, `drop`, `keep`
- `collapse`, `aggregate`, `merge ... into ... on ...`
- `tabulate`, `summarize`, `regress`, `logit`, `barchart`, `histogram`
- `let` og `for ... end` for løkker

Sjekk alltid eksakt syntaks i kommandoreferansen før skript leveres.

## Konfidensialitet

Microdata.no undertrykker små celler og legger på støy. Unngå svært finfordelte tabeller og små
populasjoner; resultater kan avvike noe fra SSBs offisielle statistikk.

Fra versjon 60 (17. november 2026) gjelder anonymiseringstiltak versjon 2. Celler med 1–4 vises som 0,
tabeller og små `replace`/`recode` stoppes ikke lenger, minste datasett er 100 personer, og det
winsoriseres per undergruppe. Detaljer står i avsnittet «Avsløringskontroll» i skillens `fallgruver.md`.
Eldre resultatfiler er kjørt med versjon 1.
