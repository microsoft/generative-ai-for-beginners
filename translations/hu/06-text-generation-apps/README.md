# Szöveggeneráló alkalmazások készítése

[![Szöveggeneráló alkalmazások készítése](../../../translated_images/hu/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(A lecke videójának megtekintéséhez kattintson a fenti képre)_

A tananyag eddigi részeiben olyan alapfogalmakkal találkozott, mint a promptok, sőt egy teljes szakterülettel is, amelyet „prompttervezésnek” neveznek. Számos használható eszköz, például a ChatGPT, az Office 365 és a Microsoft Power Platform lehetővé teszi, hogy promptokkal végezzen el feladatokat.

Ahhoz, hogy ilyen funkciót építsen egy alkalmazásba, meg kell értenie az olyan fogalmakat, mint a promptok és a generált válaszok, valamint ki kell választania egy megfelelő könyvtárat. Ebben a fejezetben pontosan ezt fogja megtanulni.

## Bevezetés

Ebben a fejezetben:

- Megismeri az openai könyvtárat és annak alapfogalmait.
- Szöveggeneráló alkalmazást készít az openai használatával.
- Megérti, hogyan használhatja a prompt, a hőmérséklet és a tokenek fogalmát egy szöveggeneráló alkalmazás készítéséhez.

## Tanulási célok

A lecke végére képes lesz:

- Elmagyarázni, mi az a szöveggeneráló alkalmazás.
- Szöveggeneráló alkalmazást készíteni az openai használatával.
- Úgy konfigurálni az alkalmazást, hogy több vagy kevesebb tokent használjon, valamint módosítani a hőmérsékletet a változatos kimenet érdekében.

## Mi az a szöveggeneráló alkalmazás?

Egy alkalmazás készítésekor általában valamilyen, az alábbiakhoz hasonló felületet alakít ki:

- Parancsalapú. A konzolos alkalmazások tipikus példák: beír egy parancsot, és az alkalmazás végrehajt egy feladatot. Például a `git` egy parancsalapú alkalmazás.
- Felhasználói felület (UI). Egyes alkalmazások grafikus felhasználói felülettel rendelkeznek (GUI) , amelyen gombokra kattinthat, szöveget írhat be, lehetőségeket választhat ki és így tovább.

### A konzolos és grafikus felületű alkalmazások korlátai

Hasonlítsuk ezt össze egy parancsalapú alkalmazással, amelyben parancsot ír be:

- **Korlátozott**. Nem írhat be tetszőleges parancsot, csak olyanokat, amelyeket az alkalmazás támogat.
- **Nyelvhez kötött**. Egyes alkalmazások sok nyelvet támogatnak, de az alkalmazást alapvetően egy adott nyelvre készítik, még ha további nyelvek támogatása hozzá is adható.

### A szöveggeneráló alkalmazások előnyei

Miben különbözik tehát egy szöveggeneráló alkalmazás?

Egy szöveggeneráló alkalmazás nagyobb rugalmasságot kínál: nem korlátozódik egy adott parancskészletre vagy bemeneti nyelvre. Ehelyett természetes nyelven kommunikálhat az alkalmazással. További előny, hogy egy hatalmas információkorpuszon betanított adatforrással dolgozik, míg egy hagyományos alkalmazás lehetőségeit az adatbázis tartalma korlátozhatja.

### Mit készíthetek szöveggeneráló alkalmazással?

Sokféle dolgot készíthet. Például:

- **Csevegőbot**. Jó megoldás lehet egy olyan csevegőbot, amely például a vállalatával és annak termékeivel kapcsolatos kérdésekre válaszol.
- **Segédalkalmazás**. Az LLM-ek kiválóan alkalmasak például szövegek összefoglalására, a szövegből levonható következtetések megfogalmazására és szövegek, például önéletrajzok készítésére.
- **Kódolási asszisztens**. A használt nyelvi modelltől függően olyan kódolási asszisztenst készíthet, amely segít a kódírásban. Ehhez például használhatja a GitHub Copilotot vagy a ChatGPT-t.

## Hogyan kezdhetem el?

Először is meg kell találnia, hogyan csatlakozhat egy LLM-hez. Erre általában két megközelítés létezik:

- API használata. Ekkor webes kéréseket állít össze a prompttal, és válaszként generált szöveget kap.
- Könyvtár használata. A könyvtárak segítenek az API-hívások kezelésében, és megkönnyítik azok használatát.

A Microsoft Foundry esetében az üzembe helyezés előtt kövesse az alábbi útmutatót: [a szolgáltató és az életciklus beállítása](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
Az [önálló Python-példa](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
támogatja az engedélyezett erőforráskulcsot és a [kulcs nélküli Microsoft Entra ID-hitelesítést](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Ez a hitelesítési módok közötti váltás csak erre a szkriptre vonatkozik; a jegyzetfüzetek és
a TypeScript-példák továbbra is a dokumentált, kulcsalapú beállítást használják.

## Könyvtárak/SDK-k

Az LLM-ekkel való munkához több ismert könyvtár is rendelkezésre áll, például:

- **openai**, ez a könyvtár megkönnyíti a modellhez való csatlakozást és a promptok küldését.

Léteznek magasabb szinten működő könyvtárak is, például:

- **Langchain**. A Langchain ismert könyvtár, amely támogatja a Pythont.
- **Semantic Kernel**. A Semantic Kernel a Microsoft könyvtára, amely támogatja a C#, a Python és a Java nyelvet.

## Az első alkalmazás openai használatával

Nézzük meg, hogyan készíthetjük el az első alkalmazásunkat, milyen könyvtárakra van szükségünk, mennyi munkát igényel és így tovább.

### Az openai telepítése

Számos könyvtár létezik az OpenAI-val vagy az Azure OpenAI-val való kommunikációhoz. Sokféle programozási nyelv is használható, például a C#, a Python, a JavaScript, a Java és mások. Mi a következő Python-könyvtárat választottuk: `openai` , ezért a telepítéséhez a következőt használjuk: `pip` .

```bash
pip install openai
```

### Erőforrás létrehozása

A következő lépéseket kell végrehajtania:

- Hozzon létre egy Azure-fiókot: [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Szerezzen hozzáférést az Azure OpenAI-hoz. Látogasson el ide: [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) , és igényeljen hozzáférést.

  > [!NOTE]
  > A cikk írásakor az Azure OpenAI-hoz külön kell hozzáférést igényelni.

- Telepítse a Pythont: <https://www.python.org/>
- Hozzon létre egy Azure OpenAI Service-erőforrást. A létrehozáshoz tekintse meg ezt az útmutatót: [erőforrás létrehozása](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Az API-kulcs és a végpont megkeresése

Ezen a ponton meg kell adnia a `openai` könyvtárnak, hogy melyik API-kulcsot használja. Az API-kulcs megkereséséhez lépjen az Azure OpenAI-erőforrás „Keys and Endpoint” szakaszába, és másolja ki a „Key 1” értékét.

![A Keys and Endpoint erőforráspanel az Azure Portalon](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Most, hogy kimásolta ezeket az adatokat, állítsuk be a könyvtárakat a használatukra.

> [!NOTE]
> Érdemes az API-kulcsot külön kezelni a kódtól. Ezt környezeti változókkal teheti meg.
>
> - Állítsa be a következő környezeti változót: `OPENAI_API_KEY` az API-kulcsára.
>   `export OPENAI_API_KEY='sk-...'`

### Azure-konfiguráció beállítása

Ha az Azure OpenAI-t használja (amely ma már a Microsoft Foundry része), az alábbi módon végezheti el a konfigurációt. A szabványos `OpenAI` ügyfelet használjuk, amely az Azure OpenAI `/openai/v1/` végpontjára mutat, működik a Responses API-val, és nincs szüksége a következőre: `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

A fentiekben a következőket állítjuk be:

- `api_key`: ez az API-kulcs, amelyet az Azure Portalon vagy a Microsoft Foundry portálon talál.
- `base_url`: ez a Foundry-erőforrás végpontja, amelyhez hozzá van fűzve a `/openai/v1/` . A stabil v1 végpont az OpenAI és az Azure OpenAI esetében is működik, a következő kezelése nélkül: `api_version` .

> [!NOTE] > `os.environ` környezeti változókat olvas be. Használhatja például a következő környezeti változók beolvasására: `AZURE_OPENAI_API_KEY` és `AZURE_OPENAI_ENDPOINT`. Állítsa be ezeket a környezeti változókat a terminálban, vagy használjon egy ilyen könyvtárat: `dotenv`.

## Szöveg generálása

Szöveget a Responses API használatával, a `responses.create` metódussal generálhat. Íme egy példa:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

A fenti kódban létrehozunk egy választ, és megadjuk a használni kívánt modellt és a promptot. Ezután kiírjuk a generált szöveget a következőn keresztül: `response.output_text`.

### Többfordulós beszélgetések

A Responses API egyfordulós szöveggeneráláshoz és többfordulós csevegőbotokhoz is jól használható: az üzenetek listáját a következőben adhatja meg: `input` , így építve fel a beszélgetést:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Erről a funkcióról egy későbbi fejezetben lesz szó.

## Gyakorlat – az első szöveggeneráló alkalmazás

Most, hogy megtanultuk az openai telepítését és konfigurálását, ideje elkészíteni az első szöveggeneráló alkalmazását. Ehhez kövesse az alábbi lépéseket:

1. Hozzon létre egy virtuális környezetet, és telepítse az openai könyvtárat:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Ha Windowst használ, írja be ezt: `venv\Scripts\activate` a következő helyett: `source venv/bin/activate`.

   > [!NOTE]
   > Az Azure OpenAI-kulcs megkereséséhez lépjen ide: [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) , keressen rá erre: `Open AI` , válassza ki ezt: `Open AI resource` , majd válassza ki ezt: `Keys and Endpoint` , és másolja ki a következő értékét: `Key 1` .

1. Hozza létre az _app.py_ fájlt, és írja bele a következő kódot:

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
   > Ha a közvetlen OpenAI-szolgáltatást használja (nem az Azure-t), használja ezt: `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (nincs `base_url`) , és üzembe helyezési név helyett adjon meg egy modellnevet, például: `gpt-6-luna` . Tekintse meg a következőt: [szolgáltatóspecifikus életciklus-áttekintés](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); az Azure és a közvetlen OpenAI eltérő ütemezést követ.

   Az alábbihoz hasonló kimenetet kell látnia:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Különböző típusú promptok különböző feladatokhoz

Most már látta, hogyan generálhat szöveget egy prompttal. Egy működő programja is van, amelyet módosíthat különböző típusú szövegek generálásához.

A promptok mindenféle feladatra használhatók. Például:

- **Egy adott típusú szöveg generálása**. Generálhat például verset, kvízkérdéseket és így tovább.
- **Információ keresése**. Promptokkal információkat kereshet, például így: „Mit jelent a CORS a webfejlesztésben?”
- **Kód generálása**. Promptokkal kódot is generálhat, például e-mail-címek ellenőrzésére szolgáló reguláris kifejezést, vagy akár egy teljes programot, például webalkalmazást.

## Gyakorlatiasabb felhasználási példa: receptgenerátor

Képzelje el, hogy vannak otthon hozzávalói, és szeretne főzni valamit. Ehhez receptre van szüksége. Receptek kereséséhez használhat keresőmotort vagy egy LLM-et is.

Írhat például egy ilyen promptot:

> „Mutass 5 receptet az alábbi hozzávalókból készíthető ételekhez: csirke, burgonya és sárgarépa. Minden receptnél sorold fel az összes felhasznált hozzávalót.”

A fenti promptra az alábbihoz hasonló választ kaphat:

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

Ez nagyszerű eredmény, már tudom, mit főzzek. Ezen a ponton a következő fejlesztések lehetnek hasznosak:

- Azoknak a hozzávalóknak a kiszűrése, amelyeket nem szeretek, vagy amelyekre allergiás vagyok.
- Bevásárlólista készítése arra az esetre, ha nincs otthon minden hozzávaló.

A fenti esetekhez adjunk hozzá egy további promptot:

> „Kérlek, távolítsd el a fokhagymát tartalmazó recepteket, mert allergiás vagyok rá, és cseréld le őket másokra. Készíts bevásárlólistát is a receptekhez, figyelembe véve, hogy csirke, burgonya és sárgarépa már van otthon.”

Most új eredményt kap, mégpedig:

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

Megkapta az öt receptet, amelyekben nem szerepel fokhagyma, valamint egy bevásárlólistát is, amely figyelembe veszi, mi van már otthon.

## Gyakorlat – receptgenerátor készítése

Most, hogy végigjátszottunk egy forgatókönyvet, írjunk hozzá illeszkedő kódot. Ehhez kövesse az alábbi lépéseket:

1. Használja kiindulópontként a meglévő _app.py_ fájlt
1. Keresse meg a következő változót: `prompt` , és módosítsa a kódját a következőre:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Ha most futtatja a kódot, az alábbihoz hasonló kimenetet kell látnia:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > MEGJEGYZÉS: Az LLM nem determinisztikus, ezért a program minden futtatásakor eltérő eredményt kaphat.

   Remek, nézzük meg, hogyan javíthatunk rajta. A fejlesztéshez rugalmassá kell tennünk a kódot, hogy a hozzávalók és a receptek száma módosítható legyen.

1. Módosítsuk a kódot a következőképpen:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   A kód próbafuttatása például így nézhet ki:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Továbbfejlesztés szűrővel és bevásárlólistával

Most már van egy működő, receptek előállítására képes alkalmazásunk, amely rugalmas: a receptek számát és a felhasznált hozzávalókat is a felhasználó adja meg.

A további fejlesztéshez a következőket szeretnénk hozzáadni:

- **Hozzávalók kiszűrése**. Szeretnénk kiszűrni azokat a hozzávalókat, amelyeket nem szeretünk, vagy amelyekre allergiásak vagyunk. Ehhez módosíthatjuk a meglévő promptot, és hozzáadhatunk egy szűrési feltételt a végéhez, például így:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Fent hozzáadjuk a következőt: `{filter}` a prompt végéhez, és a szűrési értéket is bekérjük a felhasználótól.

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

  Mint látható, minden tejet tartalmazó receptet kiszűrtünk. Ha azonban laktózérzékeny, a sajtot tartalmazó recepteket is érdemes kiszűrnie, ezért fontos a pontos megfogalmazás.

- **Bevásárlólista készítése**. Bevásárlólistát szeretnénk készíteni annak figyelembevételével, hogy mi van már otthon.

  Ezt a funkciót megpróbálhatjuk egyetlen prompttal megoldani, vagy két promptra is bonthatjuk. Próbáljuk ki az utóbbi megközelítést. Ehhez egy további prompt hozzáadását javasoljuk, de ahhoz, hogy ez működjön, az első prompt eredményét kontextusként hozzá kell adnunk a másodikhoz.

  Keresse meg a kódban azt a részt, amely kiírja az első prompt eredményét, és adja hozzá alá a következő kódot:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Figyelje meg a következőket:

  1. Új promptot állítunk össze úgy, hogy az első prompt eredményét hozzáadjuk az új prompthoz:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Új kérést küldünk, de figyelembe vesszük az első promptban kért tokenek számát is, ezért ezúttal azt mondjuk, hogy `max_output_tokens` 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Próbáljuk ki ezt a kódot, és máris a következő kimenetet kapjuk:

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

Eddig működő kódunk van, de néhány módosítással még tovább javíthatunk rajta. Néhány teendő:

- **A titkok elkülönítése a kódtól**, például az API-kulcs. A titkoknak nincs helyük a kódban; biztonságos helyen kell tárolni őket. A titkok kódtól való elkülönítésére környezeti változókat és olyan könyvtárakat használhatunk, mint a `python-dotenv` amellyel fájlból tölthetjük be őket. Így nézne ki ez a kódban:

  1. Hozz létre egy `.env` fájlt a következő tartalommal:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Megjegyzés: a Microsoft Foundryban használt Azure OpenAI esetében ehelyett a következő környezeti változókat kell beállítanod:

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

- **Néhány szó a tokenek hosszáról**. Érdemes átgondolnunk, hány tokenre van szükségünk a kívánt szöveg előállításához. A tokenek pénzbe kerülnek, ezért lehetőség szerint próbáljunk takarékosan bánni velük. Például megfogalmazhatjuk úgy a promptot, hogy kevesebb tokenre legyen szükség?

  A felhasznált tokenek számának módosításához használhatod a `max_output_tokens` paramétert. Ha például 100 tokent szeretnél használni, így teheted meg:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Kísérletezés a hőmérséklettel**. A hőmérsékletet eddig nem említettük, pedig fontos tényező a program működésében. Minél magasabb a hőmérséklet értéke, annál véletlenszerűbb lesz a kimenet. Ezzel szemben minél alacsonyabb a hőmérséklet értéke, annál kiszámíthatóbb lesz a kimenet. Gondold át, szeretnél-e változatosságot a kimenetben.

  A hőmérséklet módosításához használhatod a `temperature` paramétert. Ha például 0,5-ös hőmérsékletet szeretnél beállítani, így teheted meg:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Megjegyzés: minél közelebb van az érték az 1,0-hez, annál változatosabb lesz a kimenet.

- **A mintavételezés a modelltől és a reasoning beállításától függ**. Ezek a példák a következőt használják: `gpt-6-luna` kikapcsolt reasoninggel. A `githubmodels-*` hőmérséklettel foglalkozó jegyzetfüzetek és a JavaScript-példa a Chat Completions szolgáltatást használják, ezért ezeknél a következők vannak beállítva: `reasoning_effort="none"` és `max_completion_tokens` ehelyett. A hőmérsékletek összehasonlításakor tartsd meg ezt a beállítást. A régebbi `gpt-5-mini` példák nem támogatták ezeket a mintavételezési beállításokat, és a korábban használt, hosztolt Llama-modell választása a felülvizsgálati határidő előtt megszűnik. Reasoning engedélyezése mellett futó modell esetén használd a következőt:
  - **Prompttervezés** – egyértelmű utasítások, példák és strukturált kimenet (lásd a leckét: [04 – Prompttervezés](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) veszi át a mintavételezési beállítások szerepét.
  - **Reasoning-beállítások** – az olyan paraméterek, mint a reasoning mértéke/és a részletesség, a reasoning mélységét állítják szembe a késleltetéssel és a költséggel.

  Nézd meg a [GPT-6 paramétereire vonatkozó útmutatót](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) és az [Azure reasoning-támogatását](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) mielőtt modellt váltasz. Egy reasoningre képes modell nem feltétlenül fogadja el automatikusan a mintavételezési beállításokat. Az alacsony tokenkorlátba a reasoning tokenek is beleszámítanak, ezért ezekben a rövid gyakorlatokban kikapcsoljuk a reasoninget, hogy maradjon hely a látható kimenetnek.

## Feladat

Ehhez a feladathoz te választhatod ki, mit szeretnél létrehozni.

Íme néhány javaslat:

- Módosítsd tovább a receptgeneráló alkalmazást. Kísérletezz a hőmérséklet értékeivel és a promptokkal, hogy lásd, mit tudsz kihozni belőle.
- Készíts egy „tanulótársat”. Az alkalmazásnak képesnek kell lennie egy adott témával – például a Pythonnal – kapcsolatos kérdések megválaszolására. Használhatsz például ilyen promptokat: „Mi az adott fogalom a Pythonban?”, vagy kérheted azt is, hogy mutasson kódot egy adott témához.
- Történelmi bot: keltsd életre a történelmet! Kérd meg a botot, hogy játsszon el egy történelmi személyiséget, majd kérdezd az életéről és a koráról.

## Megoldás

### Tanulótárs

Alább találsz egy kezdő promptot; nézd meg, hogyan használhatod, és alakítsd kedvedre.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Történelmi bot

Íme néhány használható prompt:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Tudásellenőrzés

Mit szabályoz a hőmérséklet fogalma?

1. Azt szabályozza, mennyire véletlenszerű a kimenet.
1. A válasz hosszát szabályozza.
1. A felhasznált tokenek számát szabályozza.

## 🚀 Kihívás

A feladaton dolgozva próbálkozz különböző hőmérsékleti értékekkel: állítsd 0-ra, 0,5-re és 1-re. Ne feledd, hogy a 0 jelenti a legkevésbé változatos, az 1 pedig a legváltozatosabb kimenetet. Melyik érték működik a legjobban az alkalmazásodhoz?

## Szép munka! Folytasd a tanulást

A lecke elvégzése után nézd meg a [Generatív MI-tanulási gyűjteményünket](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) hogy tovább bővítsd a generatív MI-vel kapcsolatos tudásodat!

Lépj tovább a 7. leckére, ahol megnézzük, hogyan lehet [csevegőalkalmazásokat készíteni](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->