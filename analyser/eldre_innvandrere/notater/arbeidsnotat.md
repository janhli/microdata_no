# Helse, levekår og omsorg blant eldre innvandrere

Foreløpig arbeidsnotat · 1. desember 2026

Analysene belyser tre spørsmål. Hvordan varierer dødelighet, uføretrygd og sykefravær med landbakgrunn og botid? Hva forteller boform og økonomi om situasjonen til eldre innvandrere? Hvordan kan alderssammensetningen og bemanningen i pleieyrkene utvikle seg? Tallene er fra prosjektets lagrede microdata.no-kjøringer. Innvandrere er registrert med innvandringskategori B. Norskfødte med innvandrerforeldre vises som egen kategori i analysen av omsorgsyrker.

## Hovedfunn

- **Økonomisk utsatthet er mest utbredt blant aleneboende eldre.** Om lag 44–56 % av aleneboende 67+ fra Øst-Europa, Asia og Afrika har både lavinntekt og nettoformue under én million kroner, mot 8,7 % av aleneboende ikke-innvandrere. [Levekår, tabell 24](../resultat/res_eldre_innvandrere_levekar_v2.txt)
- **Boform er bedre dokumentert enn bruk av omsorgstjenester.** Personer fra Asia, Afrika og Øst-Europa bor oftere med voksne barn eller i flerfamiliehusholdning. Registrert boform og adresse gir et indirekte mål på institusjonsomsorg. [Boform, tabell 4–5](../resultat/res_eldre_innvandrere_sykehjem_v3.txt)
- **Helseutfallene peker i ulike retninger.** Innvandrere fra Asia og Afrika har høyere uføreandel i alderen 60–66 år og lavere estimert dødsrate blant 50–79-åringer. Sykefraværsforskjellene endres når yrke tas med. Analysene dekker ulike år, aldersgrupper og utvalg. [Uføretrygd](../resultat/res_ufore_aap_landbakgrunn.txt) · [Sykefravær](../resultat/res_sykefravar_landbakgrunn.txt) · [Dødelighet](../resultat/res_dodelighet_landbakgrunn)
- **Eldre innvandrere blir flere, og pleieyrkene er allerede i endring.** Det er særlig mange 57–66-årige innvandrere i flere Akershus-kommuner. Samtidig er nesten fire av ti i pleie- og omsorgsyrkene med arbeidssted i fylket innvandrere. [Befolkning, A7–A8](../resultat/res_eldre_innvandrere_framover.txt) · [Omsorgsyrker, tabell 9–12](../resultat/res_eldre_innvandrere_omsorgsyrker.txt)

## Resultater

### H1. Uføretrygd og arbeidsavklaringspenger (AAP)

Tverrsnittet måler mottak av ytelsene i november 2024 for bosatte 30–66 år ved inngangen til 2025. Asia og Afrika har lavere uføreandel samlet enn ikke-innvandrere. Blant personer nær pensjonsalder snur mønsteret. Begge grupper har også en høyere AAP-andel samlet.

| Gruppe | Uføretrygd, 30–66 år | Uføretrygd, 60–66 år | AAP, 30–66 år |
|---|---:|---:|---:|
| Ikke-innvandrere | 14,3 % | 25,0 % | 4,2 % |
| Øst-Europa | 3,9 % | 16,9 % | 4,5 % |
| Asia | 10,8 % | 36,9 % | 6,9 % |
| Afrika | 8,5 % | 33,4 % | 6,0 % |

Andelen med uføretrygd er 4,3 % ved 10–19 års botid og 25,1 % ved 30+ år. Botidssammenhengen ses også i en logitmodell blant innvandrere med minst fem års botid. Ytelsesmottak avhenger av flere forhold, blant annet arbeidsevne, opptjente rettigheter og tilknytning til arbeidslivet.

