# Integrering med funksjonskall

[![Integrering med funksjonskall](../../../translated_images/no/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Du har lært en god del i de foregående leksjonene. Likevel kan vi forbedre dette ytterligere. Noe vi kan gjøre, er å sørge for et mer konsekvent svarformat, slik at det blir enklere å behandle svaret videre. Vi kan også ønske å legge til data fra andre kilder for å berike applikasjonen vår ytterligere.

Problemene som er nevnt ovenfor, er det dette kapittelet tar sikte på å løse.

## Introduksjon

Denne leksjonen dekker følgende:

- Forklare hva funksjonskall er, og hva det kan brukes til.
- Opprette et funksjonskall ved hjelp av Azure OpenAI.
- Integrere et funksjonskall i en applikasjon.

## Læringsmål

Når du er ferdig med denne leksjonen, kan du:

- Forklare hensikten med å bruke funksjonskall.
- Konfigurere et funksjonskall med Azure OpenAI-tjenesten.
- Utforme effektive funksjonskall for applikasjonens bruksområde.

## Scenario: Forbedre chatboten vår med funksjoner

I denne leksjonen ønsker vi å bygge en funksjon for utdanningsoppstarten vår som lar brukerne bruke en chatbot til å finne tekniske kurs. Vi anbefaler kurs som passer til ferdighetsnivået, den nåværende rollen og teknologien brukerne er interessert i.

For å fullføre dette scenarioet bruker vi en kombinasjon av:

- `Azure OpenAI` for å skape en chatteopplevelse for brukeren.
- `Microsoft Learn Catalog API` for å hjelpe brukerne med å finne kurs basert på forespørselen deres.
- `Function Calling` for å ta brukerens forespørsel og sende den til en funksjon som utfører API-forespørselen.

La oss først se på hvorfor vi ønsker å bruke funksjonskall:

## Hvorfor bruke funksjonskall

Før funksjonskall var svarene fra en LLM ustrukturerte og inkonsekvente. Utviklere måtte skrive komplisert valideringskode for å sikre at de kunne håndtere alle variasjonene i et svar. Brukerne kunne ikke få svar på spørsmål som «Hvordan er været i Stockholm nå?». Dette skyldtes at modellene var begrenset til dataene de var trent på.

Funksjonskall er en funksjon i Azure OpenAI-tjenesten som løser følgende begrensninger:

- **Konsekvent svarformat**. Hvis vi får bedre kontroll over svarformatet, kan vi enklere integrere svaret videre med andre systemer.
- **Eksterne data**. Muligheten til å bruke data fra andre kilder i en applikasjon i en chattekontekst.

## Illustrasjon av problemet gjennom et scenario

> Vi anbefaler at du bruker den [tilhørende notatblokken](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) hvis du vil kjøre scenarioet nedenfor. Du kan også bare følge med mens vi illustrerer et problem som funksjoner kan bidra til å løse.

La oss se på et eksempel som illustrerer problemet med svarformatet:

La oss si at vi ønsker å opprette en database med studentdata, slik at vi kan foreslå de riktige kursene for studentene. Nedenfor har vi to beskrivelser av studenter med svært like data.

1. Opprett en tilkobling til Azure OpenAI-ressursen vår:

   ```python
   import os
   import json
   from openai import OpenAI
   from dotenv import load_dotenv
   load_dotenv()

   # The Responses API is served from the Azure OpenAI (Microsoft Foundry) v1
   # endpoint, so we point the OpenAI client at <your-endpoint>/openai/v1/.
   endpoint = os.environ['AZURE_OPENAI_ENDPOINT']
   client = OpenAI(
   api_key=os.environ['AZURE_OPENAI_API_KEY'],
   base_url=f"{endpoint.rstrip('/')}/openai/v1/",
   )

   deployment=os.environ['AZURE_OPENAI_DEPLOYMENT']
   ```

   Nedenfor er litt Python-kode for å konfigurere tilkoblingen til Azure OpenAI. Siden vi bruker v1-endepunktet, trenger vi bare å angi `api_key` og `base_url` (ingen `api_version` er nødvendig).

1. Opprette to studentbeskrivelser ved hjelp av variabler `student_1_description` og `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Vi ønsker å sende studentbeskrivelsene ovenfor til en LLM for å analysere dataene. Senere kan disse dataene brukes i applikasjonen vår og sendes til et API eller lagres i en database.

1. La oss opprette to identiske ledetekster der vi ber LLM-en om informasjonen vi er interessert i:

   ```python
   prompt1 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_1_description}
   '''

   prompt2 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_2_description}
   '''
   ```

   Ledetekstene ovenfor ber LLM-en trekke ut informasjon og returnere svaret i JSON-format.

1. Etter at vi har konfigurert ledetekstene og tilkoblingen til Azure OpenAI, sender vi nå ledetekstene til LLM-en ved hjelp av `client.responses.create`. Vi lagrer ledeteksten i `input` variabelen og tilordner rollen `user`. Dette etterligner en melding fra en bruker som skriver til en chatbot.

   ```python
   # response from prompt one
   openai_response1 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt1}],
   store=False,
   )
   openai_response1.output_text

   # response from prompt two
   openai_response2 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt2}],
   store=False,
   )
   openai_response2.output_text
   ```

Nå kan vi sende begge forespørslene til LLM-en og undersøke svaret vi får, ved å hente det slik: `openai_response1.output_text`.

1. Til slutt kan vi konvertere svaret til JSON-format ved å kalle `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Svar 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Svar 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Selv om ledetekstene er like og beskrivelsene ligner på hverandre, ser vi at verdiene til egenskapen `Grades` har ulikt format, siden vi noen ganger kan få formatet `3.7` eller `3.7 GPA` for eksempel.

   Resultatet skyldes at LLM-en tar inn ustrukturerte data i form av den skrevne ledeteksten og også returnerer ustrukturerte data. Vi trenger et strukturert format, slik at vi vet hva vi kan forvente når vi lagrer eller bruker disse dataene.

