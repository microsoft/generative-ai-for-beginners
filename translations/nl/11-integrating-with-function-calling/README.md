# Integreren met functieaanroepen

[![Integreren met functieaanroepen](../../../translated_images/nl/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Je hebt in de vorige lessen al heel wat geleerd. We kunnen het echter nog verder verbeteren. Een aantal zaken die we kunnen aanpakken, zijn hoe we een consistenter antwoordformaat kunnen krijgen, zodat het makkelijker is om het antwoord verderop te verwerken. Ook willen we misschien gegevens uit andere bronnen toevoegen om onze toepassing verder te verrijken.

Dit hoofdstuk behandelt de hierboven genoemde problemen.

## Inleiding

Deze les behandelt:

- Uitleggen wat functieaanroepen zijn en waarvoor ze gebruikt worden.
- Een functieaanroep maken met Azure OpenAI.
- Een functieaanroep integreren in een toepassing.

## Leerdoelen

Aan het einde van deze les kun je:

- Het doel van functieaanroepen uitleggen.
- Een functieaanroep instellen met de Azure OpenAI-service.
- Effectieve functieaanroepen ontwerpen voor het gebruiksscenario van je toepassing.

## Scenario: onze chatbot verbeteren met functies

In deze les willen we een functie bouwen voor onze onderwijsstartup waarmee gebruikers een chatbot kunnen gebruiken om technische cursussen te vinden. We bevelen cursussen aan die passen bij hun vaardigheidsniveau, huidige functie en interesse in technologie.

Om dit scenario uit te werken, gebruiken we een combinatie van:

- `Azure OpenAI` om een chatervaring voor de gebruiker te creëren.
- `Microsoft Learn Catalog API` om gebruikers te helpen cursussen te vinden op basis van hun verzoek.
- `Function Calling` om de vraag van de gebruiker op te halen en naar een functie te sturen om het API-verzoek uit te voeren.

Laten we om te beginnen bekijken waarom we überhaupt functieaanroepen zouden willen gebruiken:

## Waarom functieaanroepen

Vóór functieaanroepen waren antwoorden van een LLM ongestructureerd en inconsistent. Ontwikkelaars moesten complexe validatiecode schrijven om ervoor te zorgen dat ze met elke variant van een antwoord konden omgaan. Gebruikers konden geen antwoorden krijgen op vragen als "Wat is het huidige weer in Stockholm?". Dat komt doordat modellen beperkt waren tot de periode waarop de gegevens waren getraind.

Functieaanroepen zijn een functie van de Azure OpenAI-service waarmee de volgende beperkingen worden opgelost:

- **Consistent antwoordformaat**. Als we het antwoordformaat beter kunnen beheersen, kunnen we het antwoord makkelijker verderop integreren met andere systemen.
- **Externe gegevens**. De mogelijkheid om in een chatcontext gegevens uit andere bronnen van een toepassing te gebruiken.

## Het probleem illustreren aan de hand van een scenario

> We raden je aan het [meegeleverde notebook](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) te gebruiken als je het onderstaande scenario wilt uitvoeren. Je kunt ook gewoon verder lezen; we proberen een probleem te illustreren dat met functies kan worden opgelost.

Laten we kijken naar het voorbeeld dat het probleem met het antwoordformaat illustreert:

Stel dat we een database met studentgegevens willen maken, zodat we de juiste cursus aan hen kunnen voorstellen. Hieronder staan twee beschrijvingen van studenten die zeer vergelijkbare gegevens bevatten.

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

   Hieronder staat wat Python-code om onze verbinding met Azure OpenAI te configureren. Omdat we het v1-eindpunt gebruiken, hoeven we alleen `api_key` en `base_url` in te stellen (`api_version` is niet vereist).

1. Maak twee studentbeschrijvingen met behulp van de variabelen `student_1_description` en `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   We willen de bovenstaande studentbeschrijvingen naar een LLM sturen om de gegevens te parseren. Deze gegevens kunnen later in onze toepassing worden gebruikt en naar een API worden gestuurd of in een database worden opgeslagen.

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

   De bovenstaande prompts geven de LLM de opdracht om informatie te extraheren en het antwoord in JSON-indeling terug te sturen.

1. Nadat we de prompts en de verbinding met Azure OpenAI hebben ingesteld, sturen we de prompts nu naar de LLM met behulp van `client.responses.create`. We slaan de prompt op in de variabele `input` en wijzen de rol `user` toe. Hiermee bootsen we een bericht na dat door een gebruiker naar een chatbot wordt gestuurd.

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

Nu kunnen we beide verzoeken naar de LLM sturen en het antwoord dat we ontvangen bekijken door het als volgt op te halen: `openai_response1.output_text`.

1. Tot slot kunnen we het antwoord naar JSON-indeling converteren door `json.loads` aan te roepen:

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

   Hoewel de prompts hetzelfde zijn en de beschrijvingen vergelijkbaar zijn, zien we dat waarden van de eigenschap `Grades` verschillend zijn opgemaakt. Zo kunnen we bijvoorbeeld de indeling `3.7` of `3.7 GPA` krijgen.

   Dit resultaat ontstaat doordat de LLM ongestructureerde gegevens in de vorm van de geschreven prompt ontvangt en ook ongestructureerde gegevens terugstuurt. We hebben een gestructureerd formaat nodig, zodat we weten wat we kunnen verwachten wanneer we deze gegevens opslaan of gebruiken

Hoe lossen we het probleem met de opmaak dan op? Door functieaanroepen te gebruiken, kunnen we ervoor zorgen dat we gestructureerde gegevens terugkrijgen. Bij functieaanroepen roept de LLM zelf geen functies aan en voert die ook niet uit. In plaats daarvan maken we een structuur die de LLM moet volgen voor zijn antwoorden. Vervolgens gebruiken we die gestructureerde antwoorden om te bepalen welke functie we in onze toepassingen moeten uitvoeren.

![functieaanroepstroom](../../../translated_images/nl/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

We kunnen vervolgens de uitvoer van de functie nemen en die terugsturen naar de LLM. De LLM antwoordt dan in natuurlijke taal op de vraag van de gebruiker.

## Toepassingen van functieaanroepen

Er zijn veel verschillende toepassingen waarin functieaanroepen je app kunnen verbeteren, zoals:

- **Externe hulpprogramma's aanroepen**. Chatbots zijn erg goed in het beantwoorden van vragen van gebruikers. Met functieaanroepen kunnen chatbots berichten van gebruikers gebruiken om bepaalde taken uit te voeren. Een student kan de chatbot bijvoorbeeld vragen: "Stuur mijn docent een e-mail waarin staat dat ik meer hulp nodig heb bij dit onderwerp." Dit kan een functieaanroep naar `send_email(to: string, body: string)` uitvoeren.

- **API- of databasequery's maken**. Gebruikers kunnen informatie vinden met behulp van natuurlijke taal, die wordt omgezet in een opgemaakte query of API-aanvraag. Een voorbeeld hiervan is een docent die vraagt: "Wie zijn de studenten die de laatste opdracht hebben afgerond?" Dit kan een functie aanroepen met de naam `get_completed(student_name: string, assignment: int, current_status: string)`.

- **Gestructureerde gegevens maken**. Gebruikers kunnen een tekstblok of CSV-bestand nemen en de LLM gebruiken om er belangrijke informatie uit te halen. Een student kan bijvoorbeeld een Wikipedia-artikel over vredesakkoorden omzetten in AI-flashcards. Dit kan met een functie met de naam `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`.

## Je eerste functieaanroep maken

Het maken van een functieaanroep bestaat uit 3 hoofdstappen:

1. **De Responses API aanroepen** met een lijst van je functies (hulpprogramma's) en een gebruikersbericht.
2. **Het antwoord van het model lezen** om een actie uit te voeren, zoals het uitvoeren van een functie of API-aanroep.
3. **Nogmaals de Responses API aanroepen** met het antwoord van je functie, zodat die informatie kan worden gebruikt om een antwoord voor de gebruiker te maken.

![LLM-stroom](../../../translated_images/nl/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Stap 1 - berichten maken

De eerste stap is het maken van een gebruikersbericht. Je kunt dit dynamisch toewijzen door de waarde van een tekstinvoer te gebruiken, of hier een waarde toewijzen. Als je voor het eerst met de Responses API werkt, moeten we de `role` en de `content` van het bericht definiëren.

De `role` kan `system` (regels maken), `assistant` (het model) of `user` (de eindgebruiker) zijn. Voor functieaanroepen wijzen we dit toe als `user` en voegen we een voorbeeldvraag toe.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Door verschillende rollen toe te wijzen, is het voor de LLM duidelijk of het systeem of de gebruiker iets zegt. Dit helpt bij het opbouwen van een gespreksgeschiedenis waarop de LLM kan voortbouwen.

### Stap 2 - functies maken

Vervolgens definiëren we een functie en de parameters van die functie. We gebruiken hier slechts één functie met de naam `search_courses`, maar je kunt meerdere functies maken.

> **Belangrijk** : Functies worden opgenomen in het systeembericht aan de LLM en tellen mee voor het aantal beschikbare tokens.

Hieronder maken we de functies als een array met items. Elk item is een hulpprogramma in de platte Responses API-indeling, met de eigenschappen `type`, `name`, `description` en `parameters`:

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

Laten we hieronder elke functie-instantie wat gedetailleerder beschrijven:

- `name` - De naam van de functie die we willen laten aanroepen.
- `description` - Dit is de beschrijving van hoe de functie werkt. Het is hierbij belangrijk om specifiek en duidelijk te zijn.
- `parameters` - Een lijst met waarden en indelingen die je wilt dat het model in zijn antwoord produceert. De parametersarray bestaat uit items met de volgende eigenschappen:
  1.  `type` - Het gegevenstype waarin de eigenschappen worden opgeslagen.
  1.  `properties` - Een lijst met de specifieke waarden die het model voor zijn antwoord zal gebruiken.
      1. `name` - De sleutel is de naam van de eigenschap die het model in zijn opgemaakte antwoord zal gebruiken, bijvoorbeeld `product`.
      1. `type` - Het gegevenstype van deze eigenschap, bijvoorbeeld `string`.
      1. `description` - Beschrijving van de specifieke eigenschap.

Er is ook een optionele eigenschap `required` - een vereiste eigenschap om de functieaanroep te voltooien.

### Stap 3 - de functieaanroep uitvoeren

Nadat we een functie hebben gedefinieerd, moeten we deze opnemen in de aanroep van de Responses API. Dat doen we door `tools` aan het verzoek toe te voegen. In dit geval is dat `tools=functions`.

Je kunt ook `tool_choice` instellen op `auto`. Dit betekent dat we de LLM laten bepalen welke functie moet worden aangeroepen op basis van het gebruikersbericht, in plaats van zelf een functie toe te wijzen.

Hieronder staat code waarin we `client.responses.create` aanroepen. Merk op hoe we `tools=functions` en `tool_choice="auto"` instellen, zodat de LLM kan kiezen wanneer de functies die we beschikbaar stellen worden aangeroepen:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Het antwoord bevat nu een item `function_call` in `response.output`, dat er als volgt uitziet:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Hier zien we dat de functie `search_courses` is aangeroepen en met welke argumenten, zoals vermeld in de eigenschap `arguments` van het JSON-antwoord.

De LLM kon concluderen welke gegevens bij de argumenten van de functie passen, doordat deze werden geëxtraheerd uit de waarde die was opgegeven voor de parameter `input` in de aanroep van de Responses API. Hieronder volgt ter herinnering de waarde van `messages`:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Zoals je ziet, zijn `student`, `Azure` en `beginner` geëxtraheerd uit `messages` en als invoer voor de functie ingesteld. Op deze manier functies gebruiken is een uitstekende manier om informatie uit een prompt te halen, maar ook om de LLM structuur te bieden en herbruikbare functionaliteit te hebben.

Vervolgens bekijken we hoe we dit in onze app kunnen gebruiken.

## Functieaanroepen integreren in een toepassing

Nadat we het opgemaakte antwoord van de LLM hebben getest, kunnen we dit nu in een toepassing integreren.

### De stroom beheren

Laten we de volgende stappen nemen om dit in onze toepassing te integreren:

1. Eerst roepen we de OpenAI-services aan en halen we de functieaanroepitems uit het antwoord op `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Vervolgens definiëren we de functie die de Microsoft Learn API aanroept om een lijst met cursussen op te halen:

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

   Merk op dat we nu een echte Python-functie maken die overeenkomt met de functienamen die zijn geïntroduceerd in de variabele `functions`. We doen ook echte externe API-aanroepen om de benodigde gegevens op te halen. In dit geval gebruiken we de Microsoft Learn API om trainingsmodules te zoeken.

We hebben dus de variabelen `functions` en een bijbehorende Python-functie gemaakt. Hoe vertellen we de LLM hoe deze twee aan elkaar gekoppeld moeten worden, zodat onze Python-functie wordt aangeroepen?

1. Om te bepalen of we een Python-functie moeten aanroepen, moeten we het LLM-antwoord bekijken en controleren of het een item `function_call` bevat. Vervolgens roepen we de aangewezen functie aan. Hieronder zie je hoe je deze controle uitvoert:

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

   Hieronder staat de uitvoer van onze code:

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

1. Vervolgens sturen we het bijgewerkte bericht, `messages`, naar de LLM, zodat we een antwoord in natuurlijke taal ontvangen in plaats van een antwoord in JSON-indeling van een API.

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

Om verder te leren over Azure OpenAI Function Calling kun je het volgende bouwen:

- Meer parameters voor de functie die cursisten kunnen helpen meer cursussen te vinden.
- Maak een andere functieaanroep die meer informatie van de cursist opvraagt, zoals diens moedertaal
- Voeg foutafhandeling toe voor wanneer de functieaanroep en/of API-aanroep geen geschikte cursussen oplevert

Tip: Volg de pagina met de [referentiedocumentatie van de Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) om te zien hoe en waar deze gegevens beschikbaar zijn.

## Goed gedaan! Vervolg je reis

Bekijk na het voltooien van deze les onze [collectie over leren met generatieve AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis van generatieve AI verder uit te breiden!

Ga naar les 12, waar we bekijken hoe je [UX ontwerpt voor AI-toepassingen](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->