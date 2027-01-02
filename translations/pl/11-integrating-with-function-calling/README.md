# Integracja z wywoływaniem funkcji

[![Integracja z wywoływaniem funkcji](../../../translated_images/pl/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

W poprzednich lekcjach zdobyliśmy już sporo wiedzy. Możemy jednak jeszcze ulepszyć nasze rozwiązanie. Możemy na przykład zadbać o bardziej spójny format odpowiedzi, aby łatwiej było ją przetwarzać w dalszej części aplikacji. Możemy też chcieć dodawać dane z innych źródeł, aby wzbogacić naszą aplikację.

Ten rozdział poświęcony jest rozwiązaniu wspomnianych problemów.

## Wprowadzenie

W tej lekcji omówimy:

- Wyjaśnienie, czym jest wywoływanie funkcji i jakie ma zastosowania.
- Tworzenie wywołania funkcji za pomocą Azure OpenAI.
- Integrację wywołania funkcji z aplikacją.

## Cele nauki

Po zakończeniu tej lekcji będziesz umieć:

- Wyjaśnić cel stosowania wywoływania funkcji.
- Skonfigurować wywołanie funkcji za pomocą usługi Azure OpenAI.
- Projektować skuteczne wywołania funkcji z myślą o zastosowaniach w swojej aplikacji.

## Scenariusz: ulepszanie naszego chatbota za pomocą funkcji

W tej lekcji chcemy stworzyć funkcję dla naszego startupu edukacyjnego, która umożliwi użytkownikom wyszukiwanie kursów technicznych za pomocą chatbota. Będziemy polecać kursy odpowiednie do poziomu umiejętności użytkowników, ich obecnego stanowiska oraz interesujących ich technologii.

Aby zrealizować ten scenariusz, połączymy:

- `Azure OpenAI` aby zapewnić użytkownikowi możliwość rozmowy.
- `Microsoft Learn Catalog API` aby pomóc użytkownikom znaleźć kursy na podstawie ich zapytań.
- `Function Calling` aby przekazać zapytanie użytkownika do funkcji, która wykona żądanie API.

Na początek przyjrzyjmy się, dlaczego w ogóle warto korzystać z wywoływania funkcji:

## Dlaczego warto używać wywoływania funkcji

Przed wprowadzeniem wywoływania funkcji odpowiedzi modelu LLM były nieustrukturyzowane i niespójne. Programiści musieli pisać złożony kod walidujący, aby mieć pewność, że obsłużą każdą odmianę odpowiedzi. Użytkownicy nie mogli uzyskać odpowiedzi na pytania takie jak „Jaka jest teraz pogoda w Sztokholmie?”. Wynikało to z tego, że modele były ograniczone do danych dostępnych w czasie ich trenowania.

Wywoływanie funkcji to funkcja usługi Azure OpenAI, która pozwala przezwyciężyć następujące ograniczenia:

- **Spójny format odpowiedzi**. Jeśli możemy lepiej kontrolować format odpowiedzi, łatwiej zintegrujemy ją z innymi systemami w dalszej części procesu.
- **Dane zewnętrzne**. Możliwość wykorzystywania w kontekście czatu danych z innych źródeł aplikacji.

## Przedstawienie problemu na przykładzie scenariusza

> Zalecamy skorzystanie z [dołączonego notesu](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) jeśli chcesz uruchomić poniższy scenariusz. Możesz też po prostu czytać dalej. Pokażemy problem, który można rozwiązać za pomocą funkcji.

Przyjrzyjmy się przykładowi ilustrującemu problem z formatem odpowiedzi:

Załóżmy, że chcemy utworzyć bazę danych o uczniach, aby móc polecać im odpowiednie kursy. Poniżej znajdują się dwa opisy uczniów zawierające bardzo podobne dane.

1. Utwórz połączenie z zasobem Azure OpenAI:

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

   Poniżej znajduje się kod w języku Python służący do skonfigurowania połączenia z Azure OpenAI. Ponieważ korzystamy z punktu końcowego v1, wystarczy ustawić `api_key` oraz `base_url` (nie `api_version` jest wymagane).

1. Tworzenie dwóch opisów uczniów za pomocą zmiennych `student_1_description` i `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Chcemy wysłać powyższe opisy uczniów do modelu LLM, aby przeanalizował zawarte w nich dane. Możemy później wykorzystać te dane w naszej aplikacji, wysłać je do interfejsu API lub zapisać w bazie danych.

1. Utwórzmy dwa identyczne prompti, w których poinstruujemy model LLM, jakie informacje nas interesują:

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

   Powyższe prompty instruują model LLM, aby wyodrębnił informacje i zwrócił odpowiedź w formacie JSON.

1. Po skonfigurowaniu promptów i połączenia z Azure OpenAI wyślemy teraz prompty do modelu LLM za pomocą `client.responses.create`Przechowujemy prompt w zmiennej `input` i przypisujemy rolę do `user`. Dzięki temu naśladujemy wiadomość użytkownika wysłaną do chatbota.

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

Teraz możemy wysłać oba żądania do modelu LLM i sprawdzić otrzymaną odpowiedź, wyszukując ją w następujący sposób `openai_response1.output_text`.

1. Na koniec możemy przekonwertować odpowiedź do formatu JSON, wywołując `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Odpowiedź 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Odpowiedź 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Mimo że prompty są takie same, a opisy podobne, widzimy, że wartości właściwości `Grades` są formatowane w różny sposób, ponieważ czasami możemy otrzymać format `3.7` lub `3.7 GPA` na przykład.

   Wynika to z tego, że model LLM otrzymuje nieustrukturyzowane dane w postaci tekstu promptu i również zwraca nieustrukturyzowane dane. Potrzebujemy ustrukturyzowanego formatu, aby wiedzieć, czego się spodziewać podczas zapisywania lub wykorzystywania tych danych

Jak zatem rozwiązać problem formatowania? Dzięki wywoływaniu funkcji możemy mieć pewność, że otrzymamy ustrukturyzowane dane. Podczas wywoływania funkcji model LLM nie wywołuje ani nie uruchamia żadnych funkcji. Zamiast tego tworzymy strukturę, której model LLM ma przestrzegać w swoich odpowiedziach. Następnie wykorzystujemy te ustrukturyzowane odpowiedzi, aby określić, którą funkcję uruchomić w naszej aplikacji.

![przepływ wywoływania funkcji](../../../translated_images/pl/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Następnie możemy pobrać wynik działania funkcji i odesłać go do modelu LLM. Model LLM odpowie wtedy w języku naturalnym, odpowiadając na zapytanie użytkownika.

## Zastosowania wywołań funkcji

Wywołania funkcji mogą usprawnić aplikację w wielu różnych sytuacjach, na przykład:

- **Wywoływanie narzędzi zewnętrznych**. Chatboty świetnie nadają się do odpowiadania na pytania użytkowników. Dzięki wywoływaniu funkcji mogą wykorzystywać wiadomości użytkowników do wykonywania określonych zadań. Na przykład uczeń może poprosić chatbota: „Wyślij e-mail do mojego instruktora z informacją, że potrzebuję dodatkowej pomocy z tego przedmiotu”. Może to wywołać funkcję `send_email(to: string, body: string)`

- **Tworzenie zapytań do API lub bazy danych**. Użytkownicy mogą wyszukiwać informacje w języku naturalnym, który zostanie przekształcony w sformatowane zapytanie lub żądanie API. Przykładem może być nauczyciel pytający: „Którzy uczniowie ukończyli ostatnie zadanie?”, co może wywołać funkcję o nazwie `get_completed(student_name: string, assignment: int, current_status: string)`

- **Tworzenie ustrukturyzowanych danych**. Użytkownicy mogą przekazać blok tekstu lub plik CSV i użyć modelu LLM do wyodrębnienia z niego ważnych informacji. Na przykład uczeń może przekształcić artykuł z Wikipedii o porozumieniach pokojowych w fiszki tworzone przez AI. Można to zrobić, używając funkcji o nazwie `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Tworzenie pierwszego wywołania funkcji

Proces tworzenia wywołania funkcji obejmuje 3 główne kroki:

1. **Wywołanie** interfejsu Responses API z listą funkcji (narzędzi) i wiadomością użytkownika.
2. **Odczytanie** odpowiedzi modelu w celu wykonania działania, np. uruchomienia funkcji lub wywołania API.
3. **Wykonanie** kolejnego wywołania interfejsu Responses API z odpowiedzią funkcji, aby wykorzystać te informacje do przygotowania odpowiedzi dla użytkownika.

![Przepływ LLM](../../../translated_images/pl/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Krok 1 — tworzenie wiadomości

Pierwszym krokiem jest utworzenie wiadomości użytkownika. Można przypisać jej wartość dynamicznie, pobierając ją z pola tekstowego, albo ustawić ją tutaj. Jeśli korzystasz z interfejsu Responses API po raz pierwszy, musimy określić `role` oraz `content` wiadomości.

Wartość `role` może wynosić `system` (tworzący reguły), `assistant` (dla modelu) lub `user` (użytkownik końcowy). W przypadku wywoływania funkcji ustawimy ją na `user` i przykładowe pytanie.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Przypisanie różnych ról wyraźnie wskazuje modelowi LLM, czy wypowiada się system, czy użytkownik, co pomaga budować historię konwersacji, na której model LLM może się opierać.

### Krok 2 — tworzenie funkcji

Następnie zdefiniujemy funkcję i jej parametry. W tym przykładzie użyjemy jednej funkcji o nazwie `search_courses` , ale możesz utworzyć ich więcej.

> **Ważne** : Funkcje są dołączane do wiadomości systemowej wysyłanej do modelu LLM i zajmują część dostępnych tokenów.

Poniżej tworzymy funkcje jako tablicę elementów. Każdy element jest narzędziem w płaskim formacie interfejsu Responses API i ma właściwości `type`, `name`, `description` oraz `parameters`:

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

Poniżej opiszmy dokładniej każdy element funkcji:

- `name` - Nazwa funkcji, którą chcemy wywołać.
- `description` - Opis działania funkcji. Ważne jest, aby był konkretny i jasny.
- `parameters` - Lista wartości i format, które model ma wygenerować w odpowiedzi. Tablica parametrów składa się z elementów mających następujące właściwości:
  1.  `type` - Typ danych przechowywanych we właściwościach.
  1.  `properties` - Lista konkretnych wartości, których model użyje w odpowiedzi
      1. `name` - Klucz jest nazwą właściwości, której model użyje w sformatowanej odpowiedzi, na przykład `product`.
      1. `type` - Typ danych tej właściwości, na przykład `string`.
      1. `description` - Opis konkretnej właściwości.

Istnieje też opcjonalna właściwość `required` — właściwość określająca, czy jej podanie jest wymagane do wykonania wywołania funkcji.

### Krok 3 — wywołanie funkcji

Po zdefiniowaniu funkcji musimy teraz uwzględnić ją w wywołaniu interfejsu Responses API. Robimy to, dodając `tools` do żądania. W tym przypadku `tools=functions`.

Można również ustawić `tool_choice` na wartość `auto`. Oznacza to, że pozwolimy modelowi LLM zdecydować, którą funkcję wywołać na podstawie wiadomości użytkownika, zamiast samodzielnie ją wskazywać.

Poniżej znajduje się kod wywołujący `client.responses.create`. Zwróć uwagę, jak ustawiamy `tools=functions` oraz `tool_choice="auto"` , dając tym samym modelowi LLM możliwość wyboru momentu wywołania udostępnionych mu funkcji:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Otrzymana odpowiedź zawiera teraz element `function_call` w `response.output` o następującej postaci:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Widzimy tutaj, że funkcja `search_courses` została wywołana i z jakimi argumentami, wymienionymi we właściwości `arguments` odpowiedzi JSON.

Model LLM zdołał znaleźć dane pasujące do argumentów funkcji, wyodrębniając je z wartości przekazanej do parametru `input` w wywołaniu interfejsu Responses API. Poniżej przypomnienie wartości `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Jak widać, `student`, `Azure` oraz `beginner` zostały wyodrębnione z `messages` i przekazane jako dane wejściowe funkcji. Takie wykorzystanie funkcji świetnie nadaje się do wyodrębniania informacji z promptu, a także do zapewniania modelowi LLM struktury i możliwości ponownego użycia funkcjonalności.

Następnie zobaczymy, jak wykorzystać to w naszej aplikacji.

## Integracja wywołań funkcji z aplikacją

Po przetestowaniu sformatowanej odpowiedzi modelu LLM możemy zintegrować ją z aplikacją.

### Zarządzanie przepływem

Aby zintegrować to z aplikacją, wykonajmy następujące kroki:

1. Najpierw wywołajmy usługi OpenAI i wyodrębnijmy elementy wywołań funkcji z odpowiedzi `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Teraz zdefiniujemy funkcję, która wywoła interfejs API Microsoft Learn w celu pobrania listy kursów:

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

   Zwróć uwagę, że tworzymy teraz rzeczywistą funkcję w języku Python, odpowiadającą nazwom funkcji wprowadzonym w zmiennej `functions` . Wykonujemy też rzeczywiste zewnętrzne wywołania API, aby pobrać potrzebne dane. W tym przypadku korzystamy z interfejsu API Microsoft Learn do wyszukiwania modułów szkoleniowych.

Dobrze, utworzyliśmy `functions` zmienne i odpowiadającą im funkcję w języku Python. Jak poinformować model LLM, aby powiązał je ze sobą i wywołał naszą funkcję w języku Python?

1. Aby sprawdzić, czy trzeba wywołać funkcję w języku Python, musimy przeanalizować odpowiedź modelu LLM i sprawdzić, czy zawiera element `function_call` , a następnie wywołać wskazaną funkcję. Poniżej pokazano, jak wykonać taką kontrolę:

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

   Te trzy wiersze pozwalają wyodrębnić nazwę funkcji i argumenty, a następnie ją wywołać:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Poniżej znajduje się wynik uruchomienia naszego kodu:

   **Wynik**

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

1. Teraz wyślemy zaktualizowaną wiadomość `messages` do modelu LLM, aby otrzymać odpowiedź w języku naturalnym zamiast odpowiedzi w formacie JSON z API.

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

   **Wynik**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Zadanie

Aby kontynuować naukę o Azure OpenAI Function Calling, możesz zbudować:

- Więcej parametrów funkcji, które mogą pomóc uczącym się znaleźć więcej kursów.
- Utwórz kolejne wywołanie funkcji, które pobiera więcej informacji od uczącego się, takich jak jego język ojczysty
- Utwórz obsługę błędów, gdy wywołanie funkcji i/lub wywołanie API nie zwróci żadnych odpowiednich kursów

Wskazówka: zapoznaj się ze stroną [dokumentacji referencyjnej Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) aby sprawdzić, jak i gdzie dostępne są te dane.

## Świetna robota! Kontynuuj podróż

Po ukończeniu tej lekcji zapoznaj się z naszą [kolekcją materiałów do nauki generatywnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) aby dalej poszerzać swoją wiedzę na temat generatywnej AI!

Przejdź do lekcji 12, w której przyjrzymy się temu, jak [projektować UX dla aplikacji AI](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->