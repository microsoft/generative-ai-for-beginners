# Tworzenie aplikacji wyszukiwania

[![Wprowadzenie do generatywnej AI i dużych modeli językowych](../../../translated_images/pl/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Kliknij powyższy obraz, aby obejrzeć nagranie tej lekcji_

LLM-y to nie tylko chatboty i generowanie tekstu. Możliwe jest również tworzenie aplikacji wyszukiwania z wykorzystaniem embeddingów. Embeddingi to liczbowe reprezentacje danych, znane również jako wektory, które można wykorzystać do semantycznego wyszukiwania danych.

W tej lekcji stworzysz aplikację wyszukiwania dla naszego start-upu edukacyjnego. Nasz start-up jest organizacją non-profit, która zapewnia bezpłatną edukację uczniom w krajach rozwijających się. Nasz start-up ma wiele filmów w serwisie YouTube, które uczniowie mogą wykorzystać do nauki o AI. Chcemy stworzyć aplikację wyszukiwania, która umożliwi uczniom znalezienie filmu w serwisie YouTube po wpisaniu pytania.

Na przykład uczeń może wpisać „Czym są Jupyter Notebooks?” lub „Czym jest Azure ML?”, a aplikacja wyszukiwania wyświetli listę filmów w serwisie YouTube związanych z pytaniem. Co więcej, aplikacja poda link do miejsca w filmie, w którym znajduje się odpowiedź na pytanie.

## Wprowadzenie

W tej lekcji omówimy:

- Wyszukiwanie semantyczne a wyszukiwanie według słów kluczowych.
- Czym są embeddingi tekstowe.
- Tworzenie indeksu embeddingów tekstowych.
- Wyszukiwanie w indeksie embeddingów tekstowych.

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Odróżniać wyszukiwanie semantyczne od wyszukiwania według słów kluczowych.
- Wyjaśniać, czym są embeddingi tekstowe.
- Tworzyć aplikację wykorzystującą embeddingi do wyszukiwania danych.

## Po co tworzyć aplikację wyszukiwania?

Tworzenie aplikacji wyszukiwania pomoże Ci zrozumieć, jak wykorzystywać embeddingi do wyszukiwania danych. Dowiesz się również, jak zbudować aplikację wyszukiwania, dzięki której uczniowie będą mogli szybko znajdować informacje.

Lekcja zawiera indeks embeddingów transkrypcji filmów z kanału YouTube [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) . AI Show to kanał YouTube, na którym możesz dowiedzieć się o AI i uczeniu maszynowym. Indeks embeddingów zawiera embeddingi wszystkich transkrypcji filmów z tego kanału opublikowanych do października 2023 r. Wykorzystasz ten indeks do zbudowania aplikacji wyszukiwania dla naszego start-upu. Aplikacja poda link do miejsca w filmie, w którym znajduje się odpowiedź na pytanie. To świetny sposób, by uczniowie mogli szybko znaleźć potrzebne informacje.

Poniżej znajduje się przykład zapytania semantycznego dla pytania „czy można używać RStudio z Azure ML?”. Sprawdź adres URL filmu w YouTube — zawiera on znacznik czasu, który przenosi do miejsca w filmie, w którym znajduje się odpowiedź na pytanie.

![Zapytanie semantyczne dla pytania „czy można używać RStudio z Azure ML”](../../../translated_images/pl/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Czym jest wyszukiwanie semantyczne?

Być może zastanawiasz się teraz, czym jest wyszukiwanie semantyczne. To technika wyszukiwania, która wykorzystuje semantykę, czyli znaczenie słów w zapytaniu, aby zwracać trafne wyniki.

Oto przykład wyszukiwania semantycznego. Załóżmy, że chcesz kupić samochód. Możesz wyszukać hasło „mój wymarzony samochód”, a wyszukiwanie semantyczne rozumie, że nie chodzi Ci `dreaming` o samochód, ale o kupno wymarzonego `ideal` samochodu. Wyszukiwanie semantyczne rozpoznaje Twoje zamiary i zwraca trafne wyniki. Alternatywą jest wyszukiwanie `keyword search` dosłowne, które szukałoby snów o samochodach i często zwracałoby nieistotne wyniki.

## Czym są embeddingi tekstowe?

[Embeddingi tekstowe](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) to technika reprezentowania tekstu używana w [przetwarzaniu języka naturalnego](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Embeddingi tekstowe to semantyczne, liczbowe reprezentacje tekstu. Służą do przedstawiania danych w sposób zrozumiały dla maszyny. Istnieje wiele modeli służących do tworzenia embeddingów tekstowych. W tej lekcji skupimy się na generowaniu embeddingów za pomocą modelu embeddingów OpenAI.

Oto przykład. Wyobraź sobie, że poniższy tekst pochodzi z transkrypcji jednego z odcinków kanału YouTube AI Show:

```text
Today we are going to learn about Azure Machine Learning.
```

Przekazalibyśmy tekst do interfejsu API OpenAI Embedding, który zwróciłby poniższy embedding składający się z 1536 liczb, czyli wektor. Każda liczba w wektorze reprezentuje inny aspekt tekstu. Dla zwięzłości podano tu pierwsze 10 liczb wektora.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Jak powstaje indeks embeddingów?

Indeks embeddingów na potrzeby tej lekcji utworzono za pomocą zestawu skryptów w języku Python. Skrypty i instrukcje znajdziesz w pliku [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) w folderze „scripts` tej lekcji. Nie musisz uruchamiać tych skryptów, aby ukończyć lekcję, ponieważ indeks embeddingów jest już dla Ciebie przygotowany.

Skrypty wykonują następujące operacje:

1. Pobierana jest transkrypcja każdego filmu z playlisty [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) w serwisie YouTube.
2. Za pomocą [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst)podejmowana jest próba wyodrębnienia nazwiska lub imienia i nazwiska prelegenta z pierwszych 3 minut transkrypcji filmu w YouTube. Nazwa prelegenta z każdego filmu jest zapisywana w indeksie embeddingów o nazwie `embedding_index_3m.json`.
3. Następnie tekst transkrypcji dzielony jest na **trzyminutowe fragmenty tekstu**. Każdy fragment zawiera około 20 słów z następnego fragmentu, aby embedding fragmentu nie był ucięty i aby zapewnić lepszy kontekst wyszukiwania.
4. Każdy fragment tekstu jest następnie przekazywany do interfejsu API OpenAI Chat, który tworzy 60-wyrazowe podsumowanie. Podsumowanie również jest zapisywane w indeksie embeddingów `embedding_index_3m.json`.
5. Na koniec tekst fragmentu jest przekazywany do interfejsu API OpenAI Embedding. Interfejs API zwraca wektor składający się z 1536 liczb, które reprezentują semantyczne znaczenie fragmentu. Fragment wraz z wektorem embeddingu OpenAI jest zapisywany w indeksie embeddingów `embedding_index_3m.json`.

### Bazy danych wektorowych

Dla uproszczenia tej lekcji indeks embeddingów jest przechowywany w pliku JSON o nazwie `embedding_index_3m.json` i wczytywany do ramki danych Pandas. W środowisku produkcyjnym indeks embeddingów byłby jednak przechowywany w wektorowej bazie danych, takiej jak [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), by wymienić tylko kilka.

## Zrozumienie podobieństwa cosinusowego

Poznaliśmy embeddingi tekstowe. Następnym krokiem jest nauczenie się, jak wykorzystywać je do wyszukiwania danych, a w szczególności jak znajdować embeddingi najbardziej podobne do danego zapytania za pomocą podobieństwa cosinusowego.

### Czym jest podobieństwo cosinusowe?

Podobieństwo cosinusowe to miara podobieństwa dwóch wektorów, nazywana również `nearest neighbor search`. Aby przeprowadzić wyszukiwanie z użyciem podobieństwa cosinusowego, musisz utworzyć wektor _dla_ tekstu _zapytania_ za pomocą interfejsu API OpenAI Embedding. Następnie obliczyć _podobieństwo cosinusowe_ między wektorem zapytania a każdym wektorem w indeksie embeddingów. Pamiętaj, że indeks zawiera wektor dla każdego fragmentu tekstu transkrypcji filmu z YouTube. Na koniec posortuj wyniki według podobieństwa cosinusowego — fragmenty tekstu z najwyższym podobieństwem cosinusowym są najbardziej podobne do zapytania.

Z matematycznego punktu widzenia podobieństwo cosinusowe mierzy cosinus kąta między dwoma wektorami rzutowanymi w przestrzeni wielowymiarowej. Ta miara jest przydatna, ponieważ dwa dokumenty mogą być od siebie oddalone pod względem odległości euklidesowej ze względu na ich rozmiar, a mimo to tworzyć mniejszy kąt, a tym samym mieć większe podobieństwo cosinusowe. Więcej informacji o równaniach dotyczących podobieństwa cosinusowego znajdziesz w artykule [Podobieństwo cosinusowe](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Tworzenie pierwszej aplikacji wyszukiwania

Teraz dowiemy się, jak zbudować aplikację wyszukiwania z wykorzystaniem embeddingów. Uczniowie będą mogli wyszukiwać filmy, wpisując pytanie. Aplikacja wyświetli listę filmów związanych z pytaniem. Poda również link do miejsca w filmie, w którym znajduje się odpowiedź na pytanie.

Do tego rozwiązania użyj Pythona 3.12 lub nowszego; w nowym środowisku zalecany jest Python 3.14.11. Postępuj zgodnie z [lokalnym przewodnikiem konfiguracji](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) w systemie Windows, macOS lub Linux i zainstaluj wymagania tej lekcji w osobnym środowisku.

## Zadanie — tworzenie aplikacji wyszukiwania dla uczniów

Na początku tej lekcji przedstawiliśmy nasz start-up. Teraz pora umożliwić uczniom zbudowanie aplikacji wyszukiwania, która pomoże im w przygotowaniu się do ocenianych zadań.

W tym zadaniu utworzysz usługi Azure OpenAI, które zostaną wykorzystane do zbudowania aplikacji wyszukiwania. Utworzysz następujące usługi Azure OpenAI. Do wykonania tego zadania potrzebna jest subskrypcja platformy Azure.

### Uruchamianie usługi Azure Cloud Shell

1. Zaloguj się do [portalu Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Wybierz ikonę Cloud Shell w prawym górnym rogu portalu Azure.
3. Wybierz **Bash** jako typ środowiska.

#### Tworzenie grupy zasobów

> W tych instrukcjach używamy grupy zasobów o nazwie „semantic-video-search” w regionie East US.
> Możesz zmienić nazwę grupy zasobów, ale jeśli zmieniasz lokalizację zasobów,
> sprawdź [tabelę dostępności modeli](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Tworzenie zasobu Azure OpenAI Service

W usłudze Azure Cloud Shell uruchom następujące polecenie, aby utworzyć zasób Azure OpenAI Service.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Pobieranie punktu końcowego i kluczy do użycia w tej aplikacji

W usłudze Azure Cloud Shell uruchom następujące polecenia, aby pobrać punkt końcowy i klucze zasobu Azure OpenAI Service.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Wdrażanie modelu OpenAI Embedding

W usłudze Azure Cloud Shell uruchom następujące polecenie, aby wdrożyć model OpenAI Embedding.

```shell
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --sku-capacity 100 --sku-name "Standard"
```

## Rozwiązanie

Otwórz [notatnik z rozwiązaniem](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) w GitHub Codespaces i postępuj zgodnie z instrukcjami w notatniku Jupyter.

Po uruchomieniu notatnika pojawi się prośba o wpisanie zapytania. Pole wprowadzania będzie wyglądać tak:

![Pole do wpisania zapytania przez użytkownika](../../../translated_images/pl/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Świetna robota! Kontynuuj naukę

Po ukończeniu tej lekcji zapoznaj się z naszą kolekcją [materiałów do nauki o generatywnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) i dalej rozwijaj swoją wiedzę na temat generatywnej AI!

Przejdź do lekcji 9, w której omówimy, jak [tworzyć aplikacje do generowania obrazów](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->