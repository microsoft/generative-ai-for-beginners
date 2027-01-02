# Pagbuo ng mga Application para sa Pagbuo ng Teksto

[![Pagbuo ng mga Application para sa Pagbuo ng Teksto](../../../translated_images/tl/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(I-click ang larawan sa itaas para mapanood ang video ng araling ito)_

Nakita mo na sa kurikulum na ito ang mahahalagang konsepto tulad ng mga prompt at maging ang buong larangan na tinatawag na “prompt engineering.” Sinusuportahan ng maraming tool na maaari mong gamitin, gaya ng ChatGPT, Office 365, Microsoft Power Platform at iba pa, ang paggamit ng mga prompt para magawa ang isang bagay.

Para maidagdag mo ang ganitong karanasan sa isang app, kailangan mong maunawaan ang mga konsepto tulad ng mga prompt at completion, at pumili ng library na gagamitin. Iyan mismo ang matututuhan mo sa kabanatang ito.

## Panimula

Sa kabanatang ito, ikaw ay:

- Matututo tungkol sa library na openai at sa mga pangunahing konsepto nito.
- Bubuo ng app para sa pagbuo ng teksto gamit ang openai.
- Mauunawaan kung paano gamitin ang mga konsepto tulad ng prompt, temperature, at token para bumuo ng app para sa pagbuo ng teksto.

## Mga layunin sa pagkatuto

Sa pagtatapos ng araling ito, magagawa mong:

- Ipaliwanag kung ano ang app para sa pagbuo ng teksto.
- Bumuo ng app para sa pagbuo ng teksto gamit ang openai.
- I-configure ang app mo para gumamit ng mas marami o mas kaunting token, at baguhin din ang temperature para mag-iba ang output.

## Ano ang app para sa pagbuo ng teksto?

Karaniwan, kapag bumubuo ka ng app, mayroon itong interface na katulad ng sumusunod:

- Batay sa command. Karaniwang app ang mga console app kung saan nagta-type ka ng command at isinasagawa nito ang isang gawain. Halimbawa, `git` ay app na batay sa command.
- User interface (UI). May mga app na may mga graphical user interface (GUI) kung saan nagki-click ka ng mga button, naglalagay ng teksto, pumipili ng mga opsyon at iba pa.

### May mga limitasyon ang mga console at UI app

Ihambing ito sa isang app na batay sa command kung saan nagta-type ka ng command:

- **Limitado ito**. Hindi ka basta makakapag-type ng kahit anong command; ang mga command lang na sinusuportahan ng app ang maaari mong gamitin.
- **Nakadepende sa wika**. May mga app na sumusuporta sa maraming wika, pero bilang default, ginawa ang app para sa isang partikular na wika, kahit na maaari kang magdagdag ng suporta sa iba pang wika.

### Mga benepisyo ng mga app para sa pagbuo ng teksto

Kung gayon, paano naiiba ang app para sa pagbuo ng teksto?

Sa app para sa pagbuo ng teksto, mas malaya kang kumilos at hindi ka limitado sa isang takdang hanay ng mga command o sa isang partikular na wikang ginagamit sa input. Sa halip, maaari kang gumamit ng natural na wika para makipag-ugnayan sa app. Isa pang benepisyo nito ay nakikipag-ugnayan ka na sa isang pinagmumulan ng datos na sinanay gamit ang napakalawak na koleksiyon ng impormasyon, samantalang maaaring limitado sa laman ng database ang isang tradisyonal na app.

### Ano ang maaari kong buuin gamit ang app para sa pagbuo ng teksto?

Maraming bagay ang maaari mong buuin. Halimbawa:

- **Chatbot**. Maaaring angkop ang chatbot na sumasagot sa mga tanong tungkol sa mga paksa gaya ng kompanya mo at mga produkto nito.
- **Pantulong**. Mahusay ang mga LLM sa mga gawaing tulad ng pagbubuod ng teksto, pagkuha ng mga insight mula sa teksto, at paggawa ng mga tekstong gaya ng résumé at iba pa.
- **Katulong sa code**. Depende sa modelong pangwika na gagamitin mo, maaari kang bumuo ng katulong sa code na tutulong sa iyong magsulat ng code. Halimbawa, maaari kang gumamit ng produkto gaya ng GitHub Copilot gayundin ng ChatGPT para tulungan kang magsulat ng code.

## Paano ako magsisimula?

Kailangan mong humanap ng paraan para maisama ang isang LLM, na karaniwang ginagawa sa pamamagitan ng sumusunod na dalawang paraan:

- Gumamit ng API. Dito, bubuo ka ng mga web request na may prompt mo at makakatanggap ka ng nabuong teksto.
- Gumamit ng library. Pinapadali ng mga library ang paggamit sa pamamagitan ng pagsasama-sama ng mga API call.

Para sa Microsoft Foundry, sundin ang [pag-setup ng provider at lifecycle](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
bago mag-deploy. Sinusuportahan ng [standalone na halimbawang recipe sa Python](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
ang paggamit ng alinman sa pinahihintulutang resource key o [pagpapatotoo sa Microsoft Entra ID nang walang key](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Para lang sa script na ito ang pagpapalit ng paraan ng pagpapatotoo; nananatili sa nakadokumentong pag-setup na gumagamit ng key ang mga notebook at
halimbawa sa TypeScript.

## Mga library/SDK

May ilang kilalang library para sa paggamit ng mga LLM, gaya ng:

- **openai**, pinapadali ng library na ito ang pagkonekta sa modelo mo at pagpapadala rito ng mga prompt.

Mayroon ding mga library na mas mataas ang antas ng operasyon, gaya ng:

- **Langchain**. Kilala ang Langchain at sinusuportahan nito ang Python.
- **Semantic Kernel**. Ang Semantic Kernel ay isang library ng Microsoft na sumusuporta sa mga wikang C#, Python, at Java.

## Unang app gamit ang openai

Tingnan natin kung paano natin mabubuo ang unang app natin, kung anong mga library ang kailangan natin, kung gaano karami ang kakailanganin at iba pa.

### I-install ang openai

Maraming library para makipag-ugnayan sa OpenAI o Azure OpenAI. Maaari ring gumamit ng iba't ibang programming language gaya ng C#, Python, JavaScript, Java at iba pa. Pinili naming gamitin ang `openai` library ng Python, kaya gagamitin namin ang `pip` para i-install ito.

```bash
pip install openai
```

### Gumawa ng resource

Kailangan mong gawin ang mga sumusunod na hakbang:

- Gumawa ng account sa Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Kumuha ng access sa Azure OpenAI. Pumunta sa [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) at humiling ng access.

  > [!NOTE]
  > Sa oras ng pagsulat nito, kailangan mong mag-apply para makakuha ng access sa Azure OpenAI.

- I-install ang Python <https://www.python.org/>
- Gumawa ng resource para sa Azure OpenAI Service. Tingnan ang gabay na ito kung paano [gumawa ng resource](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Hanapin ang API key at endpoint

Sa puntong ito, kailangan mong sabihin sa iyong `openai` library kung aling API key ang gagamitin. Para hanapin ang API key mo, pumunta sa seksyong “Keys and Endpoint” ng Azure OpenAI resource mo at kopyahin ang value na “Key 1”.

![Resource blade na Keys and Endpoint sa Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Ngayong nakopya mo na ang impormasyong ito, sabihin naman natin sa mga library na gamitin ito.

> [!NOTE]
> Mainam na ihiwalay ang API key mo sa code mo. Magagawa mo ito sa pamamagitan ng paggamit ng mga environment variable.
>
> - Itakda ang environment variable `OPENAI_API_KEY` sa API key mo.
>   `export OPENAI_API_KEY='sk-...'`

### I-configure ang Azure

Kung gumagamit ka ng Azure OpenAI (na bahagi na ngayon ng Microsoft Foundry), narito kung paano ito i-configure. Gagamitin natin ang karaniwang `OpenAI` client na nakaturo sa Azure OpenAI `/openai/v1/` endpoint, na gumagana sa Responses API at hindi nangangailangan ng `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Sa itaas, itinatakda natin ang sumusunod:

- `api_key`, ito ang API key mo na makikita sa Azure Portal o Microsoft Foundry portal.
- `base_url`, ito ang endpoint ng Foundry resource mo na dinagdagan ng `/openai/v1/` . Gumagana ang stable v1 endpoint sa OpenAI at Azure OpenAI nang walang `api_version` pamamahala.

> [!NOTE] > `os.environ` nagbabasa ng mga environment variable. Magagamit mo ito para basahin ang mga environment variable gaya ng `AZURE_OPENAI_API_KEY` at `AZURE_OPENAI_ENDPOINT`. Itakda ang mga environment variable na ito sa terminal mo o gumamit ng library gaya ng `dotenv`.

## Bumuo ng teksto

Para bumuo ng teksto, gamitin ang Responses API sa pamamagitan ng `responses.create` method. Narito ang isang halimbawa:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Sa code sa itaas, gumagawa tayo ng response at ipinapasa rito ang modelong gusto nating gamitin at ang prompt. Pagkatapos, ipinapakita natin ang nabuong teksto gamit ang `response.output_text`.

### Mga pag-uusap na may maraming palitan

Angkop ang Responses API kapwa para sa pagbuo ng teksto sa iisang palitan at para sa mga chatbot na may maraming palitan — nagbibigay ka ng listahan ng mga mensahe sa `input` para bumuo ng pag-uusap:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Tatalakayin pa ang kakayahang ito sa susunod na kabanata.

## Pagsasanay — ang una mong app para sa pagbuo ng teksto

Ngayong natutuhan na natin kung paano i-set up at i-configure ang openai, oras na para buuin ang una mong app para sa pagbuo ng teksto. Para buuin ang app mo, sundin ang mga hakbang na ito:

1. Gumawa ng virtual environment at i-install ang openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Kung Windows ang gamit mo, i-type ang `venv\Scripts\activate` sa halip na `source venv/bin/activate`.

   > [!NOTE]
   > Hanapin ang Azure OpenAI key mo sa pamamagitan ng pagpunta sa [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) at paghahanap sa `Open AI` at piliin ang `Open AI resource` pagkatapos ay piliin ang `Keys and Endpoint` at kopyahin ang value na `Key 1` .

1. Gumawa ng _app.py_ file at ilagay dito ang sumusunod na code:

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
   > Kung karaniwang OpenAI ang ginagamit mo (at hindi Azure), gamitin ang `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (huwag `base_url`) at magpasa ng pangalan ng modelo gaya ng `gpt-6-luna` sa halip na pangalan ng deployment. Tingnan ang [pagsusuri sa lifecycle na partikular sa provider](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); magkaiba ang mga iskedyul ng Azure at direktang OpenAI.

   Dapat ay makakita ka ng output na katulad ng sumusunod:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Iba't ibang uri ng prompt para sa iba't ibang gawain

Nakita mo na kung paano bumuo ng teksto gamit ang prompt. Mayroon ka na ring programang tumatakbo na maaari mong baguhin para makabuo ng iba't ibang uri ng teksto.

Maraming uri ng gawain ang maaaring gamitan ng mga prompt. Halimbawa:

- **Bumuo ng isang uri ng teksto**. Halimbawa, maaari kang bumuo ng tula, mga tanong para sa pagsusulit at iba pa.
- **Maghanap ng impormasyon**. Maaari kang gumamit ng mga prompt para maghanap ng impormasyon, gaya ng halimbawang ito: “Ano ang ibig sabihin ng CORS sa web development?”
- **Bumuo ng code**. Maaari kang gumamit ng mga prompt para bumuo ng code, halimbawa, gumawa ng regular expression na ginagamit para patunayan ang mga email o kaya naman ay bumuo ng isang buong programa, gaya ng web app.

## Isang mas praktikal na gamit: generator ng recipe

Isipin mong may mga sangkap ka sa bahay at gusto mong magluto. Kailangan mo ng recipe para rito. Maaari kang gumamit ng search engine para maghanap ng mga recipe o kaya ay gumamit ng LLM.

Maaari kang sumulat ng prompt na gaya nito:

> “Magpakita sa akin ng 5 recipe para sa pagkaing may mga sumusunod na sangkap: manok, patatas, at karot. Ilahad ang lahat ng sangkap na ginamit sa bawat recipe.”

Batay sa prompt sa itaas, maaari kang makakuha ng sagot na katulad nito:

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

Maganda ang kinalabasang ito; alam ko na kung ano ang lulutuin ko. Sa puntong ito, makatutulong ang mga sumusunod na pagpapahusay:

- Alisin ang mga sangkap na hindi ko gusto o kung saan ako alerdyik.
- Gumawa ng listahan ng bibilhin kung wala ako sa bahay ng lahat ng sangkap.

Para sa mga sitwasyon sa itaas, magdagdag tayo ng isa pang prompt:

> “Pakialis ang mga recipe na may bawang dahil alerdyik ako rito, at palitan ito ng ibang sangkap. Gumawa rin ng listahan ng mga bibilhin para sa mga recipe, at isaalang-alang na mayroon na ako sa bahay ng manok, patatas, at karot.”

Mayroon ka na ngayong bagong resulta, gaya nito:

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

Iyan ang limang recipe mo na walang binanggit na bawang, at mayroon ka na ring listahan ng mga bibilhin na isinasaalang-alang ang mga sangkap na mayroon ka na sa bahay.

## Pagsasanay — bumuo ng generator ng recipe

Ngayong nailarawan na natin ang isang sitwasyon, sumulat naman tayo ng code para maisakatuparan ito. Para gawin iyon, sundin ang mga hakbang na ito:

1. Gamitin ang kasalukuyang _app.py_ file bilang panimulang punto
1. Hanapin ang `prompt` variable at palitan ang code nito ng sumusunod:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Kapag pinatakbo mo na ngayon ang code, dapat ay makakita ka ng output na katulad nito:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > PAALALA: hindi deterministiko ang LLM mo, kaya maaaring iba-iba ang makuha mong resulta sa tuwing patatakbuhin mo ang program.

   Ayos, tingnan natin kung paano pa natin mapagbubuti ito. Para mapahusay ito, gusto nating tiyaking flexible ang code para mabago ang mga sangkap at bilang ng mga recipe.

1. Baguhin natin ang code sa ganitong paraan:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Ganito ang maaaring kalabasan kapag sinubukan mong patakbuhin ang code:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Pagbutihin sa pamamagitan ng pagdaragdag ng filter at listahan ng bibilhin

Mayroon na tayong gumaganang app na kayang gumawa ng mga recipe at flexible ito dahil nakadepende ito sa mga input ng user — kapwa sa bilang ng mga recipe at sa mga sangkap na gagamitin.

Para lalo pa itong mapahusay, gusto nating idagdag ang sumusunod:

- **Salain ang mga sangkap**. Gusto nating maalis ang mga sangkap na hindi natin gusto o kung saan tayo alerdyik. Para magawa ang pagbabagong ito, maaari nating i-edit ang kasalukuyang prompt at magdagdag ng kundisyon ng filter sa dulo nito, gaya nito:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Sa itaas, idinagdag natin ang `{filter}` sa dulo ng prompt at kinukuha rin natin mula sa user ang halaga ng filter.

  Ganito na ang maaaring maging input kapag pinatakbo ang program:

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

  Gaya ng nakikita mo, naalis sa filter ang anumang recipe na may gatas. Pero kung lactose intolerant ka, maaaring gusto mo ring alisin sa filter ang mga recipe na may keso, kaya kailangang malinaw ang tagubilin.

- **Gumawa ng listahan ng bibilhin**. Gusto nating gumawa ng listahan ng mga bibilhin na isinasaalang-alang ang mga mayroon na tayo sa bahay.

  Para sa kakayahang ito, maaari nating subukang lutasin ang lahat sa iisang prompt o hatiin ito sa dalawang prompt. Subukan natin ang huling paraan. Iminumungkahi rito ang pagdaragdag ng isa pang prompt, pero para gumana iyon, kailangan nating idagdag ang resulta ng unang prompt bilang konteksto sa kasunod na prompt.

  Hanapin sa code ang bahaging nagpi-print ng resulta mula sa unang prompt at idagdag sa ibaba nito ang sumusunod na code:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Tandaan ang sumusunod:

  1. Bumubuo tayo ng bagong prompt sa pamamagitan ng pagdaragdag ng resulta mula sa unang prompt sa bagong prompt:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Gumagawa tayo ng bagong kahilingan, pero isinasaalang-alang din ang bilang ng mga token na hiniling natin sa unang prompt, kaya sa pagkakataong ito ay sinasabi natin `max_output_tokens` ay 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Sinubukan natin ang code na ito, at narito ang kinalabasang output:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Pagandahin ang iyong setup

Sa ngayon, mayroon tayong code na gumagana, pero may ilang pagbabagong dapat nating gawin para mas mapahusay pa ito. Narito ang ilan sa mga dapat nating gawin:

- **Ihiwalay ang mga lihim na impormasyon sa code**, gaya ng API key. Hindi dapat ilagay sa code ang mga lihim na impormasyon; dapat itago ang mga ito sa isang ligtas na lokasyon. Para ihiwalay ang mga lihim na impormasyon sa code, maaari tayong gumamit ng mga variable sa kapaligiran at mga library gaya ng `python-dotenv` para i-load ang mga ito mula sa isang file. Ganito ang magiging hitsura nito sa code:

  1. Gumawa ng `.env` file na may sumusunod na nilalaman:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Tandaan, para sa Azure OpenAI sa Microsoft Foundry, kailangan mong itakda sa halip ang mga sumusunod na variable sa kapaligiran:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     Sa code, ganito mo ilo-load ang mga variable sa kapaligiran:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Kaunti tungkol sa haba ng mga token**. Dapat nating isaalang-alang kung ilang token ang kailangan nating buuin para makuha ang tekstong gusto natin. May bayad ang mga token, kaya hangga't maaari, dapat nating tipirin ang paggamit ng mga ito. Halimbawa, maaari ba nating baguhin ang pagkakasabi ng prompt para mas kaunting token ang magamit?

  Para baguhin ang mga token na gagamitin, maaari mong gamitin ang `max_output_tokens` parameter. Halimbawa, kung gusto mong gumamit ng 100 token, ganito ang gagawin mo:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Mag-eksperimento sa temperature**. Hindi pa natin nababanggit ang temperature, pero mahalaga ito sa konteksto ng paggana ng ating programa. Kung mas mataas ang halaga ng temperature, mas magiging random ang output. Sa kabilang banda, kung mas mababa ang halaga ng temperature, mas magiging mahuhulaan ang output. Pag-isipan kung gusto mo ng pagkakaiba-iba sa output mo.

  Para baguhin ang temperature, maaari mong gamitin ang `temperature` parameter. Halimbawa, kung gusto mong gumamit ng temperature na 0.5, ganito ang gagawin mo:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Tandaan, kapag mas malapit sa 1.0, mas nagiging iba-iba ang output.

- **Nakadepende sa modelo at setting ng pangangatwiran ang sampling**. Ginagamit ng mga halimbawang ito ang `gpt-6-luna` na hindi pinagana ang pangangatwiran. Ginagamit naman ng mga notebook tungkol sa temperature at ng JavaScript sample ang Chat Completions, kaya itinatakda nila ang `githubmodels-*` at `reasoning_effort="none"` sa halip. Panatilihin ang setting na iyon kapag naghahambing ng mga temperature. Hindi sinusuportahan ng mga mas lumang `max_completion_tokens` sample ang mga kontrol na ito sa sampling, at ang dating naka-host na Llama na opsyon ay ititigil bago ang takdang petsa ng aming pagsusuri. Para sa modelong gumagana nang naka-enable ang pangangatwiran, gamitin ang: `gpt-5-mini` Pagdidisenyo ng prompt
  - **- malinaw na mga tagubilin, halimbawa, at nakaayos na output** - malinaw na mga tagubilin, halimbawa, at nakaayos na output (tingnan ang aralin [04 - Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) ang pumapalit sa mga kontrol sa sampling.
  - **Mga kontrol sa pangangatwiran** - mga parameter gaya ng antas ng pagsisikap sa pangangatwiran/pinagpapalit ng verbosity ang lalim ng pangangatwiran at ang latency at gastos.

  Tingnan ang [gabay sa mga parameter ng GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) at [suporta ng Azure para sa pangangatwiran](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) bago magpalit ng modelo. Hindi awtomatikong tumatanggap ng mga kontrol sa sampling ang modelong may kakayahang mangatwiran. Kasama rin sa maliit na limitasyon ng token ang mga token para sa pangangatwiran, kaya hindi pinapagana ang pangangatwiran sa maiikling pagsasanay na ito upang magkaroon ng puwang para sa nakikitang output.

## Takdang-aralin

Para sa takdang-araling ito, ikaw ang pipili kung ano ang gagawin.

Narito ang ilang mungkahi:

- Baguhin pa ang recipe generator app para mapahusay ito. Subukan ang iba't ibang halaga ng temperature at mga prompt para makita kung ano ang magagawa mo.
- Bumuo ng isang “study buddy.” Dapat makasagot ang app na ito ng mga tanong tungkol sa isang paksa, gaya ng Python. Maaari kang gumamit ng mga prompt tulad ng “Ano ang isang partikular na paksa sa Python?” o prompt na nagsasabing magpakita ng code tungkol sa isang partikular na paksa, at iba pa.
- History bot: buhayin ang kasaysayan sa pamamagitan ng pag-uutos sa bot na gumanap bilang isang partikular na tauhan sa kasaysayan, at pagtatanong dito tungkol sa buhay at panahon ng tauhang iyon.

## Solusyon

### Study buddy

Nasa ibaba ang panimulang prompt. Tingnan kung paano mo ito magagamit at mababago ayon sa gusto mo.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### History bot

Narito ang ilang prompt na maaari mong gamitin:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Pagsusuri sa kaalaman

Ano ang ginagawa ng konsepto ng temperature?

1. Kinokontrol nito kung gaano ka-random ang output.
1. Kinokontrol nito kung gaano kahaba ang sagot.
1. Kinokontrol nito kung ilang token ang ginagamit.

## 🚀 Hamon

Habang ginagawa mo ang takdang-aralin, subukang baguhin ang temperature at itakda ito sa 0, 0.5, at 1. Tandaan na pinakamaliit ang pagkakaiba-iba sa 0 at pinakamalaki naman sa 1. Aling halaga ang pinakamahusay para sa app mo?

## Mahusay na ginawa! Ipagpatuloy ang pag-aaral

Pagkatapos mong tapusin ang araling ito, tingnan ang aming [koleksiyon ng pag-aaral tungkol sa Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para higit pang mapalawak ang iyong kaalaman tungkol sa Generative AI!

Pumunta sa Aralin 7, kung saan titingnan natin kung paano [bumuo ng mga chat application](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->