# Integration mit Function Calling

[![Integration mit Function Calling](../../../translated_images/de/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

In den vorherigen Lektionen haben Sie bereits einiges gelernt. Wir können jedoch noch mehr verbessern. Wir können beispielsweise für ein einheitlicheres Antwortformat sorgen, damit sich die Antwort anschließend leichter weiterverarbeiten lässt. Außerdem möchten wir möglicherweise Daten aus anderen Quellen hinzufügen, um unsere Anwendung weiter anzureichern.

Mit den oben genannten Problemen befasst sich dieses Kapitel.

## Einführung

In dieser Lektion behandeln wir:

- Erklären, was Function Calling ist und welche Anwendungsfälle es gibt.
- Erstellen eines Funktionsaufrufs mit Azure OpenAI.
- Integrieren eines Funktionsaufrufs in eine Anwendung.

## Lernziele

Am Ende dieser Lektion können Sie:

- den Zweck von Function Calling erklären.
- einen Funktionsaufruf mit dem Azure OpenAI Service einrichten.
- effektive Funktionsaufrufe für den Anwendungsfall Ihrer Anwendung entwerfen.

## Szenario: Unseren Chatbot mit Funktionen verbessern

In dieser Lektion möchten wir für unser Bildungs-Startup ein Feature entwickeln, mit dem Benutzer mithilfe eines Chatbots technische Kurse finden können. Wir empfehlen Kurse, die ihrem Kenntnisstand, ihrer aktuellen Position und ihren Interessen im Technologiebereich entsprechen.

Um dieses Szenario umzusetzen, verwenden wir eine Kombination aus:

- `Azure OpenAI` um dem Benutzer ein Chat-Erlebnis zu bieten.
- `Microsoft Learn Catalog API` um Benutzern dabei zu helfen, anhand ihrer Anfrage Kurse zu finden.
- `Function Calling` um die Benutzeranfrage entgegenzunehmen und sie an eine Funktion weiterzuleiten, die die API-Anfrage stellt.

Schauen wir uns zunächst an, warum wir überhaupt Function Calling verwenden möchten:

## Warum Function Calling

Vor der Einführung von Function Calling waren Antworten eines LLM unstrukturiert und uneinheitlich. Entwickler mussten komplexen Validierungscode schreiben, um sicherzustellen, dass sie mit jeder Variante einer Antwort umgehen konnten. Benutzer konnten keine Fragen wie „Wie ist das aktuelle Wetter in Stockholm?“ beantwortet bekommen. Das liegt daran, dass die Modelle auf den Zeitraum beschränkt waren, aus dem ihre Trainingsdaten stammten.

Function Calling ist ein Feature des Azure OpenAI Service, mit dem sich die folgenden Einschränkungen überwinden lassen:

- **Einheitliches Antwortformat**. Wenn wir das Antwortformat besser steuern können, lässt sich die Antwort anschließend leichter in andere Systeme integrieren.
- **Externe Daten**. Möglichkeit, Daten aus anderen Quellen einer Anwendung im Chat-Kontext zu verwenden.

## Das Problem anhand eines Szenarios veranschaulichen

> Wir empfehlen Ihnen, das [enthaltene Notebook](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) zu verwenden, wenn Sie das folgende Szenario ausführen möchten. Sie können auch einfach weiterlesen, während wir ein Problem veranschaulichen, bei dessen Lösung Funktionen helfen können.

Schauen wir uns das Beispiel an, das das Problem mit dem Antwortformat veranschaulicht:

Angenommen, wir möchten eine Datenbank mit Studentendaten erstellen, damit wir ihnen passende Kurse vorschlagen können. Im Folgenden finden Sie zwei Beschreibungen von Studenten, deren enthaltene Daten sehr ähnlich sind.

1. Stellen Sie eine Verbindung zu Ihrer Azure OpenAI-Ressource her:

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

   Im Folgenden finden Sie Python-Code zum Konfigurieren unserer Verbindung mit Azure OpenAI. Da wir den v1-Endpunkt verwenden, müssen wir nur `api_key` und `base_url` (nein `api_version` ist erforderlich).

1. Zwei Studentenbeschreibungen mithilfe von Variablen erstellen `student_1_description` und `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Wir möchten die oben genannten Studentenbeschreibungen an ein LLM senden, damit es die Daten analysiert. Diese Daten können später in unserer Anwendung verwendet und an eine API gesendet oder in einer Datenbank gespeichert werden.

1. Erstellen wir zwei identische Prompts, in denen wir dem LLM mitteilen, welche Informationen uns interessieren:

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

   Die obigen Prompts weisen das LLM an, Informationen zu extrahieren und die Antwort im JSON-Format zurückzugeben.

1. Nachdem wir die Prompts und die Verbindung zu Azure OpenAI eingerichtet haben, senden wir die Prompts nun mithilfe von `client.responses.create`an das LLM. Wir speichern den Prompt in der `input` Variablen und weisen `user`die Rolle zu. Damit soll eine Nachricht simuliert werden, die ein Benutzer an einen Chatbot schreibt.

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

Nun können wir beide Anfragen an das LLM senden und die erhaltene Antwort untersuchen, indem wir sie wie folgt abrufen `openai_response1.output_text`.

1. Abschließend können wir die Antwort durch den Aufruf von `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Antwort 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Antwort 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Obwohl die Prompts gleich und die Beschreibungen ähnlich sind, sehen wir, dass die Werte der Eigenschaft `Grades` unterschiedlich formatiert sind, da wir manchmal das Format `3.7` oder `3.7 GPA` erhalten.

   Das liegt daran, dass das LLM unstrukturierte Daten in Form des geschriebenen Prompts aufnimmt und ebenfalls unstrukturierte Daten zurückgibt. Wir benötigen ein strukturiertes Format, damit wir wissen, was uns erwartet, wenn wir diese Daten speichern oder verwenden.

Wie lässt sich das Formatierungsproblem also lösen? Mit Function Calling können wir sicherstellen, dass wir strukturierte Daten zurückerhalten. Bei Function Calling ruft das LLM keine Funktionen tatsächlich auf und führt sie auch nicht aus. Stattdessen erstellen wir eine Struktur, an die sich das LLM bei seinen Antworten halten soll. Anschließend verwenden wir diese strukturierten Antworten, um zu bestimmen, welche Funktion in unseren Anwendungen ausgeführt werden soll.

![Funktionsablauf](../../../translated_images/de/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Anschließend können wir das Ergebnis der Funktion an das LLM zurücksenden. Das LLM antwortet dann in natürlicher Sprache auf die Anfrage des Benutzers.

## Anwendungsfälle für Funktionsaufrufe

Es gibt viele verschiedene Anwendungsfälle, in denen Funktionsaufrufe Ihre App verbessern können, zum Beispiel:

- **Externe Tools aufrufen**. Chatbots eignen sich hervorragend dazu, Fragen von Benutzern zu beantworten. Mithilfe von Function Calling können Chatbots Nachrichten von Benutzern verwenden, um bestimmte Aufgaben zu erledigen. Ein Student kann beispielsweise den Chatbot bitten: „Sende meinem Dozenten eine E-Mail und teile ihm mit, dass ich bei diesem Thema mehr Unterstützung benötige.“ Dadurch kann ein Funktionsaufruf an `send_email(to: string, body: string)`

- **API- oder Datenbankabfragen erstellen**. Benutzer können Informationen in natürlicher Sprache anfordern, die in eine formatierte Abfrage oder API-Anfrage umgewandelt wird. Ein Beispiel wäre eine Lehrkraft, die fragt: „Welche Studenten haben die letzte Aufgabe abgeschlossen?“ Daraufhin könnte eine Funktion mit dem Namen `get_completed(student_name: string, assignment: int, current_status: string)`

- **Strukturierte Daten erstellen**. Benutzer können einen Textblock oder eine CSV-Datei verwenden und mithilfe des LLM wichtige Informationen daraus extrahieren. Ein Student kann beispielsweise einen Wikipedia-Artikel über Friedensabkommen in KI-Lernkarten umwandeln. Dazu kann eine Funktion mit dem Namen `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Ihren ersten Funktionsaufruf erstellen

Das Erstellen eines Funktionsaufrufs umfasst drei Hauptschritte:

1. **Aufrufen** der Responses API mit einer Liste Ihrer Funktionen (Tools) und einer Benutzernachricht.
2. **Lesen** der Modellantwort, um eine Aktion auszuführen, d. h. eine Funktion oder einen API-Aufruf auszuführen.
3. **Ausführen** eines weiteren Aufrufs an die Responses API mit der Antwort Ihrer Funktion, um diese Informationen für eine Antwort an den Benutzer zu verwenden.

![LLM-Ablauf](../../../translated_images/de/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Schritt 1 – Nachrichten erstellen

Der erste Schritt besteht darin, eine Benutzernachricht zu erstellen. Sie können diese dynamisch zuweisen, indem Sie den Wert einer Texteingabe verwenden, oder hier einen Wert festlegen. Wenn Sie zum ersten Mal mit der Responses API arbeiten, müssen wir `role` und `content` der Nachricht festlegen.

Die `role` kann entweder `system` (Regeln festlegen), `assistant` (das Modell) oder `user` (der Endbenutzer)sein. Für Function Calling legen wir sie als `user` und eine Beispielfrage fest.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Durch die Zuweisung verschiedener Rollen wird dem LLM klar, ob das System oder der Benutzer etwas sagt. So lässt sich ein Gesprächsverlauf erstellen, auf dem das LLM aufbauen kann.

### Schritt 2 – Funktionen erstellen

Als Nächstes definieren wir eine Funktion und ihre Parameter. Hier verwenden wir nur eine Funktion namens `search_courses` Sie können aber auch mehrere Funktionen erstellen.

> **Wichtig** : Funktionen werden in die Systemnachricht an das LLM aufgenommen und zählen zu den verfügbaren Tokens.

Im Folgenden erstellen wir die Funktionen als Array von Elementen. Jedes Element ist ein Tool im flachen Format der Responses API mit den Eigenschaften `type`, `name`, `description` und `parameters`:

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

Im Folgenden beschreiben wir jede Funktionsinstanz genauer:

- `name` - Der Name der Funktion, die aufgerufen werden soll.
- `description` - Dies ist die Beschreibung der Funktionsweise. Hier ist es wichtig, präzise und klar zu sein.
- `parameters` - Eine Liste der Werte und Formate, die das Modell in seiner Antwort erzeugen soll. Das Parameter-Array besteht aus Elementen mit den folgenden Eigenschaften:
  1.  `type` - Der Datentyp, in dem die Eigenschaften gespeichert werden.
  1.  `properties` - Liste der konkreten Werte, die das Modell für seine Antwort verwendet
      1. `name` - Der Schlüssel ist der Name der Eigenschaft, die das Modell in seiner formatierten Antwort verwendet, zum Beispiel `product`.
      1. `type` - Der Datentyp dieser Eigenschaft, zum Beispiel `string`.
      1. `description` - Beschreibung der konkreten Eigenschaft.

Außerdem gibt es eine optionale Eigenschaft `required` - die erforderliche Eigenschaft, damit der Funktionsaufruf ausgeführt werden kann.

### Schritt 3 – Funktionsaufruf ausführen

Nachdem wir eine Funktion definiert haben, müssen wir sie nun in den Aufruf der Responses API aufnehmen. Dazu fügen wir `tools` zur Anfrage hinzu. In diesem Fall `tools=functions`.

Es gibt auch die Möglichkeit, `tool_choice` auf `auto`festzulegen. Das bedeutet, dass wir das LLM anhand der Benutzernachricht entscheiden lassen, welche Funktion aufgerufen werden soll, statt dies selbst festzulegen.

Hier sehen Sie Code, mit dem wir `client.responses.create`aufrufen. Beachten Sie, dass wir `tools=functions` und `tool_choice="auto"` festlegen und dem LLM damit die Wahl überlassen, wann es die bereitgestellten Funktionen aufruft:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Die zurückgegebene Antwort enthält nun ein `function_call` Element in `response.output` das wie folgt aussieht:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Hier sehen wir, wie die Funktion `search_courses` aufgerufen wurde und mit welchen Argumenten, wie in der Eigenschaft `arguments` der JSON-Antwort aufgeführt.

Das LLM konnte die Daten finden, die zu den Argumenten der Funktion passen, indem es sie aus dem Wert extrahierte, der dem Parameter `input` im Aufruf der Responses API übergeben wurde. Zur Erinnerung folgt hier der Wert `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Wie Sie sehen, wurden `student`, `Azure` und `beginner` aus `messages` extrahiert und als Eingabe für die Funktion festgelegt. Die Verwendung von Funktionen auf diese Weise eignet sich hervorragend, um Informationen aus einem Prompt zu extrahieren, dem LLM zugleich Struktur zu geben und wiederverwendbare Funktionalität bereitzustellen.

Als Nächstes sehen wir uns an, wie wir dies in unserer App verwenden können.

## Funktionsaufrufe in eine Anwendung integrieren

Nachdem wir die formatierte Antwort des LLM getestet haben, können wir sie nun in eine Anwendung integrieren.

### Den Ablauf verwalten

Um dies in unsere Anwendung zu integrieren, gehen wir folgendermaßen vor:

1. Zunächst rufen wir die OpenAI-Dienste auf und extrahieren die Funktionsaufrufelemente aus der Antwort. `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Nun definieren wir die Funktion, die die Microsoft Learn API aufruft, um eine Liste von Kursen abzurufen:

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

   Beachten Sie, dass wir jetzt eine echte Python-Funktion erstellen, die den Funktionsnamen in der Variablen `functions` zugeordnet ist. Außerdem führen wir echte externe API-Aufrufe aus, um die benötigten Daten abzurufen. In diesem Fall verwenden wir die Microsoft Learn API, um nach Schulungsmodulen zu suchen.

Okay, wir haben also `functions` Variablen und eine entsprechende Python-Funktion erstellt. Wie teilen wir dem LLM mit, wie diese beiden zusammengehören, damit unsere Python-Funktion aufgerufen wird?

1. Um festzustellen, ob eine Python-Funktion aufgerufen werden muss, müssen wir die LLM-Antwort prüfen und feststellen, ob ein `function_call` Element darin enthalten ist, und die angegebene Funktion aufrufen. So können Sie die erwähnte Prüfung durchführen:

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

   Mit diesen drei Zeilen extrahieren wir den Funktionsnamen und die Argumente und führen den Aufruf aus:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Im Folgenden sehen Sie die Ausgabe beim Ausführen unseres Codes:

   **Ausgabe**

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

1. Nun senden wir die aktualisierte Nachricht `messages` an das LLM, damit wir eine Antwort in natürlicher Sprache anstelle einer API-Antwort im JSON-Format erhalten.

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

   **Ausgabe**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Aufgabe

Um dein Wissen zu Azure OpenAI Function Calling zu vertiefen, kannst du Folgendes erstellen:

- Weitere Funktionsparameter, die Lernenden helfen könnten, mehr Kurse zu finden.
- Erstelle einen weiteren Funktionsaufruf, der mehr Informationen von den Lernenden erfasst, zum Beispiel ihre Muttersprache.
- Erstelle eine Fehlerbehandlung für den Fall, dass der Funktionsaufruf und/oder der API-Aufruf keine geeigneten Kurse zurückgeben

Hinweis: Folge der [Learn-API-Referenzdokumentation](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) Seite, um zu sehen, wie und wo diese Daten verfügbar sind.

## Gute Arbeit! Setze deine Reise fort

Nach Abschluss dieser Lektion solltest du dir unsere [Sammlung zum Lernen generativer KI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ansehen, um dein Wissen über generative KI weiter zu vertiefen!

Geh weiter zu Lektion 12, in der wir uns ansehen, wie man [die UX für KI-Anwendungen gestaltet](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->