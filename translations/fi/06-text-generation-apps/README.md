# Tekstintuottosovellusten rakentaminen

[![Tekstintuottosovellusten rakentaminen](../../../translated_images/fi/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Katso tämän oppitunnin video napsauttamalla yllä olevaa kuvaa)_

Olet tähän mennessä nähnyt tässä oppimateriaalissa, että kehotteet ovat keskeinen käsite ja että on olemassa jopa kokonainen ala nimeltä ”kehotesuunnittelu”. Monet työkalut, kuten ChatGPT, Office 365 ja Microsoft Power Platform, tukevat kehotteiden käyttämistä tehtävien suorittamiseen.

Jotta voit lisätä tällaisen toiminnallisuuden sovellukseen, sinun on ymmärrettävä käsitteitä kuten kehotteet ja täydennykset sekä valittava käytettävä kirjasto. Juuri tämän opit tässä luvussa.

## Johdanto

Tässä luvussa:

- Tutustut openai-kirjastoon ja sen keskeisiin käsitteisiin.
- Rakennat tekstintuottosovelluksen openai-kirjaston avulla.
- Opit käyttämään käsitteitä kuten kehote, lämpötila ja tokenit tekstintuottosovelluksen rakentamiseen.

## Oppimistavoitteet

Tämän oppitunnin lopussa osaat:

- Selittää, mikä tekstintuottosovellus on.
- Rakentaa tekstintuottosovelluksen openai-kirjaston avulla.
- Määrittää sovelluksen käyttämään enemmän tai vähemmän tokeneita sekä muuttaa lämpötilaa erilaisten tulosteiden tuottamiseksi.

## Mikä tekstintuottosovellus on?

Sovelluksella on yleensä jonkinlainen käyttöliittymä, esimerkiksi jokin seuraavista:

- Komentopohjainen. Konsolisovellukset ovat tyypillisiä sovelluksia, joihin kirjoitetaan komento ja jotka suorittavat tehtävän. Esimerkiksi `git` on komentopohjainen sovellus.
- Käyttöliittymä (UI). Joissakin sovelluksissa on graafinen käyttöliittymä (GUI), jossa napsautetaan painikkeita, syötetään tekstiä, valitaan vaihtoehtoja ja niin edelleen.

### Konsoli- ja käyttöliittymäsovellukset ovat rajallisia

Vertaa tätä komentopohjaiseen sovellukseen, johon kirjoitat komennon:

- **Se on rajallinen**. Et voi kirjoittaa mitä tahansa komentoa, vaan ainoastaan sovelluksen tukemia komentoja.
- **Kielisidonnainen**. Jotkin sovellukset tukevat useita kieliä, mutta oletusarvoisesti sovellus on rakennettu tietylle kielelle, vaikka kielitukea voikin lisätä.

### Tekstintuottosovellusten edut

Miten tekstintuottosovellus sitten eroaa näistä?

Tekstintuottosovellus tarjoaa enemmän joustavuutta: et rajoitu tiettyihin komentoihin tai syöttökieleen. Voit sen sijaan käyttää luonnollista kieltä sovelluksen kanssa. Lisäksi käytössäsi on tietolähde, joka on koulutettu valtavalla tietoaineistolla, kun taas perinteinen sovellus saattaa rajoittua tietokannan sisältöön.

### Mitä voin rakentaa tekstintuottosovelluksella?

Voit rakentaa monenlaisia sovelluksia. Esimerkiksi:

- **Keskustelubotti**. Keskustelubotti voisi vastata esimerkiksi yritystäsi ja sen tuotteita koskeviin kysymyksiin.
- **Apuohjelma**. Suuret kielimallit soveltuvat erinomaisesti esimerkiksi tekstin tiivistämiseen, oivallusten poimimiseen tekstistä sekä ansioluetteloiden ja muiden tekstien tuottamiseen.
- **Koodausavustaja**. Käyttämästäsi kielimallista riippuen voit rakentaa koodausavustajan, joka auttaa sinua kirjoittamaan koodia. Voit esimerkiksi käyttää GitHub Copilotin ja ChatGPT:n kaltaisia tuotteita koodin kirjoittamisen apuna.

## Miten pääsen alkuun?

Sinun on löydettävä tapa integroitua suureen kielimalliin. Tähän on yleensä kaksi vaihtoehtoa:

- Käytä rajapintaa. Muodostat verkkopyyntöjä, jotka sisältävät kehotteesi, ja saat vastauksena tuotettua tekstiä.
- Käytä kirjastoa. Kirjastot kapseloivat rajapintakutsut ja helpottavat niiden käyttöä.

## Kirjastot/SDK:t

Suurten kielimallien kanssa työskentelyyn on muutamia tunnettuja kirjastoja, kuten:

- **openai**, tämä kirjasto helpottaa yhteyden muodostamista malliin ja kehotteiden lähettämistä.

Lisäksi on korkeamman tason kirjastoja, kuten:

- **Langchain**. Langchain on tunnettu ja tukee Pythonia.
- **Semantic Kernel**. Semantic Kernel on Microsoftin kirjasto, joka tukee kieliä C#, Python ja Java.

## Ensimmäinen sovellus openai-kirjastolla

Katsotaan, miten voimme rakentaa ensimmäisen sovelluksemme, mitä kirjastoja tarvitsemme, kuinka paljon työtä tarvitaan ja niin edelleen.

### Asenna openai

OpenAI:n tai Azure OpenAI:n kanssa työskentelyyn on saatavilla monia kirjastoja. Myös ohjelmointikieliä voi käyttää useita, kuten C#, Python, JavaScript ja Java. Olemme valinneet Python-kirjaston `openai`, joten asennamme sen työkalulla `pip`.

```bash
pip install openai
```

### Luo resurssi

Sinun on suoritettava seuraavat vaiheet:

- Luo Azure-tili [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Hanki käyttöoikeus Azure OpenAI:hin. Siirry osoitteeseen [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) ja pyydä käyttöoikeutta.

  > [!NOTE]
  > Kirjoitushetkellä Azure OpenAI:n käyttöoikeutta on haettava.

- Asenna Python <https://www.python.org/>
- Luo Azure OpenAI Service -resurssi. Katso tästä oppaasta, miten voit [luoda resurssin](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Etsi API-avain ja päätepiste

Tässä vaiheessa sinun on kerrottava `openai`-kirjastolle, mitä API-avainta sen tulee käyttää. Löydät API-avaimesi siirtymällä Azure OpenAI -resurssisi ”Keys and Endpoint” -osioon ja kopioimalla ”Key 1” -arvon.

![Azure Portalin Keys and Endpoint -resurssinäkymä](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Nyt kun olet kopioinut nämä tiedot, määritetään kirjastot käyttämään niitä.

> [!NOTE]
> API-avain kannattaa pitää erillään koodista. Voit tehdä tämän ympäristömuuttujien avulla.
>
> - Aseta ympäristömuuttujan `OPENAI_API_KEY` arvoksi API-avaimesi.
>   `export OPENAI_API_KEY='sk-...'`

### Määritä Azure-asetukset

Jos käytät Azure OpenAI:ta (nykyisin osa Microsoft Foundryä), määritä asetukset seuraavasti. Käytämme tavallista `OpenAI`-asiakasta, joka on suunnattu Azure OpenAI:n `/openai/v1/`-päätepisteeseen. Se toimii Responses API:n kanssa eikä tarvitse `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Yllä määritämme seuraavat:

- `api_key`, tämä on Azure Portalista tai Microsoft Foundry -portaalista löytyvä API-avaimesi.
- `base_url`, tämä on Foundry-resurssisi päätepiste, jonka perään on lisätty `/openai/v1/`. Vakaa v1-päätepiste toimii sekä OpenAI:n että Azure OpenAI:n kanssa ilman `api_version`-hallintaa.

> [!NOTE] > `os.environ` lukee ympäristömuuttujia. Voit käyttää sitä esimerkiksi ympäristömuuttujien `AZURE_OPENAI_API_KEY` ja `AZURE_OPENAI_ENDPOINT` lukemiseen. Aseta nämä ympäristömuuttujat päätteessäsi tai käyttämällä esimerkiksi kirjastoa `dotenv`.

## Tuota tekstiä

Tekstiä tuotetaan käyttämällä Responses API:a metodin `responses.create` kautta. Tässä on esimerkki:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Yllä olevassa koodissa luomme vastauksen ja annamme sille käytettävän mallin ja kehotteen. Tulostamme sitten tuotetun tekstin käyttämällä `response.output_text`.

### Usean vuoron keskustelut

Responses API soveltuu sekä yhden vuoron tekstintuottoon että usean vuoron keskustelubotteihin - voit rakentaa keskustelun antamalla viestiluettelon kohdassa `input`:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Tästä toiminnallisuudesta kerrotaan lisää tulevassa luvussa.

## Harjoitus - ensimmäinen tekstintuottosovelluksesi

Nyt kun olemme oppineet asentamaan ja määrittämään openai-kirjaston, on aika rakentaa ensimmäinen tekstintuottosovelluksesi. Rakenna sovellus seuraavien vaiheiden avulla:

1. Luo virtuaaliympäristö ja asenna openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Jos käytät Windowsia, kirjoita `venv\Scripts\activate` komennon `source venv/bin/activate` sijaan.

   > [!NOTE]
   > Etsi Azure OpenAI -avaimesi siirtymällä osoitteeseen [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst), etsimällä `Open AI`, valitsemalla `Open AI resource` ja sitten `Keys and Endpoint` sekä kopioimalla arvon `Key 1`.

1. Luo _app.py_-tiedosto ja lisää siihen seuraava koodi:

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
   > Jos käytät tavallista OpenAI:ta (et Azurea), käytä `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ilman `base_url`) ja anna käyttöönoton nimen sijaan mallin nimi, kuten `gpt-5-mini`.

   Sinun pitäisi nähdä seuraavanlainen tuloste:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Erilaisia kehotteita eri tarkoituksiin

Olet nyt nähnyt, miten tekstiä tuotetaan kehotteen avulla. Sinulla on jopa toimiva ohjelma, jota voit muokata tuottamaan erityyppisiä tekstejä.

Kehotteita voi käyttää kaikenlaisiin tehtäviin. Esimerkiksi:

- **Tuota tietynlaista tekstiä**. Voit esimerkiksi tuottaa runon, tietovisakysymyksiä ja niin edelleen.
- **Hae tietoa**. Voit hakea tietoa kehotteilla, esimerkiksi kysymällä ”Mitä CORS tarkoittaa verkkokehityksessä?”.
- **Tuota koodia**. Voit tuottaa koodia kehotteilla, esimerkiksi kehittää sähköpostiosoitteiden tarkistamiseen käytettävän säännöllisen lausekkeen tai vaikkapa tuottaa kokonaisen ohjelman, kuten verkkosovelluksen.

## Käytännöllisempi käyttötapaus: reseptigeneraattori

Kuvitellaan, että sinulla on kotona raaka-aineita ja haluat valmistaa jotakin. Tarvitset siihen reseptin. Voit etsiä reseptejä hakukoneella tai käyttää siihen suurta kielimallia.

Voisit kirjoittaa esimerkiksi tällaisen kehotteen:

> "Näytä minulle 5 reseptiä, joissa käytetään seuraavia raaka-aineita: kanaa, perunoita ja porkkanoita. Luettele kunkin reseptin kaikki raaka-aineet"

Yllä olevalla kehotteella saatat saada seuraavanlaisen vastauksen:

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

Tämä tulos on hieno, tiedän mitä valmistaa. Tässä vaiheessa hyödyllisiä parannuksia voisivat olla:

- Sellaisten raaka-aineiden suodattaminen pois, joista en pidä tai joille olen allerginen.
- Ostoslistan tuottaminen siltä varalta, ettei minulla ole kaikkia raaka-aineita kotona.

Lisätään näitä tapauksia varten toinen kehote:

> "Poista reseptit, joissa on valkosipulia, sillä olen sille allerginen, ja korvaa se jollakin muulla. Laadi myös reseptejä varten ostoslista ottaen huomioon, että minulla on jo kotona kanaa, perunoita ja porkkanoita."

Nyt saat uuden tuloksen:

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

Siinä on viisi reseptiä ilman valkosipulia sekä ostoslista, jossa on otettu huomioon se, mitä sinulla on jo kotona.

## Harjoitus - rakenna reseptigeneraattori

Nyt kun olemme käyneet läpi esimerkkitilanteen, kirjoitetaan sitä vastaava koodi. Noudata seuraavia vaiheita:

1. Käytä olemassa olevaa _app.py_-tiedostoa lähtökohtana
1. Etsi muuttuja `prompt` ja muuta sen koodi seuraavaksi:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Jos suoritat koodin nyt, sinun pitäisi nähdä seuraavanlainen tuloste:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > HUOMAA, että suuri kielimalli on epädeterministinen, joten saatat saada eri tuloksen joka kerta, kun suoritat ohjelman.

   Hienoa, katsotaan, miten voimme parantaa sovellusta. Haluamme tehdä koodista joustavan, jotta raaka-aineita ja reseptien määrää voidaan muokata ja muuttaa.

1. Muutetaan koodia seuraavasti:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Koodin testiajo voisi näyttää tältä:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Paranna sovellusta lisäämällä suodatin ja ostoslista

Meillä on nyt toimiva sovellus, joka pystyy tuottamaan reseptejä ja on joustava, koska se saa käyttäjältä sekä reseptien määrän että käytettävät raaka-aineet.

Parannamme sitä edelleen lisäämällä seuraavat:

- **Suodata raaka-aineita pois**. Haluamme voida suodattaa pois raaka-aineet, joista emme pidä tai joille olemme allergisia. Tätä varten voimme muokata olemassa olevaa kehotetta ja lisätä sen loppuun suodatusehdon seuraavasti:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Yllä lisäämme kehotteen loppuun `{filter}` ja saamme myös suodattimen arvon käyttäjältä.

  Esimerkki ohjelman suorituksen aikana annettavista syötteistä voisi nyt näyttää tältä:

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

  Kuten näet, kaikki maitoa sisältävät reseptit on suodatettu pois. Jos olet kuitenkin laktoosi-intolerantti, saatat haluta suodattaa pois myös juustoa sisältävät reseptit, joten on tärkeää olla täsmällinen.

- **Luo ostoslista**. Haluamme luoda ostoslistan, jossa otetaan huomioon, mitä meillä on jo kotona.

  Tätä toimintoa varten voisimme joko yrittää ratkaista kaiken yhdellä kehotteella tai jakaa sen kahteen kehotteeseen. Kokeillaan jälkimmäistä tapaa. Ehdotamme tässä toisen kehotteen lisäämistä, mutta jotta se toimisi, meidän on lisättävä ensimmäisen kehotteen tulos toisen kehotteen kontekstiksi.

  Etsi koodista kohta, joka tulostaa ensimmäisen kehotteen tuloksen, ja lisää sen alle seuraava koodi:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Huomaa seuraavat seikat:

  1. Muodostamme uuden kehotteen lisäämällä siihen ensimmäisen kehotteen tuloksen:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Teemme uuden pyynnön, mutta otamme myös huomioon ensimmäisessä kehotteessa pyytämämme tokenien määrän, joten tällä kertaa `max_output_tokens` on 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     Kun kokeilemme tätä koodia, saamme seuraavan tulosteen:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Paranna kokoonpanoasi

Tähän mennessä meillä on toimivaa koodia, mutta voimme tehdä joitakin muutoksia parantaaksemme sitä entisestään. Meidän kannattaa tehdä esimerkiksi seuraavaa:

- **Erota salaisuudet koodista**, kuten API-avain. Salaisuudet eivät kuulu koodiin, vaan ne tulee tallentaa turvalliseen paikkaan. Salaisuuksien erottamiseksi koodista voimme käyttää ympäristömuuttujia ja kirjastoja, kuten `python-dotenv`, niiden lataamiseen tiedostosta. Näin se näyttäisi koodissa:

  1. Luo `.env`-tiedosto, jossa on seuraava sisältö:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Huomaa, että Microsoft Foundryn Azure OpenAI -palvelua varten sinun on asetettava sen sijaan seuraavat ympäristömuuttujat:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     Koodissa lataisit ympäristömuuttujat näin:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Sana tokenien pituudesta**. Meidän kannattaa miettiä, kuinka monta tokenia tarvitsemme haluamamme tekstin luomiseen. Tokenit maksavat, joten meidän tulisi mahdollisuuksien mukaan pyrkiä käyttämään niitä säästeliäästi. Voimmeko esimerkiksi muotoilla kehotteen niin, että voimme käyttää vähemmän tokeneita?

  Käytettyjen tokenien määrää voi muuttaa käyttämällä parametria `max_output_tokens`. Jos haluat käyttää esimerkiksi 100 tokenia, toimisit näin:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Kokeile lämpötilaa**. Emme ole vielä maininneet lämpötilaa, mutta se on tärkeä tekijä ohjelmamme toiminnan kannalta. Mitä suurempi lämpötila-arvo on, sitä satunnaisempi tuloste on. Vastaavasti mitä pienempi lämpötila-arvo on, sitä ennustettavampi tuloste on. Mieti, haluatko tulosteeseesi vaihtelua.

  Lämpötilaa voi muuttaa käyttämällä parametria `temperature`. Jos haluat käyttää esimerkiksi lämpötilaa 0.5, toimisit näin:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Huomaa, että mitä lähempänä arvo on lukua 1.0, sitä vaihtelevampi tuloste on.

- **Päättelymallit eivät käytä parametria `temperature`**. Tämä on tärkeä muutos vuonna 2026. Microsoft Foundryn nykyiset, vanhentuneiksi merkitsemättömät mallit ovat **päättelymalleja** (GPT-5-perhe ja o-sarja), eivätkä ne **tue parametreja `temperature` tai `top_p`** (eivätkä myöskään parametria `max_tokens`; käytä parametria `max_output_tokens`). Jos lähetät parametrin `temperature` mallille `gpt-5-mini`, saat virheen "parameter not supported". Jos siis haluat kokeilla yllä olevaa lämpötilaesimerkkiä, kohdista se malliin, joka tukee yhä otannan hallintaa — esimerkiksi avoimeen **Llama**-malliin, kuten malliin `Llama-3.3-70B-Instruct`, joka löytyy [Microsoft Foundryn malliluettelosta](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), ja kutsu sitä Foundry Models / Azure AI Inference -päätepisteen kautta (samalla tavalla kuin `githubmodels-*`-esimerkeissä). GPT-5:n kaltaisten päättelymallien tulostetta ohjataan eri tavoin:
  - **Kehotetekniikka** - selkeät ohjeet, esimerkit ja jäsennelty tuloste (katso oppitunti [04 - Kehotetekniikka](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) hoitavat tehtävän, johon otannan säätimet ennen pystyivät.
  - **Päättelyn ohjaimet** - parametrit, kuten päättelyn vaativuus ja vastausten yksityiskohtaisuus, ovat kompromissi päättelyn syvyyden sekä viiveen ja kustannusten välillä.

  Lyhyesti: `temperature`/`top_p` toimivat yhä monissa malleissa (Llama, Mistral, Phi ja GPT-4.x-perheessä, vaikka GPT-4.x on poistumassa käytöstä), mutta suuntana on käyttää kehotetekniikkaa ja päättelyn ohjaimia GPT-5:n kaltaisissa päättelymalleissa.

## Tehtävä

Tässä tehtävässä voit valita, mitä rakennat.

Tässä muutamia ehdotuksia:

- Muokkaa reseptigeneraattorisovellusta ja paranna sitä entisestään. Kokeile erilaisia lämpötila-arvoja ja kehotteita nähdäksesi, mitä saat aikaan.
- Rakenna "opiskelukaveri". Sovelluksen pitäisi pystyä vastaamaan jotakin aihetta, kuten Pythonia, koskeviin kysymyksiin. Voit käyttää esimerkiksi kehotteita "Mitä jokin tietty aihe Pythonissa tarkoittaa?" tai pyytää sitä näyttämään koodia tietystä aiheesta.
- Historiabotti: herätä historia eloon ohjeistamalla botti esittämään jotakin historiallista henkilöä ja kysymällä siltä kysymyksiä tämän elämästä ja aikakaudesta.

## Ratkaisu

### Opiskelukaveri

Alla on aloituskehote. Katso, miten voit käyttää sitä ja muokata sitä mieleiseksesi.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Historiabotti

Tässä on muutamia kehotteita, joita voit käyttää:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Tietotesti

Mitä lämpötilan käsite tekee?

1. Se ohjaa, kuinka satunnainen tuloste on.
1. Se ohjaa, kuinka pitkä vastaus on.
1. Se ohjaa, kuinka monta tokenia käytetään.

## 🚀 Haaste

Kun työskentelet tehtävän parissa, kokeile eri lämpötila-arvoja: aseta arvoksi 0, 0.5 ja 1. Muista, että 0 tuottaa vähiten vaihtelua ja 1 eniten. Mikä arvo toimii parhaiten sovelluksessasi?

## Hienoa työtä! Jatka oppimista

Kun olet suorittanut tämän oppitunnin, tutustu [Generatiivisen tekoälyn oppimiskokoelmaamme](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ja syvennä generatiivista tekoälyosaamistasi!

Siirry oppitunnille 7, jossa tutustumme siihen, miten [rakennetaan keskustelusovelluksia](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->