# Integration med funktionskald

[![Integration med funktionskald](../../../translated_images/da/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Du har allerede lært en hel del i de foregående lektioner. Men vi kan gøre det endnu bedre. Vi kan blandt andet sørge for et mere ensartet svarformat, så det bliver lettere at behandle svaret efterfølgende. Vi vil måske også tilføje data fra andre kilder for at berige vores applikation yderligere.

Dette kapitel handler om at løse de ovennævnte problemer.

## Introduktion

Denne lektion gennemgår:

- Forklare, hvad funktionskald er, og hvilke anvendelsesområder det har.
- Oprettelse af et funktionskald ved hjælp af Azure OpenAI.
- Sådan integrerer du et funktionskald i en applikation.

## Læringsmål

Når du er færdig med denne lektion, kan du:

- Forklare formålet med at bruge funktionskald.
- Konfigurere funktionskald ved hjælp af Azure OpenAI-tjenesten.
- Designe effektive funktionskald til din applikations anvendelsesområde.

## Scenarie: Forbedring af vores chatbot med funktioner

I denne lektion vil vi udvikle en funktion til vores uddannelsesstartup, som gør det muligt for brugerne at finde tekniske kurser ved hjælp af en chatbot. Vi anbefaler kurser, der passer til deres færdighedsniveau, nuværende rolle og de teknologier, de er interesserede i.

For at gennemføre dette scenarie bruger vi en kombination af:

- `Azure OpenAI` til at skabe en chatoplevelse for brugeren.
- `Microsoft Learn Catalog API` til at hjælpe brugerne med at finde kurser ud fra deres anmodning.
- `Function Calling` til at tage brugerens forespørgsel og sende den til en funktion, der foretager API-anmodningen.

Lad os først se på, hvorfor vi overhovedet ville bruge funktionskald:

## Hvorfor funktionskald

Før funktionskald var svar fra en LLM ustrukturerede og inkonsistente. Udviklere var nødt til at skrive kompleks valideringskode for at sikre, at de kunne håndtere alle variationer af et svar. Brugerne kunne ikke få svar på spørgsmål som "Hvad er det aktuelle vejr i Stockholm?". Det skyldes, at modellerne var begrænset til de data, de var blevet trænet på.

Funktionskald er en funktion i Azure OpenAI-tjenesten, der overvinder følgende begrænsninger:

- **Ensartet svarformat**. Hvis vi bedre kan styre svarformatet, kan vi lettere integrere svaret med andre systemer efterfølgende.
- **Eksterne data**. Mulighed for at bruge data fra andre kilder i en applikation i en chatsammenhæng.

## Illustration af problemet gennem et scenarie

> Vi anbefaler, at du bruger den [medfølgende notesbog](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) hvis du vil køre scenariet nedenfor. Du kan også blot læse med, mens vi illustrerer et problem, som funktioner kan hjælpe med at løse.

Lad os se på et eksempel, der illustrerer problemet med svarformatet:

Lad os sige, at vi vil oprette en database med elevdata, så vi kan foreslå dem det rette kursus. Nedenfor har vi to beskrivelser af elever, som indeholder meget lignende data.

1. Opret en forbindelse til din Azure OpenAI-ressource:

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

   Nedenfor er noget Python-kode til konfiguration af forbindelsen til Azure OpenAI. Da vi bruger v1-slutpunktet, behøver vi kun at angive `api_key` og `base_url` (ingen `api_version` er påkrævet).

1. Oprettelse af to elevbeskrivelser ved hjælp af variabler `student_1_description` og `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Vi vil sende elevbeskrivelserne ovenfor til en LLM for at analysere dataene. Disse data kan senere bruges i vores applikation og sendes til en API eller gemmes i en database.

1. Lad os oprette to identiske prompts, hvor vi instruerer LLM'en i, hvilke oplysninger vi er interesserede i:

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

   Prompterne ovenfor instruerer LLM'en i at udtrække oplysninger og returnere svaret i JSON-format.

1. Når prompterne og forbindelsen til Azure OpenAI er konfigureret, sender vi nu prompterne til LLM'en ved hjælp af `client.responses.create`Vi gemmer prompten i variablen `input` og tildeler rollen til `user`Dette efterligner, at en bruger skriver en besked til en chatbot.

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

Nu kan vi sende begge anmodninger til LLM'en og undersøge det svar, vi modtager, ved at hente det sådan her `openai_response1.output_text`.

1. Til sidst kan vi konvertere svaret til JSON-format ved at kalde `json.loads`:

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

   Selvom prompterne er ens, og beskrivelserne ligner hinanden, ser vi, at værdierne for egenskaben `Grades` er formateret forskelligt, da vi nogle gange kan få formatet `3.7` eller `3.7 GPA` for eksempel.

   Dette resultat skyldes, at LLM'en tager ustrukturerede data i form af den skrevne prompt og også returnerer ustrukturerede data. Vi har brug for et struktureret format, så vi ved, hvad vi kan forvente, når vi gemmer eller bruger disse data

Hvordan løser vi så formateringsproblemet? Ved at bruge funktionskald kan vi sikre, at vi modtager strukturerede data. Når vi bruger funktionskald, kalder eller kører LLM'en faktisk ikke nogen funktioner. I stedet opretter vi en struktur, som LLM'en skal følge i sine svar. Derefter bruger vi disse strukturerede svar til at afgøre, hvilken funktion der skal køres i vores applikationer.

![funktionsflow](../../../translated_images/da/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Derefter kan vi tage det, som funktionen returnerer, og sende det tilbage til LLM'en. LLM'en vil så svare på brugerens forespørgsel med naturligt sprog.

## Anvendelsesområder for funktionskald

Der er mange forskellige anvendelsesområder, hvor funktionskald kan forbedre din app, f.eks.:

- **Kald af eksterne værktøjer**. Chatbots er gode til at besvare brugernes spørgsmål. Ved hjælp af funktionskald kan chatbots bruge beskeder fra brugerne til at udføre bestemte opgaver. En elev kan for eksempel bede chatbotten om at "Sende en e-mail til min underviser om, at jeg har brug for mere hjælp til dette emne". Dette kan foretage et funktionskald til `send_email(to: string, body: string)`

- **Oprettelse af API- eller databaseforespørgsler**. Brugere kan finde oplysninger ved hjælp af naturligt sprog, som konverteres til en formateret forespørgsel eller API-anmodning. Et eksempel kunne være en lærer, der spørger "Hvilke elever har gennemført den seneste opgave?", hvilket kunne kalde en funktion med navnet `get_completed(student_name: string, assignment: int, current_status: string)`

- **Oprettelse af strukturerede data**. Brugere kan tage en tekstblok eller CSV-fil og bruge LLM'en til at udtrække vigtige oplysninger. En elev kan for eksempel omdanne en Wikipedia-artikel om fredsaftaler til AI-flashcards. Det kan gøres ved hjælp af en funktion kaldet `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Oprettelse af dit første funktionskald

Processen med at oprette et funktionskald består af 3 hovedtrin:

1. **Foretag** et kald til Responses API med en liste over dine funktioner (værktøjer) og en brugerbesked.
2. **Læs** modellens svar for at udføre en handling, dvs. køre en funktion eller foretage et API-kald.
3. **Foretag** endnu et kald til Responses API med svaret fra din funktion for at bruge disse oplysninger til at skabe et svar til brugeren.

![LLM-flow](../../../translated_images/da/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Trin 1 – oprettelse af beskeder

Det første trin er at oprette en brugerbesked. Den kan tildeles dynamisk ved at hente værdien fra et tekstfelt, eller du kan angive en værdi her. Hvis det er første gang, du arbejder med Responses API, skal vi definere `role` og `content` for beskeden.

Rollen `role` kan enten være `system` (oprettelse af regler), `assistant` (modellen) eller `user` (slutbrugeren). Ved funktionskald angiver vi dette som `user` og et eksempel på et spørgsmål.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Ved at tildele forskellige roller gøres det tydeligt for LLM'en, om det er systemet eller brugeren, der siger noget. Det hjælper med at opbygge en samtalehistorik, som LLM'en kan bygge videre på.

### Trin 2 – oprettelse af funktioner

Derefter definerer vi en funktion og dens parametre. Her bruger vi kun én funktion, der hedder `search_courses` men du kan oprette flere funktioner.

> **Vigtigt** : Funktioner inkluderes i systembeskeden til LLM'en og tæller med i det tilgængelige antal tokens.

Nedenfor opretter vi funktionerne som et array af elementer. Hvert element er et værktøj i det flade Responses API-format med egenskaberne `type`, `name`, `description` og `parameters`:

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

Nedenfor beskriver vi hver enkelt funktionsinstans mere detaljeret:

- `name` - Navnet på den funktion, vi vil have kaldt.
- `description` - Dette er en beskrivelse af, hvordan funktionen fungerer. Her er det vigtigt at være præcis og tydelig.
- `parameters` - En liste over værdier og formater, som du vil have modellen til at generere i sit svar. Parameterarrayet består af elementer med følgende egenskaber:
  1.  `type` - Datatypen for de egenskaber, der skal gemmes i.
  1.  `properties` - Liste over de specifikke værdier, som modellen skal bruge i sit svar
      1. `name` - Nøglen er navnet på den egenskab, som modellen skal bruge i sit formaterede svar, for eksempel `product`.
      1. `type` - Datatypen for denne egenskab, for eksempel `string`.
      1. `description` - Beskrivelse af den specifikke egenskab.

Der findes også en valgfri egenskab `required` - en påkrævet egenskab, for at funktionskaldet kan gennemføres.

### Trin 3 – foretagelse af funktionskaldet

Når en funktion er defineret, skal vi inkludere den i kaldet til Responses API. Det gør vi ved at føje `tools` til anmodningen. I dette tilfælde `tools=functions`.

Der er også mulighed for at angive `tool_choice` til `auto`. Det betyder, at vi lader LLM'en afgøre, hvilken funktion der skal kaldes ud fra brugerbeskeden, i stedet for selv at vælge den.

Her er noget kode nedenfor, hvor vi kalder `client.responses.create`. Bemærk, hvordan vi angiver `tools=functions` og `tool_choice="auto"` og dermed giver LLM'en mulighed for at vælge, hvornår den skal kalde de funktioner, vi har stillet til rådighed:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Svaret indeholder nu et `function_call` element i `response.output` som ser sådan ud:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Her kan vi se, hvordan funktionen `search_courses` blev kaldt, og med hvilke argumenter, som angivet i egenskaben `arguments` i JSON-svaret.

LLM'en kunne finde data, der passede til funktionens argumenter, ved at udtrække dem fra værdien, der blev angivet til parameteren `input` i Responses API-kaldet. Her er en påmindelse om værdien `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Som du kan se, blev `student`, `Azure` og `beginner` udtrukket fra `messages` og angivet som input til funktionen. At bruge funktioner på denne måde er en god måde at udtrække oplysninger fra en prompt på, samtidig med at LLM'en får en struktur og genanvendelig funktionalitet.

Nu skal vi se, hvordan vi kan bruge dette i vores app.

## Integration af funktionskald i en applikation

Når vi har testet det formaterede svar fra LLM'en, kan vi nu integrere det i en applikation.

### Håndtering af flowet

Følg disse trin for at integrere dette i vores applikation:

1. Først foretager vi kaldet til OpenAI-tjenesterne og udtrækker funktionskaldselementerne fra svaret `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Nu definerer vi funktionen, der kalder Microsoft Learn API for at hente en liste over kurser:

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

   Bemærk, at vi nu opretter en faktisk Python-funktion, der svarer til funktionsnavnene, som blev introduceret i variablen `functions` . Vi foretager også rigtige eksterne API-kald for at hente de data, vi har brug for. I dette tilfælde bruger vi Microsoft Learn API til at søge efter læringsmoduler.

Okay, vi har oprettet `functions` variabler og en tilsvarende Python-funktion. Hvordan fortæller vi LLM'en, at de to skal knyttes sammen, så vores Python-funktion bliver kaldt?

1. For at se, om vi skal kalde en Python-funktion, skal vi undersøge LLM-svaret og se, om det indeholder et `function_call` element, og kalde den angivne funktion. Sådan foretager du kontrollen:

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

   Disse tre linjer sikrer, at vi udtrækker funktionsnavnet og argumenterne og foretager kaldet:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Nedenfor ses resultatet af at køre vores kode:

   **Output**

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

1. Nu sender vi den opdaterede besked, `messages` til LLM'en, så vi kan modtage et svar i naturligt sprog i stedet for et API-svar formateret som JSON.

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

   **Output**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Opgave

For at fortsætte din læring om Azure OpenAI Function Calling kan du bygge:

- Flere parametre til funktionen, som kan hjælpe kursister med at finde flere kurser.
- Opret et nyt funktionskald, der indsamler flere oplysninger fra kursisten, f.eks. vedkommendes modersmål
- Opret fejlhåndtering, når funktionskaldet og/eller API-kaldet ikke returnerer nogen egnede kurser

Tip: Følg [dokumentationen til Learn API-referencen](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) for at se, hvordan og hvor disse data er tilgængelige.

## Godt arbejde! Fortsæt rejsen

Når du har gennemført denne lektion, kan du se nærmere på vores [læringsmateriale om generativ AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for at udvide din viden om generativ AI!

Gå videre til lektion 12, hvor vi ser på, hvordan man [designer brugeroplevelser til AI-applikationer](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->