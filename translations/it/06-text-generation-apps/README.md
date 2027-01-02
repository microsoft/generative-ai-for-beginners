# Creare applicazioni di generazione del testo

[![Creare applicazioni di generazione del testo](../../../translated_images/it/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Fai clic sull’immagine qui sopra per guardare il video di questa lezione)_

Finora, in questo percorso formativo, hai visto che esistono concetti fondamentali come i prompt e persino un’intera disciplina chiamata «prompt engineering». Molti strumenti con cui puoi interagire, come ChatGPT, Office 365, Microsoft Power Platform e altri, ti consentono di usare i prompt per raggiungere un obiettivo.

Per aggiungere un’esperienza di questo tipo a un’app, devi comprendere concetti come prompt e completamenti e scegliere una libreria con cui lavorare. È proprio quello che imparerai in questo capitolo.

## Introduzione

In questo capitolo:

- Scoprirai la libreria openai e i suoi concetti fondamentali.
- Creerai un’app di generazione del testo usando openai.
- Capirai come usare concetti come prompt, temperatura e token per creare un’app di generazione del testo.

## Obiettivi di apprendimento

Al termine di questa lezione sarai in grado di:

- Spiegare che cos’è un’app di generazione del testo.
- Creare un’app di generazione del testo usando openai.
- Configurare l’app per usare più o meno token e modificare la temperatura, così da variare i risultati.

## Che cos’è un’app di generazione del testo?

Di solito, quando crei un’app, questa ha un qualche tipo di interfaccia, come le seguenti:

- Basate su comandi. Le app console sono app tipiche in cui digiti un comando e viene eseguita un’attività. Ad esempio, `git` è un’app basata su comandi.
- Interfaccia utente (IU). Alcune app hanno interfacce utente grafiche (IUG) in cui fai clic sui pulsanti, inserisci testo, selezioni opzioni e altro.

### Le app console e le app con interfaccia utente sono limitate

Confrontale con un’app basata su comandi, in cui digiti un comando:

- **È limitata**. Non puoi digitare un comando qualsiasi, ma solo quelli supportati dall’app.
- **Specifica della lingua**. Alcune app supportano molte lingue, ma per impostazione predefinita sono sviluppate per una lingua specifica, anche se puoi aggiungere il supporto per altre lingue.

### Vantaggi delle app di generazione del testo

In che cosa è diversa un’app di generazione del testo?

In un’app di generazione del testo hai più flessibilità: non sei limitato a un insieme di comandi o a una lingua di input specifica. Puoi invece interagire con l’app usando il linguaggio naturale. Un altro vantaggio è che interagisci già con una fonte di dati addestrata su un vasto corpus di informazioni, mentre un’app tradizionale potrebbe essere limitata ai dati presenti in un database.

### Che cosa posso creare con un’app di generazione del testo?

Puoi creare molte cose. Ad esempio:

- **Un chatbot**. Un chatbot che risponde a domande su argomenti come la tua azienda e i suoi prodotti potrebbe essere una buona soluzione.
- **Assistente**. Gli LLM sono molto efficaci in attività come riassumere testi, ricavarne informazioni, generare testi come curriculum e altro ancora.
- **Assistente di programmazione**. A seconda del modello linguistico che usi, puoi creare un assistente di programmazione che ti aiuta a scrivere codice. Ad esempio, puoi usare un prodotto come GitHub Copilot e anche ChatGPT per farti aiutare a scrivere codice.

## Come posso iniziare?

Devi trovare un modo per integrarti con un LLM, cosa che di solito comporta i due approcci seguenti:

- Usare un’API. In questo caso, crei richieste Web con il tuo prompt e ricevi in risposta il testo generato.
- Usare una libreria. Le librerie incapsulano le chiamate API e ne semplificano l’uso.

Per Microsoft Foundry, segui le istruzioni di [configurazione del provider e del ciclo di vita](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
prima della distribuzione. L’ [esempio autonomo di ricetta Python](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
supporta una chiave di risorsa consentita oppure l’ [autenticazione Microsoft Entra ID senza chiave](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Questa opzione di autenticazione si applica solo a questo script; i notebook e gli esempi
TypeScript mantengono la configurazione basata su chiave descritta nella documentazione.

## Librerie/SDK

Esistono alcune librerie note per lavorare con gli LLM, ad esempio:

- **openai**, questa libreria semplifica la connessione al modello e l’invio dei prompt.

Esistono poi librerie che operano a un livello più elevato, come:

- **Langchain**. Langchain è molto nota e supporta Python.
- **Semantic Kernel**. Semantic Kernel è una libreria Microsoft che supporta i linguaggi C#, Python e Java.

## Prima app con openai

Vediamo come creare la nostra prima app, quali librerie servono, quanto lavoro è necessario e così via.

### Installare openai

Esistono molte librerie per interagire con OpenAI o Azure OpenAI. È anche possibile usare numerosi linguaggi di programmazione, come C#, Python, JavaScript, Java e altri. Abbiamo scelto di usare la `openai` libreria Python, quindi useremo `pip` per installarla.

```bash
pip install openai
```

### Creare una risorsa

Devi eseguire i passaggi seguenti:

- Crea un account Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Ottieni l’accesso ad Azure OpenAI. Vai a [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) e richiedi l’accesso.

  > [!NOTE]
  > Al momento della stesura, è necessario richiedere l’accesso ad Azure OpenAI.

- Installa Python <https://www.python.org/>
- Crea una risorsa Azure OpenAI Service. Consulta questa guida per scoprire come [creare una risorsa](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Individuare la chiave API e l’endpoint

A questo punto, devi indicare alla libreria `openai` quale chiave API usare. Per trovare la chiave API, vai alla sezione «Chiavi ed endpoint» della risorsa Azure OpenAI e copia il valore «Chiave 1».

![Riquadro della risorsa Chiavi ed endpoint nel portale di Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Ora che hai copiato queste informazioni, vediamo come indicare alle librerie di usarle.

> [!NOTE]
> È consigliabile tenere la chiave API separata dal codice. Puoi farlo usando le variabili d’ambiente.
>
> - Imposta la variabile d’ambiente `OPENAI_API_KEY` sulla tua chiave API.
>   `export OPENAI_API_KEY='sk-...'`

### Configurare Azure

Se usi Azure OpenAI, (ora parte di Microsoft Foundry,)ecco come configurarlo. Usiamo il client standard `OpenAI` indirizzato all’endpoint di Azure OpenAI, `/openai/v1/` compatibile con l’API Responses e che non richiede `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Sopra impostiamo quanto segue:

- `api_key`, questa è la chiave API che trovi nel portale di Azure o nel portale Microsoft Foundry.
- `base_url`, questo è l’endpoint della risorsa Foundry con `/openai/v1/` aggiunto. L’endpoint stabile v1 funziona con OpenAI e Azure OpenAI senza `api_version` gestione.

> [!NOTE] > `os.environ` legge le variabili d’ambiente. Puoi usarlo per leggere variabili d’ambiente come `AZURE_OPENAI_API_KEY` e `AZURE_OPENAI_ENDPOINT`. Imposta queste variabili d’ambiente nel terminale o usando una libreria come `dotenv`.

## Generare testo

Per generare testo, usa l’API Responses tramite il metodo `responses.create` . Ecco un esempio:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Nel codice qui sopra, creiamo una risposta e passiamo il modello che vogliamo usare e il prompt. Poi stampiamo il testo generato tramite `response.output_text`.

### Conversazioni a più turni

L’API Responses è adatta sia alla generazione di testo a turno singolo sia ai chatbot a più turni: per creare una conversazione, fornisci un elenco di messaggi in `input` :

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Approfondiremo questa funzionalità in un prossimo capitolo.

## Esercizio: la tua prima app di generazione del testo

Ora che abbiamo imparato a configurare openai, è il momento di creare la tua prima app di generazione del testo. Per farlo, segui questi passaggi:

1. Crea un ambiente virtuale e installa openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Se usi Windows, digita `venv\Scripts\activate` al posto di `source venv/bin/activate`.

   > [!NOTE]
   > Individua la chiave Azure OpenAI andando su [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) e cercando `Open AI` e selezionando `Open AI resource` quindi seleziona `Keys and Endpoint` e copia il valore `Key 1` .

1. Crea un file _app.py_ e inserisci il codice seguente:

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
   > Se usi OpenAI standard (e non Azure,)usa `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (no `base_url`) e passa un nome di modello come `gpt-6-luna` al posto del nome di una distribuzione. Consulta le [indicazioni sul ciclo di vita specifiche del provider](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure e OpenAI diretto hanno tempistiche diverse.

   Dovresti visualizzare un risultato simile al seguente:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Diversi tipi di prompt per scopi diversi

Ora hai visto come generare testo usando un prompt. Hai anche un programma funzionante che puoi modificare per generare diversi tipi di testo.

I prompt possono essere usati per ogni genere di attività. Ad esempio:

- **Generare un tipo di testo**. Ad esempio, puoi generare una poesia, domande per un quiz e così via.
- **Cercare informazioni**. Puoi usare i prompt per cercare informazioni, come nell’esempio seguente: «Che cosa significa CORS nello sviluppo Web?».
- **Generare codice**. Puoi usare i prompt per generare codice, ad esempio per sviluppare un’espressione regolare che convalidi gli indirizzi e-mail, oppure per generare un intero programma, come un’app Web.

## Un caso d’uso più pratico: un generatore di ricette

Immagina di avere degli ingredienti in casa e di voler cucinare qualcosa. Per farlo, ti serve una ricetta. Puoi cercare ricette con un motore di ricerca oppure usare un LLM.

Potresti scrivere un prompt come questo:

> «Mostrami 5 ricette per un piatto con i seguenti ingredienti: pollo, patate e carote. Per ogni ricetta, elenca tutti gli ingredienti usati»

Con il prompt qui sopra, potresti ottenere una risposta simile alla seguente:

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

Ottimo risultato: so cosa cucinare. A questo punto, potrebbero essere utili i seguenti miglioramenti:

- Escludere gli ingredienti che non mi piacciono o a cui sono allergico.
- Creare una lista della spesa nel caso in cui non abbia tutti gli ingredienti in casa.

Per i casi descritti sopra, aggiungiamo un altro prompt:

> «Escludi le ricette con aglio perché sono allergico e sostituiscilo con qualcos’altro. Inoltre, crea una lista della spesa per le ricette, tenendo conto che ho già in casa pollo, patate e carote.»

Ora hai un nuovo risultato, ovvero:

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

Ecco le tue cinque ricette, senza aglio, e anche una lista della spesa che tiene conto di ciò che hai già in casa.

## Esercizio: creare un generatore di ricette

Ora che abbiamo simulato uno scenario, scriviamo il codice per riprodurlo. Per farlo, segui questi passaggi:

1. Usa il file _app.py_ esistente come punto di partenza
1. Individua la variabile `prompt` e modifica il codice come segue:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Se ora esegui il codice, dovresti vedere un risultato simile a:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > NOTA: il tuo LLM è non deterministico, quindi potresti ottenere risultati diversi ogni volta che esegui il programma.

   Bene, vediamo come migliorare il risultato. Vogliamo rendere il codice flessibile, in modo da poter modificare gli ingredienti e il numero di ricette.

1. Modifichiamo il codice come segue:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Eseguendo una prova con il codice, potresti ottenere un risultato simile a questo:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Migliorare il programma aggiungendo un filtro e una lista della spesa

Ora abbiamo un’app funzionante, capace di produrre ricette e flessibile perché si basa sugli input dell’utente, sia per il numero di ricette sia per gli ingredienti usati.

Per migliorarla ulteriormente, vogliamo aggiungere quanto segue:

- **Escludere gli ingredienti**. Vogliamo poter escludere gli ingredienti che non ci piacciono o a cui siamo allergici. Per farlo, possiamo modificare il prompt esistente aggiungendo una condizione di filtro alla fine, come segue:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Qui sopra aggiungiamo `{filter}` alla fine del prompt e recuperiamo anche il valore del filtro fornito dall’utente.

  Un esempio di input durante l’esecuzione del programma potrebbe essere il seguente:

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

  Come puoi vedere, tutte le ricette che contengono latte sono state escluse. Tuttavia, se sei intollerante al lattosio, potresti voler escludere anche le ricette con formaggio, quindi è necessario essere chiari.

- **Creare una lista della spesa**. Vogliamo creare una lista della spesa tenendo conto di ciò che abbiamo già in casa.

  Per questa funzionalità, potremmo provare a risolvere tutto con un unico prompt oppure suddividere il lavoro in due prompt. Proviamo quest’ultimo approccio. In questo caso, suggeriamo di aggiungere un altro prompt, ma per farlo funzionare dobbiamo aggiungere il risultato del primo prompt come contesto per il secondo.

  Individua la parte del codice che stampa il risultato del primo prompt e aggiungi il codice seguente:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Nota quanto segue:

  1. Stiamo creando un nuovo prompt aggiungendo il risultato del primo prompt al nuovo prompt:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Facciamo una nuova richiesta, considerando anche il numero di token richiesti nel primo prompt, quindi questa volta diciamo `max_output_tokens` è 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Proviamo questo codice e otteniamo il seguente output:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Migliora la configurazione

Finora abbiamo codice funzionante, ma ci sono alcune modifiche da apportare per migliorare ulteriormente le cose. Ecco alcune cose da fare:

- **Separa i segreti dal codice**, come la chiave API. I segreti non dovrebbero essere inseriti nel codice e andrebbero conservati in un luogo sicuro. Per separarli dal codice, possiamo usare variabili d'ambiente e librerie come `python-dotenv` per caricarli da un file. Ecco come apparirebbe nel codice:

  1. Crea un `.env` file con il seguente contenuto:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Nota: per Azure OpenAI in Microsoft Foundry, devi impostare invece le seguenti variabili d'ambiente:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     Nel codice, caricheresti le variabili d'ambiente in questo modo:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Una parola sulla lunghezza dei token**. Dovremmo considerare quanti token ci servono per generare il testo desiderato. I token costano denaro, quindi, quando possibile, dovremmo cercare di essere parsimoniosi con il loro numero. Per esempio, possiamo formulare il prompt in modo da usare meno token?

  Per modificare il numero di token usati, puoi usare il `max_output_tokens` parametro. Per esempio, se vuoi usare 100 token, dovresti fare così:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Sperimentare con la temperatura**. La temperatura è un aspetto che finora non abbiamo menzionato, ma è un contesto importante per il funzionamento del nostro programma. Più alto è il valore della temperatura, più casuale sarà l'output. Al contrario, più basso è il valore della temperatura, più prevedibile sarà l'output. Valuta se desideri variazioni nel tuo output oppure no.

  Per modificare la temperatura, puoi usare il `temperature` parametro. Per esempio, se vuoi usare una temperatura di 0,5, dovresti fare così:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Nota: più ci si avvicina a 1.0, più l'output sarà vario.

- **Il campionamento dipende dal modello e dalle impostazioni di ragionamento**. Questi esempi usano `gpt-6-luna` con il ragionamento disabilitato. I `githubmodels-*` notebook sulla temperatura e l'esempio JavaScript usano Chat Completions, quindi impostano `reasoning_effort="none"` e `max_completion_tokens` invece. Mantieni queste impostazioni quando confronti le temperature. I vecchi `gpt-5-mini` esempi non supportavano questi controlli di campionamento e la precedente scelta di Llama ospitata verrà ritirata prima della data limite della nostra revisione. Per un modello con ragionamento abilitato, usa:
  - **Ingegneria dei prompt** - istruzioni chiare, esempi e output strutturato (consulta la lezione [04 - Ingegneria dei prompt](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) svolgono il lavoro che prima era affidato ai parametri di campionamento.
  - **Controlli del ragionamento** - parametri come il livello di ragionamento/e la verbosità bilanciano la profondità del ragionamento con latenza e costi.

  Consulta le [indicazioni sui parametri di GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) e il [supporto Azure per il ragionamento](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) prima di passare da un modello all'altro. Un modello in grado di ragionare non accetta automaticamente i controlli di campionamento. Anche un limite ridotto di token include i token di ragionamento, quindi questi brevi esercizi disabilitano il ragionamento per lasciare spazio all'output visibile.

## Esercizio

Per questo esercizio, puoi scegliere cosa realizzare.

Ecco alcuni suggerimenti:

- Modifica ulteriormente l'app generatrice di ricette. Sperimenta con i valori della temperatura e con i prompt per vedere cosa riesci a ottenere.
- Crea un "compagno di studio". Questa app dovrebbe essere in grado di rispondere a domande su un argomento, per esempio Python. Potresti usare prompt come "Che cos'è un determinato argomento in Python?" oppure un prompt che chieda di mostrarmi il codice relativo a un determinato argomento.
- Bot storico: fai rivivere la storia, chiedendo al bot di interpretare un determinato personaggio storico e ponendogli domande sulla sua vita e sul suo tempo.

## Soluzione

### Compagno di studio

Di seguito trovi un prompt iniziale: scopri come usarlo e modificarlo a tuo piacimento.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Bot storico

Ecco alcuni prompt che potresti usare:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Verifica delle conoscenze

Che cosa fa il concetto di temperatura?

1. Controlla quanto è casuale l'output.
1. Controlla quanto è lunga la risposta.
1. Controlla quanti token vengono usati.

## 🚀 Sfida

Quando lavori all'esercizio, prova a variare la temperatura impostandola su 0, 0.5 e 1. Ricorda che 0 è il valore che produce meno variazioni, mentre 1 è quello che ne produce di più. Quale valore funziona meglio per la tua app?

## Ottimo lavoro! Continua a imparare

Dopo aver completato questa lezione, dai un'occhiata alla nostra [raccolta di apprendimento sull'IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) per continuare ad approfondire le tue conoscenze sull'IA generativa!

Vai alla lezione 7, dove vedremo come [creare applicazioni di chat](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->