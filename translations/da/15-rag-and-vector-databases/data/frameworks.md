# Neurale netværksframeworks

Som vi allerede har lært, skal vi gøre to ting for at kunne træne neurale netværk effektivt:

* Udføre operationer på tensorer, f.eks. multiplicere, lægge sammen og beregne funktioner såsom sigmoid eller softmax
* Beregne gradienter for alle udtryk for at kunne udføre gradientbaseret optimering



Selvom `numpy` kan biblioteket klare den første del, har vi brug for en mekanisme til at beregne gradienter. I det framework, vi udviklede i det foregående afsnit, var vi nødt til manuelt at programmere alle afledte funktioner i `backward` metoden, som udfører backpropagation. Ideelt set bør et framework give os mulighed for at beregne gradienter af *et vilkårligt udtryk* som vi kan definere.

En anden vigtig ting er at kunne udføre beregninger på en GPU eller andre specialiserede beregningsenheder, såsom en TPU. Træning af dybe neurale netværk kræver *mange* beregninger, og det er meget vigtigt at kunne parallelisere dem på GPU'er.

> ✅ Udtrykket »parallelisere« betyder at fordele beregningerne på flere enheder.

I øjeblikket er de to mest populære frameworks til neurale netværk TensorFlow og PyTorch. Begge tilbyder et lavniveau-API til at arbejde med tensorer på både CPU og GPU. Oven på lavniveau-API'et findes der også et højniveau-API, som hedder henholdsvis Keras og PyTorch Lightning.

Lavniveau-API | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
Højniveau-API| Keras| PyTorch

**Lavniveau-API'erne** i begge frameworks giver dig mulighed for at opbygge såkaldte **beregningsgrafer**. Denne graf definerer, hvordan outputtet beregnes (som regel tabsfunktionen) ud fra de angivne inputparametre, og den kan sendes til beregning på en GPU, hvis en sådan er tilgængelig. Der findes funktioner til at differentiere denne beregningsgraf og beregne gradienter, som derefter kan bruges til at optimere modellens parametre.

**Højniveau-API'er** betragter i høj grad neurale netværk som en **sekvens af lag**, og gør det meget nemmere at konstruere de fleste neurale netværk. Træning af modellen kræver normalt, at man forbereder dataene og derefter kalder en `fit` funktion, der udfører arbejdet.

Højniveau-API'et gør det muligt hurtigt at konstruere typiske neurale netværk uden at bekymre sig om en masse detaljer. Samtidig giver lavniveau-API'et meget mere kontrol over træningsprocessen, og derfor bruges det meget inden for forskning, hvor man arbejder med nye arkitekturer til neurale netværk.

Det er også vigtigt at forstå, at du kan bruge begge API'er sammen. Du kan f.eks. udvikle din egen arkitektur til netværkslag ved hjælp af lavniveau-API'et og derefter bruge den i et større netværk, der er konstrueret og trænet med højniveau-API'et. Eller du kan definere et netværk som en sekvens af lag ved hjælp af højniveau-API'et og derefter bruge din egen træningsløkke på lavt niveau til at udføre optimeringen. Begge API'er bruger de samme grundlæggende begreber, og de er designet til at fungere godt sammen.

## Læring

På dette kursus tilbyder vi det meste af indholdet både til PyTorch og TensorFlow. Du kan vælge det framework, du foretrækker, og kun gennemgå de tilhørende notebooks. Hvis du er i tvivl om, hvilket framework du skal vælge, kan du læse nogle diskussioner på internettet om **PyTorch kontra TensorFlow**. Du kan også se nærmere på begge frameworks for at få en bedre forståelse.

Hvor det er muligt, bruger vi højniveau-API'er for enkelhedens skyld. Vi mener dog, at det er vigtigt at forstå, hvordan neurale netværk fungerer helt fra bunden, så vi begynder med at arbejde med lavniveau-API'et og tensorer. Hvis du gerne hurtigt vil i gang og ikke vil bruge meget tid på at lære disse detaljer, kan du dog springe dem over og gå direkte til notebooks om højniveau-API'et.

## ✍️ Øvelser: Frameworks

Fortsæt din læring i følgende notebooks:

