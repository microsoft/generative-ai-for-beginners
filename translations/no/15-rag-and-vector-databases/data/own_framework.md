# Introduksjon til nevrale nettverk. Flerlagsperseptron

I forrige del lærte du om den enkleste modellen for nevrale nettverk – en ettlagsperseptron, en lineær klassifikasjonsmodell for to klasser.

I denne delen utvider vi modellen til et mer fleksibelt rammeverk, slik at vi kan:

* utføre **klassifisering av flere klasser** i tillegg til klassifisering av to klasser
* løse **regresjonsproblemer** i tillegg til klassifisering
* skille mellom klasser som ikke er lineært separerbare

Vi skal også utvikle vårt eget modulære rammeverk i Python, slik at vi kan konstruere ulike arkitekturer for nevrale nettverk.

## Formalisering av maskinlæring

La oss begynne med å formalisere maskinlæringsproblemet. Anta at vi har et treningsdatasett **X** med etiketter **Y**, og at vi må bygge en modell *f* som gir så nøyaktige prediksjoner som mulig. Kvaliteten på prediksjonene måles ved hjelp av **tapsfunksjonen** &lagran;. Følgende tapsfunksjoner brukes ofte:

* For regresjonsproblemer, der vi må forutsi et tall, kan vi bruke **absoluttfeil** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, eller **kvadratfeil** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* For klassifisering bruker vi **0–1-tap** (som i hovedsak er det samme som **nøyaktigheten** til modellen), eller **logistisk tap**.

For en ettlagsperseptron var funksjonen *f* definert som en lineær funksjon *f(x)=wx+b* (der *w* er vektmatrisen, *x* er vektoren med inndatafunksjoner, og *b* er skjevhetsvektoren). For ulike arkitekturer for nevrale nettverk kan denne funksjonen ha en mer kompleks form.

> Når vi klassifiserer, ønsker vi ofte at nettverket skal gi sannsynlighetene for de respektive klassene som utdata. For å konvertere vilkårlige tall til sannsynligheter (f.eks. for å normalisere utdataene), bruker vi ofte **softmax** funksjonen &sigma;, og funksjonen *f* blir *f(x)=&sigma;(wx+b)*

I definisjonen av *f* ovenfor *w* og *b* kalles **parametere** &theta;=⟨*w,b*⟩. Gitt datasettet ⟨**X**,**Y**⟩, kan vi beregne en samlet feil på hele datasettet som en funksjon av parametrene &theta;.

> ✅ **Målet med trening av nevrale nettverk er å minimere feilen ved å variere parametrene &theta;**

## Optimalisering med gradientnedstigning

Det finnes en velkjent metode for funksjonsoptimalisering som kalles **gradientnedstigning**. Tanken er at vi kan beregne en derivert (som i et flerdimensjonalt tilfelle kalles **gradienten**) til tapsfunksjonen med hensyn på parametrene, og variere parametrene slik at feilen reduseres. Dette kan formaliseres slik:

* Initialiser parametrene med noen tilfeldige verdier w<sup>(0)</sup>, b<sup>(0)</sup>
* Gjenta følgende trinn mange ganger:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Under trening skal optimaliseringstrinnene beregnes med utgangspunkt i hele datasettet (husk at tapet beregnes som en sum over alle treningseksemplene). I praksis bruker vi imidlertid små deler av datasettet, kalt **minibatcher**, , og beregner gradientene basert på et delsett av dataene. Fordi delsettet velges tilfeldig hver gang, kalles metoden **stokastisk gradientnedstigning** (SGD).

## Flerlagsperseptroner og tilbakepropagering

Som vi har sett ovenfor, kan et nettverk med ett lag klassifisere lineært separerbare klasser. For å bygge en mer uttrykksfull modell kan vi kombinere flere lag i nettverket. Matematisk betyr det at funksjonen *f* får en mer kompleks form og beregnes i flere trinn:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Her &alpha; er en **ikke-lineær aktiveringsfunksjon**, &sigma; er en softmax-funksjon, og parametrene &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoritmen for gradientnedstigning er den samme, men det blir vanskeligere å beregne gradientene. Ved hjelp av kjerneregelen kan vi beregne de deriverte slik:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Kjerneregelen brukes til å beregne de deriverte av tapsfunksjonen med hensyn på parametrene.

Legg merke til at den venstre delen av alle disse uttrykkene er den samme. Derfor kan vi effektivt beregne de deriverte ved å begynne med tapsfunksjonen og gå «bakover» gjennom beregningsgrafen. Metoden for å trene en flerlagsperseptron kalles derfor **tilbakepropagering**, eller «backprop».



> TODO: bildesitering

> ✅ Vi går grundigere gjennom backprop i eksempelet i notatboken vår.  

## Oppsummering

I denne leksjonen har vi bygget vårt eget bibliotek for nevrale nettverk og brukt det til en enkel todimensjonal klassifiseringsoppgave.

## 🚀 Utfordring

I den tilhørende notatboken skal du implementere ditt eget rammeverk for å bygge og trene flerlagsperseptroner. Du får se i detalj hvordan moderne nevrale nettverk fungerer.

Gå til notatboken OwnFramework og arbeid deg gjennom den.



## Repetisjon og selvstudium

Tilbakepropagering er en vanlig algoritme innen AI og maskinlæring, og det er verdt å studere den nærmere

## Oppgave

I denne laboppgaven skal du bruke rammeverket du bygget i denne leksjonen til å løse oppgaven med å klassifisere håndskrevne sifre i MNIST.

* Instruksjoner
* Notatbok

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->