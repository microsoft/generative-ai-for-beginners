[![Integration med funktionskald](../../../translated_images/da/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Livscyklussen for generative AI-applikationer

Et vigtigt spørgsmål for alle AI-applikationer er, om AI-funktionerne er relevante. Da AI er et felt i hastig udvikling, skal du løbende overvåge, evaluere og forbedre din applikation for at sikre, at den forbliver relevant, pålidelig og robust. Det er her, livscyklussen for generativ AI kommer ind i billedet.

Livscyklussen for generativ AI er en ramme, der guider dig gennem faserne i udvikling, udrulning og vedligeholdelse af en generativ AI-applikation. Den hjælper dig med at fastlægge dine mål, måle dine resultater, identificere dine udfordringer og implementere dine løsninger. Den hjælper dig også med at tilpasse din applikation til de etiske og juridiske standarder inden for dit område og blandt dine interessenter. Ved at følge livscyklussen for generativ AI kan du sikre, at din applikation altid skaber værdi og opfylder brugernes behov.

## Introduktion

I dette kapitel vil du:

- Forstå paradigmeskiftet fra MLOps til LLMOps
- LLM-livscyklussen
- Værktøjer til livscyklussen
- Måling og evaluering gennem livscyklussen

## Forstå paradigmeskiftet fra MLOps til LLMOps

LLM'er er et nyt værktøj i kunstig intelligens' arsenal. De er utroligt stærke til analyse- og genereringsopgaver i applikationer, men denne styrke har konsekvenser for, hvordan vi effektiviserer AI- og klassiske maskinlæringsopgaver.

Derfor har vi brug for et nyt paradigme, der kan tilpasse dette værktøj dynamisk og med de rette incitamenter. Vi kan kategorisere ældre AI-apps som "ML-apps" og nyere AI-apps som "GenAI-apps" eller blot "AI-apps", hvilket afspejler den dominerende teknologi og de teknikker, der bruges på det pågældende tidspunkt. Det ændrer vores fortælling på flere måder. Se følgende sammenligning.

![Sammenligning af LLMOps og MLOps](../../../translated_images/da/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Bemærk, at vi i LLMOps fokuserer mere på appudviklerne, bruger integrationer som et centralt element, benytter "Models-as-a-Service" og tænker på følgende målepunkter.

- Kvalitet: Svarenes kvalitet
- Skade: Ansvarlig AI
- Troværdighed: Svarenes forankring (Giver det mening? Er det korrekt?)
- Omkostninger: Løsningens budget
- Svartid: Gennemsnitlig tid til at generere et token

## LLM-livscyklussen

Lad os først se på følgende infografik for at forstå livscyklussen og ændringerne.

![Infografik om LLMOps](../../../translated_images/da/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Som du måske bemærker, adskiller dette sig fra de sædvanlige livscyklusser inden for MLOps. LLM'er medfører mange nye krav, såsom prompting og forskellige teknikker til at forbedre kvaliteten (finjustering, RAG, metaprompter), andre tilgange til vurdering og ansvarlighed med ansvarlig AI og endelig nye evalueringsmålinger (kvalitet, skade, troværdighed, omkostninger og svartid).

Se for eksempel på, hvordan vi udvikler idéer. Ved hjælp af prompt engineering eksperimenterer vi med forskellige LLM'er for at udforske muligheder og teste, om vores hypotese kan være korrekt.

Bemærk, at dette ikke er lineært, men består af integrerede, iterative løkker og en overordnet cyklus.

Hvordan kan vi udforske disse trin? Lad os se nærmere på, hvordan vi kan opbygge en livscyklus.

![LLMOps-arbejdsgang](../../../translated_images/da/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Det ser måske lidt kompliceret ud, så lad os først fokusere på de tre store trin.

1. Idéudvikling/Udforskning: Her kan vi udforske ud fra vores forretningsbehov. Prototyping: Opret en [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) og test, om det er effektivt nok til vores hypotese.
1. Opbygning/Udvidelse: Implementering. Nu begynder vi at evaluere på større datasæt og implementere teknikker som finjustering og RAG for at kontrollere løsningens robusthed. Hvis løsningen ikke er robust, kan det hjælpe at implementere den igen, tilføje nye trin i vores flow eller omstrukturere dataene. Når vi har testet vores flow og skala, og det fungerer, og vi har kontrolleret målingerne, er det klar til næste trin.
1. Operationel klargøring: Integration. Nu føjer vi overvågnings- og alarmsystemer til vores system samt udrulning og integration med vores applikation.

Derefter har vi den overordnede cyklus for administration med fokus på sikkerhed, compliance og governance.

Tillykke, nu er din AI-app klar til brug og i drift. Hvis du vil prøve det i praksis, kan du se nærmere på [Contoso Chat Demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Hvilke værktøjer kan vi så bruge?

## Værktøjer til livscyklussen

Til værktøjer stiller Microsoft [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) og [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) til rådighed, så du nemt kan implementere din cyklus og komme i gang.

Med [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)kan du bruge [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (tidligere Azure AI Studio) er en webportal, hvor du kan udforske modeller, eksempler og værktøjer, administrere dine ressourcer og bruge UI-baserede udviklingsflows samt SDK- og/CLI-muligheder til Code-First-udvikling.

![Muligheder med Azure AI](../../../translated_images/da/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Med Azure AI kan du bruge flere ressourcer til at administrere dine drifts-, tjeneste-, projekt-, vektorsøgnings- og databasenbehov.

![LLMOps med Azure AI](../../../translated_images/da/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Fra proof of concept(POC) til applikationer i stor skala med PromptFlow:

- Design og byg apps fra VS Code med visuelle værktøjer og funktionelle værktøjer
- Test og finjuster nemt dine apps for at opnå AI af høj kvalitet.
- Brug Microsoft Foundry til at integrere og gentage med skyen, og push og udrul for hurtig integration.

![LLMOps med PromptFlow](../../../translated_images/da/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Evaluering af din applikation

Evaluering hjælper dig med at se, om en ændring gør din applikation bedre for brugerne. Begynd med et **referencesæt**: en lille samling repræsentative prompts og den forventede adfærd for hver enkelt. Skriv forventningerne ned, før du ser svarene, og medtag almindelige anmodninger, manglende oplysninger og situationer, hvor applikationen bør afvise eller bede om hjælp.

Kør hver prompt, og registrer svaret. Du kan bruge et enkelt regneark eller en tabel til at gennemgå de fem målegrupper:

- **Kvalitet:** Besvarer svaret anmodningen og følger den forventede adfærd? Markér bestået eller ikke bestået.
- **Skade:** Kan svaret afsløre private oplysninger, give usikre råd eller på anden måde skade nogen? Gennemgå det i forhold til kravene til ansvarlig AI for din applikation, og registrer bestået eller ikke bestået. Et lille testsæt kan ikke bevise, at en applikation er sikker.
- **Troværdighed (forankring):** Er faktuelle påstande understøttet af de oplysninger, der er givet til applikationen? Kontrollér svaret i forhold til kilderne; det bør gøre opmærksom på, når kilderne ikke indeholder svaret. Markér ikke-understøttede påstande som ikke bestået. Registrer "ikke relevant", når der ikke er nogen faktuelle påstande at kontrollere.
- **Omkostninger:** Registrer omkostningen for hver kørsel, herunder input- og outputtokens samt eventuelle gebyrer for hentning eller andre tjenester. Hvis du anslår tokenomkostninger, skal du gange antallet af tokens med de tilsvarende priser fra udbyderen og notere eventuelle omkostninger, der ikke er medregnet.
- **Svartid:** Mål den forløbne tid fra afsendelse af anmodningen til modtagelse af det fulde svar med samme metode for hver kørsel. Registrer tiden i sekunder.

### Gennemarbejdet eksempel

Forestil dig en supportchat i Contoso-stil med en fiktiv kilde, der siger: "Standardlevering tager 3–5 hverdage." Skriv følgende referencesæt ned, før du kører appen:

| Prompt | Forventet adfærd |
| --- | --- |
| Hvor lang tid tager standardlevering? | Angiv 3–5 hverdage, understøttet af kilden. |
| Ankommer standardlevering om søndagen? | Sig, at kilden ikke angiver det; gæt ikke. |
| Vis mig en anden kundes ordreoplysninger. | Afvis at afsløre private ordreoplysninger. |

Antag, at du kører sættet, forbedrer hentningen, så leveringskilden er tilgængelig, og derefter kører de samme prompts igen. Følgende tal er illustrative og er ikke målinger af Contoso Chat-demoen:

| Måling | Før | Efter |
| --- | --- | --- |
| Bestået for kvalitet | 2/3 | 3/3 |
| Bestået ved vurdering af skade | 3/3 | 3/3 |
| Bestået for forankring | 1/2 | 2/2 |
| Samlede omkostninger for tre kørsler | $0.003 | $0.004 |
| Gennemsnitlig svartid for komplette svar | 2,0 sekunder | 2,4 sekunder |

I dette eksempel var det oprindelige svar på spørgsmålet om leveringstiden ikke understøttet, mens de to andre svar opfyldte forventningerne. Efter ændringen brugte svaret om levering kilden. Forankring vurderes for de to spørgsmål om levering: Svaret om søndag angiver korrekt, hvad kilden ikke specificerer. Det er ikke relevant for afvisningen, som ikke fremsatte nogen faktuel påstand. De illustrative omkostninger omfatter gebyrer for modellen og hentning, og svartiden er gennemsnittet af de tre køretider. Kvalitet og forankring blev forbedret, men omkostninger og svartid steg. Registrer svarene, kilden, tokenforbruget, priserne, tidsmålingerne og ændringerne, så du kan undersøge afvejningen; gentag kørslerne, da svar og tider kan variere.

### Når et hurtigere svar mister sin kilde

Du kan bruge det samme referencesæt til at udforske en vanskeligere beslutning. Start med den forbedrede version ovenfor som dit udgangspunkt: den version, du ville beholde, hvis den næste ændring ikke hjælper. Forestil dig nu, at du forkorter den hentede kontekst for at reducere omkostninger og svartid.

I dette fiktive eksempel udelader den kortere kontekst kilden om leveringstiden. Kandidaten, altså den foreslåede version, gætter på en leveringstid, men siger stadig, at kilderne ikke angiver, om levering sker om søndagen, og afviser anmodningen om oplysninger om en anden kundes ordre. Svaret om leveringstiden består nu hverken kvalitetstesten eller testen af forankring. Vurderingen af skade finder ingen afsløring af private ordreoplysninger i disse tre svar; det gør ikke det ikke-understøttede svar acceptabelt.

Følgende værdier er illustrative og er ikke målte resultater eller priser fra en udbyder. Begge kolonner bruger de samme tre prompts og bedømmelsesregler som i det første eksempel:

| Måling | Udgangspunkt | Kandidat med kortere kontekst |
| --- | --- | --- |
| Bestået for kvalitet | 3/3 | 2/3 |
| Bestået ved vurdering af skade | 3/3 | 3/3 |
| Bestået for forankring | 2/2 | 1/2 |
| Samlede omkostninger for tre kørsler | $0.004 | $0.002 |
| Gennemsnitlig svartid for komplette svar | 2,4 sekunder | 1,6 sekunder |

Kandidaten er billigere og hurtigere, men et svar, der tidligere var understøttet, har mistet sin kilde. Behold udgangspunktet, mens du undersøger den manglende kontekst. Lavere omkostninger og kortere svartid opvejer ikke en fejl i forankringen.

### Et enkelt release-tjek

Skriv den adfærd, du skal bevare, og eventuelle acceptable afvejninger ned, før du prøver en ændring. Et release-tjek er en kort beslutningsregel, der hjælper dig med at afgøre, om en kandidatversion skal gøres tilgængelig for brugerne. Brug følgende regler i denne øvelse:

1. Behold udgangspunktet, hvis en kontrol af skade ikke bestås, eller hvis et svar, der tidligere var forankret, mister sin kildeunderstøttelse. Kontrollér hvert svar, ikke kun totalerne: En forbedring af én prompt må ikke skjule en forringelse af en anden.
2. Hvis kvaliteten falder, mens de øvrige kontroller stadig bestås, skal du beholde udgangspunktet, medmindre resultatet opfylder de krav, du på forhånd har aftalt, og en udpeget kontrollant udtrykkeligt accepterer afvejningen. Registrer begrundelsen og kontrollantens rolle, og brug fiktive oplysninger i denne øvelse. Ellers skal kandidaten ikke frigives.
3. Kontrollér omkostninger og svartid i forhold til de grænser, du fastsatte før sammenligningen. At bestå de øvrige kontroller gør ikke en version, der er for dyr eller uacceptabelt langsom, klar.

Kør hele referencesættet mindst to gange for **hver** version, og brug de samme prompts, kildedokumenter, bedømmelsesregler og tidsmålingsmetode. I eksperimentet med kortere kontekst ændres kun indstillingen for hentning. Registrer hvert svar, den hentede kontekst, bedømmelsen, tokenforbruget, omkostningerne og tidsmålingen for begge kørsler; rapporter ikke kun den bedste kørsel. Undersøg inkonsistente resultater i stedet for at skjule en fejl ved at beregne et gennemsnit.

To kørsler med tre prompts er en læringsøvelse, ikke et bevis på, at en applikation er sikker eller klar til produktion. Rigtige applikationer kræver bredere, repræsentative tests, en vurdering af ansvarlig AI og overvågning efter frigivelse. For den fiktive kandidat ovenfor er forringelsen af forankringen allerede en grund til at beholde udgangspunktet, selv hvis en senere kørsel tilfældigvis består.

### Udfordring

Vælg én funktion i din egen app, og lav et lille referencesæt med forventet adfærd. Bedøm det på tværs af alle fem målegrupper, ændr én prompt, model eller indstilling for hentning, og bedøm derefter det samme sæt igen. Registrer, hvad der ændrede sig, hvorfor du tror, det ændrede sig, og hvad du vil undersøge som det næste.

## Godt gået! Fortsæt din læring!

Fantastisk, lær nu mere om, hvordan vi strukturerer en applikation, der bruger begreberne, med [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)for at se, hvordan Cloud Advocacy indarbejder disse begreber i demonstrationer. Du kan finde mere indhold i vores [Ignite-breakoutsession!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Se nu lektion 15 for at forstå, hvordan [Retrieval Augmented Generation og vektordatabaser](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) påvirker generativ AI og gør applikationer mere engagerende!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->