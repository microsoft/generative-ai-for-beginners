# Textgenerierungsanwendungen erstellen

[![Textgenerierungsanwendungen erstellen](../../../translated_images/de/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Klicken Sie auf das Bild oben, um das Video zu dieser Lektion anzusehen)_

Sie haben in diesem Lehrplan bereits grundlegende Konzepte wie Prompts und sogar eine ganze Disziplin namens „Prompt Engineering“ kennengelernt. Viele Tools, mit denen Sie interagieren können, darunter ChatGPT, Office 365 und Microsoft Power Platform, unterstützen Sie dabei, mithilfe von Prompts Aufgaben zu erledigen.

Um eine solche Funktion in eine App einzubauen, müssen Sie Konzepte wie Prompts und Completions verstehen und eine Bibliothek auswählen. Genau das lernen Sie in diesem Kapitel.

## Einführung

In diesem Kapitel werden Sie:

- Die Bibliothek openai und ihre grundlegenden Konzepte kennenlernen.
- Eine Textgenerierungsanwendung mit openai erstellen.
- Verstehen, wie Sie Konzepte wie Prompt, Temperature und Tokens zum Erstellen einer Textgenerierungsanwendung nutzen.

## Lernziele

Am Ende dieser Lektion können Sie:

- Erklären, was eine Textgenerierungsanwendung ist.
- Eine Textgenerierungsanwendung mit openai erstellen.
- Ihre App so konfigurieren, dass sie mehr oder weniger Tokens verwendet, und die Temperature für eine abwechslungsreiche Ausgabe ändern.

## Was ist eine Textgenerierungsanwendung?

Wenn Sie eine App erstellen, hat sie normalerweise eine Schnittstelle wie eine der folgenden:

- Befehlsbasiert. Konsolenanwendungen sind typische Apps, in denen Sie einen Befehl eingeben, der eine Aufgabe ausführt. Zum Beispiel ist `git` eine befehlsbasierte App.
- Benutzeroberfläche (UI). Manche Apps haben grafische Benutzeroberflächen (GUIs) , auf denen Sie Schaltflächen anklicken, Text eingeben, Optionen auswählen und vieles mehr können.

### Konsolen- und UI-Apps sind begrenzt

Vergleichen Sie dies mit einer befehlsbasierten App, in die Sie einen Befehl eingeben:

- **Sie ist begrenzt**. Sie können nicht einfach einen beliebigen Befehl eingeben, sondern nur diejenigen, die die App unterstützt.
- **Sprachspezifisch**. Manche Apps unterstützen viele Sprachen, aber standardmäßig wird eine App für eine bestimmte Sprache entwickelt, auch wenn sich weitere Sprachen hinzufügen lassen.

### Vorteile von Textgenerierungsanwendungen

Wie unterscheidet sich also eine Textgenerierungsanwendung?

In einer Textgenerierungsanwendung sind Sie flexibler: Sie sind nicht auf eine Reihe von Befehlen oder eine bestimmte Eingabesprache beschränkt. Stattdessen können Sie in natürlicher Sprache mit der App interagieren. Ein weiterer Vorteil besteht darin, dass Sie bereits mit einer Datenquelle interagieren, die anhand eines umfangreichen Informationskorpus trainiert wurde, während eine herkömmliche App möglicherweise auf den Inhalt einer Datenbank beschränkt ist.

### Was kann ich mit einer Textgenerierungsanwendung erstellen?

Sie können viele verschiedene Dinge erstellen. Zum Beispiel:

- **Einen Chatbot**. Ein Chatbot, der Fragen zu Themen wie Ihrem Unternehmen und seinen Produkten beantwortet, könnte sich gut eignen.
- **Einen Helfer**. LLMs eignen sich hervorragend für Aufgaben wie das Zusammenfassen von Texten, das Gewinnen von Erkenntnissen aus Texten und das Erstellen von Texten wie Lebensläufen.
- **Einen Codeassistenten**. Je nach verwendetem Sprachmodell können Sie einen Codeassistenten erstellen, der Sie beim Schreiben von Code unterstützt. Sie können beispielsweise ein Produkt wie GitHub Copilot oder auch ChatGPT als Hilfe verwenden.

## Wie fange ich an?

Sie müssen eine Möglichkeit finden, ein LLM zu integrieren. Üblicherweise gibt es dafür zwei Ansätze:

- Eine API verwenden. Dabei erstellen Sie Webanfragen mit Ihrem Prompt und erhalten generierten Text zurück.
- Eine Bibliothek verwenden. Bibliotheken kapseln die API-Aufrufe und erleichtern deren Verwendung.

Für Microsoft Foundry befolgen Sie vor der Bereitstellung die Anleitung zur [Einrichtung von Anbieter und Lebenszyklus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
. Das [eigenständige Python-Beispiel](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
unterstützt entweder einen zulässigen Ressourcenschlüssel oder [die schlüssellose Authentifizierung mit Microsoft Entra ID](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Diese Umstellung der Authentifizierung gilt nur für dieses Skript; die Notebooks und
TypeScript-Beispiele behalten ihre dokumentierte schlüsselbasierte Einrichtung bei.

## Bibliotheken/SDKs

Es gibt einige bekannte Bibliotheken für die Arbeit mit LLMs, zum Beispiel:

- **openai**, diese Bibliothek erleichtert die Verbindung mit Ihrem Modell und das Senden von Prompts.

Daneben gibt es Bibliotheken, die auf einer höheren Ebene arbeiten, zum Beispiel:

- **Langchain**. Langchain ist weithin bekannt und unterstützt Python.
- **Semantic Kernel**. Semantic Kernel ist eine Bibliothek von Microsoft, die die Sprachen C#, Python und Java unterstützt.

## Erste App mit openai

Sehen wir uns an, wie wir unsere erste App erstellen, welche Bibliotheken wir benötigen, wie viel dafür erforderlich ist und so weiter.

### openai installieren

Es gibt viele Bibliotheken für die Interaktion mit OpenAI oder Azure OpenAI. Auch zahlreiche Programmiersprachen wie C#, Python, JavaScript, Java und weitere stehen zur Auswahl. Wir haben uns für die Python-Bibliothek `openai` entschieden und verwenden daher `pip` , um sie zu installieren.

```bash
pip install openai
```

### Eine Ressource erstellen

Sie müssen die folgenden Schritte ausführen:

- Erstellen Sie ein Konto bei Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Erhalten Sie Zugriff auf Azure OpenAI. Gehen Sie zu [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) und beantragen Sie den Zugriff.

  > [!NOTE]
  > Zum Zeitpunkt der Erstellung dieses Textes müssen Sie den Zugriff auf Azure OpenAI beantragen.

- Installieren Sie Python <https://www.python.org/>
- Erstellen Sie eine Azure OpenAI Service-Ressource. In dieser Anleitung erfahren Sie, wie Sie [eine Ressource erstellen](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API-Schlüssel und Endpunkt finden

Nun müssen Sie Ihrer `openai` -Bibliothek mitteilen, welchen API-Schlüssel sie verwenden soll. Um Ihren API-Schlüssel zu finden, gehen Sie zum Abschnitt „Keys and Endpoint“ Ihrer Azure OpenAI-Ressource und kopieren Sie den Wert von „Key 1“.

![Ressourcenbereich „Keys and Endpoint“ im Azure-Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Nachdem Sie diese Informationen kopiert haben, weisen wir die Bibliotheken an, sie zu verwenden.

> [!NOTE]
> Es empfiehlt sich, Ihren API-Schlüssel getrennt von Ihrem Code zu halten. Dazu können Sie Umgebungsvariablen verwenden.
>
> - Setzen Sie die Umgebungsvariable `OPENAI_API_KEY` auf Ihren API-Schlüssel.
>   `export OPENAI_API_KEY='sk-...'`

### Azure-Konfiguration einrichten

Wenn Sie Azure OpenAI verwenden (jetzt Teil von Microsoft Foundry), richten Sie die Konfiguration wie folgt ein. Wir verwenden den Standardclient `OpenAI` , der auf den Azure OpenAI-Endpunkt `/openai/v1/` verweist. Dieser funktioniert mit der Responses API und benötigt keine `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Oben legen wir Folgendes fest:

- `api_key`: Dies ist Ihr API-Schlüssel, den Sie im Azure-Portal oder im Microsoft Foundry-Portal finden.
- `base_url`: Dies ist der Endpunkt Ihrer Foundry-Ressource mit angehängtem `/openai/v1/` . Der stabile v1-Endpunkt funktioniert sowohl mit OpenAI als auch mit Azure OpenAI, ohne dass eine Verwaltung von `api_version` erforderlich ist.

> [!NOTE] > `os.environ` liest Umgebungsvariablen. Sie können es verwenden, um Umgebungsvariablen wie `AZURE_OPENAI_API_KEY` und `AZURE_OPENAI_ENDPOINT`zu lesen. Setzen Sie diese Umgebungsvariablen in Ihrem Terminal oder mithilfe einer Bibliothek wie `dotenv`.

## Text generieren

Um Text zu generieren, verwenden Sie die Responses API über die Methode `responses.create` . Hier ein Beispiel:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Im obigen Code erstellen wir eine Antwort und übergeben das Modell, das wir verwenden möchten, sowie den Prompt. Anschließend geben wir den generierten Text aus über `response.output_text`.

### Mehrstufige Unterhaltungen

Die Responses API eignet sich sowohl für die Textgenerierung in einem einzelnen Schritt als auch für Chatbots mit mehrstufigen Unterhaltungen. Dazu übergeben Sie eine Liste von Nachrichten in `input` , um eine Unterhaltung aufzubauen:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Mehr zu dieser Funktion erfahren Sie in einem späteren Kapitel.

## Übung – Ihre erste Textgenerierungsanwendung

Nachdem wir gelernt haben, wie man openai einrichtet und konfiguriert, ist es an der Zeit, Ihre erste Textgenerierungsanwendung zu erstellen. Befolgen Sie dazu diese Schritte:

1. Erstellen Sie eine virtuelle Umgebung und installieren Sie openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Wenn Sie Windows verwenden, geben Sie `venv\Scripts\activate` ein anstelle von `source venv/bin/activate`.

   > [!NOTE]
   > Suchen Sie Ihren Azure OpenAI-Schlüssel, indem Sie zu [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) gehen, nach `Open AI` suchen, dann `Open AI resource` und anschließend `Keys and Endpoint` auswählen und den Wert von `Key 1` kopieren.

1. Erstellen Sie eine Datei _app.py_ und fügen Sie den folgenden Code ein:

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
   > Wenn Sie OpenAI direkt verwenden (nicht Azure), verwenden Sie `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ohne `base_url`) und übergeben Sie einen Modellnamen wie `gpt-6-luna` anstelle eines Bereitstellungsnamens. Beachten Sie die [anbieterspezifische Lebenszyklusübersicht](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure und direktes OpenAI haben unterschiedliche Zeitpläne.

   Sie sollten eine Ausgabe wie die folgende sehen:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Verschiedene Arten von Prompts für unterschiedliche Aufgaben

Sie haben nun gesehen, wie Sie mit einem Prompt Text generieren. Sie haben sogar ein laufendes Programm, das Sie anpassen können, um verschiedene Arten von Text zu generieren.

Prompts können für alle möglichen Aufgaben verwendet werden. Zum Beispiel:

- **Eine Textart generieren**. Sie können beispielsweise ein Gedicht, Fragen für ein Quiz und vieles mehr generieren.
- **Informationen suchen**. Sie können Prompts verwenden, um nach Informationen zu suchen, zum Beispiel: „Was bedeutet CORS in der Webentwicklung?“
- **Code generieren**. Sie können Prompts zum Generieren von Code verwenden, beispielsweise um einen regulären Ausdruck zur Validierung von E-Mail-Adressen zu entwickeln. Oder warum nicht gleich ein ganzes Programm wie eine Web-App generieren?

## Ein praxisnäheres Beispiel: ein Rezeptgenerator

Stellen Sie sich vor, Sie haben Zutaten zu Hause und möchten etwas kochen. Dafür benötigen Sie ein Rezept. Sie können mithilfe einer Suchmaschine nach Rezepten suchen oder ein LLM dafür verwenden.

Sie könnten beispielsweise folgenden Prompt schreiben:

> „Zeige mir 5 Rezepte für ein Gericht mit den folgenden Zutaten: Hähnchen, Kartoffeln und Karotten. Liste für jedes Rezept alle verwendeten Zutaten auf.“

Auf den obigen Prompt könnten Sie eine Antwort erhalten, die etwa so aussieht:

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

Dieses Ergebnis ist großartig: Ich weiß, was ich kochen kann. An dieser Stelle wären folgende Verbesserungen nützlich:

- Zutaten herausfiltern, die ich nicht mag oder gegen die ich allergisch bin.
- Eine Einkaufsliste erstellen, falls ich nicht alle Zutaten zu Hause habe.

Für diese Fälle fügen wir einen weiteren Prompt hinzu:

> „Bitte entferne Rezepte mit Knoblauch, da ich allergisch bin, und ersetze ihn durch etwas anderes. Erstelle außerdem eine Einkaufsliste für die Rezepte und berücksichtige dabei, dass ich bereits Hähnchen, Kartoffeln und Karotten zu Hause habe.“

Nun erhalten Sie ein neues Ergebnis:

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

Das sind Ihre fünf Rezepte ohne Knoblauch. Außerdem haben Sie eine Einkaufsliste, die berücksichtigt, was Sie bereits zu Hause haben.

## Übung – einen Rezeptgenerator erstellen

Nachdem wir ein Szenario durchgespielt haben, schreiben wir passenden Code dafür. Befolgen Sie dazu diese Schritte:

1. Verwenden Sie die vorhandene Datei _app.py_ als Ausgangspunkt
1. Suchen Sie die Variable `prompt` und ändern Sie ihren Code wie folgt:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Wenn Sie den Code nun ausführen, sollten Sie eine ähnliche Ausgabe sehen:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > HINWEIS: Ihr LLM ist nicht deterministisch. Daher erhalten Sie möglicherweise bei jeder Ausführung des Programms unterschiedliche Ergebnisse.

   Sehen wir uns nun an, wie wir das verbessern können. Dazu soll der Code flexibel sein, sodass die Zutaten und die Anzahl der Rezepte angepasst und geändert werden können.

1. Ändern wir den Code wie folgt:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Ein Testlauf des Codes könnte so aussehen:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Durch Hinzufügen eines Filters und einer Einkaufsliste verbessern

Wir haben nun eine funktionierende App, die Rezepte erstellen kann. Sie ist flexibel, da sie sowohl die Anzahl der Rezepte als auch die verwendeten Zutaten aus Benutzereingaben bezieht.

Um sie weiter zu verbessern, möchten wir Folgendes hinzufügen:

- **Zutaten herausfiltern**. Wir möchten Zutaten herausfiltern können, die wir nicht mögen oder gegen die wir allergisch sind. Dazu können wir unseren vorhandenen Prompt bearbeiten und am Ende eine Filterbedingung hinzufügen:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Oben fügen wir `{filter}` am Ende des Prompts hinzu und erfassen außerdem den Filterwert des Benutzers.

  Eine Beispieleingabe bei der Ausführung des Programms kann nun so aussehen:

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

  Wie Sie sehen, wurden alle Rezepte mit Milch herausgefiltert. Bei einer Laktoseintoleranz möchten Sie möglicherweise auch Rezepte mit Käse herausfiltern. Deshalb müssen Sie Ihre Angaben präzise formulieren.

- **Eine Einkaufsliste erstellen**. Wir möchten eine Einkaufsliste erstellen und dabei berücksichtigen, was wir bereits zu Hause haben.

  Für diese Funktion könnten wir versuchen, alles mit einem einzigen Prompt zu lösen, oder die Aufgabe auf zwei Prompts aufteilen. Probieren wir den zweiten Ansatz. Wir schlagen vor, einen weiteren Prompt hinzuzufügen. Damit das funktioniert, müssen wir dem zweiten Prompt das Ergebnis des ersten als Kontext hinzufügen.

  Suchen Sie im Code die Stelle, an der das Ergebnis des ersten Prompts ausgegeben wird, und fügen Sie darunter den folgenden Code hinzu:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Beachten Sie Folgendes:

  1. Wir erstellen einen neuen Prompt, indem wir das Ergebnis des ersten Prompts zum neuen Prompt hinzufügen:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Wir stellen eine neue Anfrage, berücksichtigen dabei aber auch die Anzahl der Tokens, nach denen wir im ersten Prompt gefragt haben. Deshalb geben wir diesmal an, dass `max_output_tokens` 1200 beträgt.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Wenn wir diesen Code ausprobieren, erhalten wir nun folgende Ausgabe:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Verbessere dein Setup

Bisher haben wir Code, der funktioniert, aber es gibt einige Anpassungen, mit denen wir die Dinge weiter verbessern können. Folgendes sollten wir tun:

- **Geheimnisse vom Code trennen**, wie etwa den API-Schlüssel. Geheimnisse gehören nicht in den Code und sollten sicher aufbewahrt werden. Um Geheimnisse vom Code zu trennen, können wir Umgebungsvariablen und Bibliotheken wie `python-dotenv` verwenden, um sie aus einer Datei zu laden. So könnte das im Code aussehen:

  1. Erstelle eine `.env` Datei mit folgendem Inhalt:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Beachte: Für Azure OpenAI in Microsoft Foundry musst du stattdessen die folgenden Umgebungsvariablen festlegen:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     Im Code würdest du die Umgebungsvariablen folgendermaßen laden:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Ein Wort zur Anzahl der Tokens**. Wir sollten uns überlegen, wie viele Tokens wir generieren müssen, um den gewünschten Text zu erhalten. Tokens kosten Geld. Deshalb sollten wir nach Möglichkeit sparsam mit der Anzahl der verwendeten Tokens umgehen. Können wir den Prompt zum Beispiel so formulieren, dass wir weniger Tokens benötigen?

  Um die Anzahl der verwendeten Tokens zu ändern, kannst du den `max_output_tokens` Parameter verwenden. Wenn du zum Beispiel 100 Tokens verwenden möchtest, würdest du Folgendes tun:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Mit der Temperatur experimentieren**. Die Temperatur haben wir bisher noch nicht erwähnt, sie ist aber ein wichtiger Faktor dafür, wie sich unser Programm verhält. Je höher der Temperaturwert, desto zufälliger ist die Ausgabe. Umgekehrt gilt: Je niedriger der Temperaturwert, desto vorhersagbarer ist die Ausgabe. Überlege dir, ob deine Ausgabe variieren soll oder nicht.

  Um die Temperatur zu ändern, kannst du den `temperature` Parameter verwenden. Wenn du zum Beispiel eine Temperatur von 0,5 verwenden möchtest, würdest du Folgendes tun:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Beachte: Je näher der Wert an 1,0 liegt, desto vielfältiger ist die Ausgabe.

- **Das Sampling hängt vom Modell und den Reasoning-Einstellungen ab**. In diesen Beispielen wird `gpt-6-luna` mit deaktiviertem Reasoning verwendet. Die `githubmodels-*` Notebooks zur Temperatur und das JavaScript-Beispiel verwenden Chat Completions. Daher setzen sie stattdessen `reasoning_effort="none"` und `max_completion_tokens` fest. Behalte diese Einstellung bei, wenn du Temperaturen vergleichst. Ältere `gpt-5-mini` Beispiele unterstützten diese Sampling-Steuerungen nicht, und die zuvor gehostete Llama-Option wird vor unserem Stichtag für die Überprüfung eingestellt. Verwende für ein Modell mit aktiviertem Reasoning Folgendes:
  - **Prompt Engineering** – klare Anweisungen, Beispiele und strukturierte Ausgaben (siehe Lektion [04 – Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) übernehmen die Aufgaben, für die früher Sampling-Regler verwendet wurden.
  - **Reasoning-Steuerungen** – Parameter wie der Reasoning-Aufwand und die/Ausführlichkeit wägen die Tiefe des Reasonings gegen Latenz und Kosten ab.

  Sieh dir die [Hinweise zu GPT-6-Parametern](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) und die [Unterstützung von Reasoning in Azure](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) an, bevor du das Modell wechselst. Ein reasoningfähiges Modell akzeptiert nicht automatisch Sampling-Steuerungen. Eine niedrige Token-Obergrenze umfasst auch Reasoning-Tokens. Deshalb wird Reasoning in diesen kurzen Übungen deaktiviert, damit genügend Platz für sichtbare Ausgaben bleibt.

## Aufgabe

Für diese Aufgabe kannst du selbst entscheiden, was du entwickeln möchtest.

Hier sind einige Vorschläge:

- Passe die App zum Generieren von Rezepten weiter an und verbessere sie. Probiere verschiedene Temperaturwerte und Prompts aus, um zu sehen, was du damit erreichen kannst.
- Entwickle einen „Lernbegleiter“. Diese App sollte Fragen zu einem Thema beantworten können, zum Beispiel zu Python. Du könntest Prompts verwenden wie „Was ist ein bestimmtes Thema in Python?“ oder die App auffordern, Code zu einem bestimmten Thema zu zeigen.
- Ein Geschichts-Bot: Erwecke Geschichte zum Leben, indem du den Bot anweist, eine bestimmte historische Persönlichkeit darzustellen, und ihn zu ihrem Leben und ihrer Zeit befragst.

## Lösung

### Lernbegleiter

Unten findest du einen Beispiel-Prompt. Sieh dir an, wie du ihn verwenden und nach deinen Wünschen anpassen kannst.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Geschichts-Bot

Hier sind einige Prompts, die du verwenden könntest:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Wissensüberprüfung

Was bewirkt das Konzept der Temperatur?

1. Sie steuert, wie zufällig die Ausgabe ist.
1. Sie steuert, wie lang die Antwort ist.
1. Sie steuert, wie viele Tokens verwendet werden.

## 🚀 Herausforderung

Wenn du an der Aufgabe arbeitest, variiere die Temperatur und probiere die Werte 0, 0,5 und 1 aus. Denk daran: 0 sorgt für die geringste und 1 für die größte Variation. Welcher Wert eignet sich am besten für deine App?

## Gute Arbeit! Setze dein Lernen fort

Nachdem du diese Lektion abgeschlossen hast, sieh dir unsere [Sammlung zum Lernen generativer KI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) an, um dein Wissen über generative KI weiter auszubauen!

Mach weiter mit Lektion 7. Dort sehen wir uns an, wie man [Chat-Anwendungen entwickelt](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->