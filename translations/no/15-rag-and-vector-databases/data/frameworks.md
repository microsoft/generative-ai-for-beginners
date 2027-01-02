# Rammeverk for nevrale nettverk

Som vi allerede har lært, må vi gjøre to ting for å kunne trene nevrale nettverk effektivt:

* Utføre operasjoner på tensorer, for eksempel multiplisere, addere og beregne funksjoner som sigmoid eller softmax
* Beregne gradientene til alle uttrykk for å utføre optimalisering med gradientnedstigning



Selv om `numpy` biblioteket kan håndtere den første delen, trenger vi en mekanisme for å beregne gradienter. I rammeverket vårt, som vi utviklet i forrige del, måtte vi programmere alle deriverte funksjoner manuelt i `backward` metoden, som utfører tilbakepropagering. Ideelt sett bør et rammeverk gi oss muligheten til å beregne gradienter for *et hvilket som helst uttrykk* som vi kan definere.

En annen viktig ting er å kunne utføre beregninger på GPU eller andre spesialiserte beregningsenheter, for eksempel TPU. Trening av dype nevrale nettverk krever *mange* beregninger, og det er svært viktig å kunne parallellisere disse beregningene på GPU-er.

> ✅ Begrepet «parallellisere» betyr å fordele beregningene på flere enheter.

For tiden er TensorFlow og PyTorch de to mest populære rammeverkene for nevrale nettverk. Begge tilbyr et API på lavt nivå for å arbeide med tensorer på både CPU og GPU. I tillegg til API-et på lavt nivå finnes det også API-er på høyere nivå, kalt henholdsvis Keras og PyTorch Lightning.

API på lavt nivå | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
API på høyt nivå| Keras| Pytorch

**API-er på lavt nivå** i begge rammeverkene lar deg bygge såkalte **beregningsgrafer**. Denne grafen definerer hvordan utdataene skal beregnes (vanligvis tapsfunksjonen) med de gitte inngangsparameterne, og kan sendes til beregning på GPU hvis den er tilgjengelig. Det finnes funksjoner for å derivere denne beregningsgrafen og beregne gradienter, som deretter kan brukes til å optimalisere modellparametere.

**API-er på høyt nivå** betrakter i stor grad nevrale nettverk som en **sekvens av lag**, og gjør det mye enklere å bygge de fleste nevrale nettverk. Trening av modellen krever vanligvis at man klargjør dataene og deretter kaller en `fit` funksjon for å gjøre jobben.

API-et på høyt nivå gjør det mulig å bygge typiske nevrale nettverk svært raskt, uten å bekymre seg for mange detaljer. Samtidig gir API-et på lavt nivå mye større kontroll over treningsprosessen, og derfor brukes det mye i forskning når man arbeider med nye arkitekturer for nevrale nettverk.

Det er også viktig å forstå at du kan bruke begge API-ene sammen. Du kan for eksempel utvikle din egen lagarkitektur for nettverket ved hjelp av API-et på lavt nivå, og deretter bruke den i et større nettverk som er bygget og trent med API-et på høyt nivå. Eller du kan definere et nettverk som en sekvens av lag med API-et på høyt nivå, og deretter bruke din egen treningsløkke på lavt nivå til å utføre optimaliseringen. Begge API-ene bruker de samme grunnleggende konseptene, og de er utformet for å fungere godt sammen.

## Læring

I dette kurset tilbyr vi det meste av innholdet både for PyTorch og TensorFlow. Du kan velge rammeverket du foretrekker, og bare gå gjennom de tilhørende notatbøkene. Hvis du er usikker på hvilket rammeverk du skal velge, kan du lese noen diskusjoner på nettet om **PyTorch kontra TensorFlow**. Du kan også ta en titt på begge rammeverkene for å få en bedre forståelse.

Der det er mulig, bruker vi API-er på høyt nivå for enkelhets skyld. Vi mener imidlertid at det er viktig å forstå hvordan nevrale nettverk fungerer fra grunnen av, så i begynnelsen starter vi med å arbeide med API-et på lavt nivå og tensorer. Hvis du derimot vil komme raskt i gang og ikke ønsker å bruke mye tid på å lære disse detaljene, kan du hoppe over dem og gå rett til notatbøkene om API-er på høyt nivå.

## ✍️ Øvelser: Rammeverk

