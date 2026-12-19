# Integreren met functieaanroepen

[![Integreren met functieaanroepen](../../../translated_images/nl/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

In de vorige lessen heb je al heel wat geleerd. Toch kunnen we nog verbeteringen aanbrengen. We kunnen bijvoorbeeld zorgen voor een consistentere antwoordindeling, zodat we het antwoord achteraf gemakkelijker kunnen verwerken. Ook willen we mogelijk gegevens uit andere bronnen toevoegen om onze toepassing verder te verrijken.

In dit hoofdstuk pakken we de hierboven genoemde problemen aan.

## Inleiding

In deze les behandelen we:

- Uitleggen wat functieaanroepen zijn en waarvoor je ze kunt gebruiken.
- Een functieaanroep maken met Azure OpenAI.
- Een functieaanroep integreren in een toepassing.

## Leerdoelen

Aan het einde van deze les kun je:

- Uitleggen waarvoor functieaanroepen worden gebruikt.
- Een functieaanroep instellen met de Azure OpenAI-service.
- Effectieve functieaanroepen ontwerpen voor de gebruikssituatie van je toepassing.

## Scenario: onze chatbot verbeteren met functies

In deze les willen we een functie bouwen voor onze onderwijsstartup waarmee gebruikers een chatbot kunnen gebruiken om technische cursussen te vinden. We bevelen cursussen aan die passen bij hun vaardigheidsniveau, huidige functie en interesse in technologie.

Voor dit scenario gebruiken we een combinatie van:

- `Azure OpenAI` om een chatervaring voor de gebruiker te creëren.
- `Microsoft Learn Catalog API` om gebruikers te helpen cursussen te vinden op basis van hun verzoek.
- `Function Calling` om de vraag van de gebruiker te verwerken en naar een functie te sturen, zodat die een API-aanvraag kan doen.

Laten we om te beginnen bekijken waarom we überhaupt functieaanroepen zouden willen gebruiken:

## Waarom functieaanroepen?

Voordat functieaanroepen bestonden, waren antwoorden van een LLM ongestructureerd en inconsistent. Ontwikkelaars moesten complexe validatiecode schrijven om ervoor te zorgen dat ze elke mogelijke variant van een antwoord konden verwerken. Gebruikers konden geen antwoord krijgen op vragen zoals 'Wat is het huidige weer in Stockholm?'. Dat kwam doordat modellen beperkt waren tot de gegevens waarop ze waren getraind.

Functieaanroepen zijn een functie van de Azure OpenAI-service waarmee je de volgende beperkingen kunt overwinnen:

- **Consistente antwoordindeling**. Als we de antwoordindeling beter kunnen beheersen, kunnen we het antwoord achteraf gemakkelijker integreren met andere systemen.
- **Externe gegevens**. De mogelijkheid om gegevens uit andere bronnen van een toepassing te gebruiken in een chatcontext.

## Het probleem illustreren met een scenario

> We raden je aan het [meegeleverde notitieboek](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) te gebruiken als je het onderstaande scenario wilt uitvoeren. Je kunt ook gewoon verder lezen terwijl we een probleem illustreren dat met functies kan worden opgelost.

Laten we een voorbeeld bekijken dat het probleem met de antwoordindeling illustreert:

Stel dat we een database met studentgegevens willen maken, zodat we hun de juiste cursus kunnen aanbevelen. Hieronder staan twee beschrijvingen van studenten met zeer vergelijkbare gegevens.

1. Maak verbinding met onze Azure OpenAI-resource:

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

   Hieronder staat Python-code om onze verbinding met Azure OpenAI te configureren. Omdat we het v1-eindpunt gebruiken, hoeven we alleen `api_key` en `base_url` (geen `api_version` is vereist).

1. Twee studentbeschrijvingen maken met behulp van variabelen `student_1_description` en `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   We willen de bovenstaande studentbeschrijvingen naar een LLM sturen om de gegevens te parseren. Deze gegevens kunnen later in onze toepassing worden gebruikt en naar een API worden verzonden of in een database worden opgeslagen.

1. Laten we twee identieke prompts maken waarin we de LLM vertellen in welke informatie we geïnteresseerd zijn:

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

   De bovenstaande prompts vragen de LLM om informatie te extraheren en het antwoord in JSON-indeling terug te geven.

1. Nadat we de prompts en de verbinding met Azure OpenAI hebben ingesteld, sturen we de prompts nu naar de LLM met behulp van `client.responses.create`. We slaan de prompt op in de `input` variabele en wijzen de rol toe aan `user`. Zo bootsen we na dat een gebruiker een bericht naar een chatbot stuurt.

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

Nu kunnen we beide verzoeken naar de LLM sturen en het ontvangen antwoord bekijken door het als volgt op te halen `openai_response1.output_text`.

1. Tot slot kunnen we het antwoord naar JSON-indeling converteren door aan te roepen `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Antwoord 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Antwoord 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Hoewel de prompts hetzelfde zijn en de beschrijvingen op elkaar lijken, zien we dat de waarden van de `Grades` eigenschap verschillend zijn opgemaakt; soms krijgen we bijvoorbeeld de indeling `3.7` of `3.7 GPA` .

   Dit resultaat komt doordat de LLM ongestructureerde gegevens in de vorm van de geschreven prompt ontvangt en ook ongestructureerde gegevens teruggeeft. We hebben een gestructureerde indeling nodig, zodat we weten wat we kunnen verwachten wanneer we deze gegevens opslaan of gebruiken.

Hoe lossen we het probleem met de indeling dan op? Met functieaanroepen kunnen we ervoor zorgen dat we gestructureerde gegevens terugkrijgen. Bij functieaanroepen roept de LLM geen functies aan en voert deze ook niet uit. In plaats daarvan maken we een structuur die de LLM moet volgen bij het formuleren van antwoorden. Vervolgens gebruiken we die gestructureerde antwoorden om te bepalen welke functie onze toepassingen moeten uitvoeren.

![functiestroom](../../../translated_images/nl/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Vervolgens kunnen we de uitvoer van de functie nemen en terugsturen naar de LLM. De LLM geeft dan in natuurlijke taal antwoord op de vraag van de gebruiker.

## Toepassingen van functieaanroepen

Er zijn veel verschillende toepassingen waarbij functieaanroepen je app kunnen verbeteren, zoals:

- **Externe tools aanroepen**. Chatbots zijn erg goed in het beantwoorden van vragen van gebruikers. Met functieaanroepen kunnen chatbots berichten van gebruikers gebruiken om bepaalde taken uit te voeren. Een student kan bijvoorbeeld aan de chatbot vragen: 'Stuur een e-mail naar mijn docent waarin staat dat ik meer hulp nodig heb bij dit onderwerp.' Dit kan een functieaanroep doen naar `send_email(to: string, body: string)`

- **API-aanvragen of databasequery's maken**. Gebruikers kunnen informatie opvragen in natuurlijke taal, die vervolgens wordt omgezet in een opgemaakte query of API-aanvraag. Een voorbeeld hiervan is een docent die vraagt: 'Welke studenten hebben de laatste opdracht gemaakt?' Daarvoor kan een functie met de naam worden aangeroepen `get_completed(student_name: string, assignment: int, current_status: string)`

- **Gestructureerde gegevens maken**. Gebruikers kunnen een tekstblok of CSV-bestand nemen en de LLM gebruiken om er belangrijke informatie uit te halen. Een student kan bijvoorbeeld een Wikipedia-artikel over vredesakkoorden omzetten in AI-flashcards. Dit kan met een functie met de naam `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Je eerste functieaanroep maken

Het maken van een functieaanroep bestaat uit drie hoofdstappen:

1. **De** Responses API aanroepen met een lijst van je functies (tools) en een gebruikersbericht.
2. **Het** antwoord van het model lezen om een actie uit te voeren, zoals een functie of API-aanroep.
3. **Nogmaals** de Responses API aanroepen met het antwoord van je functie, zodat je die informatie kunt gebruiken om een antwoord aan de gebruiker te maken.

![LLM-stroom](../../../translated_images/nl/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Stap 1 - berichten maken

De eerste stap is een gebruikersbericht maken. Je kunt dit dynamisch instellen door de waarde van een tekstinvoer te gebruiken, of hier zelf een waarde toewijzen. Als je voor het eerst met de Responses API werkt, moeten we het `role` en de `content` van het bericht definiëren.

De `role` kan bijvoorbeeld `system` (regels vaststellen voor), `assistant` (het model) of `user` (de eindgebruiker). Voor functieaanroepen stellen we dit in op `user` en een voorbeeldvraag.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Door verschillende rollen toe te wijzen, is voor de LLM duidelijk of het systeem iets zegt of de gebruiker. Zo kan een gespreksgeschiedenis worden opgebouwd waarop de LLM kan voortbouwen.

### Stap 2 - functies maken

Vervolgens definiëren we een functie en de parameters ervan. Hier gebruiken we één functie met de naam `search_courses` , maar je kunt meerdere functies maken.

> **Belangrijk** : Functies worden opgenomen in het systeembericht aan de LLM en tellen mee voor het aantal beschikbare tokens.

Hieronder maken we de functies als een array van items. Elk item is een tool in de platte indeling van de Responses API, met de eigenschappen `type`, `name`, `description` en `parameters`:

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

Hieronder beschrijven we elke functie-instantie in meer detail:

- `name` - De naam van de functie die we willen laten aanroepen.
- `description` - Dit is een beschrijving van de werking van de functie. Het is belangrijk om specifiek en duidelijk te zijn.
- `parameters` - Een lijst met waarden en indelingen die je het model in zijn antwoord wilt laten produceren. De parametersarray bestaat uit items met de volgende eigenschappen:
  1.  `type` - Het gegevenstype waarin de eigenschappen worden opgeslagen.
  1.  `properties` - Een lijst met specifieke waarden die het model voor zijn antwoord kan gebruiken
      1. `name` - De sleutel is de naam van de eigenschap die het model in zijn opgemaakte antwoord gebruikt, bijvoorbeeld `product`.
      1. `type` - Het gegevenstype van deze eigenschap, bijvoorbeeld `string`.
      1. `description` - Een beschrijving van de specifieke eigenschap.

Er is ook een optionele eigenschap `required` - een verplichte eigenschap om de functieaanroep te kunnen voltooien.

### Stap 3 - de functieaanroep uitvoeren

Nadat we een functie hebben gedefinieerd, moeten we deze opnemen in de aanroep van de Responses API. Dat doen we door `tools` aan het verzoek toe te voegen. In dit geval `tools=functions`.

We kunnen ook `tool_choice` instellen op `auto`. Dit betekent dat we de LLM op basis van het gebruikersbericht laten bepalen welke functie moet worden aangeroepen, in plaats van dit zelf toe te wijzen.

Hieronder staat code waarmee we `client.responses.create`aanroepen. Let op hoe we `tools=functions` en `tool_choice="auto"` instellen, zodat de LLM zelf kan kiezen wanneer deze de functies aanroept die we aanbieden:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Het antwoord bevat nu een `function_call` item in `response.output` dat er als volgt uitziet:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Hier zien we hoe de functie `search_courses` is aangeroepen en met welke argumenten, zoals vermeld in de `arguments` eigenschap in het JSON-antwoord.

De LLM kon de gegevens vinden die bij de argumenten van de functie passen door deze te halen uit de waarde die aan de `input` parameter in de Responses API-aanroep was doorgegeven. Hieronder vind je ter herinnering de `messages` waarde:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Zoals je ziet, zijn `student`, `Azure` en `beginner` geëxtraheerd uit `messages` en als invoer aan de functie doorgegeven. Functies op deze manier gebruiken is een uitstekende manier om informatie uit een prompt te halen, maar ook om structuur aan de LLM te bieden en herbruikbare functionaliteit te creëren.

Vervolgens bekijken we hoe we dit in onze app kunnen gebruiken.

## Functieaanroepen integreren in een toepassing

Nadat we het opgemaakte antwoord van de LLM hebben getest, kunnen we dit nu integreren in een toepassing.

### De stroom beheren

Laten we de volgende stappen nemen om dit in onze toepassing te integreren:

1. Eerst roepen we de OpenAI-services aan en halen we de functieaanroepitems uit het antwoord `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Nu definiëren we de functie die de Microsoft Learn API aanroept om een lijst met cursussen op te halen:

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

   Let op: we maken nu een echte Python-functie die overeenkomt met de functienamen die zijn geïntroduceerd in de `functions` variabele. We doen ook echte externe API-aanroepen om de benodigde gegevens op te halen. In dit geval gebruiken we de Microsoft Learn API om trainingsmodules te zoeken.

Oké, we hebben dus `functions` variabelen en een bijbehorende Python-functie gemaakt. Hoe vertellen we de LLM dat deze twee bij elkaar horen, zodat onze Python-functie wordt aangeroepen?

1. Om te bepalen of we een Python-functie moeten aanroepen, moeten we het antwoord van de LLM bekijken en controleren of het een `function_call` item bevat. Vervolgens roepen we de aangewezen functie aan. Zo voer je die controle uit:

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

   Met deze drie regels halen we de functienaam en de argumenten op en voeren we de aanroep uit:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Hieronder staat de uitvoer nadat we onze code hebben uitgevoerd:

   **Uitvoer**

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

1. Nu sturen we het bijgewerkte bericht, `messages` naar de LLM, zodat we een antwoord in natuurlijke taal ontvangen in plaats van een API-antwoord in JSON-indeling.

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

   **Uitvoer**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Opdracht

Om verder te leren over Azure OpenAI Function Calling, kun je het volgende bouwen:

- Meer parameters voor de functie die cursisten kunnen helpen meer cursussen te vinden.
- Maak een andere functieaanroep die meer informatie van de cursist opvraagt, zoals diens moedertaal
- Foutafhandeling toevoegen wanneer de functieaanroep en/of API-aanroep geen geschikte cursussen oplevert

Tip: Volg de [documentatie van de Learn API-referentie](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) pagina om te zien hoe en waar deze gegevens beschikbaar zijn.

## Goed gedaan! Vervolg je leerreis

Bekijk na het voltooien van deze les onze [collectie over generatieve AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis van generatieve AI verder uit te breiden!

Ga naar les 12, waar we bekijken hoe je [de UX voor AI-toepassingen ontwerpt](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->