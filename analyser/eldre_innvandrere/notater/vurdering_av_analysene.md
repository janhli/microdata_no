# Faglig vurdering av analysene om eldre innvandrere

1. desember 2026 · Vedlegg til [arbeidsnotatet](arbeidsnotat.md)

Min vurdering er at **levekårsanalysen er det sterkeste bidraget**, mens **sykehjemsanalysen har den viktigste målesvakheten**. Jeg ville bygd hovedhistorien rundt økonomien til aleneboende eldre, veksten i antallet eldre innvandrere og utviklingen i pleieyrkene. Helseanalysene tilfører viktige nyanser, særlig om alder, yrke og botid.

## H7. Levekår

Det mest interessante er kombinasjonen av lavinntekt og lav nettoformue. I den første kjøringen, med nettoformue under én million kroner, ligger andelen blant aleneboende 67+ fra Øst-Europa, Asia og Afrika rundt **44–56 %**, mot **8,7 %** blant aleneboende ikke-innvandrere. To personer med like lav inntekt kan ha svært ulik økonomisk buffer.

Jeg ville kontrollert de nøyaktige andelene før ekstern bruk. Bruttoformuesvariabelen utelater både nullverdier og uoppgitte verdier, og skriptet teller ukjent som «nei» i den kombinerte tabellen. Det kan føre til at noen av de mest utsatte faller utenfor tellingen. [Resultater, tabell 20–25](../resultat/res_eldre_innvandrere_levekar_v2.txt) · [Variabelbeskrivelse i microdata.no](https://microdata.no/discovery/variable/no.ssb.fdb/60/INNTEKT_BER_BRFORM) · [Skript](../skript/eldre_innvandrere_levekar.txt)

### Formuesgrenser brukt av SSB

I **Statistikkbankens tabell 12599** kombinerer SSB årlig lavinntekt (EU60) med formue under **25 prosent av den årlige lavinntektsgrensen per forbruksenhet**. Det tilsvarer tre måneder på lavinntektsnivå. SSB publiserer én indikator med brutto finanskapital (bankinnskudd, aksjer og andre verdipapirer) og én med beregnet nettoformue (finanskapital og realkapital, blant annet bolig, fratrukket gjeld). SSB bruker også tremånedersgrensen for brutto finanskapital i en analyse av seniorers økonomi. [Statistikkbanken, tabell 12599](https://www.ssb.no/statbank/table/12599/) · [SSB om økonomisk ulikhet blant seniorer](https://www.ssb.no/inntekt-og-forbruk/inntekt-og-formue/artikler/storre-okonomisk-ulikhet-blant-seniorer)

For en aleneboende var årlig EU60-grense **285 700 kroner** i 2023, inntektsåret i H7. Tabellen viser hva de ulike tersklene SSB prøvde, tilsvarer i kroner. For større husholdninger deler SSB husholdningens formue på antall forbruksenheter før den sammenlignes med terskelen. [SSBs metode, figur 3.3.1](https://www.ssb.no/inntekt-og-forbruk/inntekt-og-formue/artikler/okonomi-og-levekar-for-lavinntektsgrupper-2025/_/attachment/inline/d4d85b49-188d-4c9e-a828-5fea74616dff%3Aa50b23ff541c654fee4399aff0ad94d975d9a133/RAPP2025-28.pdf#page=38)

| Andel av årlig EU60-grense | Terskel for aleneboende i 2023 | Tilsvarer |
|---|---:|---|
| 25 % | 71 425 kr | 3 måneder |
| 50 % | 142 850 kr | 6 måneder |
| 75 % | 214 275 kr | 9 måneder |
| 100 % | 285 700 kr | 1 år |
| 200 % | 571 400 kr | 2 år |

SSB brukte også **ett års lavinntektsgrense** for både finansformue og nettoformue i en analyse av aleneboende minstepensjonister. I en utredning om barnefattigdom brukte SSB en annen metode og satte grensen ved median nettoformue i referansebefolkningen, **1,13 millioner kroner per forbruksenhet** i 2021. Det er et eksempel på en grense i samme størrelsesorden som milliongrensen i H7, med en begrunnelse knyttet til plasseringen i formuesfordelingen. For en aleneboende tilsvarer én million kroner om lag **3,5 års EU60-grense** i 2023. [SSB om aleneboende minstepensjonister](https://www.ssb.no/inntekt-og-forbruk/artikler-og-publikasjoner/aleneboende-minstepensjonister-har-lite-a-rutte-med/) · [SSB, *Måling av barnefattigdom*, s. 40](https://www.ssb.no/inntekt-og-forbruk/inntekt-og-formue/artikler/maling-av-barnefattigdom-utredning-av-supplerende-fattigdomsmal/_/attachment/inline/c4e3efdf-e1a4-413f-83d9-f0c9255a60c1%3A379bcce637abcc4118aaf01ce1b7b6a4431e5717/RAPP2024-07.pdf#page=40)

## H4. Boform og sykehjem

Boformsfunnet er verdt å løfte fram. Eldre innvandrere fra Asia, Afrika og Øst-Europa bor oftere med voksne barn eller i flerfamiliehusholdning enn ikke-innvandrere. [Boform, tabell 5](../resultat/res_eldre_innvandrere_sykehjem_v3.txt)

For institusjon fant jeg et stort avvik ved å sammenligne med SSB. Det brede adresse- og husholdningsmålet fanger om lag **12 500 personer 80+** ved årsskiftet 2023/2024, mens SSB teller **25 804 institusjonsbeboere 80+** ved utgangen av 2023. Definisjonene er ulike, så forholdet mellom tallene sier lite om hvor mange faktiske beboere målet fanger i hver landgruppe. Jeg ville derfor tillagt både den lave råandelen for Asia og det høyere justerte estimatet for Afrika begrenset vekt i en diskusjon om tilgang til omsorg. [Prosjektets opptelling, tabell 0b](../resultat/res_eldre_innvandrere_sykehjem_v2.txt) · [SSBs institusjonsstatistikk, tabell 3](https://www.ssb.no/helse/helsetjenester/statistikk/sjukeheimar-heimetenester-og-andre-omsorgstenester/)

## H1 og H2. Uføretrygd og sykefravær

Aldersforskjellen i uføretrygd fortjener mer oppmerksomhet enn totalandelen. For gruppene fra Asia og Afrika snur bildet blant 60–66-åringene. I sykefraværsanalysen er det mest overbevisende at gruppeforskjellene flytter seg når yrke tas inn i modellen på samme utvalg. Det taler for å vise resultater etter alder og yrke. Botidsmønstrene er mer åpne fordi gruppene også kan variere i alder ved ankomst, innvandringsgrunn, rettigheter og hvem som fortsatt er i jobb. [Uføretrygd, A2–A3](../resultat/res_ufore_aap_landbakgrunn.txt) · [Sykefravær, modell 12–14](../resultat/res_sykefravar_landbakgrunn.txt)

## H3. Dødelighet

Jeg ville lagt mest vekt på analysen av 50–79-åringer ved oppstart. Der er den estimerte dødsraten fortsatt lavere for Asia og Afrika, men forskjellene er mindre enn i hele 50+-gruppen. Retningen samsvarer med tidligere SSB-analyser. Det mest interessante å undersøke videre er hvor mye av forskjellen som består når vi tar bedre hensyn til alder og utvandring. Usikkerhet rundt registrering av dødsfall i utlandet kommer i tillegg til den statistiske usikkerheten som konfidensintervallene viser. [Cox-modell C8](../resultat/res_dodelighet_landbakgrunn) · [SSBs rapport om eldre innvandrere](https://www.ssb.no/befolkning/innvandrere/artikler/eldre-innvandrere-i-norge.demografi-boforhold-inntekt-formue-og-helse)

## H6 og H8. Demografi og bemanning

Den registrerte veksten i antallet eldre innvandrere og endringen blant helsefagarbeidere er gode beskrivelser av utviklingen. Sammen gir de et konkret utgangspunkt for kommunal planlegging. Anslaget for 2046 er ett scenario, og yrkestallene teller personer i hovedarbeidsforholdet. For å vurdere kommunenes framtidige kapasitet trengs også data om årsverk, avganger og hvor folk bor og jobber. [Befolkningsutvikling og anslag](../resultat/res_eldre_innvandrere_framover.txt) · [Omsorgsyrker, utvikling 2015–2025](../resultat/res_eldre_innvandrere_omsorgsyrker.txt)

## Første prioritet for videre analyse

Hvis jeg skulle prioritere **én ny kjøring**, ville jeg valgt H7 for Akershus. Vis både **antall og andel** aleneboende eldre med lavinntekt og liten økonomisk buffer. Bruk **brutto finanskapital under tre måneders EU60-grense** som hovedmål. Sammenlign med beregnet nettoformue under tre måneder og ett år, og bruk én million kroner i nettoformue som følsomhetssjekk mot den første kjøringen. Vis ukjent formue som egen kategori. Slik kan vi vurdere om forskjellene mellom landgruppene består når vi bruker andre terskler og tar med bolig og gjeld.
