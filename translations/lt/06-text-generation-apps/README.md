# Teksto generavimo programų kūrimas

[![Teksto generavimo programų kūrimas](../../../translated_images/lt/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Spustelėkite aukščiau esantį paveikslėlį, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

Iki šiol šioje mokymosi programoje matėte, kad yra pagrindinės sąvokos, tokios kaip užklausos (promptai), ir net visa disciplina, vadinama „užklausų inžinerija“. Daugelis įrankių, su kuriais galite bendrauti, pavyzdžiui, ChatGPT, Office 365, Microsoft Power Platform ir kiti, leidžia naudoti užklausas tam, kad pasiektumėte tam tikrą tikslą.

Norėdami pridėti tokio pobūdžio patirtį programėlėje, turite suprasti užklausų, atsakymų sąvokas ir pasirinkti biblioteką darbui. Būtent to mokysitės šiame skyriuje.

## Įvadas

Šiame skyriuje:

- Sužinosite apie openai biblioteką ir jos pagrindines sąvokas.
- Sukursite teksto generavimo programėlę naudodami openai.
- Suprasite, kaip naudojant tokius parametrus kaip užklausa, temperatūra ir žetonai kurti teksto generavimo programėlę.

## Mokymosi tikslai

Pamokos pabaigoje gebėsite:

- Paaiškinti, kas yra teksto generavimo programėlė.
- Sukurti teksto generavimo programėlę naudodami openai.
- Konfigūruoti programėlę naudoti daugiau arba mažiau žetonų bei keisti temperatūrą, kad išvestis būtų įvairi.

## Kas yra teksto generavimo programėlė?

Paprastai kuriant programėlę ji turi tam tikrą sąsają, pavyzdžiui:

- Pagrįsta komandomis. Konsolinės programėlės yra tipinės programėlės, kuriose įrašote komandą ir ji atlieka užduotį. Pavyzdžiui, `git` yra komandinė programėlė.
- Vartotojo sąsaja (UI). Kai kurios programėlės turi grafinę vartotojo sąsają (GUI), kur paspaudžiate mygtukus, įrašote tekstą, pasirenkate parinktis ir pan.

### Konsolinės ir UI programėlės yra ribotos

Palyginkite su komandine programėle, kurioje rašote komandą:

- **Ji ribota**. Negalite įvesti bet kokios komandos, tik tas, kurias palaiko programėlė.
- **Kalbinė ribotybė**. Kai kurios programėlės palaiko daugybę kalbų, tačiau numatytasis programėlės režimas skirtas konkrečiai kalbai, nors galite pridėti palaikymą daugiau kalbų.

### Teksto generavimo programėlių privalumai

Tai kaip skiriasi teksto generavimo programėlė?

Teksto generavimo programėlėje turite daugiau lankstumo, nesate apriboti komandų rinkiniu ar konkrečia įvesties kalba. Vietoje to galite naudoti natūralią kalbą sąveikai su programėle. Kitas privalumas - programėlėje jau bendraujate su duomenų šaltiniu, kuris buvo apmokytas didžiuliu informacijos korpusu, tuo tarpu tradicinė programėlė gali būti ribota duomenų baze.

### Ką galima sukurti su teksto generavimo programėle?

Galite sukurti daugybę dalykų, pavyzdžiui:

- **Chatbotą**. Chatbotas, atsakinėjantis į klausimus apie temas, kaip jūsų įmonė ir jos produktai, galėtų būti puikus pasirinkimas.
- **Pagalbą**. Dideli kalbos modeliai (LLM) puikiai tinka tokiems darbams kaip teksto santraukos, įžvalgų išgavimas, CV rašymas ir kt.
- **Kodo asistentą**. Priklausomai nuo naudojamo kalbos modelio, galite sukurti kodo asistentą, kuris padeda rašyti programinį kodą. Pavyzdžiui, galite naudoti produktus kaip GitHub Copilot ar ChatGPT, kad jums padėtų rašyti kodą.

## Kaip pradėti?

Reikia rasti būdą integruotis su LLM, dažniausiai tai atliekama šiais dviem būdais:

- Naudoti API. Čia kuriate žiniatinklio užklausas su savo užklausa (promptu) ir gaunate sugeneruotą tekstą atgal.
- Naudoti biblioteką. Bibliotekos supaprastina API kvietimus ir daro juos lengviau naudojamus.

## Bibliotekos / SDK

Keletas gerai žinomų bibliotekų darbui su LLM:

- **openai**, ši biblioteka leidžia lengvai jungtis prie jūsų modelio ir siųsti užklausas.

Taip pat yra didesnio lygio bibliotekų, pavyzdžiui:

- **Langchain**. Langchain yra gerai žinoma ir palaiko Python.
- **Semantic Kernel**. Semantic Kernel yra Microsoft biblioteka, palaikanti kalbas C#, Python ir Java.

## Pirmoji programėlė naudojant openai

Pažiūrėkime, kaip galime sukurti pirmąją programėlę, kokios bibliotekos reikalingos, kiek reikia nustatymų ir pan.

### Įdiekite openai

Yra daug bibliotekų, skirtų bendrauti su OpenAI arba Azure OpenAI. Taip pat galima naudoti įvairias programavimo kalbas, pvz., C#, Python, JavaScript, Java ir kt. Mes pasirinkome naudoti `openai` Python biblioteką, todėl ją įdiegsime naudodami `pip`.

```bash
pip install openai
```

### Sukurkite resursą

Turite atlikti šiuos veiksmus:

- Sukurkite paskyrą Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Gaukite prieigą prie Azure OpenAI. Eikite į [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) ir pateikite prieigos užklausą.

  > [!NOTE]
  > Rašymo metu reikia prašyti prieigos prie Azure OpenAI.

- Įdiekite Python <https://www.python.org/>
- Sukurkite Azure OpenAI paslaugos resursą. Šiame vadove rasite, kaip [sukurti resursą](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Suraskite API raktą ir galinį tašką

Dabar turite nurodyti savo `openai` bibliotekai, kokį API raktą naudoti. Norėdami rasti API raktą, eikite į „Raktai ir galiniai taškai“ skyrių savo Azure OpenAI resurse ir nukopijuokite „Raktas 1“ reikšmę.

![Raktai ir galinio taško valdiklis Azure portale](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Dabar, kai turite šią informaciją nukopijuotą, nurodysime bibliotekoms ją naudoti.

> [!NOTE]
> Vertinga API raktą atskirti nuo kodo. Tai galite padaryti naudodami aplinkos kintamuosius.
>
> - Nustatykite aplinkos kintamąjį `OPENAI_API_KEY` savo API raktu.
>   `export OPENAI_API_KEY='sk-...'`

### Azure konfigūravimas

Jei naudojate Azure OpenAI (dabar „Microsoft Foundry“ dalis), štai kaip nustatyti konfigūraciją. Naudojame standartinį `OpenAI` klientą, nukreiptą į Azure OpenAI `/openai/v1/` galinį tašką, kuris veikia su „Responses“ API ir nereikalauja `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Aukščiau nustatome:

- `api_key`, tai jūsų API raktas, rastas Azure portale arba Microsoft Foundry portale.
- `base_url`, tai jūsų Foundry resurso galinis taškas su prierašu `/openai/v1/`. Stabilus v1 galinis taškas veikia tiek OpenAI, tiek Azure OpenAI be `api_version` valdymo.

> [!NOTE] > `os.environ` skaito aplinkos kintamuosius. Jį galite naudoti skaityti aplinkos kintamuosius, tokius kaip `AZURE_OPENAI_API_KEY` ir `AZURE_OPENAI_ENDPOINT`. Nustatykite šiuos aplinkos kintamuosius terminale arba naudodami biblioteką kaip `dotenv`.

## Teksto generavimas

Tekstą generuoti galima naudojant „Responses“ API per `responses.create` metodą. Štai pavyzdys:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Aukščiau pateiktame kode sukuriame atsakymą ir perduodame modelį, kurį norime naudoti, bei užklausą. Tada atspausdiname sugeneruotą tekstą naudodami `response.output_text`.

### Daugkartinės pokalbių sesijos

„Responses“ API puikiai tinka tiek vienkartiniam teksto generavimui, tiek daugkartiniams chatbotams - pateikiate pranešimų sąrašą `input`, kad sukurtumėte pokalbį:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Daugiau apie šią funkciją sužinosite būsimame skyriuje.

## Užduotis – jūsų pirma teksto generavimo programėlė

Dabar, kai išmokome nustatyti ir konfigūruoti openai, laikas sukurti jūsų pirmąją teksto generavimo programėlę. Norėdami sukurti programėlę, atlikite šiuos veiksmus:

1. Sukurkite virtualią aplinką ir įdiekite openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Jei naudojate Windows, įveskite `venv\Scripts\activate` vietoje `source venv/bin/activate`.

   > [!NOTE]
   > Suraskite savo Azure OpenAI raktą apsilankę [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst), ieškodami `Open AI`, pasirinkite `Open AI resource` ir tada `Keys and Endpoint` ir nukopijuokite `Key 1` reikšmę.

1. Sukurkite failą _app.py_ ir įklijuokite jame šį kodą:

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
   > Jei naudojate paprastą OpenAI (ne Azure), naudokite `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (be `base_url`) ir perduokite modelio pavadinimą, pvz., `gpt-5-mini`, o ne diegimo vardą.

   Turėtumėte pamatyti tokį išvesties rezultatą:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Skirtingų tipų užklausos skirtingiems tikslams

Dabar, kai matėte, kaip generuoti tekstą naudojant užklausą, turite veikiančią programą, kurią galite keisti ir naudoti generuoti įvairiems tekstams.

Užklausos gali būti naudojamos įvairioms užduotims, pavyzdžiui:

- **Generuoti tam tikrą teksto rūšį**. Pavyzdžiui, galite sugeneruoti eilėraštį, klausimus viktorinai ir pan.
- **Ieškoti informacijos**. Galite naudoti užklausas informacijos paieškai, pvz., "Ką reiškia CORS tinklapių kūrime?".
- **Generuoti kodą**. Galite naudoti užklausas kodo generavimui, pavyzdžiui, reguliariosios išraiškos kūrimui el. pašto validavimui ar net visos programos, kaip tinklapio programėlės, generavimui.

## Praktinis pavyzdys: receptų generatorius

Įsivaizduokite, kad namuose turite ingredientų ir norite ką nors pagaminti. Tam reikia recepto. Receptus galima rasti naudodami paieškos sistemą arba naudoti LLM.

Galite sukurti tokią užklausą:

> „Parodyk 5 receptus patiekalams su šiais ingredientais: vištiena, bulvės ir morkos. Kiekvienam receptui išvardink visus naudojamus ingredientus“

Gavę aukščiau nurodytą užklausą, galite gauti panašų atsakymą:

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

Šis rezultatas puikus – žinau, ką gaminti. Dabar galėtų būti naudinga tai patobulinti:

- Išfiltruoti ingredientus, kurių nemėgstu arba kuriems esu alergiškas.
- Paruošti pirkinių sąrašą, jei namuose neturiu visų ingredientų.

Dėl šių priežasčių pridėsime papildomą užklausą:

> „Prašau pašalinti receptus su česnaku, nes man alergija, ir pakeisti jį kitu ingredientu. Taip pat paruošk pirkinių sąrašą receptams, atsižvelgiant, kad namuose jau turiu vištieną, bulves ir morkas.“

Dabar gausite naują rezultatą, būtent:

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

Tai jūsų penki receptai be česnako, taip pat pirkinių sąrašas, atsižvelgiant į tai, ką jau turite namuose.

## Užduotis – sukurkite receptų generatorių

Dabar, kai pademonstravome scenarijų, parašykite kodą, atitinkantį šį scenarijų. Atlikite šiuos žingsnius:

1. Naudokitės esamu _app.py_ failu kaip pradiniu tašku
1. Raskite `prompt` kintamąjį ir pakeiskite jo kodą taip:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Dabar paleidus kodą, turėtumėte pamatyti panašią išvestį:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > PASTABA, jūsų LLM veikia nedeterministiškai, todėl kiekvieną kartą paleidus programą gali būti skirtingi rezultatai.

   Puiku, dabar pažiūrėkime, kaip galėtume patobulinti programą. Norime užtikrinti, kad kodas būtų lankstus, todėl ingredientų ir receptų kiekį galima būtų keisti.

1. Pakeiskime kodą taip:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Testinio paleidimo kodas gali atrodyti taip:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Tobulinkite pridėdami filtrą ir pirkinių sąrašą

Dabar turime veikiančią programėlę, gebančią kurti receptus, ir ji yra lanksti, nes remiasi vartotojo įvestimis, tiek receptų kiekiu, tiek naudojamais ingredientais.

Toliau norime pridėti šiuos dalykus:

- **Filtruoti ingredientus**. Norime galėti filtruoti nemėgstamus ar alergiškumą sukeliantčius ingredientus. Šiam tikslui galime pakeisti esamą užklausą ir pridėti filtravimo sąlygą pabaigoje:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Aukščiau pridėjome `{filter}` į užklausos pabaigą ir iš vartotojo gauname filtro reikšmę.

  Pavyzdinė programos paleidimo įvestis dabar galėtų atrodyti taip:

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

  Kaip matote, receptai, kuriuose yra pieno, buvo filtruojami. Tačiau jei esate netoleruoti laktozės, gal norėtumėte filtruoti ir receptus su sūriu, tad būtina būti aiškiems.

- **Paruošti pirkinių sąrašą**. Norime paruošti pirkinių sąrašą atsižvelgiant į tai, ką jau turime namuose.

  Šiai funkcijai galime arba spręsti viską vienoje užklausoje, arba padalinti į dvi užklausas. Pabandykime antrą variantą. Čia siūlome pridėti papildomą užklausą, tačiau tam, kad ji veiktų, pirmosios užklausos rezultatą turime pateikti kaip kontekstą antrajai užklausai.

  Raskite kodo dalį, kuri atspausdina pirmosios užklausos rezultatą, ir po ja pridėkite šį kodą:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Atkreipkite dėmesį į šiuos dalykus:

  1. Kuriame naują užklausą, pridėdami pirmosios užklausos rezultatą prie naujos užklausos:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Atliekame naują užklausą, tačiau taip pat atsižvelgiame į žetonų skaičių, kurį prašėme pirmoje užklausoje, taigi šį kartą sakome, kad `max_output_tokens` yra 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     Paleidus šį kodą, gauname tokią išvestį:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Tobulinkite savo aplinką

Tai, ką turime iki šiol, yra veikiantis kodas, tačiau yra keletas patobulinimų, kuriuos turėtume atlikti norėdami dar labiau pagerinti situaciją. Kai ką reikėtų padaryti:

- **Atskirkite paslaptis nuo kodo**, pavyzdžiui, API raktą. Paslaptys neturėtų būti kodo dalis ir jas reikia saugoti saugioje vietoje. Norėdami atskirti paslaptis nuo kodo, galime naudoti aplinkos kintamuosius ir tokius bibliotekas kaip `python-dotenv`, kad juos užkrautume iš failo. Štai kaip tai atrodytų kode:

  1. Sukurkite `.env` failą su tokiu turiniu:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Pastaba, Azure OpenAI Microsoft Foundry platformoje reikia nustatyti šiuos aplinkos kintamuosius:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     Kode aplinkos kintamuosius užkrausite taip:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Žodis apie žetonų ilgį**. Reikėtų apsvarstyti, kiek žetonų reikia norimam tekstui sugeneruoti. Žetonai kainuoja pinigus, todėl, kur įmanoma, verta taupyti jų naudojimą. Pavyzdžiui, ar galime formuluoti užklausą taip, kad panaudotume mažiau žetonų?

  Norėdami keisti panaudojamų žetonų skaičių, galite naudoti parametrą `max_output_tokens`. Pavyzdžiui, norint naudoti 100 žetonų, naudotumėte:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Eksperimentavimas su temperatūra**. Temperatūra - tai aspektas, kurio iki šiol nepaminėjome, tačiau jis svarbus mūsų programos veikimui. Kuo didesnė temperatūros reikšmė, tuo atsitiktinesnis bus išvestis. Atvirkščiai, kuo mažesnė temperatūros reikšmė, tuo labiau prognozuojama bus išvestis. Nuspręskite, ar norite turėti variacijų savo išvestyje, ar ne.

  Norėdami pakeisti temperatūrą, galite naudoti parametrą `temperature`. Pavyzdžiui, norėdami naudoti 0.5 temperatūrą, darykite taip:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Pastaba, kuo arčiau 1.0, tuo įvairesnė bus išvestis.

- **Išvedimo modeliai nenaudoja `temperature`**. Tai svarbus 2026 metų pokytis. Dabartiniai nepasenę Microsoft Foundry modeliai yra **išvedimo modeliai** (GPT-5 šeima, o serija) - ir jie **neremia `temperature` ar `top_p`** (taip pat ne `max_tokens`; vietoj to naudokite `max_output_tokens`). Jei siųsite `temperature` į `gpt-5-mini`, gausite klaidą "parametras nepalaikomas". Tad norint išbandyti aukščiau nurodytą temperatūros pavyzdį, nukreipkite jį į modelį, kuris dar palaiko samplaikos valdymą - pavyzdžiui atviras **Llama** modelis, toks kaip `Llama-3.3-70B-Instruct` iš [Microsoft Foundry modelių katalogo](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), kviečiamas per Foundry Models / Azure AI Inference galutinį tašką (taip pat kaip ir `githubmodels-*` pavyzdžiai). Išvedimo modeliams, pavyzdžiui, GPT-5, išvestis valdomas kitaip:
  - **Užklausų inžinerija** - aiškios instrukcijos, pavyzdžiai ir struktūruota išvestis (žr. pamoką [04 - Užklausų inžinerija](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) atlieka darbą, kurį anksčiau atlikdavo samplaikos valdikliai.
  - **Išvedimo valdikliai** - parametrai, tokie kaip reasoning effort/verbosity, balansuoja tarp išvedimo gylio, vėlinimo ir sąnaudų.

  Trumpai: `temperature`/`top_p` vis dar veikia daugelyje modelių (Llama, Mistral, Phi ir GPT-4.x šeima - nors GPT-4.x eina į pasenimą), tačiau kryptis yra užklausų inžinerija + išvedimo valdikliai išvedimo modeliams, tokiems kaip GPT-5.

## Užduotis

Šiai užduočiai galite pasirinkti, ką norite kurti.

Štai keli pasiūlymai:

- Patobulinkite receptų generatoriaus programėlę dar labiau. Išbandykite temperatūros reikšmes ir užklausas, kad pamatytumėte, ką galite sukurti.
- Sukurkite „mokymosi draugą“. Ši programa turėtų sugebėti atsakyti į klausimus apie tam tikrą temą, pavyzdžiui, Python. Galėtumėte naudoti užklausas, tokias kaip „Kas yra tam tikra tema Python?“ arba „Parodyk man kodo pavyzdį tam tikrai temai“.
- Istorijos robotas, suteikite istorijai gyvybės, nurodykite robotui vaidinti tam tikrą istorinę asmenybę ir užduokite klausimus apie jos gyvenimą ir laikotarpį.

## Sprendimas

### Mokymosi draugas

Žemiau pateikiama pradinė užklausa, pažiūrėkite, kaip ją galite naudoti ir pritaikyti savo nuožiūra.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Istorijos robotas

Štai keletas užklausų, kurias galėtumėte naudoti:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Žinių patikrinimas

Ką daro temperatūros sąvoka?

1. Ji kontroliuoja, kiek atsitiktinė yra išvestis.
1. Ji kontroliuoja, kokio ilgio atsakymas bus.
1. Ji kontroliuoja, kiek žetonų yra naudojama.

## 🚀 Iššūkis

Dirbdami prie užduoties, pabandykite kisti temperatūrą, nustatydami ją į 0, 0.5 ir 1. Atminkite, kad 0 reiškia mažiausiai įvairią, o 1 - daugiausiai įvairią išvestį. Kokia reikšmė geriausiai tinka jūsų programėlėje?

## Puikus darbas! Tęskite mokymąsi

Baigę šią pamoką, peržiūrėkite mūsų [Generatyviosios AI mokymosi kolekciją](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), kad toliau gilintumėte savo žinias apie generatyviąją AI!

Ženkite į 7 pamoką, kurioje žiūrėsime, kaip [kurti pokalbių programas](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->