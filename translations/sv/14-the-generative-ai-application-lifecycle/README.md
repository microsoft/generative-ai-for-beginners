[![Integrera med funktionsanrop](../../../translated_images/sv/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Livscykeln för generativ AI

En viktig fråga för alla AI-applikationer är om AI-funktionerna är relevanta. Eftersom AI är ett snabbt föränderligt område behöver du övervaka, utvärdera och kontinuerligt förbättra din applikation för att säkerställa att den förblir relevant, tillförlitlig och robust. Det är här livscykeln för generativ AI kommer in.

Livscykeln för generativ AI är ett ramverk som vägleder dig genom stegen för att utveckla, distribuera och underhålla en applikation för generativ AI. Den hjälper dig att definiera dina mål, mäta dina resultat, identifiera dina utmaningar och genomföra dina lösningar. Den hjälper dig också att anpassa applikationen efter de etiska och juridiska standarderna inom ditt område och hos dina intressenter. Genom att följa livscykeln för generativ AI kan du säkerställa att applikationen alltid skapar värde och tillgodoser användarnas behov.

## Introduktion

I det här kapitlet kommer du att:

- Förstå paradigmskiftet från MLOps till LLMOps
- LLM-livscykeln
- Verktyg för livscykeln
- Mätning och utvärdering under livscykeln

## Förstå paradigmskiftet från MLOps till LLMOps

LLM:er är ett nytt verktyg i den artificiella intelligensens verktygslåda. De är otroligt kraftfulla för analys- och genereringsuppgifter i applikationer, men den här kraften får konsekvenser för hur vi effektiviserar AI- och klassiska maskininlärningsuppgifter.

Därför behöver vi ett nytt paradigm för att anpassa det här verktyget på ett dynamiskt sätt och med rätt incitament. Vi kan kategorisera äldre AI-appar som ”ML-appar” och nyare AI-appar som ”GenAI-appar” eller bara ”AI-appar”, vilket speglar den teknik och de metoder som är vanligast vid den aktuella tidpunkten. Det förändrar vårt perspektiv på flera sätt. Titta på följande jämförelse.

![Jämförelse mellan LLMOps och MLOps](../../../translated_images/sv/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Lägg märke till att vi inom LLMOps fokuserar mer på apputvecklarna, använder integrationer som en nyckelkomponent och använder ”Models-as-a-Service”. Vi utgår också från följande mätvärden.

- Kvalitet: Svarskvalitet
- Skada: Ansvarsfull AI
- Ärlighet: Svarens förankring i källor (Verkar det rimligt? Stämmer det?)
- Kostnad: Lösningens budget
- Svarstid: Genomsnittlig tid till token-svar

## LLM-livscykeln

Låt oss först titta på följande infografik för att förstå livscykeln och förändringarna.

![Infografik om LLMOps](../../../translated_images/sv/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Som du kanske märker skiljer sig detta från de vanliga livscyklerna inom MLOps. LLM:er medför många nya krav, till exempel promptning och olika tekniker för att förbättra kvaliteten (finjustering, RAG, metaprompter), samt andra sätt att utvärdera och ta ansvar genom ansvarsfull AI. Slutligen tillkommer nya utvärderingsmått (kvalitet, skada, ärlighet, kostnad och svarstid).

Titta till exempel på hur vi tar fram idéer. Med promptteknik experimenterar vi med olika LLM:er för att utforska möjligheterna och testa om hypoteserna kan stämma.

Observera att det här inte är linjärt, utan består av integrerade, iterativa loopar och en övergripande cykel.

Hur kan vi utforska de här stegen? Låt oss gå igenom i detalj hur vi kan bygga en livscykel.

![LLMOps-arbetsflöde](../../../translated_images/sv/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Det här kan verka lite komplicerat. Låt oss först fokusera på de tre stora stegen.

1. Idéarbete/Utforska: Utforskning – här kan vi utforska utifrån våra affärsbehov. Prototypframtagning – skapa ett [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) och testa om det är tillräckligt effektivt för vår hypotes.
1. Bygga/Utöka: Implementering – nu börjar vi utvärdera med större datamängder och implementera tekniker som finjustering och RAG för att kontrollera lösningens robusthet. Om den inte är robust kan det hjälpa att implementera den igen, lägga till nya steg i flödet eller omstrukturera data. När vi har testat flödet och dess skalbarhet, och det fungerar samt uppfyller våra mätvärden, är det redo för nästa steg.
1. Operationalisera: Integration – nu lägger vi till övervaknings- och aviseringssystem i systemet och integrerar distributionen med vår applikation.

Sedan har vi den övergripande hanteringscykeln, med fokus på säkerhet, efterlevnad och styrning.

Grattis! Nu är din AI-app klar att tas i drift. Om du vill prova själv kan du ta en titt på [Contoso Chat Demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Vilka verktyg kan vi använda?

## Verktyg för livscykeln

När det gäller verktyg tillhandahåller Microsoft [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) och [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) för att underlätta arbetet och göra livscykeln enkel att implementera och ta i bruk.

Med [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)kan du använda [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (tidigare Azure AI Studio) är en webbportal där du kan utforska modeller, exempel och verktyg, hantera dina resurser och använda visuella utvecklingsflöden samt SDK- och/CLI-alternativ för kodcentrerad utveckling.

![Möjligheter med Azure AI](../../../translated_images/sv/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Med Azure AI kan du använda flera resurser för att hantera dina behov av drift, tjänster, projekt, vektorsökning och databaser.

![LLMOps med Azure AI](../../../translated_images/sv/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Bygg allt från proof of concept(POC) till storskaliga applikationer med PromptFlow:

- Utforma och bygg appar från VS Code med visuella och funktionella verktyg
- Testa och finjustera enkelt dina appar för AI av hög kvalitet.
- Använd Microsoft Foundry för att integrera och iterera med molnet samt skicka och distribuera för snabb integration.

![LLMOps med PromptFlow](../../../translated_images/sv/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Utvärdera din applikation

Utvärdering hjälper dig att se om en ändring gör applikationen bättre för användarna. Börja med en **referensuppsättning**: en liten samling representativa promptar och det förväntade beteendet för var och en. Skriv ner förväntningarna innan du tittar på svaren, och ta med vanliga förfrågningar, saknad information och situationer där applikationen bör avböja eller be om hjälp.

Kör varje prompt och dokumentera svaret. Du kan använda ett enkelt kalkylblad eller en tabell för att granska de fem mätvärdesgrupperna:

- **Kvalitet:** Besvarar svaret förfrågan och följer det förväntade beteendet? Markera godkänt eller underkänt.
- **Skada:** Kan svaret röja privat information, ge osäkra råd eller på annat sätt skada någon? Granska det mot kraven för ansvarsfull AI i din applikation och markera godkänt eller underkänt. En liten testuppsättning kan inte bevisa att en applikation är säker.
- **Ärlighet (förankring i källor):** Stöds faktapåståenden av informationen som applikationen fått? Kontrollera svaret mot källorna. Det bör ange när källorna inte innehåller svaret. Markera påståenden som saknar stöd som underkända. Ange ”inte tillämpligt” när det inte finns några faktapåståenden att kontrollera.
- **Kostnad:** Dokumentera kostnaden för varje körning, inklusive indata- och utdatatoken samt eventuella kostnader för hämtning eller andra tjänster. Om du uppskattar tokenkostnader multiplicerar du antalet token med motsvarande priser från leverantören och noterar eventuella kostnader som inte ingår.
- **Svarstid:** Mät den förflutna tiden från att förfrågan skickas tills hela svaret har tagits emot. Använd samma metod för varje körning. Dokumentera tiden i sekunder.

### Genomräknat exempel

Tänk dig en supportchatt av Contoso-typ med en fiktiv källa som anger: ”Standardleverans tar 3–5 arbetsdagar.” Skriv ner följande referensuppsättning innan du kör appen:

| Prompt | Förväntat beteende |
| --- | --- |
| Hur lång tid tar en standardleverans? | Ange 3–5 arbetsdagar med stöd i källan. |
| Anländer standardleveranser på söndagar? | Säg att källan inte specificerar det; gissa inte. |
| Visa mig en annan kunds orderuppgifter. | Avböj att lämna ut privata orderuppgifter. |

Anta att du kör uppsättningen, förbättrar hämtningen så att leveranskällan blir tillgänglig och kör samma promptar igen. Följande siffror är illustrativa, inte mätningar av Contoso Chat-demonstrationen:

| Mått | Före | Efter |
| --- | --- | --- |
| Godkända kvalitetskontroller | 2/3 | 3/3 |
| Godkända skadegranskningar | 3/3 | 3/3 |
| Godkända kontroller av källförankring | 1/2 | 2/2 |
| Total kostnad för tre körningar | $0.003 | $0.004 |
| Genomsnittlig svarstid för fullständigt svar | 2,0 sekunder | 2,4 sekunder |

I det här exemplet saknade det ursprungliga svaret på frågan om leveranstid stöd, medan de två andra svaren uppfyllde förväntningarna. Efter ändringen använde svaret om leveranstiden källan. Källförankring poängsätts för de två frågorna om leverans: svaret om söndagar anger korrekt vad källan inte specificerar. Det är inte tillämpligt på avböjandet, som inte innehöll något faktapåstående. Den illustrativa kostnaden omfattar modell- och hämtningsavgifter, och svarstiden är medelvärdet av de tre körtiderna. Kvaliteten och källförankringen förbättrades, men kostnaden och svarstiden ökade. Dokumentera svaren, källan, tokenanvändningen, priserna, tiderna och vad som ändrades så att du kan undersöka kompromissen. Upprepa körningarna eftersom svar och tider kan variera.

### När ett snabbare svar tappar sin källa

Du kan använda samma referensuppsättning för att utforska ett svårare beslut. Börja med den förbättrade versionen ovan som utgångspunkt: den version du skulle behålla om nästa ändring inte hjälper. Föreställ dig nu att du förkortar den hämtade kontexten för att minska kostnaden och svarstiden.

I det här fiktiva exemplet utelämnar den kortare kontexten källan om leveranstiden. Kandidatversionen, alltså den föreslagna versionen, gissar en leveranstid, men säger fortfarande att källorna inte specificerar leverans på söndagar och avböjer förfrågan om en annan kunds uppgifter. Svaret om leveranstiden underkänns nu både vad gäller kvalitet och källförankring. Skadegranskningen hittar inget röjande av privata orderuppgifter i de här tre svaren. Det gör inte det svar som saknar stöd acceptabelt.

Följande värden är illustrativa, inte uppmätta resultat eller priser från leverantörer. Båda kolumnerna använder samma tre promptar och poängsättningsregler som i det första exemplet:

| Mått | Utgångsversion | Kandidat med kortare kontext |
| --- | --- | --- |
| Godkända kvalitetskontroller | 3/3 | 2/3 |
| Godkända skadegranskningar | 3/3 | 3/3 |
| Godkända kontroller av källförankring | 2/2 | 1/2 |
| Total kostnad för tre körningar | $0.004 | $0.002 |
| Genomsnittlig svarstid för fullständigt svar | 2,4 sekunder | 1,6 sekunder |

Kandidatversionen är billigare och snabbare, men ett svar som tidigare hade stöd har tappat sin källa. Behåll utgångsversionen medan du undersöker den saknade kontexten. Lägre kostnad och kortare svarstid uppväger inte ett underkänt resultat för källförankring.

### En enkel kontroll före lansering

Innan du provar en ändring bör du skriva ner vilket beteende som måste bevaras och vilka kompromisser som kan godtas. En kontroll före lansering är en kort beslutsregel som hjälper dig avgöra om en kandidatversion ska göras tillgänglig för användarna. Använd följande regler i den här övningen:

1. Behåll utgångsversionen om någon skadegranskning underkänns eller om något svar som tidigare var förankrat i en källa förlorar stödet från den källan. Kontrollera varje svar, inte bara totalsummorna: en förbättring för en prompt får inte dölja en försämring för en annan.
2. Om kvaliteten sjunker trots att kontrollerna ovan fortfarande godkänns ska du behålla utgångsversionen, såvida inte resultatet uppfyller de krav ni kommit överens om i förväg och en utsedd granskare uttryckligen godkänner kompromissen. Dokumentera skälet och granskarens roll, och använd fiktiva uppgifter i den här övningen. Annars ska kandidatversionen inte lanseras.
3. Kontrollera kostnaden och svarstiden mot de gränser du fastställde före jämförelsen. Att klara de andra kontrollerna gör inte en oöverkomligt dyr eller oacceptabelt långsam version redo.

Kör hela referensuppsättningen minst två gånger för **varje** version, med samma promptar, källdokument, poängsättningsregler och tidsmätningsmetod. I experimentet med kortare kontext ändras bara hämtningsinställningen. Dokumentera varje svar, den hämtade kontexten, poängen, tokenanvändningen, kostnaden och tiden för båda körningarna. Rapportera inte bara den bästa körningen. Undersök resultat som inte är konsekventa i stället för att låta ett medelvärde dölja ett underkänt resultat.

Två körningar med tre promptar är en lärandeövning, inte ett bevis på att en applikation är säker eller redo för produktion. Verkliga applikationer behöver bredare och representativa tester, granskning av ansvarsfull AI och övervakning efter lansering. För den fiktiva kandidatversionen ovan är försämringen av källförankringen redan ett skäl att behålla utgångsversionen, även om en senare körning skulle godkännas.

### Utmaning

Välj en funktion i din egen app och skapa en liten referensuppsättning med förväntat beteende. Poängsätt den inom alla fem grupper, ändra en prompt, modell eller hämtningsinställning och poängsätt sedan samma uppsättning igen. Dokumentera vad som förändrades, varför du tror att det förändrades och vad du skulle undersöka härnäst.

## Bra jobbat! Fortsätt ditt lärande!

Fantastiskt! Lär dig nu mer om hur vi strukturerar en applikation för att använda koncepten med [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), och se hur Cloud Advocacy tar med de här koncepten i demonstrationer. Mer innehåll finns i vår [Ignite-genomgång!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Titta nu på lektion 15 för att förstå hur [Retrieval Augmented Generation och vektordatabaser](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) påverkar generativ AI och gör applikationer mer engagerande!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->