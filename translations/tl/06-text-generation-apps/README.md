# Pagbuo ng mga Application para sa Pagbuo ng Teksto

[![Pagbuo ng mga Application para sa Pagbuo ng Teksto](../../../translated_images/tl/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(I-click ang larawan sa itaas para mapanood ang video ng araling ito)_

Nakita mo na sa kurikulum na ito na may mga pangunahing konsepto tulad ng mga prompt at maging isang buong disiplina na tinatawag na "prompt engineering". Maraming tool na maaari mong gamitin, tulad ng ChatGPT, Office 365, Microsoft Power Platform at iba pa, ang sumusuporta sa paggamit ng mga prompt para makamit ang isang bagay.

Para maidagdag mo ang ganitong karanasan sa isang app, kailangan mong maunawaan ang mga konsepto tulad ng mga prompt, completion at pumili ng library na gagamitin. Iyan mismo ang matututuhan mo sa kabanatang ito.

## Panimula

Sa kabanatang ito, ikaw ay:

- Matututo tungkol sa library na openai at sa mga pangunahing konsepto nito.
- Bubuo ng app para sa pagbuo ng teksto gamit ang openai.
- Mauunawaan kung paano gamitin ang mga konsepto tulad ng prompt, temperature, at mga token para bumuo ng app para sa pagbuo ng teksto.

## Mga layunin sa pagkatuto

Sa katapusan ng araling ito, magagawa mong:

- Ipaliwanag kung ano ang app para sa pagbuo ng teksto.
- Bumuo ng app para sa pagbuo ng teksto gamit ang openai.
- I-configure ang app mo para gumamit ng mas marami o mas kaunting token at baguhin din ang temperature, para sa iba't ibang output.

## Ano ang app para sa pagbuo ng teksto?

Karaniwan, kapag bumubuo ka ng app, mayroon itong isang uri ng interface tulad ng sumusunod:

- Batay sa command. Karaniwang app ang mga console app kung saan nagta-type ka ng command at isinasagawa nito ang isang gawain. Halimbawa, ang `git` ay isang app na batay sa command.
- User interface (UI). May graphical user interface (GUI) ang ilang app kung saan nagki-click ka ng mga button, naglalagay ng teksto, pumipili ng mga opsyon at iba pa.

### Limitado ang mga console at UI app

Ihambing ito sa isang app na batay sa command kung saan nagta-type ka ng command:

- **Limitado ito**. Hindi ka basta-basta makakapag-type ng anumang command, kundi ng mga command lang na sinusuportahan ng app.
- **Partikular sa wika**. Sinusuportahan ng ilang app ang maraming wika, pero bilang default, binuo ang app para sa isang partikular na wika, kahit pa maaari kang magdagdag ng suporta para sa iba pang wika.

### Mga pakinabang ng mga app para sa pagbuo ng teksto

Kaya, paano naiiba ang app para sa pagbuo ng teksto?

Sa isang app para sa pagbuo ng teksto, mas malaya kang kumilos; hindi ka limitado sa isang takdang hanay ng mga command o partikular na wika ng input. Sa halip, maaari kang gumamit ng natural na wika para makipag-ugnayan sa app. Isa pang pakinabang ay nakikipag-ugnayan ka na sa isang pinagmumulan ng datos na sinanay gamit ang napakalawak na kalipunan ng impormasyon, samantalang maaaring limitado ang isang tradisyonal na app sa kung ano lang ang nasa database.

### Ano ang maaari kong buuin gamit ang app para sa pagbuo ng teksto?

Maraming bagay ang maaari mong buuin. Halimbawa:

- **Isang chatbot**. Maaaring maging kapaki-pakinabang ang isang chatbot na sumasagot sa mga tanong tungkol sa mga paksa, gaya ng iyong kumpanya at mga produkto nito.
- **Katulong**. Mahusay ang mga LLM sa mga gawaing tulad ng pagbubuod ng teksto, pagkuha ng mga pananaw mula sa teksto, paggawa ng mga teksto tulad ng mga resume at iba pa.
- **Katulong sa code**. Depende sa modelong pangwika na ginagamit mo, maaari kang bumuo ng katulong sa code na tutulong sa iyong magsulat ng code. Halimbawa, maaari kang gumamit ng produktong tulad ng GitHub Copilot gayundin ng ChatGPT para tulungan kang magsulat ng code.

## Paano ako magsisimula?

Kailangan mong humanap ng paraan para maisama ang isang LLM, na karaniwang ginagawa sa pamamagitan ng sumusunod na dalawang paraan:

- Gumamit ng API. Dito, bubuo ka ng mga web request gamit ang iyong prompt at matatanggap mo ang nabuong teksto.
- Gumamit ng library. Tinutulungan ng mga library na balutin ang mga API call at gawing mas madaling gamitin ang mga ito.

## Mga Library/SDK

May ilang kilalang library para sa paggamit ng mga LLM tulad ng:

- **openai**, pinapadali ng library na ito ang pagkonekta sa iyong model at pagpapadala rito ng mga prompt.

Mayroon ding mga library na gumagana sa mas mataas na antas tulad ng:

- **Langchain**. Kilala ang Langchain at sinusuportahan nito ang Python.
- **Semantic Kernel**. Library ng Microsoft ang Semantic Kernel at sinusuportahan nito ang mga wikang C#, Python, at Java.

## Unang app gamit ang openai

Tingnan natin kung paano natin mabubuo ang unang app natin, kung anong mga library ang kailangan natin, gaano karami ang kailangan at iba pa.

### I-install ang openai

Maraming library para makipag-ugnayan sa OpenAI o Azure OpenAI. Maaari ring gumamit ng maraming programming language tulad ng C#, Python, JavaScript, Java at iba pa. Pinili naming gamitin ang Python library na `openai`, kaya gagamitin namin ang `pip` para i-install ito.

```bash
pip install openai
```

### Gumawa ng resource

Kailangan mong isagawa ang mga sumusunod na hakbang:

- Gumawa ng account sa Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Kumuha ng access sa Azure OpenAI. Pumunta sa [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) at humiling ng access.

  > [!NOTE]
  > Sa oras ng pagsulat nito, kailangan mong mag-apply para makakuha ng access sa Azure OpenAI.

- I-install ang Python <https://www.python.org/>
- Nakagawa na ng resource ng Azure OpenAI Service. Tingnan ang gabay na ito kung paano [gumawa ng resource](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Hanapin ang API key at endpoint

Sa puntong ito, kailangan mong sabihin sa library mong `openai` kung aling API key ang gagamitin. Para mahanap ang API key mo, pumunta sa seksyong "Keys and Endpoint" ng resource mo sa Azure OpenAI at kopyahin ang value ng "Key 1".

![Panel ng resource na Keys and Endpoint sa Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Ngayong nakopya mo na ang impormasyong ito, sabihin natin sa mga library na gamitin ito.

> [!NOTE]
> Mainam na ihiwalay ang API key mo sa code mo. Magagawa mo ito sa pamamagitan ng paggamit ng mga environment variable.
>
> - Itakda ang environment variable na `OPENAI_API_KEY` sa API key mo.
>   `export OPENAI_API_KEY='sk-...'`

### I-setup ang configuration ng Azure

Kung gumagamit ka ng Azure OpenAI (bahagi na ngayon ng Microsoft Foundry), narito kung paano i-setup ang configuration. Ginagamit namin ang karaniwang client na `OpenAI` na nakaturo sa endpoint na `/openai/v1/` ng Azure OpenAI. Gumagana ito sa Responses API at hindi nangangailangan ng `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Sa itaas, itinatakda namin ang sumusunod:

- `api_key`, ito ang API key mo na makikita sa Azure Portal o Microsoft Foundry portal.
- `base_url`, ito ang endpoint ng resource mo sa Foundry na dinagdagan ng `/openai/v1/`. Gumagana ang stable v1 endpoint sa OpenAI at Azure OpenAI nang hindi pinamamahalaan ang `api_version`.

> [!NOTE] > Binabasa ng `os.environ` ang mga environment variable. Magagamit mo ito para basahin ang mga environment variable tulad ng `AZURE_OPENAI_API_KEY` at `AZURE_OPENAI_ENDPOINT`. Itakda ang mga environment variable na ito sa terminal mo o sa pamamagitan ng paggamit ng library tulad ng `dotenv`.

## Bumuo ng teksto

Para bumuo ng teksto, gamitin ang Responses API sa pamamagitan ng paraang `responses.create`. Narito ang isang halimbawa:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Sa code sa itaas, gumagawa tayo ng response at ipinapasa rito ang model na gusto nating gamitin at ang prompt. Pagkatapos, ipinapakita natin ang nabuong teksto sa pamamagitan ng `response.output_text`.

### Mga pag-uusap na may maraming palitan

Angkop ang Responses API para sa pagbuo ng teksto na may iisang palitan at para rin sa mga chatbot na may maraming palitan - nagbibigay ka ng listahan ng mga mensahe sa `input` para makabuo ng pag-uusap:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Matututuhan pa ang tungkol sa functionality na ito sa susunod na kabanata.

## Ehersisyo - ang una mong app para sa pagbuo ng teksto

Ngayong natutuhan na natin kung paano i-setup at i-configure ang openai, panahon na para buuin ang una mong app para sa pagbuo ng teksto. Para buuin ang app mo, sundin ang mga hakbang na ito:

1. Gumawa ng virtual environment at i-install ang openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Kung gumagamit ka ng Windows, i-type ang `venv\Scripts\activate` sa halip na `source venv/bin/activate`.

   > [!NOTE]
   > Hanapin ang Azure OpenAI key mo sa pamamagitan ng pagpunta sa [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) at paghahanap sa `Open AI`, piliin ang `Open AI resource`, pagkatapos ay piliin ang `Keys and Endpoint` at kopyahin ang value na `Key 1`.

1. Gumawa ng file na _app.py_ at ilagay rito ang sumusunod na code:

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
   > Kung plain OpenAI ang ginagamit mo (hindi Azure), gamitin ang `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (walang `base_url`) at magpasa ng pangalan ng model tulad ng `gpt-5-mini` sa halip na pangalan ng deployment.

   Dapat kang makakita ng output tulad ng sumusunod:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Iba't ibang uri ng prompt para sa iba't ibang gawain

Nakita mo na ngayon kung paano bumuo ng teksto gamit ang prompt. Mayroon ka na ring tumatakbong program na maaari mong baguhin para makabuo ng iba't ibang uri ng teksto.

Magagamit ang mga prompt para sa iba't ibang uri ng gawain. Halimbawa:

- **Bumuo ng isang uri ng teksto**. Halimbawa, maaari kang bumuo ng tula, mga tanong para sa isang pagsusulit at iba pa.
- **Maghanap ng impormasyon**. Maaari kang gumamit ng mga prompt para maghanap ng impormasyon tulad ng nasa sumusunod na halimbawa: 'Ano ang ibig sabihin ng CORS sa web development?'.
- **Bumuo ng code**. Maaari kang gumamit ng mga prompt para bumuo ng code. Halimbawa, bumuo ng regular expression na ginagamit para patunayan ang mga email, o kaya naman ay bumuo ng buong program, tulad ng web app.

## Mas praktikal na gamit: isang generator ng recipe

Isipin na may mga sangkap ka sa bahay at gusto mong magluto ng kung ano. Para rito, kailangan mo ng recipe. Maaari kang gumamit ng search engine para maghanap ng mga recipe o kaya ay gumamit ng LLM.

Maaari kang sumulat ng prompt na tulad nito:

> "Magpakita sa akin ng 5 recipe ng putahe gamit ang mga sumusunod na sangkap: manok, patatas, at karot. Ilista ang lahat ng sangkap na ginamit sa bawat recipe"

Batay sa prompt sa itaas, maaari kang makatanggap ng sagot na katulad ng:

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

Maganda ang kinalabasan nito, alam ko na kung ano ang lulutuin. Sa puntong ito, narito ang ilang kapaki-pakinabang na pagpapahusay:

- Alisin ang mga sangkap na hindi ko gusto o kung saan ako may allergy.
- Gumawa ng listahan ng bibilhin, kung sakaling wala ako sa bahay ng lahat ng sangkap.

Para sa mga sitwasyon sa itaas, magdagdag tayo ng isa pang prompt:

> "Pakialis ang mga recipe na may bawang dahil may allergy ako rito at palitan ito ng ibang sangkap. Gumawa rin ng listahan ng bibilhin para sa mga recipe, at isaalang-alang na mayroon na akong manok, patatas at karot sa bahay."

May bago ka na ngayong resulta, ito ay:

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

Iyan ang iyong limang recipe, walang binanggit na bawang at mayroon ka ring listahan ng bibilhin na isinasaalang-alang ang mga mayroon ka na sa bahay.

## Ehersisyo - bumuo ng generator ng recipe

Ngayong nasubukan na natin ang isang sitwasyon, magsulat tayo ng code para gayahin ang ipinakitang sitwasyon. Para magawa ito, sundin ang mga hakbang na ito:

1. Gamitin ang kasalukuyang file na _app.py_ bilang panimulang punto
1. Hanapin ang variable na `prompt` at palitan ang code nito ng sumusunod:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Kung patatakbuhin mo na ngayon ang code, dapat kang makakita ng output na katulad ng:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > PAALALA, hindi deterministic ang LLM mo, kaya maaaring iba-iba ang makuha mong resulta sa tuwing patatakbuhin mo ang program.

Mahusay, tingnan natin kung paano natin mapapahusay ito. Para mapahusay ito, gusto nating tiyaking flexible ang code para mabago at maiangkop ang mga sangkap at bilang ng mga recipe.

1. Baguhin natin ang code sa sumusunod na paraan:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Ganito maaaring magmukha ang code kapag sinubukan:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Pagpapahusay sa pamamagitan ng pagdaragdag ng filter at listahan ng bibilhin

Mayroon na tayong gumaganang app na kayang gumawa ng mga recipe at flexible ito dahil nakabatay ito sa mga input mula sa user, kapwa sa bilang ng mga recipe at sa mga sangkap na ginagamit.

Para lalo pa itong mapahusay, gusto nating idagdag ang sumusunod:

- **Salain ang mga sangkap**. Gusto nating maisala ang mga sangkap na hindi natin gusto o kung saan tayo may allergy. Para magawa ang pagbabagong ito, maaari nating i-edit ang kasalukuyan nating prompt at magdagdag ng kundisyon ng filter sa dulo nito, tulad nito:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Sa itaas, idinaragdag natin ang `{filter}` sa dulo ng prompt at kinukuha rin natin sa user ang value ng filter.

  Maaari nang ganito ang maging input kapag pinatakbo ang program:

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

  Gaya ng nakikita mo, na-filter ang lahat ng recipe na may gatas. Pero kung lactose intolerant ka, maaaring gusto mo ring i-filter ang mga recipe na may keso, kaya kailangan mong maging malinaw.

- **Gumawa ng listahan ng bibilhin**. Gusto nating gumawa ng listahan ng bibilhin na isinasaalang-alang ang mga mayroon na tayo sa bahay.

  Para sa functionality na ito, maaari nating subukang lutasin ang lahat gamit ang iisang prompt o hatiin ito sa dalawang prompt. Subukan natin ang huling paraan. Iminumungkahi rito na magdagdag ng isa pang prompt, pero para gumana iyon, kailangan nating idagdag ang resulta ng unang prompt bilang konteksto sa ikalawang prompt.

  Hanapin sa code ang bahaging nagpapakita ng resulta mula sa unang prompt at idagdag ang sumusunod na code sa ibaba nito:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Tandaan ang sumusunod:

  1. Gumagawa tayo ng bagong prompt sa pamamagitan ng pagdaragdag ng resulta mula sa unang prompt sa bagong prompt:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Gumagawa tayo ng bagong request, pero isinasaalang-alang din natin ang bilang ng mga token na hiniling natin sa unang prompt, kaya sa pagkakataong ito, sinasabi nating `max_output_tokens` ay 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     Kapag sinubukan ang code na ito, makukuha natin ang sumusunod na output:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Pagandahin ang setup mo

Ang mayroon tayo sa ngayon ay code na gumagana, pero may ilang pagbabago tayong dapat gawin para mas mapahusay pa ito. Narito ang ilan sa mga dapat nating gawin:

- **Ihiwalay ang mga sikreto sa code**, gaya ng API key. Hindi dapat nasa code ang mga sikreto at dapat itago ang mga ito sa isang ligtas na lokasyon. Para ihiwalay ang mga sikreto sa code, maaari tayong gumamit ng mga environment variable at library gaya ng `python-dotenv` para i-load ang mga ito mula sa isang file. Ganito ang magiging hitsura nito sa code:

  1. Gumawa ng `.env` file na may sumusunod na nilalaman:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Tandaan, para sa Azure OpenAI sa Microsoft Foundry, kailangan mong itakda ang mga sumusunod na environment variable:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     Sa code, ganito mo ilo-load ang mga environment variable:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Paalala tungkol sa haba ng token**. Dapat nating isaalang-alang kung ilang token ang kailangan para mabuo ang tekstong gusto natin. May katumbas na gastos ang mga token, kaya hangga't maaari, dapat nating sikaping maging matipid sa paggamit ng mga ito. Halimbawa, maaari ba nating baguhin ang pagkakalahad ng prompt para mas kaunting token ang magamit?

  Para baguhin ang mga token na gagamitin, maaari mong gamitin ang parameter na `max_output_tokens`. Halimbawa, kung gusto mong gumamit ng 100 token, ganito ang gagawin mo:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Mag-eksperimento sa temperatura**. Hindi pa natin napag-uusapan ang temperatura, pero mahalaga ito sa kung paano gumagana ang ating programa. Kung mas mataas ang value ng temperatura, mas magiging random ang output. Sa kabaligtaran, kung mas mababa ang value ng temperatura, mas magiging mahuhulaan ang output. Isaalang-alang kung gusto mo o hindi ng pagkakaiba-iba sa output mo.

  Para baguhin ang temperatura, maaari mong gamitin ang parameter na `temperature`. Halimbawa, kung gusto mong gumamit ng temperaturang 0.5, ganito ang gagawin mo:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Tandaan, habang mas malapit sa 1.0, mas nagiging iba-iba ang output.

- **Hindi gumagamit ng `temperature` ang mga reasoning model**. Isa itong mahalagang pagbabago sa 2026. Ang kasalukuyang mga model sa Microsoft Foundry na hindi pa ipinahihinto ay mga **reasoning model** (ang pamilya ng GPT-5, at ang o-series) - at **hindi sinusuportahan ng mga ito ang `temperature` o `top_p`** (ni ang `max_tokens`; gamitin ang `max_output_tokens`). Kung magpapadala ka ng `temperature` sa `gpt-5-mini`, makakatanggap ka ng error na "parameter not supported". Kaya para subukan ang halimbawa ng temperatura sa itaas, gumamit ng model na sumusuporta pa rin sa mga kontrol ng sampling - halimbawa, isang open **Llama** model gaya ng `Llama-3.3-70B-Instruct` mula sa [katalogo ng mga model ng Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), gamit ang endpoint ng Foundry Models / Azure AI Inference (sa paraang katulad ng mga halimbawa ng `githubmodels-*`). Para sa mga reasoning model gaya ng GPT-5, iba ang paraan ng paggabay sa output:
  - **Prompt engineering** - malinaw na mga tagubilin, halimbawa, at nakaayos na output (tingnan ang aralin na [04 - Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) ang pumapalit sa mga kontrol ng sampling.
  - **Mga kontrol sa reasoning** - pinagpapalit ng mga parameter gaya ng reasoning effort/verbosity ang lalim ng reasoning at ang latency at gastos.

  Sa madaling sabi: valid pa rin ang `temperature`/`top_p` sa maraming model (Llama, Mistral, Phi, at ang pamilya ng GPT-4.x - bagama't unti-unti nang ipinahihinto ang GPT-4.x), pero ang tunguhin para sa mga reasoning model gaya ng GPT-5 ay prompt engineering + mga kontrol sa reasoning.

## Takdang-gawain

Para sa takdang-gawaing ito, maaari kang pumili kung ano ang bubuuin.

Narito ang ilang mungkahi:

- Baguhin ang app na gumagawa ng recipe para mas mapahusay pa ito. Mag-eksperimento sa mga value ng temperatura at sa mga prompt para makita kung ano ang mabubuo mo.
- Bumuo ng isang "study buddy". Dapat kayang sagutin ng app na ito ang mga tanong tungkol sa isang paksa, halimbawa, Python. Maaari kang gumamit ng mga prompt gaya ng "Ano ang isang partikular na paksa sa Python?", o maglagay ng prompt na nagsasabing, ipakita sa akin ang code para sa isang partikular na paksa, at iba pa.
- Bot para sa kasaysayan: buhayin ang kasaysayan, at utusan ang bot na gumanap bilang isang partikular na tauhan sa kasaysayan at sagutin ang mga tanong tungkol sa buhay at panahon nito.

## Solusyon

### Study buddy

Nasa ibaba ang isang panimulang prompt; tingnan kung paano mo ito magagamit at mababago ayon sa gusto mo.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Bot para sa kasaysayan

Narito ang ilang prompt na maaari mong gamitin:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Pagsusuri ng kaalaman

Ano ang nagagawa ng konsepto ng temperatura?

1. Kinokontrol nito kung gaano ka-random ang output.
1. Kinokontrol nito kung gaano kahaba ang tugon.
1. Kinokontrol nito kung ilang token ang ginagamit.

## 🚀 Hamon

Habang ginagawa ang takdang-gawain, subukang baguhin ang temperatura: itakda ito sa 0, 0.5, at 1. Tandaan na ang 0 ang pinakamaliit ang pagkakaiba-iba at ang 1 ang pinakamalaki. Anong value ang pinakamainam para sa app mo?

## Mahusay! Ipagpatuloy ang Pag-aaral

Pagkatapos makumpleto ang araling ito, bisitahin ang aming [koleksiyon ng pag-aaral tungkol sa Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para patuloy na mapalawak ang kaalaman mo tungkol sa Generative AI!

Pumunta sa Aralin 7 kung saan tatalakayin natin kung paano [bumuo ng mga chat application](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->