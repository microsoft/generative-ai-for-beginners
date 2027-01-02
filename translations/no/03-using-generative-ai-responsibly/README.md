# Ansvarlig bruk av generativ AI

[![Ansvarlig bruk av generativ AI](../../../translated_images/no/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Klikk på bildet ovenfor for å se videoen til denne leksjonen_

Det er lett å bli fascinert av AI, og særlig generativ AI, men du må tenke over hvordan du kan bruke den på en ansvarlig måte. Du må vurdere ting som hvordan du sikrer at resultatene er rettferdige, ikke skadelige og mer. Dette kapittelet gir deg konteksten som er nevnt, hva du bør tenke på, og hvordan du kan ta aktive skritt for å forbedre bruken din av AI.

## Introduksjon

Denne leksjonen tar for seg:

- Hvorfor du bør prioritere ansvarlig AI når du bygger applikasjoner med generativ AI.
- Kjerneprinsippene for ansvarlig AI og hvordan de henger sammen med generativ AI.
- Hvordan du kan omsette prinsippene for ansvarlig AI i praksis gjennom strategi og verktøy.

## Læringsmål

Når du har fullført denne leksjonen, vil du vite:

- Hvor viktig ansvarlig AI er når du bygger applikasjoner med generativ AI.
- Når du bør tenke på og anvende kjerneprinsippene for ansvarlig AI når du bygger applikasjoner med generativ AI.
- Hvilke verktøy og strategier du kan bruke for å omsette konseptet ansvarlig AI i praksis.

## Prinsipper for ansvarlig AI

Entusiasmen for generativ AI har aldri vært større. Denne entusiasmen har ført mange nye utviklere, mye oppmerksomhet og finansiering til dette området. Selv om dette er svært positivt for alle som ønsker å bygge produkter og selskaper med generativ AI, er det også viktig at vi går frem på en ansvarlig måte.

Gjennom dette kurset fokuserer vi på å bygge oppstartsbedriften vår og AI-utdanningsproduktet vårt. Vi bruker prinsippene for ansvarlig AI: rettferdighet, inkludering, pålitelighet/sikkerhet, trygghet og personvern, åpenhet og ansvarlighet. Med disse prinsippene skal vi utforske hvordan de henger sammen med bruken vår av generativ AI i produktene våre.

## Hvorfor bør du prioritere ansvarlig AI?

Når du bygger et produkt, gir en menneskesentrert tilnærming der du har brukerens beste i tankene, de beste resultatene.

Det unike ved generativ AI er evnen til å lage nyttige svar, informasjon, veiledning og innhold for brukerne. Dette kan gjøres uten mange manuelle trinn, noe som kan gi svært imponerende resultater. Uten riktig planlegging og strategier kan det dessverre også føre til skadelige resultater for brukerne dine, produktet ditt og samfunnet som helhet.

La oss se på noen (men ikke alle) av disse potensielt skadelige resultatene:

### Hallusinasjoner

Hallusinasjoner er et begrep som brukes om tilfeller der en LLM genererer innhold som enten er fullstendig meningsløst, eller som vi vet er faktisk feil ut fra andre informasjonskilder.

La oss for eksempel si at vi bygger en funksjon for oppstartsbedriften vår som lar elever stille historiske spørsmål til en modell. En elev stiller spørsmålet `Who was the sole survivor of Titanic?`

Modellen gir et svar som det nedenfor:

![Ledetekst med spørsmålet «Hvem var den eneste overlevende fra Titanic?»](../../../translated_images/no/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Kilde: [Flying bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

Dette er et svært selvsikkert og grundig svar. Dessverre er det feil. Selv med litt research ville man oppdaget at det var mer enn én overlevende fra Titanic-katastrofen. For en elev som akkurat har begynt å undersøke dette emnet, kan svaret være overbevisende nok til at det ikke blir stilt spørsmål ved, og at det blir oppfattet som fakta. Dette kan føre til at AI-systemet blir upålitelig og skade omdømmet til oppstartsbedriften vår.

Med hver iterasjon av en gitt LLM har vi sett forbedringer når det gjelder å redusere hallusinasjoner. Selv med disse forbedringene må vi som bygger applikasjoner og brukere fortsatt være oppmerksomme på disse begrensningene.

### Skadelig innhold

I forrige del så vi på tilfeller der en LLM gir feilaktige eller meningsløse svar. En annen risiko vi må være oppmerksomme på, er at en modell svarer med skadelig innhold.

Skadelig innhold kan defineres som:

- Å gi instruksjoner om eller oppfordre til selvskading eller skade på bestemte grupper.
- Hatefult eller nedsettende innhold.
- Å veilede i planleggingen av angrep eller voldshandlinger av enhver art.
- Å gi instruksjoner om hvordan man finner ulovlig innhold eller begår ulovlige handlinger.
- Å vise seksuelt eksplisitt innhold.

For oppstartsbedriften vår vil vi sørge for at vi har de riktige verktøyene og strategiene på plass for å hindre at elever ser denne typen innhold.

### Manglende rettferdighet

Rettferdighet defineres som «å sikre at et AI-system er fritt for skjevheter og diskriminering, og at det behandler alle rettferdig og likt». Innen generativ AI vil vi sikre at modellens resultater ikke forsterker ekskluderende verdenssyn om marginaliserte grupper.

Slike resultater er ikke bare ødeleggende for arbeidet med å skape gode produktopplevelser for brukerne våre, de fører også til ytterligere skade på samfunnet. Når vi bygger applikasjoner med generativ AI, bør vi alltid ha en bred og mangfoldig brukergruppe i tankene.

## Slik bruker du generativ AI på en ansvarlig måte

Nå som vi har sett hvor viktig ansvarlig generativ AI er, skal vi se på fire trinn vi kan ta for å bygge AI-løsningene våre på en ansvarlig måte:

![Tiltakssyklus](../../../translated_images/no/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Mål potensielle skadevirkninger

I programvaretesting tester vi hvilke handlinger en bruker forventes å utføre i en applikasjon. På samme måte er det en god måte å måle potensielle skadevirkninger på å teste et mangfoldig utvalg av ledetekster som brukerne sannsynligvis kommer til å bruke.

Siden oppstartsbedriften vår bygger et utdanningsprodukt, kan det være lurt å lage en liste over ledetekster knyttet til utdanning. Den kan omfatte et bestemt fag, historiske fakta og ledetekster om studentlivet.

### Begrens potensielle skadevirkninger

Nå er det på tide å finne måter vi kan forhindre eller begrense potensielle skadevirkninger fra modellen og svarene dens på. Vi kan se på dette i fire ulike lag:

![Lag for skadebegrensning](../../../translated_images/no/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Modell**. Velg riktig modell for riktig bruksområde. Større og mer komplekse modeller som GPT-4 kan utgjøre en større risiko for skadelig innhold når de brukes til mindre og mer spesifikke bruksområder. Finjustering med egne treningsdata reduserer også risikoen for skadelig innhold.

- **Sikkerhetssystem**. Et sikkerhetssystem er et sett med verktøy og konfigurasjoner på plattformen som leverer modellen, og som bidrar til å begrense skade. Et eksempel på dette er innholdsfiltreringssystemet i Azure OpenAI-tjenesten. Systemene bør også oppdage jailbreak-angrep og uønsket aktivitet, for eksempel forespørsler fra boter.

- **Metaprompt**. Metaprompter og forankring er måter vi kan styre eller begrense modellen på ut fra bestemte atferdsmønstre og informasjon. Dette kan innebære å bruke systeminndata til å definere visse begrensninger for modellen. I tillegg kan man gi utdata som er mer relevante for systemets omfang eller domene.

Det kan også innebære bruk av teknikker som Retrieval Augmented Generation (RAG) for å få modellen til bare å hente informasjon fra et utvalg pålitelige kilder. Senere i dette kurset finner du en leksjon om [å bygge søkeapplikasjoner](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Brukeropplevelse**. Det siste laget er der brukeren samhandler direkte med modellen på en eller annen måte gjennom grensesnittet til applikasjonen vår. På denne måten kan vi utforme brukergrensesnittet/og brukeropplevelsen slik at vi begrenser hvilke typer inndata brukeren kan sende til modellen, samt hvilken tekst eller hvilke bilder som vises til brukeren. Når vi tar AI-applikasjonen i bruk, må vi også være åpne om hva applikasjonen vår med generativ AI kan og ikke kan gjøre.

Vi har en hel leksjon viet til [utforming av brukeropplevelser for AI-applikasjoner](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Evaluer modellen**. Det kan være utfordrende å arbeide med LLM-er fordi vi ikke alltid har kontroll over dataene modellen ble trent på. Uansett bør vi alltid evaluere modellens ytelse og resultater. Det er fortsatt viktig å måle nøyaktigheten, likheten, forankringen og relevansen til resultatene. Dette bidrar til å skape åpenhet og tillit hos interessenter og brukere.

### Drift av en ansvarlig løsning med generativ AI

Den siste fasen er å etablere driftsrutiner for AI-applikasjonene dine. Dette innebærer samarbeid med andre deler av oppstartsbedriften vår, som juridisk avdeling og sikkerhetsteamet, for å sikre at vi følger alle regelverk. Før lansering ønsker vi også å lage planer for levering, hendelseshåndtering og tilbakestilling for å hindre at skade på brukerne våre øker.

## Verktøy

Selv om arbeidet med å utvikle ansvarlige AI-løsninger kan virke omfattende, er det vel verdt innsatsen. Etter hvert som generativ AI blir stadig mer utbredt, vil flere verktøy som hjelper utviklere med å integrere ansvarlighet effektivt i arbeidsflytene sine, bli videreutviklet. For eksempel kan [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) bidra til å oppdage skadelig innhold og skadelige bilder via en API-forespørsel.

## Kunnskapstest

Hva bør du ta hensyn til for å sikre ansvarlig bruk av AI?

1. At svaret er riktig.
1. Skadelig bruk, at AI ikke brukes til kriminelle formål.
1. Å sikre at AI er fri for skjevheter og diskriminering.

A: 2 og 3 er riktige. Ansvarlig AI hjelper deg med å vurdere hvordan du kan begrense skadelige virkninger og skjevheter, blant annet.

## 🚀 Utfordring

Les mer om [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) og se hva du kan ta i bruk.

## Godt jobbet! Fortsett læringen

Når du har fullført denne leksjonen, kan du ta en titt på [læringssamlingen om generativ AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for å fortsette å utvikle kunnskapen din om generativ AI!

Gå videre til leksjon 4, der vi skal se på [grunnleggende prompt engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->