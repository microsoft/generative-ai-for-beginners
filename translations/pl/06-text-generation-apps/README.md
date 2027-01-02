# Tworzenie aplikacji do generowania tekstu

[![Tworzenie aplikacji do generowania tekstu](../../../translated_images/pl/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Kliknij powyższy obraz, aby obejrzeć nagranie wideo z tej lekcji)_

W ramach tego programu nauczania poznano już podstawowe pojęcia, takie jak prompty, a nawet całą dziedzinę zwaną „inżynierią promptów”. Wiele narzędzi, z którymi można wchodzić w interakcje, takich jak ChatGPT, Office 365, Microsoft Power Platform i inne, umożliwia wykonywanie różnych zadań za pomocą promptów.

Aby dodać takie rozwiązanie do aplikacji, musisz poznać pojęcia takie jak prompty i odpowiedzi oraz wybrać bibliotekę, z której będziesz korzystać. Tego właśnie nauczysz się w tym rozdziale.

## Wprowadzenie

W tym rozdziale:

- Poznasz bibliotekę openai i jej podstawowe pojęcia.
- Zbudujesz aplikację do generowania tekstu z użyciem openai.
- Dowiesz się, jak korzystać z pojęć takich jak prompt, temperatura i tokeny, aby tworzyć aplikację do generowania tekstu.

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Wyjaśnić, czym jest aplikacja do generowania tekstu.
- Zbudować aplikację do generowania tekstu z użyciem openai.
- Skonfigurować aplikację tak, aby używała większej lub mniejszej liczby tokenów, a także zmieniać temperaturę, by uzyskiwać zróżnicowane wyniki.

## Czym jest aplikacja do generowania tekstu?

Zazwyczaj tworzona aplikacja ma jakiś interfejs, na przykład:

- Oparta na poleceniach. Aplikacje konsolowe to typowe aplikacje, w których wpisujesz polecenie, a program wykonuje zadanie. Na przykład `git` jest aplikacją opartą na poleceniach.
- Interfejs użytkownika (UI). Niektóre aplikacje mają graficzne interfejsy użytkownika (GUI) , w których klikasz przyciski, wpisujesz tekst, wybierasz opcje i wykonujesz inne czynności.

### Ograniczenia aplikacji konsolowych i interfejsów użytkownika

Porównaj to z aplikacją opartą na poleceniach, w której wpisujesz polecenie:

- **Jest ograniczona**. Nie możesz wpisać dowolnego polecenia, a jedynie te obsługiwane przez aplikację.
- **Zależna od języka**. Niektóre aplikacje obsługują wiele języków, ale domyślnie są tworzone z myślą o konkretnym języku, nawet jeśli można dodać obsługę kolejnych języków.

### Zalety aplikacji do generowania tekstu

Czym więc różni się aplikacja do generowania tekstu?

Aplikacja do generowania tekstu zapewnia większą elastyczność — nie ogranicza Cię do określonego zestawu poleceń ani konkretnego języka wejściowego. Zamiast tego możesz wchodzić z nią w interakcje za pomocą języka naturalnego. Kolejną zaletą jest to, że korzystasz już ze źródła danych wytrenowanego na ogromnym zbiorze informacji, podczas gdy tradycyjna aplikacja może być ograniczona zawartością bazy danych.

### Co mogę zbudować za pomocą aplikacji do generowania tekstu?

Możesz zbudować wiele rzeczy. Na przykład:

- **Chatbot**. Chatbot odpowiadający na pytania dotyczące tematów takich jak Twoja firma i jej produkty może być dobrym rozwiązaniem.
- **Asystent**. LLM-y świetnie sprawdzają się w takich zadaniach jak streszczanie tekstu, wydobywanie z niego informacji, tworzenie tekstów, na przykład życiorysów, i nie tylko.
- **Asystent programistyczny**. W zależności od używanego modelu językowego możesz zbudować asystenta programistycznego, który pomoże Ci pisać kod. Możesz na przykład korzystać z produktu takiego jak GitHub Copilot lub ChatGPT, aby ułatwić sobie pisanie kodu.

## Jak zacząć?

Musisz znaleźć sposób na integrację z LLM, co zazwyczaj oznacza zastosowanie jednego z dwóch podejść:

- Użyj interfejsu API. W tym podejściu tworzysz żądania internetowe zawierające prompt i otrzymujesz wygenerowany tekst.
- Użyj biblioteki. Biblioteki ukrywają szczegóły wywołań API i ułatwiają korzystanie z nich.

W przypadku Microsoft Foundry przed wdrożeniem zapoznaj się z [konfiguracją dostawcy i cyklem życia](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
. Przykładowy [samodzielny skrypt w języku Python](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
obsługuje dozwolony klucz zasobu lub [uwierzytelnianie bez klucza za pomocą Microsoft Entra ID](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
To przełączanie metody uwierzytelniania dotyczy tylko tego skryptu; notatniki i przykłady w języku
TypeScript nadal korzystają z udokumentowanej konfiguracji opartej na kluczu.

## Biblioteki/SDK

Istnieje kilka znanych bibliotek do pracy z LLM-ami, takich jak:

- **openai**, ta biblioteka ułatwia połączenie z modelem i przesyłanie promptów.

Istnieją też biblioteki działające na wyższym poziomie abstrakcji, takie jak:

- **Langchain**. Langchain jest dobrze znany i obsługuje język Python.
- **Semantic Kernel**. Semantic Kernel to biblioteka firmy Microsoft obsługująca języki C#, Python i Java.

## Pierwsza aplikacja z użyciem openai

Zobaczmy, jak zbudować pierwszą aplikację, jakich bibliotek potrzebujemy i ile pracy to wymaga.

### Instalowanie openai

Istnieje wiele bibliotek do interakcji z OpenAI lub Azure OpenAI. Można też korzystać z wielu języków programowania, takich jak C#, Python, JavaScript, Java i inne. Wybraliśmy `openai` bibliotekę języka Python, więc użyjemy `pip` , aby ją zainstalować.

```bash
pip install openai
```

### Tworzenie zasobu

Wykonaj następujące czynności:

- Utwórz konto na platformie Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Uzyskaj dostęp do Azure OpenAI. Przejdź do [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) i złóż wniosek o dostęp.

  > [!NOTE]
  > W chwili pisania tego tekstu, aby uzyskać dostęp do Azure OpenAI, należy złożyć wniosek.

- Zainstaluj Python <https://www.python.org/>
- Utwórz zasób Azure OpenAI Service. W tym przewodniku opisano, jak [utworzyć zasób](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Znajdowanie klucza API i punktu końcowego

Na tym etapie musisz wskazać bibliotece `openai` , którego klucza API ma używać. Aby znaleźć klucz API, przejdź do sekcji „Keys and Endpoint” zasobu Azure OpenAI i skopiuj wartość „Key 1”.

![Karta zasobu Keys and Endpoint w witrynie Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Po skopiowaniu tych informacji poinstruujmy biblioteki, aby z nich korzystały.

> [!NOTE]
> Warto przechowywać klucz API oddzielnie od kodu. Można to zrobić za pomocą zmiennych środowiskowych.
>
> - Ustaw zmienną środowiskową `OPENAI_API_KEY` na wartość klucza API.
>   `export OPENAI_API_KEY='sk-...'`

### Konfigurowanie platformy Azure

Jeśli korzystasz z Azure OpenAI (obecnie części Microsoft Foundry), oto sposób konfiguracji. Używamy standardowego klienta `OpenAI` wskazującego punkt końcowy Azure OpenAI `/openai/v1/` , który współpracuje z interfejsem Responses API i nie wymaga `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Powyższy kod ustawia następujące wartości:

- `api_key`, to klucz API znaleziony w witrynie Azure Portal lub portalu Microsoft Foundry.
- `base_url`, to punkt końcowy zasobu Foundry z dołączonym `/openai/v1/` . Stabilny punkt końcowy v1 działa zarówno z OpenAI, jak i Azure OpenAI, bez konieczności `api_version` zarządzania.

> [!NOTE] > `os.environ` odczytuje zmienne środowiskowe. Można go użyć do odczytu zmiennych środowiskowych, takich jak `AZURE_OPENAI_API_KEY` oraz `AZURE_OPENAI_ENDPOINT`. Ustaw te zmienne środowiskowe w terminalu lub za pomocą biblioteki takiej jak `dotenv`.

## Generowanie tekstu

Tekst można generować za pomocą interfejsu Responses API, korzystając z metody `responses.create` . Oto przykład:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

W powyższym kodzie tworzymy odpowiedź i przekazujemy model, którego chcemy użyć, oraz prompt. Następnie wyświetlamy wygenerowany tekst za pomocą `response.output_text`.

### Rozmowy wieloetapowe

Interfejs Responses API dobrze nadaje się zarówno do generowania tekstu w jednej turze, jak i do tworzenia chatbotów prowadzących rozmowy w wielu turach — aby zbudować rozmowę, przekazujesz listę wiadomości w `input` :

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Więcej o tej funkcji w jednym z kolejnych rozdziałów.

## Ćwiczenie — pierwsza aplikacja do generowania tekstu

Po zapoznaniu się z konfiguracją openai pora zbudować pierwszą aplikację do generowania tekstu. Wykonaj następujące czynności:

1. Utwórz środowisko wirtualne i zainstaluj openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > W systemie Windows wpisz `venv\Scripts\activate` zamiast `source venv/bin/activate`.

   > [!NOTE]
   > Znajdź klucz Azure OpenAI, przechodząc do [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) i wyszukując `Open AI` oraz wybierając `Open AI resource` a następnie wybierając `Keys and Endpoint` i kopiując wartość `Key 1` .

1. Utwórz plik _app.py_ i wstaw do niego następujący kod:

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > Jeśli korzystasz ze zwykłego OpenAI (a nie z Azure), użyj `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (bez `base_url`) i podaj nazwę modelu, na przykład `gpt-6-luna` zamiast nazwy wdrożenia. Sprawdź [przegląd cyklu życia właściwego dla dostawcy](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); harmonogramy Azure i bezpośredniego OpenAI są różne.

   Powinny zostać wyświetlone wyniki podobne do poniższych:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Różne rodzaje promptów do różnych zadań

Wiesz już, jak generować tekst za pomocą promptu. Masz też działający program, który możesz modyfikować, aby generować różne rodzaje tekstu.

Prompty można wykorzystywać do najróżniejszych zadań. Na przykład:

- **Generowanie tekstu określonego rodzaju**. Możesz na przykład wygenerować wiersz, pytania do quizu itp.
- **Wyszukiwanie informacji**. Możesz używać promptów do wyszukiwania informacji, tak jak w przykładzie: „Co oznacza CORS w programowaniu internetowym?”.
- **Generowanie kodu**. Możesz używać promptów do generowania kodu, na przykład do utworzenia wyrażenia regularnego służącego do weryfikowania adresów e-mail. Możesz też wygenerować cały program, taki jak aplikacja internetowa.

## Bardziej praktyczne zastosowanie: generator przepisów

Wyobraź sobie, że masz w domu składniki i chcesz coś ugotować. Potrzebujesz więc przepisu. Możesz wyszukać przepisy w wyszukiwarce albo poprosić o nie LLM.

Możesz napisać prompt, na przykład:

> „Pokaż mi 5 przepisów na danie z następujących składników: kurczaka, ziemniaków i marchewki. W przypadku każdego przepisu wymień wszystkie użyte składniki”

Na podstawie powyższego promptu możesz otrzymać odpowiedź podobną do tej:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

To świetny wynik — wiem już, co ugotować. Na tym etapie przydatne mogą być następujące ulepszenia:

- Odfiltrowanie składników, których nie lubię lub na które mam alergię.
- Przygotowanie listy zakupów na wypadek, gdyby nie wszystkie składniki były dostępne w domu.

W takich przypadkach dodajmy kolejny prompt:

> „Usuń proszę przepisy zawierające czosnek, ponieważ mam na niego alergię, i zastąp go czymś innym. Przygotuj też listę zakupów, uwzględniając, że mam już w domu kurczaka, ziemniaki i marchewkę”.

Oto nowy wynik:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

Oto pięć przepisów bez czosnku oraz lista zakupów uwzględniająca składniki, które masz już w domu.

## Ćwiczenie — zbuduj generator przepisów

Po przeanalizowaniu scenariusza napiszmy kod, który go odtworzy. W tym celu wykonaj następujące czynności:

1. Użyj istniejącego pliku _app.py_ jako punktu wyjścia
1. Znajdź zmienną `prompt` i zmień jej kod na następujący:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Po uruchomieniu kodu powinny zostać wyświetlone wyniki podobne do poniższych:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > UWAGA: wyniki LLM nie są deterministyczne, więc za każdym uruchomieniem programu możesz otrzymać inne rezultaty.

   Świetnie, zobaczmy, jak możemy to ulepszyć. Chcemy, aby kod był elastyczny, dzięki czemu można zmieniać składniki i liczbę przepisów.

1. Zmieńmy kod w następujący sposób:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Przykładowe uruchomienie kodu testowego może wyglądać tak:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Ulepszanie przez dodanie filtra i listy zakupów

Mamy już działającą aplikację, która potrafi generować przepisy. Jest elastyczna, ponieważ wykorzystuje dane wprowadzane przez użytkownika — zarówno liczbę przepisów, jak i użyte składniki.

Aby ją jeszcze bardziej ulepszyć, dodajmy następujące funkcje:

- **Odfiltrowywanie składników**. Chcemy mieć możliwość odfiltrowywania składników, których nie lubimy lub na które mamy alergię. Aby wprowadzić tę zmianę, możemy edytować istniejący prompt i dodać na jego końcu warunek filtrowania, na przykład:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Powyżej dodajemy `{filter}` na końcu promptu, a także pobieramy wartość filtra od użytkownika.

  Przykładowe dane wejściowe podczas uruchamiania programu mogą teraz wyglądać następująco:

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  Jak widać, wszystkie przepisy zawierające mleko zostały odfiltrowane. Jeśli jednak nie tolerujesz laktozy, możesz chcieć odfiltrować również przepisy z serem, dlatego należy to wyraźnie określić.

- **Tworzenie listy zakupów**. Chcemy przygotować listę zakupów z uwzględnieniem tego, co mamy już w domu.

  Tę funkcję możemy zaimplementować, próbując rozwiązać wszystko za pomocą jednego promptu albo dzieląc zadanie na dwa prompty. Spróbujmy drugiego podejścia. Proponujemy tu dodanie kolejnego promptu, ale aby to zadziałało, musimy przekazać do niego wynik pierwszego promptu jako kontekst.

  Znajdź w kodzie fragment wyświetlający wynik pierwszego promptu i dodaj poniższy kod:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Zwróć uwagę na następujące kwestie:

  1. Tworzymy nowy prompt, dodając do niego wynik pierwszego promptu:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Tworzymy nowe żądanie, ale uwzględniamy też liczbę tokenów, o którą prosiliśmy w pierwszym promptcie, więc tym razem mówimy `max_output_tokens` wynosi 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Uruchamiając ten kod, otrzymujemy teraz następujący wynik:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Ulepsz swoją konfigurację

Jak dotąd mamy działający kod, ale warto wprowadzić kilka poprawek, aby jeszcze bardziej go ulepszyć. Oto kilka rzeczy, które powinniśmy zrobić:

- **Oddziel dane poufne od kodu**, takie jak klucz API. Dane poufne nie powinny znajdować się w kodzie — należy przechowywać je w bezpiecznym miejscu. Aby oddzielić dane poufne od kodu, możemy użyć zmiennych środowiskowych oraz bibliotek, takich jak `python-dotenv` aby wczytać je z pliku. Oto jak może to wyglądać w kodzie:

  1. Utwórz plik `.env` z następującą zawartością:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Uwaga: w przypadku Azure OpenAI w Microsoft Foundry należy zamiast tego ustawić następujące zmienne środowiskowe:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     W kodzie zmienne środowiskowe można wczytać w ten sposób:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Kilka słów o długości odpowiedzi**. Powinniśmy zastanowić się, ilu tokenów potrzebujemy, aby wygenerować oczekiwany tekst. Tokeny kosztują, więc w miarę możliwości starajmy się oszczędnie z nich korzystać. Na przykład: czy możemy sformułować prompt tak, aby użyć mniejszej liczby tokenów?

  Aby zmienić liczbę używanych tokenów, możesz użyć parametru `max_output_tokens` . Na przykład, jeśli chcesz użyć 100 tokenów, zrobisz to tak:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Eksperymentowanie z temperaturą**. Do tej pory nie wspominaliśmy o temperaturze, ale jest ona ważnym czynnikiem wpływającym na działanie naszego programu. Im wyższa wartość temperatury, tym bardziej losowy będzie wynik. Z kolei im niższa wartość temperatury, tym bardziej przewidywalny będzie wynik. Zastanów się, czy zależy Ci na zróżnicowanych wynikach.

  Aby zmienić temperaturę, możesz użyć parametru `temperature` . Na przykład, jeśli chcesz ustawić temperaturę na 0,5, zrobisz to tak:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Uwaga: im bliżej wartości 1,0, tym bardziej zróżnicowany wynik.

- **Próbkowanie zależy od modelu i ustawień rozumowania**. W tych przykładach używamy `gpt-6-luna` z wyłączonym rozumowaniem. Notatniki dotyczące temperatury i przykład w JavaScript korzystają z Chat Completions, dlatego ustawiają `githubmodels-*` i `reasoning_effort="none"` zamiast tego. Zachowaj te ustawienia podczas porównywania temperatur. Starsze `max_completion_tokens` przykłady nie obsługiwały tych parametrów próbkowania, a poprzedni hostowany model Llama zostanie wycofany przed datą graniczną naszej weryfikacji. W przypadku modelu działającego z włączonym rozumowaniem użyj: `gpt-5-mini` Inżynieria promptów
  - **— jasne instrukcje, przykłady i uporządkowany format odpowiedzi** — parametry takie jak wysiłek włożony w rozumowanie (zobacz lekcję [04 — Inżynieria promptów](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) zastępują funkcje, które wcześniej pełniły parametry próbkowania.
  - **Kontrola rozumowania** — parametry takie jak wysiłek włożony w rozumowanie/i szczegółowość pozwalają znaleźć równowagę między głębokością rozumowania a opóźnieniem i kosztami.

  Zapoznaj się ze wskazówkami dotyczącymi parametrów [GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) oraz [obsługi rozumowania w Azure](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) przed zmianą modelu. Model obsługujący rozumowanie nie musi automatycznie akceptować parametrów próbkowania. Niewielki limit tokenów obejmuje również tokeny rozumowania, dlatego w tych krótkich ćwiczeniach wyłączamy rozumowanie, aby pozostawić miejsce na widoczny wynik.

## Zadanie

W tym zadaniu możesz wybrać, co chcesz zbudować.

Oto kilka propozycji:

- Ulepsz aplikację do generowania przepisów. Poeksperymentuj z wartościami temperatury i promptami, aby zobaczyć, co uda Ci się uzyskać.
- Zbuduj aplikację „kumpel do nauki”. Powinna odpowiadać na pytania dotyczące danego tematu, na przykład Pythona. Możesz użyć promptów takich jak „Czym jest określone zagadnienie w Pythonie?” albo poprosić o pokazanie kodu dotyczącego danego zagadnienia.
- Bot historyczny — ożyw historię, każ botowi odgrywać wybraną postać historyczną i zadawaj mu pytania o jej życie i czasy, w których żyła.

## Rozwiązanie

### Kumpel do nauki

Poniżej znajdziesz przykładowy prompt. Zobacz, jak możesz go wykorzystać i dostosować do swoich potrzeb.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Bot historyczny

Oto kilka promptów, których możesz użyć:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Sprawdź swoją wiedzę

Jak działa parametr temperatury?

1. Określa, jak losowy jest wynik.
1. Określa, jak długa jest odpowiedź.
1. Określa, ile tokenów jest używanych.

## 🚀 Wyzwanie

Wykonując zadanie, poeksperymentuj z temperaturą: ustaw ją na 0, 0,5 i 1. Pamiętaj, że wartość 0 oznacza najmniejsze zróżnicowanie, a 1 — największe. Która wartość najlepiej sprawdza się w Twojej aplikacji?

## Świetna robota! Kontynuuj naukę

Po ukończeniu tej lekcji zapoznaj się z naszą [kolekcją materiałów edukacyjnych o generatywnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) i dalej poszerzaj swoją wiedzę o generatywnej AI!

Przejdź do lekcji 7, w której przyjrzymy się temu, jak [budować aplikacje czatu](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->