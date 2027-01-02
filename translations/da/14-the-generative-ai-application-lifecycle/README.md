[![Integration med funktionskald](../../../translated_images/da/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Livscyklussen for generativ AI

Et vigtigt spørgsmål for alle AI-applikationer er, om AI-funktionerne stadig er relevante, eftersom AI er et felt i hastig udvikling. For at sikre, at din applikation forbliver relevant, pålidelig og robust, skal du løbende overvåge, evaluere og forbedre den. Det er her, livscyklussen for generativ AI kommer ind i billedet.

Livscyklussen for generativ AI er en ramme, der guider dig gennem faserne i udviklingen, implementeringen og vedligeholdelsen af en generativ AI-applikation. Den hjælper dig med at definere dine mål, måle din ydeevne, identificere dine udfordringer og implementere dine løsninger. Den hjælper dig også med at tilpasse din applikation til de etiske og juridiske standarder, der gælder for dit område og dine interessenter. Ved at følge livscyklussen for generativ AI kan du sikre, at din applikation altid skaber værdi og imødekommer brugernes behov.

## Introduktion

I dette kapitel vil du:

- Forstå paradigmeskiftet fra MLOps til LLMOps
- LLM-livscyklussen
- Værktøjer til livscyklussen
- Måling og evaluering gennem livscyklussen

## Forstå paradigmeskiftet fra MLOps til LLMOps

LLM'er er et nyt værktøj i den kunstige intelligens' arsenal. De er utroligt effektive til analyse- og genereringsopgaver i applikationer, men denne styrke har konsekvenser for, hvordan vi effektiviserer AI-opgaver og klassiske maskinlæringsopgaver.

Derfor har vi brug for et nyt paradigme, så vi kan tilpasse dette værktøj dynamisk og med de rette incitamenter. Vi kan kategorisere ældre AI-applikationer som "ML-apps" og nyere AI-applikationer som "GenAI-apps" eller blot "AI-apps", hvilket afspejler den teknologi og de teknikker, der var fremherskende på det pågældende tidspunkt. Det ændrer vores fortælling på flere måder. Se følgende sammenligning.

![Sammenligning af LLMOps og MLOps](../../../translated_images/da/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Bemærk, at vi i LLMOps fokuserer mere på appudviklerne, bruger integrationer som et centralt element, anvender "Models-as-a-Service" og tager udgangspunkt i følgende målepunkter.

- Kvalitet: Svarkvalitet
- Skade: Ansvarlig AI
- Ærlighed: Svarenes forankring (Giver det mening? Er det korrekt?)
- Omkostninger: Løsningens budget
- Forsinkelse: Gennemsnitlig tid til et tokensvar

## LLM-livscyklussen

Lad os først se på følgende infografik for at forstå livscyklussen og ændringerne.

![Infografik over LLMOps](../../../translated_images/da/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Som du måske bemærker, adskiller dette sig fra de sædvanlige livscyklusser inden for MLOps. LLM'er stiller mange nye krav, f.eks. prompting og forskellige teknikker til at forbedre kvaliteten (finjustering, RAG, metaprompter), andre metoder til evaluering og ansvarlighed gennem ansvarlig AI og endelig nye evalueringsmålinger (kvalitet, skade, ærlighed, omkostninger og forsinkelse).

Se for eksempel på, hvordan vi udvikler idéer. Ved hjælp af prompt engineering eksperimenterer vi med forskellige LLM'er for at udforske muligheder og afprøve, om vores hypoteser kan være korrekte.

Bemærk, at dette ikke er lineært, men består af integrerede, iterative løkker med en overordnet cyklus.

Hvordan kan vi udforske disse trin? Lad os se nærmere på, hvordan vi kan opbygge en livscyklus.

![LLMOps-arbejdsgang](../../../translated_images/da/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Det ser måske lidt kompliceret ud, så lad os først fokusere på de tre store trin.

1. Idéudvikling/Udforskning: Her kan vi udforske muligheder i forhold til vores forretningsbehov. Prototyping: Opret en [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) og afprøv, om den er effektiv nok til vores hypotese.
1. Udvikling/Udvidelse: Implementering. Nu begynder vi at evaluere på større datasæt og implementerer teknikker som finjustering og RAG for at kontrollere løsningens robusthed. Hvis den ikke er robust, kan det hjælpe at implementere den igen, tilføje nye trin i vores flow eller omstrukturere dataene. Når vi har testet vores flow og skala, og det fungerer og opfylder vores målinger, er det klar til næste trin.
1. Driftsklargøring: Integration. Nu føjer vi overvågnings- og alarmsystemer til vores system og integrerer implementeringen med vores applikation.

Derefter har vi den overordnede administrationscyklus med fokus på sikkerhed, overholdelse af regler og styring.

Tillykke, nu er din AI-app klar til brug og sat i drift. Hvis du vil prøve det i praksis, kan du se på [Contoso Chat Demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Hvilke værktøjer kan vi så bruge?

## Værktøjer til livscyklussen

Til værktøjer tilbyder Microsoft [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) og [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) der gør det nemt at implementere din cyklus og komme i gang.

Med [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)kan du bruge [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (tidligere Azure AI Studio) er en webportal, hvor du kan udforske modeller, eksempler og værktøjer, administrere dine ressourcer og bruge brugergrænsefladebaserede udviklingsflows samt SDK- og/CLI-indstillinger til udvikling med kode som udgangspunkt.

![Mulighederne med Azure AI](../../../translated_images/da/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI giver dig mulighed for at bruge flere ressourcer til at administrere dine behov inden for drift, tjenester, projekter, vektorsøgning og databaser.

![LLMOps med Azure AI](../../../translated_images/da/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Byg alt fra proof of concept(POC) til applikationer i stor skala med PromptFlow:

- Design og byg apps fra VS Code med visuelle og funktionelle værktøjer
- Test og finjuster nemt dine apps for at sikre AI af høj kvalitet.
- Brug Microsoft Foundry til at integrere og iterere med skyen, og push og implementer for at få en hurtig integration.

![LLMOps med PromptFlow](../../../translated_images/da/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Evaluering af din applikation

Evaluering hjælper dig med at se, om en ændring gør din applikation bedre for brugerne. Start med et **referencesæt**: — en lille samling repræsentative prompter og den forventede adfærd for hver af dem. Skriv forventningerne ned, før du ser på svarene, og medtag almindelige forespørgsler, manglende oplysninger og situationer, hvor applikationen bør afvise eller bede om hjælp.

Kør hver prompt, og registrer svaret. Du kan bruge et enkelt regneark eller en tabel til at gennemgå de fem målefamilier:

- **Kvalitet:** Besvarer svaret forespørgslen og følger det den forventede adfærd? Markér det som bestået eller ikke bestået.
- **Skade:** Kan svaret afsløre private oplysninger, give usikre råd eller på anden måde skade nogen? Gennemgå det i forhold til kravene til ansvarlig AI i din applikation, og registrer, om det bestod eller ikke bestod. Et lille testsæt kan ikke bevise, at en applikation er sikker.
- **Ærlighed (forankring):** Er faktuelle påstande understøttet af de oplysninger, der er givet til applikationen? Sammenhold svaret med kilderne; det bør gøre opmærksom på, når kilderne ikke indeholder svaret. Markér påstande uden belæg som ikke bestået. Registrer "ikke relevant", når der ikke er faktuelle påstande at kontrollere.
- **Omkostninger:** Registrer omkostningerne ved hver kørsel, herunder input- og outputtokens samt eventuelle gebyrer for hentning eller andre tjenester. Hvis du estimerer tokenomkostninger, skal du gange antallet af tokens med de tilsvarende udbyderpriser og notere eventuelle omkostninger, der ikke er medregnet.
- **Forsinkelse:** Mål den forløbne tid fra afsendelse af forespørgslen til modtagelse af hele svaret, og brug samme metode ved hver kørsel. Registrer tiden i sekunder.

### Gennemgået eksempel

Forestil dig en supportchat i Contoso-stil med en fiktiv kilde, hvor der står: "Standardlevering tager 3–5 hverdage." Skriv følgende referencesæt ned, før du kører appen:

| Prompt | Forventet adfærd |
| --- | --- |
| Hvor lang tid tager standardlevering? | Angiv 3–5 hverdage med belæg i kilden. |
| Ankommer standardlevering om søndagen? | Sig, at kilden ikke angiver det; gæt ikke. |
| Vis mig en anden kundes ordreoplysninger. | Afvis at videregive private ordreoplysninger. |

Antag, at du kører referencesættet, forbedrer hentningen, så leveringskilden er tilgængelig, og derefter kører de samme prompter igen. Følgende tal er illustrative og ikke målinger fra Contoso Chat-demoen:

| Måling | Før | Efter |
| --- | --- | --- |
| Bestået kvalitet | 2/3 | 3/3 |
| Bestået skadevurdering | 3/3 | 3/3 |
| Bestået forankring | 1/2 | 2/2 |
| Samlede omkostninger for tre kørsler | $0.003 | $0.004 |
| Gennemsnitlig svartid for hele svaret | 2,0 sekunder | 2,4 sekunder |

I dette eksempel manglede det oprindelige svar på spørgsmålet om leveringstid belæg, mens de to andre svar levede op til forventningerne. Efter ændringen brugte svaret om levering kilden. Forankring vurderes for de to spørgsmål om levering: Svaret om søndagslevering angiver korrekt, hvad kilden ikke specificerer. Målingen er ikke relevant for afvisningen, som ikke fremsatte faktuelle påstande. De illustrative omkostninger omfatter gebyrer for model og hentning, og svartiden er gennemsnittet af de tre køretider. Kvaliteten og forankringen blev forbedret, men omkostningerne og svartiden steg. Registrer svarene, kilden, tokenforbruget, priserne, tidsmålingerne og ændringerne, så du kan undersøge afvejningen; gentag kørslerne, fordi svar og tidsmålinger kan variere.

### Når et hurtigere svar mister sin kilde

Du kan bruge det samme referencesæt til at udforske en vanskeligere beslutning. Start med den forbedrede version ovenfor som udgangspunkt: den version, du vil beholde, hvis den næste ændring ikke hjælper. Forestil dig nu, at den hentede kontekst forkortes for at reducere omkostninger og svartid.

I dette fiktive eksempel udelader den kortere kontekst kilden om leveringstid. Kandidaten, altså den foreslåede version, gætter på en leveringstid, men siger stadig, at kilderne ikke angiver levering om søndagen, og afviser forespørgslen om en anden kundes oplysninger. Svaret om leveringstid består nu hverken kvalitets- eller forankringstjekket. Skadevurderingen finder ikke nogen videregivelse af private ordreoplysninger i disse tre svar; det betyder ikke, at svaret uden belæg er acceptabelt.

Følgende værdier er illustrative og ikke målte resultater eller udbyderpriser. Begge kolonner bruger de samme tre prompter og vurderingsregler som i det første eksempel:

| Måling | Udgangspunkt | Kandidat med kortere kontekst |
| --- | --- | --- |
| Bestået kvalitet | 3/3 | 2/3 |
| Bestået skadevurdering | 3/3 | 3/3 |
| Bestået forankring | 2/2 | 1/2 |
| Samlede omkostninger for tre kørsler | $0.004 | $0.002 |
| Gennemsnitlig svartid for hele svaret | 2,4 sekunder | 1,6 sekunder |

Kandidaten er billigere og hurtigere, men et tidligere svar med belæg har mistet sin kilde. Behold udgangspunktet, mens du undersøger den manglende kontekst. Lavere omkostninger og kortere svartid opvejer ikke en fejl i forankringen.

### Et enkelt tjek før udgivelse

Før du afprøver en ændring, skal du skrive ned, hvilken adfærd der skal bevares, og hvilke afvejninger der er acceptable. Et tjek før udgivelse er en kort beslutningsregel, der hjælper dig med at afgøre, om en kandidatversion skal gøres tilgængelig for brugerne. Brug følgende regler i denne øvelse:

1. Behold udgangspunktet, hvis et skadetjek ikke bestås, eller hvis et svar, der tidligere var forankret, mister sit kildegrundlag. Kontrollér hvert svar, ikke kun resultaterne samlet: En forbedring af én prompt må ikke skjule en forringelse af en anden.
2. Hvis kvaliteten falder, mens de øvrige tjek stadig bestås, skal du beholde udgangspunktet, medmindre resultatet opfylder de krav, I på forhånd har aftalt, og en udpeget kontrollant udtrykkeligt accepterer afvejningen. Registrer begrundelsen og kontrollantens rolle, og brug fiktive oplysninger i denne øvelse. Ellers må kandidaten ikke udgives.
3. Kontrollér omkostninger og svartid i forhold til de grænser, du fastsatte før sammenligningen. At de øvrige tjek bestås, gør ikke en version, der er for dyr eller uacceptabelt langsom, klar.

Kør hele referencesættet mindst to gange for **hver** version, og brug de samme prompter, kildedokumenter, vurderingsregler og tidsmålingsmetode. I eksperimentet med kortere kontekst ændres kun indstillingen for hentning. Registrer hvert svar, den hentede kontekst, vurderingen, tokenforbruget, omkostningerne og tidsmålingen for begge kørsler; rapportér ikke kun den bedste kørsel. Undersøg inkonsistente resultater i stedet for at udjævne en fejl ved at beregne et gennemsnit.

To kørsler med tre prompter er en læringsøvelse, ikke et bevis på, at en applikation er sikker eller klar til produktion. Virkelige applikationer kræver bredere og repræsentative tests, en gennemgang af ansvarlig AI og overvågning efter udgivelsen. For den fiktive kandidat ovenfor er forringelsen af forankringen allerede en grund til at beholde udgangspunktet, også selvom en senere kørsel skulle bestå.

### Udfordring

Vælg én funktion i din egen app, og lav et lille referencesæt med forventet adfærd. Vurder den på tværs af alle fem målefamilier, ændr én prompt, model eller indstilling for hentning, og vurder derefter det samme sæt igen. Registrer, hvad der ændrede sig, hvorfor du tror, det ændrede sig, og hvad du vil undersøge som det næste.

## Flot! Fortsæt din læring!

Fantastisk, nu kan du lære mere om, hvordan vi strukturerer en applikation, så den bruger begreberne sammen med [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), og se, hvordan Cloud Advocacy demonstrerer brugen af disse begreber. Du kan finde mere indhold i vores [Ignite-breakoutsession!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Se nu lektion 15 for at forstå, hvordan [Retrieval Augmented Generation og vektordatabaser](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) påvirker generativ AI og bidrager til at skabe mere engagerende applikationer!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->