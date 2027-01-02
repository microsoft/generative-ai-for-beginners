# Crearea aplicațiilor de generare a textului

[![Crearea aplicațiilor de generare a textului](../../../translated_images/ro/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_

Până acum, pe parcursul acestui program, ați văzut că există concepte fundamentale precum prompturile și chiar un întreg domeniu numit „ingineria prompturilor”. Multe instrumente cu care puteți interacționa, precum ChatGPT, Office 365, Microsoft Power Platform și altele, vă permit să folosiți prompturi pentru a realiza diverse lucruri.

Pentru a adăuga o astfel de experiență într-o aplicație, trebuie să înțelegeți concepte precum prompturile și completările și să alegeți o bibliotecă cu care să lucrați. Exact asta veți învăța în acest capitol.

## Introducere

În acest capitol, veți:

- Afla despre biblioteca openai și conceptele sale fundamentale.
- Construi o aplicație de generare a textului folosind openai.
- Înțelege cum să folosiți concepte precum promptul, temperatura și tokenurile pentru a construi o aplicație de generare a textului.

## Obiective de învățare

La sfârșitul acestei lecții, veți putea să:

- Explicați ce este o aplicație de generare a textului.
- Construiți o aplicație de generare a textului folosind openai.
- Configurați aplicația să folosească mai multe sau mai puține tokenuri și să modificați temperatura, pentru a obține rezultate variate.

## Ce este o aplicație de generare a textului?

În mod obișnuit, atunci când construiți o aplicație, aceasta are un fel de interfață, precum următoarele:

- Bazate pe comenzi. Aplicațiile de consolă sunt aplicații tipice în care introduceți o comandă, iar aceasta execută o sarcină. De exemplu, `git` este o aplicație bazată pe comenzi.
- Interfață cu utilizatorul (IU). Unele aplicații au interfețe grafice cu utilizatorul (IGU) în care faceți clic pe butoane, introduceți text, selectați opțiuni și altele.

### Aplicațiile de consolă și cele cu interfață de utilizator sunt limitate

Comparați-le cu o aplicație bazată pe comenzi, în care introduceți o comandă:

- **Este limitată**. Nu puteți introduce orice comandă, ci doar comenzile acceptate de aplicație.
- **Specifică unei limbi**. Unele aplicații acceptă mai multe limbi, dar, în mod implicit, aplicația este creată pentru o anumită limbă, chiar dacă puteți adăuga acceptarea altor limbi.

### Avantajele aplicațiilor de generare a textului

Așadar, prin ce diferă o aplicație de generare a textului?

Într-o aplicație de generare a textului aveți mai multă flexibilitate: nu sunteți limitați la un set de comenzi sau la o anumită limbă de intrare. În schimb, puteți folosi limbajul natural pentru a interacționa cu aplicația. Un alt avantaj este că interacționați deja cu o sursă de date antrenată pe un vast corpus de informații, în timp ce o aplicație tradițională ar putea fi limitată la informațiile dintr-o bază de date.

### Ce pot construi cu o aplicație de generare a textului?

Puteți construi multe lucruri. De exemplu:

- **Un chatbot**. Un chatbot care răspunde la întrebări despre anumite subiecte, precum compania și produsele acesteia, ar putea fi o alegere potrivită.
- **Asistent**. LLM-urile sunt excelente pentru sarcini precum rezumarea textului, extragerea de informații din text, redactarea unor texte precum CV-uri și multe altele.
- **Asistent de programare**. În funcție de modelul lingvistic folosit, puteți construi un asistent de programare care vă ajută să scrieți cod. De exemplu, puteți folosi un produs precum GitHub Copilot, precum și ChatGPT, pentru a vă ajuta să scrieți cod.

## Cum pot începe?

Ei bine, trebuie să găsiți o modalitate de a integra un LLM, ceea ce presupune de obicei una dintre următoarele două abordări:

- Folosiți un API. În acest caz, construiți solicitări web cu promptul și primiți textul generat.
- Folosiți o bibliotecă. Bibliotecile încapsulează apelurile API și le fac mai ușor de utilizat.

Pentru Microsoft Foundry, urmați [configurarea furnizorului și a ciclului de viață](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
înainte de implementare. Exemplul [autonom de rețetă Python](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
acceptă fie o cheie de resursă permisă, fie autentificarea [Microsoft Entra ID fără cheie](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Această opțiune de autentificare se aplică numai acestui script; notebookurile și
exemplele TypeScript păstrează configurarea documentată bazată pe cheie.

## Biblioteci/SDK-uri

Există câteva biblioteci cunoscute pentru lucrul cu LLM-uri, precum:

- **openai**, această bibliotecă facilitează conectarea la modelul dvs. și trimiterea prompturilor.

Apoi există biblioteci care funcționează la un nivel superior, precum:

- **Langchain**. Langchain este bine cunoscută și acceptă Python.
- **Semantic Kernel**. Semantic Kernel este o bibliotecă Microsoft care acceptă limbajele C#, Python și Java.

## Prima aplicație cu openai

Să vedem cum putem construi prima noastră aplicație, de ce biblioteci avem nevoie, cât este necesar și așa mai departe.

### Instalarea openai

Există multe biblioteci pentru interacțiunea cu OpenAI sau Azure OpenAI. De asemenea, se pot folosi numeroase limbaje de programare, precum C#, Python, JavaScript, Java și altele. Am ales să folosim `openai` biblioteca Python, așa că o vom folosi `pip` pentru a o instala.

```bash
pip install openai
```

### Crearea unei resurse

Trebuie să efectuați următorii pași:

- Creați un cont Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Obțineți acces la Azure OpenAI. Accesați [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) și solicitați accesul.

  > [!NOTE]
  > La momentul redactării, trebuie să solicitați accesul la Azure OpenAI.

- Instalați Python <https://www.python.org/>
- Creați o resursă Azure OpenAI Service. Consultați acest ghid pentru a afla cum să [creați o resursă](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Găsirea cheii API și a punctului final

În acest moment, trebuie să indicați bibliotecii `openai` ce cheie API să folosească. Pentru a găsi cheia API, accesați secțiunea „Keys and Endpoint” din resursa Azure OpenAI și copiați valoarea „Key 1”.

![Panoul resursei Keys and Endpoint din Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Acum că ați copiat aceste informații, să instruim bibliotecile să le folosească.

> [!NOTE]
> Este recomandat să păstrați cheia API separat de cod. Puteți face acest lucru folosind variabile de mediu.
>
> - Setați variabila de mediu `OPENAI_API_KEY` la cheia API.
>   `export OPENAI_API_KEY='sk-...'`

### Configurarea Azure

Dacă folosiți Azure OpenAI (care acum face parte din Microsoft Foundry), iată cum configurați aplicația. Folosim clientul standard `OpenAI` direcționat către punctul final Azure OpenAI `/openai/v1/` , care funcționează cu Responses API și nu necesită `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

În codul de mai sus, setăm următoarele:

- `api_key`, aceasta este cheia API pe care o găsiți în Azure Portal sau în portalul Microsoft Foundry.
- `base_url`, acesta este punctul final al resursei Foundry, cu `/openai/v1/` adăugat. Punctul final stabil v1 funcționează atât cu OpenAI, cât și cu Azure OpenAI, fără `api_version` gestionare.

> [!NOTE] > `os.environ` citește variabilele de mediu. O puteți folosi pentru a citi variabile de mediu precum `AZURE_OPENAI_API_KEY` și `AZURE_OPENAI_ENDPOINT`. Setați aceste variabile de mediu în terminal sau folosind o bibliotecă precum `dotenv`.

## Generarea textului

Pentru a genera text, folosiți Responses API prin metoda `responses.create` . Iată un exemplu:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

În codul de mai sus, creăm un răspuns și specificăm modelul pe care dorim să-l folosim, precum și promptul. Apoi afișăm textul generat prin `response.output_text`.

### Conversații cu mai multe schimburi

Responses API este potrivit atât pentru generarea de text într-un singur schimb, cât și pentru chatboturi cu mai multe schimburi — furnizați o listă de mesaje în `input` pentru a construi o conversație:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Vom discuta mai multe despre această funcționalitate într-un capitol viitor.

## Exercițiu - prima aplicație de generare a textului

Acum că am învățat să configurăm openai, este timpul să construim prima aplicație de generare a textului. Pentru a vă construi aplicația, urmați acești pași:

1. Creați un mediu virtual și instalați openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Dacă folosiți Windows, introduceți `venv\Scripts\activate` în loc de `source venv/bin/activate`.

   > [!NOTE]
   > Găsiți cheia Azure OpenAI accesând [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) și căutând `Open AI` apoi selectați `Open AI resource` și apoi selectați `Keys and Endpoint` și copiați valoarea `Key 1` .

1. Creați un fișier _app.py_ și adăugați următorul cod:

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
   > Dacă folosiți OpenAI obișnuit (nu Azure), folosiți `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (nu `base_url`) și transmiteți un nume de model precum `gpt-6-luna` în loc de un nume de implementare. Consultați [revizuirea ciclului de viață specifică furnizorului](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure și OpenAI direct au calendare diferite.

   Ar trebui să vedeți un rezultat precum următorul:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Diferite tipuri de prompturi, pentru diferite scopuri

Acum ați văzut cum să generați text folosind un prompt. Aveți chiar și un program funcțional pe care îl puteți modifica pentru a genera diferite tipuri de text.

Prompturile pot fi folosite pentru tot felul de sarcini. De exemplu:

- **Generarea unui anumit tip de text**. De exemplu, puteți genera o poezie, întrebări pentru un test și altele.
- **Căutarea informațiilor**. Puteți folosi prompturi pentru a căuta informații, ca în următorul exemplu: „Ce înseamnă CORS în dezvoltarea web?”.
- **Generarea codului**. Puteți folosi prompturi pentru a genera cod, de exemplu, pentru a crea o expresie regulată de validare a adreselor de e-mail sau chiar pentru a genera un program întreg, precum o aplicație web.

## Un caz de utilizare mai practic: un generator de rețete

Imaginați-vă că aveți ingrediente acasă și vreți să gătiți ceva. Pentru aceasta, aveți nevoie de o rețetă. O modalitate de a găsi rețete este să folosiți un motor de căutare sau un LLM.

Ați putea scrie un prompt precum acesta:

> „Arată-mi 5 rețete pentru un fel de mâncare cu următoarele ingrediente: pui, cartofi și morcovi. Enumeră toate ingredientele folosite pentru fiecare rețetă”

Pentru promptul de mai sus, ați putea primi un răspuns asemănător cu:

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

Rezultatul este excelent; știu ce să gătesc. În acest moment, îmbunătățirile utile ar putea fi:

- Eliminarea ingredientelor care nu-mi plac sau la care sunt alergic.
- Generarea unei liste de cumpărături, în cazul în care nu am toate ingredientele acasă.

Pentru situațiile de mai sus, să adăugăm un prompt suplimentar:

> „Te rog să elimini rețetele cu usturoi, deoarece sunt alergic, și să-l înlocuiești cu altceva. De asemenea, te rog să creezi o listă de cumpărături pentru rețete, ținând cont că am deja acasă pui, cartofi și morcovi.”

Acum aveți un rezultat nou, și anume:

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

Acestea sunt cele cinci rețete, fără usturoi, și aveți și o listă de cumpărături care ține cont de ce aveți deja acasă.

## Exercițiu - creați un generator de rețete

Acum că am parcurs un scenariu, să scriem codul corespunzător. Pentru aceasta, urmați acești pași:

1. Folosiți fișierul _app.py_ existent ca punct de plecare
1. Găsiți variabila `prompt` și înlocuiți codul acesteia cu următorul:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Dacă executați acum codul, ar trebui să vedeți un rezultat asemănător cu:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > NOTĂ: LLM-ul dvs. este nedeterminist, așa că este posibil să obțineți rezultate diferite de fiecare dată când rulați programul.

   Excelent, să vedem cum putem îmbunătăți lucrurile. Pentru a le îmbunătăți, vrem să ne asigurăm că codul este flexibil, astfel încât ingredientele și numărul de rețete să poată fi adaptate și modificate.

1. Să modificăm codul în felul următor:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   O rulare de testare a codului ar putea arăta astfel:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Îmbunătățirea prin adăugarea unui filtru și a unei liste de cumpărături

Avem acum o aplicație funcțională, capabilă să genereze rețete și flexibilă, deoarece se bazează pe datele introduse de utilizator, atât în privința numărului de rețete, cât și a ingredientelor folosite.

Pentru a o îmbunătăți în continuare, vrem să adăugăm următoarele:

- **Filtrarea ingredientelor**. Vrem să putem filtra ingredientele care nu ne plac sau la care suntem alergici. Pentru a face această modificare, putem edita promptul existent și îi putem adăuga o condiție de filtrare la sfârșit, astfel:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Mai sus, adăugăm `{filter}` la sfârșitul promptului și preluăm de la utilizator și valoarea filtrului.

  O intrare de exemplu la rularea programului ar putea arăta astfel:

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

  După cum puteți vedea, toate rețetele care conțin lapte au fost filtrate. Însă, dacă aveți intoleranță la lactoză, poate doriți să filtrați și rețetele care conțin brânză, așa că trebuie să precizați clar acest lucru.

- **Generarea unei liste de cumpărături**. Vrem să generăm o listă de cumpărături, ținând cont de ce avem deja acasă.

  Pentru această funcționalitate, am putea încerca să rezolvăm totul într-un singur prompt sau am putea împărți sarcina în două prompturi. Să încercăm a doua abordare. Aici sugerăm să adăugăm un prompt suplimentar, dar pentru ca acesta să funcționeze, trebuie să adăugăm rezultatul primului prompt ca context pentru al doilea.

  Găsiți partea din cod care afișează rezultatul primului prompt și adăugați dedesubt următorul cod:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Rețineți următoarele:

  1. Construim un prompt nou adăugând la acesta rezultatul primului prompt:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Facem o cerere nouă, ținând cont și de numărul de tokenuri solicitate în primul prompt, așa că de data aceasta specificăm că `max_output_tokens` este 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Testând acest cod, obținem următorul rezultat:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Îmbunătățește configurația

Până acum avem un cod funcțional, dar ar trebui să facem câteva ajustări pentru a-l îmbunătăți. Iată câteva dintre ele:

- **Separă datele secrete de cod**, cum ar fi cheia API. Datele secrete nu își au locul în cod și ar trebui stocate într-un loc sigur. Pentru a le separa de cod, putem folosi variabile de mediu și biblioteci precum `python-dotenv` pentru a le încărca dintr-un fișier. Iată cum ar arăta acest lucru în cod:

  1. Creează un fișier `.env` cu următorul conținut:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Reține că, pentru Azure OpenAI în Microsoft Foundry, trebuie să setezi în schimb următoarele variabile de mediu:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     În cod, poți încărca variabilele de mediu astfel:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Câteva cuvinte despre numărul de tokenuri**. Ar trebui să luăm în considerare de câte tokenuri avem nevoie pentru a genera textul dorit. Tokenurile costă bani, așa că, atunci când este posibil, ar trebui să încercăm să folosim un număr cât mai mic. De exemplu, putem formula promptul astfel încât să folosim mai puține tokenuri?

  Pentru a modifica numărul de tokenuri folosite, poți utiliza parametrul `max_output_tokens` . De exemplu, dacă vrei să folosești 100 de tokenuri, procedezi astfel:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Experimentează cu temperatura**. Temperatura este un aspect pe care nu l-am menționat până acum, dar care influențează semnificativ comportamentul programului. Cu cât valoarea temperaturii este mai mare, cu atât rezultatul va fi mai aleatoriu. În schimb, cu cât valoarea temperaturii este mai mică, cu atât rezultatul va fi mai previzibil. Gândește-te dacă vrei sau nu variație în rezultate.

  Pentru a modifica temperatura, poți utiliza parametrul `temperature` . De exemplu, dacă vrei să folosești o temperatură de 0,5, procedezi astfel:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Reține că, pe măsură ce valoarea se apropie de 1,0, rezultatul devine mai variat.

- **Eșantionarea depinde de model și de setarea de raționare**. Aceste exemple folosesc `gpt-6-luna` cu raționarea dezactivată. Notebook-urile pentru temperatură și exemplul JavaScript folosesc Chat Completions, așa că setează în schimb `githubmodels-*` și `reasoning_effort="none"` . Păstrează această setare când compari temperaturile. Exemplele mai vechi `max_completion_tokens` nu acceptau aceste controale de eșantionare, iar opțiunea Llama găzduită anterior este retrasă înainte de data-limită a evaluării noastre. Pentru un model care rulează cu raționarea activată, folosește: `gpt-5-mini` în schimb. Păstrează această setare când compari temperaturile. Exemplele mai vechi nu acceptau aceste controale de eșantionare, iar opțiunea Llama găzduită anterior este retrasă înainte de data-limită a evaluării noastre. Pentru un model care rulează cu raționarea activată, folosește:
  - **Ingineria prompturilor** - instrucțiuni clare, exemple și rezultate structurate (vezi lecția [04 - Ingineria prompturilor](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) îndeplinesc rolul pe care îl aveau înainte setările de eșantionare.
  - **Controale pentru raționare** - parametri precum efortul de raționare/nivelul de detaliu stabilesc un echilibru între profunzimea raționării, latență și cost.

  Consultă [recomandările privind parametrii GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) și [informațiile despre suportul pentru raționare în Azure](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) înainte de a schimba modelul. Un model capabil să raționeze nu acceptă automat controale de eșantionare. O limită mică de tokenuri include și tokenurile de raționare, așa că aceste exerciții scurte dezactivează raționarea pentru a lăsa loc rezultatului vizibil.

## Temă

Pentru această temă, poți alege ce să construiești.

Iată câteva sugestii:

- Modifică aplicația de generare a rețetelor pentru a o îmbunătăți. Experimentează cu valorile temperaturii și cu prompturile pentru a vedea ce poți obține.
- Construiește un „partener de studiu”. Această aplicație ar trebui să poată răspunde la întrebări despre un subiect, de exemplu Python. Ai putea folosi prompturi precum „Ce este un anumit concept în Python?” sau un prompt care cere să afișeze cod pentru un anumit subiect etc.
- Bot de istorie: adu istoria la viață, instruiește botul să joace rolul unui anumit personaj istoric și pune-i întrebări despre viața și epoca sa.

## Soluție

### Partener de studiu

Mai jos găsești un prompt de pornire; vezi cum îl poți folosi și adapta după preferințe.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Bot de istorie

Iată câteva prompturi pe care le-ai putea folosi:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Verificarea cunoștințelor

Ce efect are temperatura?

1. Controlează cât de aleatoriu este rezultatul.
1. Controlează dimensiunea răspunsului.
1. Controlează câte tokenuri sunt folosite.

## 🚀 Provocare

Când lucrezi la temă, încearcă să variezi temperatura, setând-o la 0, 0,5 și 1. Amintește-ți că 0 produce cea mai mică variație, iar 1 cea mai mare. Ce valoare funcționează cel mai bine pentru aplicația ta?

## Excelent! Continuă să înveți

După ce finalizezi această lecție, consultă [colecția noastră de resurse de învățare despre AI generativ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a-ți aprofunda în continuare cunoștințele despre AI generativ!

Treci la lecția 7, unde vom vedea cum să [construim aplicații de chat](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->