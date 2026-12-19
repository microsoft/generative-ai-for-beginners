# Integrera med funktionsanrop

[![Integrera med funktionsanrop](../../../translated_images/sv/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Du har lärt dig en hel del i de tidigare lektionerna. Men vi kan förbättra det ytterligare. Några saker vi kan åtgärda är hur vi kan få ett mer konsekvent svarsformat, så att det blir enklare att använda svaret vidare. Vi kanske också vill lägga till data från andra källor för att berika vår applikation ytterligare.

De problem som nämns ovan är vad det här kapitlet syftar till att åtgärda.

## Introduktion

Den här lektionen tar upp:

- Förklara vad funktionsanrop är och vilka användningsområden de har.
- Skapa ett funktionsanrop med Azure OpenAI.
- Så här integrerar du ett funktionsanrop i en applikation.

## Lärandemål

När lektionen är slut kommer du att kunna:

- Förklara syftet med att använda funktionsanrop.
- Konfigurera funktionsanrop med Azure OpenAI-tjänsten.
- Utforma effektiva funktionsanrop för din applikations användningsområde.

## Scenario: Förbättra vår chatbot med funktioner

I den här lektionen vill vi bygga en funktion för vårt utbildningsstartupföretag som gör det möjligt för användare att använda en chatbot för att hitta teknikkurser. Vi rekommenderar kurser som passar deras kompetensnivå, nuvarande roll och intresse för teknik.

För att genomföra det här scenariot använder vi en kombination av:

- `Azure OpenAI` för att skapa en chattupplevelse för användaren.
- `Microsoft Learn Catalog API` för att hjälpa användare att hitta kurser utifrån användarens begäran.
- `Function Calling` för att ta användarens fråga och skicka den till en funktion som gör API-begäran.

Till att börja med ska vi titta på varför vi över huvud taget vill använda funktionsanrop:

## Varför funktionsanrop

Innan funktionsanrop infördes var svaren från en LLM ostrukturerade och inkonsekventa. Utvecklare var tvungna att skriva komplex valideringskod för att säkerställa att de kunde hantera alla varianter av svar. Användarna kunde inte få svar på frågor som ”Vad är det för väder i Stockholm just nu?”. Det berodde på att modellerna var begränsade till den tidpunkt då dataunderlaget användes för träningen.

Funktionsanrop är en funktion i Azure OpenAI-tjänsten som åtgärdar följande begränsningar:

- **Konsekvent svarsformat**. Om vi kan styra svarsformatet bättre kan vi enklare integrera svaret med andra system längre fram.
- **Externa data**. Möjlighet att använda data från andra källor i en applikation i en chattkontext.

## Illustrera problemet med ett scenario

> Vi rekommenderar att du använder den [medföljande anteckningsboken](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) om du vill köra scenariot nedan. Du kan också bara läsa vidare medan vi försöker illustrera ett problem som funktioner kan hjälpa till att lösa.

Vi tittar på exemplet som illustrerar problemet med svarsformatet:

Säg att vi vill skapa en databas med studentdata så att vi kan föreslå rätt kurs för dem. Nedan finns två beskrivningar av studenter som innehåller mycket likartade data.

1. Skapa en anslutning till vår Azure OpenAI-resurs:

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

   Nedan finns Python-kod för att konfigurera anslutningen till Azure OpenAI. Eftersom vi använder v1-slutpunkten behöver vi bara ange `api_key` och `base_url` (ingen `api_version` krävs).

1. Skapa två studentbeskrivningar med hjälp av variabler `student_1_description` och `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Vi vill skicka studentbeskrivningarna ovan till en LLM för att tolka data. Dessa data kan senare användas i vår applikation och skickas till ett API eller lagras i en databas.

1. Nu skapar vi två identiska instruktioner där vi talar om för LLM:en vilken information vi är intresserade av:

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

   Instruktionerna ovan ber LLM:en att extrahera information och returnera svaret i JSON-format.

1. När instruktionerna och anslutningen till Azure OpenAI har konfigurerats skickar vi nu instruktionerna till LLM:en med hjälp av `client.responses.create`. Vi lagrar instruktionen i variabeln `input` och tilldelar rollen `user`. Detta efterliknar hur en användare skriver ett meddelande till en chatbot.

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

Nu kan vi skicka båda begärandena till LLM:en och granska svaret vi får genom att hitta det på följande sätt `openai_response1.output_text`.

1. Slutligen kan vi konvertera svaret till JSON-format genom att anropa `json.loads`:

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

   Även om instruktionerna är desamma och beskrivningarna liknar varandra ser vi att värdena för egenskapen `Grades` har olika format, eftersom vi ibland kan få formatet `3.7` eller `3.7 GPA` till exempel.

   Det här resultatet beror på att LLM:en tar ostrukturerade data i form av den skrivna instruktionen och också returnerar ostrukturerade data. Vi behöver ett strukturerat format så att vi vet vad vi kan förvänta oss när vi lagrar eller använder dessa data

Så hur löser vi då formateringsproblemet? Genom att använda funktionsanrop kan vi se till att få strukturerade data tillbaka. När funktionsanrop används anropar eller kör LLM:en faktiskt inga funktioner. I stället skapar vi en struktur som LLM:en ska följa i sina svar. Sedan använder vi de strukturerade svaren för att avgöra vilken funktion som ska köras i våra applikationer.

![funktionsflöde](../../../translated_images/sv/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Sedan kan vi ta det som returneras från funktionen och skicka tillbaka det till LLM:en. LLM:en svarar då på användarens fråga med naturligt språk.

## Användningsområden för funktionsanrop

Det finns många olika användningsområden där funktionsanrop kan förbättra din app, till exempel:

- **Anropa externa verktyg**. Chatbotar är utmärkta på att svara på användarnas frågor. Med funktionsanrop kan chatbotar använda meddelanden från användare för att utföra vissa uppgifter. En student kan till exempel be chatboten: ”Skicka ett e-postmeddelande till min lärare och säg att jag behöver mer hjälp med det här ämnet.” Det kan göra ett funktionsanrop till `send_email(to: string, body: string)`

- **Skapa API- eller databasfrågor**. Användare kan hitta information med hjälp av naturligt språk som omvandlas till en formaterad fråga eller API-begäran. Ett exempel kan vara en lärare som frågar: ”Vilka studenter har slutfört den senaste uppgiften?”, vilket kan anropa en funktion med namnet `get_completed(student_name: string, assignment: int, current_status: string)`

- **Skapa strukturerade data**. Användare kan ta ett textblock eller en CSV-fil och använda LLM:en för att extrahera viktig information. En student kan till exempel omvandla en Wikipedia-artikel om fredsavtal till AI-kunskapskort. Det kan göras med en funktion som heter `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Skapa ditt första funktionsanrop

Processen för att skapa ett funktionsanrop består av tre huvudsteg:

1. **Anropa** Responses API med en lista över dina funktioner (verktyg) och ett användarmeddelande.
2. **Läsa** modellens svar för att utföra en åtgärd, dvs. köra en funktion eller göra ett API-anrop.
3. **Göra** ett nytt anrop till Responses API med svaret från funktionen och använda den informationen för att skapa ett svar till användaren.

![LLM-flöde](../../../translated_images/sv/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Steg 1 – skapa meddelanden

Det första steget är att skapa ett användarmeddelande. Det kan tilldelas dynamiskt genom att hämta värdet från ett textinmatningsfält, eller så kan du ange ett värde här. Om det här är första gången du arbetar med Responses API behöver vi definiera `role` och `content` för meddelandet.

Värdet `role` kan vara antingen `system` (skapa regler), `assistant` (modellen) eller `user` (slutanvändaren). För funktionsanrop tilldelar vi det värdet `user` och en exempelfråga.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Genom att tilldela olika roller blir det tydligt för LLM:en om det är systemet eller användaren som säger något. Det hjälper till att bygga upp en konversationshistorik som LLM:en kan utgå från.

### Steg 2 – skapa funktioner

Därefter definierar vi en funktion och dess parametrar. Här använder vi bara en funktion som heter `search_courses` , men du kan skapa flera funktioner.

> **Viktigt** : Funktioner ingår i systemmeddelandet till LLM:en och räknas in i det tillgängliga antalet token.

Nedan skapar vi funktionerna som en matris med objekt. Varje objekt är ett verktyg i det förenklade Responses API-formatet, med egenskaperna `type`, `name`, `description` och `parameters`:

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

Nedan beskriver vi varje funktionsinstans mer ingående:

- `name` - Namnet på funktionen som vi vill ska anropas.
- `description` - Det här är en beskrivning av hur funktionen fungerar. Här är det viktigt att vara specifik och tydlig.
- `parameters` - En lista över värden och format som du vill att modellen ska producera i sitt svar. Parametermatrisen består av objekt med följande egenskaper:
  1.  `type` - Datatypen som egenskaperna ska lagras som.
  1.  `properties` - En lista över specifika värden som modellen ska använda i sitt svar
      1. `name` - Nyckeln är namnet på egenskapen som modellen ska använda i sitt formaterade svar, till exempel `product`.
      1. `type` - Datatypen för den här egenskapen, till exempel `string`.
      1. `description` - Beskrivning av den specifika egenskapen.

Det finns också en valfri egenskap `required` - egenskap som krävs för att funktionsanropet ska slutföras.

### Steg 3 – göra funktionsanropet

När vi har definierat en funktion måste vi inkludera den i anropet till Responses API. Det gör vi genom att lägga till `tools` i begäran. I det här fallet `tools=functions`.

Det finns också ett alternativ för att ange `tool_choice` till `auto`. Det innebär att vi låter LLM:en avgöra vilken funktion som ska anropas utifrån användarmeddelandet, i stället för att själva välja den.

Nedan visas kod där vi anropar `client.responses.create`. Lägg märke till hur vi anger `tools=functions` och `tool_choice="auto"` och därmed låter LLM:en välja när den ska anropa de funktioner vi tillhandahåller:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Svaret som nu kommer tillbaka innehåller ett objekt av typen `function_call` i `response.output` som ser ut så här:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Här ser vi att funktionen `search_courses` anropades och vilka argument den fick, enligt egenskapen `arguments` i JSON-svaret.

LLM:en kunde alltså hitta data som passade funktionens argument genom att extrahera den från värdet som angavs för parametern `input` i Responses API-anropet. Nedan följer en påminnelse om värdet `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Som du ser extraherades `student`, `Azure` och `beginner` från `messages` och angavs som indata till funktionen. Att använda funktioner på det här sättet är ett utmärkt sätt att extrahera information från en instruktion, men också att ge LLM:en struktur och återanvändbar funktionalitet.

Nu ska vi se hur vi kan använda detta i vår app.

## Integrera funktionsanrop i en applikation

När vi har testat det formaterade svaret från LLM:en kan vi nu integrera det i en applikation.

### Hantera flödet

Så här integrerar vi detta i vår applikation:

1. Först anropar vi OpenAI-tjänsterna och extraherar objekten för funktionsanrop från svaret `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Nu definierar vi funktionen som anropar Microsoft Learn API för att hämta en lista med kurser:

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

   Lägg märke till att vi nu skapar en faktisk Python-funktion som motsvarar funktionsnamnen som introducerades i variabeln `functions` . Vi gör också riktiga externa API-anrop för att hämta de data vi behöver. I det här fallet använder vi Microsoft Learn API för att söka efter utbildningsmoduler.

Okej, vi har alltså skapat `functions` variabler och en motsvarande Python-funktion. Hur talar vi om för LLM:en hur dessa ska kopplas ihop, så att vår Python-funktion anropas?

1. För att ta reda på om vi behöver anropa en Python-funktion måste vi granska LLM-svaret och se om ett objekt av typen `function_call` ingår, och i så fall anropa den angivna funktionen. Så här gör du den nämnda kontrollen:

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

   Med de här tre raderna ser vi till att extrahera funktionsnamnet och argumenten och sedan göra anropet:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Nedan visas utdata från körningen av koden:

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

1. Nu skickar vi det uppdaterade meddelandet, `messages` till LLM:en så att vi kan få ett svar på naturligt språk i stället för ett API-svar formaterat som JSON.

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

## Uppgift

För att fortsätta lära dig om funktionsanrop i Azure OpenAI kan du skapa:

- Fler parametrar för funktionen som kan hjälpa deltagarna att hitta fler kurser.
- Skapa ytterligare ett funktionsanrop som hämtar mer information från deltagaren, till exempel deras modersmål
- Skapa felhantering när funktionsanropet och/eller API-anropet inte returnerar några lämpliga kurser

Tips: Följ [Läs API-referensdokumentationen](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) för att se hur och var dessa data är tillgängliga.

## Bra jobbat! Fortsätt resan

När du har slutfört den här lektionen kan du ta en titt på vår [samling med lärresurser om generativ AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) för att fortsätta utveckla dina kunskaper om generativ AI!

Gå vidare till lektion 12, där vi ska titta på hur man [utformar UX för AI-applikationer](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->