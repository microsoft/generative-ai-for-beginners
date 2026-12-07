# Integration mit Function Calling

[![Integration mit Function Calling](../../../translated_images/de/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

In den vorherigen Lektionen hast du bereits einiges gelernt. Wir können uns jedoch noch weiter verbessern. Wir können zum Beispiel dafür sorgen, dass das Antwortformat konsistenter ist und sich die Antwort dadurch nachgelagert leichter weiterverarbeiten lässt. Außerdem möchten wir möglicherweise Daten aus anderen Quellen hinzufügen, um unsere Anwendung weiter anzureichern.

In diesem Kapitel geht es darum, die oben genannten Probleme zu lösen.

## Einführung

In dieser Lektion behandeln wir:

- Erklären, was Function Calling ist und wofür es verwendet wird.
- Erstellen eines Funktionsaufrufs mit Azure OpenAI.
- Integrieren eines Funktionsaufrufs in eine Anwendung.

## Lernziele

Am Ende dieser Lektion kannst du:

- Den Zweck von Function Calling erläutern.
- Einen Funktionsaufruf mit dem Azure OpenAI Service einrichten.
- Effektive Funktionsaufrufe für den Anwendungsfall deiner Anwendung entwerfen.

## Szenario: Unseren Chatbot mit Funktionen verbessern

In dieser Lektion möchten wir für unser Bildungs-Startup eine Funktion entwickeln, mit der Nutzer mithilfe eines Chatbots technische Kurse finden können. Wir empfehlen Kurse, die ihrem Kenntnisstand, ihrer aktuellen Rolle und ihren Interessengebieten entsprechen.

Für dieses Szenario verwenden wir eine Kombination aus:

- `Azure OpenAI`, um für den Nutzer ein Chat-Erlebnis zu schaffen.
- `Microsoft Learn Catalog API`, damit Nutzer anhand ihrer Anfrage Kurse finden können.
- `Function Calling`, um die Anfrage des Nutzers entgegenzunehmen und an eine Funktion weiterzuleiten, die den API-Aufruf ausführt.

Sehen wir uns zunächst an, warum wir überhaupt Function Calling verwenden möchten:

## Warum Function Calling

Vor der Einführung von Function Calling waren Antworten eines LLM unstrukturiert und uneinheitlich. Entwickler mussten komplexen Validierungscode schreiben, um sicherzustellen, dass sie jede Variante einer Antwort verarbeiten konnten. Nutzer konnten keine Antworten auf Fragen wie „Wie ist das aktuelle Wetter in Stockholm?“ erhalten. Das liegt daran, dass die Modelle auf die Zeit beschränkt waren, bis zu der ihre Daten trainiert worden waren.

Function Calling ist eine Funktion des Azure OpenAI Service, mit der sich die folgenden Einschränkungen überwinden lassen:

- **Konsistentes Antwortformat**. Wenn wir das Antwortformat besser kontrollieren können, lässt sich die Antwort einfacher nachgelagert in andere Systeme integrieren.
- **Externe Daten**. Möglichkeit, Daten aus anderen Quellen einer Anwendung im Chat-Kontext zu verwenden.

## Veranschaulichung des Problems anhand eines Szenarios

> Wir empfehlen dir, das [enthaltene Notebook](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) zu verwenden, wenn du das folgende Szenario ausführen möchtest. Du kannst auch einfach weiterlesen, während wir ein Problem veranschaulichen, bei dessen Lösung Funktionen helfen können.

Sehen wir uns das Beispiel an, das das Problem mit dem Antwortformat veranschaulicht:

Nehmen wir an, wir möchten eine Datenbank mit Studentendaten erstellen, damit wir ihnen den passenden Kurs vorschlagen können. Im Folgenden findest du zwei Beschreibungen von Studierenden, die sehr ähnliche Daten enthalten.

1. Stelle eine Verbindung zu unserer Azure OpenAI-Ressource her:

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

   Unten findest du etwas Python-Code zum Konfigurieren unserer Verbindung zu Azure OpenAI. Da wir den v1-Endpunkt verwenden, müssen wir nur `api_key` und `base_url` festlegen (`api_version` ist nicht erforderlich).

1. Erstelle zwei Beschreibungen von Studierenden mithilfe der Variablen `student_1_description` und `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Wir möchten die obigen Beschreibungen der Studierenden an ein LLM senden, damit es die Daten analysiert. Diese Daten können später in unserer Anwendung verwendet und an eine API gesendet oder in einer Datenbank gespeichert werden.

1. Erstellen wir zwei identische Prompts, in denen wir das LLM anweisen, die für uns relevanten Informationen zu ermitteln:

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

1. Nachdem wir die Prompts und die Verbindung zu Azure OpenAI eingerichtet haben, senden wir die Prompts nun mithilfe von `client.responses.create` an das LLM. Wir speichern den Prompt in der Variablen `input` und weisen ihm die Rolle `user` zu. Damit ahmen wir eine Nachricht nach, die ein Nutzer an einen Chatbot schreibt.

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

Jetzt können wir beide Anfragen an das LLM senden und die erhaltene Antwort untersuchen, indem wir sie wie folgt aufrufen: `openai_response1.output_text`.

1. Schließlich können wir die Antwort durch Aufrufen von `json.loads` in das JSON-Format umwandeln:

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

   Obwohl die Prompts identisch und die Beschreibungen ähnlich sind, sehen wir, dass die Werte der Eigenschaft `Grades` unterschiedlich formatiert sind. So kann das Format zum Beispiel manchmal `3.7` oder `3.7 GPA` sein.

   Dieses Ergebnis entsteht, weil das LLM unstrukturierte Daten in Form des geschriebenen Prompts erhält und ebenfalls unstrukturierte Daten zurückgibt. Wir benötigen ein strukturiertes Format, damit wir wissen, was uns beim Speichern oder Verwenden dieser Daten erwartet.

Wie lösen wir also das Formatierungsproblem? Durch den Einsatz von Function Calling können wir sicherstellen, dass wir strukturierte Daten zurückerhalten. Beim Function Calling ruft das LLM keine Funktionen tatsächlich auf und führt sie auch nicht aus. Stattdessen erstellen wir eine Struktur, an die sich das LLM bei seinen Antworten halten soll. Anschließend verwenden wir diese strukturierten Antworten, um zu bestimmen, welche Funktion in unseren Anwendungen ausgeführt werden soll.

![Funktionsablauf](../../../translated_images/de/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Anschließend können wir das Ergebnis der Funktion entgegennehmen und an das LLM zurücksenden. Das LLM antwortet dann in natürlicher Sprache auf die Anfrage des Nutzers.

## Anwendungsfälle für Funktionsaufrufe

Es gibt viele verschiedene Anwendungsfälle, in denen Funktionsaufrufe deine App verbessern können, zum Beispiel:

- **Externe Tools aufrufen**. Chatbots eignen sich hervorragend dazu, Fragen von Nutzern zu beantworten. Mithilfe von Function Calling können Chatbots Nachrichten von Nutzern verwenden, um bestimmte Aufgaben auszuführen. Ein Student könnte den Chatbot beispielsweise bitten: „Sende eine E-Mail an meine Lehrkraft und sage, dass ich weitere Unterstützung in diesem Fach brauche.“ Dadurch kann ein Funktionsaufruf für `send_email(to: string, body: string)` erfolgen.

- **API- oder Datenbankabfragen erstellen**. Nutzer können mithilfe natürlicher Sprache Informationen finden, die in eine formatierte Abfrage oder API-Anfrage umgewandelt wird. Ein Beispiel dafür wäre eine Lehrkraft, die fragt: „Welche Studierenden haben die letzte Aufgabe abgeschlossen?“. Dadurch könnte eine Funktion mit dem Namen `get_completed(student_name: string, assignment: int, current_status: string)` aufgerufen werden.

- **Strukturierte Daten erstellen**. Nutzer können einen Textblock oder eine CSV-Datei verwenden und mit dem LLM wichtige Informationen daraus extrahieren. Ein Student könnte beispielsweise einen Wikipedia-Artikel über Friedensabkommen in KI-Lernkarten umwandeln. Dazu kann eine Funktion namens `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)` verwendet werden.

## Deinen ersten Funktionsaufruf erstellen

Der Vorgang zum Erstellen eines Funktionsaufrufs umfasst drei Hauptschritte:

1. **Aufrufen** der Responses API mit einer Liste deiner Funktionen (Tools) und einer Nutzernachricht.
2. **Lesen** der Modellantwort, um eine Aktion auszuführen, also eine Funktion oder einen API-Aufruf.
3. **Ausführen** eines weiteren Aufrufs an die Responses API mit der Antwort deiner Funktion, um diese Informationen zum Erstellen einer Antwort für den Nutzer zu verwenden.

![LLM-Ablauf](../../../translated_images/de/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Schritt 1 – Nachrichten erstellen

Der erste Schritt besteht darin, eine Nutzernachricht zu erstellen. Dafür kannst du dynamisch den Wert einer Texteingabe übernehmen oder hier einen Wert festlegen. Wenn du zum ersten Mal mit der Responses API arbeitest, müssen wir `role` und `content` der Nachricht definieren.

Für `role` kommen `system` (zum Erstellen von Regeln), `assistant` (das Modell) oder `user` (der Endnutzer) infrage. Für Function Calling legen wir den Wert `user` und eine Beispielfrage fest.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Durch die Zuweisung unterschiedlicher Rollen wird dem LLM klar, ob das System oder der Nutzer etwas sagt. So lässt sich ein Gesprächsverlauf erstellen, auf dem das LLM aufbauen kann.

### Schritt 2 – Funktionen erstellen

Als Nächstes definieren wir eine Funktion und deren Parameter. Hier verwenden wir nur eine Funktion namens `search_courses`, aber du kannst auch mehrere Funktionen erstellen.

> **Wichtig** : Funktionen sind in der Systemnachricht an das LLM enthalten und werden auf die Anzahl der verfügbaren Tokens angerechnet.

Unten erstellen wir die Funktionen als Array von Elementen. Jedes Element ist ein Tool im flachen Format der Responses API mit den Eigenschaften `type`, `name`, `description` und `parameters`:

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

Im Folgenden beschreiben wir die einzelnen Funktionsinstanzen genauer:

- `name` – Der Name der Funktion, die aufgerufen werden soll.
- `description` – Eine Beschreibung der Funktionsweise. Hier ist es wichtig, spezifisch und klar zu sein.
- `parameters` – Eine Liste mit Werten und Format, die das Modell in seiner Antwort ausgeben soll. Das Parameter-Array besteht aus Elementen mit den folgenden Eigenschaften:
  1.  `type` – Der Datentyp, in dem die Eigenschaften gespeichert werden.
  1.  `properties` – Eine Liste der spezifischen Werte, die das Modell für seine Antwort verwenden soll.
      1. `name` – Der Schlüssel ist der Name der Eigenschaft, die das Modell in seiner formatierten Antwort verwendet, zum Beispiel `product`.
      1. `type` – Der Datentyp dieser Eigenschaft, zum Beispiel `string`.
      1. `description` – Beschreibung der jeweiligen Eigenschaft.

Außerdem gibt es die optionale Eigenschaft `required` – die erforderliche Eigenschaft, damit der Funktionsaufruf abgeschlossen werden kann.

### Schritt 3 – Funktionsaufruf ausführen

Nachdem wir eine Funktion definiert haben, müssen wir sie in den Aufruf der Responses API aufnehmen. Dazu fügen wir `tools` zur Anfrage hinzu. In diesem Fall `tools=functions`.

Außerdem kannst du `tool_choice` auf `auto` setzen. Das bedeutet, dass wir das LLM anhand der Nutzernachricht entscheiden lassen, welche Funktion aufgerufen werden soll, anstatt sie selbst festzulegen.

Unten findest du Code, mit dem wir `client.responses.create` aufrufen. Beachte, dass wir `tools=functions` und `tool_choice="auto"` festlegen und dem LLM so die Wahl lassen, wann es die bereitgestellten Funktionen aufruft:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Die zurückgegebene Antwort enthält nun ein Element `function_call` in `response.output`, das wie folgt aussieht:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Hier sehen wir, dass die Funktion `search_courses` aufgerufen wurde und mit welchen Argumenten, die in der Eigenschaft `arguments` der JSON-Antwort aufgeführt sind.

Das LLM konnte die Daten ermitteln, die zu den Argumenten der Funktion passen, indem es sie aus dem Wert extrahierte, der beim Aufruf der Responses API für den Parameter `input` angegeben wurde. Zur Erinnerung folgt hier der Wert von `messages`:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Wie du siehst, wurden `student`, `Azure` und `beginner` aus `messages` extrahiert und als Eingabe für die Funktion festgelegt. Funktionen auf diese Weise zu verwenden, ist eine gute Möglichkeit, Informationen aus einem Prompt zu extrahieren und dem LLM zugleich eine Struktur sowie wiederverwendbare Funktionalität bereitzustellen.

Als Nächstes sehen wir uns an, wie wir das in unserer App verwenden können.

## Funktionsaufrufe in eine Anwendung integrieren

Nachdem wir die formatierte Antwort des LLM getestet haben, können wir sie nun in eine Anwendung integrieren.

### Den Ablauf verwalten

Gehen wir zur Integration in unsere Anwendung wie folgt vor:

1. Zunächst rufen wir die OpenAI-Dienste auf und extrahieren die Funktionsaufrufelemente aus der Antwort `output`.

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

   Beachte, dass wir jetzt eine echte Python-Funktion erstellen, die den in der Variablen `functions` eingeführten Funktionsnamen entspricht. Außerdem führen wir echte externe API-Aufrufe aus, um die benötigten Daten abzurufen. In diesem Fall greifen wir auf die Microsoft Learn API zu, um nach Lernmodulen zu suchen.

Wir haben also die Variablen `functions` und eine entsprechende Python-Funktion erstellt. Wie teilen wir dem LLM mit, wie diese beiden zusammengehören, damit unsere Python-Funktion aufgerufen wird?

1. Um festzustellen, ob wir eine Python-Funktion aufrufen müssen, überprüfen wir die LLM-Antwort und sehen nach, ob sie ein Element `function_call` enthält. Falls ja, rufen wir die angegebene Funktion auf. So kannst du die erwähnte Prüfung durchführen:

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

   Unten findest du die Ausgabe, die beim Ausführen unseres Codes entsteht:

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

1. Nun senden wir die aktualisierte Nachricht `messages` an das LLM, damit wir eine Antwort in natürlicher Sprache anstelle einer im JSON-Format der API formatierten Antwort erhalten.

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

Um dein Lernen zu Azure OpenAI Function Calling fortzusetzen, kannst du Folgendes erstellen:

- Weitere Funktionsparameter, die Lernenden dabei helfen können, mehr Kurse zu finden.
- Erstelle einen weiteren Funktionsaufruf, der weitere Informationen über die lernende Person abfragt, etwa ihre Muttersprache
- Erstelle eine Fehlerbehandlung für den Fall, dass der Funktionsaufruf und/oder der API-Aufruf keine geeigneten Kurse zurückgibt

Hinweis: Folge der Seite [Learn-API-Referenzdokumentation](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst), um zu sehen, welche Daten verfügbar sind und wo sie zu finden sind.

## Gute Arbeit! Setze deine Lernreise fort

Nachdem du diese Lektion abgeschlossen hast, sieh dir unsere [Sammlung zum Lernen generativer KI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) an, um dein Wissen über generative KI weiter auszubauen!

Weiter geht es mit Lektion 12. Dort sehen wir uns an, wie du [die UX für KI-Anwendungen gestaltest](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->