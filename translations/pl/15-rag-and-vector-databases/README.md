# Generowanie wspomagane wyszukiwaniem (RAG) i bazy danych wektorowych

[![Generowanie wspomagane wyszukiwaniem (RAG) i bazy danych wektorowych](../../../translated_images/pl/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

W lekcji o aplikacjach wyszukujących krótko omówiliśmy, jak integrować własne dane z dużymi modelami językowymi (LLM). W tej lekcji dokładniej przyjrzymy się koncepcjom ugruntowywania aplikacji LLM na własnych danych, mechanizmom tego procesu oraz metodom przechowywania danych, w tym zarówno osadzeń, jak i tekstu.

> **Wkrótce pojawi się film**

## Wprowadzenie

W tej lekcji omówimy:

- Wprowadzenie do RAG: czym jest i dlaczego wykorzystuje się go w sztucznej inteligencji (sztucznej inteligencji).

- Poznamy bazy danych wektorowych i utworzymy taką bazę na potrzeby naszej aplikacji.

- Praktyczny przykład integracji RAG z aplikacją.

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Wyjaśnić znaczenie RAG w wyszukiwaniu i przetwarzaniu danych.

- Skonfigurować aplikację RAG i ugruntować model LLM na własnych danych

- Skutecznie integrować RAG i bazy danych wektorowych z aplikacjami LLM.

## Nasz scenariusz: wzbogacanie modeli LLM o własne dane

W tej lekcji chcemy dodać własne notatki do edukacyjnego startupu, aby chatbot mógł udzielać więcej informacji na różne tematy. Dzięki tym notatkom uczniowie będą mogli skuteczniej się uczyć i lepiej rozumieć poszczególne zagadnienia, co ułatwi im powtórki przed egzaminami. Aby zrealizować ten scenariusz, wykorzystamy:

- `Azure OpenAI:` model LLM, którego użyjemy do stworzenia chatbota

- `AI for beginners' lesson on Neural Networks`: będą to dane, na których ugruntujemy nasz model LLM

- `Azure AI Search` oraz `Azure Cosmos DB:` bazę danych wektorowych do przechowywania danych i tworzenia indeksu wyszukiwania

Użytkownicy będą mogli tworzyć na podstawie swoich notatek quizy sprawdzające wiedzę i fiszki do powtórek, a także streszczać notatki w zwięzłe omówienia. Na początek przyjrzyjmy się, czym jest RAG i jak działa:

## Generowanie wspomagane wyszukiwaniem (RAG)

Chatbot oparty na modelu LLM przetwarza polecenia użytkowników, aby generować odpowiedzi. Został zaprojektowany tak, by prowadzić interaktywną rozmowę z użytkownikami na wiele różnych tematów. Jego odpowiedzi są jednak ograniczone do dostarczonego kontekstu i danych użytych do wstępnego trenowania. Na przykład graniczną datą wiedzy modelu GPT-4 jest wrzesień 2021 r., co oznacza, że nie zna on wydarzeń, które miały miejsce później. Ponadto dane używane do trenowania modeli LLM nie obejmują informacji poufnych, takich jak osobiste notatki czy instrukcja obsługi produktu danej firmy.

### Jak działają (generowanie wspomagane wyszukiwaniem) (RAG)

![Ilustracja przedstawiająca działanie RAG](../../../translated_images/pl/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Załóżmy, że chcesz wdrożyć chatbota, który tworzy quizy na podstawie Twoich notatek. Potrzebne będzie połączenie z bazą wiedzy. W tym miejscu z pomocą przychodzi RAG. Działa on następująco:

- **Baza wiedzy:** Przed wyszukiwaniem dokumenty należy wczytać i wstępnie przetworzyć. Zazwyczaj polega to na podzieleniu dużych dokumentów na mniejsze fragmenty, przekształceniu ich w osadzenia tekstowe i zapisaniu w bazie danych.

- **Zapytanie użytkownika:** użytkownik zadaje pytanie

- **Wyszukiwanie:** Gdy użytkownik zadaje pytanie, model osadzający wyszukuje odpowiednie informacje w naszej bazie wiedzy, aby dostarczyć więcej kontekstu, który zostanie uwzględniony w poleceniu.

- **Generowanie wzbogacone:** model LLM ulepsza odpowiedź na podstawie pobranych danych. Dzięki temu wygenerowana odpowiedź opiera się nie tylko na danych z treningu wstępnego, ale także na istotnych informacjach z dodanego kontekstu. Pobrane dane wzbogacają odpowiedź modelu LLM. Następnie model LLM zwraca odpowiedź na pytanie użytkownika.

![Diagram przedstawiający architekturę RAG](../../../translated_images/pl/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG łączy mechanizm wyszukiwania z generatorem: zapytanie jest przekształcane w wektor, który jest dopasowywany do indeksu dokumentów w celu znalezienia odpowiednich fragmentów tekstu. Fragmenty te są przekazywane jako kontekst do modelu LLM, który generuje odpowiedź. Mechanizm wyszukiwania i generator mogą korzystać z różnych modeli; RAG nie wymaga transformera typu encoder-decoder.

W proponowanym artykule opisano dwa podejścia do implementacji RAG: [Generowanie wspomagane wyszukiwaniem dla zadań NLP wymagających rozległej wiedzy (przetwarzanie języka naturalnego) Zadania](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) to:

- **_RAG-Sequence_** wykorzystanie pobranych dokumentów do przewidzenia jak najlepszej odpowiedzi na zapytanie użytkownika

- **RAG-Token** wykorzystanie dokumentów do wygenerowania kolejnego tokenu, a następnie ich pobranie w celu udzielenia odpowiedzi na zapytanie użytkownika

### Dlaczego warto używać RAG? 

- **Bogactwo informacji:** zapewnia aktualność odpowiedzi tekstowych. Dzięki dostępowi do wewnętrznej bazy wiedzy poprawia więc wyniki w zadaniach specyficznych dla danej dziedziny.

- Ogranicza zmyślanie dzięki wykorzystaniu **weryfikowalnych danych** z bazy wiedzy, które stanowią kontekst dla zapytań użytkowników.

- Jest **opłacalny** ponieważ jest bardziej ekonomiczny niż dostrajanie modelu LLM

## Tworzenie bazy wiedzy

Nasza aplikacja korzysta z naszych prywatnych danych, czyli lekcji o sieciach neuronowych z programu nauczania AI for Beginners.

### Wektorowe bazy danych

W przeciwieństwie do tradycyjnych baz danych wektorowa baza danych to wyspecjalizowana baza zaprojektowana do przechowywania, zarządzania osadzonymi wektorami i ich wyszukiwania. Przechowuje ona numeryczne reprezentacje dokumentów. Przekształcenie danych w osadzenia numeryczne ułatwia systemowi AI ich rozumienie i przetwarzanie.

Ponieważ liczba tokenów wejściowych modeli LLM jest ograniczona, przed utworzeniem osadzeń dzielimy dokumenty na fragmenty. Gdy użytkownik zadaje pytanie, osadzenia najbardziej zbliżone do zapytania wskazują odpowiednie fragmenty tekstu, które są zwracane wraz z poleceniem. Dzielenie na fragmenty ogranicza też liczbę tokenów przekazywanych do modelu LLM, a tym samym może obniżyć koszty.

Do popularnych wektorowych baz danych należą Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant i DeepLake. Model Azure Cosmos DB można utworzyć za pomocą Azure CLI, używając następującego polecenia:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Od tekstu do osadzeń

Zanim zapiszemy dane w bazie, musimy przekształcić je w osadzenia wektorowe. Jeśli pracujesz z dużymi dokumentami lub długimi tekstami, możesz podzielić je na fragmenty na podstawie przewidywanych zapytań. Podział można wykonać na poziomie zdań lub akapitów. Ponieważ znaczenie fragmentu zależy od otaczających go słów, możesz dodać do niego dodatkowy kontekst, na przykład tytuł dokumentu albo tekst poprzedzający fragment lub następujący po nim. Dane można podzielić w następujący sposób:

```python
def split_text(text, max_length, min_length):
    words = text.split()
    chunks = []
    current_chunk = []

    for word in words:
        current_chunk.append(word)
        if len(' '.join(current_chunk)) < max_length and len(' '.join(current_chunk)) > min_length:
            chunks.append(' '.join(current_chunk))
            current_chunk = []

    # If the last chunk didn't reach the minimum length, add it anyway
    if current_chunk:
        chunks.append(' '.join(current_chunk))

    return chunks
```

Po podzieleniu tekstu na fragmenty możemy utworzyć jego osadzenia za pomocą różnych modeli osadzających. Możesz użyć między innymi modeli word2vec, ada-002 od OpenAI i Azure Computer Vision. Wybór modelu zależy od używanych języków, rodzaju kodowanej zawartości (tekstu/obrazów/dźwięku), rozmiaru danych wejściowych, które może zakodować, oraz długości wektora osadzenia.

Przykład osadzonego tekstu z użyciem modelu OpenAI `text-embedding-ada-002` wygląda następująco:
![Osadzenie słowa „kot”](../../../translated_images/pl/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Wyszukiwanie i wyszukiwanie wektorowe

Gdy użytkownik zadaje pytanie, mechanizm wyszukiwania przekształca je w wektor za pomocą kodera zapytań, a następnie przeszukuje indeks dokumentów w poszukiwaniu odpowiednich wektorów powiązanych z danymi wejściowymi. Po zakończeniu przekształca zarówno wektor wejściowy, jak i wektory dokumentów z powrotem w tekst i przekazuje go do modelu LLM.

### Wyszukiwanie

Wyszukiwanie polega na szybkim znajdowaniu w indeksie dokumentów spełniających kryteria wyszukiwania. Celem mechanizmu wyszukiwania jest pobranie dokumentów, które posłużą za kontekst i ugruntują model LLM na Twoich danych.

W naszej bazie danych można wyszukiwać na kilka sposobów, na przykład:

- **Wyszukiwanie według słów kluczowych** — służy do wyszukiwania tekstu

- **Wyszukiwanie wektorowe** — przekształca dokumenty z tekstu w reprezentacje wektorowe za pomocą modeli osadzających, umożliwiając **wyszukiwanie semantyczne** na podstawie znaczenia słów. Wyszukiwanie polega na znajdowaniu dokumentów, których reprezentacje wektorowe są najbliższe pytaniu użytkownika.

- **Hybrydowe** — połączenie wyszukiwania według słów kluczowych i wyszukiwania wektorowego.

Problem z wyszukiwaniem pojawia się wtedy, gdy w bazie danych nie ma odpowiedzi podobnej do zapytania. System zwróci wówczas najlepsze znalezione informacje. Możesz jednak zastosować takie rozwiązania jak ustawienie maksymalnej odległości uznawanej za trafną albo wyszukiwanie hybrydowe łączące wyszukiwanie według słów kluczowych i wektorowe. W tej lekcji użyjemy wyszukiwania hybrydowego, które łączy oba te podejścia. Dane będziemy przechowywać w ramce danych z kolumnami zawierającymi fragmenty tekstu i osadzenia.

### Podobieństwo wektorów

Mechanizm wyszukiwania przeszuka bazę wiedzy w poszukiwaniu osadzeń położonych blisko siebie — najbliższych sąsiadów — ponieważ reprezentują podobne teksty. W tym scenariuszu po przesłaniu zapytania przez użytkownika jest ono najpierw zamieniane na osadzenie, a następnie dopasowywane do podobnych osadzeń. Najczęściej stosowaną miarą podobieństwa wektorów jest podobieństwo cosinusowe, oparte na kącie między dwoma wektorami.

Do pomiaru podobieństwa można też użyć innych miar, takich jak odległość euklidesowa, czyli odcinek łączący końce wektorów, oraz iloczyn skalarny, który mierzy sumę iloczynów odpowiadających sobie elementów dwóch wektorów.

### Indeks wyszukiwania

Przed wyszukiwaniem trzeba utworzyć indeks wyszukiwania dla naszej bazy wiedzy. Indeks przechowuje osadzenia i umożliwia szybkie pobieranie najbardziej podobnych fragmentów, nawet z dużej bazy danych. Indeks możemy utworzyć lokalnie za pomocą:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Ponowne porządkowanie wyników

Po wyszukaniu w bazie danych może być konieczne uporządkowanie wyników od najbardziej trafnych. Model LLM do ponownego porządkowania wykorzystuje uczenie maszynowe, aby poprawić trafność wyników wyszukiwania, sortując je od najbardziej do najmniej trafnych. W Azure AI Search ponowne porządkowanie odbywa się automatycznie za pomocą semantycznego mechanizmu ponownego porządkowania. Poniżej pokazano przykład jego działania z wykorzystaniem najbliższych sąsiadów:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Ćwiczenie opcjonalne: odrzucanie pytań bez wspierających ich fragmentów

Powyższy indeks używa domyślnie odległości euklidesowej: **mniejsze odległości oznaczają lepsze dopasowanie**. `kneighbors` nadal zwraca najbliższe fragmenty, nawet jeśli żaden z nich nie odpowiada na pytanie. Spróbuj ustawić maksymalną odległość, zanim użyjesz tych fragmentów:

1. Przygotuj oznaczony zestaw kalibracyjny obejmujący kilka pytań, na które odpowiedzi można znaleźć w danych lekcji, na przykład „Jaką klasyfikację wykonuje perceptron?” i „Jakie frameworki sieci neuronowych omówiono?”, oraz kilka pytań, na które celowo nie ma odpowiedzi, takich jak „Jaka jest stolica Japonii?” i „Jak upiec chleb na zakwasie?”. Sprawdź fragmenty źródłowe, aby potwierdzić etykiety.
2. Utwórz osadzenie każdego pytania za pomocą `create_embeddings`, zapytania `nbrs.kneighbors([query_vector])`, a następnie zapisz najbliższą odległość (`distances[0][0]`) wraz z etykietą. Porównaj odległości i wybierz maksymalną wartość na podstawie tych oznaczonych przykładów; wyniki mogą się nakładać, więc uwzględnij zarówno pytania z odpowiedzią, które zostały odrzucone, jak i pytania bez odpowiedzi, które zostały zaakceptowane.
3. Sprawdź wybraną wartość maksymalną na osobnym zestawie pytań z odpowiedzią i bez odpowiedzi, które nie były używane podczas kalibracji. Przejrzyj pobrane fragmenty i porównaj decyzje z etykietami. Jeśli wyniki są słabe, ponownie przeanalizuj zestaw kalibracyjny i przeprowadź ocenę na nowych, wcześniej niewykorzystywanych pytaniach.
4. Rozszerz poniższego chatbota, przypisując każdą zwróconą odległość do jej indeksu i uwzględniając tylko te fragmenty, których odległość jest **mniejsza lub równa** ustalonej wartości maksymalnej. Jeśli żaden fragment nie spełnia tego warunku, przed wywołaniem modelu zwróć komunikat, na przykład „Podane dokumenty nie zawierają wystarczających dowodów, aby odpowiedzieć na to pytanie”. W przeciwnym razie użyj jako kontekstu tylko fragmentów spełniających warunek.

Odległość jest heurystyką, a nie dowodem na to, że fragment odpowiada na pytanie. Skalibruj maksymalną wartość ponownie, jeśli zmienią się korpus lub osadzenia; nie używaj ponownie progu wyznaczonego dla innej miary odległości lub podobieństwa.

## Podsumowanie całości

Ostatnim krokiem jest dodanie modelu LLM, aby uzyskiwać odpowiedzi ugruntowane na naszych danych. Możemy to zaimplementować w następujący sposób:

```python
user_input = "what is a perceptron?"

def chatbot(user_input):
    # Convert the question to a query vector
    query_vector = create_embeddings(user_input)

    # Find the most similar documents
    distances, indices = nbrs.kneighbors([query_vector])

    # add documents to query  to provide context
    history = []
    for index in indices[0]:
        history.append(flattened_df['chunks'].iloc[index])

    # combine the history and the user input
    history.append(user_input)

    # create a message object
    messages=[
        {"role": "system", "content": "You are an AI assistant that helps with AI questions."},
        {"role": "user", "content": "\n\n".join(history) }
    ]

    # use the Responses API to generate a response
    response = client.responses.create(
        model="gpt-6-luna",
        max_output_tokens=800,
        reasoning={"effort": "none"},
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## Ocena naszej aplikacji

### Metryki oceny

- Jakość udzielanych odpowiedzi: sprawdzenie, czy brzmią naturalnie, płynnie i po ludzku

- Ugruntowanie w danych: ocena, czy odpowiedź pochodzi z dostarczonych dokumentów

- Trafność: ocena, czy odpowiedź pasuje do zadanego pytania i jest z nim powiązana

- Płynność — ocena poprawności gramatycznej odpowiedzi

## Przypadki użycia RAG (generowania wspomaganego wyszukiwaniem) i wektorowych baz danych

Istnieje wiele zastosowań, w których RAG może ulepszyć aplikację, na przykład:

- Pytania i odpowiedzi: ugruntowanie czatu na danych firmy, aby pracownicy mogli zadawać pytania.

- Systemy rekomendacji: tworzenie systemu dopasowującego najbardziej podobne elementy, np. filmy, restauracje i wiele innych.

- Usługi chatbotów: przechowywanie historii czatów i personalizowanie rozmowy na podstawie danych użytkownika.

- Wyszukiwanie obrazów na podstawie osadzeń wektorowych, przydatne w rozpoznawaniu obrazów i wykrywaniu anomalii.

## Podsumowanie

W tej lekcji omówiliśmy podstawy RAG: od dodawania danych do aplikacji, przez przetwarzanie zapytań, po generowanie odpowiedzi. Frameworki takie jak Semantic Kernel i LangChain ułatwiają organizowanie potoków wyszukiwania. Jeśli Twoja aplikacja potrzebuje agenta, który decyduje, kiedy wyszukiwać informacje lub wywoływać inne narzędzia, przejdź do [Lekcji 17: Tworzenie agentów AI](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), w której wykorzystano Microsoft Agent Framework i Microsoft Foundry.

## Zadanie

Aby kontynuować naukę o generowaniu wspomaganym wyszukiwaniem (RAG) możesz stworzyć:

- Zbuduj interfejs użytkownika aplikacji z użyciem wybranego frameworka

- Użyj frameworka LangChain lub Semantic Kernel i odtwórz swoją aplikację.

Gratulacje z okazji ukończenia lekcji 👏.

## Nauka na tym się nie kończy — kontynuuj swoją podróż

Po ukończeniu tej lekcji sprawdź naszą [kolekcję materiałów do nauki generatywnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) i rozwijaj dalej swoją wiedzę o generatywnej AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->