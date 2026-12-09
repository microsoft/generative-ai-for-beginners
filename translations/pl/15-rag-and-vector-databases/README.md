# Generowanie wspomagane wyszukiwaniem (RAG) i bazy danych wektorowych

[![Generowanie wspomagane wyszukiwaniem (RAG) i bazy danych wektorowych](../../../translated_images/pl/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

W lekcji poświęconej aplikacjom wyszukiwania krótko poznaliśmy sposób integrowania własnych danych z dużymi modelami językowymi (LLM). W tej lekcji dokładniej omówimy koncepcję ugruntowywania aplikacji LLM w danych, mechanikę tego procesu oraz metody przechowywania danych, w tym zarówno wektorów osadzeń, jak i tekstu.

> **Wideo już wkrótce**

## Wprowadzenie

W tej lekcji omówimy:

- Wprowadzenie do RAG: czym jest i dlaczego jest stosowane w AI (sztucznej inteligencji).

- Zrozumienie, czym są wektorowe bazy danych, i utworzenie jednej na potrzeby naszej aplikacji.

- Praktyczny przykład integrowania RAG z aplikacją.

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Wyjaśnić znaczenie RAG w pobieraniu i przetwarzaniu danych.

- Skonfigurować aplikację RAG i ugruntować LLM w swoich danych

- Skutecznie integrować RAG i wektorowe bazy danych z aplikacjami LLM.

## Nasz scenariusz: wzbogacanie naszych LLM-ów o własne dane

W tej lekcji chcemy dodać własne notatki do edukacyjnego startupu, aby chatbot mógł uzyskiwać więcej informacji na różne tematy. Dzięki posiadanym notatkom uczący się będą mogli lepiej się uczyć i rozumieć poszczególne zagadnienia, co ułatwi im powtórki przed egzaminami. Aby zrealizować nasz scenariusz, użyjemy:

- `Azure OpenAI:` — LLM-a, którego użyjemy do utworzenia chatbota

- `AI for beginners' lesson on Neural Networks`: będą to dane, na których ugruntujemy naszego LLM-a

- `Azure AI Search` i `Azure Cosmos DB:` — wektorowej bazy danych do przechowywania naszych danych i tworzenia indeksu wyszukiwania

Użytkownicy będą mogli tworzyć z notatek quizy ćwiczeniowe i fiszki do powtórek, a także streszczać te notatki w zwięzłe przeglądy. Na początek przyjrzyjmy się, czym jest RAG i jak działa:

## Generowanie wspomagane wyszukiwaniem (RAG)

Chatbot oparty na LLM przetwarza polecenia użytkownika, aby generować odpowiedzi. Został zaprojektowany tak, aby umożliwiać interakcję i prowadzić rozmowy z użytkownikami na wiele różnych tematów. Jego odpowiedzi są jednak ograniczone przez dostarczony kontekst i bazowe dane treningowe. Na przykład graniczną datą wiedzy GPT-4 jest wrzesień 2021 r., co oznacza, że model nie zna wydarzeń, które miały miejsce później. Ponadto dane używane do trenowania LLM-ów nie obejmują informacji poufnych, takich jak osobiste notatki czy podręcznik produktu firmy.

### Jak działają systemy RAG (generowanie wspomagane wyszukiwaniem)

![Rysunek przedstawiający działanie systemów RAG](../../../translated_images/pl/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Załóżmy, że chcesz wdrożyć chatbota, który tworzy quizy na podstawie twoich notatek. Będzie on potrzebował połączenia z bazą wiedzy. Właśnie tutaj z pomocą przychodzi RAG. Systemy RAG działają w następujący sposób:

- **Baza wiedzy:** przed pobieraniem dokumenty te należy wczytać i wstępnie przetworzyć, zwykle dzieląc duże dokumenty na mniejsze fragmenty, przekształcając je w osadzenia tekstowe i zapisując w bazie danych.

- **Zapytanie użytkownika:** użytkownik zadaje pytanie

- **Pobieranie:** gdy użytkownik zadaje pytanie, model osadzeń pobiera z naszej bazy wiedzy istotne informacje, aby dostarczyć dodatkowy kontekst, który zostanie uwzględniony w poleceniu.

- **Generowanie wspomagane:** LLM ulepsza swoją odpowiedź na podstawie pobranych danych. Dzięki temu wygenerowana odpowiedź może bazować nie tylko na danych treningowych, ale też na istotnych informacjach z dodanego kontekstu. Pobrane dane służą do wzbogacenia odpowiedzi LLM-a. Następnie LLM zwraca odpowiedź na pytanie użytkownika.

![Diagram przedstawiający architekturę RAG](../../../translated_images/pl/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG łączy moduł wyszukiwania z modułem generującym: zapytanie jest przekształcane w wektor, porównywane z indeksem dokumentów w celu znalezienia odpowiednich fragmentów tekstu, a te fragmenty są przekazywane jako kontekst do LLM-a, który generuje odpowiedź. Moduł wyszukiwania i moduł generujący mogą korzystać z różnych modeli; RAG nie wymaga transformera typu enkoder-dekoder.

W proponowanym artykule [Retrieval-Augmented Generation for Knowledge intensive NLP (natural language processing software) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) przedstawiono dwa podejścia do implementacji RAG:

- **_RAG-Sequence_** — wykorzystanie pobranych dokumentów do przewidzenia najlepszej możliwej odpowiedzi na zapytanie użytkownika

- **RAG-Token** — wykorzystanie dokumentów do wygenerowania następnego tokenu, a następnie ich pobranie w celu udzielenia odpowiedzi na zapytanie użytkownika

### Dlaczego warto używać systemów RAG? 

- **Bogactwo informacji:** zapewnia aktualność odpowiedzi tekstowych. Zwiększa w ten sposób skuteczność w zadaniach specyficznych dla danej dziedziny dzięki dostępowi do wewnętrznej bazy wiedzy.

- Ogranicza zmyślanie odpowiedzi dzięki wykorzystaniu **weryfikowalnych danych** z bazy wiedzy, które dostarczają kontekstu dla zapytań użytkowników.

- Jest **opłacalny**, ponieważ kosztuje mniej niż dostrajanie LLM-a

## Tworzenie bazy wiedzy

Nasza aplikacja opiera się na naszych prywatnych danych, czyli lekcji o sieciach neuronowych z programu nauczania AI for Beginners.

### Wektorowe bazy danych

W przeciwieństwie do tradycyjnych baz danych, wektorowa baza danych to specjalistyczna baza danych przeznaczona do przechowywania, zarządzania i wyszukiwania osadzonych wektorów. Przechowuje ona numeryczne reprezentacje dokumentów. Przekształcenie danych w osadzenia numeryczne ułatwia naszemu systemowi AI ich rozumienie i przetwarzanie.

Ponieważ LLM-y mają limit liczby tokenów wejściowych, przed utworzeniem osadzeń dzielimy dokumenty na fragmenty. Gdy użytkownik zadaje pytanie, osadzenia najbardziej podobne do zapytania wskazują odpowiednie fragmenty tekstu, które są zwracane wraz z poleceniem. Dzielenie na fragmenty ogranicza także liczbę tokenów przekazywanych do LLM-a, a tym samym może obniżyć koszty.

Do popularnych wektorowych baz danych należą Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant i DeepLake. Model Azure Cosmos DB można utworzyć za pomocą interfejsu wiersza poleceń Azure CLI, używając następującego polecenia:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Od tekstu do osadzeń

Przed zapisaniem danych w bazie musimy przekształcić je w osadzenia wektorowe. Jeśli pracujesz z dużymi dokumentami lub długimi tekstami, możesz podzielić je na fragmenty na podstawie przewidywanych zapytań. Dzielenie na fragmenty można przeprowadzić na poziomie zdań lub akapitów. Ponieważ znaczenie fragmentu zależy od otaczających go słów, możesz dodać do niego dodatkowy kontekst, na przykład tytuł dokumentu albo tekst znajdujący się przed fragmentem lub po nim. Dane można podzielić na fragmenty w następujący sposób:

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

Po podzieleniu tekstu na fragmenty możemy utworzyć jego osadzenia za pomocą różnych modeli. Możesz użyć między innymi modeli word2vec, ada-002 firmy OpenAI, Azure Computer Vision i wielu innych. Wybór modelu zależy od używanych języków, rodzaju kodowanych treści (tekst/obrazy/audio), wielkości danych wejściowych, które może zakodować, oraz długości wektora osadzenia.

Przykład osadzonego tekstu utworzonego za pomocą modelu `text-embedding-ada-002` firmy OpenAI:
![osadzenie słowa „kot”](../../../translated_images/pl/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Pobieranie i wyszukiwanie wektorowe

Gdy użytkownik zadaje pytanie, moduł wyszukiwania przekształca je w wektor za pomocą kodera zapytań, a następnie przeszukuje nasz indeks dokumentów w poszukiwaniu odpowiednich wektorów powiązanych z danymi wejściowymi. Po zakończeniu przekształca zarówno wektor wejściowy, jak i wektory dokumentów na tekst, a następnie przekazuje je do LLM-a.

### Pobieranie

Pobieranie odbywa się wtedy, gdy system próbuje szybko znaleźć w indeksie dokumenty spełniające kryteria wyszukiwania. Celem modułu wyszukiwania jest pobranie dokumentów, które posłużą do dostarczenia kontekstu i ugruntowania LLM-a w twoich danych.

Istnieje kilka sposobów wyszukiwania w naszej bazie danych, takich jak:

- **Wyszukiwanie według słów kluczowych** — używane do wyszukiwania tekstu

- **Wyszukiwanie wektorowe** — przekształca dokumenty tekstowe w reprezentacje wektorowe za pomocą modeli osadzeń, umożliwiając **wyszukiwanie semantyczne** oparte na znaczeniu słów. Wyszukiwanie polega na pobieraniu dokumentów, których reprezentacje wektorowe są najbliższe pytaniu użytkownika.

- **Hybrydowe** — połączenie wyszukiwania według słów kluczowych i wyszukiwania wektorowego.

Wyzwanie związane z pobieraniem pojawia się wtedy, gdy w bazie danych nie ma odpowiedzi podobnej do zapytania. System zwróci wówczas najlepsze znalezione informacje, ale można zastosować takie rozwiązania jak ustawienie maksymalnej odległości dla trafnych wyników albo użycie wyszukiwania hybrydowego łączącego wyszukiwanie według słów kluczowych i wektorowe. W tej lekcji użyjemy wyszukiwania hybrydowego, czyli połączenia wyszukiwania wektorowego i według słów kluczowych. Zapiszemy dane w ramce danych z kolumnami zawierającymi fragmenty oraz osadzenia.

### Podobieństwo wektorowe

Moduł wyszukiwania przeszuka bazę wiedzy w poszukiwaniu osadzeń położonych blisko siebie — najbliższych sąsiadów — ponieważ odpowiadają one podobnym tekstom. W tym scenariuszu po przesłaniu zapytania przez użytkownika jest ono najpierw osadzane, a następnie porównywane z podobnymi osadzeniami. Najczęściej stosowaną miarą porównywania podobieństwa wektorów jest podobieństwo cosinusowe, oparte na kącie między dwoma wektorami.

Inne miary podobieństwa to odległość euklidesowa, czyli odległość w linii prostej między końcami wektorów, oraz iloczyn skalarny, który mierzy sumę iloczynów odpowiadających sobie elementów dwóch wektorów.

### Indeks wyszukiwania

Przed rozpoczęciem wyszukiwania musimy utworzyć indeks wyszukiwania dla naszej bazy wiedzy. Indeks przechowuje osadzenia i umożliwia szybkie pobieranie najbardziej podobnych fragmentów nawet z dużej bazy danych. Możemy utworzyć indeks lokalnie za pomocą:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Zmiana kolejności wyników

Po wyszukaniu w bazie danych może być konieczne posortowanie wyników od najbardziej trafnych. LLM do ponownego rankingu wykorzystuje uczenie maszynowe, aby zwiększyć trafność wyników wyszukiwania, porządkując je od najbardziej trafnych. W Azure AI Search zmiana kolejności odbywa się automatycznie za pomocą semantycznego modelu do ponownego rankingu. Przykład działania ponownego rankingu z użyciem najbliższych sąsiadów:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Ćwiczenie dodatkowe: odrzucanie pytań bez wspierających je fragmentów

Powyższy indeks domyślnie używa odległości euklidesowej: **mniejsze odległości są lepsze**. `kneighbors` nadal zwraca najbliższe fragmenty, nawet jeśli żaden z nich nie odpowiada na pytanie. Spróbuj ustawić maksymalną odległość przed użyciem tych fragmentów:

1. Przygotuj oznaczony zestaw kalibracyjny zawierający kilka pytań, na które można odpowiedzieć na podstawie danych z lekcji, takich jak „Jaki rodzaj klasyfikacji wykonuje perceptron?” i „Jakie struktury sieci neuronowych omówiono?”, oraz kilka pytań, na które celowo nie ma odpowiedzi, takich jak „Jaka jest stolica Japonii?” i „Jak upiec chleb na zakwasie?”. Sprawdź fragmenty źródłowe, aby potwierdzić etykiety.
2. Utwórz osadzenie każdego pytania za pomocą `create_embeddings`, odpytaj `nbrs.kneighbors([query_vector])` i zapisz najbliższą odległość (`distances[0][0]`) wraz z etykietą. Porównaj odległości i wybierz maksymalną wartość na podstawie tych oznaczonych przykładów. Wyniki mogą się nakładać, więc weź pod uwagę zarówno pytania, na które można odpowiedzieć, ale są odrzucane, jak i pytania, na które nie można odpowiedzieć, ale są akceptowane.
3. Przetestuj wybraną maksymalną wartość na osobnych pytaniach, na które można i nie można odpowiedzieć, nieuwzględnionych w kalibracji. Sprawdź pobrane fragmenty i porównaj decyzje z etykietami. Jeśli wyniki są słabe, ponownie przejrzyj zestaw kalibracyjny i oceń wyniki na nowych pytaniach odłożonych do testów.
4. Rozszerzając poniższy chatbot, przyporządkuj każdą zwróconą odległość do jej indeksu i uwzględnij tylko fragmenty, których odległość jest **mniejsza lub równa** wybranej wartości maksymalnej. Jeśli żaden fragment nie spełnia tego warunku, przed wywołaniem modelu zwróć komunikat, taki jak „W dostarczonych dokumentach nie ma wystarczających dowodów, aby odpowiedzieć na to pytanie.” W przeciwnym razie użyj jako kontekstu wyłącznie fragmentów spełniających warunek.

Odległość jest heurystyką, a nie dowodem na to, że fragment odpowiada na pytanie. Ponownie skalibruj maksymalną wartość, jeśli zmienią się korpus lub osadzenia; nie używaj ponownie progu wyznaczonego dla innej miary odległości lub podobieństwa.

## Połączenie wszystkich elementów

Ostatnim krokiem jest dodanie naszego LLM-a, aby uzyskiwać odpowiedzi ugruntowane w naszych danych. Możemy zaimplementować to w następujący sposób:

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
        model="gpt-5-mini",
        max_output_tokens=800,
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## Ocena naszej aplikacji

### Metryki oceny

- Jakość odpowiedzi — upewnienie się, że brzmią naturalnie, płynnie i po ludzku

- Ugruntowanie w danych — ocena, czy odpowiedź pochodzi z dostarczonych dokumentów

- Trafność — ocena, czy odpowiedź pasuje do zadanego pytania i jest z nim powiązana

- Płynność — ocena, czy odpowiedź jest poprawna gramatycznie

## Zastosowania RAG (generowania wspomaganego wyszukiwaniem) i wektorowych baz danych

Istnieje wiele zastosowań, w których RAG może ulepszyć twoją aplikację, takich jak:

- Pytania i odpowiedzi: ugruntowanie czatu w danych firmy, z którego pracownicy mogą korzystać, aby zadawać pytania.

- Systemy rekomendacji: tworzenie systemu dopasowującego najbardziej podobne pozycje, np. filmy, restauracje i wiele innych.

- Usługi chatbotów: przechowywanie historii czatu i personalizowanie rozmowy na podstawie danych użytkownika.

- Wyszukiwanie obrazów na podstawie osadzeń wektorowych, przydatne w rozpoznawaniu obrazów i wykrywaniu anomalii.

## Podsumowanie

W tej lekcji omówiliśmy podstawy RAG — od dodawania danych do aplikacji, przez przetwarzanie zapytania, po generowanie odpowiedzi. Struktury takie jak Semantic Kernel i LangChain mogą pomóc w organizowaniu potoków pobierania. Jeśli twoja aplikacja potrzebuje agenta, który decyduje, kiedy pobrać informacje lub wywołać inne narzędzia, przejdź do [Lekcji 17: Tworzenie agentów AI](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), w której użyjemy Microsoft Agent Framework i Microsoft Foundry.

## Zadanie

Aby kontynuować naukę o generowaniu wspomaganym wyszukiwaniem (RAG), możesz:

- Utworzyć interfejs front-end aplikacji za pomocą wybranej struktury

- Skorzystać ze struktury LangChain lub Semantic Kernel i odtworzyć aplikację.

Gratulacje z okazji ukończenia lekcji 👏.

## Nauka na tym się nie kończy — kontynuuj swoją podróż

Po ukończeniu tej lekcji zajrzyj do naszej [kolekcji materiałów do nauki generatywnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), aby dalej rozwijać swoją wiedzę o generatywnej AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->