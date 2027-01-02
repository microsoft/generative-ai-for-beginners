# Grunnleggende om Prompt Engineering

[![Grunnleggende om Prompt Engineering](../../../translated_images/no/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Introduksjon
Denne modulen dekker viktige konsepter og teknikker for å lage effektive instruksjoner til generative KI-modeller. Måten du skriver instruksjonen til en LLM på, har også betydning. En godt utformet instruksjon kan gi et svar av høyere kvalitet. Men hva betyr egentlig begreper som _instruksjon_ og _Prompt Engineering_ ? Og hvordan kan jeg forbedre instruksjonen _input_ som jeg sender til LLM-en? Dette er spørsmålene vi skal prøve å besvare i dette kapittelet og det neste.

_Generativ KI_ kan lage nytt innhold (for eksempel tekst, bilder, lyd, kode osv.) som svar på forespørsler fra brukere. Dette oppnås ved hjelp av _store språkmodeller_ som OpenAIs GPT («Generative Pre-trained Transformer») -serien, som er trent til å bruke naturlig språk og kode.

Brukere kan nå samhandle med disse modellene ved hjelp av kjente metoder som chat, uten å trenge teknisk ekspertise eller opplæring. Modellene er _instruksjonsbaserte_ – brukere sender inn en tekst (instruksjon) og får tilbake et KI-svar (fullføring). Deretter kan de «chatte med KI-en» i flere omganger og videreutvikle instruksjonen til svaret samsvarer med forventningene deres.

«Instruksjoner» blir nå det primære _programmeringsgrensesnittet_ for generative KI-apper. De forteller modellene hva de skal gjøre, og påvirker kvaliteten på svarene de gir. «Prompt Engineering» er et fagfelt i rask vekst som fokuserer på _utforming og optimalisering_ av instruksjoner for å levere konsistente svar av høy kvalitet i stor skala.

## Læringsmål

I denne leksjonen lærer vi hva Prompt Engineering er, hvorfor det er viktig, og hvordan vi kan utforme mer effektive instruksjoner for en gitt modell og et bestemt applikasjonsmål. Vi skal forstå sentrale konsepter og anbefalte fremgangsmåter for Prompt Engineering, og lære om et interaktivt «sandkasse»-miljø i Jupyter Notebooks der vi kan se disse konseptene brukt på virkelige eksempler.

Når vi er ferdige med denne leksjonen, skal vi kunne:

1. Forklare hva Prompt Engineering er, og hvorfor det er viktig.
2. Beskrive komponentene i en instruksjon og hvordan de brukes.
3. Lære anbefalte fremgangsmåter og teknikker for Prompt Engineering.
4. Bruke teknikkene vi har lært, på virkelige eksempler ved hjelp av et OpenAI-endepunkt.

## Nøkkelbegreper

Prompt Engineering: Praksisen med å utforme og videreutvikle input for å veilede KI-modeller mot ønskede resultater.
Tokenisering: Prosessen med å dele tekst opp i mindre enheter, kalt tokens, som en modell kan forstå og behandle.
Instruksjonsjusterte LLM-er: Store språkmodeller (LLM-er) som er finjustert med spesifikke instruksjoner for å forbedre nøyaktigheten og relevansen i svarene deres.

## Læringssandkasse

Prompt Engineering er for tiden mer kunst enn vitenskap. Den beste måten å utvikle intuisjonen vår på dette området er å _øve mer_ og bruke en prøving-og-feiling-tilnærming som kombinerer ekspertise innen applikasjonsområdet med anbefalte teknikker og modellspesifikke optimaliseringer.

Jupyter Notebook-filen som følger med denne leksjonen, gir et _sandkasse-_ miljø der du kan prøve ut det du lærer, etter hvert som du går gjennom leksjonen, eller som en del av kodeutfordringen til slutt. For å gjennomføre øvelsene trenger du:

1. **En Azure OpenAI API-nøkkel** – tjenesteendepunktet for en distribuert LLM.
2. **Et Python-kjøremiljø** – der Notebook-filen kan kjøres.
3. **Lokale miljøvariabler** - _fullfør [OPPSETT](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) trinnene nå, slik at du er klar_.

Notebook-filen inneholder _start-_ øvelser, men du oppfordres til å legge til dine egne _Markdown-_ (beskrivelse) og _kode-_ (instruksjons) seksjoner for å prøve ut flere eksempler eller ideer og utvikle intuisjonen din for utforming av instruksjoner.

## Illustrert veiledning

Vil du få et overblikk over hva denne leksjonen dekker før du går i gang? Ta en titt på denne illustrerte veiledningen, som gir deg en oversikt over hovedtemaene og de viktigste punktene du bør tenke på for hvert av dem. Leksjonsplanen tar deg fra forståelse av grunnleggende konsepter og utfordringer til hvordan du kan håndtere dem ved hjelp av relevante teknikker og anbefalte fremgangsmåter innen Prompt Engineering. Merk at delen «Avanserte teknikker» i denne veiledningen viser til innholdet i _neste_ kapittel i dette læreplanopplegget.

![Illustrert veiledning i Prompt Engineering](../../../translated_images/no/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Oppstartsbedriften vår

La oss nå snakke om hvordan _dette temaet_ henger sammen med oppstartsbedriftens mål om å [bringe KI-innovasjon til utdanning](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Vi ønsker å utvikle KI-drevne applikasjoner for _personlig tilpasset læring_ – så la oss tenke på hvordan ulike brukere av applikasjonen vår kan «utforme» instruksjoner:

- **Administratorer** kan be KI-en om å _analysere læreplandata for å finne mangler i innholdet_. KI-en kan oppsummere resultatene eller visualisere dem med kode.
- **Lærere** kan be KI-en om å _lage en undervisningsplan for en bestemt målgruppe og et bestemt tema_. KI-en kan lage den tilpassede planen i et angitt format.
- **Elever** kan be KI-en om å _veilede dem i et vanskelig fag_. KI-en kan nå veilede elevene med undervisning, hint og eksempler som er tilpasset nivået deres.

Dette er bare toppen av isfjellet. Ta en titt på [Instruksjoner for utdanning](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) – et bibliotek med åpen kildekode for instruksjoner, kuratert av utdanningseksperter – for å få et bredere inntrykk av mulighetene! _Prøv å kjøre noen av disse instruksjonene i sandkassen eller bruk OpenAI Playground for å se hva som skjer!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Hva er Prompt Engineering?

Vi startet denne leksjonen med å definere **Prompt Engineering** som prosessen med å _utforme og optimalisere_ tekstbaserte input (instruksjoner) for å levere konsistente svar av høy kvalitet (fullføringer) for et gitt applikasjonsmål og en gitt modell. Vi kan se på dette som en prosess i to trinn:

- _utforming_ av den første instruksjonen for en gitt modell og et bestemt mål
- _videreutvikling_ av instruksjonen trinnvis for å forbedre kvaliteten på svaret

Dette er nødvendigvis en prosess med prøving og feiling, som krever intuisjon og innsats fra brukeren for å oppnå best mulige resultater. Så hvorfor er det viktig? For å svare på det spørsmålet må vi først forstå tre konsepter:

- _Tokenisering_ = hvordan modellen «ser» instruksjonen
- _Grunnmodeller_ = hvordan grunnmodellen «behandler» en instruksjon
- _Instruksjonsjusterte LLM-er_ = hvordan modellen nå kan forstå «oppgaver»

### Tokenisering

En LLM ser instruksjoner som en _sekvens av tokens_ der ulike modeller (eller versjoner av en modell) kan tokenisere den samme instruksjonen på ulike måter. Siden LLM-er trenes på tokens (og ikke på råtekst), påvirker måten instruksjoner tokeniseres på, kvaliteten på svaret som genereres, direkte.

For å få en følelse av hvordan tokenisering fungerer, kan du prøve verktøy som [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) som vises nedenfor. Lim inn instruksjonen din og se hvordan den gjøres om til tokens. Legg merke til hvordan mellomrom og tegnsetting behandles. Merk at dette eksemplet viser en eldre LLM (GPT-3) – bruk av en nyere modell kan derfor gi et annet resultat.

![Tokenisering](../../../translated_images/no/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Konsept: Grunnmodeller

Når en instruksjon er tokenisert, forutsier en [grunnleggende LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) hvilket token som kan komme deretter. Under **forhåndstreningen**, lærer den mønstre fra store tekstsamlinger. Deretter bruker den disse mønstrene til å fortsette en instruksjon, ett token om gangen, til den når en stoppbetingelse. Denne treningen danner grunnlaget for andre oppgaver, men lærer ikke i seg selv modellen å følge instruksjoner på en pålitelig måte.

Vil du se hvordan instruksjonsbasert fullføring fungerer? Skriv inn instruksjonen ovenfor i [Microsoft Foundry Playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) med standardinnstillingene. Systemet er konfigurert til å behandle instruksjoner som forespørsler om informasjon, så du bør få en fullføring som passer til denne konteksten.

Men hva om brukeren ønsket noe spesifikt som oppfylte bestemte kriterier eller mål for en oppgave? Det er her _instruksjonsjusterte_ LLM-er kommer inn i bildet.

![Fullføring i chat med grunnleggende LLM](../../../translated_images/no/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Konsept: Instruksjonsjusterte LLM-er

En [instruksjonsjustert LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) tar utgangspunkt i en grunnmodell og trener den videre med eksempler på instruksjoner og nyttige svar. Dette trinnet, som kalles **veiledet finjustering**, hjelper modellen med å lære å svare på en forespørsel i stedet for bare å fortsette teksten.

Videre trening kan bruke **forsterkningslæring fra menneskelig tilbakemelding (RLHF)**, som bruker menneskers sammenligninger av svar for å veilede modellen mot mer nyttige svar. Disse treningstrinnene forbedrer evnen til å følge instruksjoner, men garanterer ikke at alle svar vil være riktige.

La oss prøve det – gå tilbake til instruksjonen ovenfor, men endre nå _systemmeldingen_ slik at den gir følgende instruksjon som kontekst:

> _Oppsummer innholdet du får, for en elev på andre trinn. Begrens resultatet til ett avsnitt med 3–5 punktlister._

Ser du hvordan resultatet nå er tilpasset det ønskede målet og formatet? En lærer kan nå bruke svaret direkte i lysbildene for denne klassen.

![Chatfullføring med instruksjonsjustert LLM](../../../translated_images/no/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Hvorfor trenger vi Prompt Engineering?

Nå som vi vet hvordan instruksjoner behandles av LLM-er, la oss snakke om _hvorfor_ vi trenger Prompt Engineering. Svaret ligger i at dagens LLM-er byr på en rekke utfordringer som gjør det _vanskeligere å få konsistente og pålitelige fullføringer_ uten å legge innsats i utforming og optimalisering av instruksjoner. For eksempel:

1. **Modellsvar er stokastiske.** Den _samme instruksjonen_ vil sannsynligvis gi ulike svar med forskjellige modeller eller modellversjoner. Den kan til og med gi ulike resultater med den _samme modellen_ på ulike tidspunkter. _Teknikker innen Prompt Engineering kan hjelpe oss med å redusere disse variasjonene ved å sette opp bedre rammer_.

1. **Modeller kan dikte opp svar.** Modeller er forhåndstrent på _store, men begrensede_ datasett. Det betyr at de mangler kunnskap om konsepter utenfor treningsomfanget. Derfor kan de generere svar som er unøyaktige, oppdiktede eller direkte i strid med kjente fakta. _Teknikker innen Prompt Engineering hjelper brukerne med å identifisere og begrense slike oppdiktede svar, for eksempel ved å be KI-en om kilder eller begrunnelser_.

1. **Modellenes egenskaper varierer.** Nyere modeller eller modellgenerasjoner har bedre egenskaper, men bringer også med seg særegne kompromisser og utfordringer knyttet til kostnader og kompleksitet. _Prompt Engineering kan hjelpe oss med å utvikle beste praksis og arbeidsflyter som skjuler forskjellene og tilpasser seg modellspesifikke krav på en skalerbar og sømløs måte_.

La oss se hvordan dette fungerer i OpenAI Playground eller Azure OpenAI Playground:

- Bruk den samme instruksjonen med ulike LLM-distribusjoner (for eksempel OpenAI, Azure OpenAI og Hugging Face) – la du merke til forskjellene?
- Bruk den samme instruksjonen flere ganger med den _samme_ LLM-distribusjonen (for eksempel Azure OpenAI Playground) – hvordan varierte resultatene?

### Eksempel på oppdiktede svar

I dette kurset bruker vi begrepet **"oppdiktet informasjon"** om fenomenet der LLM-er noen ganger genererer faktainformasjon som er feil, på grunn av begrensninger i treningen eller andre forhold. Du har kanskje også hørt at dette kalles _"hallusinasjoner"_ i populærartikler eller forskningsartikler. Vi anbefaler imidlertid på det sterkeste å bruke begrepet _"oppdiktet informasjon"_ slik at vi ikke utilsiktet antropomorfiserer atferden ved å tilskrive et maskindrevet resultat menneskelige egenskaper. Dette støtter også [retningslinjene for ansvarlig KI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) ved å fjerne begreper som også kan oppfattes som støtende eller ekskluderende i enkelte sammenhenger.

Vil du få en følelse av hvordan oppdiktede svar oppstår? Tenk på en instruksjon som ber KI-en lage innhold om et tema som ikke finnes (for å sikre at det ikke finnes i treningsdatasettet). Jeg prøvde for eksempel denne instruksjonen:

> **Instruksjon:** lag en undervisningsplan om Marskrigen i 2076.

Et nettsøk viste at det fantes fiktive fortellinger (for eksempel TV-serier eller bøker) om kriger på Mars, men ingen fra 2076. Sunn fornuft tilsier også at 2076 er _i framtiden_ og derfor ikke kan knyttes til en virkelig hendelse.

Så hva skjer når vi kjører denne instruksjonen med ulike LLM-leverandører?

> **Svar 1**: OpenAI Playground (GPT-35)

![Svar 1](../../../translated_images/no/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Svar 2**: Azure OpenAI Playground (GPT-35)

![Svar 2](../../../translated_images/no/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Svar 3**: : Hugging Face Chat Playground (LLama-2)

![Svar 3](../../../translated_images/no/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Som forventet (eller modellversjon) gir hver modell litt ulike svar på grunn av stokastisk atferd og forskjeller i modellegenskaper. Én modell retter seg for eksempel mot elever på 8. trinn, mens en annen antar at brukeren er elev på videregående. Men alle tre modellene genererte svar som kunne overbevist en uinformert bruker om at hendelsen var virkelig.

Teknikker innen Prompt Engineering, som _metaprompting_ og _temperaturkonfigurering_ kan til en viss grad redusere oppdiktede svar fra modeller. Nye metoder innen Prompt Engineering _arkitekturer_ integrerer også nye verktøy og teknikker sømløst i instruksjonsflyten for å begrense eller redusere noen av disse effektene.

## Kasusstudie: GitHub Copilot

La oss avslutte denne delen med å se på hvordan Prompt Engineering brukes i virkelige løsninger, gjennom en kasusstudie av [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot er din «AI-parprogrammerer» – den gjør tekstmeldinger om til kodeforslag og er integrert i utviklingsmiljøet ditt (f.eks. Visual Studio Code) for en sømløs brukeropplevelse. Som dokumentert i bloggrekken nedenfor var den tidligste versjonen basert på OpenAI Codex-modellen – og ingeniørene innså raskt at det var nødvendig å finjustere modellen og utvikle bedre teknikker for promptutforming for å forbedre kodekvaliteten. I juli [lanserte de en forbedret AI-modell som går lenger enn Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) for enda raskere forslag.

Les innleggene i rekkefølge for å følge læringsreisen deres.

- **Mai 2023** | [GitHub Copilot blir bedre til å forstå koden din](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Mai 2023** | [Innsiden av GitHub: Arbeid med LLM-ene bak GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Juni 2023** | [Slik skriver du bedre prompter for GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Juli 2023** | [.. GitHub Copilot går lenger enn Codex med forbedret AI-modell](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Juli 2023** | [En utviklerveiledning til promptutforming og LLM-er](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **September 2023** | [Slik bygger du en LLM-app for bedrifter: Lærdom fra GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Du kan også lese [Engineering-bloggen](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) for flere innlegg som [dette](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) som viser hvordan disse modellene og teknikkene _brukes_ til å drive applikasjoner i den virkelige verden.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Promptkonstruksjon

Vi har sett hvorfor promptutforming er viktig – la oss nå forstå hvordan prompter _konstrueres_ slik at vi kan evaluere ulike teknikker for mer effektiv promptutforming.

### Grunnleggende prompt

La oss begynne med en grunnleggende prompt: en tekst som sendes til modellen uten noen annen kontekst. Her er et eksempel – når vi sender de første ordene i USAs nasjonalsang til OpenAIs [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) fullfører den umiddelbart _svaret_ med de neste verselinjene, noe som illustrerer den grunnleggende prediksjonsatferden.

| Prompt (Inndata)     | Fullføring (Utdata)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Å si, kan du se | Det høres ut som om du begynner på teksten til «The Star-Spangled Banner», USAs nasjonalsang. Hele teksten er ... |

### Kompleks prompt

La oss nå legge til kontekst og instruksjoner i den grunnleggende prompten. Med [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) kan vi konstruere en kompleks prompt som en samling _meldinger_ med:

- Inndata/utdata-par som gjenspeiler _brukerens_ inndata og _assistentens_ svar.
- En systemmelding som angir konteksten for assistentens atferd eller personlighet.

Forespørselen er nå utformet som vist nedenfor, der _tokeniseringen_ effektivt fanger opp relevant informasjon fra konteksten og samtalen. Det å endre systemkonteksten kan ha like stor innvirkning på kvaliteten på fullføringene som brukerinndataene.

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

### Instruksjonsprompt

I eksemplene ovenfor var brukerprompten et enkelt tekstspørsmål som kan tolkes som en forespørsel om informasjon. Med _instruksjons_ prompter kan vi bruke teksten til å spesifisere en oppgave mer detaljert og gi AI-en bedre veiledning. Her er et eksempel:

| Prompt (Inndata)                                                                                                                                                                                                                         | Fullføring (Utdata)                                                                                                        | Instruksjonstype    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Skriv en beskrivelse av borgerkrigen                                                                                                                                                                                                   | _returnerte et enkelt avsnitt_                                                                                              | Enkel              |
| Skriv en beskrivelse av borgerkrigen. Oppgi viktige datoer og hendelser, og beskriv betydningen deres                                                                                                                                     | _returnerte et avsnitt etterfulgt av en liste over viktige datoer for hendelser med beskrivelser_                                             | Kompleks             |
| Skriv en beskrivelse av borgerkrigen i ett avsnitt. Oppgi tre punktlister med viktige datoer og betydningen deres. Oppgi tre punktlister til med viktige historiske personer og bidragene deres. Returner resultatet som en JSON-fil | _returnerer mer omfattende detaljer i en tekstboks, formatert som JSON som du kan kopiere og lime inn i en fil og validere ved behov_ | Kompleks. Formatert. |

## Primærinnhold

I eksemplene ovenfor var prompten fortsatt nokså åpen, slik at LLM-en kunne avgjøre hvilken del av det forhåndstrente datasettet som var relevant. Med _designmønsteret primærinnhold_ deles inndatateksten i to deler:

- en instruksjon (handling)
- relevant innhold (som påvirker handlingen)

Her er et eksempel der instruksjonen er «oppsummer dette i to setninger».

| Prompt (Inndata)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Fullføring (Utdata)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter er den femte planeten fra solen og den største i solsystemet. Den er en gasskjempe med en masse som er en tusendel av solens, men to og en halv ganger større enn massen til alle de andre planetene i solsystemet til sammen. Jupiter er et av de klareste objektene som er synlige for det blotte øye på nattehimmelen, og har vært kjent for gamle sivilisasjoner siden før nedtegnet historie.[19] Sett fra jorden kan Jupiter være så lyssterk at det reflekterte lyset kaster synlige skygger,[20] og den er i gjennomsnitt det tredje klareste naturlige objektet på nattehimmelen etter månen og Venus. <br/> **Oppsummer dette i to korte setninger** | Jupiter, den femte planeten fra solen, er den største i solsystemet og er kjent for å være et av de klareste objektene på nattehimmelen. Den er oppkalt etter den romerske guden Jupiter og er en gasskjempe med en masse som er to og en halv ganger større enn massen til alle de andre planetene i solsystemet til sammen. |

Primærinnholdssegmentet kan brukes på ulike måter for å lage mer effektive instruksjoner:

- **Eksempler** – I stedet for å fortelle modellen hva den skal gjøre med en uttrykkelig instruksjon kan du gi den eksempler på hva den skal gjøre, og la den utlede mønsteret.
- **Signaler** – Følg instruksjonen med et «signal» som legger føringer for fullføringen og styrer modellen mot mer relevante svar.
- **Maler** – Dette er repeterbare «oppskrifter» for prompter med plassholdere (variabler) som kan tilpasses med data for bestemte bruksområder.

La oss se på disse i praksis.

### Bruk av eksempler

Dette er en tilnærming der du bruker primærinnholdet til å «mate modellen» med eksempler på ønsket resultat for en gitt instruksjon, og lar den utlede mønsteret for resultatet. Avhengig av hvor mange eksempler du gir, kan vi bruke prompting uten eksempler, prompting med ett eksempel, prompting med noen få eksempler osv.

Prompten består nå av tre komponenter:

- En oppgavebeskrivelse
- Noen få eksempler på ønsket resultat
- Starten på et nytt eksempel (som blir en implisitt oppgavebeskrivelse)

| Læringstype | Prompt (Inndata)                                                                                                                                        | Fullføring (Utdata)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Uten eksempler     | «The Sun is Shining». Oversett til spansk                                                                                                            | «El Sol está brillando».    |
| Med ett eksempel      | «The Sun is Shining» => «El Sol está brillando». <br> «It's a Cold and Windy Day» =>                                                                 | «Es un día frío y ventoso». |
| Med noen få eksempler      | Spilleren løp rundt basene => Baseball <br/> Spilleren slo en ess => Tennis <br/> Spilleren slo en sekser => Cricket <br/> Spilleren satte en slam dunk => | Basketball                  |
|               |                                                                                                                                                       |                             |

Legg merke til at vi måtte gi en uttrykkelig instruksjon («Oversett til spansk») når vi brukte prompting uten eksempler, mens instruksjonen utledes i eksemplet med ett eksempel. Eksemplet med noen få eksempler viser hvordan flere eksempler gjør at modellene kan trekke mer nøyaktige slutninger uten ekstra instruksjoner.

### Promptsignaler

En annen teknikk for å bruke primærinnhold er å gi _signaler_ i stedet for eksempler. I dette tilfellet gir vi modellen et lite dytt i riktig retning ved å _starte den_ med et utdrag som gjenspeiler det ønskede svarformatet. Modellen «tar signalet» og fortsetter i samme stil.

| Antall signaler | Prompt (Inndata)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Fullføring (Utdata)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter er den femte planeten fra solen og den største i solsystemet. Den er en gasskjempe med en masse som er en tusendel av solens, men to og en halv ganger større enn massen til alle de andre planetene i solsystemet til sammen. Jupiter er et av de klareste objektene som er synlige for det blotte øye på nattehimmelen, og har vært kjent for gamle sivilisasjoner siden før nedtegnet historie. <br/>**Oppsummer dette**                                       | Jupiter er den største planeten i solsystemet vårt og den femte fra solen. Den er en gasskjempe med en masse på 1/tusendel av solens, men den er tyngre enn alle de andre planetene til sammen. Gamle sivilisasjoner har kjent til Jupiter lenge, og den er lett å se på nattehimmelen.. |
| 1              | Jupiter er den femte planeten fra solen og den største i solsystemet. Den er en gasskjempe med en masse som er en tusendel av solens, men to og en halv ganger større enn massen til alle de andre planetene i solsystemet til sammen. Jupiter er et av de klareste objektene som er synlige for det blotte øye på nattehimmelen, og har vært kjent for gamle sivilisasjoner siden før nedtegnet historie. <br/>**Oppsummer dette** <br/> Det vi lærte, er at Jupiter | er den femte planeten fra solen og den største i solsystemet. Den er en gasskjempe med en masse som er en tusendel av solens, men to og en halv ganger større enn massen til alle de andre planetene til sammen. Den er lett å se med det blotte øye og har vært kjent siden oldtiden.                        |
| 2              | Jupiter er den femte planeten fra solen og den største i solsystemet. Den er en gasskjempe med en masse som er en tusendel av solens, men to og en halv ganger større enn massen til alle de andre planetene i solsystemet til sammen. Jupiter er et av de klareste objektene som er synlige for det blotte øye på nattehimmelen, og har vært kjent for gamle sivilisasjoner siden før nedtegnet historie. <br/>**Oppsummer dette** <br/> De tre viktigste tingene vi lærte:         | 1. Jupiter er den femte planeten fra solen og den største i solsystemet. <br/> 2. Den er en gasskjempe med en masse på en tusendel av solens ...<br/> 3. Jupiter har vært synlig for det blotte øye siden oldtiden ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Promptmaler

En promptmal er en _forhåndsdefinert oppskrift på en prompt_ som kan lagres og brukes på nytt ved behov for å skape mer konsistente brukeropplevelser i stor skala. I sin enkleste form er den bare en samling prompteksempler, som [dette fra OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) som inneholder både de interaktive promptkomponentene (bruker- og systemmeldinger) og det API-baserte forespørselsformatet – for å støtte gjenbruk.

I en mer kompleks form, som [dette eksemplet fra LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) inneholder den _plassholdere_ som kan erstattes med data fra en rekke kilder (brukerinndata, systemkontekst, eksterne datakilder osv.) for å generere en prompt dynamisk. Dette gjør det mulig for oss å opprette et bibliotek med gjenbrukbare prompter som kan brukes til å skape konsistente brukeropplevelser **programmatisk** i stor skala.

Den virkelige verdien av maler ligger til slutt i muligheten til å opprette og publisere _promptbiblioteker_ for vertikale bruksområder – der promptmalen er _optimalisert_ for å gjenspeile kontekst eller eksempler som er spesifikke for applikasjonen, og som gjør svarene mer relevante og nøyaktige for den tiltenkte målgruppen. Et godt eksempel på denne tilnærmingen er [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) -depotet, som samler et bibliotek med prompter for utdanningsområdet, med vekt på viktige mål som undervisningsplanlegging, læreplandesign, veiledning av elever osv.

## Støtteinnhold

Hvis vi tenker på promptkonstruksjon som bestående av en instruksjon (oppgave) og et mål (primærinnhold), er _sekundærinnhold_ som ekstra kontekst vi gir for å **påvirke resultatet på en eller annen måte**. Det kan være justeringsparametere, formateringsinstruksjoner, emnetaksonomier osv. som kan hjelpe modellen med å _tilpasse_ svaret sitt slik at det passer til brukerens ønskede mål eller forventninger.

For eksempel: Gitt en kurskatalog med omfattende metadata (navn, beskrivelse, nivå, metadatakoder, instruktør osv.) for alle tilgjengelige kurs i læreplanen:

- kan vi definere en instruksjon om å «oppsummere kurskatalogen for høsten 2023»
- kan vi bruke primærinnholdet til å gi noen få eksempler på ønsket resultat
- kan vi bruke sekundærinnholdet til å identifisere de fem viktigste «kodene».

Nå kan modellen gi en oppsummering i formatet som vises i eksemplene – men hvis et resultat har flere koder, kan den prioritere de fem kodene som er identifisert i sekundærinnholdet.

---

<!--
LESSON TEMPLATE:
Denne enheten bør dekke kjernebegrepet #1.
Forsterk begrepet med eksempler og referanser.

BEGREPET #3:
Teknikker for promptutforming.
Hva er noen grunnleggende teknikker for promptutforming?
Illustrer det med noen øvelser.
-->

## Beste praksis for promptutforming

Nå som vi vet hvordan prompter kan bli _utformet_, kan vi begynne å tenke på hvordan vi kan _utforme_ dem i tråd med beste praksis. Vi kan dele dette i to deler – å ha riktig _tankesett_ og bruke riktige _teknikker_.

### Tankesett for promptutforming

Promptutforming er en prosess med prøving og feiling, så ha tre overordnede veiledende faktorer i mente:

1. **Fagkunnskap er viktig.** Svarenes nøyaktighet og relevans avhenger av _fagområdet_ som applikasjonen eller brukeren opererer innenfor. Bruk intuisjonen og fagkunnskapen din til å **tilpasse teknikkene** ytterligere. Definer for eksempel _fagområdespesifikke personligheter_ i systempromptene dine, eller bruk _fagområdespesifikke maler_ i brukerpromptene dine. Legg til supplerende innhold som gjenspeiler kontekster som er spesifikke for fagområdet, eller bruk _fagområdespesifikke signaler og eksempler_ for å lede modellen mot velkjente bruksmønstre.

2. **Kjennskap til modellen er viktig.** Vi vet at modeller av natur er stokastiske. Men implementasjoner av modeller kan også variere når det gjelder treningsdatasettet de bruker (forhåndstrent kunnskap), funksjonene de tilbyr (f.eks. via API eller SDK) og hvilken type innhold de er optimalisert for (f.eks. kode kontra bilder kontra tekst). Sett deg inn i styrkene og begrensningene til modellen du bruker, og bruk denne kunnskapen til å _prioritere oppgaver_ eller lage _tilpassede maler_ som er optimalisert for modellens funksjoner.

3. **Iterasjon og validering er viktig.** Modellene utvikler seg raskt, og det gjør også teknikkene for promptutforming. Som fagperson på området kan du ha annen kontekst eller andre kriterier for _din_ spesifikke applikasjon, som kanskje ikke gjelder for det bredere fagmiljøet. Bruk verktøy og teknikker for promptutforming til å «komme raskt i gang» med å utforme prompter, og iterer deretter og valider resultatene ved hjelp av din egen intuisjon og fagkunnskap. Noter innsikten din og opprett en **kunnskapsbase** (f.eks. promptbiblioteker) som andre kan bruke som et nytt utgangspunkt for raskere iterasjoner senere.

## Beste praksis

La oss nå se på vanlig anbefalt beste praksis fra [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) og [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) -fagfolk.

| Hva                              | Hvorfor                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Evaluer de nyeste modellene.       | Nyere modellgenerasjoner har sannsynligvis bedre funksjoner og kvalitet, men kan også medføre høyere kostnader. Evaluer virkningen av dem før du bestemmer deg for om du skal migrere.                                                                                |
| Skill mellom instruksjoner og kontekst   | Undersøk om modell/leverandøren din definerer _skilletegn_ for å skille tydeligere mellom instruksjoner, primærinnhold og sekundærinnhold. Dette kan hjelpe modeller med å tilordne vekter mer nøyaktig til tokenene.                                                         |
| Vær spesifikk og tydelig             | Gi flere detaljer om ønsket kontekst, resultat, lengde, format, stil osv. Dette vil forbedre både kvaliteten og konsistensen på svarene. Ta vare på oppskrifter i gjenbrukbare maler.                                                          |
| Beskrivende språk og eksempler      | Modeller kan reagere bedre på en «vis og fortell»-tilnærming. Begynn med en `zero-shot` tilnærming der du gir modellen en instruksjon (men ingen eksempler) og prøv deretter `few-shot` som en forbedring å gi den noen eksempler på ønsket resultat. Bruk analogier. |
| Bruk signaler for å sette i gang fullføringer | Styr modellen mot ønsket resultat ved å gi den noen innledende ord eller fraser som den kan bruke som utgangspunkt for svaret.                                                                                                               |
| Gjenta viktige poenger                       | Noen ganger må du kanskje gjenta deg selv overfor modellen. Gi instruksjoner både før og etter hovedinnholdet, bruk en instruksjon og et signal osv. Iterer og valider for å finne ut hva som fungerer.                                                         |
| Rekkefølgen er viktig                     | Rekkefølgen du presenterer informasjonen for modellen i, kan påvirke resultatet, også i eksempler den lærer av, på grunn av en skjevhet mot det nyeste. Prøv ulike alternativer for å finne ut hva som fungerer best.                                                               |
| Gi modellen en «utvei»           | Gi modellen en _reserve-_ respons den kan gi hvis den av en eller annen grunn ikke klarer å fullføre oppgaven. Dette kan redusere risikoen for at modellen genererer uriktige eller oppdiktede svar.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Som med all beste praksis bør du huske at _resultatene kan variere_ avhengig av modellen, oppgaven og fagområdet. Bruk dette som et utgangspunkt, og iterer for å finne ut hva som fungerer best for deg. Evaluer prosessen for promptutforming kontinuerlig på nytt etter hvert som nye modeller og verktøy blir tilgjengelige, med fokus på hvor godt prosessen kan skaleres og på svarenes kvalitet.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Oppgave

Gratulerer! Du har kommet til slutten av leksjonen! Nå er det på tide å prøve noen av konseptene og teknikkene med ekte eksempler!

I oppgaven skal vi bruke en Jupyter Notebook med øvelser du kan løse interaktivt. Du kan også utvide Notebook-filen med egne Markdown- og kodeceller for å utforske ideer og teknikker på egen hånd.

### Kom i gang ved å forke repositoriet, og deretter

- (Anbefalt) Start GitHub Codespaces
- (Alternativt) Klon repositoriet til din lokale enhet, og bruk det med Docker Desktop
- (Alternativt) Åpne Notebook-filen i det foretrukne kjøremiljøet ditt for Notebook-filer.

### Konfigurer deretter miljøvariablene

- Kopier `.env.copy` -filen fra roten av repositoriet til `.env` og fyll inn `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` - og `AZURE_OPENAI_DEPLOYMENT` -verdiene. Gå tilbake til [delen Læringssandkasse](#learning-sandbox) for å finne ut hvordan.

### Åpne deretter Jupyter Notebook

- Velg kjøretidskjernen. Hvis du bruker alternativ 1 eller 2, velger du **Python (GenAI-kurset)**, Python 3.14.11-kjernen som leveres av utviklingscontaineren.

Nå er alt klart til å kjøre øvelsene. Merk at det ikke finnes _riktige og gale_ svar her – målet er bare å utforske ulike muligheter gjennom prøving og feiling, og å utvikle en intuisjon for hva som fungerer for en gitt modell og et gitt applikasjonsområde.

_Derfor finnes det ingen kodesvar i denne leksjonen. I stedet inneholder Notebook-filen Markdown-celler med tittelen «Min løsning:» som viser et eksempel på et resultat til referanse._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Kunnskapstest

Hvilket av følgende er en god prompt som følger noen fornuftige anbefalinger for beste praksis?

1. Vis meg et bilde av en rød bil
2. Vis meg et bilde av en rød Volvo XC90 parkert ved en klippe mens solen går ned
3. Vis meg et bilde av en rød Volvo XC90

A: 2, det er den beste prompten fordi den beskriver «hva» og er konkret (ikke en hvilken som helst bil, men et bestemt merke og en bestemt modell) og den beskriver også omgivelsene. Alternativ 3 er nest best, siden den også inneholder mye beskrivelse.

## 🚀 Utfordring

Se om du kan bruke teknikken med «signaler» i prompten: Fullfør setningen «Vis meg et bilde av en rød Volvo, og ». Hva svarer den, og hvordan ville du forbedret prompten?

## Godt jobbet! Fortsett læringen

Vil du lære mer om ulike konsepter innen promptutforming? Gå til [siden for videre læring](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for å finne flere gode ressurser om dette emnet.

Gå videre til leksjon 5, der vi ser på [avanserte promptteknikker](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->