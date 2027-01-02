# Teksto generavimo programų kūrimas

[![Teksto generavimo programų kūrimas](../../../translated_images/lt/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Spustelėkite aukščiau esantį paveikslėlį, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

Šioje mokymo programoje jau susipažinote su pagrindinėmis sąvokomis, tokiomis kaip užklausos, ir net su ištisa disciplina, vadinama „užklausų inžinerija“. Daugelis įrankių, su kuriais galite sąveikauti, pavyzdžiui, ChatGPT, Office 365, Microsoft Power Platform ir kiti, leidžia naudoti užklausas įvairioms užduotims atlikti.

Norėdami įtraukti tokią funkciją į programą, turite suprasti tokias sąvokas kaip užklausos ir generuojami atsakymai bei pasirinkti biblioteką darbui. Būtent to ir išmoksite šiame skyriuje.

## Įvadas

Šiame skyriuje:

- Sužinosite apie openai biblioteką ir pagrindines jos sąvokas.
- Sukursite teksto generavimo programą naudodami openai.
- Suprasite, kaip kuriant teksto generavimo programą naudoti tokias sąvokas kaip užklausa, temperatūra ir žetonai.

## Mokymosi tikslai

Baigę šią pamoką gebėsite:

- Paaiškinti, kas yra teksto generavimo programa.
- Sukurti teksto generavimo programą naudojant openai.
- Sukonfigūruoti programą taip, kad ji naudotų daugiau arba mažiau žetonų, ir pakeisti temperatūrą, kad rezultatai būtų įvairesni.

## Kas yra teksto generavimo programa?

Paprastai kuriama programa turi tam tikrą sąsają, pavyzdžiui:

- Komandinė sąsaja. Konsolės programos yra tipiškas pavyzdys: įvedate komandą, o programa atlieka užduotį. Pavyzdžiui, `git` yra komandinės sąsajos programa.
- Naudotojo sąsaja (UI). Kai kurios programos turi grafines naudotojo sąsajas (GUI) kuriose galite spustelėti mygtukus, įvesti tekstą, pasirinkti parinktis ir atlikti kitus veiksmus.

### Konsolės ir naudotojo sąsajos programų galimybės ribotos

Palyginkime su komandine programa, kurioje įvedate komandą:

- **Ribotos galimybės**. Negalite įvesti bet kokios komandos, tik tas, kurias programa palaiko.
- **Priklausomybė nuo kalbos**. Kai kurios programos palaiko daug kalbų, tačiau pagal numatytuosius nustatymus programa kuriama konkrečiai kalbai, net jei galima pridėti kitų kalbų palaikymą.

### Teksto generavimo programų privalumai

Kuo skiriasi teksto generavimo programa?

Teksto generavimo programa suteikia daugiau lankstumo: jūsų neriboja komandų rinkinys ar konkreti įvesties kalba. Vietoj to galite bendrauti su programa natūralia kalba. Dar vienas privalumas – naudojate duomenų šaltinį, kuris buvo išmokytas pasitelkus didžiulį informacijos rinkinį, o tradicinę programą gali riboti duomenų bazėje esanti informacija.

### Ką galiu sukurti naudodamas teksto generavimo programą?

Galite sukurti daug įvairių dalykų. Pavyzdžiui:

- **Pokalbių robotą**. Geras pasirinkimas galėtų būti pokalbių robotas, atsakantis į klausimus apie jūsų įmonę ir jos produktus.
- **Pagalbininką**. Didieji kalbos modeliai puikiai apibendrina tekstus, padeda įžvelgti juose svarbią informaciją, kuria tekstus, pavyzdžiui, gyvenimo aprašymus, ir atlieka kitas užduotis.
- **Kodo rašymo asistentą**. Atsižvelgdami į naudojamą kalbos modelį, galite sukurti kodo rašymo asistentą, kuris padės rašyti kodą. Pavyzdžiui, tam galite naudoti GitHub Copilot arba ChatGPT.

## Kaip pradėti?

Pirmiausia reikia rasti būdą integruoti didįjį kalbos modelį. Paprastai tam naudojamas vienas iš dviejų būdų:

- Naudoti API. Tokiu atveju sukuriate žiniatinklio užklausas su savo užduotimi ir gaunate sugeneruotą tekstą.
- Naudoti biblioteką. Bibliotekos apgaubia API iškvietimus ir palengvina jų naudojimą.

Prieš diegdami Microsoft Foundry, vadovaukitės [teikėjo ir gyvavimo ciklo nustatymo instrukcijomis](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
. [Atskiros Python programos pavyzdyje](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
galima naudoti leidžiamą ištekliaus raktą arba [autentifikavimą per Microsoft Entra ID be rakto](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Šis autentifikavimo būdo pasirinkimas taikomas tik šiam scenarijui; interaktyviuosiuose bloknotuose ir
TypeScript pavyzdžiuose išlieka dokumentacijoje aprašyta raktais pagrįsta sąranka.

## Bibliotekos/SDK

Yra keletas gerai žinomų darbo su didžiaisiais kalbos modeliais bibliotekų, pavyzdžiui:

- **openai**, ši biblioteka leidžia lengvai prisijungti prie modelio ir siųsti jam užklausas.

Taip pat yra aukštesniu lygmeniu veikiančių bibliotekų, pavyzdžiui:

- **Langchain**. Langchain yra gerai žinoma biblioteka, palaikanti Python.
- **Semantic Kernel**. Semantic Kernel yra Microsoft biblioteka, palaikanti kalbas C#, Python ir Java.

## Pirmoji programa naudojant openai

Pažiūrėkime, kaip galime sukurti pirmąją programą, kokių bibliotekų ir kitų priemonių tam reikia.

### Įdiekite openai

Yra daug bibliotekų, skirtų sąveikai su OpenAI arba Azure OpenAI. Taip pat galima naudoti įvairias programavimo kalbas, pavyzdžiui, C#, Python, JavaScript, Java ir kitas. Pasirinkome Python biblioteką `openai` , todėl jai įdiegti naudosime `pip` .

```bash
pip install openai
```

### Sukurkite išteklių

Turite atlikti šiuos veiksmus:

- Sukurkite Azure paskyrą [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Gaukite prieigą prie Azure OpenAI. Eikite į [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) ir paprašykite prieigos.

  > [!NOTE]
  > Rašymo metu norint gauti prieigą prie Azure OpenAI reikia pateikti paraišką.

- Įdiekite Python <https://www.python.org/>
- Sukurkite Azure OpenAI Service išteklių. Kaip tai padaryti, žr. šiame vadove: [ištekliaus kūrimas](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Raskite API raktą ir galinį tašką

Dabar turite nurodyti bibliotekai `openai` , kurį API raktą naudoti. Norėdami jį rasti, atverkite Azure OpenAI ištekliaus skiltį „Keys and Endpoint“ ir nukopijuokite „Key 1“ reikšmę.

![Ištekliaus skydelis „Keys and Endpoint“ Azure portale](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Nukopijavę šią informaciją, nurodykime bibliotekoms ją naudoti.

> [!NOTE]
> API raktą verta laikyti atskirai nuo kodo. Tai galite padaryti naudodami aplinkos kintamuosius.
>
> - Nustatykite aplinkos kintamojo `OPENAI_API_KEY` reikšmę į savo API raktą.
>   `export OPENAI_API_KEY='sk-...'`

### Azure konfigūracijos nustatymas

Jei naudojate Azure OpenAI (dabar priklausančią Microsoft Foundry), štai kaip nustatyti konfigūraciją. Naudojame standartinį `OpenAI` klientą, nukreiptą į Azure OpenAI `/openai/v1/` galinį tašką, kuris veikia su Responses API ir kuriam nereikia `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Aukščiau nustatome šiuos parametrus:

- `api_key`– tai jūsų API raktas, kurį rasite Azure arba Microsoft Foundry portale.
- `base_url`– tai jūsų Foundry ištekliaus galinis taškas, prie kurio pridėta `/openai/v1/` . Stabilus v1 galinis taškas veikia tiek su OpenAI, tiek su Azure OpenAI ir nereikalauja `api_version` valdymo.

> [!NOTE] > `os.environ` nuskaito aplinkos kintamuosius. Galite jį naudoti tokiems aplinkos kintamiesiems nuskaityti kaip `AZURE_OPENAI_API_KEY` ir `AZURE_OPENAI_ENDPOINT`. Nustatykite šiuos aplinkos kintamuosius terminale arba naudodami tokią biblioteką kaip `dotenv`.

## Teksto generavimas

Tekstas generuojamas naudojant Responses API ir metodą `responses.create` . Štai pavyzdys:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Aukščiau pateiktame kode sukuriame atsakymą ir perduodame norimą naudoti modelį bei užklausą. Tada išvedame sugeneruotą tekstą naudodami `response.output_text`.

### Kelių žingsnių pokalbiai

Responses API tinka ir vieno žingsnio tekstui generuoti, ir kelių žingsnių pokalbių robotams: norėdami sukurti pokalbį, pateikite pranešimų sąrašą parametre `input` :

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Daugiau apie šią funkciją sužinosite kitame skyriuje.

## Pratimas – jūsų pirmoji teksto generavimo programa

Dabar, kai išmokome įdiegti ir sukonfigūruoti openai, metas sukurti pirmąją teksto generavimo programą. Atlikite šiuos veiksmus:

1. Sukurkite virtualiąją aplinką ir įdiekite openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Jei naudojate Windows, įveskite `venv\Scripts\activate` vietoj `source venv/bin/activate`.

   > [!NOTE]
   > Norėdami rasti Azure OpenAI raktą, eikite į [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) ir ieškokite `Open AI` , tada pasirinkite `Open AI resource` , po to pasirinkite `Keys and Endpoint` ir nukopijuokite `Key 1` reikšmę.

1. Sukurkite failą _app.py_ ir įrašykite į jį šį kodą:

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
   > Jei naudojate tiesiogiai OpenAI (ne Azure), naudokite `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (be `base_url`) ir vietoj dieginio pavadinimo perduokite modelio pavadinimą, pavyzdžiui, `gpt-6-luna` . Peržiūrėkite [konkretaus teikėjo gyvavimo ciklo apžvalgą](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure ir tiesiogiai naudojamos OpenAI tvarkaraščiai skiriasi.

   Turėtumėte pamatyti maždaug tokį rezultatą:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Skirtingų tipų užklausos skirtingoms užduotims

Dabar jau matėte, kaip generuoti tekstą naudojant užklausą. Taip pat turite veikiančią programą, kurią galite keisti, kad generuotumėte įvairių tipų tekstą.

Užklausas galima naudoti įvairioms užduotims. Pavyzdžiui:

- **Generuoti tam tikro tipo tekstą**. Pavyzdžiui, galite sugeneruoti eilėraštį, viktorinos klausimus ir pan.
- **Ieškoti informacijos**. Galite naudoti užklausas informacijai ieškoti, pavyzdžiui: „Ką žiniatinklio kūrime reiškia CORS?“
- **Generuoti kodą**. Galite naudoti užklausas kodui generuoti, pavyzdžiui, sukurti reguliariąją išraišką el. pašto adresams tikrinti. O kodėl nesugeneravus visos programos, pavyzdžiui, žiniatinklio programos?

## Praktiškesnis pavyzdys: receptų generatorius

Įsivaizduokite, kad namuose turite ingredientų ir norite ką nors pagaminti. Tam reikia recepto. Jo galite ieškoti paieškos sistemoje arba pasitelkti didįjį kalbos modelį.

Galėtumėte parašyti tokią užklausą:

> „Pateik 5 patiekalų receptus iš šių ingredientų: vištienos, bulvių ir morkų. Prie kiekvieno recepto išvardyk visus naudojamus ingredientus.“

Į šią užklausą galite gauti maždaug tokį atsakymą:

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

Rezultatas puikus – žinau, ką gaminti. Dabar būtų naudinga atlikti šiuos patobulinimus:

- Atmesti ingredientus, kurių nemėgstu arba kuriems esu alergiškas.
- Sudaryti pirkinių sąrašą, jei namuose neturiu visų ingredientų.

Šiems atvejams pridėkime papildomą užklausą:

> „Pašalink receptus su česnakais, nes esu jiems alergiškas, ir pakeisk juos kitais. Taip pat sudaryk receptams reikalingų pirkinių sąrašą, atsižvelgdamas į tai, kad namuose jau turiu vištienos, bulvių ir morkų.“

Dabar gausite naują rezultatą:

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

Tai jūsų penki receptai be česnakų ir pirkinių sąrašas, sudarytas atsižvelgiant į tai, ką jau turite namuose.

## Pratimas – sukurkite receptų generatorį

Dabar, kai aptarėme scenarijų, parašykime jį įgyvendinantį kodą. Atlikite šiuos veiksmus:

1. Pradėkite nuo esamo failo _app.py_ .
1. Raskite kintamąjį `prompt` ir pakeiskite jo kodą taip:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Paleidę kodą turėtumėte pamatyti maždaug tokį rezultatą:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > PASTABA. Jūsų didysis kalbos modelis yra nedeterministinis, todėl kiekvieną kartą paleidę programą galite gauti skirtingus rezultatus.

   Puiku, pažiūrėkime, kaip galime patobulinti programą. Kad ją būtų lengva pritaikyti, kodas turi būti lankstus, o ingredientus ir receptų skaičių turi būti galima keisti.

1. Pakeiskime kodą taip:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Kodo bandomasis paleidimas galėtų atrodyti taip:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Patobulinkite programą pridėdami filtrą ir pirkinių sąrašą

Dabar turime veikiančią programą, galinčią kurti receptus. Ji lanksti, nes receptų skaičių ir naudojamus ingredientus nurodo naudotojas.

Norėdami ją dar labiau patobulinti, pridėkime šias funkcijas:

- **Ingredientų filtravimas**. Norime turėti galimybę atmesti ingredientus, kurių nemėgstame arba kuriems esame alergiški. Tam galime pakeisti esamą užklausą ir jos pabaigoje pridėti filtro sąlygą:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Aukščiau užklausos pabaigoje pridedame `{filter}` ir taip pat gauname filtro reikšmę iš naudotojo.

  Paleidus programą įvesties pavyzdys dabar gali atrodyti taip:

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

  Kaip matote, visi receptai su pienu buvo atmesti. Tačiau jei netoleruojate laktozės, galbūt norėsite atmesti ir receptus su sūriu, todėl svarbu tai aiškiai nurodyti.

- **Pirkinių sąrašo sudarymas**. Norime sudaryti pirkinių sąrašą atsižvelgdami į tai, ką jau turime namuose.

  Šią funkciją galime pabandyti įgyvendinti viena užklausa arba padalyti į dvi užklausas. Išbandykime antrąjį būdą. Siūlome pridėti papildomą užklausą, tačiau, kad ji veiktų, turime pridėti pirmosios užklausos rezultatą kaip antrosios užklausos kontekstą.

  Raskite kodo vietą, kurioje išvedamas pirmosios užklausos rezultatas, ir po ja pridėkite šį kodą:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Atkreipkite dėmesį:

  1. Kuriame naują raginimą, į naują raginimą įtraukdami pirmojo raginimo rezultatą:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Sukuriame naują užklausą, tačiau atsižvelgiame ir į pirmojo raginimo užklausoje nurodytų žetonų skaičių, todėl šį kartą nurodome, kad `max_output_tokens` yra 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Išbandę šį kodą, gauname tokią išvestį:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Patobulinkite savo sąranką

Kol kas turime veikiantį kodą, tačiau galime atlikti keletą pakeitimų ir dar labiau viską patobulinti. Štai ką turėtume padaryti:

- **Atskirkite slaptus duomenis nuo kodo**, pavyzdžiui, API raktą. Slapti duomenys neturėtų būti kode – juos reikėtų saugoti saugioje vietoje. Norėdami atskirti slaptus duomenis nuo kodo, galime naudoti aplinkos kintamuosius ir tokias bibliotekas kaip `python-dotenv` kad įkeltume juos iš failo. Štai kaip tai atrodytų kode:

  1. Sukurkite `.env` failą su tokiu turiniu:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Atkreipkite dėmesį: naudojant „Azure OpenAI“ sistemoje „Microsoft Foundry“, vietoj jų reikia nustatyti šiuos aplinkos kintamuosius:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     Kode aplinkos kintamuosius įkeltumėte taip:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Keletas žodžių apie žetonų skaičių**. Turėtume apsvarstyti, kiek žetonų reikia norimam tekstui sugeneruoti. Žetonai kainuoja, todėl, kai įmanoma, reikėtų stengtis jų naudoti taupiai. Pavyzdžiui, ar galime suformuluoti raginimą taip, kad reikėtų mažiau žetonų?

  Norėdami pakeisti naudojamų žetonų skaičių, galite naudoti `max_output_tokens` parametrą. Pavyzdžiui, jei norite naudoti 100 žetonų, tai atrodytų taip:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Eksperimentuokite su temperatūra**. Iki šiol temperatūros neminėjome, tačiau ji yra svarbus veiksnys, turintis įtakos programos veikimui. Kuo didesnė temperatūros reikšmė, tuo atsitiktinesnė bus išvestis. Ir atvirkščiai – kuo mažesnė temperatūros reikšmė, tuo nuspėjamesnė bus išvestis. Pagalvokite, ar norite, kad išvestis būtų įvairi.

  Norėdami pakeisti temperatūrą, galite naudoti `temperature` parametrą. Pavyzdžiui, jei norite nustatyti 0,5 temperatūrą, tai atrodytų taip:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Atkreipkite dėmesį: kuo reikšmė artimesnė 1,0, tuo įvairesnė bus išvestis.

- **Mėginių ėmimas priklauso nuo modelio ir samprotavimo nustatymo**. Šiuose pavyzdžiuose naudojame `gpt-6-luna` išjungę samprotavimo režimą. Temperatūros bloknotuose ir „JavaScript“ pavyzdyje naudojamas „Chat Completions“, todėl juose nustatomi `githubmodels-*` ir `reasoning_effort="none"` parametrai. Lygindami temperatūros reikšmes, palikite šį nustatymą. Ankstesniuose `max_completion_tokens` pavyzdžiuose šie mėginių ėmimo valdikliai nebuvo palaikomi, o ankstesnis priglobtas „Llama“ modelis nebebus pasiekiamas iki mūsų peržiūros termino. Jei modelis veikia įjungus samprotavimą, naudokite: `gpt-5-mini` Raginimų kūrimas
  - **– aiškios instrukcijos, pavyzdžiai ir struktūrizuota išvestis** žr. pamoką (04 – Raginimų kūrimas [atlieka darbą, kurį anksčiau atlikdavo mėginių ėmimo nustatymai.](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) Samprotavimo valdikliai
  - **– tokie parametrai kaip samprotavimo pastangos** ir išsamumas lemia kompromisą tarp samprotavimo gilumo, delsos ir kainos./Prieš keisdami modelį, peržiūrėkite

  GPT-6 parametrų gaires [ir](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) „Azure“ samprotavimo palaikymo informaciją [Modelis, palaikantis samprotavimą, nebūtinai priima mėginių ėmimo valdiklius. Maža žetonų riba apima ir samprotavimo žetonus, todėl šiuose trumpuose pratimuose samprotavimas išjungtas, kad liktų vietos matomai išvesčiai.](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) Užduotis

## Šiai užduočiai galite pasirinkti, ką sukurti.

Štai keletas pasiūlymų:

Patobulinkite receptų generatoriaus programėlę. Paeksperimentuokite su temperatūros reikšmėmis ir raginimais – pažiūrėkite, ką pavyks sukurti.

- Sukurkite „mokymosi bičiulį“. Ši programėlė turėtų gebėti atsakyti į klausimus apie pasirinktą temą, pavyzdžiui, „Python“. Galite naudoti tokius raginimus kaip „Kas yra tam tikra Python tema?“ arba paprašyti parodyti tam tikros temos kodo pavyzdį ir pan.
- Istorijos pokalbių robotas: atgaivinkite istoriją, nurodykite robotui įsikūnyti į tam tikrą istorinę asmenybę ir klauskite apie jos gyvenimą bei laikmetį.
- Sprendimas

## Mokymosi bičiulis

### Toliau pateiktas pradinis raginimas. Pažiūrėkite, kaip galite jį panaudoti ir pritaikyti savo poreikiams.

Istorijos pokalbių robotas

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Štai keletas raginimų, kuriuos galėtumėte naudoti:

Žinių patikrinimas

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Ką daro temperatūros sąvoka?

Ji valdo, kiek atsitiktinė yra išvestis.

1. Ji valdo atsakymo ilgį.
1. Ji valdo, kiek naudojama žetonų.
1. 🚀 Iššūkis

## Atlikdami užduotį pabandykite keisti temperatūrą – nustatykite ją į 0, 0,5 ir 1. Atminkite, kad esant 0 išvestis mažiausiai įvairi, o esant 1 – įvairiausia. Kokia reikšmė geriausiai tinka jūsų programėlei?

Puikiai padirbėta

## Tęskite mokymąsi! Baigę šią pamoką, peržiūrėkite mūsų

generatyviojo DI mokymosi rinkinį [ir toliau gilinkite žinias apie generatyvųjį DI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) Pereikite prie 7 pamokos, kurioje nagrinėsime, kaip!

kurti pokalbių programėles [!](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->