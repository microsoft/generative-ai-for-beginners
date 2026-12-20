# Grundlæggende prompt engineering

[![Grundlæggende prompt engineering](../../../translated_images/da/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Introduktion
Dette modul gennemgår grundlæggende begreber og teknikker til at skabe effektive prompts til generative AI-modeller. Den måde, du formulerer din prompt til en LLM på, har også betydning. En omhyggeligt udformet prompt kan give et svar af bedre kvalitet. Men hvad betyder udtryk som _prompt_ og _prompt engineering_ så? Og hvordan forbedrer jeg det _input_ som jeg sender til LLM'en? Det er spørgsmål, vi vil forsøge at besvare i dette og det næste kapitel.

_Generativ AI_ kan skabe nyt indhold (f.eks. tekst, billeder, lyd, kode osv.) som svar på brugerforespørgsler. Det sker ved hjælp af _store sprogmodeller_ som OpenAI's GPT ("Generative Pre-trained Transformer") -serien, der er trænet til at bruge naturligt sprog og kode.

Brugere kan nu interagere med disse modeller ved hjælp af velkendte metoder som chat, uden at have brug for teknisk ekspertise eller træning. Modellerne er _promptbaserede_ - brugerne sender et tekstinput (prompt) og får AI'ens svar (fuldførelse). Derefter kan de "chatte med AI'en" i flere omgange og forfine deres prompt, indtil svaret svarer til deres forventninger.

"Prompts" bliver nu den primære _programmeringsgrænseflade_ til generative AI-apps: De fortæller modellerne, hvad de skal gøre, og påvirker kvaliteten af de svar, der returneres. "Prompt engineering" er et hurtigt voksende forskningsfelt, der fokuserer på _udformning og optimering_ af prompts for at levere ensartede svar af høj kvalitet i stor skala.

## Læringsmål

I denne lektion lærer vi, hvad prompt engineering er, hvorfor det er vigtigt, og hvordan vi kan udforme mere effektive prompts til et bestemt model- og applikationsmål. Vi gennemgår grundlæggende begreber og bedste praksis inden for prompt engineering og lærer om et interaktivt "sandkassemiljø" i Jupyter Notebooks, hvor vi kan se begreberne anvendt på konkrete eksempler.

Når lektionen er slut, kan vi:

1. Forklare, hvad prompt engineering er, og hvorfor det er vigtigt.
2. Beskrive promptens bestanddele, og hvordan de bruges.
3. Lære bedste praksis og teknikker inden for prompt engineering.
4. Anvende de lærte teknikker på konkrete eksempler ved hjælp af et OpenAI-slutpunkt.

## Centrale begreber

Prompt engineering: Praksissen med at udforme og forfine input, så AI-modeller ledes hen imod de ønskede resultater.
Tokenisering: Processen, hvor tekst omdannes til mindre enheder, kaldet tokens, som en model kan forstå og behandle.
Instruktionsjusterede LLM'er: Store sprogmodeller (LLM'er) der er finjusteret med specifikke instruktioner for at forbedre svarenes nøjagtighed og relevans.

## Læringssandkasse

Prompt engineering er i øjeblikket mere en kunst end en videnskab. Den bedste måde at udvikle vores intuition på området er at _øve os mere_ og anvende en metode med forsøg og fejl, der kombinerer ekspertise inden for anvendelsesområdet med anbefalede teknikker og modelspecifikke optimeringer.

Jupyter Notebook-filen, der følger med denne lektion, giver et _sandkasse_ miljø, hvor du kan afprøve det, du lærer, undervejs eller som en del af kodeudfordringen til sidst. For at udføre øvelserne skal du bruge:

1. **En Azure OpenAI API-nøgle** - tjenestens slutpunkt for en udrullet LLM.
2. **Et Python-runtime-miljø** - hvor Notebook kan køres.
3. **Lokale miljøvariabler** - _fuldfør [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) trinnene nu for at blive klar_.

Notebook-filen indeholder _indledende_ øvelser, men du opfordres til at tilføje dine egne _Markdown-_ (beskrivelser) og _kode-_ (promptforespørgsler) sektioner, så du kan afprøve flere eksempler eller idéer og udvikle din intuition for promptdesign.

## Illustreret vejledning

Vil du gerne have det store overblik over lektionens indhold, inden du går i gang? Se denne illustrerede vejledning, som giver dig en fornemmelse af de vigtigste emner og de centrale pointer, du kan overveje for hvert af dem. Lektionsoversigten fører dig fra forståelse af de grundlæggende begreber og udfordringer til håndtering af dem med relevante teknikker og bedste praksis inden for prompt engineering. Bemærk, at afsnittet "Avancerede teknikker" i denne vejledning henviser til indhold, der gennemgås i _næste_ kapitel i dette pensum.

![Illustreret vejledning i prompt engineering](../../../translated_images/da/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Vores startup

Lad os nu tale om, hvordan _dette emne_ hænger sammen med vores startups mission om at [bringe AI-innovation ind i undervisningen](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Vi vil bygge AI-drevne applikationer til _personlig læring_ - så lad os overveje, hvordan forskellige brugere af vores applikation kunne "udforme" prompts:

- **Administratorer** kan bede AI'en om at _analysere læseplansdata for at finde mangler i dækningen_. AI'en kan opsummere resultaterne eller visualisere dem med kode.
- **Undervisere** kan bede AI'en om at _generere en lektionsplan for en bestemt målgruppe og et bestemt emne_. AI'en kan udarbejde den personlige plan i et angivet format.
- **Elever** kan bede AI'en om at _hjælpe dem med et svært fag_. AI'en kan nu vejlede eleverne med lektioner, hints og eksempler, der er tilpasset deres niveau.

Det er kun toppen af isbjerget. Se [Prompts til undervisning](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) - et open source-bibliotek med prompts, kurateret af undervisningseksperter - for at få et bredere indtryk af mulighederne! _Prøv at køre nogle af disse prompts i sandkassen eller i OpenAI Playground for at se, hvad der sker!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Hvad er prompt engineering?

Vi begyndte denne lektion med at definere **prompt engineering** som processen med at _udforme og optimere_ tekstuinput (prompts) for at levere ensartede svar af høj kvalitet (fuldførelser) til et bestemt applikationsmål og en bestemt model. Vi kan betragte det som en proces i to trin:

- _udforme_ den første prompt til en bestemt model og et bestemt mål
- _forfine_ prompten løbende for at forbedre svarets kvalitet

Det er nødvendigvis en proces med forsøg og fejl, der kræver brugerens intuition og indsats for at opnå optimale resultater. Hvorfor er det så vigtigt? For at besvare det spørgsmål skal vi først forstå tre begreber:

- _Tokenisering_ = hvordan modellen "ser" prompten
- _Grundlæggende LLM'er_ = hvordan grundmodellen "behandler" en prompt
- _Instruktionsjusterede LLM'er_ = hvordan modellen nu kan se "opgaver"

### Tokenisering

En LLM ser prompts som en _sekvens af tokens_ hvor forskellige modeller (eller versioner af en model) kan tokenisere den samme prompt på forskellige måder. Da LLM'er trænes på tokens (og ikke på rå tekst), påvirker måden, prompts tokeniseres på, kvaliteten af det genererede svar direkte.

Hvis du vil udvikle en fornemmelse for, hvordan tokenisering fungerer, kan du prøve værktøjer som [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) nedenfor. Indsæt din prompt, og se, hvordan den omdannes til tokens. Læg mærke til, hvordan blanktegn og tegnsætning håndteres. Bemærk, at dette eksempel viser en ældre LLM (GPT-3) - en nyere model kan derfor give et andet resultat.

![Tokenisering](../../../translated_images/da/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Begreb: Grundmodeller

Når en prompt er tokeniseret, forudsiger en [grundlæggende LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) hvilket token der kan komme som det næste. Under **fortræning**, lærer den mønstre fra store tekstsamlinger. Derefter bruger den disse mønstre til at fortsætte en prompt ét token ad gangen, indtil den når en stopbetingelse. Denne træning giver et grundlag for andre opgaver, men lærer ikke i sig selv modellen pålideligt at følge instruktioner.

Vil du se, hvordan promptbaseret fuldførelse fungerer? Indtast prompten ovenfor i [Microsoft Foundry Playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) med standardindstillingerne. Systemet er konfigureret til at behandle prompts som informationsforespørgsler, så du bør få en fuldførelse, der passer til denne kontekst.

Men hvad nu, hvis brugeren vil se noget bestemt, der opfylder bestemte kriterier eller et bestemt opgavemål? Det er her, _instruktionsjusterede_ LLM'er kommer ind i billedet.

![Fuldførelse af chat med en grundlæggende LLM](../../../translated_images/da/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Begreb: Instruktionsjusterede LLM'er

En [instruktionsjusteret LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) begynder med en grundmodel og trænes videre på eksempler på instruktioner og nyttige svar. Dette trin kaldes **overvåget finjustering**, og hjælper modellen med at lære at besvare en forespørgsel i stedet for blot at fortsætte teksten.

Yderligere træning kan benytte **forstærkningslæring baseret på menneskelig feedback (RLHF)**, hvor menneskers sammenligninger af svar bruges til at lede modellen hen imod mere nyttige svar. Disse træningstrin forbedrer evnen til at følge instruktioner, men garanterer ikke, at alle svar er korrekte.

Lad os prøve det - gå tilbage til prompten ovenfor, men ændr nu _systemmeddelelsen_ så den giver følgende instruktion som kontekst:

> _Opsummér det indhold, du får, for en elev i 2. klasse. Begræns resultatet til ét afsnit med 3-5 punkttegn._

Se, hvordan resultatet nu er tilpasset det ønskede mål og format? En underviser kan nu bruge svaret direkte på sine slides til den klasse.

![Fuldførelse af chat med en instruktionsjusteret LLM](../../../translated_images/da/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Hvorfor har vi brug for prompt engineering?

Nu hvor vi ved, hvordan prompts behandles af LLM'er, så lad os tale om, _hvorfor_ vi har brug for prompt engineering. Svaret skyldes, at nutidens LLM'er byder på en række udfordringer, som gør det _sværere at opnå pålidelige og ensartede fuldførelser_ uden at gøre en indsats for at udforme og optimere prompts. For eksempel:

1. **Modellers svar er stokastiske.** Den _samme prompt_ vil sandsynligvis give forskellige svar med forskellige modeller eller modelversioner. Og den kan endda give forskellige resultater med den _samme model_ på forskellige tidspunkter. _Teknikker inden for prompt engineering kan hjælpe os med at minimere disse variationer ved at opstille bedre rammer_.

1. **Modeller kan opfinde svar.** Modeller er fortrænet på _store, men begrænsede_ datasæt, hvilket betyder, at de mangler viden om begreber uden for træningens rammer. Derfor kan de generere fuldførelser, der er unøjagtige, opdigtede eller direkte i modstrid med kendte fakta. _Teknikker inden for prompt engineering hjælper brugerne med at identificere og begrænse sådanne opdigtede oplysninger, f.eks. ved at bede AI'en om kilder eller ræsonnementer_.

1. **Modellers evner varierer.** Nyere modeller eller generationer af modeller har flere funktioner, men medfører også unikke særheder og afvejninger mellem pris og kompleksitet. _Prompt engineering kan hjælpe os med at udvikle bedste praksis og arbejdsgange, der abstraherer forskelle væk og tilpasser sig modelspecifikke krav på en skalerbar og problemfri måde_.

Lad os se dette i praksis i OpenAI Playground eller Azure OpenAI Playground:

- Brug den samme prompt med forskellige LLM-implementeringer (f.eks. OpenAI, Azure OpenAI, Hugging Face) - bemærkede du forskellene?
- Brug den samme prompt gentagne gange med den _samme_ LLM-implementering (f.eks. Azure OpenAI Playground) - hvordan var disse variationer forskellige?

### Eksempel på opdigtede oplysninger

I dette kursus bruger vi udtrykket **"opdigtning"** om det fænomen, hvor LLM'er undertiden genererer faktuelt ukorrekte oplysninger på grund af begrænsninger i deres træning eller andre forhold. Du har måske også hørt det omtalt som _"hallucinationer"_ i populære artikler eller forskningsartikler. Vi anbefaler dog på det kraftigste at bruge _"opdigtning"_ som udtryk, så vi ikke utilsigtet menneskeliggør adfærden ved at tilskrive et maskindrevet resultat en menneskelignende egenskab. Det understøtter også [retningslinjer for ansvarlig AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) terminologisk set, idet udtryk, der i nogle sammenhænge kan opfattes som stødende eller ekskluderende, fjernes.

Vil du have en fornemmelse af, hvordan opdigtede oplysninger opstår? Tænk på en prompt, der beder AI'en om at generere indhold om et emne, der ikke findes (for at sikre, at det ikke findes i træningsdatasættet). Jeg prøvede for eksempel denne prompt:

> **Prompt:** generér en lektionsplan om Marskrigen i 2076.

En websøgning viste, at der fandtes fiktive skildringer (f.eks. tv-serier eller bøger) om krige på Mars, men ingen fra 2076. Sund fornuft fortæller os også, at 2076 er _ude i fremtiden_ og derfor ikke kan være knyttet til en virkelig begivenhed.

Hvad sker der så, når vi kører denne prompt med forskellige LLM-udbydere?

> **Svar 1**: OpenAI Playground (GPT-35)

![Svar 1](../../../translated_images/da/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Svar 2**: Azure OpenAI Playground (GPT-35)

![Svar 2](../../../translated_images/da/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Svar 3**: : Hugging Face Chat Playground (LLama-2)

![Svar 3](../../../translated_images/da/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Som forventet (eller modelversion) giver hver model lidt forskellige svar på grund af stokastisk adfærd og forskelle i modellernes evner. For eksempel henvender den ene model sig til elever i 8. klasse, mens den anden antager, at brugeren går i gymnasiet. Men alle tre modeller genererede svar, der kunne overbevise en uinformeret bruger om, at begivenheden var virkelig.

Teknikker inden for prompt engineering som _metaprompting_ og _konfiguration af temperatur_ kan til en vis grad mindske opdigtede oplysninger fra modeller. Nye tilgange inden for prompt engineering _arkitekturer_ integrerer også nye værktøjer og teknikker problemfrit i promptforløbet for at afbøde eller reducere nogle af disse effekter.

## Casestudie: GitHub Copilot

Lad os afslutte dette afsnit med at se på, hvordan prompt engineering bruges i virkelige løsninger, ved at gennemgå et casestudie: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot er din "AI-parprogrammerer" – den omdanner tekstprompter til kodeforslag og er integreret i dit udviklingsmiljø (f.eks. Visual Studio Code) for at give en problemfri brugeroplevelse. Som dokumenteret i blogindlæggene nedenfor var den tidligste version baseret på OpenAI Codex-modellen – og ingeniørerne indså hurtigt behovet for at finjustere modellen og udvikle bedre prompt engineering-teknikker for at forbedre kodekvaliteten. I juli [lancerede de en forbedret AI-model, der går videre end Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) og giver endnu hurtigere forslag.

Læs indlæggene i rækkefølge for at følge deres læringsrejse.

- **Maj 2023** | [GitHub Copilot bliver bedre til at forstå din kode](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Maj 2023** | [Inde hos GitHub: Arbejdet med LLM'erne bag GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Juni 2023** | [Sådan skriver du bedre prompter til GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Juli 2023** | [.. GitHub Copilot går videre end Codex med en forbedret AI-model](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Juli 2023** | [En udviklervejledning til prompt engineering og LLM'er](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **September 2023** | [Sådan bygger du en virksomhedsapp med LLM: Erfaringer fra GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Du kan også gennemse deres [engineering-blog](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) for flere indlæg som [dette](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) der viser, hvordan disse modeller og teknikker _anvendes_ til at drive løsninger i den virkelige verden.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Konstruktion af prompter

Vi har set, hvorfor prompt engineering er vigtigt – lad os nu forstå, hvordan prompter _konstrueres_ så vi kan evaluere forskellige teknikker til mere effektivt promptdesign.

### Grundlæggende prompt

Lad os begynde med en grundlæggende prompt: et tekstinput, der sendes til modellen uden anden kontekst. Her er et eksempel – når vi sender de første ord af den amerikanske nationalsang til OpenAI's [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) fuldfører den straks _svaret_ med de næste linjer, hvilket illustrerer den grundlæggende forudsigelsesadfærd.

| Prompt (Input)     | Fuldstændiggørelse (Output)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Åh sig, kan du se | Det lyder, som om du begynder på teksten til "The Star-Spangled Banner", USA's nationalsang. Den fulde tekst er ... |

### Kompleks prompt

Lad os nu føje kontekst og instruktioner til den grundlæggende prompt. Med [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) kan vi konstruere en kompleks prompt som en samling af _beskeder_ med:

- Input-//outputpar, der afspejler _brugerens_ input og _assistentens_ svar.
- En systembesked, der angiver konteksten for assistentens adfærd eller personlighed.

Anmodningen har nu formen nedenfor, hvor _tokeniseringen_ effektivt indfanger relevant information fra konteksten og samtalen. Ændring af systemkonteksten kan nu have lige så stor indflydelse på kvaliteten af fuldstændiggørelser som brugerinputtene.

```python
response = client.responses.create(
    model="gpt-6-luna",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Instruktionsprompt

I eksemplerne ovenfor var brugerprompten en enkel tekstforespørgsel, der kan fortolkes som en anmodning om information. Med _instruktions-_ prompter kan vi bruge teksten til at angive en opgave mere detaljeret og dermed give AI'en bedre vejledning. Her er et eksempel:

| Prompt (Input)                                                                                                                                                                                                                         | Fuldstændiggørelse (Output)                                                                                                        | Instruktionstype    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Skriv en beskrivelse af den amerikanske borgerkrig                                                                                                                                                                                                   | _gav et enkelt afsnit som svar_                                                                                              | Enkel              |
| Skriv en beskrivelse af den amerikanske borgerkrig. Angiv vigtige datoer og begivenheder, og beskriv deres betydning                                                                                                                                     | _gav et afsnit efterfulgt af en liste over vigtige datoer for begivenheder med beskrivelser_                                             | Kompleks             |
| Skriv en beskrivelse af den amerikanske borgerkrig i ét afsnit. Giv 3 punkttegn med vigtige datoer og deres betydning. Giv 3 yderligere punkttegn med vigtige historiske personer og deres bidrag. Returner outputtet som en JSON-fil | _returnerer flere detaljer i en tekstboks, formateret som JSON, som du kan kopiere og indsætte i en fil og validere efter behov_ | Kompleks. Formateret. |

## Primært indhold

I eksemplerne ovenfor var prompten stadig ret åben, så LLM'en selv kunne afgøre, hvilken del af dens fortrænede datasæt der var relevant. Med designmønstret _primært indhold_ deles inputteksten i to dele:

- en instruktion (handling)
- relevant indhold (der påvirker handlingen)

Her er et eksempel, hvor instruktionen er "opsummér dette i 2 sætninger".

| Prompt (Input)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Fuldstændiggørelse (Output)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter er den femte planet fra Solen og den største i Solsystemet. Det er en gasgigant med en masse på en tusindedel af Solens, men to en halv gange så stor som alle de andre planeter i Solsystemet tilsammen. Jupiter er et af de klareste objekter, der kan ses med det blotte øje på nattehimlen, og har været kendt af oldtidens civilisationer siden før den nedskrevne historie. Den er opkaldt efter den romerske gud Jupiter.[19] Set fra Jorden kan Jupiter være så lysstærk, at dens reflekterede lys kaster synlige skygger,[20] og den er i gennemsnit det tredje klareste naturlige objekt på nattehimlen efter Månen og Venus. <br/> **Opsummér dette i 2 korte sætninger** | Jupiter, den femte planet fra Solen, er den største i Solsystemet og er kendt for at være et af de klareste objekter på nattehimlen. Den er opkaldt efter den romerske gud Jupiter og er en gasgigant med en masse, der er to en halv gange så stor som alle de andre planeter i Solsystemet tilsammen. |

Det primære indholdssegment kan bruges på flere måder til at skabe mere effektive instruktioner:

- **Eksempler** – I stedet for at fortælle modellen, hvad den skal gøre, med en udtrykkelig instruktion, kan du give den eksempler på, hvad den skal gøre, og lade den udlede mønstret.
- **Signaler** – Følg instruktionen med et "signal", der forbereder fuldstændiggørelsen og leder modellen mod mere relevante svar.
- **Skabeloner** – Det er gentagelige "opskrifter" på prompter med pladsholdere (variabler) der kan tilpasses med data til bestemte anvendelsestilfælde.

Lad os se dem i brug.

### Brug af eksempler

Dette er en tilgang, hvor du bruger det primære indhold til at "fodre modellen" med nogle eksempler på det ønskede output til en given instruktion og lader den udlede mønstret for det ønskede output. Afhængigt af antallet af eksempler kan vi bruge zero-shot-, one-shot-, few-shot-prompting osv.

Prompten består nu af tre komponenter:

- En opgavebeskrivelse
- Et par eksempler på det ønskede output
- Begyndelsen på et nyt eksempel (som bliver en implicit opgavebeskrivelse)

| Læringstype | Prompt (Input)                                                                                                                                        | Fuldstændiggørelse (Output)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | "The Sun is Shining". Oversæt til spansk                                                                                                            | "El Sol está brillando".    |
| One-shot      | "The Sun is Shining" => "El Sol está brillando". <br> "It's a Cold and Windy Day" =>                                                                 | "Es un día frío y ventoso". |
| Few-shot      | Spilleren løb baserne => Baseball <br/> Spilleren slog et es => Tennis <br/> Spilleren slog en sixer => Cricket <br/> Spilleren lavede et slam dunk => | Basketball                  |
|               |                                                                                                                                                       |                             |

Bemærk, at vi skulle give en udtrykkelig instruktion ("Oversæt til spansk") ved zero-shot-prompting, men at den udledes i eksemplet med one-shot-prompting. Few-shot-eksemplet viser, hvordan flere eksempler gør det muligt for modellerne at drage mere præcise slutninger uden yderligere instruktioner.

### Promptsignaler

En anden teknik til at bruge primært indhold er at give _signaler_ i stedet for eksempler. I dette tilfælde giver vi modellen et skub i den rigtige retning ved at _give den en begyndelse_ med et uddrag, der afspejler det ønskede svarformat. Modellen "opfanger signalet" og fortsætter i samme stil.

| Antal signaler | Prompt (Input)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Fuldstændiggørelse (Output)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter er den femte planet fra Solen og den største i Solsystemet. Det er en gasgigant med en masse på en tusindedel af Solens, men to en halv gange så stor som alle de andre planeter i Solsystemet tilsammen. Jupiter er et af de klareste objekter, der kan ses med det blotte øje på nattehimlen, og har været kendt af oldtidens civilisationer siden før den nedskrevne historie. <br/>**Opsummér dette**                                       | Jupiter er den største planet i vores solsystem og den femte fra Solen. Det er en gasgigant med en masse på 1/tusindedel af Solens, men den er tungere end alle de andre planeter tilsammen. Oldtidens civilisationer har kendt Jupiter længe, og den er let at se på nattehimlen.. |
| 1              | Jupiter er den femte planet fra Solen og den største i Solsystemet. Det er en gasgigant med en masse på en tusindedel af Solens, men to en halv gange så stor som alle de andre planeter i Solsystemet tilsammen. Jupiter er et af de klareste objekter, der kan ses med det blotte øje på nattehimlen, og har været kendt af oldtidens civilisationer siden før den nedskrevne historie. <br/>**Opsummér dette** <br/> Det, vi lærte, er, at Jupiter | er den femte planet fra Solen og den største i Solsystemet. Det er en gasgigant med en masse på en tusindedel af Solens, men to en halv gange så stor som alle de andre planeter tilsammen. Den kan nemt ses med det blotte øje og har været kendt siden oldtiden.                        |
| 2              | Jupiter er den femte planet fra Solen og den største i Solsystemet. Det er en gasgigant med en masse på en tusindedel af Solens, men to en halv gange så stor som alle de andre planeter i Solsystemet tilsammen. Jupiter er et af de klareste objekter, der kan ses med det blotte øje på nattehimlen, og har været kendt af oldtidens civilisationer siden før den nedskrevne historie. <br/>**Opsummér dette** <br/> De 3 vigtigste fakta, vi lærte:         | 1. Jupiter er den femte planet fra Solen og den største i Solsystemet. <br/> 2. Det er en gasgigant med en masse på en tusindedel af Solens...<br/> 3. Jupiter har kunnet ses med det blotte øje siden oldtiden ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Promptskabeloner

En promptskabelon er en _foruddefineret opskrift på en prompt_ der kan gemmes og genbruges efter behov for at skabe mere ensartede brugeroplevelser i stor skala. I sin enkleste form er det blot en samling prompteksempler som [dette eksempel fra OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) der indeholder både de interaktive promptkomponenter (bruger- og systembeskeder) og det API-drevne anmodningsformat – så det kan genbruges.

I en mere kompleks form, som i [dette eksempel fra LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) indeholder den _pladsholdere_ som kan erstattes med data fra forskellige kilder (brugerinput, systemkontekst, eksterne datakilder osv.) for at generere en prompt dynamisk. Det giver os mulighed for at oprette et bibliotek med genanvendelige prompter, der kan bruges til at skabe ensartede brugeroplevelser **programmatisk** i stor skala.

Endelig ligger skabelonernes reelle værdi i muligheden for at oprette og udgive _promptbiblioteker_ til vertikale applikationsområder – hvor promptskabelonen er _optimeret_ til at afspejle den applikationsspecifikke kontekst eller eksempler, der gør svarene mere relevante og præcise for den tilsigtede målgruppe. Lageret [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) er et godt eksempel på denne tilgang; det samler et bibliotek af prompter til uddannelsesområdet med fokus på centrale mål som lektionsplanlægning, udformning af læseplaner, vejledning af elever osv.

## Understøttende indhold

Hvis vi betragter konstruktion af prompter som bestående af en instruktion (opgave) og et mål (primært indhold), så er _sekundært indhold_ som yderligere kontekst, vi giver for at **påvirke outputtet på en eller anden måde**. Det kan være justeringsparametre, formateringsinstruktioner, emnetaksonomier osv., som kan hjælpe modellen med at _tilpasse_ sit svar, så det passer til brugerens ønskede mål eller forventninger.

For eksempel: Med et kursuskatalog med omfattende metadata (navn, beskrivelse, niveau, metadatamærker, underviser osv.) for alle de tilgængelige kurser i læseplanen:

- kan vi definere en instruktion om at "opsummere kursuskataloget for efteråret 2023"
- kan vi bruge det primære indhold til at give nogle eksempler på det ønskede output
- kan vi bruge det sekundære indhold til at identificere de 5 vigtigste interesseområder blandt "mærkerne".

Nu kan modellen give et resumé i det format, som eksemplerne viser – men hvis et resultat har flere mærker, kan den prioritere de 5 mærker, der er angivet i det sekundære indhold.

---

<!--
LESSON TEMPLATE:
Denne enhed bør omhandle et grundlæggende koncept #1.
Underbyg konceptet med eksempler og referencer.

KONCEPT #3:
Teknikker til prompt engineering.
Hvad er nogle grundlæggende teknikker til prompt engineering?
Illustrér det med nogle øvelser.
-->

## Bedste praksis for prompting

Nu hvor vi ved, hvordan prompts kan _konstrueres_, kan vi begynde at overveje, hvordan vi kan _designe_ dem, så de afspejler bedste praksis. Vi kan betragte det i to dele – at have den rette _indstilling_ og anvende de rette _teknikker_.

### Indstilling til prompt engineering

Prompt engineering er en proces med forsøg og fejl, så hav tre overordnede retningslinjer i tankerne:

1. **Det er vigtigt at forstå domænet.** Svarenes nøjagtighed og relevans afhænger af det _domæne_ som applikationen eller brugeren arbejder inden for. Brug din intuition og domæneekspertise til at **tilpasse teknikkerne** yderligere. Du kan for eksempel definere _domænespecifikke personligheder_ i dine systemprompts eller bruge _domænespecifikke skabeloner_ i dine brugerprompts. Tilføj supplerende indhold, der afspejler domænespecifikke kontekster, eller brug _domænespecifikke signaler og eksempler_ til at lede modellen mod velkendte brugsmønstre.

2. **Det er vigtigt at forstå modellen.** Vi ved, at modeller af natur er stokastiske. Men modelimplementeringer kan også variere med hensyn til det træningsdatasæt, de bruger (forhåndstrænet viden), de funktioner, de tilbyder (f.eks. via API eller SDK) og den type indhold, de er optimeret til (f.eks. kode kontra billeder kontra tekst). Forstå styrkerne og begrænsningerne ved den model, du bruger, og brug denne viden til at _prioritere opgaver_ eller opbygge _tilpassede skabeloner_ som er optimeret til modellens funktioner.

3. **Iteration og validering er vigtigt.** Modeller udvikler sig hurtigt, og det samme gør teknikkerne til prompt engineering. Som domæneekspert kan du have anden kontekst eller andre kriterier for _din_ specifikke applikation, som ikke nødvendigvis gælder for det bredere fællesskab. Brug værktøjer og teknikker til prompt engineering til at sætte promptkonstruktionen i gang, og gentag derefter processen, og validér resultaterne ved hjælp af din egen intuition og domæneekspertise. Notér dine indsigter, og opbyg en **vidensbase** (f.eks. promptbiblioteker) som andre kan bruge som et nyt udgangspunkt for hurtigere iterationer fremover.

## Bedste praksis

Lad os nu se på almindelige anbefalinger til bedste praksis fra [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) og [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) praktikere.

| Hvad                              | Hvorfor                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Evaluér de nyeste modeller.       | Nye modelgenerationer har sandsynligvis forbedrede funktioner og bedre kvalitet, men kan også medføre højere omkostninger. Evaluér effekten, og beslut derefter, om du vil skifte.                                                                                |
| Adskil instruktioner og kontekst   | Undersøg, om din model/udbyder definerer _afgrænsere_ for tydeligere at skelne mellem instruktioner samt primært og sekundært indhold. Det kan hjælpe modeller med at tildele tokens mere præcise vægte.                                                         |
| Vær specifik og tydelig             | Giv flere oplysninger om den ønskede kontekst, det ønskede resultat, længde, format, stil osv. Det vil forbedre både svarenes kvalitet og ensartethed. Gem opskrifter i genanvendelige skabeloner.                                                          |
| Vær beskrivende, og brug eksempler      | Modeller reagerer muligvis bedre på en tilgang, hvor man viser og fortæller. Start med en `zero-shot` tilgang, hvor du giver en instruktion (men ingen eksempler) og prøv derefter `few-shot` at forfine den ved at give nogle få eksempler på det ønskede output. Brug analogier. |
| Brug signaler til at sætte genereringen i gang | Led modellen mod et ønsket resultat ved at give den nogle indledende ord eller sætninger, som den kan bruge som udgangspunkt for svaret.                                                                                                               |
| Gentag det vigtige                       | Nogle gange kan det være nødvendigt at gentage dig selv over for modellen. Giv instruktioner både før og efter dit primære indhold, brug både en instruktion og et signal osv. Gentag processen, og validér resultaterne for at se, hvad der virker.                                                         |
| Rækkefølgen betyder noget                     | Den rækkefølge, du præsenterer oplysningerne for modellen i, kan påvirke outputtet, selv i eksemplerne i konteksten, på grund af recency bias. Prøv forskellige muligheder for at se, hvad der fungerer bedst.                                                               |
| Giv modellen en udvej           | Giv modellen et _alternativt_ svar, som den kan give, hvis den af en eller anden grund ikke kan løse opgaven. Det kan mindske risikoen for, at modeller genererer falske eller opdigtede svar.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Som med alle anbefalinger til bedste praksis skal du huske, at _resultaterne kan variere_ afhængigt af modellen, opgaven og domænet. Brug disse anbefalinger som udgangspunkt, og gentag processen for at finde ud af, hvad der fungerer bedst for dig. Revurdér løbende din proces for prompt engineering, efterhånden som nye modeller og værktøjer bliver tilgængelige, med fokus på processens skalerbarhed og svarenes kvalitet.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Opgave

Tillykke! Du er nået til slutningen af lektionen! Det er tid til at afprøve nogle af disse koncepter og teknikker med virkelige eksempler!

I opgaven skal vi bruge en Jupyter Notebook med øvelser, som du kan gennemføre interaktivt. Du kan også udvide Notebook-filen med dine egne Markdown- og kodeceller for selv at udforske idéer og teknikker.

### Kom i gang ved at forke repoet, og

- (Anbefalet) Start GitHub Codespaces
- (Alternativt) Klon repoet til din lokale enhed, og brug det sammen med Docker Desktop
- (Alternativt) Åbn Notebook-filen i det Notebook-runtime-miljø, du foretrækker.

### Konfigurér derefter dine miljøvariabler

- Kopiér `.env.copy` filen fra repoets rodmappe til `.env` og udfyld `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` og `AZURE_OPENAI_DEPLOYMENT` værdierne. Gå tilbage til afsnittet [Learning Sandbox](#learning-sandbox) for at se hvordan.

### Åbn derefter Jupyter Notebook

- Vælg runtime-kernen. Hvis du bruger mulighed 1 eller 2, skal du vælge **Python (GenAI-kurset)**, Python 3.14.11-kernen, som dev-containeren leverer.

Nu er du klar til at køre øvelserne. Bemærk, at der ikke findes _rigtige og forkerte_ svar her – du skal blot udforske mulighederne ved at prøve dig frem og opbygge en fornemmelse for, hvad der fungerer for en given model og et givent applikationsdomæne.

_Derfor er der ingen afsnit med kodeløsninger i denne lektion. I stedet indeholder Notebook-filen Markdown-celler med titlen "My Solution:", der viser et eksempel på et output til reference._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Videnstest

Hvilken af følgende prompts følger nogle rimelige anbefalinger til bedste praksis?

1. Vis mig et billede af en rød bil
2. Vis mig et billede af en rød Volvo af modellen XC90, parkeret ved en klippe med solen gående ned
3. Vis mig et billede af en rød Volvo af modellen XC90

A: 2, det er den bedste prompt, fordi den angiver detaljer om "hvad" og er specifik (ikke bare en hvilken som helst bil, men et bestemt mærke og en bestemt model) og den beskriver også de overordnede omgivelser. 3 er næstbedst, da den også indeholder mange beskrivelser.

## 🚀 Udfordring

Se, om du kan bruge teknikken med et "signal" i prompten: Fuldfør sætningen "Vis mig et billede af en rød bil af mærket Volvo og ". Hvad svarer modellen, og hvordan ville du forbedre prompten?

## Godt arbejde! Fortsæt din læring

Vil du lære mere om forskellige koncepter inden for prompt engineering? Gå til siden med [videre læring](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for at finde andre gode ressourcer om emnet.

Gå videre til lektion 5, hvor vi ser på [avancerede promptteknikker](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->