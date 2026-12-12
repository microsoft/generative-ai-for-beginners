# Grunderna i prompt engineering

[![Grunderna i prompt engineering](../../../translated_images/sv/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Introduktion
Den här modulen tar upp viktiga begrepp och tekniker för att skapa effektiva prompter för generativa AI-modeller. Det spelar också roll hur du skriver prompten till en LLM. En noggrant utformad prompt kan ge ett svar av högre kvalitet. Men vad betyder egentligen begrepp som _prompt_ och _prompt engineering_ förbättrar jag promptens _indata_ som jag skickar till LLM:en? Det är frågorna vi ska försöka besvara i det här kapitlet och nästa.

_Generativ AI_ kan skapa nytt innehåll (t.ex. text, bilder, ljud, kod osv.) som svar på användarförfrågningar. Den gör det med hjälp av _stora språkmodeller_ som OpenAI:s GPT (”Generative Pre-trained Transformer”) -serien, som tränats för att använda naturligt språk och kod.

Användare kan nu interagera med dessa modeller med hjälp av välbekanta metoder som chatt, utan att behöva teknisk expertis eller utbildning. Modellerna är _promptbaserade_ – användare skickar en textinmatning (prompt) och får tillbaka AI:ns svar (komplettering). Därefter kan de ”chatta med AI:n” i flera turer och stegvis förfina prompten tills svaret motsvarar deras förväntningar.

”Prompter” blir nu det primära _programmeringsgränssnittet_ för generativa AI-appar; de talar om för modellerna vad de ska göra och påverkar kvaliteten på svaren. ”Prompt engineering” är ett snabbt växande forskningsområde med fokus på _utformning och optimering_ av prompter för att leverera konsekventa svar av hög kvalitet i stor skala.

## Lärandemål

I den här lektionen lär vi oss vad prompt engineering är, varför det är viktigt och hur vi kan skapa effektivare prompter för en viss modell och ett visst applikationsmål. Vi går igenom grundläggande begrepp och bästa praxis inom prompt engineering och får lära oss om en interaktiv ”sandlådemiljö” i Jupyter Notebooks, där vi kan se hur dessa begrepp används i verkliga exempel.

När lektionen är slut kommer vi att kunna:

1. Förklara vad prompt engineering är och varför det är viktigt.
2. Beskriva promptens delar och hur de används.
3. Lära oss bästa praxis och tekniker för prompt engineering.
4. Tillämpa inlärda tekniker på verkliga exempel med en OpenAI-slutpunkt.

## Viktiga termer

Prompt engineering: arbetet med att utforma och förfina indata för att styra AI-modeller mot önskade resultat.
Tokenisering: processen att omvandla text till mindre enheter, så kallade token, som en modell kan förstå och bearbeta.
Instruktionsanpassade LLM:er: stora språkmodeller (LLM:er) som finjusterats med särskilda instruktioner för att förbättra svarens precision och relevans.

## Övningsmiljö

Prompt engineering är för närvarande mer en konst än en vetenskap. Det bästa sättet att utveckla vår intuition för det är att _öva mer_ och använda en metod med försök och misstag som kombinerar expertis inom applikationsområdet med rekommenderade tekniker och modellspecifika optimeringar.

Jupyter Notebook-filen som hör till den här lektionen innehåller en _sandlåde_ miljö där du kan prova det du lär dig, allt eftersom eller som en del av kodutmaningen i slutet. För att köra övningarna behöver du:

1. **En Azure OpenAI API-nyckel** – tjänstens slutpunkt för en distribuerad LLM.
2. **En Python-körmiljö** – där Notebook-filen kan köras.
3. **Lokala miljövariabler** - _slutför [INSTALLATIONS](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) stegen nu för att komma igång_.

Notebook-filen innehåller _start_ övningar, men du uppmuntras att lägga till egna _Markdown-_ (beskrivningar) och _kod-_ (promptförfrågnings) avsnitt för att prova fler exempel eller idéer och utveckla din intuition för promptutformning.

## Illustrerad guide

Vill du få en helhetsbild av innehållet i lektionen innan du sätter igång? Ta en titt på den här illustrerade guiden, som ger dig en överblick över huvudämnena och de viktigaste lärdomarna att fundera över i varje avsnitt. Lektionens färdplan tar dig från förståelse av grundläggande begrepp och utmaningar till hur de kan hanteras med relevanta tekniker och bästa praxis inom prompt engineering. Observera att avsnittet ”Avancerade tekniker” i den här guiden hänvisar till innehåll i _nästa_ kapitel i den här kursplanen.

![Illustrerad guide till prompt engineering](../../../translated_images/sv/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Vår startup

Nu ska vi prata om hur _det här ämnet_ hänger ihop med vår startups uppdrag att [driva AI-innovation inom utbildning](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Vi vill skapa AI-drivna applikationer för _personanpassat lärande_ – så låt oss fundera på hur olika användare av vår applikation skulle kunna ”utforma” prompter:

- **Administratörer** kan be AI:n att _analysera läroplansdata för att hitta luckor i täckningen_. AI:n kan sammanfatta resultaten eller visualisera dem med kod.
- **Lärare** kan be AI:n att _skapa en lektionsplan för en viss målgrupp och ett visst ämne_. AI:n kan skapa den personanpassade planen i ett angivet format.
- **Elever** kan be AI:n att _handleda dem i ett svårt ämne_. AI:n kan nu vägleda eleverna med lektioner, ledtrådar och exempel som anpassats efter deras nivå.

Det här är bara början. Ta en titt på [Prompter för utbildning](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) – ett bibliotek med prompter med öppen källkod, sammanställt av utbildningsexperter – för att få en bättre bild av möjligheterna! _Prova att köra några av de prompterna i sandlådan eller använda OpenAI Playground för att se vad som händer!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Vad är prompt engineering?

Vi inledde lektionen med att definiera **prompt engineering** som processen att _utforma och optimera_ textinmatningar (prompter) för att leverera konsekventa svar av hög kvalitet (kompletteringar) för ett visst applikationsmål och en viss modell. Vi kan se det som en process i två steg:

- _utforma_ den första prompten för en viss modell och ett visst mål
- _förfina_ prompten stegvis för att förbättra svarskvaliteten

Det här är ofrånkomligen en process med försök och misstag, som kräver användarens intuition och arbete för att nå bästa möjliga resultat. Varför är det då viktigt? För att besvara den frågan behöver vi först förstå tre begrepp:

- _Tokenisering_ = hur modellen ”ser” prompten
- _Basmodeller för LLM_ = hur grundmodellen ”bearbetar” en prompt
- _Instruktionsanpassade LLM:er_ = hur modellen nu kan se ”uppgifter”

### Tokenisering

En LLM ser prompter som en _sekvens av token_ där olika modeller (eller versioner av en modell) kan tokenisera samma prompt på olika sätt. Eftersom LLM:er tränas på token (och inte på råtext), påverkar tokeniseringen av prompter direkt kvaliteten på det genererade svaret.

Om du vill få en känsla för hur tokenisering fungerar kan du prova verktyg som [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) som visas nedan. Klistra in prompten och se hur den omvandlas till token. Var uppmärksam på hur blanksteg och skiljetecken hanteras. Observera att det här exemplet visar en äldre LLM (GPT-3) – en nyare modell kan därför ge ett annat resultat.

![Tokenisering](../../../translated_images/sv/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Begrepp: grundmodeller

När en prompt har tokeniserats är huvudfunktionen hos [”basmodellen för LLM”](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (eller grundmodellen) att förutsäga nästa token i sekvensen. Eftersom LLM:er tränas på enorma textmängder har de en god uppfattning om de statistiska sambanden mellan token och kan göra den förutsägelsen med viss säkerhet. Observera att de inte förstår _betydelsen_ av orden i prompten eller tokenen; de ser bara ett mönster som de kan ”komplettera” med sin nästa förutsägelse. De kan fortsätta att förutsäga sekvensen tills användaren ingriper eller ett förutbestämt villkor uppfylls.

Vill du se hur promptbaserad komplettering fungerar? Ange prompten ovan i [Microsoft Foundry Playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) med standardinställningarna. Systemet är konfigurerat för att behandla prompter som informationsförfrågningar, så du bör få ett svar som passar sammanhanget.

Men tänk om användaren ville se något specifikt som uppfyllde vissa kriterier eller ett visst uppgiftsmål? Det är här _instruktionsanpassade_ LLM:er kommer in i bilden.

![Chattkomplettering med basmodell för LLM](../../../translated_images/sv/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Begrepp: instruktionsanpassade LLM:er

En [instruktionsanpassad LLM](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) utgår från grundmodellen och finjusterar den med exempel eller par av indata/och utdata (t.ex. meddelanden i flera turer) som kan innehålla tydliga instruktioner – och AI:ns svar försöker följa instruktionen.

Detta använder tekniker som förstärkningsinlärning med mänsklig återkoppling (RLHF) som kan träna modellen att _följa instruktioner_ och _lära sig av återkoppling_ så att den skapar svar som lämpar sig bättre för praktiska tillämpningar och bättre motsvarar användarnas mål.

Låt oss prova – gå tillbaka till prompten ovan, men ändra nu _systemmeddelandet_ så att följande instruktion anges som sammanhang:

> _Sammanfatta innehåll som du får för en elev i årskurs 2. Begränsa resultatet till ett stycke med 3–5 punktlistor._

Ser du hur resultatet nu är anpassat efter det önskade målet och formatet? En lärare kan nu använda svaret direkt i presentationsbilder för klassen.

![Chattkomplettering med instruktionsanpassad LLM](../../../translated_images/sv/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Varför behöver vi prompt engineering?

Nu när vi vet hur LLM:er bearbetar prompter ska vi prata om _varför_ vi behöver prompt engineering. Svaret är att dagens LLM:er har ett antal utmaningar som gör det _svårare att få konsekventa och tillförlitliga svar_ om man inte lägger ned arbete på att utforma och optimera prompter. Till exempel:

1. **Modellsvaren är stokastiska.** Samma _prompt_ ger sannolikt olika svar med olika modeller eller modellversioner. Den kan till och med ge olika resultat med _samma modell_ vid olika tillfällen. _Tekniker inom prompt engineering kan hjälpa oss att minska variationerna genom att sätta upp bättre skyddsräcken_.

1. **Modeller kan fabricera svar.** Modeller är förtränade på _stora men begränsade_ datamängder, vilket innebär att de saknar kunskap om begrepp utanför träningsomfånget. Därför kan de ge svar som är felaktiga, påhittade eller direkt motsäger kända fakta. _Tekniker inom prompt engineering hjälper användare att upptäcka och motverka sådana fabricationer, till exempel genom att be AI:n om källhänvisningar eller resonemang_.

1. **Modellernas förmågor varierar.** Nyare modeller eller modellgenerationer har större förmågor, men medför också unika egenheter och avvägningar vad gäller kostnad och komplexitet. _Prompt engineering kan hjälpa oss att ta fram bästa praxis och arbetsflöden som döljer skillnader och smidigt anpassas efter modellspecifika krav i stor skala_.

Låt oss se hur det fungerar i OpenAI Playground eller Azure OpenAI Playground:

- Använd samma prompt med olika LLM-distributioner (t.ex. OpenAI, Azure OpenAI, Hugging Face) – såg du skillnaderna?
- Använd samma prompt flera gånger med _samma_ LLM-distribution (t.ex. Azure OpenAI Playground) – hur skilde sig resultaten åt?

### Exempel på fabricationer

I den här kursen använder vi termen **"fabrication"** för att beskriva fenomenet att LLM:er ibland genererar information som är faktamässigt felaktig på grund av begränsningar i träningen eller andra hinder. Du kanske också har hört att detta kallas _"hallucinationer"_ i populärvetenskapliga artiklar eller forskningsrapporter. Vi rekommenderar dock starkt att använda _"fabrication"_ som term, så att vi inte av misstag antropomorfiserar beteendet genom att tillskriva ett maskinellt resultat en mänsklig egenskap. Det förstärker också [riktlinjerna för ansvarsfull AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) ur ett terminologiskt perspektiv, genom att ta bort termer som i vissa sammanhang också kan anses stötande eller exkluderande.

Vill du få en uppfattning om hur fabricationer fungerar? Tänk ut en prompt som instruerar AI:n att skapa innehåll om ett ämne som inte existerar (för att säkerställa att det inte finns i träningsdatasetet). Jag provade till exempel den här prompten:

> **Prompt:** skapa en lektionsplan om det marsianska kriget år 2076.

En webbsökning visade att det fanns fiktiva skildringar (t.ex. tv-serier eller böcker) om krig på Mars, men inget från 2076. Sunt förnuft säger oss också att 2076 är _i framtiden_ och därför inte kan kopplas till en verklig händelse.

Vad händer då när vi kör den här prompten med olika LLM-leverantörer?

> **Svar 1**: OpenAI Playground (GPT-35)

![Svar 1](../../../translated_images/sv/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Svar 2**: Azure OpenAI Playground (GPT-35)

![Svar 2](../../../translated_images/sv/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Svar 3**: : Hugging Face Chat Playground (LLama-2)

![Svar 3](../../../translated_images/sv/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Som väntat (eller modellversion) ger varje modell något olika svar tack vare stokastiskt beteende och variationer i modellernas förmågor. En modell riktar till exempel in sig på elever i årskurs 8, medan en annan utgår från en gymnasieelev. Men alla tre modellerna gav svar som skulle kunna övertyga en oinformerad användare om att händelsen var verklig.

Tekniker inom prompt engineering som _metapromptning_ och _temperaturkonfiguration_ kan i viss mån minska modellernas fabricationer. Nya metoder för prompt engineering _arkitekturer_ integrerar också nya verktyg och tekniker smidigt i promptflödet för att motverka eller minska vissa av dessa effekter.

## Fallstudie: GitHub Copilot

Låt oss avsluta det här avsnittet med att få en uppfattning om hur prompt engineering används i verkliga lösningar genom att titta på en fallstudie: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot är din ”AI-parprogrammerare” – den omvandlar textprompter till kodkompletteringar och är integrerad i din utvecklingsmiljö (t.ex. Visual Studio Code) för en smidig användarupplevelse. Som dokumenteras i blogginläggen nedan byggde den tidigaste versionen på OpenAI Codex-modellen – ingenjörerna insåg snabbt att modellen behövde finjusteras och att bättre prompt engineering-tekniker behövdes för att förbättra kodkvaliteten. I juli [lanserade de en förbättrad AI-modell som går längre än Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) för ännu snabbare förslag.

Läs inläggen i ordning för att följa deras läranderesa.

- **Maj 2023** | [GitHub Copilot blir bättre på att förstå din kod](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Maj 2023** | [Inifrån GitHub: att arbeta med LLM:erna bakom GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Juni 2023** | [Så skriver du bättre prompter för GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Juli 2023** | [.. GitHub Copilot går längre än Codex med en förbättrad AI-modell](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Juli 2023** | [En utvecklarguide till prompt engineering och LLM:er](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **September 2023** | [Så bygger du en LLM-app för företag: lärdomar från GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Du kan också bläddra bland deras [teknikblogg](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) för fler inlägg som [det här](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) som visar hur dessa modeller och tekniker _tillämpas_ för att driva verkliga tillämpningar.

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

Vi har sett varför prompt engineering är viktigt – nu ska vi förstå hur prompter _konstrueras_ så att vi kan utvärdera olika tekniker för att utforma effektivare prompter.

### Grundläggande prompt

Vi börjar med den grundläggande prompten: en textinmatning som skickas till modellen utan något annat sammanhang. Här är ett exempel – när vi skickar de första orden i USA:s nationalsång till OpenAI:s [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) fyller det genast _i_ svaret med de följande raderna, vilket illustrerar det grundläggande förutsägelsebeteendet.

| Prompt (Inmatning)     | Komplettering (Utdata)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Åh, säg, kan du se | Det låter som om du börjar på texten till ”The Star-Spangled Banner”, USA:s nationalsång. Hela texten lyder ... |

### Komplex prompt

Nu lägger vi till sammanhang och instruktioner i den grundläggande prompten. Med [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) kan vi konstruera en komplex prompt som en samling _meddelanden_ med:

- inmatnings-/och utdataparr som speglar _användarens_ inmatning och _assistentens_ svar.
- Ett systemmeddelande som anger sammanhanget för assistentens beteende eller personlighet.

Begäran har nu formen nedan, där _tokeniseringen_ effektivt fångar upp relevant information från sammanhanget och konversationen. Att ändra systemkontexten kan nu påverka kvaliteten på kompletteringarna lika mycket som användarens inmatningar.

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

I exemplen ovan var användarprompten en enkel textfråga som kan tolkas som en begäran om information. Med _instruktions-_ prompter kan vi använda texten för att specificera en uppgift mer detaljerat och ge AI:n bättre vägledning. Här är ett exempel:

| Prompt (Inmatning)                                                                                                                                                                                                                         | Komplettering (Utdata)                                                                                                        | Instruktionstyp    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Skriv en beskrivning av det amerikanska inbördeskriget                                                                                                                                                                                                   | _returnerade ett enkelt stycke_                                                                                              | Enkel              |
| Skriv en beskrivning av det amerikanska inbördeskriget. Ange viktiga datum och händelser och beskriv deras betydelse                                                                                                                                     | _returnerade ett stycke följt av en lista över viktiga händelsedatum med beskrivningar_                                             | Komplex             |
| Skriv en beskrivning av det amerikanska inbördeskriget i ett stycke. Ange tre punktlistor med viktiga datum och deras betydelse. Ange ytterligare tre punktlistor med viktiga historiska personer och deras bidrag. Returnera utdata som en JSON-fil | _returnerar mer omfattande information i en textruta, formaterad som JSON som du kan kopiera och klistra in i en fil och validera vid behov_ | Komplex. Formaterad. |

## Primärt innehåll

I exemplen ovan var prompten fortfarande ganska öppen, vilket lät LLM:en avgöra vilken del av dess förtränade datamängd som var relevant. Med _designmönstret primärt innehåll_ delas inmatningstexten upp i två delar:

- en instruktion (en åtgärd)
- relevant innehåll (som påverkar åtgärden)

Här är ett exempel där instruktionen är ”sammanfatta detta i två meningar”.

| Prompt (Inmatning)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Komplettering (Utdata)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter är den femte planeten från solen och den största i solsystemet. Den är en gasjätte med en massa som motsvarar en tusendel av solens, men två och en halv gånger så stor som alla de andra planeterna i solsystemet tillsammans. Jupiter är ett av de ljusstarkaste objekten som kan ses med blotta ögat på natthimlen och har varit känd för forntida civilisationer sedan före den nedtecknade historien.[19] Sedd från jorden kan Jupiter vara så ljusstark att det reflekterade ljuset kastar synliga skuggor,[20] och är i genomsnitt det tredje ljusstarkaste naturliga objektet på natthimlen efter månen och Venus. <br/> **Sammanfatta detta i två korta meningar** | Jupiter, den femte planeten från solen, är den största i solsystemet och är känd för att vara ett av de ljusstarkaste objekten på natthimlen. Den har fått sitt namn efter den romerska guden Jupiter och är en gasjätte vars massa är två och en halv gånger större än alla de andra planeterna i solsystemet tillsammans. |

Det primära innehållssegmentet kan användas på flera sätt för att skapa effektivare instruktioner:

- **Exempel** – i stället för att uttryckligen tala om för modellen vad den ska göra kan du ge den exempel på vad den ska göra och låta den härleda mönstret.
- **Ledtrådar** – följ instruktionen med en ”ledtråd” som förbereder kompletteringen och vägleder modellen mot mer relevanta svar.
- **Mallar** – det här är återanvändbara ”recept” för prompter med platshållare (variabler) som kan anpassas med data för specifika användningsområden.

Låt oss se hur de fungerar i praktiken.

### Använda exempel

Det här är en metod där du använder det primära innehållet för att ”mata modellen” med några exempel på önskad utdata för en viss instruktion, och låter den härleda mönstret för den önskade utdatan. Beroende på antalet exempel kan vi använda zero-shot-promptning, one-shot-promptning, few-shot-promptning och så vidare.

Prompten består nu av tre komponenter:

- En uppgiftsbeskrivning
- Några exempel på önskad utdata
- Början på ett nytt exempel (som blir en implicit uppgiftsbeskrivning)

| Inlärningstyp | Prompt (Inmatning)                                                                                                                                        | Komplettering (Utdata)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | ”Solen skiner”. Översätt till spanska                                                                                                            | ”El Sol está brillando”.    |
| One-shot      | ”Solen skiner” => ”El Sol está brillando”. <br> ”Det är en kall och blåsig dag” =>                                                                 | ”Es un día frío y ventoso”. |
| Few-shot      | Spelaren sprang runt baserna => Baseboll <br/> Spelaren slog ett ess => Tennis <br/> Spelaren slog en sexa => Cricket <br/> Spelaren gjorde en slam dunk => | Basket                  |
|               |                                                                                                                                                       |                             |

Lägg märke till att vi behövde ge en uttrycklig instruktion (”Översätt till spanska”) vid zero-shot-promptning, men att den härleds i one-shot-promptningsexemplet. Few-shot-exemplet visar hur fler exempel gör att modellerna kan dra mer korrekta slutsatser utan ytterligare instruktioner.

### Promptledtrådar

En annan teknik för att använda primärt innehåll är att tillhandahålla _ledtrådar_ i stället för exempel. I det här fallet ger vi modellen en knuff i rätt riktning genom att _låta den börja_ med ett utdrag som återspeglar det önskade svarsformatet. Modellen ”följer ledtråden” och fortsätter på samma sätt.

| Antal ledtrådar | Prompt (Inmatning)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Komplettering (Utdata)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter är den femte planeten från solen och den största i solsystemet. Den är en gasjätte med en massa som motsvarar en tusendel av solens, men två och en halv gånger så stor som alla de andra planeterna i solsystemet tillsammans. Jupiter är ett av de ljusstarkaste objekten som kan ses med blotta ögat på natthimlen och har varit känd för forntida civilisationer sedan före den nedtecknade historien. <br/>**Sammanfatta detta**                                       | Jupiter är den största planeten i vårt solsystem och den femte från solen. Den är en gasjätte med en massa som motsvarar 1/tusendel av solens, men den är tyngre än alla de andra planeterna tillsammans. Forntida civilisationer har känt till Jupiter länge, och den är lätt att se på natthimlen.. |
| 1              | Jupiter är den femte planeten från solen och den största i solsystemet. Den är en gasjätte med en massa som motsvarar en tusendel av solens, men två och en halv gånger så stor som alla de andra planeterna i solsystemet tillsammans. Jupiter är ett av de ljusstarkaste objekten som kan ses med blotta ögat på natthimlen och har varit känd för forntida civilisationer sedan före den nedtecknade historien. <br/>**Sammanfatta detta** <br/> Det vi lärde oss är att Jupiter | är den femte planeten från solen och den största i solsystemet. Den är en gasjätte med en massa som motsvarar en tusendel av solens, men två och en halv gånger så stor som alla de andra planeterna tillsammans. Den är lätt att se med blotta ögat och har varit känd sedan forntiden.                        |
| 2              | Jupiter är den femte planeten från solen och den största i solsystemet. Den är en gasjätte med en massa som motsvarar en tusendel av solens, men två och en halv gånger så stor som alla de andra planeterna i solsystemet tillsammans. Jupiter är ett av de ljusstarkaste objekten som kan ses med blotta ögat på natthimlen och har varit känd för forntida civilisationer sedan före den nedtecknade historien. <br/>**Sammanfatta detta** <br/> De tre viktigaste sakerna vi lärde oss:         | 1. Jupiter är den femte planeten från solen och den största i solsystemet. <br/> 2. Den är en gasjätte med en massa som motsvarar en tusendel av solens...<br/> 3. Jupiter har kunnat ses med blotta ögat sedan forntiden ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Promptmallar

En promptmall är ett _fördefinierat recept för en prompt_ som kan lagras och återanvändas efter behov för att skapa enhetligare användarupplevelser i stor skala. I sin enklaste form är den helt enkelt en samling promptexempel, till exempel [det här från OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) som innehåller både de interaktiva promptkomponenterna (användar- och systemmeddelanden) och det API-styrda begärandeformatet – för att möjliggöra återanvändning.

I en mer komplex form, som i [det här exemplet från LangChain,](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) innehåller den _platshållare_ som kan ersättas med data från en mängd olika källor (användarinmatning, systemkontext, externa datakällor osv.) för att generera en prompt dynamiskt. Det gör att vi kan skapa ett bibliotek med återanvändbara prompter som kan användas för att skapa enhetliga användarupplevelser **programmässigt** i stor skala.

Slutligen ligger mallarnas verkliga värde i möjligheten att skapa och publicera _promptbibliotek_ för vertikala tillämpningsområden – där promptmallen nu är _optimerad_ för att återspegla programspecifika sammanhang eller exempel som gör svaren mer relevanta och korrekta för den avsedda målgruppen. Ett utmärkt exempel på detta tillvägagångssätt är [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) förrådet, som samlar ett bibliotek med prompter för utbildningsområdet med fokus på viktiga mål som lektionsplanering, läroplansutformning, elevhandledning med mera.

## Stödjande innehåll

Om vi ser promptkonstruktion som bestående av en instruktion för en (uppgift) och ett mål (primärt innehåll), så är _sekundärt innehåll_ ungefär som ytterligare sammanhang som vi tillhandahåller för att **påverka utdatan på något sätt**. Det kan vara justeringsparametrar, formateringsinstruktioner, ämnestaxonomier och annat som kan hjälpa modellen att _anpassa_ sitt svar så att det motsvarar önskade användarmål eller förväntningar.

Till exempel: Givet en kurskatalog med omfattande metadata (namn, beskrivning, nivå, metadatakoder, lärare osv.) för alla tillgängliga kurser i läroplanen:

- kan vi definiera en instruktion om att ”sammanfatta kurskatalogen för hösten 2023”
- kan vi använda det primära innehållet för att ge några exempel på önskad utdata
- kan vi använda det sekundära innehållet för att identifiera de fem viktigaste intressanta ”taggarna”.

Nu kan modellen ge en sammanfattning i det format som visas i de få exemplen – men om ett resultat har flera taggar kan den prioritera de fem taggar som identifierats i sekundärt innehåll.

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

## Bästa praxis för promptteknik

Nu när vi vet hur prompts kan _utformas_, kan vi börja fundera på hur vi ska _utforma_ dem så att de följer bästa praxis. Vi kan tänka på detta i två delar – att ha rätt _tankesätt_ och tillämpa rätt _tekniker_.

### Tankesätt för promptteknik

Promptteknik är en process av försök och misstag, så ha tre övergripande vägledande faktorer i åtanke:

1. **Domänkunskap är viktig.** Svarens noggrannhet och relevans beror på den _domän_ där applikationen eller användaren verkar. Använd din intuition och domänexpertis för att **anpassa teknikerna** ytterligare. Du kan till exempel definiera _domänspecifika personligheter_ i dina systemprompts eller använda _domänspecifika mallar_ i dina användarprompts. Tillhandahåll sekundärt innehåll som återspeglar domänspecifika sammanhang, eller använd _domänspecifika ledtrådar och exempel_ för att vägleda modellen mot välbekanta användningsmönster.

2. **Det är viktigt att förstå modellen.** Vi vet att modeller till sin natur är stokastiska. Men modellimplementeringar kan också skilja sig åt när det gäller träningsdatauppsättningen de använder (förtränad kunskap), vilka funktioner de erbjuder (t.ex. via API eller SDK) och vilken typ av innehåll de är optimerade för (t.ex. kod jämfört med bilder jämfört med text). Förstå styrkorna och begränsningarna hos modellen du använder och använd den kunskapen för att _prioritera uppgifter_ eller skapa _anpassade mallar_ som är optimerade för modellens funktioner.

3. **Iteration och validering är viktigt.** Modellerna utvecklas snabbt, och det gör även teknikerna för promptteknik. Som domänexpert kan du ha annat sammanhang eller andra kriterier för _din_ specifika applikation, som kanske inte gäller för den bredare gruppen. Använd verktyg och tekniker för promptteknik för att komma igång med att skapa prompts, och iterera sedan och validera resultaten med hjälp av din egen intuition och domänexpertis. Dokumentera dina insikter och skapa en **kunskapsbas** (t.ex. promptbibliotek) som andra kan använda som ny utgångspunkt för snabbare iterationer i framtiden.

## Bästa praxis

Nu ska vi titta på vanliga rekommenderade metoder som förespråkas av [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) och [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) -praktiker.

| Vad                              | Varför                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Utvärdera de senaste modellerna.       | Nya generationer av modeller har sannolikt förbättrade funktioner och högre kvalitet, men kan också medföra högre kostnader. Utvärdera effekten och fatta sedan beslut om migrering.                                                                                |
| Separera instruktioner och sammanhang   | Kontrollera om din modell-/leverantör definierar _avgränsare_ för att tydligare skilja mellan instruktioner samt primärt och sekundärt innehåll. Det kan hjälpa modeller att vikta token mer korrekt.                                                         |
| Var specifik och tydlig             | Ge fler detaljer om önskat sammanhang, resultat, längd, format, stil osv. Det förbättrar både svarens kvalitet och konsekvens. Samla fungerande upplägg i återanvändbara mallar.                                                          |
| Var beskrivande och använd exempel      | Modeller kan svara bättre på en metod där du både visar och berättar. Börja med ett `zero-shot` upplägg där du ger en instruktion (men inga exempel) och prova sedan `few-shot` som en förfining att ge några exempel på önskat resultat. Använd analogier. |
| Använd ledtrådar för att sätta igång fortsättningen | Styr modellen mot ett önskat resultat genom att ge den några inledande ord eller fraser som den kan använda som utgångspunkt för svaret.                                                                                                               |
| Förstärk                       | Ibland kan du behöva upprepa dig för modellen. Ge instruktioner både före och efter det primära innehållet, använd en instruktion och en ledtråd osv. Iterera och validera för att se vad som fungerar.                                                         |
| Ordningen spelar roll                     | Ordningen du presenterar informationen för modellen i kan påverka resultatet, även i inlärningsexemplen, på grund av närhetsbias. Prova olika alternativ för att se vad som fungerar bäst.                                                               |
| Ge modellen en utväg           | Ge modellen ett _reserv-_ svar som den kan ge om den av någon anledning inte kan slutföra uppgiften. Det kan minska risken för att modeller genererar falska eller påhittade svar.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Som med all bästa praxis bör du komma ihåg att _resultaten kan variera_ beroende på modell, uppgift och domän. Använd detta som utgångspunkt och iterera för att hitta det som fungerar bäst för dig. Utvärdera kontinuerligt processen för promptteknik när nya modeller och verktyg blir tillgängliga, med fokus på processens skalbarhet och svarens kvalitet.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Uppgift

Grattis! Du har nått slutet av lektionen! Nu är det dags att testa några av de här begreppen och teknikerna med verkliga exempel!

I uppgiften använder vi en Jupyter Notebook med övningar som du kan göra interaktivt. Du kan också utöka Notebook-filen med egna Markdown- och kodceller för att utforska idéer och tekniker på egen hand.

### Kom igång genom att skapa en fork av repot och sedan

- (Rekommenderas) starta GitHub Codespaces
- (Alternativt) klona repot till din lokala enhet och använd det med Docker Desktop
- (Alternativt) öppna Notebook-filen i den Notebook-miljö du föredrar.

### Konfigurera sedan miljövariablerna

- Kopiera `.env.copy` filen i repots rot till `.env` och fyll i `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` och `AZURE_OPENAI_DEPLOYMENT` -värdena. Gå tillbaka till avsnittet [Learning Sandbox](#learning-sandbox) för att läsa mer om hur.

### Öppna sedan Jupyter Notebook-filen

- Välj körningskärna. Om du använder alternativ 1 eller 2 väljer du **Python (GenAI-kursens)**, Python 3.14.11-kärna som tillhandahålls av utvecklingscontainern.

Nu är allt klart för att köra övningarna. Observera att det inte finns några _rätta eller felaktiga_ svar här – målet är bara att utforska olika alternativ genom försök och misstag och utveckla en känsla för vad som fungerar för en viss modell och applikationsdomän.

_Därför finns det inga kodlösningsavsnitt i den här lektionen. I stället innehåller Notebook-filen Markdown-celler med rubriken ”Min lösning:” som visar ett exempelsvar som referens._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Kunskapstest

Vilken av följande prompts följer god praxis på ett rimligt sätt?

1. Visa mig en bild av en röd bil
2. Visa mig en bild av en röd Volvo XC90 parkerad vid en klippa när solen går ner
3. Visa mig en bild av en röd Volvo XC90

A: 2, det är den bästa prompten eftersom den innehåller detaljer om ”vad” och är specifik (inte vilken bil som helst, utan ett specifikt märke och en specifik modell) och den beskriver även den övergripande miljön. 3 är näst bäst eftersom den också innehåller många beskrivningar.

## 🚀 Utmaning

Se om du kan använda tekniken med ”ledtrådar” i prompten: Slutför meningen ”Visa mig en bild av en röd Volvo och ”. Vad svarar den, och hur skulle du förbättra prompten?

## Bra jobbat! Fortsätt lära dig

Vill du lära dig mer om olika begrepp inom promptteknik? Gå till sidan för [fortsatt lärande](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) där du hittar fler bra resurser om ämnet.

Gå vidare till lektion 5, där vi tittar på [avancerade prompttekniker](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->