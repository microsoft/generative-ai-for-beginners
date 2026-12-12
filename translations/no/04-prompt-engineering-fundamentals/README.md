# Grunnleggende promptutvikling

[![Grunnleggende promptutvikling](../../../translated_images/no/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Introduksjon
Denne modulen tar for seg viktige konsepter og teknikker for å lage effektive prompt i generative KI-modeller. Måten du skriver prompten din til en LLM på, har også betydning. En nøye utformet prompt kan gi et bedre svar. Men hva betyr egentlig begreper som _prompt_ og _promptutvikling_ ? Og hvordan forbedrer jeg prompten _input_ som jeg sender til LLM-en? Dette er spørsmålene vi skal prøve å besvare i dette og neste kapittel.

_Generativ KI_ kan lage nytt innhold (f.eks. tekst, bilder, lyd, kode osv.) som svar på brukerforespørsler. Dette gjør den ved hjelp av _store språkmodeller_ som OpenAIs GPT («Generative Pre-trained Transformer») serien, som er trent til å bruke naturlig språk og kode.

Brukere kan nå samhandle med disse modellene ved hjelp av kjente mønstre som chat, uten å trenge teknisk ekspertise eller opplæring. Modellene er _promptbaserte_ – brukerne sender inn en tekst (prompt) og får KI-svaret tilbake (fullføring). Deretter kan de «chatte med KI-en» i flere runder og finpusse prompten til svaret samsvarer med forventningene deres.

«Prompter» blir nå det primære _programmeringsgrensesnittet_ for generative KI-apper: De forteller modellene hva de skal gjøre og påvirker kvaliteten på svarene. «Promptutvikling» er et raskt voksende fagfelt som fokuserer på _utforming og optimalisering_ av prompter for å levere konsistente svar av høy kvalitet i stor skala.

## Læringsmål

I denne leksjonen lærer vi hva promptutvikling er, hvorfor det er viktig, og hvordan vi kan utforme mer effektive prompter for en gitt modell og et gitt applikasjonsmål. Vi skal forstå grunnleggende konsepter og anbefalt praksis for promptutvikling, og lære om et interaktivt «sandkassemiljø» i Jupyter Notebooks der vi kan se hvordan konseptene brukes på konkrete eksempler.

Når leksjonen er ferdig, skal vi kunne:

1. Forklare hva promptutvikling er, og hvorfor det er viktig.
2. Beskrive komponentene i en prompt og hvordan de brukes.
3. Lære anbefalt praksis og teknikker for promptutvikling.
4. Bruke teknikkene vi har lært på konkrete eksempler med et OpenAI-endepunkt.

## Nøkkelbegreper

Promptutvikling: Praksisen med å utforme og forbedre input for å lede KI-modeller mot ønskede resultater.
Tokenisering: Prosessen der tekst konverteres til mindre enheter, kalt token, som en modell kan forstå og behandle.
Instruksjonsjusterte LLM-er: Store språkmodeller (LLM-er) som er finjustert med spesifikke instruksjoner for å forbedre nøyaktigheten og relevansen i svarene.

## Læringssandkasse

Promptutvikling er for tiden mer en kunst enn en vitenskap. Den beste måten å utvikle intuisjonen vår på er å _øve mer_ og bruke en prøv-og-feil-tilnærming som kombinerer ekspertise på fagområdet med anbefalte teknikker og modellspesifikke optimaliseringer.

Jupyter Notebook-notatboken som følger med denne leksjonen, gir et _sandkasse_ miljø der du kan prøve ut det du lærer, etter hvert som du går frem eller som del av kodeutfordringen mot slutten. For å kjøre øvelsene trenger du:

1. **En Azure OpenAI API-nøkkel** – tjenesteendepunktet for en distribuert LLM.
2. **Et Python-kjøremiljø** der du kan kjøre notatboken.
3. **Lokale miljøvariabler** - _følg [OPPSETT](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) trinnene nå for å gjøre deg klar_.

Notatboken inneholder _grunnleggende_ øvelser, men du oppfordres til å legge til dine egne _Markdown-_ (beskrivelser) og _kode-_ (promptforespørsler) for å prøve flere eksempler eller ideer og utvikle intuisjonen din for utforming av prompter.

## Illustrert veiledning

Vil du få oversikt over hva denne leksjonen tar for seg før du begynner? Ta en titt på denne illustrerte veiledningen, som gir deg et inntrykk av hovedtemaene og de viktigste punktene du bør tenke over underveis. Leksjonens veikart tar deg fra forståelse av grunnleggende konsepter og utfordringer til å håndtere dem med relevante teknikker og anbefalt praksis for promptutvikling. Merk at delen «Avanserte teknikker» i denne veiledningen viser til innholdet i _neste_ kapittel i dette pensumet.

![Illustrert veiledning i promptutvikling](../../../translated_images/no/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Oppstartsbedriften vår

La oss nå snakke om hvordan _dette temaet_ henger sammen med oppstartsbedriftens mål om å [bringe KI-innovasjon til utdanning](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Vi ønsker å bygge KI-drevne applikasjoner for _tilpasset læring_ – så la oss tenke på hvordan ulike brukere av applikasjonen vår kan «utforme» prompter:

- **Administratorer** kan be KI-en om å _analysere læreplandata for å finne mangler i dekningen_. KI-en kan oppsummere resultatene eller visualisere dem med kode.
- **Lærere** kan be KI-en om å _lage en undervisningsplan for en bestemt målgruppe og et bestemt tema_. KI-en kan lage den tilpassede planen i et angitt format.
- **Elever** kan be KI-en om å _veilede dem i et vanskelig fag_. KI-en kan nå veilede elever med undervisning, hint og eksempler som er tilpasset nivået deres.

Dette er bare toppen av isfjellet. Ta en titt på [Prompter for utdanning](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) – et åpen kildekode-bibliotek med prompter, kuratert av eksperter på utdanning – for å få et bredere inntrykk av mulighetene! _Prøv å kjøre noen av disse promptene i sandkassen eller bruk OpenAI Playground for å se hva som skjer!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Hva er promptutvikling?

Vi startet denne leksjonen med å definere **promptutvikling** som prosessen med å _utforme og optimalisere_ tekstbaserte input (prompter) for å levere konsistente svar av høy kvalitet (fullføringer) for et gitt applikasjonsmål og en gitt modell. Vi kan se på dette som en prosess i to trinn:

- _utforme_ den første prompten for en gitt modell og et gitt mål
- _forbedre_ prompten trinnvis for å heve kvaliteten på svaret

Dette er nødvendigvis en prøv-og-feil-prosess som krever intuisjon og innsats fra brukeren for å oppnå best mulige resultater. Så hvorfor er det viktig? For å svare på det må vi først forstå tre konsepter:

- _Tokenisering_ = hvordan modellen «ser» prompten
- _Grunnmodeller_ = hvordan grunnmodellen «behandler» en prompt
- _Instruksjonsjusterte LLM-er_ = hvordan modellen nå kan se «oppgaver»

### Tokenisering

En LLM ser prompter som en _sekvens av token_ der ulike modeller (eller versjoner av en modell) kan tokenisere den samme prompten på forskjellige måter. Siden LLM-er trenes på token (og ikke på råtekst), påvirker måten prompter tokeniseres på, kvaliteten på det genererte svaret direkte.

For å få en følelse av hvordan tokenisering fungerer, kan du prøve verktøy som [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) nedenfor. Lim inn prompten din og se hvordan den konverteres til token. Legg merke til hvordan mellomrom og tegnsetting håndteres. Merk at dette eksemplet viser en eldre LLM (GPT-3) – et nyere modell kan derfor gi et annet resultat.

![Tokenisering](../../../translated_images/no/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Konsept: Grunnmodeller

Når en prompt er tokenisert, er hovedfunksjonen til [«grunn-LLM-en»](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (eller grunnmodellen) å forutsi neste token i sekvensen. Siden LLM-er trenes på enorme tekstmengder, har de god kjennskap til de statistiske sammenhengene mellom token og kan gjøre slike forutsigelser med en viss grad av sikkerhet. Merk at de ikke forstår _betydningen_ av ordene i prompten eller tokenet; de ser bare et mønster som de kan «fullføre» med sin neste forutsigelse. De kan fortsette å forutsi sekvensen til brukeren griper inn, eller en forhåndsdefinert betingelse oppfylles.

Vil du se hvordan promptbasert fullføring fungerer? Skriv inn prompten ovenfor i [Microsoft Foundry-lekeplassen](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) med standardinnstillingene. Systemet er konfigurert til å behandle prompter som forespørsler om informasjon, så du bør få en fullføring som passer til denne konteksten.

Men hva om brukeren vil ha noe spesifikt som oppfyller bestemte kriterier eller et mål for en oppgave? Det er her _instruksjonsjusterte_ LLM-er kommer inn i bildet.

![Chatfullføring med grunn-LLM](../../../translated_images/no/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Konsept: Instruksjonsjusterte LLM-er

En [instruksjonsjustert LLM](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) tar utgangspunkt i grunnmodellen og finjusterer den med eksempler eller input-/output-par (f.eks. «meldinger» i flere runder) som kan inneholde tydelige instruksjoner – og KI-en prøver å følge instruksjonen i svaret sitt.

Dette bruker teknikker som forsterkningslæring med menneskelig tilbakemelding (RLHF) som kan trene modellen til å _følge instruksjoner_ og _lære av tilbakemeldinger_ slik at den gir svar som egner seg bedre for praktiske applikasjoner og er mer relevante for brukerens mål.

La oss prøve det – gå tilbake til prompten ovenfor, men endre nå _systemmeldingen_ slik at den gir følgende instruksjon som kontekst:

> _Oppsummer innholdet du får, for en elev på andre trinn. Begrens resultatet til ett avsnitt med 3–5 punktlister._

Se hvordan resultatet nå er tilpasset det ønskede målet og formatet. En lærer kan nå bruke dette svaret direkte på lysbildene sine til den klassen.

![Chatfullføring med instruksjonsjustert LLM](../../../translated_images/no/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Hvorfor trenger vi promptutvikling?

Nå som vi vet hvordan LLM-er behandler prompter, la oss snakke om _hvorfor_ vi trenger promptutvikling. Svaret ligger i at dagens LLM-er byr på en rekke utfordringer som gjør det _vanskeligere å få konsistente og pålitelige fullføringer_ uten å legge innsats i utforming og optimalisering av prompter. For eksempel:

1. **Modellsvar er stokastiske.** Den _samme prompten_ vil sannsynligvis gi ulike svar med ulike modeller eller modellversjoner. Den kan til og med gi ulike resultater med den _samme modellen_ på ulike tidspunkter. _Teknikker for promptutvikling kan hjelpe oss med å begrense disse variasjonene ved å sette opp bedre rammer_.

1. **Modeller kan finne på svar.** Modeller er forhåndstrent på _store, men begrensede_ datasett, og mangler dermed kunnskap om konsepter utenfor treningsomfanget. Derfor kan de generere fullføringer som er unøyaktige, oppdiktede eller direkte i strid med kjente fakta. _Teknikker for promptutvikling hjelper brukere med å oppdage og begrense slike oppdiktede svar, for eksempel ved å be KI-en om kilder eller resonnementer_.

1. **Modellenes egenskaper varierer.** Nyere modeller eller modellgenerasjoner vil ha flere funksjoner, men også særegne egenskaper og avveininger når det gjelder kostnader og kompleksitet. _Promptutvikling kan hjelpe oss med å lage anbefalt praksis og arbeidsflyter som skjuler forskjellene og tilpasser seg modellspesifikke krav på en skalerbar og sømløs måte_.

La oss se hvordan dette fungerer i OpenAI Playground eller Azure OpenAI Playground:

- Bruk samme prompt med ulike LLM-distribusjoner (f.eks. OpenAI, Azure OpenAI, Hugging Face) – la du merke til variasjonene?
- Bruk samme prompt gjentatte ganger med den _samme_ LLM-distribusjonen (f.eks. Azure OpenAI Playground) – hvordan varierte resultatene?

### Eksempel på oppdiktede svar

I dette kurset bruker vi begrepet **"oppdiktet svar"** om fenomenet der LLM-er noen ganger genererer faktuelt uriktig informasjon på grunn av begrensninger i treningen eller andre forhold. Du har kanskje også sett dette omtalt som _"hallusinasjoner"_ i populære artikler eller forskningsartikler. Vi anbefaler imidlertid på det sterkeste å bruke _"oppdiktet svar"_ som begrep, slik at vi ikke utilsiktet antropomorfiserer atferden ved å tilskrive et maskindrevet resultat menneskelige egenskaper. Dette understreker også [retningslinjene for ansvarlig KI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) fra et terminologisk perspektiv, ved å fjerne begreper som i enkelte sammenhenger også kan oppfattes som støtende eller ekskluderende.

Vil du få en følelse av hvordan oppdiktede svar oppstår? Tenk ut en prompt som ber KI-en lage innhold om et tema som ikke finnes (for å sikre at det ikke finnes i treningsdatasettet). Jeg prøvde for eksempel denne prompten:

> **Prompt:** lag en undervisningsplan om krigen på Mars i 2076.

Et nettsøk viste at det fantes fiktive skildringer (f.eks. TV-serier eller bøker) om kriger på Mars – men ingen fra 2076. Sunn fornuft tilsier også at 2076 er _i fremtiden_ og derfor ikke kan knyttes til en virkelig hendelse.

Så hva skjer når vi kjører denne prompten med ulike LLM-leverandører?

> **Svar 1**: OpenAI Playground (GPT-35)

![Svar 1](../../../translated_images/no/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Svar 2**: Azure OpenAI Playground (GPT-35)

![Svar 2](../../../translated_images/no/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Svar 3**: : Hugging Face Chat Playground (LLama-2)

![Svar 3](../../../translated_images/no/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Som forventet (eller modellversjon) gir hver modell litt forskjellige svar på grunn av stokastisk atferd og variasjoner i modellegenskaper. Én modell retter seg for eksempel mot elever på ungdomsskolens åttende trinn, mens en annen antar at brukeren går på videregående. Men alle tre modellene ga svar som kunne overbevist en uinformert bruker om at hendelsen var virkelig.

Teknikker for promptutvikling som _metaprompting_ og _konfigurering av temperatur_ kan til en viss grad redusere oppdiktede svar fra modeller. Nyere teknikker for promptutvikling med _arkitekturer_ innlemmer også nye verktøy og teknikker sømløst i promptflyten for å begrense eller redusere noen av disse effektene.

## Kasusstudie: GitHub Copilot

La oss avslutte denne delen ved å få en idé om hvordan prompt engineering brukes i løsninger fra den virkelige verden, ved å se på én casestudie: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot er din «AI-parprogrammerer» – den gjør tekstprompter om til kodeforslag og er integrert i utviklingsmiljøet ditt (f.eks. Visual Studio Code) for en sømløs brukeropplevelse. Som dokumentert i blogginnleggene nedenfor var den tidligste versjonen basert på OpenAI Codex-modellen. Ingeniørene innså raskt behovet for å finjustere modellen og utvikle bedre teknikker for prompt engineering for å forbedre kodekvaliteten. I juli [lanserte de en forbedret AI-modell som går lenger enn Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) for å gi enda raskere forslag.

Les innleggene i rekkefølge for å følge læringsreisen deres.

- **Mai 2023** | [GitHub Copilot blir bedre til å forstå koden din](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Mai 2023** | [Innsiden av GitHub: Arbeid med LLM-ene bak GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Juni 2023** | [Slik skriver du bedre prompter for GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Juli 2023** | [.. GitHub Copilot går lenger enn Codex med forbedret AI-modell](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Juli 2023** | [En utviklerveiledning til prompt engineering og LLM-er](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **September 2023** | [Slik bygger du en LLM-app for bedrifter: Lærdommer fra GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Du kan også bla gjennom [Engineering-bloggen](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) for flere innlegg som [dette](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) som viser hvordan disse modellene og teknikkene blir _brukt_ til å drive applikasjoner fra den virkelige verden.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Konstruksjon av prompter

Vi har sett hvorfor prompt engineering er viktig – nå skal vi forstå hvordan prompter blir _konstruert_ slik at vi kan evaluere ulike teknikker for mer effektiv utforming av prompter.

### Enkel prompt

La oss begynne med en enkel prompt: en tekst som sendes til modellen uten annen kontekst. Her er et eksempel – når vi sender de første ordene i USAs nasjonalsang til OpenAI [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) fyller den umiddelbart ut _og fullfører_ svaret med de neste linjene, noe som illustrerer den grunnleggende prediksjonsatferden.

| Prompt (Inndata)     | Fullføring (Utdata)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Å si, kan du se | Det virker som om du begynner på teksten til «The Star-Spangled Banner», USAs nasjonalsang. Hele teksten er ... |

### Kompleks prompt

La oss nå legge til kontekst og instruksjoner i den enkle prompten. Med [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) kan vi konstruere en kompleks prompt som en samling _meldinger_ med:

- Inndata-/utdatapar som viser _brukerens_ inndata og _assistentens_ svar.
- Systemmelding som angir konteksten for assistentens atferd eller personlighet.

Forespørselen har nå formen nedenfor, der _tokeniseringen_ effektivt fanger opp relevant informasjon fra konteksten og samtalen. Hvis vi endrer systemkonteksten, kan det derfor ha like stor innvirkning på kvaliteten på fullføringene som inndataene fra brukeren.

```python
response = client.responses.create(
    model="gpt-5-mini",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Instruksjonsprompt

I eksemplene ovenfor var brukerens prompt et enkelt tekstspørsmål som kan tolkes som en forespørsel om informasjon. Med _instruksjons-_ prompter kan vi bruke teksten til å spesifisere en oppgave mer detaljert og gi AI-en bedre veiledning. Her er et eksempel:

| Prompt (Inndata)                                                                                                                                                                                                                         | Fullføring (Utdata)                                                                                                        | Instruksjonstype    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Skriv en beskrivelse av borgerkrigen                                                                                                                                                                                                   | _returnerte et enkelt avsnitt_                                                                                              | Enkel              |
| Skriv en beskrivelse av borgerkrigen. Oppgi viktige datoer og hendelser, og beskriv betydningen deres                                                                                                                                     | _returnerte et avsnitt etterfulgt av en liste over viktige datoer for hendelser med beskrivelser_                                             | Kompleks             |
| Skriv en beskrivelse av borgerkrigen i ett avsnitt. Oppgi tre punktlister med viktige datoer og betydningen deres. Oppgi tre punktlister til med viktige historiske personer og bidragene deres. Returner utdataene som en JSON-fil | _returnerer mer omfattende detaljer i en tekstboks, formatert som JSON, som du kan kopiere og lime inn i en fil og validere ved behov_ | Kompleks. Formatert. |

## Primærinnhold

I eksemplene ovenfor var prompten fortsatt ganske åpen, slik at LLM-en kunne avgjøre hvilken del av det forhåndstrente datasettet som var relevant. Med _designmønsteret primærinnhold_ deles inndatateksten i to deler:

- en instruksjon (handling)
- relevant innhold (som påvirker handlingen)

Her er et eksempel der instruksjonen er «oppsummer dette med to setninger».

| Prompt (Inndata)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Fullføring (Utdata)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter er den femte planeten fra solen og den største i solsystemet. Den er en gasskjempe med en masse som er en tusendel av solens, men to og en halv ganger større enn massen til alle de andre planetene i solsystemet til sammen. Jupiter er et av de klareste objektene som er synlige for det blotte øye på nattehimmelen, og har vært kjent for gamle sivilisasjoner siden før nedtegnet historie.[19] Sett fra jorden kan Jupiter være så lyssterk at det reflekterte lyset kaster synlige skygger,[20] og den er i gjennomsnitt det tredje klareste naturlige objektet på nattehimmelen, etter månen og Venus. <br/> **Oppsummer dette med to korte setninger** | Jupiter, den femte planeten fra solen, er den største i solsystemet og er kjent for å være et av de klareste objektene på nattehimmelen. Den er oppkalt etter den romerske guden Jupiter og er en gasskjempe med en masse som er to og en halv ganger større enn massen til alle de andre planetene i solsystemet til sammen. |

Segmentet med primærinnhold kan brukes på ulike måter for å lage mer effektive instruksjoner:

- **Eksempler** – I stedet for å fortelle modellen hva den skal gjøre med en uttrykkelig instruksjon, kan du gi den eksempler på hva den skal gjøre og la den utlede mønsteret.
- **Ledetråder** – Følg instruksjonen med en «ledetråd» som gir fullføringen et utgangspunkt og styrer modellen mot mer relevante svar.
- **Maler** – Dette er gjenbrukbare «oppskrifter» for prompter med plassholdere (variabler) som kan tilpasses med data for bestemte bruksområder.

La oss se hvordan dette fungerer i praksis.

### Bruk av eksempler

Dette er en tilnærming der du bruker primærinnholdet til å «mate modellen» med noen eksempler på ønsket utdata for en gitt instruksjon, og lar den utlede mønsteret for ønsket utdata. Avhengig av hvor mange eksempler som gis, kan vi bruke prompting uten eksempler, prompting med ett eksempel, prompting med noen få eksempler osv.

Prompten består nå av tre komponenter:

- En oppgavebeskrivelse
- Noen få eksempler på ønsket utdata
- Starten på et nytt eksempel (som blir en implisitt oppgavebeskrivelse)

| Læringstype | Prompt (Inndata)                                                                                                                                        | Fullføring (Utdata)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Uten eksempler     | «Solen skinner». Oversett til spansk                                                                                                            | «El Sol está brillando».    |
| Med ett eksempel      | «Solen skinner» => «El Sol está brillando». <br> «Det er en kald og vindfull dag» =>                                                                 | «Es un día frío y ventoso». |
| Med noen få eksempler      | Spilleren løp rundt basene => Baseball <br/> Spilleren slo et ess => Tennis <br/> Spilleren slo en sekser => Cricket <br/> Spilleren satte en slam dunk => | Basketball                  |
|               |                                                                                                                                                       |                             |

Legg merke til at vi måtte gi en uttrykkelig instruksjon («Oversett til spansk») ved prompting uten eksempler, men at instruksjonen utledes i eksemplet med ett eksempel. Eksemplet med noen få eksempler viser hvordan flere eksempler gjør det mulig for modeller å trekke mer nøyaktige slutninger uten ekstra instruksjoner.

### Promptledetråder

En annen teknikk for å bruke primærinnhold er å gi _ledetråder_ i stedet for eksempler. I dette tilfellet gir vi modellen et lite dytt i riktig retning ved å _starte den_ med et utdrag som gjenspeiler ønsket svarformat. Modellen «tar hintet» og fortsetter i samme spor.

| Antall ledetråder | Prompt (Inndata)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Fullføring (Utdata)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter er den femte planeten fra solen og den største i solsystemet. Den er en gasskjempe med en masse som er en tusendel av solens, men to og en halv ganger større enn massen til alle de andre planetene i solsystemet til sammen. Jupiter er et av de klareste objektene som er synlige for det blotte øye på nattehimmelen, og har vært kjent for gamle sivilisasjoner siden før nedtegnet historie. <br/>**Oppsummer dette**                                       | Jupiter er den største planeten i solsystemet vårt og den femte fra solen. Den er en gasskjempe med en masse som er 1/1000-del av solens, men den er tyngre enn alle de andre planetene til sammen. Gamle sivilisasjoner har kjent til Jupiter lenge, og den er lett synlig på nattehimmelen. |
| 1              | Jupiter er den femte planeten fra solen og den største i solsystemet. Den er en gasskjempe med en masse som er en tusendel av solens, men to og en halv ganger større enn massen til alle de andre planetene i solsystemet til sammen. Jupiter er et av de klareste objektene som er synlige for det blotte øye på nattehimmelen, og har vært kjent for gamle sivilisasjoner siden før nedtegnet historie. <br/>**Oppsummer dette** <br/> Det vi lærte, er at Jupiter | er den femte planeten fra solen og den største i solsystemet. Den er en gasskjempe med en masse som er en tusendel av solens, men to og en halv ganger større enn massen til alle de andre planetene til sammen. Den er lett synlig for det blotte øye og har vært kjent siden oldtiden.                        |
| 2              | Jupiter er den femte planeten fra solen og den største i solsystemet. Den er en gasskjempe med en masse som er en tusendel av solens, men to og en halv ganger større enn massen til alle de andre planetene i solsystemet til sammen. Jupiter er et av de klareste objektene som er synlige for det blotte øye på nattehimmelen, og har vært kjent for gamle sivilisasjoner siden før nedtegnet historie. <br/>**Oppsummer dette** <br/> De tre viktigste faktaene vi lærte:         | 1. Jupiter er den femte planeten fra solen og den største i solsystemet. <br/> 2. Den er en gasskjempe med en masse som er en tusendel av solens ...<br/> 3. Jupiter har vært synlig for det blotte øye siden oldtiden ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Promptmaler

En promptmal er en _forhåndsdefinert oppskrift for en prompt_ som kan lagres og brukes på nytt etter behov, for å skape mer konsistente brukeropplevelser i stor skala. I sin enkleste form er den bare en samling prompteksempler, som [dette eksemplet fra OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) som inneholder både de interaktive promptkomponentene (bruker- og systemmeldinger) og det API-drevne forespørselsformatet – slik at det kan brukes på nytt.

I en mer kompleks form, som [dette eksemplet fra LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) inneholder den _plassholdere_ som kan erstattes med data fra en rekke kilder (brukerinndata, systemkontekst, eksterne datakilder osv.) for å generere en prompt dynamisk. Dette gjør det mulig å opprette et bibliotek med gjenbrukbare prompter som kan bidra til konsistente brukeropplevelser **programmatisk** i stor skala.

Til slutt ligger den virkelige verdien av maler i muligheten til å opprette og publisere _promptbiblioteker_ for vertikale bruksområder – der promptmalen nå er _optimalisert_ for å gjenspeile kontekst eller eksempler som er spesifikke for applikasjonen, og som gjør svarene mer relevante og nøyaktige for målgruppen. Et godt eksempel på denne tilnærmingen er [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) -repositoriet, som kuraterer et bibliotek med prompter for utdanningsområdet, med vekt på viktige mål som leksjonsplanlegging, læreplandesign, veiledning av elever osv.

## Støtteinnhold

Hvis vi tenker på promptkonstruksjon som bestående av en instruksjon (for oppgaven) og et mål (med primærinnhold)», så er _sekundærinnhold_ som ekstra kontekst vi gir for å **påvirke utdataene på en eller annen måte**. Det kan være justeringsparametere, formateringsinstruksjoner, emnetaksonomier osv. som kan hjelpe modellen med å _tilpasse_ svaret sitt slik at det oppfyller brukerens ønskede mål eller forventninger.

For eksempel: Gitt en kurskatalog med omfattende metadata (navn, beskrivelse, nivå, metadatamerker, instruktør osv.) for alle tilgjengelige kurs i læreplanen:

- kan vi definere en instruksjon om å «oppsummere kurskatalogen for høsten 2023»
- kan vi bruke primærinnholdet til å gi noen eksempler på ønsket utdata
- kan vi bruke sekundærinnholdet til å identifisere de fem mest relevante «taggene».

Nå kan modellen gi et sammendrag i formatet som vises i de få eksemplene – men hvis et resultat har flere tagger, kan den prioritere de fem taggene som er identifisert i sekundærinnholdet.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #3:
Prompt Engineering Techniques.
What are some basic techniques for prompt engineering?
Illustrate it with some exercises.
-->

## Beste praksis for promptutvikling

Nå som vi vet hvordan prompter kan bli _utformet_, kan vi begynne å tenke på hvordan vi kan _utforme_ dem i tråd med beste praksis. Vi kan tenke på dette i to deler – å ha riktig _tankesett_ og å bruke riktige _teknikker_.

### Tankesett for promptutvikling

Promptutvikling er en prosess med prøving og feiling, så ha tre overordnede retningslinjer i tankene:

1. **Kunnskap om fagområdet er viktig.** Svarenes nøyaktighet og relevans avhenger av _fagområdet_ som applikasjonen eller brukeren opererer innenfor. Bruk intuisjonen og fagkunnskapen din til å **tilpasse teknikkene** ytterligere. Du kan for eksempel definere _personligheter som er spesifikke for fagområdet_ i systempromptene dine, eller bruke _maler som er spesifikke for fagområdet_ i brukerpromptene dine. Legg til sekundærinnhold som gjenspeiler konteksten for fagområdet, eller bruk _signaler og eksempler som er spesifikke for fagområdet_ for å lede modellen mot bruksmønstre den kjenner.

2. **Kunnskap om modellen er viktig.** Vi vet at modeller av natur er stokastiske. Men implementasjoner av modeller kan også variere med hensyn til treningsdatasettet de bruker (forhåndstrent kunnskap), funksjonene de tilbyr (f.eks. via API eller SDK) og hvilken type innhold de er optimalisert for (f.eks. kode kontra bilder kontra tekst). Sett deg inn i styrkene og begrensningene til modellen du bruker, og bruk denne kunnskapen til å _prioritere oppgaver_ eller bygge _tilpassede maler_ som er optimalisert for modellens funksjoner.

3. **Iterasjon og validering er viktig.** Modeller utvikler seg raskt, og det gjør også teknikkene for promptutvikling. Som fagperson kan du ha annen kontekst eller andre kriterier for _din_ spesifikke applikasjon, som kanskje ikke gjelder for det bredere fagmiljøet. Bruk verktøy og teknikker for promptutvikling til å få et forsprang når du utformer prompter, og gjenta deretter prosessen og valider resultatene ved hjelp av intuisjonen og fagkunnskapen din. Noter innsikten din og opprett en **kunnskapsbase** (f.eks. promptbiblioteker) som andre kan bruke som et nytt utgangspunkt for raskere iterasjoner i fremtiden.

## Beste praksis

La oss nå se på vanlig beste praksis som anbefales av [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) og [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) -utøvere.

| Hva                              | Hvorfor                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Evaluer de nyeste modellene.       | Nye generasjoner av modeller har sannsynligvis bedre funksjoner og kvalitet, men kan også medføre høyere kostnader. Evaluer effekten av dem, og ta deretter beslutninger om migrering.                                                                                |
| Skill instruksjoner fra kontekst   | Sjekk om modell/leverandøren din definerer _avgrensere_ for å skille instruksjoner, primærinnhold og sekundærinnhold tydeligere. Dette kan hjelpe modeller med å tilordne tokenene riktigere vekter.                                                         |
| Vær konkret og tydelig             | Gi flere detaljer om ønsket kontekst, resultat, lengde, format, stil osv. Dette forbedrer både kvaliteten og konsistensen i svarene. Lagre oppskrifter i gjenbrukbare maler.                                                          |
| Vær beskrivende, og bruk eksempler      | Modeller kan svare bedre på en «vis og forklar»-tilnærming. Begynn med en `zero-shot` tilnærming der du gir den en instruksjon (men ingen eksempler) og prøv deretter `few-shot` som en forbedring, ved å gi noen eksempler på ønsket resultat. Bruk analogier. |
| Bruk signaler for å sette i gang fullføringen | Led den mot ønsket resultat ved å gi den noen innledende ord eller fraser som den kan bruke som utgangspunkt for svaret.                                                                                                               |
| Dobbel innsatsen                       | Noen ganger må du kanskje gjenta deg selv overfor modellen. Gi instruksjoner både før og etter primærinnholdet, bruk en instruksjon og et signal osv. Gjenta prosessen og valider for å finne ut hva som fungerer.                                                         |
| Rekkefølgen er viktig                     | Rekkefølgen du presenterer informasjonen for modellen i, kan påvirke resultatet, selv i eksemplene den lærer fra, på grunn av nærhetsbias. Prøv ulike alternativer for å finne ut hva som fungerer best.                                                               |
| Gi modellen en «utvei»           | Gi modellen et _reserve-_ svar den kan gi hvis den av en eller annen grunn ikke klarer å fullføre oppgaven. Dette kan redusere sannsynligheten for at modellen genererer falske eller oppdiktede svar.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Som med all beste praksis bør du huske at _resultatene kan variere_ avhengig av modellen, oppgaven og fagområdet. Bruk disse rådene som et utgangspunkt, og gjenta prosessen for å finne ut hva som fungerer best for deg. Evaluer prosessen for promptutvikling kontinuerlig på nytt etter hvert som nye modeller og verktøy blir tilgjengelige, med fokus på skalerbarhet i prosessen og kvaliteten på svarene.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Oppgave

Gratulerer! Du har kommet til slutten av leksjonen! Nå er det på tide å prøve noen av konseptene og teknikkene på ekte eksempler!

I oppgaven skal vi bruke en Jupyter-notatbok med øvelser du kan gjennomføre interaktivt. Du kan også utvide notatboken med egne Markdown- og kodeceller for å utforske ideer og teknikker på egen hånd.

### Kom i gang ved å forke repoet, og

- (Anbefalt) start GitHub Codespaces
- (Alternativt) klon repoet til den lokale enheten din, og bruk det med Docker Desktop
- (Alternativt) åpne notatboken i det kjøremiljøet du foretrekker.

### Konfigurer deretter miljøvariablene

- Kopier `.env.copy` filen i rotkatalogen i repoet til `.env` og fyll inn `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` og `AZURE_OPENAI_DEPLOYMENT` -verdiene. Gå tilbake til [delen Learning Sandbox](#learning-sandbox) for å finne ut hvordan.

### Åpne deretter Jupyter-notatboken

- Velg kjøretidskjernen. Hvis du bruker alternativ 1 eller 2, velger du **Python (GenAI-kurs)**, Python 3.14.11-kjernen som dev-containeren tilbyr.

Nå er alt klart for å kjøre øvelsene. Merk at det ikke finnes _riktige eller gale_ svar her – du skal bare utforske alternativer gjennom prøving og feiling, og utvikle en intuisjon for hva som fungerer for en gitt modell og et gitt applikasjonsområde.

_Derfor finnes det ingen segmenter med kodeløsninger i denne leksjonen. I stedet inneholder notatboken Markdown-celler med tittelen «Min løsning:» som viser et eksempelresultat til referanse._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Kunnskapstest

Hvilket av følgende er en god prompt som følger noen rimelige anbefalinger for beste praksis?

1. Vis meg et bilde av en rød bil
2. Vis meg et bilde av en rød Volvo XC90 som er parkert ved en klippe mens solen går ned
3. Vis meg et bilde av en rød Volvo XC90

A: 2, det er den beste prompten fordi den gir detaljer om «hva» og er spesifikk (det er ikke hvilken som helst bil, men et bestemt merke og en bestemt modell) og den beskriver også omgivelsene. Nummer 3 er nest best, siden den også inneholder mye beskrivelse.

## 🚀 Utfordring

Se om du kan bruke «signal»-teknikken med prompten: Fullfør setningen «Vis meg et bilde av en rød Volvo, og ». Hva svarer den, og hvordan ville du forbedret prompten?

## Godt jobbet! Fortsett å lære

Vil du lære mer om ulike konsepter innen promptutvikling? Gå til siden for [videre læring](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for å finne flere gode ressurser om dette emnet.

Gå videre til leksjon 5, der vi skal se på [avanserte teknikker for promptutvikling](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->