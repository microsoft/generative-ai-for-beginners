# Ramverk för neurala nätverk

Som vi redan har lärt oss behöver vi göra två saker för att kunna träna neurala nätverk effektivt:

* Utföra operationer på tensorer, t.ex. multiplicera, addera och beräkna vissa funktioner som sigmoid eller softmax
* Beräkna gradienter för alla uttryck för att kunna utföra optimering med gradientnedstigning



Även om `numpy` biblioteket kan hantera den första delen behöver vi någon mekanism för att beräkna gradienter. I ramverket som vi utvecklade i föregående avsnitt var vi tvungna att manuellt programmera alla derivatafunktioner i `backward` metoden, som utför backpropagation. Helst bör ett ramverk ge oss möjlighet att beräkna gradienter för *vilket uttryck som helst* som vi kan definiera.

En annan viktig sak är att kunna utföra beräkningar på GPU eller andra specialiserade beräkningsenheter, till exempel TPU. Träning av djupa neurala nätverk kräver *många* beräkningar, och det är mycket viktigt att kunna parallellisera dem på GPU:er.

> ✅ Termen ”parallellisera” betyder att fördela beräkningarna över flera enheter.

För närvarande är de två populäraste ramverken för neurala nätverk TensorFlow och PyTorch. Båda har ett lågnivå-API för att arbeta med tensorer på både CPU och GPU. Utöver lågnivå-API:et finns det även API:er på högre nivå, som heter Keras respektive PyTorch Lightning.

Lågnivå-API | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
API på hög nivå| Keras| PyTorch

**Lågnivå-API:erna** i båda ramverken gör det möjligt att skapa så kallade **beräkningsgrafer**. Den här grafen beskriver hur utdata beräknas (vanligtvis förlustfunktionen) med givna indataparametrar, och kan skickas för beräkning på GPU om en sådan finns tillgänglig. Det finns funktioner för att derivera den här beräkningsgrafen och beräkna gradienter, som sedan kan användas för att optimera modellparametrar.

**API:er på hög nivå** betraktar i stort sett neurala nätverk som en **sekvens av lager**, och gör det mycket enklare att konstruera de flesta neurala nätverk. För att träna modellen behöver man vanligtvis förbereda data och sedan anropa en `fit` funktion som utför arbetet.

API:et på hög nivå gör att du snabbt kan konstruera typiska neurala nätverk utan att behöva bekymra dig om många detaljer. Samtidigt ger lågnivå-API:et mycket större kontroll över träningsprocessen, vilket gör att det används mycket inom forskning när man arbetar med nya arkitekturer för neurala nätverk.

Det är också viktigt att förstå att du kan använda båda API:erna tillsammans. Du kan till exempel utveckla en egen arkitektur för nätverkslager med lågnivå-API:et och sedan använda den i ett större nätverk som konstrueras och tränas med API:et på hög nivå. Eller så kan du definiera ett nätverk med API:et på hög nivå som en sekvens av lager och sedan använda en egen träningsloop på låg nivå för att utföra optimeringen. Båda API:erna använder samma grundläggande begrepp och är utformade för att fungera bra tillsammans.

## Inlärning

I den här kursen erbjuder vi det mesta av innehållet både för PyTorch och TensorFlow. Du kan välja det ramverk du föredrar och bara gå igenom motsvarande anteckningsböcker. Om du är osäker på vilket ramverk du ska välja kan du läsa diskussioner på internet om **PyTorch kontra TensorFlow**. Du kan också titta på båda ramverken för att få en bättre förståelse.

Där det är möjligt använder vi API:er på hög nivå för enkelhetens skull. Vi anser dock att det är viktigt att förstå hur neurala nätverk fungerar från grunden, så i början arbetar vi med lågnivå-API:et och tensorer. Om du däremot vill komma igång snabbt och inte vill lägga mycket tid på att lära dig de här detaljerna kan du hoppa över dem och gå direkt till anteckningsböckerna om API:er på hög nivå.

## ✍️ Övningar: Ramverk

Fortsätt lära dig i följande anteckningsböcker:

Lågnivå-API | Anteckningsbok för TensorFlow+Keras | PyTorch
--------------|-------------------------------------|--------------------------------
API på hög nivå| Keras | *PyTorch Lightning*

När vi har gått igenom ramverken ska vi repetera begreppet överanpassning.

# Överanpassning

Överanpassning är ett oerhört viktigt begrepp inom maskininlärning, och det är mycket viktigt att förstå det rätt!

Betrakta följande problem: att approximera 5 punkter (som representeras av `x` i graferna nedan):

!linjär | överanpassad
-------------------------|--------------------------
**Linjär modell, 2 parametrar** | **Icke-linjär modell, 7 parametrar**
Träningsfel = 5.3 | Träningsfel = 0
Valideringsfel = 5.1 | Valideringsfel = 20

* Till vänster ser vi en bra approximation med en rät linje. Eftersom antalet parametrar är lagom stort fångar modellen upp det bakomliggande mönstret i punktfördelningen på rätt sätt.
* Till höger är modellen för kraftfull. Eftersom vi bara har 5 punkter och modellen har 7 parametrar kan den anpassa sig så att den går genom alla punkter, vilket ger ett träningsfel på 0. Det hindrar dock modellen från att förstå det korrekta mönstret bakom data, och därför är valideringsfelet mycket högt.

Det är mycket viktigt att hitta rätt balans mellan modellens komplexitet (antalet parametrar) och antalet tränings exempel.

## Varför överanpassning uppstår

  * För lite träningsdata
  * Alltför kraftfull modell
  * För mycket brus i indata

## Så upptäcker du överanpassning

Som du kan se i grafen ovan kan överanpassning upptäckas genom ett mycket lågt träningsfel och ett högt valideringsfel. Normalt ser vi under träningen att både träningsfelet och valideringsfelet börjar minska, och att valideringsfelet sedan vid någon tidpunkt kan sluta minska och börja öka. Det är ett tecken på överanpassning och en indikation på att vi förmodligen bör stoppa träningen här (eller åtminstone spara en ögonblicksbild av modellen).

överanpassning

## Så förebygger du överanpassning

Om du ser att överanpassning uppstår kan du göra något av följande:

 * Öka mängden träningsdata
 * Minska modellens komplexitet
 * Använd någon regulariseringsteknik, till exempel Dropout, som vi tar upp senare.

## Överanpassning och avvägningen mellan bias och varians

Överanpassning är egentligen ett exempel på ett mer generellt problem inom statistik, som kallas avvägningen mellan bias och varians. Om vi undersöker de möjliga felkällorna i vår modell kan vi se två typer av fel:

* **Biasfel** uppstår när vår algoritm inte kan fånga sambandet i träningsdata på rätt sätt. Det kan bero på att vår modell inte är tillräckligt kraftfull (**underanpassning**).
* **Variansfel**, uppstår när modellen approximerar brus i indata i stället för meningsfulla samband (**överanpassning**).

Under träningen minskar biasfelet (när modellen lär sig att approximera data), medan variansfelet ökar. Det är viktigt att stoppa träningen – antingen manuellt (när vi upptäcker överanpassning) eller automatiskt (genom att införa regularisering) – för att förebygga överanpassning.

## Sammanfattning

I den här lektionen har du lärt dig om skillnaderna mellan de olika API:erna för de två populäraste AI-ramverken, TensorFlow och PyTorch. Dessutom har du lärt dig om ett mycket viktigt ämne: överanpassning.

## 🚀 Utmaning

I de tillhörande anteckningsböckerna finns det ”uppgifter” längst ned. Gå igenom anteckningsböckerna och slutför uppgifterna.

## Repetition och självstudier

Ta reda på mer om följande ämnen:

- TensorFlow
- PyTorch
- Överanpassning

Ställ dig själv följande frågor:

- Vad är skillnaden mellan TensorFlow och PyTorch?
- Vad är skillnaden mellan överanpassning och underanpassning?

## Uppgift

I den här laborationen ska du lösa två klassificeringsproblem med helt anslutna nätverk med ett respektive flera lager, med hjälp av PyTorch eller TensorFlow.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->