Lavniveau-API | TensorFlow+Keras-notebook | PyTorch
--------------|-------------------------------------|--------------------------------
Højniveau-API| Keras | *PyTorch Lightning*

Når du har styr på frameworkene, kan vi opsummere begrebet overtilpasning.

# Overtilpasning

Overtilpasning er et ekstremt vigtigt begreb inden for maskinlæring, og det er meget vigtigt at forstå det korrekt!

Betragt følgende problem, hvor 5 punkter skal tilnærmes (repræsenteret ved `x` på graferne nedenfor):

!lineær | overtilpasset
-------------------------|--------------------------
**Lineær model, 2 parametre** | **Ikke-lineær model, 7 parametre**
Træningsfejl = 5,3 | Træningsfejl = 0
Valideringsfejl = 5,1 | Valideringsfejl = 20

* Til venstre ser vi en god tilnærmelse med en ret linje. Fordi antallet af parametre er passende, fanger modellen idéen bag punkternes fordeling korrekt.
* Til højre er modellen for kraftfuld. Fordi vi kun har 5 punkter, og modellen har 7 parametre, kan den tilpasses, så den går gennem alle punkterne, hvilket giver en træningsfejl på 0. Det forhindrer dog modellen i at forstå det korrekte mønster i dataene, så valideringsfejlen bliver meget høj.

Det er meget vigtigt at finde den rette balance mellem modellens kompleksitet (antallet af parametre) og antallet af træningseksempler.

## Hvorfor opstår overtilpasning?

  * For få træningsdata
  * For kraftfuld model
  * For meget støj i inputdataene

## Sådan opdager du overtilpasning

Som du kan se på grafen ovenfor, kan overtilpasning opdages ved en meget lav træningsfejl og en høj valideringsfejl. Normalt vil vi under træningen se, at både træningsfejlen og valideringsfejlen begynder at falde, hvorefter valideringsfejlen på et tidspunkt kan holde op med at falde og begynde at stige. Det er et tegn på overtilpasning og en indikator på, at vi sandsynligvis bør stoppe træningen på dette tidspunkt (eller i det mindste tage et øjebliksbillede af modellen).

overtilpasning

## Sådan forebygger du overtilpasning

Hvis du kan se, at der opstår overtilpasning, kan du gøre et af følgende:

 * Øg mængden af træningsdata
 * Reducer modellens kompleksitet
 * Brug en regulariseringsteknik, såsom Dropout, som vi ser nærmere på senere.

## Overtilpasning og bias-varians-afvejning

Overtilpasning er faktisk et tilfælde af et mere generelt problem inden for statistik, der kaldes bias-varians-afvejning. Hvis vi ser på de mulige fejlkilder i vores model, kan vi skelne mellem to typer fejl:

* **Biasfejl** skyldes, at vores algoritme ikke er i stand til at opfange forholdet mellem træningsdataene korrekt. Det kan skyldes, at vores model ikke er kraftfuld nok (**undertilpasning**).
* **Variansfejl**, opstår, når modellen tilnærmer sig støjen i inputdataene i stedet for meningsfulde sammenhænge (**overtilpasning**).

Under træningen falder biasfejlen (efterhånden som vores model lærer at tilnærme sig dataene), mens variansfejlen stiger. Det er vigtigt at stoppe træningen – enten manuelt (når vi opdager overtilpasning) eller automatisk (ved at indføre regularisering) – for at forhindre overtilpasning.

## Konklusion

I denne lektion har du lært om forskellene mellem de forskellige API'er i de to mest populære AI-frameworks, TensorFlow og PyTorch. Derudover har du lært om et meget vigtigt emne: overtilpasning.

## 🚀 Udfordring

I de tilhørende notebooks finder du »opgaver« nederst. Gennemgå notebooksene, og løs opgaverne.

## Gennemgang og selvstudium

Undersøg følgende emner:

- TensorFlow
- PyTorch
- Overtilpasning

Stil dig selv følgende spørgsmål:

- Hvad er forskellen mellem TensorFlow og PyTorch?
- Hvad er forskellen mellem overtilpasning og undertilpasning?

## Opgave

I denne øvelse skal du løse to klassifikationsproblemer ved hjælp af fuldt forbundne netværk med ét eller flere lag i PyTorch eller TensorFlow.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->