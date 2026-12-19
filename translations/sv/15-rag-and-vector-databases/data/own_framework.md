# Introduktion till neurala nätverk. Perceptron med flera lager

I föregående avsnitt lärde du dig om den enklaste neurala nätverksmodellen – perceptronen med ett lager, en linjär modell för klassificering i två klasser.

I det här avsnittet utökar vi modellen till ett mer flexibelt ramverk som gör det möjligt att:

* utföra **klassificering i flera klasser** utöver klassificering i två klasser
* lösa **regressionsproblem** utöver klassificering
* separera klasser som inte är linjärt separerbara

Vi utvecklar också ett eget modulärt ramverk i Python som gör det möjligt att konstruera olika arkitekturer för neurala nätverk.

## Formalisering av maskininlärning

Låt oss börja med att formalisera problemet inom maskininlärning. Anta att vi har en träningsdatauppsättning **X** med etiketter **Y**, och att vi behöver bygga en modell *f* som gör så korrekta förutsägelser som möjligt. Förutsägelsernas kvalitet mäts med **förlustfunktionen** &lagran;. Följande förlustfunktioner används ofta:

* För regressionsproblem, när vi behöver förutsäga ett tal, kan vi använda **absolutfel** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, eller **kvadratfel** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* För klassificering använder vi **0–1-förlust** (som i princip är samma sak som **noggrannheten** hos modellen), eller **logistisk förlust**.

För en perceptron med ett lager definierades funktionen *f* som en linjär funktion *f(x)=wx+b* (där *w* är viktmatrisen, *x* är vektorn med indatans egenskaper och *b* är biasvektorn). För olika arkitekturer för neurala nätverk kan den här funktionen ha en mer komplex form.

> Vid klassificering är det ofta önskvärt att nätverket ger sannolikheter för de motsvarande klasserna som utdata. För att omvandla godtyckliga tal till sannolikheter (t.ex. för att normalisera utdata)använder vi ofta **softmax** funktionen &sigma;, och funktionen *f* blir *f(x)=&sigma;(wx+b)*

I definitionen av *f* ovan, *w* och *b* kallas **parametrar** &theta;=⟨*w,b*⟩. Givet datauppsättningen ⟨**X**,**Y**⟩, kan vi beräkna ett totalt fel för hela datauppsättningen som en funktion av parametrarna &theta;.

> ✅ **Målet med träning av neurala nätverk är att minimera felet genom att variera parametrarna &theta;**

## Gradientnedstigningsoptimering

Det finns en välkänd metod för funktionsoptimering som kallas **gradientnedstigning**. Tanken är att vi kan beräkna en derivata (i flerdimensionella fall kallad **gradient**) av förlustfunktionen med avseende på parametrarna och variera parametrarna på ett sådant sätt att felet minskar. Detta kan formaliseras på följande sätt:

* Initiera parametrarna med några slumpmässiga värden w<sup>(0)</sup>, b<sup>(0)</sup>
* Upprepa följande steg många gånger:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Under träningen ska optimeringsstegen beräknas med hänsyn till hela datauppsättningen (kom ihåg att förlusten beräknas som en summa över alla tränings exempel). I praktiken använder vi dock små delar av datauppsättningen som kallas **minibatcher**, och beräknar gradienter baserat på en delmängd av data. Eftersom delmängden väljs slumpmässigt varje gång kallas metoden **stokastisk gradientnedstigning** (SGD).

## Perceptroner med flera lager och bakåtpropagering

Som vi har sett ovan kan ett nätverk med ett lager klassificera linjärt separerbara klasser. För att bygga en mer uttrycksfull modell kan vi kombinera flera lager i nätverket. Matematiskt innebär det att funktionen *f* får en mer komplex form och beräknas i flera steg:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Här, &alpha; är en **olinjär aktiveringsfunktion**, &sigma; är en softmaxfunktion, och parametrarna &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Gradientnedstigningsalgoritmen förblir densamma, men det blir svårare att beräkna gradienter. Med hjälp av kedjeregeln kan vi beräkna derivatorna så här:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Kedjeregeln används för att beräkna derivatorna av förlustfunktionen med avseende på parametrarna.

Observera att den vänstraste delen av alla dessa uttryck är densamma, så vi kan effektivt beräkna derivatorna med början vid förlustfunktionen och gå ”bakåt” genom beräkningsgrafen. Därför kallas träningsmetoden för en perceptron med flera lager **bakåtpropagering**, eller ”backprop”.



> TODO: bildhänvisning

> ✅ Vi går igenom backprop mycket mer ingående i vårt notebook-exempel.  

## Slutsats

I den här lektionen har vi byggt ett eget bibliotek för neurala nätverk och använt det för en enkel tvådimensionell klassificeringsuppgift.

## 🚀 Utmaning

I den tillhörande notebooken implementerar du ett eget ramverk för att bygga och träna perceptroner med flera lager. Du får se i detalj hur moderna neurala nätverk fungerar.

Gå vidare till notebooken OwnFramework och arbeta igenom den.



## Repetition och självstudier

Bakåtpropagering är en vanlig algoritm som används inom AI och ML och som är värd att studera närmare

## Uppgift

I den här laborationen ska du använda ramverket som du konstruerade i den här lektionen för att lösa uppgiften att klassificera handskrivna siffror från MNIST.

* Instruktioner
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->