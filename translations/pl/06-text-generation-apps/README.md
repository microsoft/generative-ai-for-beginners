# Tworzenie aplikacji do generowania tekstu

[![Tworzenie aplikacji do generowania tekstu](../../../translated_images/pl/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Kliknij obraz powyżej, aby obejrzeć wideo z tej lekcji)_

W ramach tego kursu poznano już podstawowe zagadnienia, takie jak prompty, a nawet całą dziedzinę zwaną „inżynierią promptów”. Wiele narzędzi, z którymi można wchodzić w interakcje, takich jak ChatGPT, Office 365, Microsoft Power Platform i inne, umożliwia wykonywanie zadań za pomocą promptów.

Aby dodać takie rozwiązanie do aplikacji, trzeba zrozumieć pojęcia takie jak prompty i uzupełnienia oraz wybrać bibliotekę, z której będzie się korzystać. Tego właśnie nauczysz się w tym rozdziale.

## Wprowadzenie

W tym rozdziale:

- Poznasz bibliotekę openai i jej podstawowe pojęcia.
- Stworzysz aplikację do generowania tekstu przy użyciu openai.
- Dowiesz się, jak korzystać z pojęć takich jak prompt, temperatura i tokeny, aby tworzyć aplikację do generowania tekstu.

## Cele nauki

Po zakończeniu tej lekcji będziesz umieć:

- Wyjaśnić, czym jest aplikacja do generowania tekstu.
- Stworzyć aplikację do generowania tekstu przy użyciu openai.
- Skonfigurować aplikację tak, aby używała większej lub mniejszej liczby tokenów, a także zmienić temperaturę, by uzyskać zróżnicowane wyniki.

## Czym jest aplikacja do generowania tekstu?

Zazwyczaj aplikacja ma jakiś rodzaj interfejsu, na przykład:

- Oparta na poleceniach. Aplikacje konsolowe to typowe aplikacje, w których wpisuje się polecenie, a program wykonuje zadanie. Na przykład `git` to aplikacja oparta na poleceniach.
- Interfejs użytkownika (UI). Niektóre aplikacje mają graficzne interfejsy użytkownika (GUI), w których klika się przyciski, wpisuje tekst, wybiera opcje i wykonuje inne czynności.

### Ograniczenia aplikacji konsolowych i z interfejsem użytkownika

Porównajmy to z aplikacją opartą na poleceniach, w której wpisuje się polecenie:

- **Jest ograniczona**. Nie można wpisać dowolnego polecenia, tylko te obsługiwane przez aplikację.
- **Zależna od języka**. Niektóre aplikacje obsługują wiele języków, ale domyślnie aplikacja jest tworzona dla określonego języka, nawet jeśli można dodać obsługę kolejnych języków.

### Zalety aplikacji do generowania tekstu

Czym zatem różni się aplikacja do generowania tekstu?

Aplikacja do generowania tekstu zapewnia większą elastyczność — nie ogranicza Cię zestaw poleceń ani określony język wprowadzania danych. Zamiast tego możesz używać języka naturalnego do interakcji z aplikacją. Kolejną zaletą jest to, że korzystasz już ze źródła danych wytrenowanego na ogromnym zbiorze informacji, podczas gdy tradycyjna aplikacja może być ograniczona do zawartości bazy danych.

### Co można zbudować za pomocą aplikacji do generowania tekstu?

Można zbudować wiele różnych rzeczy. Na przykład:

- **Chatbota**. Chatbot odpowiadający na pytania dotyczące różnych tematów, takich jak Twoja firma i jej produkty, może być dobrym rozwiązaniem.
- **Asystenta**. LLM-y świetnie sprawdzają się w takich zadaniach jak streszczanie tekstu, uzyskiwanie informacji z tekstu, tworzenie tekstów takich jak życiorysy i nie tylko.
- **Asystenta programowania**. W zależności od używanego modelu językowego można stworzyć asystenta programowania, który pomaga pisać kod. Można na przykład używać produktów takich jak GitHub Copilot i ChatGPT, aby pomagały w pisaniu kodu.

## Jak zacząć?

Trzeba znaleźć sposób na integrację z LLM, co zazwyczaj wiąże się z jednym z dwóch poniższych podejść:

- Użycie interfejsu API. Tworzysz żądania internetowe zawierające prompt i otrzymujesz wygenerowany tekst.
- Użycie biblioteki. Biblioteki pomagają enkapsulować wywołania API i ułatwiają korzystanie z nich.

## Biblioteki/SDK

Istnieje kilka znanych bibliotek do pracy z LLM-ami, takich jak:

- **openai** — ta biblioteka ułatwia łączenie się z modelem i wysyłanie promptów.

Istnieją też biblioteki działające na wyższym poziomie, takie jak:

- **Langchain**. Langchain jest dobrze znany i obsługuje język Python.
- **Semantic Kernel**. Semantic Kernel to biblioteka firmy Microsoft obsługująca języki C#, Python i Java.

## Pierwsza aplikacja z użyciem openai

Zobaczmy, jak stworzyć pierwszą aplikację, jakich bibliotek potrzebujemy, ile pracy to wymaga i tak dalej.

### Instalacja openai

Istnieje wiele bibliotek do interakcji z OpenAI lub Azure OpenAI. Można też używać wielu języków programowania, takich jak C#, Python, JavaScript, Java i inne. Wybraliśmy bibliotekę Python `openai`, więc zainstalujemy ją za pomocą `pip`.

```bash
pip install openai
```

### Tworzenie zasobu

Wykonaj następujące kroki:

- Utwórz konto na platformie Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Uzyskaj dostęp do Azure OpenAI. Przejdź do [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) i złóż wniosek o dostęp.

  > [!NOTE]
  > W chwili pisania tego tekstu trzeba złożyć wniosek o dostęp do Azure OpenAI.

- Zainstaluj język Python <https://www.python.org/>
- Utwórz zasób Azure OpenAI Service. Instrukcje tworzenia zasobu znajdziesz w tym przewodniku: [tworzenie zasobu](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Znajdowanie klucza API i punktu końcowego

Na tym etapie trzeba wskazać bibliotece `openai`, którego klucza API ma używać. Aby znaleźć klucz API, przejdź do sekcji „Keys and Endpoint” zasobu Azure OpenAI i skopiuj wartość „Key 1”.

![Panel Keys and Endpoint zasobu w witrynie Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Po skopiowaniu tych informacji poinstruujmy biblioteki, aby z nich korzystały.

> [!NOTE]
> Warto oddzielić klucz API od kodu. Można to zrobić za pomocą zmiennych środowiskowych.
>
> - Ustaw zmienną środowiskową `OPENAI_API_KEY` na wartość klucza API.
>   `export OPENAI_API_KEY='sk-...'`

### Konfigurowanie platformy Azure

Jeśli używasz Azure OpenAI (obecnie części Microsoft Foundry), konfigurację ustawisz w następujący sposób. Używamy standardowego klienta `OpenAI` wskazującego na punkt końcowy Azure OpenAI `/openai/v1/`, który współpracuje z interfejsem Responses API i nie wymaga `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Powyżej ustawiamy następujące elementy:

- `api_key` — to klucz API dostępny w witrynie Azure Portal lub Microsoft Foundry.
- `base_url` — to punkt końcowy zasobu Foundry z dodanym `/openai/v1/`. Stabilny punkt końcowy v1 działa zarówno z OpenAI, jak i Azure OpenAI, bez zarządzania `api_version`.

> [!NOTE] > `os.environ` odczytuje zmienne środowiskowe. Można go użyć do odczytywania takich zmiennych jak `AZURE_OPENAI_API_KEY` i `AZURE_OPENAI_ENDPOINT`. Ustaw te zmienne środowiskowe w terminalu lub za pomocą biblioteki takiej jak `dotenv`.

## Generowanie tekstu

Tekst generuje się za pomocą interfejsu Responses API i metody `responses.create`. Oto przykład:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

W powyższym kodzie tworzymy odpowiedź i przekazujemy model, którego chcemy użyć, oraz prompt. Następnie wyświetlamy wygenerowany tekst za pomocą `response.output_text`.

### Rozmowy wieloturowe

Interfejs Responses API doskonale nadaje się zarówno do generowania tekstu w jednej turze, jak i do tworzenia chatbotów prowadzących rozmowy wieloturowe — aby zbudować rozmowę, przekazujesz listę wiadomości w `input`:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Więcej informacji o tej funkcji znajdziesz w jednym z kolejnych rozdziałów.

## Ćwiczenie — pierwsza aplikacja do generowania tekstu

Wiemy już, jak skonfigurować openai, więc pora stworzyć pierwszą aplikację do generowania tekstu. Wykonaj następujące kroki:

1. Utwórz środowisko wirtualne i zainstaluj openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Jeśli używasz systemu Windows, wpisz `venv\Scripts\activate` zamiast `source venv/bin/activate`.

   > [!NOTE]
   > Znajdź klucz Azure OpenAI, przechodząc do [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst), wyszukując `Open AI`, wybierając `Open AI resource`, a następnie `Keys and Endpoint` i kopiując wartość `Key 1`.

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
   > Jeśli używasz zwykłego OpenAI (a nie Azure), użyj `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (bez `base_url`) i podaj nazwę modelu, taką jak `gpt-5-mini`, zamiast nazwy wdrożenia.

   Powinien pojawić się wynik podobny do poniższego:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Różne rodzaje promptów do różnych zadań

Wiesz już, jak generować tekst za pomocą promptu. Masz też działający program, który możesz modyfikować i zmieniać, aby generować różne rodzaje tekstu.

Prompty można wykorzystywać do rozmaitych zadań. Na przykład:

- **Generowanie określonego rodzaju tekstu**. Można na przykład wygenerować wiersz, pytania do quizu itp.
- **Wyszukiwanie informacji**. Można używać promptów do wyszukiwania informacji, na przykład: „Co oznacza CORS w tworzeniu aplikacji internetowych?”.
- **Generowanie kodu**. Można używać promptów do generowania kodu, na przykład do utworzenia wyrażenia regularnego służącego do sprawdzania poprawności adresów e-mail, a nawet do wygenerowania całego programu, takiego jak aplikacja internetowa.

## Bardziej praktyczny przykład: generator przepisów

Wyobraź sobie, że masz w domu składniki i chcesz coś ugotować. Potrzebujesz do tego przepisu. Przepisów można szukać za pomocą wyszukiwarki albo użyć do tego LLM.

Możesz napisać prompt, na przykład taki:

> „Pokaż mi 5 przepisów na danie z następujących składników: kurczak, ziemniaki i marchew. Wymień wszystkie składniki użyte w każdym przepisie”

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

To świetny wynik — wiem, co ugotować. Na tym etapie przydatne mogą być następujące ulepszenia:

- Odfiltrowanie składników, których nie lubię lub na które mam alergię.
- Przygotowanie listy zakupów na wypadek, gdybym nie miał wszystkich składników w domu.

W powyższych przypadkach dodajmy kolejny prompt:

> „Usuń przepisy zawierające czosnek, ponieważ mam na niego alergię, i zastąp go czymś innym. Przygotuj też listę zakupów dla tych przepisów, uwzględniając, że mam już w domu kurczaka, ziemniaki i marchew”.

Otrzymujemy teraz nowy wynik, a mianowicie:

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

Oto pięć przepisów, w których nie ma czosnku, oraz lista zakupów uwzględniająca to, co masz już w domu.

## Ćwiczenie — stwórz generator przepisów

Przeanalizowaliśmy już przykładowy scenariusz. Napiszmy teraz kod, który go odtworzy. Wykonaj następujące kroki:

1. Jako punktu wyjścia użyj istniejącego pliku _app.py_.
1. Znajdź zmienną `prompt` i zmień jej kod na następujący:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Po uruchomieniu kodu powinien pojawić się wynik podobny do tego:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > UWAGA: Twój LLM jest niedeterministyczny, więc za każdym uruchomieniem programu możesz otrzymać inny wynik.

   Świetnie, zobaczmy, jak możemy to ulepszyć. Chcemy, aby kod był elastyczny, tak by można było zmieniać składniki i liczbę przepisów.

1. Zmieńmy kod w następujący sposób:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Uruchomienie testowe tego kodu może wyglądać tak:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Ulepszenie przez dodanie filtra i listy zakupów

Mamy teraz działającą aplikację, która potrafi generować przepisy i jest elastyczna, ponieważ korzysta z danych wprowadzanych przez użytkownika — zarówno liczby przepisów, jak i użytych składników.

Aby ją jeszcze bardziej ulepszyć, chcemy dodać następujące funkcje:

- **Filtrowanie składników**. Chcemy mieć możliwość filtrowania składników, których nie lubimy lub na które mamy alergię. Aby to zrobić, możemy edytować istniejący prompt i dodać na jego końcu warunek filtrowania, na przykład taki:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Powyżej dodajemy `{filter}` na końcu promptu, a także pobieramy wartość filtra od użytkownika.

  Przykładowe dane wejściowe po uruchomieniu programu mogą teraz wyglądać tak:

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

  Jak widać, wszystkie przepisy zawierające mleko zostały odfiltrowane. Jeśli jednak nie tolerujesz laktozy, możesz chcieć odfiltrować również przepisy zawierające ser, więc trzeba jasno określić, czego należy unikać.

- **Tworzenie listy zakupów**. Chcemy utworzyć listę zakupów z uwzględnieniem tego, co mamy już w domu.

  Możemy spróbować rozwiązać wszystko za pomocą jednego promptu albo podzielić zadanie na dwa prompty. Wypróbujmy drugie podejście. Proponujemy tutaj dodanie kolejnego promptu, ale aby to zadziałało, musimy dodać wynik pierwszego promptu jako kontekst do drugiego.

  Znajdź w kodzie miejsce, w którym wyświetlany jest wynik pierwszego promptu, i dodaj poniższy kod:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Zwróć uwagę na następujące kwestie:

  1. Tworzymy nowy prompt, dodając do niego wynik pierwszego promptu:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  Wysyłamy nowe żądanie, uwzględniając też liczbę tokenów, o którą prosiliśmy w pierwszym prompcie, więc tym razem ustawiamy `max_output_tokens` na 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     Po uruchomieniu tego kodu otrzymujemy następujący wynik:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Ulepsz konfigurację

To, co mamy do tej pory, to działający kod, ale warto wprowadzić kilka poprawek, aby jeszcze bardziej go ulepszyć. Oto kilka rzeczy, które warto zrobić:

- **Oddzielenie sekretów od kodu**, takich jak klucz API. Sekrety nie powinny znajdować się w kodzie i należy przechowywać je w bezpiecznym miejscu. Aby oddzielić sekrety od kodu, możemy użyć zmiennych środowiskowych i bibliotek takich jak `python-dotenv`, które wczytują je z pliku. Oto jak mogłoby to wyglądać w kodzie:

  1. Utwórz plik `.env` o następującej zawartości:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Uwaga: w przypadku Azure OpenAI w Microsoft Foundry należy zamiast tego ustawić następujące zmienne środowiskowe:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     W kodzie zmienne środowiskowe wczytuje się w następujący sposób:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Kilka słów o długości tekstu w tokenach**. Warto zastanowić się, ilu tokenów potrzebujemy, aby wygenerować tekst, którego chcemy. Tokeny kosztują, dlatego w miarę możliwości starajmy się oszczędnie z nich korzystać. Na przykład, czy możemy sformułować prompt tak, aby użyć mniej tokenów?

  Aby zmienić liczbę używanych tokenów, możesz użyć parametru `max_output_tokens`. Na przykład, jeśli chcesz użyć 100 tokenów, zrób tak:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Eksperymentowanie z temperaturą**. Do tej pory nie wspominaliśmy o temperaturze, ale ma ona istotny wpływ na działanie naszego programu. Im wyższa wartość temperatury, tym bardziej losowy będzie wynik. I odwrotnie: im niższa wartość temperatury, tym bardziej przewidywalny będzie wynik. Zastanów się, czy chcesz, aby wyniki się różniły.

  Aby zmienić temperaturę, możesz użyć parametru `temperature`. Na przykład, jeśli chcesz ustawić temperaturę na 0.5, zrób tak:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Uwaga: im bliżej wartości 1.0, tym bardziej zróżnicowany będzie wynik.

- **Modele rozumujące nie używają `temperature`**. To ważna zmiana w 2026 roku. Obecne, nieprzestarzałe modele w Microsoft Foundry to **modele rozumujące** (rodzina GPT-5, seria o) — i **nie obsługują `temperature` ani `top_p`** (ani `max_tokens`; użyj `max_output_tokens`). Jeśli przekażesz `temperature` do `gpt-5-mini`, otrzymasz błąd „parameter not supported”. Aby więc wypróbować powyższy przykład z temperaturą, użyj modelu, który nadal obsługuje kontrolę próbkowania — na przykład otwartego modelu **Llama**, takiego jak `Llama-3.3-70B-Instruct` z [katalogu modeli Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), wywoływanego przez punkt końcowy Foundry Models / Azure AI Inference (tak samo jak w przykładach `githubmodels-*`). W przypadku modeli rozumujących, takich jak GPT-5, steruje się wynikami w inny sposób:
  - **Inżynieria promptów** — jasne instrukcje, przykłady i ustrukturyzowany wynik (zobacz lekcję [04 - Inżynieria promptów](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) zastępują ustawienia próbkowania.
  - **Kontrola rozumowania** — parametry takie jak poziom wysiłku włożonego w rozumowanie i jego szczegółowość pozwalają wyważyć głębię rozumowania, opóźnienie i koszt.

  Krótko mówiąc: `temperature`/`top_p` są nadal obsługiwane przez wiele modeli (Llama, Mistral, Phi i rodzinę GPT-4.x — choć GPT-4.x jest wycofywany), ale w przypadku modeli rozumujących, takich jak GPT-5, kierunek rozwoju prowadzi ku inżynierii promptów i kontroli rozumowania.

## Zadanie

W tym zadaniu możesz wybrać, co zbudujesz.

Oto kilka propozycji:

- Ulepsz aplikację do generowania przepisów. Poeksperymentuj z wartościami temperatury i promptami, aby sprawdzić, co uda Ci się osiągnąć.
- Zbuduj „pomocnika w nauce”. Ta aplikacja powinna umieć odpowiadać na pytania dotyczące danego tematu, na przykład języka Python. Możesz używać promptów takich jak „Czym jest [dany temat] w Pythonie?” albo prosić o pokazanie kodu dotyczącego danego zagadnienia itp.
- Bot historyczny: ożyw historię, instruując bota, by wcielił się w wybraną postać historyczną, a następnie zadaj mu pytania o jej życie i czasy, w których żyła.

## Rozwiązanie

### Pomocnik w nauce

Poniżej znajduje się przykładowy prompt początkowy. Sprawdź, jak możesz go wykorzystać i dostosować do swoich potrzeb.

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

Jaką funkcję pełni parametr temperatury?

1. Kontroluje, jak losowy jest wynik.
1. Kontroluje długość odpowiedzi.
1. Kontroluje liczbę użytych tokenów.

## 🚀 Wyzwanie

Podczas wykonywania zadania spróbuj zmieniać temperaturę: ustaw ją na 0, 0.5 i 1. Pamiętaj, że 0 oznacza najmniejsze zróżnicowanie, a 1 — największe. Która wartość najlepiej sprawdza się w Twojej aplikacji?

## Świetna robota! Kontynuuj naukę

Po ukończeniu tej lekcji zajrzyj do naszej [kolekcji materiałów do nauki generatywnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), aby dalej poszerzać swoją wiedzę na temat generatywnej AI!

Przejdź do lekcji 7, w której przyjrzymy się temu, jak [tworzyć aplikacje czatowe](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->