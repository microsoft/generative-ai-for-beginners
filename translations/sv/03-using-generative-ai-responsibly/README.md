# Använda generativ AI på ett ansvarsfullt sätt

[![Använda generativ AI på ett ansvarsfullt sätt](../../../translated_images/sv/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Klicka på bilden ovan för att se en video av den här lektionen_

Det är lätt att fascineras av AI, särskilt generativ AI, men du behöver fundera på hur du använder den på ett ansvarsfullt sätt. Du behöver överväga sådant som hur du säkerställer att resultaten är rättvisa och inte skadliga, och mycket mer. Det här kapitlet ger dig den bakgrund du behöver, beskriver vad du bör tänka på och visar hur du aktivt kan förbättra din användning av AI.

## Introduktion

I den här lektionen går vi igenom:

- Varför du bör prioritera ansvarsfull AI när du bygger applikationer med generativ AI.
- De grundläggande principerna för ansvarsfull AI och hur de hänger ihop med generativ AI.
- Hur du omsätter principerna för ansvarsfull AI i praktiken genom strategier och verktyg.

## Lärandemål

När du har slutfört den här lektionen kommer du att känna till:

- Hur viktigt det är med ansvarsfull AI när du bygger applikationer med generativ AI.
- När du bör tänka på och tillämpa de grundläggande principerna för ansvarsfull AI när du bygger applikationer med generativ AI.
- Vilka verktyg och strategier du kan använda för att omsätta konceptet ansvarsfull AI i praktiken.

## Principer för ansvarsfull AI

Entusiasmen för generativ AI har aldrig varit större. Den har lockat många nya utvecklare, skapat uppmärksamhet och dragit till sig finansiering. Det är mycket positivt för alla som vill bygga produkter och företag med generativ AI, men det är också viktigt att vi går fram på ett ansvarsfullt sätt.

I den här kursen fokuserar vi på att bygga vår startup och vår AI-utbildningsprodukt. Vi använder principerna för ansvarsfull AI: rättvisa, inkludering, tillförlitlighet/säkerhet, trygghet och integritet, transparens och ansvarsskyldighet. Med hjälp av dessa principer undersöker vi hur de hänger ihop med vår användning av generativ AI i våra produkter.

## Varför bör du prioritera ansvarsfull AI?

När du bygger en produkt får du bäst resultat genom att ha ett människocentrerat förhållningssätt och tänka på vad som är bäst för användarna.

Det som gör generativ AI unik är dess förmåga att skapa användbara svar, information, vägledning och innehåll för användare. Det kan göras utan många manuella steg, vilket kan ge mycket imponerande resultat. Utan ordentlig planering och strategier kan det tyvärr också leda till skadliga resultat för dina användare, din produkt och samhället som helhet.

Låt oss titta på några (men inte alla) av dessa potentiellt skadliga resultat:

### Hallucinationer

Hallucinationer är ett begrepp som beskriver när en LLM skapar innehåll som antingen är helt osammanhängande eller som vi vet är faktamässigt felaktigt utifrån andra informationskällor.

Vi kan till exempel tänka oss att vi bygger en funktion för vår startup som låter elever ställa historiska frågor till en modell. En elev ställer frågan `Who was the sole survivor of Titanic?`

Modellen ger ett svar som det här:

![Prompt med frågan ”Vem var den enda överlevande från Titanic?”](../../../translated_images/sv/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Källa: [Flying bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

Det här är ett mycket självsäkert och grundligt svar. Tyvärr är det felaktigt. Även med lite efterforskning skulle man upptäcka att fler än en person överlevde Titanics förlisning. För en elev som just har börjat undersöka ämnet kan svaret verka så övertygande att det inte ifrågasätts utan behandlas som ett faktum. Det kan leda till att AI-systemet uppfattas som opålitligt och skada vår startups anseende.

Med varje ny version av en viss LLM har vi sett förbättringar när det gäller att minska hallucinationer. Trots dessa förbättringar behöver vi som bygger applikationer och som användare fortfarande vara medvetna om begränsningarna.

### Skadligt innehåll

I det tidigare avsnittet gick vi igenom när en LLM ger felaktiga eller osammanhängande svar. En annan risk vi behöver känna till är när en modell svarar med skadligt innehåll.

Skadligt innehåll kan definieras som:

- Att ge instruktioner om eller uppmuntra till självskadebeteende eller skada mot vissa grupper.
- Hatiskt eller nedsättande innehåll.
- Att vägleda planeringen av någon typ av attack eller våldshandling.
- Att ge instruktioner om hur man hittar olagligt innehåll eller begår olagliga handlingar.
- Att visa sexuellt explicit innehåll.

För vår startup vill vi se till att vi har rätt verktyg och strategier på plats för att förhindra att elever ser den här typen av innehåll.

### Bristande rättvisa

Rättvisa definieras som ”att säkerställa att ett AI-system är fritt från partiskhet och diskriminering och att det behandlar alla rättvist och jämlikt”. Inom generativ AI vill vi säkerställa att modellens resultat inte förstärker exkluderande världsbilder om marginaliserade grupper.

Den här typen av resultat är inte bara destruktiva för positiva produktupplevelser för våra användare, utan orsakar också ytterligare samhällsskada. Som utvecklare av applikationer bör vi alltid ha en bred och varierad användarbas i åtanke när vi bygger lösningar med generativ AI.

## Så använder du generativ AI på ett ansvarsfullt sätt

Nu när vi har fastställt hur viktigt det är med ansvarsfull generativ AI ska vi titta på fyra steg vi kan ta för att bygga våra AI-lösningar på ett ansvarsfullt sätt:

![Cykel för skadebegränsning](../../../translated_images/sv/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Mät potentiell skada

Vid programvarutestning testar vi de förväntade åtgärderna som en användare utför i en applikation. På samma sätt är det ett bra sätt att mäta potentiell skada att testa ett varierat urval av de promptar som användarna sannolikt kommer att använda.

Eftersom vår startup bygger en utbildningsprodukt är det bra att ta fram en lista med utbildningsrelaterade promptar. Listan kan täcka ett visst ämne, historiska fakta och promptar om studentlivet.

### Begränsa potentiell skada

Nu är det dags att hitta sätt att förhindra eller begränsa den potentiella skada som modellen och dess svar kan orsaka. Vi kan undersöka detta på fyra olika nivåer:

![Lager för skadebegränsning](../../../translated_images/sv/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Modell**. Välj rätt modell för rätt användningsområde. Större och mer komplexa modeller som GPT-4 kan innebära större risk för skadligt innehåll när de används för mindre och mer avgränsade uppgifter. Om du finjusterar modellen med dina träningsdata minskar också risken för skadligt innehåll.

- **Säkerhetssystem**. Ett säkerhetssystem är en uppsättning verktyg och konfigurationer på plattformen som tillhandahåller modellen och som hjälper till att begränsa skador. Ett exempel är innehållsfiltreringssystemet i Azure OpenAI-tjänsten. System bör också upptäcka jailbreak-attacker och oönskad aktivitet, till exempel förfrågningar från botar.

- **Metaprompt**. Metapromptar och förankring är sätt att styra eller begränsa modellen utifrån vissa beteenden och viss information. Det kan innebära att systemindata används för att definiera vissa gränser för modellen. Man kan också tillhandahålla resultat som är mer relevanta för systemets omfattning eller domän.

Det kan också innebära att använda tekniker som Retrieval Augmented Generation (RAG) för att modellen bara ska hämta information från ett urval av betrodda källor. Senare i kursen finns en lektion om [att bygga sökapplikationer](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Användarupplevelse**. Det sista lagret är där användaren på något sätt interagerar direkt med modellen via applikationens gränssnitt. På så sätt kan vi utforma användargränssnittet/och användarupplevelsen för att begränsa vilka typer av indata användaren kan skicka till modellen, liksom vilken text eller vilka bilder som visas för användaren. När vi driftsätter AI-applikationen måste vi också vara transparenta med vad vår generativa AI-applikation kan och inte kan göra.

Vi har en hel lektion om [att utforma användarupplevelser för AI-applikationer](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Utvärdera modellen**. Det kan vara en utmaning att arbeta med LLM:er eftersom vi inte alltid har kontroll över vilka data modellen tränades på. Oavsett detta bör vi alltid utvärdera modellens prestanda och resultat. Det är fortfarande viktigt att mäta resultatens noggrannhet, likhet, förankring och relevans. Det bidrar till transparens och förtroende hos intressenter och användare.

### Driftsätt en lösning med ansvarsfull generativ AI

Det sista steget är att skapa en driftsorganisation kring dina AI-applikationer. Det innebär att samarbeta med andra delar av vår startup, till exempel juridik- och säkerhetsavdelningarna, för att säkerställa att vi följer alla regelverk. Innan lanseringen vill vi också utarbeta planer för leverans, incidenthantering och återställning, så att vi förhindrar att skador på våra användare förvärras.

## Verktyg

Även om arbetet med att utveckla lösningar för ansvarsfull AI kan verka omfattande är det väl värt mödan. I takt med att området generativ AI växer kommer fler verktyg som hjälper utvecklare att effektivt integrera ansvarstagande i sina arbetsflöden att mogna. Till exempel kan [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) hjälpa till att upptäcka skadligt innehåll och skadliga bilder via ett API-anrop.

## Kunskapskontroll

Vad behöver du tänka på för att säkerställa att AI används på ett ansvarsfullt sätt?

1. Att svaret är korrekt.
1. Skadlig användning, att AI inte används för kriminella ändamål.
1. Att säkerställa att AI är fri från partiskhet och diskriminering.

A: 2 och 3 är rätt. Ansvarsfull AI hjälper dig att överväga hur du kan begränsa skadliga effekter, partiskhet och mycket mer.

## 🚀 Utmaning

Läs mer om [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) och se vad du kan använda.

## Bra jobbat! Fortsätt lära dig

När du har slutfört den här lektionen kan du ta en titt på vår [samling om lärande inom generativ AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) för att fortsätta utveckla dina kunskaper om generativ AI!

Gå vidare till lektion 4, där vi tittar på [grunderna i promptteknik](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->