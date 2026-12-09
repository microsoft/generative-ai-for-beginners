# Anwendungen zur Textgenerierung erstellen

[![Anwendungen zur Textgenerierung erstellen](../../../translated_images/de/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Klicke auf das Bild oben, um das Video zu dieser Lektion anzusehen)_

Im Laufe dieses Lehrplans hast du bereits gesehen, dass es grundlegende Konzepte wie Prompts und sogar eine ganze Disziplin namens „Prompt Engineering“ gibt. Viele Tools, mit denen du interagieren kannst, wie ChatGPT, Office 365, Microsoft Power Platform und weitere, unterstützen dich dabei, mithilfe von Prompts etwas zu erledigen.

Um eine solche Erfahrung in eine App zu integrieren, musst du Konzepte wie Prompts und Vervollständigungen verstehen und eine Bibliothek auswählen, mit der du arbeiten möchtest. Genau das lernst du in diesem Kapitel.

## Einführung

In diesem Kapitel wirst du:

- etwas über die openai-Bibliothek und ihre grundlegenden Konzepte erfahren.
- eine Anwendung zur Textgenerierung mit openai erstellen.
- verstehen, wie du Konzepte wie Prompt, Temperatur und Token verwendest, um eine Anwendung zur Textgenerierung zu erstellen.

## Lernziele

Am Ende dieser Lektion wirst du Folgendes können:

- erklären, was eine Anwendung zur Textgenerierung ist.
- eine Anwendung zur Textgenerierung mit openai erstellen.
- deine App so konfigurieren, dass sie mehr oder weniger Token verwendet und außerdem die Temperatur ändern, um unterschiedliche Ausgaben zu erhalten.

## Was ist eine Anwendung zur Textgenerierung?

Normalerweise verfügt eine Anwendung, die du erstellst, über eine Art Schnittstelle wie die folgende:

- Befehlsbasiert. Konsolen-Apps sind typische Anwendungen, in denen du einen Befehl eingibst und damit eine Aufgabe ausführst. Zum Beispiel ist `git` eine befehlsbasierte App.
- Benutzeroberfläche (UI). Manche Apps haben grafische Benutzeroberflächen (GUIs), in denen du auf Schaltflächen klickst, Text eingibst, Optionen auswählst und vieles mehr.

### Konsolen- und UI-Apps sind eingeschränkt

Vergleiche das mit einer befehlsbasierten App, in die du einen Befehl eingibst:

- **Sie ist eingeschränkt**. Du kannst nicht einfach irgendeinen Befehl eingeben, sondern nur die von der App unterstützten Befehle.
- **Sprachspezifisch**. Manche Apps unterstützen viele Sprachen, aber standardmäßig ist die App für eine bestimmte Sprache entwickelt, auch wenn du die Unterstützung für weitere Sprachen hinzufügen kannst.

### Vorteile von Anwendungen zur Textgenerierung

Was unterscheidet also eine Anwendung zur Textgenerierung?

Bei einer Anwendung zur Textgenerierung bist du flexibler und nicht auf eine Reihe von Befehlen oder eine bestimmte Eingabesprache beschränkt. Stattdessen kannst du in natürlicher Sprache mit der App interagieren. Ein weiterer Vorteil ist, dass du bereits mit einer Datenquelle interagierst, die anhand eines umfangreichen Informationsbestands trainiert wurde, während eine herkömmliche App möglicherweise auf die Inhalte einer Datenbank beschränkt ist.

### Was kann ich mit einer Anwendung zur Textgenerierung erstellen?

Du kannst viele Dinge erstellen. Zum Beispiel:

- **Einen Chatbot**. Ein Chatbot, der Fragen zu Themen wie deinem Unternehmen und dessen Produkten beantwortet, könnte gut geeignet sein.
- **Ein Helfer**. LLMs eignen sich hervorragend für Dinge wie das Zusammenfassen von Text, das Gewinnen von Erkenntnissen aus Texten, das Erstellen von Texten wie Lebensläufen und vieles mehr.
- **Einen Programmierassistenten**. Je nach verwendetem Sprachmodell kannst du einen Programmierassistenten erstellen, der dir beim Schreiben von Code hilft. Du kannst beispielsweise ein Produkt wie GitHub Copilot sowie ChatGPT verwenden, um dich beim Schreiben von Code zu unterstützen.

## Wie kann ich loslegen?

Nun, du musst einen Weg finden, dich in ein LLM zu integrieren. Dazu gibt es normalerweise die folgenden beiden Ansätze:

- Eine API verwenden. Dabei erstellst du Webanforderungen mit deinem Prompt und erhältst generierten Text zurück.
- Eine Bibliothek verwenden. Bibliotheken kapseln die API-Aufrufe und erleichtern deren Verwendung.

## Bibliotheken/SDKs

Es gibt einige bekannte Bibliotheken für die Arbeit mit LLMs, wie zum Beispiel:

- **openai**. Diese Bibliothek erleichtert die Verbindung mit deinem Modell und das Senden von Prompts.

Außerdem gibt es Bibliotheken, die auf einer höheren Ebene arbeiten, wie zum Beispiel:

- **Langchain**. Langchain ist bekannt und unterstützt Python.
- **Semantic Kernel**. Semantic Kernel ist eine Bibliothek von Microsoft, die C#, Python und Java unterstützt.

## Die erste App mit openai

Sehen wir uns an, wie wir unsere erste App erstellen können, welche Bibliotheken wir benötigen, wie viel dafür erforderlich ist und so weiter.

### openai installieren

Es gibt viele Bibliotheken für die Interaktion mit OpenAI oder Azure OpenAI. Außerdem lassen sich zahlreiche Programmiersprachen wie C#, Python, JavaScript, Java und weitere verwenden. Wir haben uns für die Python-Bibliothek `openai` entschieden und verwenden daher `pip`, um sie zu installieren.

```bash
pip install openai
```

### Eine Ressource erstellen

Du musst die folgenden Schritte ausführen:

- Erstelle ein Konto bei Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Erhalte Zugriff auf Azure OpenAI. Rufe [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) auf und beantrage den Zugriff.

  > [!NOTE]
  > Zum Zeitpunkt der Erstellung dieses Textes musst du Zugriff auf Azure OpenAI beantragen.

- Installiere Python <https://www.python.org/>
- Erstelle eine Azure OpenAI Service-Ressource. Eine Anleitung zum [Erstellen einer Ressource](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst) findest du hier.

### API-Schlüssel und Endpunkt finden

An dieser Stelle musst du deiner Bibliothek `openai` mitteilen, welchen API-Schlüssel sie verwenden soll. Um deinen API-Schlüssel zu finden, rufe den Abschnitt „Keys and Endpoint“ deiner Azure OpenAI-Ressource auf und kopiere den Wert „Key 1“.

![Ressourcenbereich „Keys and Endpoint“ im Azure-Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Nachdem du diese Informationen kopiert hast, teilen wir den Bibliotheken mit, sie zu verwenden.

> [!NOTE]
> Es ist sinnvoll, deinen API-Schlüssel vom Code zu trennen. Das kannst du mithilfe von Umgebungsvariablen erreichen.
>
> - Lege die Umgebungsvariable `OPENAI_API_KEY` auf deinen API-Schlüssel fest.
>   `export OPENAI_API_KEY='sk-...'`

### Azure-Konfiguration einrichten

Wenn du Azure OpenAI (jetzt Teil von Microsoft Foundry) verwendest, richtest du die Konfiguration folgendermaßen ein. Wir verwenden den standardmäßigen Client `OpenAI`, der auf den Azure OpenAI-Endpunkt `/openai/v1/` verweist. Dieser funktioniert mit der Responses API und benötigt kein `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Oben legen wir Folgendes fest:

- `api_key` ist dein API-Schlüssel, den du im Azure-Portal oder im Microsoft Foundry-Portal findest.
- `base_url` ist dein Foundry-Ressourcenendpunkt mit angehängtem `/openai/v1/`. Der stabile v1-Endpunkt funktioniert sowohl mit OpenAI als auch mit Azure OpenAI und erfordert keine Verwaltung von `api_version`.

> [!NOTE] > `os.environ` liest Umgebungsvariablen. Du kannst damit Umgebungsvariablen wie `AZURE_OPENAI_API_KEY` und `AZURE_OPENAI_ENDPOINT` auslesen. Lege diese Umgebungsvariablen in deinem Terminal oder mithilfe einer Bibliothek wie `dotenv` fest.

## Text generieren

Text wird mithilfe der Responses API über die Methode `responses.create` generiert. Hier ein Beispiel:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Im obigen Code erstellen wir eine Antwort und übergeben das Modell, das wir verwenden möchten, sowie den Prompt. Anschließend geben wir den generierten Text über `response.output_text` aus.

### Gespräche mit mehreren Gesprächsrunden

Die Responses API eignet sich sowohl für die Textgenerierung in einer einzelnen Runde als auch für Chatbots mit mehreren Gesprächsrunden. Du gibst eine Liste von Nachrichten in `input` an, um ein Gespräch aufzubauen:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Weitere Informationen zu dieser Funktion gibt es in einem kommenden Kapitel.

## Übung – Deine erste Anwendung zur Textgenerierung

Nachdem wir gelernt haben, wie man openai einrichtet und konfiguriert, ist es an der Zeit, deine erste Anwendung zur Textgenerierung zu erstellen. Führe dazu die folgenden Schritte aus:

1. Erstelle eine virtuelle Umgebung und installiere openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Wenn du Windows verwendest, gib `venv\Scripts\activate` statt `source venv/bin/activate` ein.

   > [!NOTE]
   > Finde deinen Azure OpenAI-Schlüssel, indem du [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) aufrufst, nach `Open AI` suchst, `Open AI resource` auswählst, dann `Keys and Endpoint` auswählst und den Wert `Key 1` kopierst.

1. Erstelle eine Datei _app.py_ und füge den folgenden Code ein:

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
   > Wenn du normales OpenAI (nicht Azure) verwendest, nutze `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ohne `base_url`) und übergib einen Modellnamen wie `gpt-5-mini` statt eines Bereitstellungsnamens.

   Die Ausgabe sollte etwa so aussehen:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Verschiedene Prompt-Arten für unterschiedliche Zwecke

Du hast nun gesehen, wie man mithilfe eines Prompts Text generiert. Außerdem hast du ein lauffähiges Programm, das du ändern und anpassen kannst, um verschiedene Arten von Text zu generieren.

Prompts lassen sich für alle möglichen Aufgaben verwenden. Zum Beispiel:

- **Eine Textart generieren**. Du kannst zum Beispiel ein Gedicht oder Fragen für ein Quiz generieren.
- **Informationen nachschlagen**. Du kannst Prompts verwenden, um nach Informationen zu suchen, wie im folgenden Beispiel: „Was bedeutet CORS in der Webentwicklung?“.
- **Code generieren**. Du kannst Prompts verwenden, um Code zu generieren, zum Beispiel einen regulären Ausdruck zur Validierung von E-Mail-Adressen zu erstellen. Oder warum nicht gleich ein ganzes Programm wie eine Web-App generieren?

## Ein praktischeres Anwendungsbeispiel: ein Rezeptgenerator

Stell dir vor, du hast Zutaten zu Hause und möchtest etwas kochen. Dafür benötigst du ein Rezept. Rezepte findest du über eine Suchmaschine oder mithilfe eines LLM.

Du könntest einen Prompt wie diesen schreiben:

> „Zeige mir 5 Rezepte für ein Gericht mit den folgenden Zutaten: Hähnchen, Kartoffeln und Karotten. Liste für jedes Rezept alle verwendeten Zutaten auf.“

Mit dem obigen Prompt erhältst du möglicherweise eine Antwort wie diese:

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

Das Ergebnis ist großartig, ich weiß jetzt, was ich kochen soll. An dieser Stelle könnten folgende Verbesserungen nützlich sein:

- Zutaten herausfiltern, die ich nicht mag oder gegen die ich allergisch bin.
- Eine Einkaufsliste erstellen, falls ich nicht alle Zutaten zu Hause habe.

Für die oben genannten Fälle fügen wir einen weiteren Prompt hinzu:

> „Bitte entferne Rezepte mit Knoblauch, da ich dagegen allergisch bin, und ersetze ihn durch etwas anderes. Erstelle außerdem bitte eine Einkaufsliste für die Rezepte und berücksichtige dabei, dass ich Hähnchen, Kartoffeln und Karotten bereits zu Hause habe.“

Jetzt erhältst du ein neues Ergebnis, nämlich:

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

Das sind deine fünf Rezepte ohne Knoblauch. Außerdem hast du eine Einkaufsliste, die berücksichtigt, was du bereits zu Hause hast.

## Übung – Einen Rezeptgenerator erstellen

Nachdem wir ein Szenario durchgespielt haben, schreiben wir Code, der dem vorgestellten Szenario entspricht. Führe dazu die folgenden Schritte aus:

1. Verwende die vorhandene Datei _app.py_ als Ausgangspunkt.
1. Suche die Variable `prompt` und ändere ihren Code wie folgt:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Wenn du den Code jetzt ausführst, solltest du eine Ausgabe wie diese sehen:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > HINWEIS: Dein LLM ist nichtdeterministisch. Daher erhältst du möglicherweise bei jedem Ausführen des Programms andere Ergebnisse.

   Gut, sehen wir uns an, wie wir die Sache verbessern können. Wir möchten sicherstellen, dass der Code flexibel ist, damit sich die Zutaten und die Anzahl der Rezepte anpassen und ändern lassen.

1. Ändern wir den Code folgendermaßen:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Bei einem Testlauf könnte der Code etwa Folgendes ergeben:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Durch Hinzufügen eines Filters und einer Einkaufsliste verbessern

Wir haben nun eine funktionierende App, die Rezepte erstellen kann und flexibel ist, da sie auf Eingaben des Benutzers basiert – sowohl bei der Anzahl der Rezepte als auch bei den verwendeten Zutaten.

Um die App weiter zu verbessern, möchten wir Folgendes hinzufügen:

- **Zutaten herausfiltern**. Wir möchten Zutaten herausfiltern können, die wir nicht mögen oder gegen die wir allergisch sind. Dazu können wir unseren vorhandenen Prompt bearbeiten und am Ende eine Filterbedingung hinzufügen, etwa so:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Oben fügen wir `{filter}` am Ende des Prompts hinzu und erfassen außerdem den Filterwert vom Benutzer.

  Eine Beispieleingabe beim Ausführen des Programms könnte nun so aussehen:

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

  Wie du siehst, wurden alle Rezepte mit Milch herausgefiltert. Wenn du jedoch laktoseintolerant bist, möchtest du möglicherweise auch Rezepte mit Käse herausfiltern. Daher musst du genau angeben, was du meinst.

- **Eine Einkaufsliste erstellen**. Wir möchten eine Einkaufsliste erstellen, die berücksichtigt, was wir bereits zu Hause haben.

  Für diese Funktionalität könnten wir entweder versuchen, alles mit einem Prompt zu lösen, oder die Aufgabe auf zwei Prompts aufteilen. Versuchen wir es mit dem zweiten Ansatz. Wir schlagen hier vor, einen weiteren Prompt hinzuzufügen. Damit das funktioniert, müssen wir jedoch das Ergebnis des ersten Prompts als Kontext zum zweiten Prompt hinzufügen.

  Suche im Code den Teil, der das Ergebnis des ersten Prompts ausgibt, und füge darunter den folgenden Code hinzu:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Beachte Folgendes:

  1. Wir erstellen einen neuen Prompt, indem wir das Ergebnis des ersten Prompts zum neuen Prompt hinzufügen:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Wir stellen eine neue Anfrage und berücksichtigen dabei auch die Anzahl der Token, die wir im ersten Prompt angefordert haben. Daher legen wir `max_output_tokens` dieses Mal auf 1200 fest.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     Bei einem Testlauf mit diesem Code erhalten wir nun folgende Ausgabe:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Setup verbessern

Was wir bisher haben, ist Code, der funktioniert, aber es gibt einige Anpassungen, die wir vornehmen sollten, um die Dinge weiter zu verbessern. Einige Dinge, die wir tun sollten, sind:

- **Geheimnisse vom Code trennen**, etwa den API-Schlüssel. Geheimnisse gehören nicht in den Code und sollten an einem sicheren Ort gespeichert werden. Um Geheimnisse vom Code zu trennen, können wir Umgebungsvariablen und Bibliotheken wie `python-dotenv` verwenden, um sie aus einer Datei zu laden. So würde das im Code aussehen:

  1. Erstelle eine Datei `.env` mit folgendem Inhalt:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Hinweis: Für Azure OpenAI in Microsoft Foundry musst du stattdessen die folgenden Umgebungsvariablen festlegen:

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

- **Ein Wort zur Tokenlänge**. Wir sollten überlegen, wie viele Tokens wir generieren müssen, um den gewünschten Text zu erhalten. Tokens kosten Geld, daher sollten wir nach Möglichkeit sparsam mit der Anzahl der verwendeten Tokens umgehen. Können wir die Eingabeaufforderung beispielsweise so formulieren, dass wir weniger Tokens benötigen?

  Um die verwendete Tokenanzahl zu ändern, kannst du den Parameter `max_output_tokens` verwenden. Wenn du beispielsweise 100 Tokens verwenden möchtest, würdest du Folgendes tun:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Mit der Temperatur experimentieren**. Die Temperatur haben wir bisher noch nicht erwähnt, aber sie ist ein wichtiger Faktor für die Leistung unseres Programms. Je höher der Temperaturwert ist, desto zufälliger ist die Ausgabe. Umgekehrt gilt: Je niedriger der Temperaturwert ist, desto vorhersehbarer ist die Ausgabe. Überlege, ob du Variationen in deiner Ausgabe möchtest oder nicht.

  Um die Temperatur zu ändern, kannst du den Parameter `temperature` verwenden. Wenn du beispielsweise eine Temperatur von 0.5 verwenden möchtest, würdest du Folgendes tun:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Hinweis: Je näher der Wert an 1.0 liegt, desto vielfältiger ist die Ausgabe.

- **Reasoning-Modelle verwenden kein `temperature`**. Das ist eine wichtige Änderung im Jahr 2026. Bei den aktuellen, nicht veralteten Modellen in Microsoft Foundry handelt es sich um **Reasoning-Modelle** (die GPT-5-Familie, o-Serie) – und sie **unterstützen `temperature` oder `top_p` nicht** (ebenso wenig `max_tokens`; verwende `max_output_tokens`). Wenn du `temperature` an `gpt-5-mini` sendest, erhältst du einen Fehler mit dem Hinweis „Parameter nicht unterstützt“. Um also das Temperaturbeispiel oben auszuprobieren, verwende ein Modell, das Sampling-Steuerungen noch unterstützt – beispielsweise ein offenes **Llama**-Modell wie `Llama-3.3-70B-Instruct` aus dem [Microsoft Foundry-Modellkatalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), aufgerufen über den Foundry Models / Azure AI Inference-Endpunkt (wie bei den `githubmodels-*`-Beispielen). Bei Reasoning-Modellen wie GPT-5 steuerst du die Ausgabe auf andere Weise:
  - **Prompt Engineering** – klare Anweisungen, Beispiele und strukturierte Ausgaben (siehe Lektion [04 - Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) übernehmen die Aufgabe, die früher von Sampling-Reglern erfüllt wurde.
  - **Reasoning-Steuerungen** – Parameter wie der Reasoning-Aufwand oder die Ausführlichkeit wägen die Tiefe der Überlegungen gegen Latenz und Kosten ab.

Kurz gesagt: `temperature`/`top_p` sind bei vielen Modellen weiterhin gültig (Llama, Mistral, Phi und die GPT-4.x-Familie – obwohl GPT-4.x eingestellt wird), aber bei Reasoning-Modellen wie GPT-5 geht die Entwicklung in Richtung Prompt Engineering und Reasoning-Steuerungen.

## Aufgabe

Für diese Aufgabe kannst du selbst entscheiden, was du entwickelst.

Hier sind einige Vorschläge:

- Passe die Rezeptgenerator-App weiter an, um sie noch besser zu machen. Experimentiere mit Temperaturwerten und Eingabeaufforderungen und schau, was dir einfällt.
- Entwickle einen „Lernpartner“. Diese App sollte Fragen zu einem Thema beantworten können, zum Beispiel Python. Du könntest Eingabeaufforderungen wie „Was ist ein bestimmtes Thema in Python?“ verwenden oder sie auffordern, Code zu einem bestimmten Thema zu zeigen usw.
- Geschichts-Bot: Erwecke die Geschichte zum Leben. Weise den Bot an, eine bestimmte historische Persönlichkeit darzustellen, und stelle ihm Fragen zu ihrem Leben und ihrer Zeit.

## Lösung

### Lernpartner

Unten findest du eine Start-Eingabeaufforderung. Schau, wie du sie verwenden und nach deinen Wünschen anpassen kannst.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Geschichts-Bot

Hier sind einige Eingabeaufforderungen, die du verwenden könntest:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Wissensüberprüfung

Was bewirkt das Konzept der Temperatur?

1. Sie steuert, wie zufällig die Ausgabe ist.
1. Sie steuert, wie umfangreich die Antwort ist.
1. Sie steuert, wie viele Tokens verwendet werden.

## 🚀 Herausforderung

Versuche bei der Bearbeitung der Aufgabe, die Temperatur zu variieren und sie auf 0, 0.5 und 1 einzustellen. Denk daran, dass 0 die geringste und 1 die größte Variation bedeutet. Welcher Wert eignet sich am besten für deine App?

## Gute Arbeit! Setze dein Lernen fort

Nachdem du diese Lektion abgeschlossen hast, schau dir unsere [Sammlung zum Lernen generativer KI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) an, um dein Wissen über generative KI weiter auszubauen!

Weiter geht es mit Lektion 7, in der wir uns ansehen, wie man [Chat-Anwendungen erstellt](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->