# Szöveggeneráló alkalmazások készítése

[![Szöveggeneráló alkalmazások készítése](../../../translated_images/hu/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(A lecke videójának megtekintéséhez kattints a fenti képre)_

A tananyag során eddig láthattad, hogy léteznek olyan alapfogalmak, mint a promptok, sőt egy egész szakterület is, amelyet „prompttervezésnek” neveznek. Számos használható eszköz, például a ChatGPT, az Office 365 és a Microsoft Power Platform lehetővé teszi, hogy promptok segítségével végezz el feladatokat.

Ahhoz, hogy ilyen élményt építs egy alkalmazásba, meg kell értened többek között a promptok és a generált válaszok fogalmát, valamint választanod kell egy függvénytárat. Ebben a fejezetben pontosan ezeket tanulod meg.

## Bevezetés

Ebben a fejezetben:

- Megismerkedsz az openai függvénytárral és annak alapfogalmaival.
- Szöveggeneráló alkalmazást készítesz az openai használatával.
- Megérted, hogyan használhatók a promptok, a hőmérséklet és a tokenek egy szöveggeneráló alkalmazás készítéséhez.

## Tanulási célok

A lecke végére képes leszel:

- Elmagyarázni, mi az a szöveggeneráló alkalmazás.
- Szöveggeneráló alkalmazást készíteni az openai használatával.
- Úgy konfigurálni az alkalmazást, hogy több vagy kevesebb tokent használjon, és a hőmérsékletet is módosítani a változatos kimenet érdekében.

## Mi az a szöveggeneráló alkalmazás?

Egy alkalmazásnak általában valamilyen felülete van, például az alábbiak egyike:

- Parancsalapú. A konzolos alkalmazások tipikusan olyan programok, amelyekben beírsz egy parancsot, és az alkalmazás végrehajt egy feladatot. Például a `git` egy parancsalapú alkalmazás.
- Felhasználói felület (UI). Egyes alkalmazások grafikus felhasználói felülettel rendelkeznek (GUI) amelyen gombokra kattinthatsz, szöveget írhatsz be, lehetőségeket választhatsz és egyebeket tehetsz.

### A konzolos és felhasználói felülettel rendelkező alkalmazások korlátozottak

Hasonlítsuk ezt egy parancsalapú alkalmazáshoz, amelyben parancsot írsz be:

- **Korlátozott**. Nem írhatsz be tetszőleges parancsot, csak azokat, amelyeket az alkalmazás támogat.
- **Nyelvhez kötött**. Egyes alkalmazások sok nyelvet támogatnak, de alapértelmezés szerint egy adott nyelvre készülnek, még ha további nyelvek támogatása hozzá is adható.

### A szöveggeneráló alkalmazások előnyei

Miben különbözik tehát egy szöveggeneráló alkalmazás?

Egy szöveggeneráló alkalmazásban nagyobb a rugalmasság: nem korlátoz parancsok egy adott készlete vagy egy meghatározott beviteli nyelv. Ehelyett természetes nyelven kommunikálhatsz az alkalmazással. További előny, hogy egy hatalmas információhalmazon tanított adatforrással lépsz kapcsolatba, míg egy hagyományos alkalmazás lehetőségeit korlátozhatja az adatbázis tartalma.

### Mit készíthetek egy szöveggeneráló alkalmazással?

Sokféle dolgot készíthetsz. Például:

- **Csevegőbot**. Jó megoldás lehet egy csevegőbot, amely például a vállalatoddal és annak termékeivel kapcsolatos kérdésekre válaszol.
- **Segéd**. Az LLM-ek kiválóan alkalmasak többek között szövegek összefoglalására, a bennük rejlő információk feltárására és szövegek, például önéletrajzok készítésére.
- **Kódolási asszisztens**. A használt nyelvi modelltől függően készíthetsz egy kódolási asszisztenst, amely segít a kódírásban. Például használhatsz olyan termékeket, mint a GitHub Copilot és a ChatGPT.

## Hogyan kezdjek hozzá?

Meg kell találnod a módját, hogy integráld az alkalmazást egy LLM-mel. Ehhez általában két megközelítés létezik:

- API használata. Ebben az esetben webes kéréseket állítasz össze a promptoddal, és generált szöveget kapsz vissza.
- Függvénytár használata. A függvénytárak segítenek az API-hívások becsomagolásában és egyszerűbb használatában.

## Függvénytárak/SDK-k

Az LLM-ekkel való munkához több ismert függvénytár is rendelkezésre áll, például:

- **openai**, ez a függvénytár megkönnyíti a modellhez való csatlakozást és a promptok küldését.

Vannak magasabb szinten működő függvénytárak is, például:

- **Langchain**. A Langchain jól ismert, és támogatja a Pythont.
- **Semantic Kernel**. A Semantic Kernel a Microsoft függvénytára, amely támogatja a C#, Python és Java nyelveket.

## Első alkalmazás az openai használatával

Nézzük meg, hogyan készíthetjük el az első alkalmazásunkat, milyen függvénytárakra van szükségünk, mennyi munkával jár ez, és így tovább.

### Az openai telepítése

Számos függvénytár áll rendelkezésre az OpenAI-jal vagy az Azure OpenAI-jal való kapcsolattartáshoz. Több programozási nyelv is használható, például a C#, a Python, a JavaScript és a Java. Mi a következő Python-függvénytárat választottuk: `openai` , ezért a telepítéséhez ezt a parancsot használjuk: `pip` .

```bash
pip install openai
```

### Erőforrás létrehozása

A következő lépéseket kell elvégezned:

- Hozz létre egy Azure-fiókot [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Szerezz hozzáférést az Azure OpenAI-hoz. Lépj ide: [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) és kérj hozzáférést.

  > [!NOTE]
  > Az írás időpontjában kérelmezni kell az Azure OpenAI-hoz való hozzáférést.

- Telepítsd a Pythont <https://www.python.org/>
- Hozz létre egy Azure OpenAI Service-erőforrást. Az útmutatóból megtudhatod, hogyan kell [erőforrást létrehozni](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Az API-kulcs és a végpont megkeresése

Ezen a ponton meg kell adnod a `openai` függvénytárnak, hogy melyik API-kulcsot használja. A kulcs megkereséséhez lépj az Azure OpenAI-erőforrásod „Keys and Endpoint” szakaszába, és másold ki a „Key 1” értékét.

![A Keys and Endpoint erőforráspanel az Azure Portalon](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Most, hogy kimásoltad ezeket az adatokat, utasítsuk a függvénytárakat a használatukra.

> [!NOTE]
> Érdemes elkülöníteni az API-kulcsot a kódtól. Ezt környezeti változók használatával teheted meg.
>
> - Állítsd be a következő környezeti változót: `OPENAI_API_KEY` Az értéke az API-kulcsod legyen.
>   `export OPENAI_API_KEY='sk-...'`

### Az Azure konfigurálása

Ha Azure OpenAI-t használsz (amely már a Microsoft Foundry része), a következőképpen állíthatod be a konfigurációt. A szabványos `OpenAI` ügyfelet használjuk, amelyet az Azure OpenAI `/openai/v1/` végpontjára irányítunk. Ez működik a Responses API-val, és nincs szüksége erre: `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

A fentiekben a következőket állítjuk be:

- `api_key`: ez az API-kulcsod, amelyet az Azure Portalon vagy a Microsoft Foundry portálján találsz.
- `base_url`: ez a Foundry-erőforrásod végpontja, amelyhez hozzá van fűzve a `/openai/v1/` . A stabil v1 végpont egyaránt működik az OpenAI és az Azure OpenAI esetében, és nincs szükség `api_version` kezelésre.

> [!NOTE] > `os.environ` környezeti változókat olvas be. Használhatod például a következő környezeti változók beolvasására: `AZURE_OPENAI_API_KEY` és `AZURE_OPENAI_ENDPOINT`. Állítsd be ezeket a környezeti változókat a terminálban vagy egy ilyen függvénytár segítségével: `dotenv`.

## Szöveg generálása

Szöveget a Responses API-n keresztül, a következő metódussal generálhatsz: `responses.create` . Íme egy példa:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

A fenti kódban létrehozunk egy választ, és megadjuk a használni kívánt modellt, valamint a promptot. Ezután a generált szöveget a következővel írjuk ki: `response.output_text`.

### Többfordulós beszélgetések

A Responses API egyaránt alkalmas egyfordulós szöveggenerálásra és többfordulós csevegőbotokhoz. A beszélgetés felépítéséhez az üzenetek listáját itt adod meg: `input` :

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Erről a funkcióról egy későbbi fejezetben lesz még szó.

## Gyakorlat – az első szöveggeneráló alkalmazásod

Most, hogy megtanultuk az openai telepítését és konfigurálását, itt az ideje elkészíteni az első szöveggeneráló alkalmazásodat. Kövesd az alábbi lépéseket:

1. Hozz létre egy virtuális környezetet, és telepítsd az openai-t:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Ha Windowst használsz, ezt írd be: `venv\Scripts\activate` a következő helyett: `source venv/bin/activate`.

   > [!NOTE]
   > Keresd meg az Azure OpenAI-kulcsodat: lépj ide: [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) és keress rá erre: `Open AI` majd válaszd ki ezt: `Open AI resource` ezután válaszd ki ezt: `Keys and Endpoint` és másold ki ennek az értékét: `Key 1` .

1. Hozz létre egy _app.py_ fájlt, és írd bele a következő kódot:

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
   > Ha a sima OpenAI-t használod (nem az Azure-t), használd ezt: `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ne ezt: `base_url`) és egy üzembe helyezés neve helyett egy modellnevet adj meg, például ezt: `gpt-5-mini` .

   A következőhöz hasonló kimenetet kell látnod:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Különböző típusú promptok különböző feladatokhoz

Most már láttad, hogyan lehet prompttal szöveget generálni. Van egy működő programod is, amelyet módosíthatsz, hogy különböző típusú szövegeket generáljon.

A promptok mindenféle feladatra használhatók. Például:

- **Adott típusú szöveg generálása**. Generálhatsz például verset, kvízkérdéseket és így tovább.
- **Információkeresés**. Promptokkal információt kereshetsz, például így: „Mit jelent a CORS a webfejlesztésben?”
- **Kód generálása**. Promptokkal kódot is generálhatsz, például egy e-mail-címek ellenőrzésére szolgáló reguláris kifejezést, de akár egy teljes programot, például egy webes alkalmazást is.

## Egy gyakorlatiasabb felhasználási példa: receptgenerátor

Képzeld el, hogy vannak otthon hozzávalóid, és szeretnél főzni valamit. Ehhez szükséged van egy receptre. Kereshetsz recepteket egy keresőmotorral, de használhatsz LLM-et is.

Írhatsz például egy ilyen promptot:

> „Mutass 5 receptet, amely a következő hozzávalókból készül: csirke, burgonya és sárgarépa. Minden receptnél sorold fel az összes felhasznált hozzávalót.”

A fenti promptra a következőhöz hasonló választ kaphatsz:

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

Ez nagyszerű eredmény, már tudom, mit főzzek. Ezen a ponton hasznos fejlesztések lehetnek:

- Az általam nem kedvelt vagy allergiát okozó hozzávalók kiszűrése.
- Bevásárlólista készítése arra az esetre, ha nincs otthon minden hozzávaló.

A fenti esetekhez adjunk hozzá egy további promptot:

> „Kérlek, távolítsd el a fokhagymát tartalmazó recepteket, mert allergiás vagyok rá, és cseréld le őket másra. Készíts bevásárlólistát is a receptekhez, figyelembe véve, hogy csirke, burgonya és sárgarépa már van otthon.”

Most egy új eredményt kapsz, mégpedig:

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

Megvan az öt recept fokhagyma nélkül, és egy bevásárlólistát is kaptál, amely figyelembe veszi, mi van már otthon.

## Gyakorlat – receptgenerátor készítése

Most, hogy végigvettünk egy forgatókönyvet, írjunk hozzá kódot. Kövesd ezeket a lépéseket:

1. Használd a meglévő _app.py_ fájlt kiindulópontként
1. Keresd meg a `prompt` változót, és módosítsd a kódját a következőre:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Ha most futtatod a kódot, a következőhöz hasonló kimenetet kell látnod:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > MEGJEGYZÉS: az LLM nem determinisztikus, ezért a program minden futtatásakor eltérő eredményt kaphatsz.

   Nagyszerű, nézzük meg, hogyan javíthatunk rajta. A fejlesztéshez gondoskodnunk kell arról, hogy a kód rugalmas legyen, és a hozzávalók, valamint a receptek száma módosítható legyen.

1. Módosítsuk a kódot a következőképpen:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   A kód próbafuttatása így nézhet ki:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Fejlesztés szűrő és bevásárlólista hozzáadásával

Most már van egy működő alkalmazásunk, amely recepteket készít. Rugalmas is, mivel a felhasználótól kéri be a receptek számát és a felhasználandó hozzávalókat.

A további fejlesztéshez a következőket szeretnénk hozzáadni:

- **Hozzávalók kiszűrése**. Szeretnénk kiszűrni azokat a hozzávalókat, amelyeket nem szeretünk, vagy amelyekre allergiásak vagyunk. Ehhez szerkeszthetjük a meglévő promptot, és egy szűrési feltételt adhatunk a végéhez, így:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Fent a következőt adjuk hozzá: `{filter}` a prompt végéhez, és a szűrő értékét is bekérjük a felhasználótól.

  A program futtatásakor megadott bemenet például így nézhet ki:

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

  Mint láthatod, minden tejet tartalmazó receptet kiszűrtünk. Ha azonban laktózérzékeny vagy, a sajtot tartalmazó recepteket is érdemes lehet kiszűrni, ezért fontos egyértelműen fogalmazni.

- **Bevásárlólista készítése**. Bevásárlólistát szeretnénk készíteni, figyelembe véve, hogy mi van már otthon.

  Ezt a funkciót megpróbálhatjuk egyetlen prompttal megoldani, vagy két promptra bonthatjuk. Próbáljuk ki az utóbbi megközelítést. Egy további promptot adunk hozzá, de ahhoz, hogy ez működjön, az első prompt eredményét kontextusként hozzá kell adnunk a másodikhoz.

  Keresd meg a kódban azt a részt, amely kiírja az első prompt eredményét, és add hozzá alá a következő kódot:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Figyeld meg a következőket:

  1. Új promptot állítunk össze úgy, hogy hozzáadjuk az első prompt eredményét:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Új kérést indítunk, de figyelembe vesszük az első promptnál kért tokenek számát is, ezért ezúttal azt adjuk meg, hogy `max_output_tokens` értéke 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     A kód kipróbálásakor a következő kimenetet kapjuk:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## A beállítások továbbfejlesztése

Eddig olyan kódunk van, amely működik, de van néhány finomítás, amellyel még tovább javíthatunk rajta. Néhány teendő:

- **Válasszuk külön a titkokat a kódtól**, például az API-kulcsot. A titkoknak nincs helyük a kódban, biztonságos helyen kell tárolni őket. A titkok kódtól való elkülönítéséhez környezeti változókat és olyan könyvtárakat használhatunk, mint a `python-dotenv`, amellyel fájlból tölthetjük be őket. A kódban ez így nézne ki:

  1. Hozz létre egy `.env` fájlt a következő tartalommal:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Megjegyzés: a Microsoft Foundryban futó Azure OpenAI esetében ehelyett a következő környezeti változókat kell beállítanod:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     A kódban így töltheted be a környezeti változókat:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Néhány szó a tokenhosszról**. Érdemes átgondolnunk, hány tokenre van szükségünk a kívánt szöveg létrehozásához. A tokenek pénzbe kerülnek, ezért ha lehet, igyekezzünk takarékosan bánni velük. Például megfogalmazhatjuk úgy a promptot, hogy kevesebb tokent használjunk?

  A felhasznált tokenek számát a `max_output_tokens` paraméterrel módosíthatod. Például, ha 100 tokent szeretnél használni, ezt tedd:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Kísérletezés a hőmérséklettel**. A hőmérséklet egy olyan fontos tényező, amelyről eddig nem esett szó, és amely befolyásolja a programunk működését. Minél nagyobb a hőmérséklet értéke, annál véletlenszerűbb lesz a kimenet. Ezzel szemben minél kisebb a hőmérséklet értéke, annál kiszámíthatóbb lesz a kimenet. Gondold át, szeretnél-e változatosságot a kimenetben.

  A hőmérséklet módosításához a `temperature` paramétert használhatod. Például, ha 0,5-ös hőmérsékletet szeretnél beállítani, ezt tedd:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Megjegyzés: minél közelebb van az érték az 1,0-hoz, annál változatosabb lesz a kimenet.

- **A következtető modellek nem használják a `temperature`-t**. Ez fontos változás 2026-ban. A Microsoft Foundryn jelenleg elérhető, nem elavult modellek **következtető modellek** (a GPT-5-család és az o-sorozat modelljei) – és **nem támogatják a `temperature`-t vagy a `top_p`-t** (és a `max_tokens`-t sem; helyette használd a `max_output_tokens`-t). Ha `temperature`-t küldesz a `gpt-5-mini`-nek, „a paraméter nem támogatott” hibaüzenetet kapsz. Ha tehát ki szeretnéd próbálni a fenti, hőmérsékletről szóló példát, olyan modellre irányítsd, amely még támogatja a mintavételezési beállításokat – például egy nyílt **Llama** modellre, például a `Llama-3.3-70B-Instruct`-ra a [Microsoft Foundry modellkatalógusából](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), amelyet a Foundry Models / Azure AI Inference végponton keresztül hívsz meg (ugyanúgy, mint a `githubmodels-*`-mintákat). A GPT-5-höz hasonló következtető modellek esetében másképp szabályozhatod a kimenetet:
  - **Prompttervezés** – egyértelmű utasításokkal, példákkal és strukturált kimenettel (lásd a [04 – Prompttervezés](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst) leckét) érhetjük el azt, amit korábban a mintavételezési paraméterekkel.
  - **Következtetési beállítások** – az olyan paraméterek, mint a következtetés mélysége/részletessége, a következtetés mélységét a késleltetés és a költség függvényében szabályozzák.

  Röviden: a `temperature`/`top_p` továbbra is használható számos modellen (Llama, Mistral, Phi és a GPT-4.x-család modelljein – bár a GPT-4.x elavulóban van), de a fejlődés iránya a prompttervezés és a következtetési beállítások alkalmazása az olyan következtető modelleken, mint a GPT-5.

## Feladat

Ehhez a feladathoz te választhatod ki, mit szeretnél készíteni.

Íme néhány ötlet:

- Finomítsd tovább a receptgeneráló alkalmazást. Kísérletezz különböző hőmérsékleti értékekkel és promptokkal, és nézd meg, mit tudsz kihozni belőlük.
- Készíts egy „tanulótársat”. Az alkalmazásnak képesnek kell lennie egy adott témával – például a Pythonnal – kapcsolatos kérdések megválaszolására. Ilyen promptokat adhatsz neki: „Mi az a bizonyos téma a Pythonban?”, vagy kérheted például, hogy mutasson kódot egy adott témához.
- Történelmi bot: keltsd életre a történelmet! Utasítsd a botot, hogy játsszon el egy bizonyos történelmi személyt, majd kérdezd az életéről és a koráról.

## Megoldás

### Tanulótárs

Alább egy kiinduló promptot találsz. Nézd meg, hogyan használhatod, és hogyan alakíthatod a saját igényeidhez.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Történelmi bot

Íme néhány prompt, amelyet használhatsz:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Tudásellenőrzés

Mit csinál a hőmérséklet fogalma?

1. A kimenet véletlenszerűségét szabályozza.
1. A válasz hosszát szabályozza.
1. A felhasznált tokenek számát szabályozza.

## 🚀 Kihívás

A feladat megoldása közben próbálj változtatni a hőmérsékleten: állítsd 0-ra, 0,5-re és 1-re. Ne feledd, hogy a 0 jelenti a legkisebb, az 1 pedig a legnagyobb változatosságot. Melyik érték működik a legjobban az alkalmazásodhoz?

## Szép munka! Folytasd a tanulást

A lecke elvégzése után nézd meg a [Generatív MI tanulási gyűjteményünket](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), hogy tovább bővítsd a generatív MI-vel kapcsolatos tudásodat!

Lépj tovább a 7. leckére, ahol megnézzük, hogyan lehet [csevegőalkalmazásokat készíteni](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->