Hvordan løser vi da formateringsproblemet? Ved å bruke funksjonskall kan vi sørge for å få strukturerte data tilbake. Når vi bruker funksjonskall, kaller eller kjører ikke LLM-en noen funksjoner. I stedet oppretter vi en struktur som LLM-en skal følge i svarene sine. Deretter bruker vi disse strukturerte svarene til å avgjøre hvilken funksjon applikasjonene våre skal kjøre.

![funksjonsflyt](../../../translated_images/no/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Deretter kan vi ta det funksjonen returnerer og sende det tilbake til LLM-en. LLM-en svarer så på brukerens forespørsel med naturlig språk.

## Bruksområder for funksjonskall

Det finnes mange ulike bruksområder der funksjonskall kan forbedre appen din, for eksempel:

- **Kalle eksterne verktøy**. Chatboter er gode til å svare på spørsmål fra brukere. Ved å bruke funksjonskall kan chatbotene bruke meldinger fra brukerne til å utføre bestemte oppgaver. En student kan for eksempel be chatboten om å «sende en e-post til instruktøren min og si at jeg trenger mer hjelp med dette emnet». Dette kan utløse et funksjonskall for å `send_email(to: string, body: string)`

- **Opprette API- eller databasespørringer**. Brukere kan finne informasjon ved å bruke naturlig språk, som konverteres til en formatert spørring eller API-forespørsel. Et eksempel kan være en lærer som spør «Hvilke studenter fullførte den siste oppgaven?», noe som kan kalle en funksjon med navnet `get_completed(student_name: string, assignment: int, current_status: string)`

- **Opprette strukturerte data**. Brukere kan ta en tekstblokk eller en CSV-fil og bruke LLM-en til å trekke ut viktig informasjon. En student kan for eksempel konvertere en Wikipedia-artikkel om fredsavtaler til AI-flashkort. Dette kan gjøres ved hjelp av en funksjon kalt `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Opprette ditt første funksjonskall

Prosessen med å opprette et funksjonskall består av tre hovedtrinn:

1. **Kalle** Responses API med en liste over funksjonene dine (verktøy) og en brukermelding.
2. **Lese** modellens svar for å utføre en handling, for eksempel kjøre en funksjon eller et API-kall.
3. **Foreta** et nytt kall til Responses API med svaret fra funksjonen din, slik at informasjonen kan brukes til å lage et svar til brukeren.

![LLM-flyt](../../../translated_images/no/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Trinn 1 – opprette meldinger

Første trinn er å opprette en brukermelding. Den kan tilordnes dynamisk ved å hente verdien fra et tekstfelt, eller du kan angi en verdi her. Hvis dette er første gang du bruker Responses API, må vi definere `role` og `content` for meldingen.

Rollen `role` kan være enten `system` (å opprette regler for), `assistant` (modellen) eller `user` (sluttbrukeren). For funksjonskall angir vi dette som `user` og et eksempel på et spørsmål.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Ved å tilordne ulike roller blir det tydelig for LLM-en om det er systemet eller brukeren som sier noe. Dette bidrar til å bygge opp en samtalehistorikk som LLM-en kan bruke videre.

### Trinn 2 – opprette funksjoner

Deretter definerer vi en funksjon og parameterne til den. Her bruker vi bare én funksjon, kalt `search_courses` , men du kan opprette flere funksjoner.

> **Viktig** : Funksjoner inkluderes i systemmeldingen til LLM-en og bruker av de tilgjengelige tokenene dine.

Nedenfor oppretter vi funksjonene som en matrise med elementer. Hvert element er et verktøy i det flate Responses API-formatet, med egenskapene `type`, `name`, `description` og `parameters`:

```python
functions = [
   {
      "type":"function",
      "name":"search_courses",
      "description":"Retrieves courses from the search index based on the parameters provided",
      "parameters":{
         "type":"object",
         "properties":{
            "role":{
               "type":"string",
               "description":"The role of the learner (i.e. developer, data scientist, student, etc.)"
            },
            "product":{
               "type":"string",
               "description":"The product that the lesson is covering (i.e. Azure, Power BI, etc.)"
            },
            "level":{
               "type":"string",
               "description":"The level of experience the learner has prior to taking the course (i.e. beginner, intermediate, advanced)"
            }
         },
         "required":[
            "role"
         ]
      }
   }
]
```

La oss beskrive hver funksjonsforekomst mer detaljert nedenfor:

- `name` – Navnet på funksjonen vi ønsker skal kalles.
- `description` – Dette er en beskrivelse av hvordan funksjonen fungerer. Her er det viktig å være spesifikk og tydelig.
- `parameters` – En liste over verdier og formater du ønsker at modellen skal produsere i svaret sitt. Matrisen med parametere består av elementer som har følgende egenskaper:
  1.  `type` – Datatypen som egenskapene skal lagres med.
  1.  `properties` – Liste over de spesifikke verdiene som modellen skal bruke i svaret sitt
      1. `name` – Nøkkelen er navnet på egenskapen modellen skal bruke i det formaterte svaret sitt, for eksempel `product`.
      1. `type` – Datatypen for denne egenskapen, for eksempel `string`.
      1. `description` – Beskrivelse av den spesifikke egenskapen.

Det finnes også en valgfri egenskap `required` – en egenskap som angir hvilke verdier som er obligatoriske for at funksjonskallet skal fullføres.

### Trinn 3 – foreta funksjonskallet

Etter at vi har definert en funksjon, må vi inkludere den i kallet til Responses API. Dette gjør vi ved å legge til `tools` i forespørselen. I dette tilfellet `tools=functions`.

Det finnes også et alternativ for å angi `tool_choice` til `auto`. Det betyr at vi lar LLM-en avgjøre hvilken funksjon som skal kalles, basert på brukermeldingen, i stedet for å velge funksjonen selv.

Nedenfor er litt kode der vi kaller `client.responses.create`. Legg merke til at vi angir `tools=functions` og `tool_choice="auto"` og dermed lar LLM-en velge når den skal kalle funksjonene vi gjør tilgjengelige:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Svaret vi får tilbake, inneholder nå et `function_call` element i `response.output` som ser slik ut:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Her kan vi se hvordan funksjonen `search_courses` ble kalt, og med hvilke argumenter, slik det står i egenskapen `arguments` i JSON-svaret.

LLM-en fant data som passet til argumentene for funksjonen, ved å hente dem ut fra verdien som ble sendt til `input` parameteren i Responses API-kallet. Nedenfor er en påminnelse om verdien `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Som du kan se, ble `student`, `Azure` og `beginner` hentet ut fra `messages` og angitt som inndata til funksjonen. Å bruke funksjoner på denne måten er en god måte å hente ut informasjon fra en ledetekst på, samtidig som LLM-en får struktur og tilgang til funksjonalitet som kan gjenbrukes.

Deretter må vi se hvordan vi kan bruke dette i appen vår.

## Integrere funksjonskall i en applikasjon

Etter at vi har testet det formaterte svaret fra LLM-en, kan vi nå integrere dette i en applikasjon.

### Administrere flyten

For å integrere dette i applikasjonen vår følger vi disse trinnene:

1. Først kaller vi OpenAI-tjenestene og henter funksjonskallelementene fra svaret. `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Nå definerer vi funksjonen som kaller Microsoft Learn API for å hente en liste over kurs:

   ```python
   import requests

   def search_courses(role, product, level):
     url = "https://learn.microsoft.com/api/catalog/"
     params = {
        "role": role,
        "product": product,
        "level": level
     }
     response = requests.get(url, params=params)
     modules = response.json()["modules"]
     results = []
     for module in modules[:5]:
        title = module["title"]
        url = module["url"]
        results.append({"title": title, "url": url})
     return str(results)
   ```

   Legg merke til at vi nå oppretter en faktisk Python-funksjon som samsvarer med funksjonsnavnene i `functions` variabelen. Vi foretar også reelle eksterne API-kall for å hente dataene vi trenger. I dette tilfellet bruker vi Microsoft Learn API til å søke etter opplæringsmoduler.

Greit, vi har opprettet `functions` variabler og en tilsvarende Python-funksjon. Hvordan forteller vi LLM-en at disse to skal kobles sammen, slik at Python-funksjonen vår blir kalt?

1. For å se om vi må kalle en Python-funksjon, må vi undersøke svaret fra LLM-en og se om det inneholder et `function_call` element. Hvis det gjør det, kaller vi den angitte funksjonen. Slik kan du utføre denne kontrollen:

   ```python
   # Check if the model wants to call a function
   if tool_calls:
    for tool_call in tool_calls:
     print("Recommended Function call:")
     print(tool_call.name)
     print()

     # Call the function.
     function_name = tool_call.name

     available_functions = {
             "search_courses": search_courses,
     }
     function_to_call = available_functions[function_name]

     function_args = json.loads(tool_call.arguments)
     function_response = function_to_call(**function_args)

     print("Output of function call:")
     print(function_response)
     print(type(function_response))

     # Add the function call and its result back to the conversation.
     # The model's function_call item must be appended before its output.
     messages.append(tool_call)  # the assistant's function_call item
     messages.append( # the function result
         {
             "type": "function_call_output",
             "call_id": tool_call.call_id,
             "output": function_response,
         }
     )
   ```

   Disse tre linjene sørger for at vi henter ut funksjonsnavnet og argumentene, og foretar kallet:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Nedenfor ser du utdataene fra kjøringen av koden vår:

   **Utdata**

   ```Recommended Function call:
   {
     "name": "search_courses",
     "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
   }

   Output of function call:
   [{'title': 'Describe concepts of cryptography', 'url': 'https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Introduction to audio classification with TensorFlow', 'url': 'https://learn.microsoft.com/en-
   us/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi'}, {'title': 'Design a Performant Data Model in Azure SQL
   Database with Azure Data Studio', 'url': 'https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Getting started with the Microsoft Cloud Adoption Framework for Azure', 'url':
   'https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi'}, {'title': 'Set up the
   Rust development environment', 'url': 'https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi'}]
   <class 'str'>
   ```

1. Nå sender vi den oppdaterte meldingen `messages` til LLM-en, slik at vi får et svar i naturlig språk i stedet for et API-svar formatert som JSON.

   ```python
   print("Messages in next request:")
   print(messages)
   print()

   second_response = client.responses.create(
      input=messages,
      model=deployment,
      tool_choice="auto",
      tools=functions,
      store=False,
         )  # get a new response from the model where it can see the function response


   print(second_response.output_text)
   ```

   **Utdata**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Oppgave

For å fortsette læringen din om Azure OpenAI Function Calling kan du bygge:

- Flere parametere for funksjonen som kan hjelpe elever med å finne flere kurs.
- Opprett et nytt funksjonskall som tar inn mer informasjon fra eleven, for eksempel morsmålet deres
- Opprett feilhåndtering når funksjonskallet og/eller API-kallet ikke returnerer noen passende kurs

Tips: Følg [dokumentasjonen for Learn API-referansen](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) for å se hvordan og hvor disse dataene er tilgjengelige.

## Flott jobbet! Fortsett reisen

Når du har fullført denne leksjonen, kan du ta en titt på vår [samling for generativ KI-læring](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for å fortsette å øke kunnskapen din om generativ KI!

Gå videre til leksjon 12, der vi skal se på hvordan du kan [utforme UX for KI-applikasjoner](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->