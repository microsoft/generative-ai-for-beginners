# Tekstigenereerimisrakenduste loomine

[![Tekstigenereerimisrakenduste loomine](../../../translated_images/et/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Selle õppetunni video vaatamiseks klõpsake ülaloleval pildil)_

Olete selle õppekava jooksul juba näinud, et on olemas sellised põhikontseptsioonid nagu viibad ja isegi terve distsipliin nimega „viibatehnika“. Paljud tööriistad, näiteks ChatGPT, Office 365, Microsoft Power Platform ja teised, võimaldavad teil ülesannete täitmiseks viipasid kasutada.

Sellise kasutuskogemuse rakendusse lisamiseks peate mõistma selliseid mõisteid nagu viibad ja lõpetused ning valima kasutamiseks teegi. Just seda selles peatükis õpitegi.

## Sissejuhatus

Selles peatükis saate:

- Tutvuda teegiga openai ja selle põhikontseptsioonidega.
- Luua teegi openai abil tekstigenereerimisrakenduse.
- Mõista, kuidas tekstigenereerimisrakenduse loomiseks kasutada selliseid mõisteid nagu viip, temperatuur ja tokenid.

## Õpieesmärgid

Selle õppetunni lõpuks oskate:

- Selgitada, mis on tekstigenereerimisrakendus.
- Luua teegi openai abil tekstigenereerimisrakenduse.
- Seadistada rakenduse kasutama rohkem või vähem tokeneid ning muutma ka temperatuuri, et väljund oleks mitmekesisem.

## Mis on tekstigenereerimisrakendus?

Tavaliselt on rakendusel seda luues mingisugune kasutajaliides, näiteks järgmine:

- Käsupõhine. Konsoolirakendused on tüüpilised rakendused, kuhu tipite käsu ja mis täidavad selle alusel ülesande. Näiteks `git` on käsupõhine rakendus.
- Kasutajaliides (UI). Mõnel rakendusel on graafiline kasutajaliides (GUI) , kus saate klõpsata nuppe, sisestada teksti, valida suvandeid ja muud.

### Konsooli- ja kasutajaliidesega rakenduste piirangud

Võrrelge seda käsupõhise rakendusega, kuhu tipite käsu:

- **Piiratud**. Te ei saa tippida suvalist käsku, vaid ainult neid, mida rakendus toetab.
- **Keelepiirang**. Mõni rakendus toetab paljusid keeli, kuid vaikimisi on see loodud kindla keele jaoks, isegi kui saate lisada teiste keelte toe.

### Tekstigenereerimisrakenduste eelised

Mille poolest tekstigenereerimisrakendus erineb?

Tekstigenereerimisrakendus pakub rohkem paindlikkust: te pole piiratud kindla käskude hulga ega sisestuskeelega. Selle asemel saate rakendusega suhelda loomulikus keeles. Veel üks eelis on see, et suhtlete juba teabeallikaga, mida on treenitud väga suure hulga teabega, samas kui tavalise rakenduse võimalused võivad piirduda andmebaasis leiduvaga.

### Mida saab tekstigenereerimisrakendusega luua?

Luua saab palju erinevaid asju. Näiteks:

- **Vestlusbot**. Vestlusbot, mis vastab küsimustele näiteks teie ettevõtte ja selle toodete kohta, võib olla hea lahendus.
- **Abiline**. Suured keelemudelid sobivad suurepäraselt näiteks teksti kokkuvõtete tegemiseks, tekstist ülevaadete leidmiseks ning tekstide, näiteks CV-de, koostamiseks.
- **Koodiabiline**. Olenevalt kasutatavast keelemudelist saate luua koodiabilise, mis aitab teil koodi kirjutada. Näiteks saate koodi kirjutamisel kasutada nii sellist toodet nagu GitHub Copilot kui ka ChatGPT-d.

## Kuidas alustada?

Kõigepealt peate leidma viisi suure keelemudeliga integreerimiseks, milleks kasutatakse tavaliselt üht järgmisest kahest lähenemisviisist:

- Kasutage API-t. Sel juhul koostate oma viibaga veebipäringuid ja saate vastuseks genereeritud teksti.
- Kasutage teeki. Teegid kapseldavad API-kutsed ja muudavad nende kasutamise lihtsamaks.

Microsoft Foundry kasutamiseks järgige [pakkuja ja elutsükli seadistamise juhiseid](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
enne juurutamist. Näidis [iseseisev Pythoni retsept](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
toetab kas lubatud ressursivõtit või [võtmeta Microsoft Entra ID autentimist](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
See autentimise valik kehtib ainult selle skripti kohta; märkmikud ja
TypeScripti näited kasutavad endiselt dokumenteeritud võtmepõhist seadistust.

## Teegid/SDK-d

Suure keelemudeliga töötamiseks on mitu tuntud teeki, näiteks:

- **openai**, See teek hõlbustab mudeliga ühenduse loomist ja viipade saatmist.

Samuti on kõrgema taseme teeke, näiteks:

- **Langchain**. Langchain on tuntud teek, mis toetab Pythonit.
- **Semantic Kernel**. Semantic Kernel on Microsofti teek, mis toetab keeli C#, Python ja Java.

## Esimene rakendus teegiga openai

Vaatame, kuidas luua oma esimene rakendus, milliseid teeke vajame ja kui palju muud selleks tarvis on.

### Teegi openai installimine

OpenAI või Azure OpenAI-ga suhtlemiseks on saadaval palju teeke. Kasutada saab ka mitut programmeerimiskeelt, näiteks C#, Python, JavaScript, Java ja muud. Valisime kasutamiseks `openai` Pythoni teegi, seega kasutame selle installimiseks `pip` .

```bash
pip install openai
```

### Ressursi loomine

Peate tegema järgmist:

- Looge Azure'i konto [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Taotlege juurdepääsu Azure OpenAI-le. Minge aadressile [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) ja taotlege juurdepääsu.

  > [!NOTE]
  > Selle kirjutamise ajal tuleb Azure OpenAI-le juurdepääsu taotleda.

- Installige Python <https://www.python.org/>
- Looge Azure OpenAI Service'i ressurss. Ressursi loomise kohta leiate juhised siit: [ressursi loomine](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API-võtme ja lõpp-punkti leidmine

Nüüd tuleb teegile `openai` öelda, millist API-võtit kasutada. API-võtme leidmiseks avage Azure OpenAI ressursi jaotis „Keys and Endpoint“ ning kopeerige väärtus „Key 1“.

![Azure'i portaali ressursivaade „Keys and Endpoint“](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Nüüd, kui see teave on kopeeritud, määrame teekidele selle kasutamise.

> [!NOTE]
> API-võti tasub koodist eraldi hoida. Selleks saate kasutada keskkonnamuutujaid.
>
> - Määrake keskkonnamuutuja `OPENAI_API_KEY` oma API-võtme väärtuseks.
>   `export OPENAI_API_KEY='sk-...'`

### Azure'i konfiguratsiooni seadistamine

Kui kasutate Azure OpenAI-t, (mis kuulub nüüd Microsoft Foundry alla,)saate konfiguratsiooni seadistada järgmiselt. Kasutame standardset `OpenAI` klienti, mis on suunatud Azure OpenAI `/openai/v1/` lõpp-punktile, mis töötab Responses API-ga ega vaja `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Ülal määrame järgmised väärtused:

- `api_key`, see on Azure'i portaalist või Microsoft Foundry portaalist leitud API-võti.
- `base_url`, see on teie Foundry ressursi lõpp-punkt, millele on lisatud `/openai/v1/` . Stabiilne v1 lõpp-punkt töötab nii OpenAI kui ka Azure OpenAI-ga ega vaja `api_version` haldamist.

> [!NOTE] > `os.environ` loeb keskkonnamuutujaid. Selle abil saate lugeda keskkonnamuutujaid, näiteks `AZURE_OPENAI_API_KEY` ja `AZURE_OPENAI_ENDPOINT`. Määrake need keskkonnamuutujad terminalis või teegi abil, näiteks `dotenv`.

## Teksti genereerimine

Teksti genereerimiseks kasutage Responses API-t meetodi `responses.create` kaudu. Siin on näide:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Ülalolevas koodis loome vastuse ning anname ette mudeli, mida soovime kasutada, ja viiba. Seejärel väljastame genereeritud teksti käsuga `response.output_text`.

### Mitmevoorulised vestlused

Responses API sobib nii ühevooruliseks tekstigenereerimiseks kui ka mitmevooruliste vestlusrobotite loomiseks – vestluse koostamiseks edastate sõnumite loendi kujul `input` :

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Lisateavet selle funktsiooni kohta leiate järgmises peatükis.

## Harjutus – esimene tekstigenereerimisrakendus

Nüüd, kui oleme õppinud teeki openai seadistama ja konfigureerima, on aeg luua esimene tekstigenereerimisrakendus. Rakenduse loomiseks toimige järgmiselt:

1. Looge virtuaalkeskkond ja installige openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Kui kasutate Windowsi, tippige `venv\Scripts\activate` asemel `source venv/bin/activate`.

   > [!NOTE]
   > Otsige oma Azure OpenAI võti, minnes aadressile [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) ja otsides `Open AI` ning valides `Open AI resource` seejärel valige `Keys and Endpoint` ja kopeerige `Key 1` väärtus.

1. Looge fail _app.py_ ja lisage sinna järgmine kood:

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
   > Kui kasutate tavalist OpenAI-t (mitte Azure'it,)kasutage `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (mitte `base_url`) ja sisestage juurutusnime asemel mudeli nimi, näiteks `gpt-6-luna` . Vaadake [teenusepakkuja elutsükli ülevaadet](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure'il ja otse OpenAI-l on erinevad ajakavad.

   Väljund peaks olema umbes järgmine:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Erinevat tüüpi viibad eri ülesannete jaoks

Nüüd olete näinud, kuidas viiba abil teksti genereerida. Teil on isegi töötav programm, mida saate muuta ja kohandada, et genereerida eri tüüpi teksti.

Viipasid saab kasutada igasuguste ülesannete jaoks. Näiteks:

- **Tekstiliigi genereerimine**. Näiteks saate genereerida luuletuse, viktoriini küsimusi ja muud.
- **Teabe otsimine**. Viipade abil saate teavet otsida, näiteks küsida: „Mida tähendab CORS veebiarenduses?“
- **Koodi genereerimine**. Viipade abil saate koodi genereerida, näiteks luua e-posti aadresside valideerimiseks regulaaravaldise või miks mitte genereerida terve programmi, näiteks veebirakenduse?

## Praktilisem kasutusjuht: retseptide generaator

Kujutage ette, et teil on kodus koostisosi ja soovite midagi valmistada. Selleks vajate retsepti. Retsepte saate otsida otsingumootoriga või kasutada selleks suurt keelemudelit.

Võiksite kirjutada näiteks sellise viiba:

> „Näita mulle viit retsepti roale, mille koostisosad on kana, kartulid ja porgandid. Loetle iga retsepti puhul kõik kasutatavad koostisosad.“

Ülaltoodud viibale võite saada näiteks järgmise vastuse:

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

See tulemus on suurepärane – nüüd tean, mida valmistada. Mõned kasulikud täiendused võiksid olla järgmised:

- Jätta välja koostisosad, mis mulle ei meeldi või mille suhtes olen allergiline.
- Koostada ostunimekiri juhuks, kui kõiki koostisosi pole kodus olemas.

Lisame ülaltoodud juhtude jaoks täiendava viiba:

> „Palun eemalda retseptid, milles on küüslauku, sest olen selle suhtes allergiline, ja asenda see millegi muuga. Koosta ka retseptide jaoks ostunimekiri, arvestades, et mul on kana, kartulid ja porgandid juba kodus olemas.“

Nüüd on teil uus tulemus, nimelt:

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

Need on teie viis retsepti, milles pole küüslauku mainitud, ja lisaks on olemas ostunimekiri, mis arvestab juba kodus olevate koostisosadega.

## Harjutus – retseptide generaatori loomine

Nüüd, kui oleme ühe stsenaariumi läbi mänginud, kirjutame selle järgi koodi. Selleks toimige järgmiselt:

1. Kasutage olemasolevat faili _app.py_ lähtepunktina
1. Leidke muutuja `prompt` ja asendage selle kood järgmisega:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Koodi käivitamisel peaksite nägema umbes järgmist väljundit:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > MÄRKUS. Teie suur keelemudel on mittedeterministlik, seega võite programmi igal käivitamisel saada erinevaid tulemusi.

   Vaatame, kuidas saaksime seda paremaks muuta. Soovime, et kood oleks paindlik ning koostisosade ja retseptide arvu saaks muuta.

1. Muudame koodi järgmiselt:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Koodi testimisel võib tulemus olla järgmine:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Täiustamine filtri ja ostunimekirja lisamisega

Nüüd on meil töötav rakendus, mis suudab retsepte koostada ja on paindlik, sest kasutaja saab sisestada nii retseptide arvu kui ka kasutatavad koostisosad.

Edasiseks täiustamiseks soovime lisada järgmise:

- **Koostisosade väljafiltreerimine**. Soovime võimalust välja filtreerida koostisosad, mis meile ei meeldi või mille suhtes oleme allergilised. Selle muudatuse tegemiseks saame olemasolevat viipa muuta ja lisada selle lõppu filtritingimuse, näiteks nii:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Ülal lisame `{filter}` viiba lõppu ning võtame kasutajalt filtri väärtuse.

  Nüüd võib programmi käivitamise näidissisend välja näha näiteks selline:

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

  Nagu näete, on kõik piima sisaldavad retseptid välja filtreeritud. Kui teil on aga laktoositalumatus, võiksite välja filtreerida ka juustu sisaldavad retseptid, seega tuleb oma soov täpselt sõnastada.

- **Ostunimekirja koostamine**. Soovime koostada ostunimekirja, võttes arvesse seda, mis meil juba kodus olemas on.

  Selle funktsiooni jaoks võime proovida kõike lahendada ühe viibaga või jagada selle kaheks viibaks. Proovime viimast lähenemisviisi. Soovitame lisada täiendava viiba, kuid selle toimimiseks tuleb esimese viiba tulemus lisada teise viiba konteksti.

  Leidke koodist koht, kus väljastatakse esimese viiba tulemus, ja lisage selle alla järgmine kood:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Pange tähele järgmist:

  1. Koostame uue prompti, lisades uuele promptile esimese prompti tulemuse:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Loome uue päringu, võttes arvesse ka esimeses promptis küsitud tokenite arvu, seega ütleme seekord `max_output_tokens` on 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Proovime seda koodi ja saame järgmise väljundi:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Täiustage seadistust

Praeguseks on meil töötav kood, kuid saame teha mõned muudatused, et seda veelgi paremaks muuta. Näiteks võiksime teha järgmist:

- **Eraldage saladused koodist**, näiteks API-võti. Saladused ei kuulu koodi ja neid tuleks hoida turvalises kohas. Saladuste koodist eraldamiseks saame kasutada keskkonnamuutujaid ja teeke, näiteks `python-dotenv` et laadida need failist. Koodis näeks see välja nii:

  1. Looge `.env` fail järgmise sisuga:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Pange tähele, et Microsoft Foundry Azure OpenAI puhul tuleb selle asemel määrata järgmised keskkonnamuutujad:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     Koodis laadiksite keskkonnamuutujad näiteks nii:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Paar sõna tokenite pikkuse kohta**. Peaksime arvestama, mitu tokenit on vaja soovitud teksti loomiseks. Tokenid maksavad raha, seega peaksime võimaluse korral kasutatavate tokenite arvu vähendama. Näiteks kas saame prompti sõnastada nii, et kasutaksime vähem tokeneid?

  Kasutatavate tokenite arvu muutmiseks saate kasutada `max_output_tokens` parameetrit. Näiteks kui soovite kasutada 100 tokenit, toimige nii:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Temperatuuriga katsetamine**. Me pole temperatuuri seni maininud, kuid see mõjutab oluliselt meie programmi toimimist. Mida suurem on temperatuuri väärtus, seda juhuslikum on väljund. Mida väiksem on temperatuuri väärtus, seda ennustatavam on väljund. Mõelge, kas soovite väljundisse varieeruvust või mitte.

  Temperatuuri muutmiseks saate kasutada `temperature` parameetrit. Näiteks kui soovite kasutada temperatuuri 0,5, toimige nii:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Pange tähele, et mida lähemal väärtus on 1,0-le, seda varieeruvam on väljund.

- **Valimi moodustamine sõltub mudelist ja arutluse seadetest**. Nendes näidetes kasutatakse `gpt-6-luna` nii, et arutlus on keelatud. Temperatuuri `githubmodels-*` märkmikud ja JavaScripti näide kasutavad Chat Completionsi, seega määravad need `reasoning_effort="none"` ja `max_completion_tokens` selle asemel. Vanemad `gpt-5-mini` näidised ei toetanud neid valimi moodustamise seadeid ning varasem majutatud Llama valik eemaldatakse kasutuselt enne meie ülevaate tähtaega. Kui mudelis on arutlus lubatud, kasutage järgmist:
  - **Promptide koostamine** – selged juhised, näited ja struktureeritud väljund (vaata õppetundi [04 – promptide koostamine](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) täidavad nüüd ülesande, mida varem täitsid valimi seaded.
  - **Arutluse seaded** – parameetrid, nagu arutluse põhjalikkus/ja vastuse põhjalikkus tasakaalustavad arutluse sügavust latentsuse ja kuludega.

  Vaadake [GPT-6 parameetrite juhendit](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) ja [Azure'i arutluse tuge](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) enne mudelite vahetamist. Arutlusvõimeline mudel ei pruugi automaatselt valimi moodustamise seadeid toetada. Väike tokenite ülempiir hõlmab ka arutlustokeneid, seega keelame nendes lühikestes harjutustes arutluse, et nähtava väljundi jaoks ruumi jääks.

## Ülesanne

Selle ülesande jaoks võite ise valida, mida ehitada.

Siin on mõned soovitused:

- Täiustage retseptide koostamise rakendust. Katsetage erinevaid temperatuuri väärtusi ja prompte, et näha, mida suudate välja mõelda.
- Looge „õpisõber“. See rakendus peaks suutma vastata teema kohta esitatud küsimustele, näiteks Pythoni kohta. Võite kasutada prompte nagu „Mis on üks Pythoni teema?“ või paluda näiteks ühe teema kohta koodi näidata.
- Ajaloo vestlusbot: muutke ajalugu elavaks, andke botile juhised kehastada mõnda ajaloolist tegelast ja küsige temalt tema elu ja ajastu kohta.

## Lahendus

### Õpisõber

Allpool on alustav prompt. Vaadake, kuidas seda kasutada ja oma soovi järgi kohandada.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Ajaloo vestlusbot

Võiksite kasutada näiteks järgmisi prompte:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Teadmiste kontroll

Mida teeb temperatuuri mõiste?

1. See määrab, kui juhuslik on väljund.
1. See määrab, kui pikk on vastus.
1. See määrab, mitu tokenit kasutatakse.

## 🚀 Väljakutse

Ülesannet lahendades proovige temperatuuri muuta: katsetage väärtustega 0, 0,5 ja 1. Pidage meeles, et 0 annab kõige vähem varieeruva ja 1 kõige varieeruvama tulemuse. Milline väärtus sobib teie rakendusele kõige paremini?

## Tubli töö! Jätka õppimist

Pärast selle õppetunni läbimist tutvuge meie [generatiivse tehisintellekti õpperessursside kogumikuga](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) et oma generatiivse tehisintellekti alaseid teadmisi edasi arendada!

Liikuge edasi 7. õppetüki juurde, kus vaatame, kuidas [vestlusrakendusi luua](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->