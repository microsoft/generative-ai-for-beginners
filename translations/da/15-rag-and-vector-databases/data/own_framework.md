# Introduktion til neurale netværk. Flerlagsperceptron

I det foregående afsnit lærte du om den enkleste neurale netværksmodel – en enkeltlagsperceptron, en lineær model til klassifikation i to klasser.

I dette afsnit udvider vi modellen til en mere fleksibel ramme, så vi kan:

* udføre **klassifikation af flere klasser** ud over klassifikation i to klasser
* løse **regressionsproblemer** ud over klassifikation
* adskille klasser, der ikke er lineært separerbare

Vi udvikler også vores egen modulære ramme i Python, som gør det muligt for os at konstruere forskellige neurale netværksarkitekturer.

## Formalisering af maskinlæring

Lad os begynde med at formalisere maskinlæringsproblemet. Antag, at vi har et træningsdatasæt **X** med etiketter **Y**, og skal opbygge en model *f* der giver så præcise forudsigelser som muligt. Forudsigelsernes kvalitet måles ved hjælp af **tabsfunktionen** &lagran;. Følgende tabsfunktioner bruges ofte:

* Til et regressionsproblem, hvor vi skal forudsige et tal, kan vi bruge **absolut fejl** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, eller **kvadratisk fejl** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Til klassifikation bruger vi **0-1-tab** (som i bund og grund er det samme som **nøjagtighed** for modellen), eller **logistisk tab**.

For enkeltlagsperceptronen blev funktionen *f* defineret som en lineær funktion *f(x)=wx+b* (her *w* er vægtmatricen, *x* er vektoren af inputfunktioner, og *b* er biasvektoren). For forskellige neurale netværksarkitekturer kan denne funktion have en mere kompleks form.

> Ved klassifikation er det ofte ønskeligt at få sandsynlighederne for de tilsvarende klasser som netværkets output. For at konvertere vilkårlige tal til sandsynligheder (f.eks. for at normalisere outputtet), bruger vi ofte **softmax** funktionen &sigma;, og funktionen *f* bliver til *f(x)=&sigma;(wx+b)*

I definitionen af *f* ovenfor *w* og *b* kaldes **parametre** &theta;=⟨*w,b*⟩. Givet datasættet ⟨**X**,**Y**⟩, kan vi beregne en samlet fejl for hele datasættet som en funktion af parametrene &theta;.

> ✅ **Målet med træning af neurale netværk er at minimere fejlen ved at variere parametrene &theta;**

## Optimering med gradientnedstigning

Der findes en velkendt metode til funktionsoptimering, der kaldes **gradientnedstigning**. Ideen er, at vi kan beregne en afledt (i det flerdimensionelle tilfælde kaldet **gradient**) af tabsfunktionen med hensyn til parametrene og variere parametrene, så fejlen mindskes. Dette kan formaliseres således:

* Initialisér parametrene med nogle tilfældige værdier w<sup>(0)</sup>, b<sup>(0)</sup>
* Gentag følgende trin mange gange:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Under træningen skal optimeringstrinnene beregnes under hensyntagen til hele datasættet ((husk, at tabet beregnes som en sum over alle træningseksempler)). I praksis tager vi dog små dele af datasættet, der kaldes **minibatches**, og beregner gradienter ud fra en delmængde af dataene. Da delmængden udvælges tilfældigt hver gang, kaldes denne metode **stokastisk gradientnedstigning** (SGD).

## Flerlagsperceptroner og backpropagation

Et enkeltlagsnetværk kan, som vi har set ovenfor, klassificere lineært separerbare klasser. For at opbygge en mere avanceret model kan vi kombinere flere lag i netværket. Matematisk betyder det, at funktionen *f* får en mere kompleks form og beregnes i flere trin:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Her &alpha; er en **ikke-lineær aktiveringsfunktion**, &sigma; er en softmax-funktion, og parametrene &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Gradientnedstigningsalgoritmen forbliver den samme, men det bliver sværere at beregne gradienterne. Ved hjælp af kædedifferentieringsreglen kan vi beregne de afledte som følger:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Kædedifferentieringsreglen bruges til at beregne tabsfunktionens afledte med hensyn til parametrene.

Bemærk, at den venstre del af alle disse udtryk er den samme, og derfor kan vi effektivt beregne de afledte ved at begynde med tabsfunktionen og gå "baglæns" gennem beregningsgrafen. Derfor kaldes metoden til træning af en flerlagsperceptron **backpropagation**, eller 'backprop'.



> TODO: billedhenvisning

> ✅ Vi gennemgår backprop meget mere detaljeret i vores notebook-eksempel.  

## Konklusion

I denne lektion har vi bygget vores eget bibliotek til neurale netværk og brugt det til en simpel todimensionel klassifikationsopgave.

## 🚀 Udfordring

I den tilhørende notebook implementerer du din egen ramme til at opbygge og træne flerlagsperceptroner. Du får mulighed for at se i detaljer, hvordan moderne neurale netværk fungerer.

Gå til OwnFramework-notesbogen, og arbejd dig igennem den.



## Gennemgang og selvstudium

Backpropagation er en almindelig algoritme, der bruges inden for AI og ML, og som er værd at studere nærmere

## Opgave

I denne øvelse skal du bruge den ramme, du konstruerede i denne lektion, til at løse klassifikationsopgaven med håndskrevne cifre fra MNIST.

* Vejledning
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->