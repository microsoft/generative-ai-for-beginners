# Kuunda Programu za Kuzalisha Maandishi

[![Kuunda Programu za Kuzalisha Maandishi](../../../translated_images/sw/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Bofya picha iliyo hapo juu ili kutazama video ya somo hili)_

Kufikia sasa katika mtaala huu umeona dhana za msingi kama vile vidokezo (prompts) na hata taaluma nzima inayoitwa "uhandisi wa vidokezo". Zana nyingi unazoweza kutumia, kama ChatGPT, Office 365, Microsoft Power Platform na nyinginezo, hukuwezesha kutumia vidokezo ili kutimiza jambo fulani.

Ili kuongeza matumizi ya aina hii kwenye programu, unahitaji kuelewa dhana kama vile vidokezo, ukamilishaji wa maandishi na kuchagua maktaba ya kutumia. Hayo ndiyo hasa utakayojifunza katika sura hii.

## Utangulizi

Katika sura hii, utafanya yafuatayo:

- Jifunze kuhusu maktaba ya openai na dhana zake za msingi.
- Unda programu ya kuzalisha maandishi kwa kutumia openai.
- Elewa jinsi ya kutumia dhana kama vile kidokezo, halijoto na tokeni ili kuunda programu ya kuzalisha maandishi.

## Malengo ya kujifunza

Mwishoni mwa somo hili, utaweza:

- Kueleza programu ya kuzalisha maandishi ni nini.
- Kuunda programu ya kuzalisha maandishi kwa kutumia openai.
- Kusanidi programu yako itumie tokeni nyingi au chache, na pia kubadilisha halijoto ili kupata matokeo tofauti.

## Programu ya kuzalisha maandishi ni nini?

Kwa kawaida unapounda programu, huwa na aina fulani ya kiolesura kama hiki:

- Inayotumia amri. Programu za koni ni programu za kawaida ambamo unaandika amri na kutekeleza kazi. Kwa mfano, `git` ni programu inayotumia amri.
- Kiolesura cha mtumiaji (UI). Baadhi ya programu zina violesura vya picha vya mtumiaji (GUIs) ambamo unabofya vitufe, unaingiza maandishi, unachagua chaguo na mengineyo.

### Programu za koni na za kiolesura cha mtumiaji zina mipaka

Linganisha na programu inayotumia amri ambamo unaandika amri:

- **Ina mipaka**. Huwezi kuandika amri yoyote tu, ni zile tu zinazotumika na programu.
- **Lugha mahususi**. Baadhi ya programu zinaunga mkono lugha nyingi, lakini kwa chaguo-msingi programu huundwa kwa lugha mahususi, hata kama unaweza kuongeza usaidizi wa lugha nyingine.

### Faida za programu za kuzalisha maandishi

Basi, programu ya kuzalisha maandishi inatofautianaje?

Katika programu ya kuzalisha maandishi, una unyumbufu zaidi; huna mipaka ya seti ya amri au lugha mahususi ya kuingiza. Badala yake, unaweza kutumia lugha ya kawaida kuwasiliana na programu. Faida nyingine ni kwamba tayari unatumia chanzo cha data kilichofunzwa kwa mkusanyiko mkubwa wa taarifa, ilhali programu ya kawaida inaweza kuwa na mipaka ya taarifa zilizo kwenye hifadhidata.

### Ninaweza kuunda nini kwa kutumia programu ya kuzalisha maandishi?

Kuna mambo mengi unayoweza kuunda. Kwa mfano:

- **Chatbot**. Chatbot inayojibu maswali kuhusu mada, kama vile kampuni yako na bidhaa zake, inaweza kufaa sana.
- **Msaidizi**. LLM zinafaa sana kwa mambo kama kufupisha maandishi, kupata maarifa kutoka kwenye maandishi, kuandika maandishi kama wasifu na mengineyo.
- **Msaidizi wa msimbo**. Kulingana na modeli ya lugha unayotumia, unaweza kuunda msaidizi wa msimbo unaokusaidia kuandika msimbo. Kwa mfano, unaweza kutumia bidhaa kama GitHub Copilot na pia ChatGPT kukusaidia kuandika msimbo.

## Ninawezaje kuanza?

Unahitaji kutafuta njia ya kuunganisha na LLM, jambo ambalo kwa kawaida huhusisha mbinu mbili zifuatazo:

- Tumia API. Hapa unatuma maombi ya wavuti yenye kidokezo chako na kupokea maandishi yaliyotengenezwa.
- Tumia maktaba. Maktaba huficha ugumu wa miito ya API na kurahisisha matumizi yake.

Kwa Microsoft Foundry, fuata [usanidi wa mtoa huduma na mzunguko wa maisha](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
kabla ya kusambaza. Sampuli ya [mapishi ya Python inayojitegemea](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
inaunga mkono ufunguo wa rasilimali unaoruhusiwa au [uthibitishaji usiotumia ufunguo wa Microsoft Entra ID](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Mabadiliko hayo ya uthibitishaji yanatumika kwa hati hii pekee; daftari na
mifano ya TypeScript itaendelea kutumia usanidi wake wa ufunguo ulioandikwa kwenye nyaraka.

## Maktaba/SDK

Kuna maktaba kadhaa zinazojulikana za kufanya kazi na LLM, kama vile:

- **openai**, maktaba hii hurahisisha kuunganisha na modeli yako na kutuma vidokezo.

Pia kuna maktaba zinazofanya kazi katika kiwango cha juu zaidi, kama vile:

- **Langchain**. Langchain inajulikana sana na inasaidia Python.
- **Semantic Kernel**. Semantic Kernel ni maktaba ya Microsoft inayounga mkono lugha za C#, Python na Java.

## Programu yako ya kwanza kwa kutumia openai

Hebu tuone jinsi tunavyoweza kuunda programu yetu ya kwanza, maktaba tunazohitaji, kiasi kinachohitajika na kadhalika.

### Sakinisha openai

Kuna maktaba nyingi za kuwasiliana na OpenAI au Azure OpenAI. Pia inawezekana kutumia lugha nyingi za programu kama C#, Python, JavaScript, Java na nyinginezo. Tumechagua kutumia maktaba ya `openai` Python, kwa hivyo tutaitumia `pip` kuisakinisha.

```bash
pip install openai
```

### Unda rasilimali

Unahitaji kutekeleza hatua zifuatazo:

- Fungua akaunti kwenye Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Pata ufikiaji wa Azure OpenAI. Nenda kwenye [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) na uombe ufikiaji.

  > [!NOTE]
  > Wakati wa kuandika haya, unahitaji kutuma ombi la ufikiaji wa Azure OpenAI.

- Sakinisha Python <https://www.python.org/>
- Umeunda rasilimali ya Azure OpenAI Service. Tazama mwongozo huu wa jinsi ya [kuunda rasilimali](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Tafuta ufunguo wa API na sehemu ya mwisho

Katika hatua hii, unahitaji kuiambia maktaba yako ya `openai` jinsi ya kutumia ufunguo wa API. Ili kupata ufunguo wako wa API, nenda kwenye sehemu ya "Keys and Endpoint" ya rasilimali yako ya Azure OpenAI na unakili thamani ya "Key 1".

![Paneli ya rasilimali ya Keys and Endpoint kwenye Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Sasa kwa kuwa umenakili taarifa hizi, hebu tuzielekeze maktaba zitumie taarifa hizo.

> [!NOTE]
> Ni vyema kutenganisha ufunguo wako wa API na msimbo wako. Unaweza kufanya hivyo kwa kutumia vigeu vya mazingira.
>
> - Weka kigeu cha mazingira `OPENAI_API_KEY` kiwe na ufunguo wako wa API.
>   `export OPENAI_API_KEY='sk-...'`

### Sanidi usanidi wa Azure

Ikiwa unatumia Azure OpenAI (ambayo sasa ni sehemu ya Microsoft Foundry), hivi ndivyo unavyosanidi. Tunatumia `OpenAI` client ya kawaida iliyoelekezwa kwenye sehemu ya mwisho ya Azure OpenAI `/openai/v1/` , inayofanya kazi na Responses API na haihitaji `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Katika msimbo ulio hapo juu tunaweka yafuatayo:

- `api_key`, huu ni ufunguo wako wa API unaopatikana kwenye Azure Portal au Microsoft Foundry portal.
- `base_url`, hii ni sehemu ya mwisho ya rasilimali yako ya Foundry iliyo na `/openai/v1/` imeongezwa. Sehemu ya mwisho thabiti ya v1 hufanya kazi kwenye OpenAI na Azure OpenAI bila usimamizi wa `api_version` .

> [!NOTE] > `os.environ` husoma vigeu vya mazingira. Unaweza kuitumia kusoma vigeu vya mazingira kama vile `AZURE_OPENAI_API_KEY` na `AZURE_OPENAI_ENDPOINT`. Weka vigeu hivi vya mazingira kwenye terminal yako au kwa kutumia maktaba kama `dotenv`.

## Zalisha maandishi

Njia ya kuzalisha maandishi ni kutumia Responses API kupitia mbinu ya `responses.create` . Huu hapa mfano:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Katika msimbo ulio hapo juu, tunaunda jibu na kupitisha modeli tunayotaka kutumia pamoja na kidokezo. Kisha tunachapisha maandishi yaliyotengenezwa kupitia `response.output_text`.

### Mazungumzo ya zamu nyingi

Responses API inafaa kwa uzalishaji wa maandishi wa zamu moja na chatbots za zamu nyingi pia - unatoa orodha ya ujumbe katika `input` ili kuendeleza mazungumzo:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Tutazungumzia zaidi utendaji huu katika sura inayofuata.

## Zoezi - programu yako ya kwanza ya kuzalisha maandishi

Sasa kwa kuwa tumejifunza jinsi ya kusanidi na kuweka mipangilio ya openai, ni wakati wa kuunda programu yako ya kwanza ya kuzalisha maandishi. Ili kuunda programu yako, fuata hatua hizi:

1. Unda mazingira pepe na usakinishe openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Ikiwa unatumia Windows, andika `venv\Scripts\activate` badala ya `source venv/bin/activate`.

   > [!NOTE]
   > Tafuta ufunguo wako wa Azure OpenAI kwa kwenda kwenye [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) na utafute `Open AI` kisha uchague `Open AI resource` halafu uchague `Keys and Endpoint` na unakili thamani ya `Key 1` .

1. Unda faili ya _app.py_ na uiweke msimbo ufuatao:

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
   > Ikiwa unatumia OpenAI ya kawaida (si Azure), tumia `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (bila `base_url`) na upitishe jina la modeli kama vile `gpt-6-luna` badala ya jina la deployment. Angalia [ukaguzi wa mzunguko wa maisha wa mtoa huduma husika](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure na OpenAI ya moja kwa moja zina ratiba tofauti.

   Unapaswa kuona matokeo kama haya:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Aina tofauti za vidokezo kwa mambo tofauti

Sasa umeona jinsi ya kuzalisha maandishi kwa kutumia kidokezo. Hata una programu inayofanya kazi ambayo unaweza kurekebisha na kubadilisha ili kuzalisha aina tofauti za maandishi.

Vidokezo vinaweza kutumika kwa kazi za aina nyingi. Kwa mfano:

- **Zalisha aina fulani ya maandishi**. Kwa mfano, unaweza kuzalisha shairi, maswali ya chemsha bongo na kadhalika.
- **Tafuta taarifa**. Unaweza kutumia vidokezo kutafuta taarifa kama katika mfano ufuatao: 'CORS inamaanisha nini katika uundaji wa wavuti?'.
- **Zalisha msimbo**. Unaweza kutumia vidokezo kuzalisha msimbo, kwa mfano kuunda usemi wa kawaida wa kuthibitisha barua pepe, au hata kuzalisha programu nzima kama programu ya wavuti.

## Matumizi ya vitendo zaidi: jenereta ya mapishi

Fikiria una viungo nyumbani na unataka kupika kitu. Kwa hilo, unahitaji kichocheo. Njia moja ya kupata mapishi ni kutumia injini ya utafutaji, au unaweza kutumia LLM.

Unaweza kuandika kidokezo kama hiki:

> "Nionyeshe mapishi 5 ya mlo wenye viungo vifuatavyo: kuku, viazi na karoti. Kwa kila kichocheo, orodhesha viungo vyote vilivyotumika"

Kwa kuzingatia kidokezo kilicho hapo juu, unaweza kupata jibu linalofanana na hili:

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

Matokeo haya ni mazuri, najua cha kupika. Katika hatua hii, maboresho yanayoweza kusaidia ni:

- Kuondoa viungo nisivyovipenda au ambavyo nina mzio navyo.
- Kutengeneza orodha ya ununuzi endapo sina viungo vyote nyumbani.

Kwa hali zilizo hapo juu, tuongeze kidokezo kingine:

> "Tafadhali ondoa mapishi yenye kitunguu saumu kwa kuwa nina mzio nacho na ukibadilishe na kitu kingine. Pia, tafadhali tengeneza orodha ya ununuzi ya mapishi hayo ukizingatia kwamba tayari nina kuku, viazi na karoti nyumbani."

Sasa una matokeo mapya, yaani:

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

Hayo ndiyo mapishi yako matano, bila kutaja kitunguu saumu, na pia una orodha ya ununuzi inayozingatia vitu ambavyo tayari unavyo nyumbani.

## Zoezi - unda jenereta ya mapishi

Sasa kwa kuwa tumejaribu hali fulani, hebu tuandike msimbo unaotekeleza hali iliyoonyeshwa. Ili kufanya hivyo, fuata hatua hizi:

1. Tumia faili iliyopo ya _app.py_ kama mahali pa kuanzia
1. Tafuta kigeu cha `prompt` na ubadilishe msimbo wake uwe kama ifuatavyo:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Ukiendesha msimbo sasa, unapaswa kuona matokeo yanayofanana na haya:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > KUMBUKA, LLM yako haina matokeo yanayobainika kwa uhakika, kwa hivyo unaweza kupata matokeo tofauti kila unapotekeleza programu.

   Vizuri, hebu tuone jinsi tunavyoweza kuboresha mambo. Ili kuyaboresha, tunataka kuhakikisha kwamba msimbo unaweza kunyumbulika, ili viungo na idadi ya mapishi viweze kubadilishwa na kurekebishwa.

1. Hebu tubadilishe msimbo kwa njia ifuatayo:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Ukiendesha msimbo kwa majaribio, matokeo yanaweza kuwa hivi:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Boresha kwa kuongeza kichujio na orodha ya ununuzi

Sasa tuna programu inayofanya kazi na inayoweza kuzalisha mapishi, na inaweza kunyumbulika kwa kuwa hutegemea maingizo kutoka kwa mtumiaji, kwa idadi ya mapishi na pia viungo vinavyotumika.

Ili kuiboresha zaidi, tunataka kuongeza yafuatayo:

- **Chuja viungo**. Tunataka kuweza kuchuja viungo tusivyovipenda au ambavyo tuna mzio navyo. Ili kufanya mabadiliko haya, tunaweza kuhariri kidokezo chetu kilichopo na kuongeza sharti la kuchuja mwishoni mwake kama hivi:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Hapo juu, tunaongeza `{filter}` mwishoni mwa kidokezo na pia tunanasa thamani ya kichujio kutoka kwa mtumiaji.

  Mfano wa ingizo la kuendesha programu sasa unaweza kuwa hivi:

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

  Kama unavyoona, mapishi yoyote yenye maziwa yamechujwa na kuondolewa. Lakini ikiwa huvumilii lactose, unaweza pia kutaka kuchuja mapishi yenye jibini, kwa hivyo unahitaji kubainisha hilo wazi.

- **Tengeneza orodha ya ununuzi**. Tunataka kutengeneza orodha ya ununuzi kwa kuzingatia vitu ambavyo tayari tunavyo nyumbani.

  Kwa utendaji huu, tunaweza kujaribu kutatua kila kitu kwa kidokezo kimoja au kukigawanya katika vidokezo viwili. Hebu tujaribu mbinu ya pili. Hapa tunapendekeza kuongeza kidokezo kingine, lakini ili kifanye kazi, tunahitaji kuongeza matokeo ya kidokezo cha kwanza kama muktadha wa kidokezo cha pili.

  Tafuta sehemu ya msimbo inayochapisha matokeo kutoka kwa kidokezo cha kwanza na uongeze msimbo ufuatao chini yake:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Zingatia yafuatayo:

  1. Tunaunda kidokezo kipya kwa kuongeza matokeo kutoka kwenye kidokezo cha kwanza kwenye kidokezo kipya:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Tunatuma ombi jipya, huku pia tukizingatia idadi ya tokeni tulizoomba kwenye kidokezo cha kwanza, kwa hiyo wakati huu tunasema `max_output_tokens` ni 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Tukijaribu msimbo huu, sasa tunapata matokeo yafuatayo:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Boresha usanidi wako

Kufikia hapa tuna msimbo unaofanya kazi, lakini kuna marekebisho kadhaa tunayopaswa kufanya ili kuboresha mambo zaidi. Baadhi ya mambo tunayopaswa kufanya ni:

- **Tenganisha siri na msimbo**, kama vile ufunguo wa API. Siri hazipaswi kuwekwa kwenye msimbo na zinapaswa kuhifadhiwa mahali salama. Ili kutenganisha siri na msimbo, tunaweza kutumia vigezo vya mazingira na maktaba kama vile `python-dotenv` ili kuzipakia kutoka kwenye faili. Hivi ndivyo hilo lingeonekana kwenye msimbo:

  1. Unda faili ya `.env` yenye maudhui yafuatayo:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Kumbuka, kwa Azure OpenAI katika Microsoft Foundry, unahitaji kuweka vigezo vifuatavyo vya mazingira badala yake:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     Kwenye msimbo, ungepakia vigezo vya mazingira hivi:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Neno kuhusu urefu wa tokeni**. Tunapaswa kuzingatia ni tokeni ngapi tunahitaji ili kutoa maandishi tunayotaka. Tokeni hugharimu pesa, kwa hiyo inapowezekana, tunapaswa kujaribu kutumia tokeni chache kadiri iwezekanavyo. Kwa mfano, je, tunaweza kuandika kidokezo kwa namna ambayo itaturuhusu kutumia tokeni chache?

  Ili kubadilisha tokeni zinazotumika, unaweza kutumia kigezo cha `max_output_tokens` Kwa mfano, ikiwa unataka kutumia tokeni 100, ungefanya hivi:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Kufanya majaribio ya halijoto**. Hatujataja halijoto hadi sasa, lakini ni kipengele muhimu kinachoathiri utendaji wa programu yetu. Kadiri thamani ya halijoto inavyokuwa juu, ndivyo matokeo yanavyokuwa ya nasibu zaidi. Kinyume chake, kadiri thamani ya halijoto inavyokuwa chini, ndivyo matokeo yanavyotabirika zaidi. Fikiria kama unataka matokeo yako yawe na tofauti au la.

  Ili kubadilisha halijoto, unaweza kutumia kigezo cha `temperature` Kwa mfano, ikiwa unataka kutumia halijoto ya 0.5, ungefanya hivi:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Kumbuka, kadiri thamani inavyokaribia 1.0, ndivyo matokeo yanavyokuwa na tofauti zaidi.

- **Uchukuaji sampuli hutegemea modeli na mipangilio ya reasoning**. Mifano hii hutumia `gpt-6-luna` huku reasoning ikiwa imezimwa. Daftari za `githubmodels-*` temperature na sampuli ya JavaScript hutumia Chat Completions, kwa hiyo huweka `reasoning_effort="none"` na `max_completion_tokens` badala yake. Tumia mipangilio hiyo unapolinganisha halijoto. Sampuli za zamani za `gpt-5-mini` hazikuunga mkono vidhibiti hivi vya uchukuaji sampuli, na chaguo la awali la Llama lililopangishwa linaondolewa kabla ya tarehe ya mwisho ya ukaguzi wetu. Kwa modeli inayotumia reasoning, tumia:
  - **Uhandisi wa vidokezo** - maagizo yaliyo wazi, mifano na matokeo yaliyopangwa (tazama somo [04 - Uhandisi wa Vidokezo](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) ndizo hufanya kazi iliyokuwa ikifanywa na vidhibiti vya uchukuaji sampuli.
  - **Vidhibiti vya reasoning** - vigezo kama vile kiwango cha reasoning/na verbosity hupima kina cha reasoning dhidi ya ucheleweshaji na gharama.

  Angalia [mwongozo wa vigezo wa GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) na [usaidizi wa Azure kwa reasoning](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) kabla ya kubadilisha modeli. Modeli inayoweza kutumia reasoning haikubali vidhibiti vya uchukuaji sampuli moja kwa moja. Kikomo kidogo cha tokeni pia huhesabu tokeni za reasoning, kwa hiyo mazoezi haya mafupi huzima reasoning ili kubakisha nafasi kwa matokeo yanayoonekana.

## Kazi ya kufanya

Kwa kazi hii, unaweza kuchagua unachotaka kujenga.

Haya hapa baadhi ya mapendekezo:

- Boresha zaidi programu ya kutengeneza mapishi. Jaribu thamani mbalimbali za halijoto na vidokezo ili kuona utakachoweza kupata.
- Tengeneza "msaidizi wa masomo". Programu hii inapaswa kuweza kujibu maswali kuhusu mada fulani, kwa mfano Python. Unaweza kutumia vidokezo kama "Mada fulani katika Python ni nini?" au kidokezo kinachosema, nionyeshe msimbo kuhusu mada fulani, na kadhalika.
- Boti ya historia: ifanye historia iwe hai. Ielekeze boti icheze nafasi ya mhusika fulani wa kihistoria, kisha iulize maswali kuhusu maisha na nyakati zake.

## Suluhisho

### Msaidizi wa masomo

Hapa chini kuna kidokezo cha kuanzia; angalia jinsi unavyoweza kukitumia na kukirekebisha upendavyo.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Boti ya historia

Hapa kuna baadhi ya vidokezo unavyoweza kutumia:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Jaribio la maarifa

Dhana ya halijoto hufanya nini?

1. Hudhibiti kiwango cha nasibu cha matokeo.
1. Hudhibiti ukubwa wa jibu.
1. Hudhibiti idadi ya tokeni zinazotumika.

## 🚀 Changamoto

Unapofanya kazi ya kufanya, jaribu kubadilisha halijoto; jaribu kuiweka kuwa 0, 0.5 na 1. Kumbuka kwamba 0 ina tofauti chache zaidi na 1 ina tofauti nyingi zaidi. Ni thamani gani inayofanya kazi vizuri zaidi kwa programu yako?

## Kazi nzuri! Endelea na masomo yako

Baada ya kukamilisha somo hili, angalia [mkusanyiko wetu wa mafunzo ya Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ili kuendelea kuongeza ujuzi wako wa Generative AI!

Nenda kwenye Somo la 7, ambako tutaangalia jinsi ya [kujenga programu za mazungumzo](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->