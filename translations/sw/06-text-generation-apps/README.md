# Kujenga Programu za Uzalishaji wa Maandishi

[![Kujenga Programu za Uzalishaji wa Maandishi](../../../translated_images/sw/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Bofya picha iliyo hapo juu ili kutazama video ya somo hili)_

Kufikia sasa katika mtaala huu, umeona kwamba kuna dhana za msingi kama vile vidokezo na hata taaluma nzima inayoitwa "uhandisi wa vidokezo". Zana nyingi unazoweza kutumia kama ChatGPT, Office 365, Microsoft Power Platform na nyinginezo, hukuwezesha kutumia vidokezo ili kutimiza jambo fulani.

Ili kuongeza matumizi kama hayo kwenye programu, unahitaji kuelewa dhana kama vile vidokezo, ukamilishaji na kuchagua maktaba ya kutumia. Hayo ndiyo hasa utakayojifunza katika sura hii.

## Utangulizi

Katika sura hii, utajifunza:

- Kuhusu maktaba ya openai na dhana zake za msingi.
- Kujenga programu ya uzalishaji wa maandishi kwa kutumia openai.
- Kuelewa jinsi ya kutumia dhana kama kidokezo, halijoto na tokeni ili kujenga programu ya uzalishaji wa maandishi.

## Malengo ya kujifunza

Mwishoni mwa somo hili, utaweza:

- Kueleza programu ya uzalishaji wa maandishi ni nini.
- Kujenga programu ya uzalishaji wa maandishi kwa kutumia openai.
- Kusanidi programu yako ili itumie tokeni nyingi au chache, na pia kubadilisha halijoto ili kupata matokeo mbalimbali.

## Programu ya uzalishaji wa maandishi ni nini?

Kwa kawaida unapojenga programu, huwa na aina fulani ya kiolesura kama hiki:

- Inayotegemea amri. Programu za koni ni programu za kawaida ambamo unaandika amri nayo hutekeleza kazi. Kwa mfano, `git` ni programu inayotegemea amri.
- Kiolesura cha mtumiaji (UI). Baadhi ya programu zina violesura vya picha vya mtumiaji (GUIs) ambapo unabofya vitufe, unaingiza maandishi, unachagua chaguo na mengineyo.

### Programu za koni na za kiolesura cha mtumiaji zina mipaka

Linganisha na programu inayotegemea amri ambamo unaandika amri:

- **Ina mipaka**. Huwezi tu kuandika amri yoyote, ni zile tu zinazotumika na programu.
- **Hutegemea lugha mahususi**. Baadhi ya programu hutumia lugha nyingi, lakini kwa chaguomsingi programu huundwa kwa ajili ya lugha mahususi, hata kama unaweza kuongeza usaidizi wa lugha nyingine.

### Faida za programu za uzalishaji wa maandishi

Kwa hiyo, programu ya uzalishaji wa maandishi inatofautianaje?

Katika programu ya uzalishaji wa maandishi, una uwezo mpana zaidi wa kubadilika; hufungwi na seti ya amri au lugha mahususi ya ingizo. Badala yake, unaweza kutumia lugha ya kawaida kuwasiliana na programu. Faida nyingine ni kwamba tayari unaingiliana na chanzo cha data kilichofunzwa kwa mkusanyiko mkubwa wa taarifa, ilhali programu ya kawaida inaweza kuwa na mipaka ya taarifa zilizo kwenye hifadhidata.

### Ninaweza kujenga nini kwa kutumia programu ya uzalishaji wa maandishi?

Kuna mambo mengi unayoweza kujenga. Kwa mfano:

- **Chatbot**. Chatbot inayojibu maswali kuhusu mada kama vile kampuni yako na bidhaa zake inaweza kufaa.
- **Msaidizi**. LLMs hufanya vizuri sana katika mambo kama kufupisha maandishi, kupata maarifa kutoka kwenye maandishi, kutengeneza maandishi kama wasifu na mengineyo.
- **Msaidizi wa msimbo**. Kulingana na modeli ya lugha unayotumia, unaweza kujenga msaidizi wa msimbo anayekusaidia kuandika msimbo. Kwa mfano, unaweza kutumia bidhaa kama GitHub Copilot pamoja na ChatGPT kukusaidia kuandika msimbo.

## Ninawezaje kuanza?

Unahitaji kutafuta njia ya kuunganishwa na LLM, ambayo kwa kawaida huhusisha mbinu mbili zifuatazo:

- Tumia API. Hapa unatengeneza maombi ya wavuti pamoja na kidokezo chako na kupata maandishi yaliyotengenezwa.
- Tumia maktaba. Maktaba huficha maelezo ya miito ya API na kuifanya iwe rahisi zaidi kuitumia.

## Maktaba/SDKs

Kuna maktaba kadhaa zinazojulikana za kufanya kazi na LLMs kama vile:

- **openai**, maktaba hii hurahisisha kuunganisha kwenye modeli yako na kutuma vidokezo.

Kisha kuna maktaba zinazofanya kazi katika kiwango cha juu zaidi kama vile:

- **Langchain**. Langchain inajulikana sana na hutumia Python.
- **Semantic Kernel**. Semantic Kernel ni maktaba ya Microsoft inayotumia lugha za C#, Python na Java.

## Programu ya kwanza kwa kutumia openai

Hebu tuone jinsi tunavyoweza kujenga programu yetu ya kwanza, maktaba tunazohitaji, kiasi kinachohitajika na kadhalika.

### Kusakinisha openai

Kuna maktaba nyingi za kuwasiliana na OpenAI au Azure OpenAI. Pia inawezekana kutumia lugha nyingi za programu kama C#, Python, JavaScript, Java na nyinginezo. Tumechagua kutumia maktaba ya Python ya `openai`, kwa hiyo tutatumia `pip` kuisakinisha.

```bash
pip install openai
```

### Kuunda rasilimali

Unahitaji kutekeleza hatua zifuatazo:

- Fungua akaunti kwenye Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Pata ufikiaji wa Azure OpenAI. Nenda kwenye [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) na uombe ufikiaji.

  > [!NOTE]
  > Wakati wa kuandika haya, unahitaji kuomba ufikiaji wa Azure OpenAI.

- Sakinisha Python <https://www.python.org/>
- Uwe umeunda rasilimali ya Azure OpenAI Service. Tazama mwongozo huu wa jinsi ya [kuunda rasilimali](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Kutafuta ufunguo wa API na sehemu ya mwisho

Kwa hatua hii, unahitaji kuiambia maktaba yako ya `openai` itumie ufunguo gani wa API. Ili kupata ufunguo wako wa API, nenda kwenye sehemu ya "Keys and Endpoint" ya rasilimali yako ya Azure OpenAI na unakili thamani ya "Key 1".

![Kidirisha cha rasilimali cha Keys and Endpoint katika Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Sasa kwa kuwa umenakili maelezo haya, hebu tuyaelekeze maktaba iyatumie.

> [!NOTE]
> Ni vyema kutenganisha ufunguo wako wa API na msimbo wako. Unaweza kufanya hivyo kwa kutumia vigeu vya mazingira.
>
> - Weka kigeu cha mazingira `OPENAI_API_KEY` kiwe na ufunguo wako wa API.
>   `export OPENAI_API_KEY='sk-...'`

### Kusanidi Azure

Ikiwa unatumia Azure OpenAI (sasa ni sehemu ya Microsoft Foundry), hivi ndivyo unavyosanidi. Tunatumia mteja wa kawaida wa `OpenAI` unaoelekezwa kwenye sehemu ya mwisho ya Azure OpenAI `/openai/v1/`, ambayo hufanya kazi na Responses API na haihitaji `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Hapo juu tunaweka yafuatayo:

- `api_key`, huu ni ufunguo wako wa API unaopatikana kwenye Azure Portal au Microsoft Foundry portal.
- `base_url`, hii ni sehemu ya mwisho ya rasilimali yako ya Foundry ikiwa na `/openai/v1/` iliyoongezwa. Sehemu ya mwisho thabiti ya v1 hufanya kazi kwenye OpenAI na Azure OpenAI bila usimamizi wa `api_version`.

> [!NOTE] > `os.environ` husoma vigeu vya mazingira. Unaweza kuitumia kusoma vigeu vya mazingira kama `AZURE_OPENAI_API_KEY` na `AZURE_OPENAI_ENDPOINT`. Weka vigeu hivi vya mazingira kwenye terminal yako au kwa kutumia maktaba kama `dotenv`.

## Kuzalisha maandishi

Njia ya kuzalisha maandishi ni kutumia Responses API kupitia mbinu ya `responses.create`. Huu hapa mfano:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Katika msimbo ulio hapo juu, tunaunda jibu na kupitisha modeli tunayotaka kutumia pamoja na kidokezo. Kisha tunachapisha maandishi yaliyotengenezwa kupitia `response.output_text`.

### Mazungumzo ya zamu nyingi

Responses API inafaa sana kwa uzalishaji wa maandishi wa zamu moja na chatbot za zamu nyingi - unatoa orodha ya ujumbe katika `input` ili kuunda mazungumzo:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Tutazungumzia zaidi utendaji huu katika sura ijayo.

## Zoezi - programu yako ya kwanza ya uzalishaji wa maandishi

Sasa kwa kuwa tumejifunza jinsi ya kusanidi na kuweka openai, ni wakati wa kujenga programu yako ya kwanza ya uzalishaji wa maandishi. Ili kujenga programu yako, fuata hatua hizi:

1. Unda mazingira pepe na usakinishe openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Ikiwa unatumia Windows, andika `venv\Scripts\activate` badala ya `source venv/bin/activate`.

   > [!NOTE]
   > Tafuta ufunguo wako wa Azure OpenAI kwa kwenda kwenye [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) na utafute `Open AI`, uchague `Open AI resource` kisha uchague `Keys and Endpoint` na unakili thamani ya `Key 1`.

1. Unda faili ya _app.py_ na uweke msimbo ufuatao:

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
   > Ikiwa unatumia OpenAI ya kawaida (si Azure), tumia `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (bila `base_url`) na upitishe jina la modeli kama `gpt-5-mini` badala ya jina la deployment.

   Unapaswa kuona matokeo kama yafuatayo:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Aina tofauti za vidokezo kwa mambo tofauti

Sasa umeona jinsi ya kuzalisha maandishi kwa kutumia kidokezo. Pia una programu inayofanya kazi ambayo unaweza kurekebisha na kubadilisha ili kuzalisha aina tofauti za maandishi.

Vidokezo vinaweza kutumika kwa kazi za aina mbalimbali. Kwa mfano:

- **Kuzalisha aina fulani ya maandishi**. Kwa mfano, unaweza kuzalisha shairi, maswali ya jaribio na kadhalika.
- **Kutafuta taarifa**. Unaweza kutumia vidokezo kutafuta taarifa kama katika mfano ufuatao: 'CORS inamaanisha nini katika uendelezaji wa wavuti?'.
- **Kuzalisha msimbo**. Unaweza kutumia vidokezo kuzalisha msimbo, kwa mfano kutengeneza usemi wa kawaida unaotumika kuthibitisha barua pepe, au kwa nini usizalishe programu nzima, kama programu ya wavuti?

## Matumizi ya vitendo zaidi: programu ya kutengeneza mapishi

Fikiria una viungo vya chakula nyumbani na unataka kupika kitu. Kwa hilo, unahitaji kichocheo. Njia moja ya kupata mapishi ni kutumia injini ya utafutaji au unaweza kutumia LLM kufanya hivyo.

Unaweza kuandika kidokezo kama hiki:

> "Nionyeshe mapishi 5 ya mlo wenye viungo vifuatavyo: kuku, viazi na karoti. Kwa kila kichocheo, orodhesha viungo vyote vilivyotumika"

Kwa kuzingatia kidokezo kilicho hapo juu, unaweza kupata jibu linalofanana na:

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

Matokeo haya ni mazuri, sasa najua cha kupika. Kwa hatua hii, maboresho yafuatayo yanaweza kuwa na manufaa:

- Kuondoa viungo nisivyovipenda au vinavyonisababishia mzio.
- Kutengeneza orodha ya ununuzi, ikiwa sina viungo vyote nyumbani.

Kwa hali zilizo hapo juu, hebu tuongeze kidokezo kingine:

> "Tafadhali ondoa mapishi yenye kitunguu saumu kwa kuwa nina mzio nacho na ukibadilishe na kitu kingine. Pia, tafadhali tengeneza orodha ya ununuzi ya mapishi hayo, ukizingatia kwamba tayari nina kuku, viazi na karoti nyumbani."

Sasa una matokeo mapya, ambayo ni:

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

## Zoezi - jenga programu ya kutengeneza mapishi

Sasa kwa kuwa tumejaribu hali fulani, hebu tuandike msimbo unaolingana na hali iliyoonyeshwa. Ili kufanya hivyo, fuata hatua hizi:

1. Tumia faili iliyopo ya _app.py_ kama mwanzo
1. Tafuta kigeu cha `prompt` na ubadilishe msimbo wake kuwa huu ufuatao:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Ukiendesha msimbo sasa, unapaswa kuona matokeo yanayofanana na:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > KUMBUKA, LLM yako haibainiki kwa uhakika, kwa hiyo unaweza kupata matokeo tofauti kila wakati unapoendesha programu.

   Vizuri, hebu tuone jinsi tunavyoweza kuboresha mambo. Ili kufanya maboresho, tunataka kuhakikisha msimbo unaweza kubadilika kwa urahisi, ili viungo na idadi ya mapishi viweze kurekebishwa na kubadilishwa.

1. Hebu tubadilishe msimbo kwa njia ifuatayo:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Ukiendesha msimbo huu kwa majaribio, unaweza kupata matokeo kama haya:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Boresha kwa kuongeza kichujio na orodha ya ununuzi

Sasa tuna programu inayofanya kazi na inayoweza kutengeneza mapishi, na inaweza kubadilika kwa kuwa inategemea ingizo la mtumiaji, kwa idadi ya mapishi na pia viungo vinavyotumika.

Ili kuiboresha zaidi, tunataka kuongeza yafuatayo:

- **Chuja viungo**. Tunataka kuweza kuchuja viungo tusivyovipenda au vinavyotusababishia mzio. Ili kufanya mabadiliko haya, tunaweza kuhariri kidokezo chetu kilichopo na kuongeza sharti la kichujio mwishoni kama hivi:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Hapo juu, tunaongeza `{filter}` mwishoni mwa kidokezo na pia tunachukua thamani ya kichujio kutoka kwa mtumiaji.

  Ingizo la mfano wakati wa kuendesha programu sasa linaweza kuwa hivi:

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

  Kama unavyoona, mapishi yoyote yenye maziwa yamechujwa. Lakini, ikiwa huvumilii lactose, huenda ukataka pia kuchuja mapishi yenye jibini, kwa hiyo unahitaji kueleza wazi.

- **Tengeneza orodha ya ununuzi**. Tunataka kutengeneza orodha ya ununuzi, tukizingatia vitu ambavyo tayari tunavyo nyumbani.

  Kwa utendaji huu, tunaweza kujaribu kutatua kila kitu kwa kidokezo kimoja au kugawanya katika vidokezo viwili. Hebu tujaribu njia ya pili. Hapa tunapendekeza kuongeza kidokezo kingine, lakini ili kifanye kazi, tunahitaji kuongeza matokeo ya kidokezo cha kwanza kama muktadha wa kidokezo cha pili.

  Tafuta sehemu ya msimbo inayochapisha matokeo ya kidokezo cha kwanza na uongeze msimbo ufuatao chini yake:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Zingatia yafuatayo:

  1. Tunaunda kidokezo kipya kwa kuongeza matokeo ya kidokezo cha kwanza kwenye kidokezo kipya:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Tunatuma ombi jipya, huku pia tukizingatia idadi ya tokeni tulizoomba katika kidokezo cha kwanza, kwa hiyo safari hii tunasema `max_output_tokens` ni 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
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

Tulicho nacho kufikia sasa ni msimbo unaofanya kazi, lakini kuna marekebisho kadhaa tunayopaswa kufanya ili kuboresha mambo zaidi. Baadhi ya mambo tunayopaswa kufanya ni:

- **Tenganisha siri na msimbo**, kama vile ufunguo wa API. Siri hazipaswi kuwekwa kwenye msimbo na zinapaswa kuhifadhiwa mahali salama. Ili kutenganisha siri na msimbo, tunaweza kutumia vigezo vya mazingira na maktaba kama `python-dotenv` ili kuzipakia kutoka kwenye faili. Hivi ndivyo ambavyo hilo lingeonekana kwenye msimbo:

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

     Kwenye msimbo, ungepakia vigezo vya mazingira kama hivi:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Neno moja kuhusu urefu wa tokeni**. Tunapaswa kuzingatia ni tokeni ngapi tunazohitaji ili kuzalisha maandishi tunayotaka. Tokeni hugharimu pesa, kwa hivyo inapowezekana tunapaswa kujaribu kutumia tokeni chache kadiri iwezekanavyo. Kwa mfano, je, tunaweza kuandika kidokezo kwa namna itakayotuwezesha kutumia tokeni chache?

  Ili kubadilisha idadi ya tokeni zinazotumika, unaweza kutumia kigezo cha `max_output_tokens`. Kwa mfano, ukitaka kutumia tokeni 100, ungefanya hivi:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Kujaribu viwango tofauti vya joto**. Joto ni jambo ambalo hatujalitaja kufikia sasa, lakini ni muktadha muhimu wa jinsi programu yetu inavyofanya kazi. Kadiri thamani ya joto inavyokuwa juu, ndivyo matokeo yatakavyokuwa ya nasibu zaidi. Kinyume chake, kadiri thamani ya joto inavyokuwa chini, ndivyo matokeo yatakavyokuwa yanayotabirika zaidi. Fikiria kama unataka matokeo yako yawe na utofauti au la.

  Ili kubadilisha joto, unaweza kutumia kigezo cha `temperature`. Kwa mfano, ukitaka kutumia joto la 0.5, ungefanya hivi:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Kumbuka, kadiri thamani inavyokaribia 1.0, ndivyo matokeo yanavyokuwa na utofauti zaidi.

- **Miundo ya modeli za kutoa hoja haitumii `temperature`**. Hili ni badiliko muhimu la mwaka 2026. Modeli za sasa kwenye Microsoft Foundry ambazo hazijaondolewa ni **modeli za kutoa hoja** (familia ya GPT-5, mfululizo wa o) - na **hazitumii `temperature` au `top_p`** (wala `max_tokens`; tumia `max_output_tokens`). Ukituma `temperature` kwa `gpt-5-mini` utapata hitilafu ya "parameter not supported". Kwa hiyo, ili kujaribu mfano wa joto ulio hapo juu, elekeza ombi kwenye modeli ambayo bado inasaidia vidhibiti vya sampuli - kwa mfano, modeli huria ya **Llama** kama vile `Llama-3.3-70B-Instruct` kutoka kwenye [orodha ya modeli za Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), inayoitwa kupitia kituo cha mwisho cha Foundry Models / Azure AI Inference (kwa njia ileile na sampuli za `githubmodels-*`). Kwa modeli za kutoa hoja kama GPT-5, unaelekeza matokeo kwa njia tofauti:
  - **Uhandisi wa vidokezo** - maagizo yaliyo wazi, mifano, na matokeo yaliyopangwa (tazama somo [04 - Uhandisi wa Vidokezo](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) hufanya kazi iliyokuwa ikifanywa na vidhibiti vya sampuli.
  - **Vidhibiti vya kutoa hoja** - vigezo kama vile juhudi/urefu wa kutoa hoja huweka uwiano kati ya kina cha kutoa hoja na muda wa kusubiri pamoja na gharama.

  Kwa kifupi: `temperature`/`top_p` bado zinafaa kutumiwa kwenye modeli nyingi (Llama, Mistral, Phi, na familia ya GPT-4.x - ingawa GPT-4.x inakaribia kuondolewa), lakini mwelekeo ni kuelekea uhandisi wa vidokezo + vidhibiti vya kutoa hoja kwenye modeli za kutoa hoja kama GPT-5.

## Kazi

Kwa kazi hii, unaweza kuchagua utakachounda.

Haya hapa baadhi ya mapendekezo:

- Rekebisha programu ya kuzalisha mapishi ili kuiboresha zaidi. Jaribu thamani tofauti za joto na vidokezo ili kuona unachoweza kubuni.
- Unda "msaidizi wa masomo". Programu hii inapaswa kuweza kujibu maswali kuhusu mada fulani, kwa mfano Python. Unaweza kuwa na vidokezo kama "Mada fulani katika Python ni nini?", au unaweza kuwa na kidokezo kinachosema, nionyeshe msimbo wa mada fulani n.k.
- Roboti ya historia: fanya historia iwe hai, agiza roboti icheze nafasi ya mhusika fulani wa kihistoria na uiulize maswali kuhusu maisha yake na nyakati alizoishi.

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

### Roboti ya historia

Hapa kuna baadhi ya vidokezo unavyoweza kutumia:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Jaribio la maarifa

Dhana ya joto hufanya nini?

1. Hudhibiti jinsi matokeo yanavyokuwa ya nasibu.
1. Hudhibiti ukubwa wa jibu.
1. Hudhibiti idadi ya tokeni zinazotumika.

## 🚀 Changamoto

Unapofanya kazi hii, jaribu kubadilisha joto na kulipangia 0, 0.5, na 1. Kumbuka kwamba 0 ina utofauti mdogo zaidi na 1 ina utofauti mkubwa zaidi. Ni thamani gani inayofaa zaidi kwa programu yako?

## Hongera kwa Kazi Nzuri! Endelea Kujifunza

Baada ya kukamilisha somo hili, tembelea [mkusanyiko wetu wa Mafunzo ya AI Zalishi](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ili kuendelea kuongeza maarifa yako kuhusu AI Zalishi!

Nenda kwenye Somo la 7 ambapo tutaangalia jinsi ya [kuunda programu za mazungumzo](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->