En egen analyse følger dem som var sysselsatt i 2015 og hadde registrert bosted i 2025. Blant dem som var helsefagarbeidere i 2015, mottok 14,5 % av innvandrerne uføretrygd eller AAP i 2024, mot 23,1 % av de øvrige. Dette er en sammenligning blant dem som var i jobb ved oppstart og ble boende. Modell B5 gjelder det kombinerte utfallet, mens uføremodellen B4 viser tegn til manglende konvergens. [Resultater, A2–A6, A14 og B1–B5](../resultat/res_ufore_aap_landbakgrunn.txt) · [Skript](../skript/ufore_aap_landbakgrunn.txt)

### H2. Legemeldt sykefravær

Analysen gjelder lønnstakere 16–69 år i november 2025 med minst 20 avtalte dagsverk i året. Sykefraværsprosenten beregnes for hver person etter at dagsverk er summert over alle jobbene. Gjennomsnittet gir hver person lik vekt. Det publiserte sykefraværsmålet hos SSB legger vekt på avtalte dagsverk. Egenmeldt fravær ligger utenfor analysen. [SSBs definisjon av sykefraværsprosent](https://www.ssb.no/arbeid-og-lonn/arbeidsmiljo-sykefravaer-og-arbeidskonflikter/statistikk/sykefravaer/)

| Gruppe | Ujustert fravær | Forskjell med alder og kjønn | Med yrkesgruppe i tillegg |
|---|---:|---:|---:|
| Ikke-innvandrere | 4,83 % | Referanse | Referanse |
| Øst-Europa | 5,78 % | +0,77 pp. | −0,01 pp. |
| Asia | 5,76 % | +0,66 pp. | +0,19 pp. |
| Afrika | 5,21 % | +0,48 pp. | −0,48 pp. |

Yrkesjustering har stor betydning for de estimerte gruppeforskjellene, selv om modellene forklarer lite av variasjonen mellom enkeltpersoner (R² på 0,02 og 0,03). Yrkesgrupper kan fortsatt romme ulike arbeidsoppgaver, arbeidstider og belastninger. Blant helsefagarbeidere var det ujusterte fraværet 8,0 % for innvandrere og 9,7 % for øvrige. Andre pleieyrker viser en liten forskjell i motsatt retning. Høyere fravær ved lang botid kan blant annet henge sammen med hvilke ankomstkull som inngår og hvem som fortsatt er sysselsatt. [Resultater, tabell 2–6 og modell 12–16](../resultat/res_sykefravar_landbakgrunn.txt) · [Skript](../skript/sykefravar_landbakgrunn.txt)

### H3. Dødelighet etter landbakgrunn og botid

Bosatte 50+ følges fra 1. januar 2016 til 1. januar 2026. Oppfølgingen avsluttes ved registrert død, første årsskifte med utvandringsstatus eller periodeslutt. I hovedmodellen med alder og kjønn ligger alle de seks innvandrergruppene under referansegruppen. Når utvalget avgrenses til 50–79 år ved oppstart, flytter særlig estimatene for Asia og Afrika seg mot 1,00. Se figur 1.

![Punktdiagram med hasardratioer og 95 % konfidensintervaller i de to Cox-modellene. Estimatene for Asia og Afrika ligger nærmere 1 i utvalget på 50–79 år.](figurer/dodelighet.png)

*Figur 1. Estimert dødsrate relativt til ikke-innvandrere. Begge modeller justerer for alder ved oppstart og kjønn. Strekene viser 95 % konfidensintervaller. [Modell C5 og C8](../resultat/res_dodelighet_landbakgrunn)*

For Asia går hasardratioen fra 0,75 til 0,85 og for Afrika fra 0,81 til 0,93. I modellen bare for innvandrere er hasardratioen for 30+ års botid 1,20 sammenlignet med under 10 år, justert for alder, kjønn og landgruppe. Det er forskjeller mellom grupper med ulik botid i 2016. En viktig usikkerhet er om de som utvandrer, har en annen underliggende dødsrisiko enn de som blir værende. For eksempel ble 18,8 % fra Øst-Europa sensurert ved registrert utvandring, mot 0,3 % av ikke-innvandrerne. Uregistrerte dødsfall i utlandet kan også påvirke resultatene. [Resultater, C0 og C5–C8](../resultat/res_dodelighet_landbakgrunn) · [Skript](../skript/dodelighet_landbakgrunn.txt)

### H4. Boform og indirekte mål på institusjonsomsorg

Tverrsnittet gjelder bosatte 67+ ved inngangen til 2024. Det brede institusjonsmålet kombinerer personer utenfor privathusholdning med personer registrert i en privathusholdning på en adresse i et sykehjemsbygg. Sammenligningen etter landgruppe utelater innvandrere som kom i 2022–2023, fordi også mottaksbeboere kan være registrert utenfor privathusholdning.

| Gruppe, 80 år og eldre | Registrert med bredt institusjonsmål | Bor med voksne barn eller i flerfamiliehusholdning |
|---|---:|---:|
| Ikke-innvandrere | 4,9 % | 8,1 % |
| Øst-Europa | 5,4 % | 22,5 % |
| Asia | 3,0 % | 33,0 % |
| Afrika | 3,8 % | 28,5 % |

I logitmodellen for 75+ er oddsratioen for Asia 0,97 etter justering for aldersgruppe, kjønn, sivilstand og registrert død i 2024–2025. For Afrika er den 1,77. Råtallene i tabellen gjelder 80+. Hvor mye justeringen endrer forskjellene, må undersøkes på samme aldersutvalg. Estimatet for Afrika bygger på få registrerte tilfeller. Død i de to påfølgende årene er et grovt behovsmål, og det å dele bolig gir begrenset informasjon om hvem som faktisk yter omsorg. En vurdering av udekket behov krever data om behov og mottatte tjenester. [Boform, tabell 0–3](../resultat/res_eldre_innvandrere_sykehjem_v2.txt) · [Rettede tabeller og modeller, v3](../resultat/res_eldre_innvandrere_sykehjem_v3.txt) · [Skript](../skript/eldre_innvandrere_sykehjem.txt)

### H5. Grunn- og hjelpestønad

Analysen er på idéstadiet. Registrert mottak kan sammenlignes etter alder og landgruppe. En analyse av forskjeller i tilgang til ordningene trenger dessuten et mål på hvem som oppfyller behovs- og ytelsesvilkårene. Uføretrygd og AAP i H1 dekker en yngre populasjon. [Analyseplan](analyseplan.md#h5-grunn--og-hjelpestønad)

### H6. Eldre innvandrere framover

Fra 2011 til 2026 ble det nær tre ganger så mange innvandrere 67+. Det enkle kohortanslaget i figur 2 viser hvordan utviklingen kan fortsette hvis de som allerede bodde i Norge i 2026, følger samme mønster for å bli boende som kohorten fra 2016 til 2026. Scenarioet legger ingen ny innvandring til 2026-befolkningen.

![Linjediagram med registrerte tall fram til 2026 og stiplet kohortanslag fram til 2046. Antallet innvandrere 67+ i Norge øker fra om lag 69 400 i 2026 til 193 000 i scenarioet for 2046.](figurer/befolkning.png)

*Figur 2. Registrert antall i 2011–2026 og kohortanslag uten ny innvandring for 2036 og 2046. [Befolkning, tabell B og anslag](../resultat/res_eldre_innvandrere_framover.txt)*

| Område og alder | Registrert 2026 | Anslag 2036 | Anslag 2046 |
|---|---:|---:|---:|
| Norge, 67+ | 69 400 | 124 200 | 192 800 |
| Norge, 77+ | 22 800 | 40 900 | 73 000 |
| Akershus uten Gran, 67+ | 11 700 | 20 700 | 33 100 |
| Akershus uten Gran, 77+ | 4 100 | 6 800 | 12 100 |

Asia og Øst-Europa står for det meste av den anslåtte veksten nasjonalt. Akershus bruker landsandelene og har ingen egen modell for innenlands flytting. Lørenskog har allerede en innvandrerandel på 30,5 % blant 57–66-åringer og 18,4 % blant 67–79-åringer. Slike tall kan brukes til å identifisere kommuner for nærmere analyse av framtidige behov. [Befolkning, tabell A–D og anslag](../resultat/res_eldre_innvandrere_framover.txt) · [Skript](../skript/eldre_innvandrere_framover.txt) · [Beregning](../verktoy/h6_anslag.py)

### H7. Levekår, inntekt og formue

Analysen gjelder bosatte 67+ i privathusholdning ved inngangen til 2024, uten innvandrere som kom fra 2022. Årlig lavinntekt er husholdningsinntekt etter skatt per forbruksenhet under 60 % av den nasjonale medianen (EU-60). I 2023 var andelen 35–41 % for Asia, Øst-Europa og Afrika, mot 8,7 % for ikke-innvandrere.

![Grupperte stolper for andelen med både lavinntekt og nettoformue under én million kroner. Andelene er høyest blant aleneboende i alle de fire viste landgruppene.](figurer/lavinntekt-formue.png)

*Figur 3. Andel med både lavinntekt og nettoformue i husholdningen under én million kroner. Figuren viser fire utvalgte grupper. [Levekår v2, tabell 24](../resultat/res_eldre_innvandrere_levekar_v2.txt)*

Blant eldre fra Asia har 62 % av de aleneboende lavinntekt, mot 18 % av dem som bor med voksne barn eller i flerfamiliehusholdning. Samtidig bor om lag 22 % i sistnevnte gruppe trangt. Inntekt, nettoformue og bankinnskudd måles på husholdningsnivå. Tallene kan derfor belyse husholdningens samlede ressurser og boforhold, mens fordelingen mellom beboerne er ukjent. Boligverdi og gjeld inngår i nettoformuen. Bankinnskudd gir et eget mål på tilgjengelig økonomisk buffer.

Formuesdata mangler oftere i flere av gruppene med høy lavinntekt. I tabellene for lavinntekt kombinert med lav formue eller lave bankinnskudd står ukjente som «Nei». Formuemodellene utelater dem. Vis gjerne andelen med ukjent verdi sammen med andelene i hovedtabellen når tallene formidles. Grensene på én million kroner i nettoformue og 50 000 kroner i bankinnskudd er valgt for denne analysen. [Levekår, tabell 5–14](../resultat/res_eldre_innvandrere_levekar.txt) · [Formue, tabell 20–27](../resultat/res_eldre_innvandrere_levekar_v2.txt) · [Skript](../skript/eldre_innvandrere_levekar.txt)

### H8. Innvandrere i helse- og omsorgsyrker

Yrke og arbeidssted gjelder hovedarbeidsforholdet i november. Utviklingen i innvandrerandelen varierer mellom yrkene.

| Yrke | Innvandrerandel 2015 | Innvandrerandel 2025 |
|---|---:|---:|
| Helsefagarbeidere | 14,3 % | 26,5 % |
| Andre pleie- og omsorgsarbeidere | 18,3 % | 25,2 % |
| Sykepleiere og jordmødre | 11,0 % | 14,5 % |
| Leger | 22,2 % | 22,5 % |

Antallet innvandrere blant helsefagarbeidere økte med om lag 12 000, mens antallet i gruppen «øvrige» falt med om lag 9 800. I 2025 var 16 % av innvandrerne blant helsefagarbeiderne 55+, mot 35 % i sammenligningsgruppen. I pleie- og omsorgsyrkene hadde Oslo en innvandrerandel på 40,8 % og Akershus 38,5 %, målt etter arbeidssted. Hovedarbeidsforholdet gir en telling av personer. Data om stillingsprosent, avganger og overganger trengs for å anslå kapasitet og rekrutteringsbehov. Næringsinndelingen som skiller eldreomsorg fra sykehus, er brukt for 2019. [Omsorgsyrker, tabell 1–2, 7, 9–12, U1–U6 og E1–E2](../resultat/res_eldre_innvandrere_omsorgsyrker.txt) · [Skript](../skript/eldre_innvandrere_omsorgsyrker.txt)

## Statistiske metoder og tolkning

### Krysstabeller, andeler og gjennomsnitt

En radprosent har antall personer i den aktuelle raden som nevner. For eksempel viser H7 andel med lavinntekt blant de aleneboende **innenfor** hver landgruppe. Rå andeler påvirkes av hvordan gruppene er sammensatt. H1 viser hvorfor en samlet andel og en aldersspesifikk andel kan gi ulikt bilde. For å sammenligne samlet nivå på tvers av grupper kan man beregne aldersstandardiserte andeler med de samme aldersvektene for alle grupper. Det er en mulig oppfølging.

I H2 beregnes et gjennomsnitt av personenes fraværsprosenter. Det gir et mål på en gjennomsnittlig person i utvalget. Totalen av fraværsdagsverk delt på totalen av avtalte dagsverk gir et annet mål fordi personer med flere avtalte dagsverk da får større vekt. I H7 måles husholdningens ressurser, mens de rapporterte andelene gjelder personer.

### Lineær regresjon (H2)

Lineær regresjon estimerer forskjeller i gjennomsnitt når de inkluderte kjennetegnene holdes faste. Utfallet i H2 er sykefravær på skalaen 0–100. Koeffisientene leses derfor i prosentpoeng relativt til ikke-innvandrere. Modellen med yrke har 40 yrkesgrupper. Endringen i koeffisientene viser hvor følsomme gruppeforskjellene er for denne justeringen. For å undersøke hvordan et yrkesbytte påvirker sykefraværet, trengs et design som håndterer hvem som bytter yrke og hvorfor. [Dokumentasjon for lineær regresjon](https://microdata.no/manual/kommandoer_og_funksjoner/kommandoer/#regress)

### Logistisk regresjon (H1, H2, H4 og H7)

Logit modellerer et binært utfall, for eksempel mottak av uføretrygd eller om en person ligger under inntektsgrensen. Odds er sannsynligheten for utfallet delt på sannsynligheten for at det uteblir, p / (1 − p). En oddsratio på 2 betyr dobbelt så høye odds relativt til referansegruppen. Hvis sannsynligheten i referansegruppen er 10 %, tilsvarer det om lag 18 % i sammenligningsgruppen. Slike sannsynligheter avhenger av utgangsnivået og modellens øvrige kjennetegn. Derfor er justerte sannsynligheter i prosent ofte lettere å formidle ved vanlige utfall. I H4 rapporteres også marginaleffekter på sannsynlighetsskalaen, der en verdi på 0,01 tilsvarer 1 prosentpoeng. Ulike kontrollvariabler og analyseutvalg kan endre oddsratioene. Ved sjeldne utfall er det særlig viktig å sjekke antall hendelser og om modellen har konvergert. [Dokumentasjon for logit](https://microdata.no/manual/kommandoer_og_funksjoner/kommandoer/#logit)

### Kaplan–Meier og Cox-regresjon (H3)

Kaplan–Meier estimerer andelen som overlever fram til ulike tider etter oppstart. Ved et registrert dødsfall reduseres estimatet ut fra hvor mange som fortsatt følges. En sensurert person bidrar med tid fram til sensureringen. Kurvene for 70–79-åringer sammenligner landgruppene uten ytterligere justering. Figuren fra microdata.no ligger utenfor den lagrede tekstutskriften og må eksporteres separat.

Cox-regresjon sammenligner den øyeblikkelige dødsraten blant dem som fortsatt er i risiko, justert for variablene i modellen. Hasardratio 0,75 svarer til en 25 % lavere estimert dødsrate relativt til referansen. Tiårsrisikoen for død avhenger også av når dødsfallene skjer og nivået på dødsraten over tid. Modellen antar at hasardforholdet mellom grupper er konstant over oppfølgingen. Det er også viktig at sensureringen kan behandles som uavhengig av framtidig dødsrisiko gitt de inkluderte kjennetegnene. Dersom for eksempel alvorlig syke oftere utvandrer, kan sammenligningen påvirkes. Konfidensintervallene i figur 1 viser statistisk usikkerhet rundt modellestimatene. Usikkerhet fra selektiv utvandring og registreringsfeil kommer i tillegg. [Dokumentasjon for Kaplan–Meier og Cox](https://microdata.no/manual/kommandoer_og_funksjoner/kommandoer/#cox) · [Forutsetningen om proporsjonale hasardrater](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/cox.zph.html)

### Kohortanslag for befolkningen (H6)

Befolkningen i 2026 deles i femårsgrupper etter alder og landgruppe. For å anslå antall 67–71-åringer i 2036, ganges antall 57–61-åringer i 2026 med andelen av tilsvarende gruppe fra 2016 som fortsatt var registrert bosatt ti år senere. For 2046 brukes to slike steg med oppdatert aldersgruppe i det andre steget. Historiske andeler for ikke-innvandrere er brukt fra 77 år i hovedanslaget fordi andelen som fortsatt er registrert bosatt, er påfallende høy i enkelte av de eldste innvandrergruppene. Scenarioet gir punktanslag. Følsomheten kan undersøkes ved å variere andelene som blir boende, særlig blant de eldste. [Resultater, kohorttabell C2 og anslag](../resultat/res_eldre_innvandrere_framover.txt) · [Beregning](../verktoy/h6_anslag.py)

### Datakvalitet og sammenlignbarhet

De lagrede kjøringene bruker datalager `no.ssb.fdb:60`. Microdata.no legger støy på tellinger, skjuler svært små celler og begrenser de mest ekstreme verdiene i visse beregninger ved winsorisering. Tellinger fra ulike tabeller kan derfor avvike noe, også for samme gruppe. Se på antall bak andelene før en tolker små forskjeller, særlig for den eldste befolkningen eller på kommunenivå. Regresjonsjustering tar høyde for de målte kjennetegnene som faktisk inngår. For tolkning av botid bør forskjeller mellom ankomstkull, alder ved ankomst og seleksjon ved utvandring eller utgang fra arbeidslivet vurderes. Geografiske sammenligninger bør ta hensyn til at H6 grupperer etter bosted, mens H2 og H8 grupperer etter arbeidssted. [Microdata.no om konfidensialitet](https://microdata.no/manual/konfidensialitet/)

## Prioritert videre arbeid

1. **Aleneboende 67+ i Akershus.** Vis antall, andeler og manglende verdier for lavinntekt kombinert med lav formue eller lave bankinnskudd. Test om bildet holder med andre formuesgrenser. Undersøk også hvor mange som bor trangt i flerfamiliehusholdninger.
2. **Valider institusjonsmålet.** Sammenhold smal og bred definisjon med offisielle tall for institusjonsbeboere på et tilsvarende tidspunkt og med samme alder og oppholdstype. Bruk samme aldersutvalg i rå og justerte sammenligninger. Sjekk følsomheten for finere aldersjustering og valg av behovsmål.
3. **Etterprøv dødelighetsforskjellene.** Hent overlevelseskurvene og kontroller antall dødsfall og sensureringer etter landgruppe og alder. Estimer modellene separat for 50–79 år og 80+, og vurder om hasardforholdene er stabile over tid.
4. **Følg sammenlignbare ankomstkull.** Undersøk overganger til første ytelse, jobbskifter og hvem som blir værende i arbeid. Skill mellom botid, alder ved ankomst og kalenderperiode så langt designet tillater. For eldre med kort botid er samspillet mellom pensjon, supplerende stønad og innvandringsgrunn særlig relevant.
5. **Koble demografi og bemanning på kommunenivå.** Sammenlign kohortanslaget med offisielle befolkningsframskrivinger og prøv ulike forutsetninger om flytting. Bruk arbeidssted, årsverk og aldersprofil for å belyse hvor bemanningen kan endres, og bostedstall for hvor de eldre bor.
