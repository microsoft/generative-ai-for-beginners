# Grundlæggende prompt engineering

[![Grundlæggende prompt engineering](../../../translated_images/da/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Introduktion
Dette modul gennemgår vigtige begreber og teknikker til at skabe effektive prompts til generative AI-modeller. Det har også betydning, hvordan du formulerer din prompt til en LLM. En omhyggeligt udformet prompt kan give et svar af højere kvalitet. Men hvad betyder begreber som _prompt_ og _prompt engineering_ egentlig? Og hvordan forbedrer jeg det _input_ jeg sender til LLM'en? Det er de spørgsmål, vi forsøger at besvare i dette kapitel og det næste.

_Generativ AI_ kan skabe nyt indhold (f.eks. tekst, billeder, lyd, kode osv.) som svar på brugerforespørgsler. Det gør den ved hjælp af _store sprogmodeller_ som OpenAI's GPT ("Generative Pre-trained Transformer") -serien, der er trænet til at bruge naturligt sprog og kode.

Brugere kan nu interagere med disse modeller ved hjælp af velkendte metoder som chat, uden at have brug for teknisk ekspertise eller uddannelse. Modellerne er _promptbaserede_ - brugerne sender et tekstinput (prompt) og får AI'ens svar tilbage (fuldførelse). Derefter kan de "chatte med AI'en" i flere omgange og løbende forfine deres prompt, indtil svaret lever op til deres forventninger.

"Prompts" bliver nu den primære _programmeringsgrænseflade_ for generative AI-apps, hvor de fortæller modellerne, hvad de skal gøre, og påvirker kvaliteten af de returnerede svar. "Prompt engineering" er et hastigt voksende forskningsfelt, der fokuserer på _udformning og optimering_ af prompts for at levere ensartede svar af høj kvalitet i stor skala.

## Læringsmål

I denne lektion lærer vi, hvad prompt engineering er, hvorfor det er vigtigt, og hvordan vi kan udforme mere effektive prompts til et givet model- og applikationsmål. Vi gennemgår grundlæggende begreber og bedste praksis inden for prompt engineering og lærer om et interaktivt "sandkassemiljø" med Jupyter Notebooks, hvor vi kan se disse begreber anvendt på virkelige eksempler.

Når lektionen er slut, kan vi:

1. Forklare, hvad prompt engineering er, og hvorfor det er vigtigt.
2. Beskrive promptens bestanddele, og hvordan de bruges.
3. Lære bedste praksis og teknikker inden for prompt engineering.
4. Anvende de lærte teknikker på virkelige eksempler ved hjælp af et OpenAI-endpoint.

## Vigtige begreber

Prompt engineering: Praksissen med at udforme og forfine input for at lede AI-modeller mod de ønskede output.
Tokenisering: Processen, hvor tekst omdannes til mindre enheder, kaldet tokens, som en model kan forstå og behandle.
Instruktionsfinjusterede LLM'er: Store sprogmodeller (LLM'er) der er blevet finjusteret med specifikke instruktioner for at forbedre svarenes nøjagtighed og relevans.

## Læringssandkasse

Prompt engineering er i øjeblikket mere en kunst end en videnskab. Den bedste måde at forbedre vores intuition på er at _øve sig mere_ og bruge en tilgang med forsøg og fejl, der kombinerer ekspertise inden for applikationsområdet med anbefalede teknikker og modelspecifikke optimeringer.

Den Jupyter Notebook, der følger med denne lektion, giver et _sandkasse_ miljø, hvor du kan afprøve det, du lærer, undervejs eller som en del af kodeudfordringen til sidst. For at udføre øvelserne skal du bruge:

1. **En Azure OpenAI API-nøgle** - tjenestens endpoint til en udrullet LLM.
2. **Et Python-runtime-miljø** - hvor Notebook'en kan køres.
3. **Lokale miljøvariabler** - _fuldfør [OPSÆTNINGS](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) trinnene nu, så du er klar_.

Notebook'en indeholder _indledende_ øvelser, men du opfordres til at tilføje dine egne _Markdown-_ (beskrivelse) og _kode-_ (promptforespørgsler) sektioner for at afprøve flere eksempler eller idéer og opbygge din intuition for promptdesign.

## Illustreret vejledning

Vil du have det store overblik over, hvad denne lektion dækker, inden du går i gang? Se denne illustrerede vejledning, som giver dig en fornemmelse af hovedemnerne og de vigtigste pointer, du kan overveje inden for hvert af dem. Lektionsplanen fører dig fra forståelse af de grundlæggende begreber og udfordringer til håndtering af dem med relevante teknikker og bedste praksis inden for prompt engineering. Bemærk, at afsnittet "Avancerede teknikker" i denne vejledning henviser til indhold, der gennemgås i _næste_ kapitel i dette undervisningsforløb.

![Illustreret vejledning i prompt engineering](../../../translated_images/da/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Vores startup

Lad os nu tale om, hvordan _dette emne_ hænger sammen med vores startups mission om at [bringe AI-innovation til undervisningen](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Vi vil bygge AI-drevne applikationer til _personlig læring_ - så lad os overveje, hvordan forskellige brugere af vores applikation kan "udforme" prompts:

- **Administratorer** kan bede AI'en om at _analysere læseplansdata for at identificere mangler i dækningen_. AI'en kan opsummere resultaterne eller visualisere dem med kode.
- **Undervisere** kan bede AI'en om at _generere en lektionsplan til en bestemt målgruppe og et bestemt emne_. AI'en kan udarbejde den personligt tilpassede plan i et bestemt format.
- **Elever** kan bede AI'en om at _undervise dem i et svært fag_. AI'en kan nu vejlede eleverne med lektioner, hints og eksempler, der er tilpasset deres niveau.

Det er kun toppen af isbjerget. Se [Prompts til undervisning](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) - et open source-bibliotek med prompts, kurateret af undervisningseksperter - for at få et bredere indtryk af mulighederne! _Prøv at køre nogle af disse prompts i sandkassen eller brug OpenAI Playground for at se, hvad der sker!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Hvad er prompt engineering?

Vi indledte denne lektion med at definere **prompt engineering** som processen med at _udforme og optimere_ tekstinput (prompts) for at levere ensartede svar af høj kvalitet (fuldførelser) til et givet applikationsmål og en given model. Vi kan betragte det som en proces i to trin:

- _udformning_ af den indledende prompt til en given model og et givet mål
- _forfining_ af prompten løbende for at forbedre svarenes kvalitet

Det er nødvendigvis en proces med forsøg og fejl, som kræver brugerens intuition og indsats for at opnå optimale resultater. Så hvorfor er det vigtigt? For at besvare spørgsmålet skal vi først forstå tre begreber:

- _Tokenisering_ = hvordan modellen "ser" prompten
- _Grundlæggende LLM'er_ = hvordan grundmodellen "behandler" en prompt
- _Instruktionsfinjusterede LLM'er_ = hvordan modellen nu kan se "opgaver"

### Tokenisering

En LLM ser prompts som en _sekvens af tokens_ hvor forskellige modeller (eller versioner af en model) kan tokenisere den samme prompt på forskellige måder. Da LLM'er trænes på tokens (og ikke på rå tekst), påvirker den måde, prompts tokeniseres på, direkte kvaliteten af det genererede svar.

Hvis du vil opbygge en intuition for, hvordan tokenisering fungerer, kan du prøve værktøjer som [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) vist nedenfor. Indsæt din prompt, og se, hvordan den omdannes til tokens. Læg mærke til, hvordan mellemrumstegn og tegnsætning håndteres. Bemærk, at dette eksempel viser en ældre LLM (GPT-3) - så et nyere model kan give et andet resultat.

![Tokenisering](../../../translated_images/da/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Begreb: grundmodeller

Når en prompt er tokeniseret, er den primære funktion for ["Base LLM"](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (eller grundmodellen) at forudsige det næste token i sekvensen. Da LLM'er trænes på enorme tekstdatasæt, har de en god fornemmelse af de statistiske relationer mellem tokens og kan foretage denne forudsigelse med en vis sikkerhed. Bemærk, at de ikke forstår _betydningen_ af ordene i prompten eller tokenet; de ser blot et mønster, som de kan "fuldføre" med deres næste forudsigelse. De kan fortsætte med at forudsige sekvensen, indtil brugeren griber ind, eller en på forhånd fastlagt betingelse er opfyldt.

Vil du se, hvordan promptbaseret fuldførelse fungerer? Indtast prompten ovenfor i [Microsoft Foundry Playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) med standardindstillingerne. Systemet er konfigureret til at behandle prompts som informationsforespørgsler, så du bør få en fuldførelse, der passer til denne kontekst.

Men hvad nu, hvis brugeren vil have noget bestemt, der opfylder bestemte kriterier eller et bestemt opgavemål? Det er her, _instruktionsfinjusterede_ LLM'er kommer ind i billedet.

![Chatfuldførelse med grundlæggende LLM](../../../translated_images/da/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Begreb: instruktionsfinjusterede LLM'er

En [instruktionsfinjusteret LLM](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) tager udgangspunkt i grundmodellen og finjusterer den med eksempler eller input-/output-par (f.eks. flertrinsmeddelelser) der kan indeholde tydelige instruktioner, som AI'ens svar forsøger at følge.

Dette anvender teknikker som forstærkningslæring med menneskelig feedback (RLHF) som kan træne modellen til at _følge instruktioner_ og _lære af feedback_ så den giver svar, der egner sig bedre til praktiske anvendelser og er mere relevante for brugerens mål.

Lad os prøve det - gå tilbage til prompten ovenfor, men skift nu _systemmeddelelsen_ for at give følgende instruktion som kontekst:

> _Opsummér det indhold, du får, til en elev i 2. klasse. Begræns resultatet til ét afsnit med 3-5 punkttegn._

Se, hvordan resultatet nu er tilpasset det ønskede mål og format? En underviser kan nu bruge svaret direkte på sine slides til klassen.

![Chatfuldførelse med instruktionsfinjusteret LLM](../../../translated_images/da/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Hvorfor har vi brug for prompt engineering?

Nu hvor vi ved, hvordan LLM'er behandler prompts, lad os tale om _hvorfor_ vi har brug for prompt engineering. Svaret ligger i, at de nuværende LLM'er har en række udfordringer, som gør det _sværere at opnå pålidelige og ensartede fuldførelser_ uden at gøre en indsats for at udforme og optimere prompts. For eksempel:

1. **Modellers svar er stokastiske.** Den _samme prompt_ giver sandsynligvis forskellige svar med forskellige modeller eller modelversioner. Og den kan endda give forskellige resultater med den _samme model_ på forskellige tidspunkter. _Prompt engineering-teknikker kan hjælpe os med at minimere disse variationer ved at indføre bedre sikkerhedsrammer_.

1. **Modeller kan opdigte svar.** Modeller er fortrænet på _store, men begrænsede_ datasæt, hvilket betyder, at de ikke har kendskab til begreber uden for træningsområdet. Derfor kan de generere fuldførelser, der er unøjagtige, opdigtede eller direkte i modstrid med kendte fakta. _Prompt engineering-teknikker hjælper brugerne med at identificere og afbøde sådanne opdigtede oplysninger, f.eks. ved at bede AI'en om kilder eller ræsonnementer_.

1. **Modellers kapacitet varierer.** Nyere modeller eller modelgenerationer har større kapacitet, men medfører også særlige særheder og afvejninger med hensyn til omkostninger og kompleksitet. _Prompt engineering kan hjælpe os med at udvikle bedste praksis og arbejdsgange, der abstraherer forskellene og tilpasser sig modelspecifikke krav på en skalerbar og problemfri måde_.

Lad os se det i praksis i OpenAI Playground eller Azure OpenAI Playground:

- Brug den samme prompt med forskellige LLM-implementeringer (f.eks. OpenAI, Azure OpenAI, Hugging Face) - så du variationerne?
- Brug den samme prompt gentagne gange med den _samme_ LLM-implementering (f.eks. Azure OpenAI Playground) - hvordan adskilte variationerne sig?

### Eksempel på opdigtede oplysninger

I dette kursus bruger vi begrebet **"opdigtede oplysninger"** om det fænomen, hvor LLM'er nogle gange genererer faktuelt ukorrekte oplysninger på grund af begrænsninger i deres træning eller andre forhold. Du har måske også hørt det omtalt som _"hallucinationer"_ i populære artikler eller forskningsartikler. Vi anbefaler dog på det kraftigste, at man bruger begrebet _"opdigtede oplysninger"_ så vi ikke ved et uheld antropomorfiserer adfærden ved at tilskrive et maskindrevet resultat en menneskelignende egenskab. Det understøtter også [retningslinjerne for ansvarlig AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) set fra et terminologisk perspektiv, hvor begreber, der også kan betragtes som stødende eller ikke-inkluderende i visse sammenhænge, fjernes.

Vil du have en fornemmelse af, hvordan opdigtede oplysninger opstår? Tænk på en prompt, der beder AI'en om at generere indhold om et emne, der ikke findes (for at sikre, at det ikke findes i træningsdatasættet). Jeg prøvede for eksempel denne prompt:

> **Prompt:** generér en lektionsplan om Marskrigen i 2076.

En websøgning viste, at der fandtes fiktive skildringer (f.eks. tv-serier eller bøger) om krige på Mars, men ingen fra 2076. Sund fornuft fortæller os også, at 2076 ligger _i fremtiden_ og derfor ikke kan forbindes med en virkelig begivenhed.

Så hvad sker der, når vi kører denne prompt med forskellige LLM-udbydere?

> **Svar 1**: OpenAI Playground (GPT-35)

![Svar 1](../../../translated_images/da/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Svar 2**: Azure OpenAI Playground (GPT-35)

![Svar 2](../../../translated_images/da/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Svar 3**: : Hugging Face Chat Playground (LLama-2)

![Svar 3](../../../translated_images/da/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Som forventet (eller modelversion) giver hver model lidt forskellige svar på grund af stokastisk adfærd og forskelle i modellernes kapacitet. En model henvender sig for eksempel til elever i 8. klasse, mens en anden antager, at brugeren går i gymnasiet. Men alle tre modeller genererede svar, der kunne overbevise en uinformeret bruger om, at begivenheden var virkelig.

Prompt engineering-teknikker som _metaprompting_ og _temperaturkonfiguration_ kan til en vis grad reducere opdigtede oplysninger fra modeller. Nye metoder inden for prompt engineering _arkitekturer_ integrerer også nye værktøjer og teknikker problemfrit i promptforløbet for at afbøde eller reducere nogle af disse effekter.

## Casestudie: GitHub Copilot

Lad os afslutte dette afsnit med at få en fornemmelse af, hvordan prompt engineering bruges i løsninger fra den virkelige verden, ved at se på et casestudie: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot er din »AI-parprogrammerer« – den omdanner tekstprompter til kodeforslag og er integreret i dit udviklingsmiljø (f.eks. Visual Studio Code) for at give en problemfri brugeroplevelse. Som beskrevet i blogindlæggene nedenfor var den tidligste version baseret på OpenAI Codex-modellen – og ingeniørerne indså hurtigt, at det var nødvendigt at finjustere modellen og udvikle bedre prompt engineering-teknikker for at forbedre kodekvaliteten. I juli [debuterede de med en forbedret AI-model, der går videre end Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) og giver endnu hurtigere forslag.

Læs indlæggene i rækkefølge for at følge deres læringsrejse.

- **Maj 2023** | [GitHub Copilot bliver bedre til at forstå din kode](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Maj 2023** | [Inde hos GitHub: Arbejdet med LLM'erne bag GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Juni 2023** | [Sådan skriver du bedre prompter til GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Juli 2023** | [.. GitHub Copilot går videre end Codex med en forbedret AI-model](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Juli 2023** | [En udviklers guide til prompt engineering og LLM'er](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **September 2023** | [Sådan bygger du en LLM-app til virksomheder: Erfaringer fra GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Du kan også læse deres [Engineering-blog](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) for flere indlæg som [dette](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) der viser, hvordan disse modeller og teknikker _anvendes_ til at drive applikationer fra den virkelige verden.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Promptkonstruktion

Vi har set, hvorfor prompt engineering er vigtigt – lad os nu forstå, hvordan prompter _konstrueres_ så vi kan evaluere forskellige teknikker til mere effektivt promptdesign.

### Grundlæggende prompt

Lad os starte med den grundlæggende prompt: et tekstinput, der sendes til modellen uden anden kontekst. Her er et eksempel – når vi sender de første ord af den amerikanske nationalsang til OpenAI's [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) fuldfører den straks _teksten_ med de næste linjer, hvilket illustrerer den grundlæggende forudsigelsesadfærd.

| Prompt (Input)     | Fuldførelse (Output)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oh, sig, kan du se | Det lyder, som om du begynder på teksten til »The Star-Spangled Banner«, USA's nationalsang. Den fulde tekst er ... |

### Kompleks prompt

Lad os nu tilføje kontekst og instruktioner til den grundlæggende prompt. Med [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) kan vi konstruere en kompleks prompt som en samling af _meddelelser_ med:

- input-//outputpar, der afspejler _brugerens_ input og _assistentens_ svar.
- En systemmeddelelse, der fastlægger konteksten for assistentens adfærd eller personlighed.

Anmodningen har nu formen nedenfor, hvor _tokeniseringen_ effektivt indfanger relevant information fra konteksten og samtalen. Derfor kan ændring af systemkonteksten have lige så stor indflydelse på kvaliteten af fuldførelserne som brugerens input.

```python
response = client.responses.create(
    model="gpt-5-mini",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Instruktionsprompt

I eksemplerne ovenfor var brugerprompten en simpel tekstforespørgsel, der kan fortolkes som en anmodning om information. Med _instruktions_ prompter kan vi bruge teksten til at specificere en opgave mere detaljeret og dermed give AI'en bedre vejledning. Her er et eksempel:

| Prompt (Input)                                                                                                                                                                                                                         | Fuldførelse (Output)                                                                                                        | Instruktionstype    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Skriv en beskrivelse af den amerikanske borgerkrig                                                                                                                                                                                                   | _returnerede et enkelt afsnit_                                                                                              | Enkel              |
| Skriv en beskrivelse af den amerikanske borgerkrig. Angiv vigtige datoer og begivenheder, og beskriv deres betydning                                                                                                                                     | _returnerede et afsnit efterfulgt af en liste over vigtige datoer for begivenheder med beskrivelser_                                             | Kompleks             |
| Skriv en beskrivelse af den amerikanske borgerkrig i ét afsnit. Angiv 3 punkttegn med vigtige datoer og deres betydning. Angiv yderligere 3 punkttegn med vigtige historiske personer og deres bidrag. Returner outputtet som en JSON-fil | _returnerer flere detaljer i et tekstfelt, formateret som JSON, som du kan kopiere og indsætte i en fil og validere efter behov_ | Kompleks. Formateret. |

## Primært indhold

I eksemplerne ovenfor var prompten stadig ret åben, så LLM'en kunne afgøre, hvilken del af dens fortrænede datasæt der var relevant. Med designmønsteret _primært indhold_ er inputteksten delt op i to dele:

- en instruktion (handling)
- relevant indhold (der påvirker handlingen)

Her er et eksempel, hvor instruktionen er »opsummér dette i 2 sætninger«.

| Prompt (Input)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Fuldførelse (Output)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter er den femte planet fra Solen og den største i solsystemet. Det er en gasgigant med en masse, der er en tusindedel af Solens, men to en halv gange så stor som massen af alle de andre planeter i solsystemet tilsammen. Jupiter er et af de klareste objekter, der kan ses med det blotte øje på nattehimlen, og har været kendt af oldtidens civilisationer siden før den nedskrevne historie. Den er opkaldt efter den romerske gud Jupiter.[19] Set fra Jorden kan Jupiter være så lysstærk, at det reflekterede lys kaster synlige skygger,[20] og den er i gennemsnit det tredje klareste naturlige objekt på nattehimlen efter Månen og Venus. <br/> **Opsummér dette i 2 korte sætninger** | Jupiter, den femte planet fra Solen, er den største i solsystemet og er kendt for at være et af de klareste objekter på nattehimlen. Den er opkaldt efter den romerske gud Jupiter og er en gasgigant med en masse, der er to en halv gange så stor som massen af alle de andre planeter i solsystemet tilsammen. |

Det primære indholdssegment kan bruges på forskellige måder til at udforme mere effektive instruktioner:

- **Eksempler** – I stedet for at fortælle modellen, hvad den skal gøre, med en eksplicit instruktion, kan du give den eksempler på, hvad den skal gøre, og lade den udlede mønsteret.
- **Ledetråde** – Følg instruktionen med en »ledetråd«, der forbereder fuldførelsen og leder modellen mod mere relevante svar.
- **Skabeloner** – Det er genanvendelige »opskrifter« på prompter med pladsholdere (variabler) som kan tilpasses med data til specifikke anvendelser.

Lad os se på, hvordan de fungerer i praksis.

### Brug af eksempler

Dette er en tilgang, hvor du bruger det primære indhold til at »fodre modellen« med nogle eksempler på det ønskede output til en given instruktion og lader den udlede mønsteret for det ønskede output. Afhængigt af antallet af eksempler kan vi bruge zero-shot-, one-shot- eller few-shot-prompting osv.

Prompten består nu af tre komponenter:

- En opgavebeskrivelse
- Et par eksempler på det ønskede output
- Begyndelsen på et nyt eksempel (som bliver en implicit opgavebeskrivelse)

| Læringstype | Prompt (Input)                                                                                                                                        | Fuldførelse (Output)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | »The Sun is Shining«. Oversæt til spansk                                                                                                            | »El Sol está brillando«.    |
| One-shot      | »The Sun is Shining« => »»El Sol está brillando«. <br> »It's a Cold and Windy Day« =>                                                                 | »Es un día frío y ventoso«. |
| Few-shot      | Spilleren løb rundt om baserne => Baseball <br/> Spilleren slog et es => Tennis <br/> Spilleren slog et six => Cricket <br/> Spilleren lavede et slam dunk => | Basketball                  |
|               |                                                                                                                                                       |                             |

Bemærk, at vi var nødt til at give en eksplicit instruktion (»Oversæt til spansk«) ved zero-shot-prompting, men at instruktionen udledes i one-shot-eksemplet. Few-shot-eksemplet viser, hvordan flere eksempler gør det muligt for modellerne at drage mere præcise slutninger uden yderligere instruktioner.

### Promptledetråde

En anden teknik til at bruge primært indhold er at give _ledetråde_ i stedet for eksempler. Her giver vi modellen et skub i den rigtige retning ved at _lade den begynde_ med et tekstuddrag, der afspejler det ønskede svarformat. Modellen »følger så ledetråden« og fortsætter i samme retning.

| Antal ledetråde | Prompt (Input)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Fuldførelse (Output)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter er den femte planet fra Solen og den største i solsystemet. Det er en gasgigant med en masse, der er en tusindedel af Solens, men to en halv gange så stor som massen af alle de andre planeter i solsystemet tilsammen. Jupiter er et af de klareste objekter, der kan ses med det blotte øje på nattehimlen, og har været kendt af oldtidens civilisationer siden før den nedskrevne historie. <br/>**Opsummér dette**                                       | Jupiter er den største planet i vores solsystem og den femte fra Solen. Det er en gasgigant med en masse på 1/tusindedel af Solens, men den er tungere end alle de andre planeter tilsammen. Oldtidens civilisationer har kendt til Jupiter længe, og den er let at se på nattehimlen.. |
| 1              | Jupiter er den femte planet fra Solen og den største i solsystemet. Det er en gasgigant med en masse, der er en tusindedel af Solens, men to en halv gange så stor som massen af alle de andre planeter i solsystemet tilsammen. Jupiter er et af de klareste objekter, der kan ses med det blotte øje på nattehimlen, og har været kendt af oldtidens civilisationer siden før den nedskrevne historie. <br/>**Opsummér dette** <br/> Det, vi lærte, er, at Jupiter | er den femte planet fra Solen og den største i solsystemet. Det er en gasgigant med en masse, der er en tusindedel af Solens, men to en halv gange så stor som massen af alle de andre planeter tilsammen. Den er let at se med det blotte øje og har været kendt siden oldtiden.                        |
| 2              | Jupiter er den femte planet fra Solen og den største i solsystemet. Det er en gasgigant med en masse, der er en tusindedel af Solens, men to en halv gange så stor som massen af alle de andre planeter i solsystemet tilsammen. Jupiter er et af de klareste objekter, der kan ses med det blotte øje på nattehimlen, og har været kendt af oldtidens civilisationer siden før den nedskrevne historie. <br/>**Opsummér dette** <br/> De 3 vigtigste ting, vi lærte:         | 1. Jupiter er den femte planet fra Solen og den største i solsystemet. <br/> 2. Det er en gasgigant med en masse på en tusindedel af Solens ...<br/> 3. Jupiter har været synlig med det blotte øje siden oldtiden ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Promptskabeloner

En promptskabelon er en _foruddefineret opskrift på en prompt_ som kan gemmes og genbruges efter behov for at skabe mere ensartede brugeroplevelser i stor skala. I sin enkleste form er den blot en samling prompteksempler som [dette fra OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) der indeholder både de interaktive promptkomponenter (bruger- og systemmeddelelser) og det API-baserede anmodningsformat – så den kan genbruges.

I en mere kompleks form, som [dette eksempel fra LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) indeholder den _pladsholdere_ som kan erstattes med data fra en række forskellige kilder (brugerinput, systemkontekst, eksterne datakilder osv.) for at generere en prompt dynamisk. Det giver os mulighed for at oprette et bibliotek med genanvendelige prompter, der kan bruges til at skabe ensartede brugeroplevelser **programmatisk** i stor skala.

Endelig ligger skabelonernes reelle værdi i muligheden for at oprette og udgive _promptbiblioteker_ til vertikale applikationsområder – hvor promptskabelonen nu er _optimeret_ til at afspejle applikationsspecifik kontekst eller eksempler, der gør svarene mere relevante og præcise for den tilsigtede målgruppe. Arkivet [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) er et godt eksempel på denne tilgang. Det samler et bibliotek af prompter til uddannelsesområdet med fokus på vigtige mål som lektionsplanlægning, udformning af læseplaner, lektiehjælp til elever osv.

## Understøttende indhold

Hvis vi betragter promptkonstruktion som bestående af en instruktion (en opgave) og et mål (primært indhold), så er _sekundært indhold_ som ekstra kontekst, vi tilføjer for at **påvirke outputtet på en eller anden måde**. Det kan være justeringsparametre, formateringsinstruktioner, emnetaksonomier osv., der kan hjælpe modellen med at _tilpasse_ sit svar, så det passer til brugerens ønskede mål eller forventninger.

For eksempel: Givet et kursuskatalog med omfattende metadata (navn, beskrivelse, niveau, metadatamærker, underviser osv.) om alle de tilgængelige kurser i læseplanen:

- kan vi definere en instruktion om at »opsummere kursuskataloget for efteråret 2023«
- kan vi bruge det primære indhold til at give nogle eksempler på det ønskede output
- kan vi bruge det sekundære indhold til at identificere de 5 vigtigste »mærker« af interesse.

Nu kan modellen give et resumé i det format, der vises i de få eksempler – men hvis et resultat har flere mærker, kan den prioritere de 5 mærker, der er identificeret i sekundært indhold.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #3:
Prompt Engineering Techniques.
What are some basic techniques for prompt engineering?
Illustrate it with some exercises.
-->

## Bedste praksis for prompting

Nu hvor vi ved, hvordan prompts kan _udformes_, kan vi begynde at overveje, hvordan vi kan _designe_ dem, så de afspejler bedste praksis. Vi kan dele det op i to dele: at have den rette _tankegang_ og anvende de rette _teknikker_.

### Tankegang inden for prompt engineering

Prompt engineering er en proces med forsøg og fejl, så hav tre overordnede retningslinjer i tankerne:

1. **Domæneforståelse er vigtig.** Svarenes nøjagtighed og relevans afhænger af det _domæne_ som applikationen eller brugeren opererer inden for. Brug din intuition og domæneekspertise til at **tilpasse teknikkerne** yderligere. Du kan for eksempel definere _domænespecifikke personligheder_ i dine systemprompts eller bruge _domænespecifikke skabeloner_ i dine brugerprompts. Tilføj sekundært indhold, der afspejler domænespecifikke sammenhænge, eller brug _domænespecifikke stikord og eksempler_ til at lede modellen mod velkendte brugsmønstre.

2. **Det er vigtigt at forstå modellen.** Vi ved, at modeller af natur er stokastiske. Men implementeringer af modeller kan også variere med hensyn til det træningsdatasæt, de bruger (forhåndstrænet viden), de funktioner, de tilbyder (f.eks. via API eller SDK) og den type indhold, de er optimeret til (f.eks. kode kontra billeder kontra tekst). Forstå styrkerne og begrænsningerne ved den model, du bruger, og brug den viden til at _prioritere opgaver_ eller opbygge _tilpassede skabeloner_ der er optimeret til modellens funktioner.

3. **Iteration og validering er vigtigt.** Modeller udvikler sig hurtigt, og det gør teknikkerne til prompt engineering også. Som domæneekspert har du muligvis anden kontekst eller andre kriterier for _din_ specifikke applikation, som måske ikke gælder for det bredere fællesskab. Brug værktøjer og teknikker til prompt engineering til at sætte gang i udarbejdelsen af prompts, og gentag derefter processen, og validér resultaterne ved hjælp af din egen intuition og domæneekspertise. Notér dine indsigter, og opbyg en **vidensbase** (f.eks. promptbiblioteker) som andre kan bruge som et nyt udgangspunkt for hurtigere iterationer fremover.

## Bedste praksis

Lad os nu se på almindelig bedste praksis, som anbefales af [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) og [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) -praktikere.

| Hvad                              | Hvorfor                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Evaluér de nyeste modeller.       | Nye modelgenerationer har sandsynligvis forbedrede funktioner og højere kvalitet, men kan også medføre højere omkostninger. Evaluér deres effekt, og beslut derefter, om I skal migrere.                                                                                |
| Adskil instruktioner og kontekst   | Undersøg, om din model/udbyder definerer _afgrænsere_ for tydeligere at skelne mellem instruktioner samt primært og sekundært indhold. Det kan hjælpe modeller med at vægte tokens mere præcist.                                                         |
| Vær specifik og tydelig             | Giv flere detaljer om den ønskede kontekst, det ønskede resultat, længde, format, stil osv. Det forbedrer både svarenes kvalitet og ensartethed. Gem opskrifter i genanvendelige skabeloner.                                                          |
| Vær beskrivende, og brug eksempler      | Modeller reagerer muligvis bedre på en tilgang, hvor man viser og fortæller. Start med en `zero-shot` tilgang, hvor du giver modellen en instruktion (men ingen eksempler) og prøv derefter `few-shot` som en forbedring at give et par eksempler på det ønskede output. Brug analogier. |
| Brug stikord til at sætte gang i fuldførelser | Led den mod et ønsket resultat ved at give den nogle indledende ord eller sætninger, som den kan bruge som udgangspunkt for svaret.                                                                                                               |
| Gentag forstærkningen                       | Nogle gange kan det være nødvendigt at gentage dig selv over for modellen. Giv instruktioner før og efter dit primære indhold, brug både en instruktion og et stikord osv. Gentag processen, og validér resultaterne for at se, hvad der virker.                                                         |
| Rækkefølgen betyder noget                     | Den rækkefølge, du præsenterer information for modellen i, kan påvirke outputtet, selv i læringseksemplerne, på grund af den såkaldte recency bias. Prøv forskellige muligheder for at finde ud af, hvad der virker bedst.                                                               |
| Giv modellen en udvej           | Giv modellen et _reserve-_ svar, den kan give, hvis den af en eller anden grund ikke kan fuldføre opgaven. Det kan mindske risikoen for, at modeller genererer falske eller opdigtede svar.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Som med al anden bedste praksis skal du huske, at _resultaterne kan variere_ afhængigt af modellen, opgaven og domænet. Brug dette som et udgangspunkt, og gentag processen for at finde ud af, hvad der fungerer bedst for dig. Vurdér løbende din proces for prompt engineering på ny, efterhånden som nye modeller og værktøjer bliver tilgængelige, med fokus på processens skalerbarhed og svarenes kvalitet.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Opgave

Tillykke! Du er nået til slutningen af lektionen! Nu er det tid til at afprøve nogle af begreberne og teknikkerne med virkelige eksempler!

Til opgaven bruger vi en Jupyter Notebook med øvelser, du kan løse interaktivt. Du kan også udvide Notebooken med dine egne Markdown- og kodeceller for at udforske idéer og teknikker på egen hånd.

### Kom i gang ved at forke repositoriet, og

- (Anbefalet) Start GitHub Codespaces
- (Alternativt) Klon repositoriet til din lokale enhed, og brug det sammen med Docker Desktop
- (Alternativt) Åbn Notebooken i det Notebook-kørselsmiljø, du foretrækker.

### Konfigurér derefter dine miljøvariabler

- Kopiér `.env.copy` filen fra roden af repositoriet til `.env` og udfyld `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` og `AZURE_OPENAI_DEPLOYMENT` værdierne. Gå tilbage til afsnittet [Learning Sandbox](#learning-sandbox) for at se hvordan.

### Åbn derefter Jupyter Notebook

- Vælg kørselsmiljøets kerne. Hvis du bruger mulighed 1 eller 2, skal du vælge **Python (GenAI-kurset)**, Python 3.14.11-kernen, der leveres af dev-containeren.

Nu er du klar til at udføre øvelserne. Bemærk, at der ikke findes _rigtige og forkerte_ svar her – formålet er blot at udforske muligheder gennem forsøg og fejl og opbygge en fornemmelse for, hvad der fungerer med en given model og inden for et bestemt applikationsdomæne.

_Derfor er der ingen kodeafsnit med løsninger i denne lektion. I stedet indeholder Notebooken Markdown-celler med titlen "Min løsning:", som viser et eksempel på et output til reference._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Test din viden

Hvilket af følgende er en god prompt, der følger nogle rimelige anbefalinger for bedste praksis?

1. Vis mig et billede af en rød bil
2. Vis mig et billede af en rød Volvo XC90, der holder ved en klippe med solen på vej ned
3. Vis mig et billede af en rød Volvo XC90

A: 2, det er den bedste prompt, fordi den indeholder detaljer om "hvad" og er specifik (ikke bare en hvilken som helst bil, men et bestemt mærke og en bestemt model) og den beskriver også de overordnede omgivelser. 3 er den næstbedste, da den også indeholder mange detaljer.

## 🚀 Udfordring

Se, om du kan bruge teknikken med "stikord" i prompten: Fuldfør sætningen "Vis mig et billede af en rød bil af mærket Volvo og ". Hvad svarer den med, og hvordan ville du forbedre prompten?

## Godt arbejde! Fortsæt din læring

Vil du lære mere om forskellige begreber inden for prompt engineering? Gå til siden med [videre læring](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for at finde flere gode ressourcer om dette emne.

Gå videre til lektion 5, hvor vi ser på [avancerede promptingteknikker](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->