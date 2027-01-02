# Brug generativ AI ansvarligt

[![Brug generativ AI ansvarligt](../../../translated_images/da/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Klik på billedet ovenfor for at se en video af denne lektion_

Det er let at blive fascineret af AI, især generativ AI, men du skal overveje, hvordan du bruger den ansvarligt. Du skal blandt andet tænke over, hvordan du sikrer, at resultatet er retfærdigt, ikke skadeligt og meget mere. Dette kapitel giver dig den nødvendige kontekst, fortæller dig, hvad du skal overveje, og viser, hvordan du aktivt kan forbedre din brug af AI.

## Introduktion

Denne lektion gennemgår:

- Hvorfor du bør prioritere ansvarlig AI, når du udvikler applikationer med generativ AI.
- De grundlæggende principper for ansvarlig AI, og hvordan de hænger sammen med generativ AI.
- Hvordan du omsætter principperne for ansvarlig AI til praksis gennem strategi og værktøjer.

## Læringsmål

Når du har gennemført denne lektion, ved du:

- Hvor vigtig ansvarlig AI er, når du udvikler applikationer med generativ AI.
- Hvornår du skal overveje og anvende de grundlæggende principper for ansvarlig AI, når du udvikler applikationer med generativ AI.
- Hvilke værktøjer og strategier du kan bruge til at omsætte begrebet ansvarlig AI til praksis.

## Principper for ansvarlig AI

Begejstringen for generativ AI har aldrig været større. Den har tiltrukket mange nye udviklere, opmærksomhed og investeringer til området. Det er meget positivt for alle, der vil bygge produkter og virksomheder med generativ AI, men det er også vigtigt, at vi går ansvarligt til værks.

På dette kursus fokuserer vi på at bygge vores startup og vores AI-undervisningsprodukt. Vi bruger principperne for ansvarlig AI: retfærdighed, inklusion, pålidelighed/sikkerhed, tryghed og privatliv, gennemsigtighed og ansvarlighed. Med disse principper undersøger vi, hvordan de hænger sammen med vores brug af generativ AI i vores produkter.

## Hvorfor bør du prioritere ansvarlig AI?

Når du udvikler et produkt, giver en menneskecentreret tilgang, hvor du har brugerens bedste for øje, de bedste resultater.

Det særlige ved generativ AI er dens evne til at skabe nyttige svar, oplysninger, vejledning og indhold til brugerne. Det kan ske uden mange manuelle trin og føre til imponerende resultater. Uden ordentlig planlægning og strategier kan det desværre også føre til skadelige resultater for dine brugere, dit produkt og samfundet som helhed.

Lad os se på nogle (men ikke alle) af disse potentielt skadelige resultater:

### Hallucinationer

Hallucinationer er betegnelsen for, når en LLM genererer indhold, der enten er fuldstændig meningsløst eller noget, vi ved er faktuelt forkert ud fra andre informationskilder.

Lad os for eksempel sige, at vi bygger en funktion til vores startup, som giver elever mulighed for at stille en model historiske spørgsmål. En elev stiller spørgsmålet `Who was the sole survivor of Titanic?`

Modellen giver et svar som det nedenfor:

![Prompt med teksten "Who was the sole survivor of the Titanic"](../../../translated_images/da/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Kilde: [Flying bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

Det er et meget selvsikkert og grundigt svar. Desværre er det forkert. Selv med en smule research ville man opdage, at der var mere end én overlevende fra Titanics forlis. For en elev, der netop er begyndt at undersøge emnet, kan svaret være overbevisende nok til, at eleven ikke stiller spørgsmål ved det, men tager det for gode varer. Det kan gøre AI-systemet upålideligt og skade vores startups omdømme.

Med hver ny version af en given LLM har vi set forbedringer, der mindsker hallucinationer. Selv med disse forbedringer skal vi, der bygger applikationer og bruger dem, stadig være opmærksomme på begrænsningerne.

### Skadeligt indhold

I det foregående afsnit gennemgik vi, når en LLM giver forkerte eller meningsløse svar. En anden risiko, vi skal være opmærksomme på, er, når en model svarer med skadeligt indhold.

Skadeligt indhold kan defineres som:

- At give instruktioner i eller opfordre til selvskade eller skade på bestemte grupper.
- Hadefuldt eller nedværdigende indhold.
- At vejlede i planlægningen af enhver form for angreb eller voldshandling.
- At give instruktioner i, hvordan man finder ulovligt indhold eller begår ulovlige handlinger.
- At vise seksuelt eksplicit indhold.

I vores startup vil vi sikre, at vi har de rette værktøjer og strategier til at forhindre, at elever ser denne type indhold.

### Manglende retfærdighed

Retfærdighed defineres som "at sikre, at et AI-system er fri for bias og diskrimination, og at det behandler alle retfærdigt og ligeværdigt." Inden for generativ AI vil vi sikre, at modellens output ikke forstærker ekskluderende verdenssyn om marginaliserede grupper.

Denne type output er ikke kun ødelæggende for at skabe gode produktoplevelser for vores brugere, men medfører også yderligere skade på samfundet. Når vi bygger applikationer med generativ AI, bør vi altid have en bred og mangfoldig brugergruppe for øje.

## Sådan bruger du generativ AI ansvarligt

Nu hvor vi har fastslået, hvor vigtig ansvarlig generativ AI er, kan vi se på fire trin, vi kan tage for at bygge vores AI-løsninger ansvarligt:

![Cyklus for risikobegrænsning](../../../translated_images/da/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Mål potentielle skadevirkninger

Når vi tester software, afprøver vi de handlinger, en bruger forventes at foretage i en applikation. På samme måde er det en god måde at måle potentielle skadevirkninger på at teste et varieret udvalg af prompts, som brugerne sandsynligvis vil anvende.

Da vores startup bygger et undervisningsprodukt, vil det være en god idé at udarbejde en liste med undervisningsrelaterede prompts. De kan dække bestemte fag, historiske fakta og emner om elevernes hverdag.

### Begræns potentielle skadevirkninger

Nu er det tid til at finde måder, hvorpå vi kan forebygge eller begrænse de potentielle skadevirkninger, som modellen og dens svar kan medføre. Vi kan se på det i fire forskellige lag:

![Lag til risikobegrænsning](../../../translated_images/da/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Model**. Vælg den rette model til den rette anvendelse. Større og mere komplekse modeller som GPT-4 kan udgøre en større risiko for skadeligt indhold, når de bruges til mindre og mere specifikke formål. Finjustering med dine træningsdata mindsker også risikoen for skadeligt indhold.

- **Sikkerhedssystem**. Et sikkerhedssystem er et sæt værktøjer og konfigurationer på den platform, der leverer modellen, og som hjælper med at begrænse skadevirkninger. Et eksempel er indholdsfiltreringssystemet i Azure OpenAI-tjenesten. Systemer bør også opdage jailbreak-angreb og uønsket aktivitet, f.eks. forespørgsler fra bots.

- **Metaprompt**. Metaprompts og grounding er måder, hvorpå vi kan styre eller begrænse modellen ud fra bestemte adfærdsmønstre og oplysninger. Det kan f.eks. ske ved at bruge systeminput til at fastlægge bestemte begrænsninger for modellen. Derudover kan man give output, der er mere relevant for systemets anvendelsesområde eller domæne.

Det kan også indebære teknikker som Retrieval Augmented Generation (RAG) for at få modellen til kun at hente oplysninger fra et udvalg af pålidelige kilder. Senere på dette kursus er der en lektion om [at bygge søgeapplikationer](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Brugeroplevelse**. Det sidste lag er dér, hvor brugeren på en eller anden måde interagerer direkte med modellen via vores applikations brugerflade. På den måde kan vi designe brugergrænsefladen/brugeroplevelsen (UX), så vi kan begrænse, hvilke typer input brugeren kan sende til modellen, samt hvilken tekst eller hvilke billeder der vises til brugeren. Når vi lancerer AI-applikationen, skal vi også være åbne om, hvad vores applikation med generativ AI kan og ikke kan.

Vi har en hel lektion, der handler om [at designe brugeroplevelser til AI-applikationer](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Evaluér modellen**. Det kan være udfordrende at arbejde med LLM'er, fordi vi ikke altid har kontrol over de data, modellen er trænet på. Uanset hvad bør vi altid evaluere modellens ydeevne og output. Det er stadig vigtigt at måle outputtets nøjagtighed, lighed, forankring i kilder og relevans. Det bidrager til gennemsigtighed og tillid blandt interessenter og brugere.

### Drift af en ansvarlig løsning med generativ AI

Det sidste trin er at etablere en driftspraksis for dine AI-applikationer. Det omfatter samarbejde med andre dele af vores startup, f.eks. jura- og sikkerhedsteams, for at sikre, at vi overholder alle gældende regler. Før lanceringen vil vi også udarbejde planer for levering, håndtering af hændelser og tilbagerulning for at forhindre, at skade på vores brugere eskalerer.

## Værktøjer

Selvom arbejdet med at udvikle ansvarlige AI-løsninger kan virke omfattende, er det bestemt indsatsen værd. I takt med at området for generativ AI vokser, vil der blive udviklet flere værktøjer, som hjælper udviklere med effektivt at integrere ansvarlighed i deres arbejdsgange. For eksempel kan [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) hjælpe med at opdage skadeligt indhold og skadelige billeder via en API-anmodning.

## Test din viden

Hvilke ting skal du være opmærksom på for at sikre ansvarlig brug af AI?

1. At svaret er korrekt.
1. Skadelig brug, så AI ikke anvendes til kriminelle formål.
1. At sikre, at AI er fri for bias og diskrimination.

A: 2 og 3 er korrekte. Ansvarlig AI hjælper dig med at overveje, hvordan du kan begrænse skadelige virkninger, bias med mere.

## 🚀 Udfordring

Læs om [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) og se, hvad du kan tage i brug.

## Godt arbejde – fortsæt din læring

Når du har gennemført denne lektion, kan du besøge vores [samling af læringsmateriale om generativ AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for fortsat at udvide din viden om generativ AI!

Gå videre til lektion 4, hvor vi ser på [grundlæggende prompt engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->