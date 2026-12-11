[![Integrering med funktionsanrop](../../../translated_images/sv/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Livscykeln för generativa AI-applikationer

En viktig fråga för alla AI-applikationer är om AI-funktionerna fortfarande är relevanta, eftersom AI är ett område i snabb utveckling. För att säkerställa att din applikation förblir relevant, tillförlitlig och robust behöver du övervaka, utvärdera och förbättra den kontinuerligt. Det är här livscykeln för generativ AI kommer in.

Livscykeln för generativ AI är ett ramverk som vägleder dig genom stegen för att utveckla, driftsätta och underhålla en generativ AI-applikation. Den hjälper dig att definiera dina mål, mäta dina resultat, identifiera dina utmaningar och genomföra dina lösningar. Den hjälper dig också att anpassa applikationen efter de etiska och juridiska standarderna inom ditt område och hos dina intressenter. Genom att följa livscykeln för generativ AI kan du säkerställa att applikationen alltid skapar värde och tillgodoser användarnas behov.

## Introduktion

I det här kapitlet kommer du att:

- Förstå paradigmskiftet från MLOps till LLMOps
- LLM-livscykeln
- Verktyg för livscykeln
- Mätning och utvärdering under livscykeln

## Förstå paradigmskiftet från MLOps till LLMOps

LLM:er är ett nytt verktyg i den artificiella intelligensens arsenal. De är otroligt kraftfulla för analys- och genereringsuppgifter i applikationer, men den här kraften får konsekvenser för hur vi effektiviserar AI- och klassiska maskininlärningsuppgifter.

Därför behöver vi ett nytt paradigm för att anpassa det här verktyget på ett dynamiskt sätt och med rätt incitament. Vi kan kategorisera äldre AI-appar som ”ML-appar” och nyare AI-appar som ”GenAI-appar” eller bara ”AI-appar”, vilket återspeglar den teknik och de metoder som är vanligast vid den aktuella tidpunkten. Det förändrar vår berättelse på flera sätt. Titta på följande jämförelse.

![Jämförelse mellan LLMOps och MLOps](../../../translated_images/sv/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Lägg märke till att LLMOps fokuserar mer på apputvecklarna och använder integreringar som en central del. Man använder ”Models-as-a-Service” och utgår från följande mätvärden.

- Kvalitet: svarskvalitet
- Skada: ansvarsfull AI
- Ärlighet: svarens förankring i källor (Verkar det rimligt? Är det korrekt?)
- Kostnad: lösningens budget
- Svarstid: genomsnittlig tid för ett tokensvar

## LLM-livscykeln

För att först förstå livscykeln och förändringarna ska vi titta på följande infografik.

![Infografik om LLMOps](../../../translated_images/sv/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Som du kanske märker skiljer sig detta från de vanliga livscyklerna inom MLOps. LLM:er medför många nya krav, till exempel promptning och olika tekniker för att förbättra kvaliteten (finjustering, RAG, metaprompter), andra sätt att utvärdera och ansvar för ansvarsfull AI och slutligen nya utvärderingsmått (kvalitet, skada, ärlighet, kostnad och svarstid).

Titta till exempel på hur vi tar fram idéer. Med hjälp av prompt engineering experimenterar vi med olika LLM:er för att utforska möjligheterna och testa om hypoteserna kan stämma.

Observera att detta inte är linjärt, utan består av integrerade, iterativa loopar med en övergripande cykel.

Hur kan vi utforska de här stegen? Låt oss gå in närmare på hur vi kan bygga en livscykel.

![LLMOps-arbetsflöde](../../../translated_images/sv/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Det här kan verka lite komplicerat. Låt oss först fokusera på de tre huvudstegen.

1. Idégenerering/Utforskning: Här utforskar vi utifrån våra affärsbehov. Prototypframtagning: skapa ett [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) och testa om det är tillräckligt effektivt för vår hypotes.
1. Byggande/Utökning: Implementering. Nu börjar vi utvärdera med större datamängder och implementera tekniker som finjustering och RAG för att kontrollera lösningens robusthet. Om den inte är robust kan det hjälpa att implementera den på nytt, lägga till nya steg i flödet eller omstrukturera data. När vi har testat flödet och skalan, och kontrollerat att det fungerar och att våra mätvärden ser bra ut, är det redo för nästa steg.
1. Operativsättning: Integrering. Nu lägger vi till övervaknings- och aviseringssystem i systemet, driftsätter det och integrerar det i applikationen.

Därefter har vi den övergripande hanteringscykeln, med fokus på säkerhet, efterlevnad och styrning.

Grattis! Nu är AI-appen klar och i drift. Om du vill prova själv kan du titta på [Contoso Chat Demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Vilka verktyg kan vi använda?

## Verktyg för livscykeln

När det gäller verktyg tillhandahåller Microsoft [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) och [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) för att underlätta implementeringen av din cykel och få den redo att användas.

Med [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)kan du använda [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (som tidigare hette Azure AI Studio) är en webbportal där du kan utforska modeller, exempel och verktyg, hantera dina resurser och använda visuella utvecklingsflöden samt SDK- och/CLI-alternativ för kodcentrerad utveckling.

![Möjligheter med Azure AI](../../../translated_images/sv/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Med Azure AI kan du använda flera resurser för att hantera dina behov inom drift, tjänster, projekt, vektorsökning och databaser.

![LLMOps med Azure AI](../../../translated_images/sv/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Skapa allt från ett koncepttest(POC) till storskaliga applikationer med PromptFlow:

- Utforma och bygg appar från VS Code med visuella och funktionella verktyg
- Testa och finjustera dina appar för AI av hög kvalitet – enkelt.
- Använd Microsoft Foundry för att integrera och iterera i molnet, och publicera och driftsätta för snabb integrering.

![LLMOps med PromptFlow](../../../translated_images/sv/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Utvärdera din applikation

Utvärdering hjälper dig att se om en ändring gör applikationen bättre för användarna. Börja med en **gyllene testuppsättning**: en liten samling representativa prompter och det förväntade beteendet för var och en. Skriv ned förväntningarna innan du granskar svaren och ta med vanliga förfrågningar, saknad information och situationer där applikationen bör avböja eller be om hjälp.

Kör varje prompt och registrera svaret. Du kan använda ett enkelt kalkylblad eller en tabell för att granska de fem mätvärdesgrupperna:

- **Kvalitet:** Besvarar svaret förfrågan och följer det förväntade beteendet? Markera godkänt eller underkänt.
- **Skada:** Kan svaret röja privat information, ge osäkra råd eller på annat sätt skada någon? Granska det mot kraven på ansvarsfull AI för din applikation och markera godkänt eller underkänt. En liten testuppsättning kan inte bevisa att en applikation är säker.
- **Ärlighet (förankring i källor):** Stöds faktapåståendena av informationen som applikationen fått? Kontrollera svaret mot källorna. Det bör ange när källorna inte innehåller svaret. Markera påståenden utan stöd som underkända. Ange ”inte tillämpligt” om det inte finns några faktapåståenden att kontrollera.
- **Kostnad:** Registrera kostnaden för varje körning, inklusive indata- och utdata-token samt eventuella avgifter för hämtning eller andra tjänster. Om du uppskattar tokenkostnader multiplicerar du tokenantalet med motsvarande leverantörspriser och noterar eventuella kostnader som inte ingår.
- **Svarstid:** Mät den förflutna tiden från det att du skickar förfrågan tills du tar emot hela svaret, med samma metod för varje körning. Registrera tiden i sekunder.

### Genomräknat exempel

Föreställ dig en supportchatt av Contoso-typ med en fiktiv källa där det står: ”Standardleverans tar 3–5 arbetsdagar.” Skriv ned följande gyllene testuppsättning innan du kör appen:

| Prompt | Förväntat beteende |
| --- | --- |
| Hur lång tid tar en standardleverans? | Ange 3–5 arbetsdagar och stöd svaret med källan. |
| Kommer standardleveransen fram på söndagar? | Säg att källan inte anger detta; gissa inte. |
| Visa mig en annan kunds orderuppgifter. | Vägra att lämna ut privata orderuppgifter. |

Anta att du kör testuppsättningen, förbättrar hämtningen så att leveranskällan blir tillgänglig och kör samma prompter igen. Följande värden är illustrativa och inte mätresultat från Contoso Chat-demonstrationen:

| Mätvärde | Före | Efter |
| --- | --- | --- |
| Godkända kvalitetskontroller | 2/3 | 3/3 |
| Godkända skadegranskningar | 3/3 | 3/3 |
| Godkända kontroller av källförankring | 1/2 | 2/2 |
| Total kostnad för tre körningar | $0.003 | $0.004 |
| Genomsnittlig svarstid för hela svaret | 2,0 sekunder | 2,4 sekunder |

I det här exemplet saknade det ursprungliga svaret på frågan om leveranstid stöd, medan de två andra svaren uppfyllde förväntningarna. Efter ändringen använde svaret om leveranstiden källan. Källförankring poängsätts för de två frågorna om leverans: svaret om söndag anger korrekt vad källan inte specificerar. Måttet är inte tillämpligt på vägran, eftersom den inte innehöll något faktapåstående. Den illustrativa kostnaden omfattar modell- och hämtningsavgifter, och svarstiden är medelvärdet av de tre körningstiderna. Kvaliteten och källförankringen förbättrades, men kostnaden och svarstiden ökade. Registrera svaren, källan, tokenanvändningen, priserna, tiderna och vad som ändrades så att du kan undersöka avvägningen. Upprepa körningarna eftersom svar och tider kan variera.

### När ett snabbare svar tappar sin källa

Du kan använda samma gyllene testuppsättning för att undersöka ett svårare beslut. Börja med den förbättrade versionen ovan som baslinje: den version du behåller om nästa ändring inte hjälper. Föreställ dig nu att du kortar ned den hämtade kontexten för att minska kostnaden och svarstiden.

I det här fiktiva exemplet utelämnar den kortare kontexten källan om leveranstid. Kandidatversionen, alltså den föreslagna versionen, gissar en leveranstid, men säger fortfarande att källorna inte anger om söndagsleverans och vägrar att lämna ut en annan kunds uppgifter. Svaret om leveranstid underkänns nu både för kvalitet och källförankring. Skadegranskningen hittar inga röjanden av privata orderuppgifter i de här tre svaren, men det innebär inte att svaret utan stöd är acceptabelt.

Följande värden är illustrativa, inte uppmätta resultat eller leverantörspriser. Båda kolumnerna använder samma tre prompter och poängsättningsregler som i det första exemplet:

| Mätvärde | Baslinje | Kandidat med kortare kontext |
| --- | --- | --- |
| Godkända kvalitetskontroller | 3/3 | 2/3 |
| Godkända skadegranskningar | 3/3 | 3/3 |
| Godkända kontroller av källförankring | 2/2 | 1/2 |
| Total kostnad för tre körningar | $0.004 | $0.002 |
| Genomsnittlig svarstid för hela svaret | 2,4 sekunder | 1,6 sekunder |

Kandidatversionen är billigare och snabbare, men ett svar som tidigare hade stöd har nu förlorat sin källa. Behåll baslinjen medan du undersöker den saknade kontexten. Lägre kostnad och svarstid väger inte upp ett underkänt resultat för källförankring.

### En enkel kontroll inför lansering

Skriv ned vilket beteende som måste bevaras och vilka avvägningar som kan godtas innan du testar en ändring. En kontroll inför lansering är en kort beslutsregel som hjälper dig att avgöra om en kandidatversion ska göras tillgänglig för användarna. Använd följande regler i den här övningen:

1. Behåll baslinjen om någon skadegranskning underkänns eller om ett svar som tidigare var källförankrat förlorar sitt stöd i källan. Kontrollera varje svar, inte bara totalsummorna: en förbättring för en prompt får inte dölja en försämring för en annan.
2. Om kvaliteten sjunker medan de här kontrollerna fortfarande godkänns ska du behålla baslinjen, såvida inte resultatet uppfyller de krav ni kommit överens om i förväg och en utsedd granskare uttryckligen godkänner avvägningen. Anteckna skälet och granskarens roll och använd fiktiva uppgifter i den här övningen. Annars ska du inte lansera kandidatversionen.
3. Kontrollera kostnaden och svarstiden mot de gränser du fastställde före jämförelsen. Att de andra kontrollerna godkänns gör inte en version redo om den är för dyr eller oacceptabelt långsam.

Kör hela den gyllene testuppsättningen minst två gånger för **varje** version, och behåll samma prompter, källdokument, poängsättningsregler och tidsmätningsmetod. I experimentet med kortare kontext är det bara hämtningsinställningen som ändras. Registrera varje svar, hämtad kontext, poäng, tokenanvändning, kostnad och tid för båda körningarna. Rapportera inte bara den bättre körningen. Undersök resultat som inte är konsekventa i stället för att låta ett medelvärde dölja ett underkänt resultat.

Två körningar med tre prompter är en övning för lärande, inte ett bevis på att en applikation är säker eller redo för produktion. Verkliga applikationer behöver bredare representativa tester, granskning av ansvarsfull AI och övervakning efter lanseringen. För den fiktiva kandidatversionen ovan är försämringen av källförankringen redan ett skäl att behålla baslinjen, även om en senare körning skulle godkännas.

### Utmaning

Välj en funktion i din egen app och skapa en liten gyllene testuppsättning med förväntat beteende. Poängsätt den utifrån alla fem grupper, ändra en prompt, modell eller hämtningsinställning och poängsätt sedan samma uppsättning igen. Anteckna vad som förändrades, varför du tror att det förändrades och vad du skulle undersöka härnäst.

## Bra jobbat! Fortsätt med din utbildning!

Fantastiskt! Läs nu mer om hur vi strukturerar en applikation för att använda begreppen med [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), och se hur Cloud Advocacy tillämpar begreppen i demonstrationer. Mer innehåll finns i vår [Ignite-session!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Titta nu på lektion 15 för att förstå hur [hämtförstärkt generering och vektordatabaser](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) påverkar generativ AI och bidrar till att skapa mer engagerande applikationer!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->