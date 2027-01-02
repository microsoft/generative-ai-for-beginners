# Grunderna i prompt engineering

[![Grunderna i prompt engineering](../../../translated_images/sv/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Introduktion
Den här modulen behandlar viktiga begrepp och tekniker för att skapa effektiva promptar för generativa AI-modeller. Det spelar också roll hur du formulerar din prompt till en LLM. En noggrant utformad prompt kan ge ett svar av högre kvalitet. Men vad betyder egentligen termer som _prompt_ och _prompt engineering_ ? Och hur förbättrar jag den _inmatning_ som jag skickar till LLM:en? Det är frågor som vi ska försöka besvara i det här och nästa kapitel.

_Generativ AI_ kan skapa nytt innehåll (t.ex. text, bilder, ljud, kod osv.) som svar på användarförfrågningar. Det gör den med hjälp av _stora språkmodeller_ som OpenAI:s GPT-serie (”Generative Pre-trained Transformer”) som tränas för att använda naturligt språk och kod.

Användare kan nu interagera med de här modellerna med välbekanta metoder som chatt, utan att behöva någon teknisk expertis eller utbildning. Modellerna är _promptbaserade_ – användarna skickar en textinmatning, en (prompt) och får tillbaka AI:ns svar, en (komplettering). Därefter kan de ”chatta med AI:n” i flera omgångar och förfina prompten tills svaret motsvarar deras förväntningar.

”Promptar” blir nu det primära _programmeringsgränssnittet_ för generativa AI-appar. De talar om för modellerna vad de ska göra och påverkar kvaliteten på svaren. ”Prompt engineering” är ett snabbt växande forskningsområde som fokuserar på _utformning och optimering_ av promptar för att ge konsekventa svar av hög kvalitet i stor skala.

## Lärandemål

I den här lektionen lär vi oss vad prompt engineering är, varför det är viktigt och hur vi kan utforma effektivare promptar för en viss modell och ett visst applikationsmål. Vi går igenom grundläggande begrepp och rekommenderade metoder för prompt engineering och lär oss om en interaktiv ”sandlådemiljö” med Jupyter Notebooks, där vi kan se hur begreppen tillämpas på verkliga exempel.

När lektionen är slut ska vi kunna:

1. Förklara vad prompt engineering är och varför det är viktigt.
2. Beskriva promptens delar och hur de används.
3. Lära oss rekommenderade metoder och tekniker för prompt engineering.
4. Tillämpa inlärda tekniker på verkliga exempel med hjälp av en OpenAI-slutpunkt.

## Viktiga termer

Prompt engineering: Arbetet med att utforma och förfina indata för att styra AI-modeller mot önskade resultat.
Tokenisering: Processen där text delas upp i mindre enheter, så kallade token, som en modell kan förstå och bearbeta.
Instruktionsjusterade LLM:er: Stora språkmodeller (LLM:er) som finjusterats med specifika instruktioner för att förbättra svarens träffsäkerhet och relevans.

## Lärandesandlåda

Prompt engineering är för närvarande mer en konst än en vetenskap. Det bästa sättet att förbättra vår intuition för området är att _öva mer_ och använda en metod som bygger på försök och misstag och kombinerar expertis inom tillämpningsområdet med rekommenderade tekniker och modellspecifika optimeringar.

Jupyter Notebook-filen som hör till lektionen innehåller en _sandlåde_ miljö där du kan prova det du lär dig, allt eftersom eller som en del av kodutmaningen i slutet. För att utföra övningarna behöver du:

1. **En Azure OpenAI API-nyckel** – tjänstslutpunkten för en distribuerad LLM.
2. **En Python-körmiljö** – där Notebook-filen kan köras.
3. **Lokala miljövariabler** - _utför [INSTALLATIONS](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) stegen nu för att komma igång_.

Notebook-filen innehåller _grundläggande_ övningar, men du uppmuntras att lägga till egna _Markdown-_ (beskrivningar) och _kodavsnitt för_ (promptförfrågningar) så att du kan prova fler exempel eller idéer och utveckla din intuition för promptutformning.

## Illustrerad guide

Vill du få en överblick över innehållet i den här lektionen innan du börjar? Ta en titt på den här illustrerade guiden, som ger en bild av huvudämnena och de viktigaste insikterna att fundera över i varje avsnitt. Lektionsöversikten tar dig från förståelse av grundläggande begrepp och utmaningar till hur de hanteras med relevanta prompt engineering-tekniker och rekommenderade metoder. Observera att avsnittet ”Avancerade tekniker” i guiden hänvisar till innehåll i _nästa_ kapitel i den här läroplanen.

![Illustrerad guide till prompt engineering](../../../translated_images/sv/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Vårt startupföretag

Nu ska vi prata om hur _det här ämnet_ hänger ihop med vårt startupföretags uppdrag att [föra AI-innovation till utbildning](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Vi vill bygga AI-drivna program med _personanpassat lärande_ – så låt oss fundera över hur olika användare av programmet kan ”utforma” promptar:

- **Administratörer** kan be AI:n att _analysera läroplansdata för att hitta luckor i innehållet_. AI:n kan sammanfatta resultaten eller visualisera dem med kod.
- **Lärare** kan be AI:n att _skapa en lektionsplan för en viss målgrupp och ett visst ämne_. AI:n kan skapa den personanpassade planen i ett angivet format.
- **Elever** kan be AI:n att _hjälpa dem med ett svårt ämne_. AI:n kan nu vägleda eleverna med lektioner, ledtrådar och exempel som anpassas efter deras nivå.

Det här är bara början. Ta en titt på [Promptar för utbildning](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) – ett bibliotek med promptar med öppen källkod, sammanställt av utbildningsexperter – för att få en bredare bild av möjligheterna! _Prova att köra några av promptarna i sandlådan eller använda OpenAI Playground och se vad som händer!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Vad är prompt engineering?

Vi inledde lektionen med att definiera **prompt engineering** som processen att _utforma och optimera_ textinmatningar ((promptar)) för att ge konsekventa svar av hög kvalitet ((kompletteringar)) för ett visst applikationsmål och en viss modell. Vi kan se det som en process i två steg:

- _utforma_ den första prompten för en viss modell och ett visst mål
- _förfina_ prompten stegvis för att förbättra svarskvaliteten

Det här är ofrånkomligen en process som bygger på försök och misstag och som kräver användarens intuition och ansträngning för att ge optimala resultat. Varför är det då viktigt? För att besvara frågan behöver vi först förstå tre begrepp:

- _Tokenisering_ = hur modellen ”ser” prompten
- _Grundläggande LLM:er_ = hur grundmodellen ”bearbetar” en prompt
- _Instruktionsjusterade LLM:er_ = hur modellen nu kan se ”uppgifter”

### Tokenisering

En LLM ser promptar som en _sekvens av token_ där olika modeller (eller versioner av en modell) kan tokenisera samma prompt på olika sätt. Eftersom LLM:er tränas på token (och inte på råtext), påverkar sättet som promptar tokeniseras direkt kvaliteten på det genererade svaret.

För att få en känsla för hur tokenisering fungerar kan du prova verktyg som [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) nedan. Klistra in prompten och se hur den omvandlas till token. Var uppmärksam på hur blanksteg och skiljetecken hanteras. Observera att exemplet visar en äldre LLM, (GPT-3) så ett test med en nyare modell kan ge ett annat resultat.

![Tokenisering](../../../translated_images/sv/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Begrepp: grundmodeller

När en prompt har tokeniserats förutsäger en [grundläggande LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) vilken token som kan komma härnäst. Under **förträningen**, lär sig modellen mönster från stora textmängder. Sedan använder den dessa mönster för att fortsätta en prompt, en token i taget, tills den når ett stoppvillkor. Träningen utgör en grund för andra uppgifter, men lär inte i sig modellen att följa instruktioner på ett tillförlitligt sätt.

Vill du se hur promptbaserad komplettering fungerar? Ange prompten ovan i [Microsoft Foundry Playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) med standardinställningarna. Systemet är konfigurerat för att tolka promptar som informationsförfrågningar, så du bör få en komplettering som passar sammanhanget.

Men tänk om användaren ville ha något specifikt som uppfyller vissa kriterier eller mål för en uppgift? Då kommer _instruktionsjusterade_ LLM:er in i bilden.

![Chattkomplettering med grundläggande LLM](../../../translated_images/sv/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Begrepp: instruktionsjusterade LLM:er

En [instruktionsjusterad LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) utgår från en grundmodell och tränas vidare med exempel på instruktioner och användbara svar. Det här steget kallas **övervakad finjustering**, och hjälper modellen att lära sig besvara en förfrågan i stället för att bara fortsätta texten.

Ytterligare träning kan använda **förstärkningsinlärning från mänsklig återkoppling ((RLHF))**, som använder människors jämförelser av svar för att styra modellen mot mer hjälpsamma svar. Dessa träningssteg förbättrar förmågan att följa instruktioner, men garanterar inte att varje svar är korrekt.

Vi provar – gå tillbaka till prompten ovan, men ändra nu _systemmeddelandet_ så att följande instruktion ges som sammanhang:

> _Sammanfatta innehållet du får i en text som passar en elev i årskurs 2. Begränsa resultatet till ett stycke med 3–5 punktlistor._

Ser du hur resultatet nu har anpassats till det önskade målet och formatet? En lärare kan nu använda svaret direkt på sina lektionsbilder.

![Chattkomplettering med instruktionsjusterad LLM](../../../translated_images/sv/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Varför behöver vi prompt engineering?

Nu när vi vet hur promptar bearbetas av LLM:er ska vi prata om _varför_ vi behöver prompt engineering. Svaret ligger i att dagens LLM:er innebär flera utmaningar som gör det _svårare att få konsekventa och tillförlitliga kompletteringar_ utan att lägga arbete på att utforma och optimera promptar. Till exempel:

1. **Modellsvar är stokastiska.** Samma _prompt_ ger sannolikt olika svar med olika modeller eller modellversioner. Den kan till och med ge olika resultat med _samma modell_ vid olika tillfällen. _Prompt engineering-tekniker kan hjälpa oss att minimera dessa variationer genom att ge bättre skyddsräcken_.

1. **Modeller kan hitta på svar.** Modeller förtränas med _stora men begränsade_ datamängder, vilket innebär att de saknar kunskap om begrepp utanför träningsomfånget. Därför kan de ge kompletteringar som är felaktiga, påhittade eller direkt motsäger kända fakta. _Prompt engineering-tekniker hjälper användare att upptäcka och motverka sådana påhitt, till exempel genom att be AI:n om källhänvisningar eller resonemang_.

1. **Modellernas förmågor varierar.** Nyare modeller eller modellgenerationer har större förmågor, men medför också unika egenheter och avvägningar i fråga om kostnad och komplexitet. _Prompt engineering kan hjälpa oss att utveckla rekommenderade metoder och arbetsflöden som döljer skillnader och anpassas smidigt och skalbart efter modellspecifika krav_.

Låt oss se hur det fungerar i OpenAI Playground eller Azure OpenAI Playground:

- Använd samma prompt med olika LLM-distributioner (t.ex. OpenAI, Azure OpenAI, Hugging Face) – såg du variationerna?
- Använd samma prompt flera gånger med _samma_ LLM-distribution (t.ex. Azure OpenAI Playground) – hur skiljde sig variationerna åt?

### Exempel på påhitt

I den här kursen använder vi termen **"påhitt"** för att beskriva fenomenet att LLM:er ibland genererar sakligt felaktig information på grund av begränsningar i träningen eller andra villkor. Du kanske också har hört att detta kallas _"hallucinationer"_ i populärvetenskapliga artiklar eller forskningsrapporter. Vi rekommenderar dock starkt att använda termen _"påhitt"_ så att vi inte av misstag antropomorfiserar beteendet genom att tillskriva ett maskindrivet resultat mänskliga egenskaper. Det här stöder också [riktlinjer för ansvarsfull AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) ur ett terminologiskt perspektiv, genom att ta bort termer som i vissa sammanhang också kan anses vara stötande eller exkluderande.

Vill du få en känsla för hur påhitt uppstår? Tänk ut en prompt som instruerar AI:n att skapa innehåll om ett ämne som inte finns (för att säkerställa att det inte finns i träningsdata). Jag provade till exempel den här prompten:

> **Prompt:** skapa en lektionsplan om marskriget år 2076.

En webbsökning visade att det fanns fiktiva skildringar (t.ex. tv-serier eller böcker) om krig på Mars, men inga från år 2076. Sunt förnuft säger oss också att år 2076 är _i framtiden_ och därför inte kan kopplas till en verklig händelse.

Vad händer då när vi kör den här prompten med olika LLM-leverantörer?

> **Svar 1**: OpenAI Playground (GPT-35)

![Svar 1](../../../translated_images/sv/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Svar 2**: Azure OpenAI Playground (GPT-35)

![Svar 2](../../../translated_images/sv/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Svar 3**: : Hugging Face Chat Playground (LLama-2)

![Svar 3](../../../translated_images/sv/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Som väntat (eller modellversion) ger varje modell något olika svar på grund av stokastiskt beteende och skillnader i modellernas förmågor. En modell riktar sig till exempel till elever i årskurs 8, medan en annan utgår från att läsaren går på gymnasiet. Men alla tre modellerna genererade svar som skulle kunna övertyga en okunnig användare om att händelsen var verklig.

Prompt engineering-tekniker som _metapromptning_ och _temperaturkonfigurering_ kan i viss mån minska modellernas påhitt. Nya metoder för prompt engineering _arkitekturer_ integrerar också nya verktyg och tekniker smidigt i promptflödet för att motverka eller minska vissa av dessa effekter.

## Fallstudie: GitHub Copilot

Avslutningsvis ska vi få en uppfattning om hur prompt engineering används i verkliga lösningar genom att titta på en fallstudie: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot är din ”AI-parprogrammerare” – det omvandlar textprompter till kodkompletteringar och är integrerat i din utvecklingsmiljö (t.ex. Visual Studio Code) för en sömlös användarupplevelse. Som dokumenteras i bloggserien nedan byggde den tidigaste versionen på OpenAI Codex-modellen – ingenjörerna insåg snabbt att modellen behövde finjusteras och att bättre prompttekniker behövde utvecklas för att förbättra kodkvaliteten. I juli [presenterade de en förbättrad AI-modell som går längre än Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) för ännu snabbare förslag.

Läs inläggen i ordning för att följa deras utvecklingsresa.

- **Maj 2023** | [GitHub Copilot blir bättre på att förstå din kod](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Maj 2023** | [Bakom kulisserna på GitHub: att arbeta med LLM:erna bakom GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Juni 2023** | [Så skriver du bättre prompter för GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Juli 2023** | [… GitHub Copilot går längre än Codex med en förbättrad AI-modell](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Juli 2023** | [En utvecklarguide till promptteknik och LLM:er](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **September 2023** | [Så bygger du en LLM-app för företag: lärdomar från GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Du kan också läsa deras [teknikblogg](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) för fler inlägg som [det här](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) som visar hur dessa modeller och tekniker _tillämpas_ för att driva verkliga applikationer.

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

Vi har sett varför promptteknik är viktigt – nu ska vi förstå hur prompter _konstrueras_ så att vi kan utvärdera olika tekniker för mer effektiv promptdesign.

### Grundläggande prompt

Vi börjar med den grundläggande prompten: en textinmatning som skickas till modellen utan annat sammanhang. Här är ett exempel – när vi skickar de första orden i USA:s nationalsång till OpenAI:s [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) fyller den genast _i_ svaret med de följande raderna, vilket illustrerar det grundläggande förutsägelsebeteendet.

| Prompt (Inmatning)     | Komplettering (Utdata)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Åh, säg, kan du se | Det låter som att du börjar på texten till ”The Star-Spangled Banner”, USA:s nationalsång. Hela texten lyder ... |

### Komplex prompt

Nu lägger vi till sammanhang och instruktioner i den grundläggande prompten. Med [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) kan vi konstruera en komplex prompt som en samling _meddelanden_ med:

- Inmatnings-//utdatapar som återspeglar _användarens_ inmatning och _assistentens_ svar.
- Ett systemmeddelande som anger sammanhanget för assistentens beteende eller personlighet.

Begäran har nu formen nedan, där _tokeniseringen_ effektivt fångar upp relevant information från sammanhanget och konversationen. Att ändra systemkontexten kan ha lika stor inverkan på kvaliteten hos kompletteringarna som användarens inmatningar.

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

I exemplen ovan var användarprompten en enkel textfråga som kan tolkas som en informationsbegäran. Med _instruktions-_ prompter kan vi använda texten för att specificera en uppgift mer detaljerat och ge AI:n bättre vägledning. Här är ett exempel:

| Prompt (Inmatning)                                                                                                                                                                                                                         | Komplettering (Utdata)                                                                                                        | Instruktionstyp    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Skriv en beskrivning av det amerikanska inbördeskriget                                                                                                                                                                                                   | _gav ett enkelt stycke_                                                                                              | Enkel              |
| Skriv en beskrivning av det amerikanska inbördeskriget. Ange viktiga datum och händelser och beskriv deras betydelse                                                                                                                                     | _gav ett stycke följt av en lista över viktiga händelsedatum med beskrivningar_                                             | Komplex             |
| Skriv en beskrivning av det amerikanska inbördeskriget i ett stycke. Ge 3 punktlistor med viktiga datum och deras betydelse. Ge ytterligare 3 punktlistor med viktiga historiska personer och deras insatser. Returnera resultatet som en JSON-fil | _returnerar utförligare information i en textruta, formaterad som JSON som du kan kopiera och klistra in i en fil och vid behov validera_ | Komplex. Formaterad. |

## Primärt innehåll

I exemplen ovan var prompten fortfarande ganska öppen och lät LLM:en avgöra vilken del av dess förtränade datauppsättning som var relevant. Med _designmönstret primärt innehåll_ delas indatatexten upp i två delar:

- en instruktion (en åtgärd)
- relevant innehåll (som påverkar åtgärden)

Här är ett exempel där instruktionen är att ”sammanfatta detta i 2 meningar”.

| Prompt (Inmatning)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Komplettering (Utdata)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter är den femte planeten från solen och den största i solsystemet. Den är en gasjätte med en massa som är en tusendel av solens, men två och en halv gånger större än alla de andra planeterna i solsystemet tillsammans. Jupiter är ett av de ljusstarkaste objekt som är synliga för blotta ögat på natthimlen och har varit känd för forntida civilisationer sedan tiden före den nedskrivna historien. Den har fått sitt namn efter den romerska guden Jupiter.[19] Sedd från jorden kan Jupiter vara så ljusstark att dess reflekterade ljus kastar synliga skuggor,[20] och i genomsnitt är den det tredje ljusstarkaste naturliga objektet på natthimlen efter månen och Venus. <br/> **Sammanfatta detta i 2 korta meningar** | Jupiter, den femte planeten från solen, är den största i solsystemet och är känd för att vara ett av de ljusstarkaste objekten på natthimlen. Den har fått sitt namn efter den romerska guden Jupiter och är en gasjätte vars massa är två och en halv gånger större än massan hos alla de andra planeterna i solsystemet tillsammans. |

Det primära innehållssegmentet kan användas på flera sätt för att skapa mer effektiva instruktioner:

- **Exempel** – I stället för att uttryckligen tala om för modellen vad den ska göra kan du ge den exempel på vad den ska göra och låta den härleda mönstret.
- **Signaler** – Följ instruktionen med en ”signal” som förbereder kompletteringen och vägleder modellen mot mer relevanta svar.
- **Mallar** – det här är återanvändbara ”recept” för prompter med platshållare (variabler) som kan anpassas med data för specifika användningsområden.

Låt oss se hur de fungerar i praktiken.

### Använda exempel

Det här är en metod där du använder det primära innehållet för att ”mata modellen” med några exempel på önskat resultat för en viss instruktion och låter den härleda mönstret för det önskade resultatet. Beroende på antalet exempel kan vi använda nollskotts-, enskotts- eller fåskottspromptning med mera.

Prompten består nu av tre komponenter:

- En uppgiftsbeskrivning
- Några exempel på önskat resultat
- Början på ett nytt exempel (som blir en implicit uppgiftsbeskrivning)

| Inlärningstyp | Prompt (Inmatning)                                                                                                                                        | Komplettering (Utdata)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Nollskott     | ”Solen skiner”. Översätt till spanska                                                                                                            | ”El Sol está brillando”.    |
| Enskott      | ”Solen skiner” => ”El Sol está brillando”. <br> ”Det är en kall och blåsig dag” =>                                                                 | ”Es un día frío y ventoso”. |
| Fåskott      | Spelaren sprang runt baserna => Baseboll <br/> Spelaren slog ett ess => Tennis <br/> Spelaren slog en sexa => Cricket <br/> Spelaren gjorde en slam dunk => | Basket                  |
|               |                                                                                                                                                       |                             |

Lägg märke till att vi behövde ge den uttryckliga instruktionen (”Översätt till spanska”) vid nollskottspromptning, men att den härleds i exemplet med enskottspromptning. Exemplet med fåskott visar hur fler exempel gör att modeller kan dra mer precisa slutsatser utan ytterligare instruktioner.

### Promptsignaler

En annan teknik för att använda primärt innehåll är att ge _signaler_ i stället för exempel. I det här fallet ger vi modellen en knuff i rätt riktning genom att _inleda den_ med ett utdrag som återspeglar det önskade svarsformatet. Modellen ”följer sedan signalen” och fortsätter i samma stil.

| Antal signaler | Prompt (Inmatning)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Komplettering (Utdata)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter är den femte planeten från solen och den största i solsystemet. Den är en gasjätte med en massa som är en tusendel av solens, men två och en halv gånger större än alla de andra planeterna i solsystemet tillsammans. Jupiter är ett av de ljusstarkaste objekt som är synliga för blotta ögat på natthimlen och har varit känd för forntida civilisationer sedan tiden före den nedskrivna historien. <br/>**Sammanfatta detta**                                       | Jupiter är den största planeten i vårt solsystem och den femte från solen. Den är en gasjätte med en massa som är 1/tusendel av solens, men den är tyngre än alla de andra planeterna tillsammans. Forntida civilisationer har känt till Jupiter länge, och den är lätt att se på natthimlen. |
| 1              | Jupiter är den femte planeten från solen och den största i solsystemet. Den är en gasjätte med en massa som är en tusendel av solens, men två och en halv gånger större än alla de andra planeterna i solsystemet tillsammans. Jupiter är ett av de ljusstarkaste objekt som är synliga för blotta ögat på natthimlen och har varit känd för forntida civilisationer sedan tiden före den nedskrivna historien. <br/>**Sammanfatta detta** <br/> Det vi har lärt oss är att Jupiter | är den femte planeten från solen och den största i solsystemet. Den är en gasjätte med en massa som är en tusendel av solens, men två och en halv gånger större än alla de andra planeterna tillsammans. Den är lätt att se med blotta ögat och har varit känd sedan forntiden.                        |
| 2              | Jupiter är den femte planeten från solen och den största i solsystemet. Den är en gasjätte med en massa som är en tusendel av solens, men två och en halv gånger större än alla de andra planeterna i solsystemet tillsammans. Jupiter är ett av de ljusstarkaste objekt som är synliga för blotta ögat på natthimlen och har varit känd för forntida civilisationer sedan tiden före den nedskrivna historien. <br/>**Sammanfatta detta** <br/> De 3 viktigaste fakta vi har lärt oss:         | 1. Jupiter är den femte planeten från solen och den största i solsystemet. <br/> 2. Den är en gasjätte med en massa som är en tusendel av solens ...<br/> 3. Jupiter har varit synlig för blotta ögat sedan forntiden ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Promptmallar

En promptmall är ett _fördefinierat recept för en prompt_ som kan sparas och återanvändas vid behov för att skapa mer enhetliga användarupplevelser i stor skala. I sin enklaste form är den helt enkelt en samling promptexempel, till exempel [det här från OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) som innehåller både de interaktiva promptkomponenterna (användar- och systemmeddelanden) och det API-styrda begärandeformatet – för att stödja återanvändning.

I en mer komplex form, som i [det här exemplet från LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) innehåller den _platshållare_ som kan ersättas med data från olika källor (användarinmatning, systemkontext, externa datakällor osv.) för att skapa en prompt dynamiskt. På så sätt kan vi skapa ett bibliotek med återanvändbara prompter som kan användas för att skapa enhetliga användarupplevelser **programmatiskt** i stor skala.

Det verkliga värdet med mallar ligger slutligen i möjligheten att skapa och publicera _promptbibliotek_ för vertikala tillämpningsområden – där promptmallen nu är _optimerad_ för att återspegla applikationsspecifika sammanhang eller exempel som gör svaren mer relevanta och korrekta för den avsedda målgruppen. Ett utmärkt exempel på detta är [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) -arkivet, som samlar ett bibliotek med prompter för utbildningsområdet och lägger tonvikten på centrala mål som lektionsplanering, läroplansutformning, studiehandledning med mera.

## Stödjande innehåll

Om vi ser promptkonstruktion som bestående av en instruktion om (uppgiften) och ett (primärt innehåll), så är _sekundärt innehåll_ ungefär som ytterligare sammanhang som vi tillför för att **påverka resultatet på något sätt**. Det kan handla om inställningsparametrar, formateringsinstruktioner, ämnestaxonomier och annat som kan hjälpa modellen att _anpassa_ sitt svar så att det passar användarens önskemål eller förväntningar.

Till exempel: Med en kurskatalog med omfattande metadata (namn, beskrivning, nivå, metadatataggar, lärare osv.) om alla tillgängliga kurser i läroplanen:

- kan vi definiera en instruktion om att ”sammanfatta kurskatalogen för hösten 2023”
- kan vi använda det primära innehållet för att ge några exempel på önskat resultat
- kan vi använda det sekundära innehållet för att identifiera de 5 mest intressanta ”taggarna”.

Nu kan modellen ge en sammanfattning i det format som exemplen visar – men om ett resultat innehåller flera taggar kan den prioritera de 5 taggar som identifieras i det sekundära innehållet.

---

<!--
LESSON TEMPLATE:
Den här enheten bör behandla grundläggande koncept #1.
Förstärk konceptet med exempel och referenser.

KONCEPT #3:
Tekniker för promptutformning.
Vilka är några grundläggande tekniker för promptutformning?
Illustrera det med några övningar.
-->

## Bästa praxis för promptutformning

Nu när vi vet hur prompter kan _utformas_, kan vi börja fundera på hur vi ska _utforma_ dem så att de följer bästa praxis. Vi kan dela upp detta i två delar – att ha rätt _förhållningssätt_ och använda rätt _tekniker_.

### Förhållningssätt vid promptutformning

Promptutformning är en process som bygger på försök och misstag, så tänk på tre övergripande vägledande faktorer:

1. **Det är viktigt att förstå domänen.** Svarens noggrannhet och relevans beror på den _domän_ som applikationen eller användaren verkar inom. Använd din intuition och domänexpertis för att **anpassa teknikerna** ytterligare. Definiera till exempel _domänspecifika roller_ i dina systemprompter eller använd _domänspecifika mallar_ i dina användarprompter. Tillhandahåll kompletterande innehåll som speglar domänspecifika sammanhang, eller använd _domänspecifika ledtrådar och exempel_ för att vägleda modellen mot välbekanta användningsmönster.

2. **Det är viktigt att förstå modellen.** Vi vet att modeller till sin natur är stokastiska. Men modellimplementeringar kan också skilja sig åt när det gäller träningsdatauppsättningen de använder (förtränad kunskap), vilka funktioner de erbjuder (t.ex. via API eller SDK) och vilken typ av innehåll de är optimerade för (t.ex. kod kontra bilder kontra text). Förstå styrkorna och begränsningarna hos modellen du använder, och använd den kunskapen för att _prioritera uppgifter_ eller skapa _anpassade mallar_ som är optimerade för modellens funktioner.

3. **Det är viktigt att iterera och validera.** Modeller utvecklas snabbt, och det gör även teknikerna för promptutformning. Som domänexpert kan du ha annan kontext eller andra kriterier _för din_ specifika applikation, som kanske inte gäller för den bredare gemenskapen. Använd verktyg och tekniker för promptutformning för att få en flygande start på promptskapandet, iterera sedan och validera resultaten med hjälp av din egen intuition och domänexpertis. Dokumentera dina insikter och skapa en **kunskapsbas** (t.ex. promptbibliotek) som andra kan använda som en ny utgångspunkt för snabbare iterationer i framtiden.

## Bästa praxis

Nu ska vi titta på vanlig bästa praxis som rekommenderas av [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) och [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) -praktiker.

| Vad                              | Varför                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Utvärdera de senaste modellerna.       | Nya generationer av modeller har sannolikt förbättrade funktioner och högre kvalitet – men kan också medföra högre kostnader. Utvärdera effekten och fatta sedan beslut om migrering.                                                                                |
| Separera instruktioner och kontext   | Kontrollera om din modell/leverantör definierar _avgränsare_ för att tydligare skilja instruktioner från primärt och sekundärt innehåll. Det kan hjälpa modeller att vikta token mer korrekt.                                                         |
| Var specifik och tydlig             | Ange fler detaljer om önskad kontext, resultat, längd, format, stil osv. Det förbättrar både svarens kvalitet och konsekvens. Samla recept i återanvändbara mallar.                                                          |
| Var beskrivande och använd exempel      | Modeller kan svara bättre på ett ”visa och berätta”-upplägg. Börja med ett `zero-shot` upplägg där du ger modellen en instruktion (men inga exempel) och prova sedan `few-shot` som en förbättring att ge några exempel på det önskade resultatet. Använd analogier. |
| Använd ledtrådar för att komma igång med kompletteringar | Styr modellen mot ett önskat resultat genom att ge den några inledande ord eller fraser som den kan använda som utgångspunkt för svaret.                                                                                                               |
| Förstärk budskapet                       | Ibland kan du behöva upprepa dig för modellen. Ge instruktioner både före och efter huvudinnehållet, använd en instruktion och en ledtråd osv. Iterera och validera för att se vad som fungerar.                                                         |
| Ordningen spelar roll                     | Ordningen du presenterar informationen i kan påverka resultatet, även i inlärningsexemplen, på grund av recenseffekten. Prova olika alternativ för att se vad som fungerar bäst.                                                               |
| Ge modellen en utväg           | Ge modellen ett _reserv-_ svar som den kan ge om den av någon anledning inte kan slutföra uppgiften. Det kan minska risken för att modellen genererar falska eller påhittade svar.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Kom ihåg att, precis som med all bästa praxis, _resultaten kan variera_ beroende på modellen, uppgiften och domänen. Använd detta som utgångspunkt och iterera för att hitta det som fungerar bäst för dig. Utvärdera kontinuerligt din process för promptutformning på nytt när nya modeller och verktyg blir tillgängliga, med fokus på processens skalbarhet och svarens kvalitet.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Uppgift

Grattis! Du har kommit till slutet av lektionen! Nu är det dags att testa några av koncepten och teknikerna med verkliga exempel!

I uppgiften använder vi en Jupyter Notebook med övningar som du kan genomföra interaktivt. Du kan också utöka Notebook-filen med egna Markdown- och kodceller för att utforska idéer och tekniker på egen hand.

### Kom igång genom att skapa en egen fork av repot och sedan

- (Rekommenderas) Starta GitHub Codespaces
- (Alternativt) Klona repot till din lokala enhet och använd det med Docker Desktop
- (Alternativt) Öppna Notebook-filen i den Notebook-körmiljö du föredrar.

### Konfigurera sedan dina miljövariabler

- Kopiera `.env.copy` filen i repots rotkatalog till `.env` och fyll i `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` och `AZURE_OPENAI_DEPLOYMENT` värdena. Gå tillbaka till avsnittet [Learning Sandbox](#learning-sandbox) för att läsa mer om hur.

### Öppna sedan Jupyter Notebook-filen

- Välj körningskärna. Om du använder alternativ 1 eller 2 väljer du **Python (GenAI course)**, Python 3.14.11-kärnan som tillhandahålls av utvecklingscontainern.

Nu är allt klart för att köra övningarna. Observera att det inte finns några _rätta eller felaktiga_ svar här – det handlar bara om att utforska olika alternativ genom försök och misstag och bygga upp en intuition för vad som fungerar för en viss modell och applikationsdomän.

_Därför finns det inga kodlösningsavsnitt i den här lektionen. I stället innehåller Notebook-filen Markdown-celler med rubriken ”Min lösning:” som visar ett exempelresultat som referens._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Kunskapskontroll

Vilken av följande är en bra prompt som följer rimlig bästa praxis?

1. Visa mig en bild av en röd bil
2. Visa mig en bild av en röd Volvo XC90 parkerad vid en klippa i solnedgången
3. Visa mig en bild av en röd Volvo XC90

A: 2, det är den bästa prompten eftersom den ger detaljer om ”vad” och är specifik (det är inte vilken bil som helst, utan ett specifikt märke och en specifik modell) och den beskriver också den övergripande miljön. 3 är näst bäst eftersom den också innehåller många beskrivande detaljer.

## 🚀 Utmaning

Se om du kan använda tekniken med ”ledtrådar” i prompten: Fyll i meningen ”Visa mig en bild av en röd Volvo och ”. Vad svarar modellen, och hur skulle du förbättra prompten?

## Bra jobbat! Fortsätt lära dig

Vill du lära dig mer om olika koncept inom promptutformning? Gå till sidan för [fortsatt lärande](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) för att hitta fler bra resurser om ämnet.

Gå vidare till lektion 5, där vi tittar på [avancerade prompttekniker](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->