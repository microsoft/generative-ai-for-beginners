# Integracja z wywoływaniem funkcji

[![Integracja z wywoływaniem funkcji](../../../translated_images/pl/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

W poprzednich lekcjach dowiedziałeś się już całkiem sporo. Możemy jednak pójść o krok dalej. Możemy na przykład zadbać o bardziej spójny format odpowiedzi, aby łatwiej było z niej korzystać w dalszej części procesu. Możemy też chcieć dodawać dane z innych źródeł, aby jeszcze bardziej wzbogacić naszą aplikację.

W tym rozdziale zajmiemy się wyżej wymienionymi problemami.

## Wprowadzenie

Ta lekcja obejmuje:

- Wyjaśnienie, czym jest wywoływanie funkcji i jakie ma zastosowania.
- Tworzenie wywołania funkcji za pomocą Azure OpenAI.
- Sposób integrowania wywołania funkcji z aplikacją.

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Wyjaśnić cel korzystania z wywoływania funkcji.
- Skonfigurować wywołanie funkcji za pomocą usługi Azure OpenAI.
- Projektować skuteczne wywołania funkcji odpowiednie do zastosowań Twojej aplikacji.

## Scenariusz: Ulepszanie naszego chatbota za pomocą funkcji

W tej lekcji chcemy stworzyć funkcję dla naszego edukacyjnego startupu, która pozwoli użytkownikom korzystać z chatbota w celu znajdowania kursów technicznych. Będziemy polecać kursy odpowiednie do poziomu umiejętności użytkowników, ich obecnej roli i interesującej ich technologii.

Aby zrealizować ten scenariusz, połączymy:

- `Azure OpenAI`, aby zapewnić użytkownikowi możliwość czatowania.
- `Microsoft Learn Catalog API`, aby ułatwić użytkownikom znajdowanie kursów na podstawie ich zapytań.
- `Function Calling`, aby przekazać zapytanie użytkownika do funkcji i wysłać żądanie API.

Na początek przyjrzyjmy się, dlaczego warto korzystać z wywoływania funkcji:

## Dlaczego warto korzystać z wywoływania funkcji

Przed wprowadzeniem wywoływania funkcji odpowiedzi LLM były nieustrukturyzowane i niespójne. Deweloperzy musieli pisać złożony kod walidujący, aby mieć pewność, że potrafią obsłużyć każdą odmianę odpowiedzi. Użytkownicy nie mogli uzyskać odpowiedzi na pytania takie jak „Jaka jest obecnie pogoda w Sztokholmie?”. Wynikało to z tego, że modele były ograniczone do danych dostępnych w czasie ich trenowania.

Wywoływanie funkcji to funkcja usługi Azure OpenAI, która pozwala przezwyciężyć następujące ograniczenia:

- **Spójny format odpowiedzi**. Lepsza kontrola nad formatem odpowiedzi ułatwia jej dalszą integrację z innymi systemami.
- **Dane zewnętrzne**. Możliwość korzystania w kontekście czatu z danych pochodzących z innych źródeł aplikacji.

## Przedstawienie problemu na przykładzie scenariusza

> Jeśli chcesz uruchomić poniższy scenariusz, zalecamy skorzystanie z [dołączonego notesu](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst). Możesz też po prostu czytać dalej — pokażemy problem, który można rozwiązać za pomocą funkcji.

Przyjrzyjmy się przykładowi ilustrującemu problem z formatem odpowiedzi:

Załóżmy, że chcemy utworzyć bazę danych o studentach, aby móc polecać im odpowiednie kursy. Poniżej znajdują się dwa opisy studentów, które zawierają bardzo podobne dane.

1. Utwórz połączenie z naszym zasobem Azure OpenAI:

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

   Poniżej znajduje się kod Python służący do konfigurowania połączenia z Azure OpenAI. Ponieważ korzystamy z punktu końcowego v1, musimy ustawić tylko `api_key` i `base_url` (wartość `api_version` nie jest wymagana).

1. Utwórz dwa opisy studentów za pomocą zmiennych `student_1_description` i `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Chcemy wysłać powyższe opisy studentów do LLM, aby przeanalizować dane. Później możemy wykorzystać te dane w naszej aplikacji, wysłać je do API lub zapisać w bazie danych.

1. Utwórzmy dwa identyczne prompt y, w których poinstruujemy LLM, jakie informacje nas interesują:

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

   Powyższe prompty instruują LLM, aby wyodrębnił informacje i zwrócił odpowiedź w formacie JSON.

1. Po skonfigurowaniu promptów i połączenia z Azure OpenAI wyślemy je do LLM za pomocą `client.responses.create`. Przechowujemy prompt w zmiennej `input` i przypisujemy mu rolę `user`. Ma to naśladować wiadomość wpisywaną przez użytkownika w chatbocie.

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

Teraz możemy wysłać oba żądania do LLM i sprawdzić otrzymane odpowiedzi, wyszukując je w ten sposób: `openai_response1.output_text`.

1. Na koniec możemy przekonwertować odpowiedź na format JSON, wywołując `json.loads`:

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

   Mimo że prompty są takie same, a opisy podobne, zauważamy, że wartości właściwości `Grades` są sformatowane inaczej. Czasami możemy na przykład otrzymać format `3.7` lub `3.7 GPA`.

   Dzieje się tak, ponieważ LLM przyjmuje nieustrukturyzowane dane w postaci tekstu promptu i również zwraca nieustrukturyzowane dane. Potrzebujemy ustrukturyzowanego formatu, aby wiedzieć, czego się spodziewać podczas przechowywania tych danych lub korzystania z nich.

Jak więc rozwiązać problem formatowania? Korzystając z wywoływania funkcji, możemy mieć pewność, że otrzymamy uporządkowane dane. Podczas wywoływania funkcji LLM nie wywołuje ani nie uruchamia żadnych funkcji. Zamiast tego tworzymy strukturę, której LLM ma przestrzegać, generując odpowiedzi. Następnie korzystamy z tych ustrukturyzowanych odpowiedzi, aby określić, którą funkcję uruchomić w naszej aplikacji.

![przepływ funkcji](../../../translated_images/pl/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Możemy następnie pobrać wynik zwrócony przez funkcję i odesłać go do LLM. LLM odpowie wtedy w języku naturalnym na zapytanie użytkownika.

## Zastosowania wywołań funkcji

Istnieje wiele zastosowań, w których wywołania funkcji mogą ulepszyć aplikację, na przykład:

- **Wywoływanie narzędzi zewnętrznych**. Chatboty świetnie odpowiadają na pytania użytkowników. Dzięki wywoływaniu funkcji mogą też wykorzystywać wiadomości użytkowników do wykonywania określonych zadań. Na przykład student może poprosić chatbota: „Wyślij do mojego instruktora e-mail z informacją, że potrzebuję dodatkowej pomocy w tym temacie”. Może to spowodować wywołanie funkcji `send_email(to: string, body: string)`

- **Tworzenie zapytań do API lub bazy danych**. Użytkownicy mogą wyszukiwać informacje w języku naturalnym, które zostaną przekształcone w sformatowane zapytanie lub żądanie API. Przykładem może być nauczyciel pytający: „Którzy studenci ukończyli ostatnie zadanie?”, co może spowodować wywołanie funkcji o nazwie `get_completed(student_name: string, assignment: int, current_status: string)`

- **Tworzenie ustrukturyzowanych danych**. Użytkownicy mogą przekazać blok tekstu lub plik CSV i użyć LLM do wyodrębnienia z niego ważnych informacji. Na przykład student może przekształcić artykuł z Wikipedii o porozumieniach pokojowych w fiszki tworzone przez AI. Można to zrobić za pomocą funkcji o nazwie `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Tworzenie pierwszego wywołania funkcji

Proces tworzenia wywołania funkcji obejmuje 3 główne kroki:

1. **Wywołanie** interfejsu API Responses z listą funkcji (narzędzi) oraz wiadomością użytkownika.
2. **Odczytanie** odpowiedzi modelu, aby wykonać działanie, np. uruchomić funkcję lub wywołać API.
3. **Wykonanie** kolejnego wywołania interfejsu API Responses z odpowiedzią funkcji, aby wykorzystać te informacje do utworzenia odpowiedzi dla użytkownika.

![przepływ LLM](../../../translated_images/pl/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Krok 1 — tworzenie wiadomości

Pierwszym krokiem jest utworzenie wiadomości użytkownika. Można ją przypisać dynamicznie, pobierając wartość z pola tekstowego, lub ustawić ją tutaj. Jeśli po raz pierwszy pracujesz z interfejsem API Responses, musimy określić `role` i `content` wiadomości.

`role` może mieć wartość `system` (tworzenie reguł), `assistant` (model) lub `user` (użytkownik końcowy). W przypadku wywoływania funkcji ustawimy tę wartość na `user` i dodamy przykładowe pytanie.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Przypisanie różnych ról pozwala jasno określić, czy daną treść przekazuje system, czy użytkownik. Pomaga to budować historię konwersacji, na której LLM może się opierać.

### Krok 2 — tworzenie funkcji

Następnie zdefiniujemy funkcję i jej parametry. W tym przykładzie użyjemy tylko jednej funkcji o nazwie `search_courses`, ale możesz utworzyć wiele funkcji.

> **Ważne** : Funkcje są dołączane do wiadomości systemowej wysyłanej do LLM i wliczają się do dostępnej liczby tokenów.

Poniżej tworzymy funkcje jako tablicę elementów. Każdy element jest narzędziem w płaskim formacie interfejsu API Responses, zawierającym właściwości `type`, `name`, `description` i `parameters`:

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

Poniżej opiszemy dokładniej każdą instancję funkcji:

- `name` — nazwa funkcji, którą chcemy wywołać.
- `description` — opis działania funkcji. Ważne jest, aby był konkretny i jasny.
- `parameters` — lista wartości i formatów, które model ma zwrócić w odpowiedzi. Tablica parametrów składa się z elementów o następujących właściwościach:
  1.  `type` — typ danych przechowywanych we właściwościach.
  1.  `properties` — lista konkretnych wartości, których model użyje w odpowiedzi.
      1. `name` — klucz to nazwa właściwości, której model użyje w sformatowanej odpowiedzi, na przykład `product`.
      1. `type` — typ danych tej właściwości, na przykład `string`.
      1. `description` — opis konkretnej właściwości.

Dostępna jest również opcjonalna właściwość `required` — określa ona właściwości wymagane do ukończenia wywołania funkcji.

### Krok 3 — wywoływanie funkcji

Po zdefiniowaniu funkcji musimy uwzględnić ją w wywołaniu interfejsu API Responses. Robimy to, dodając do żądania `tools`. W tym przypadku jest to `tools=functions`.

Możemy też ustawić `tool_choice` na `auto`. Oznacza to, że pozwolimy LLM zdecydować, którą funkcję wywołać na podstawie wiadomości użytkownika, zamiast przypisywać ją samodzielnie.

Poniżej znajduje się przykładowy kod wywołujący `client.responses.create`. Zwróć uwagę, że ustawiamy `tools=functions` i `tool_choice="auto"`, dzięki czemu LLM może zdecydować, kiedy wywołać udostępnione mu funkcje:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Otrzymana odpowiedź zawiera teraz element `function_call` w `response.output`, który wygląda następująco:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Widać tutaj, że wywołano funkcję `search_courses` wraz z argumentami wymienionymi we właściwości `arguments` odpowiedzi JSON.

LLM odnalazł dane pasujące do argumentów funkcji, wyodrębniając je z wartości przekazanej do parametru `input` w wywołaniu interfejsu API Responses. Poniżej przypomnienie wartości `messages`:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Jak widać, wartości `student`, `Azure` i `beginner` zostały wyodrębnione z `messages` i przekazane funkcji jako dane wejściowe. Korzystanie z funkcji w ten sposób to świetna metoda wyodrębniania informacji z promptu, a także zapewniania LLM struktury i możliwości ponownego użycia funkcjonalności.

Następnie sprawdzimy, jak możemy wykorzystać to w naszej aplikacji.

## Integrowanie wywołań funkcji z aplikacją

Po przetestowaniu sformatowanej odpowiedzi z LLM możemy zintegrować ją z aplikacją.

### Zarządzanie przepływem

Aby zintegrować to z naszą aplikacją, wykonajmy następujące kroki:

1. Najpierw wywołajmy usługi OpenAI i wyodrębnijmy elementy wywołania funkcji z odpowiedzi `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Teraz zdefiniujemy funkcję, która wywoła interfejs API Microsoft Learn, aby pobrać listę kursów:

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

   Zwróć uwagę, że teraz tworzymy rzeczywistą funkcję Python odpowiadającą nazwom funkcji wprowadzonym w zmiennej `functions`. Wykonujemy również rzeczywiste wywołania zewnętrznego API, aby pobrać potrzebne nam dane. W tym przypadku korzystamy z interfejsu API Microsoft Learn, aby wyszukać moduły szkoleniowe.

W porządku, utworzyliśmy zmienne `functions` i odpowiadającą im funkcję Python. Jak poinformować LLM, że te dwa elementy są ze sobą powiązane, tak aby wywołał naszą funkcję Python?

1. Aby sprawdzić, czy trzeba wywołać funkcję Python, musimy przejrzeć odpowiedź LLM i ustalić, czy zawiera element `function_call`. Jeśli tak, wywołujemy wskazaną funkcję. Poniżej pokazano, jak wykonać opisaną kontrolę:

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

   Te trzy wiersze pozwalają wyodrębnić nazwę funkcji i argumenty oraz ją wywołać:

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

1. Teraz wyślemy zaktualizowaną wiadomość `messages` do LLM, aby otrzymać odpowiedź w języku naturalnym zamiast odpowiedzi w formacie JSON z API.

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

Aby kontynuować naukę wywoływania funkcji w Azure OpenAI, możesz:

- Dodać więcej parametrów funkcji, które mogą pomóc uczestnikom znaleźć więcej kursów.
- Utworzyć kolejne wywołanie funkcji, które pobierze więcej informacji o uczestniku, takich jak jego język ojczysty
- Dodać obsługę błędów na wypadek, gdy wywołanie funkcji lub API nie zwróci odpowiednich kursów

Wskazówka: Zapoznaj się ze stroną [dokumentacji referencyjnej Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst), aby sprawdzić, jakie dane są dostępne i gdzie można je znaleźć.

## Świetna robota! Kontynuuj swoją podróż

Po ukończeniu tej lekcji zapoznaj się z naszą [kolekcją materiałów do nauki generatywnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), aby dalej poszerzać swoją wiedzę na temat generatywnej AI!

Przejdź do lekcji 12, w której przyjrzymy się temu, jak [projektować UX dla aplikacji AI](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->