Fortsett læringen i følgende notatbøker:

API på lavt nivå | TensorFlow+Keras-notatbok | PyTorch
--------------|-------------------------------------|--------------------------------
API på høyt nivå| Keras | *PyTorch Lightning*

Når du har blitt kjent med rammeverkene, kan vi repetere begrepet overtilpasning.

# Overtilpasning

Overtilpasning er et svært viktig begrep innen maskinlæring, og det er svært viktig å forstå det riktig!

Se på følgende problem: tilnærming av 5 punkter (representert ved `x` i grafene nedenfor):

!lineær | overtilpasset
-------------------------|--------------------------
**Lineær modell, 2 parametere** | **Ikke-lineær modell, 7 parametere**
Treningsfeil = 5.3 | Treningsfeil = 0
Valideringsfeil = 5.1 | Valideringsfeil = 20

* Til venstre ser vi en god tilnærming med en rett linje. Fordi antallet parametere er passende, fanger modellen opp mønsteret i punktfordelingen.
* Til høyre er modellen for kraftig. Fordi vi bare har 5 punkter og modellen har 7 parametere, kan den tilpasses slik at den går gjennom alle punktene, og treningsfeilen blir dermed 0. Dette hindrer imidlertid modellen i å forstå det riktige mønsteret i dataene, og derfor er valideringsfeilen svært høy.

Det er svært viktig å finne en god balanse mellom hvor kompleks modellen er (antallet parametere) og antallet treningseksempler.

## Hvorfor overtilpasning oppstår

  * For lite treningsdata
  * For kraftig modell
  * For mye støy i inndataene

## Slik oppdager du overtilpasning

Som du ser av grafen ovenfor, kan overtilpasning oppdages ved at treningsfeilen er svært lav og valideringsfeilen høy. Vanligvis vil både treningsfeilen og valideringsfeilen begynne å avta under treningen, og så kan valideringsfeilen etter hvert slutte å avta og begynne å øke. Dette er et tegn på overtilpasning og en indikasjon på at vi sannsynligvis bør stoppe treningen på dette tidspunktet (eller i det minste ta et øyeblikksbilde av modellen).

overtilpasning

## Slik forebygger du overtilpasning

Hvis du ser at det oppstår overtilpasning, kan du gjøre ett av følgende:

 * Øke mengden treningsdata
 * Redusere modellens kompleksitet
 * Bruke en regulariseringsteknikk, for eksempel Dropout, som vi skal se nærmere på senere.

## Overtilpasning og bias–varians-avveining

Overtilpasning er egentlig et tilfelle av et mer generelt statistikkproblem kalt bias–varians-avveining. Hvis vi ser på de mulige kildene til feil i modellen vår, kan vi skille mellom to typer feil:

* **Biasfeil** skyldes at algoritmen vår ikke klarer å fange opp sammenhengen i treningsdataene på riktig måte. Dette kan skyldes at modellen vår ikke er kraftig nok (**undertilpasning**).
* **Variansfeil**, skyldes at modellen tilnærmer seg støy i inndataene i stedet for meningsfulle sammenhenger (**overtilpasning**).

Under treningen avtar biasfeilen (etter hvert som modellen lærer å tilnærme seg dataene), mens variansfeilen øker. Det er viktig å stoppe treningen – enten manuelt (når vi oppdager overtilpasning) eller automatisk (ved å innføre regularisering) – for å forebygge overtilpasning.

## Konklusjon

I denne leksjonen har du lært om forskjellene mellom de ulike API-ene for de to mest populære AI-rammeverkene, TensorFlow og PyTorch. I tillegg har du lært om et svært viktig tema: overtilpasning.

## 🚀 Utfordring

I de tilhørende notatbøkene finner du «oppgaver» nederst. Gå gjennom notatbøkene og løs oppgavene.

## Repetisjon og selvstudium

Undersøk følgende temaer:

- TensorFlow
- PyTorch
- Overtilpasning

Still deg selv følgende spørsmål:

- Hva er forskjellen mellom TensorFlow og PyTorch?
- Hva er forskjellen mellom overtilpasning og undertilpasning?

## Oppgave

I denne laboratorieoppgaven skal du løse to klassifiseringsproblemer ved hjelp av fullt tilkoblede nettverk med ett og flere lag, med PyTorch eller TensorFlow.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->