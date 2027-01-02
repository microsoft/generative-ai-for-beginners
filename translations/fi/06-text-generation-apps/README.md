# Tekstintuotantosovellusten rakentaminen

[![Tekstintuotantosovellusten rakentaminen](../../../translated_images/fi/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Katso tämän oppitunnin video napsauttamalla yllä olevaa kuvaa)_

Olet tähän mennessä tässä oppimateriaalissa tutustunut keskeisiin käsitteisiin, kuten kehotteisiin, ja jopa kokonaan uuteen alaan, jota kutsutaan ”kehotetekniikaksi”. Monet käyttämäsi työkalut, kuten ChatGPT, Office 365 ja Microsoft Power Platform, tukevat kehotteiden käyttöä erilaisten tehtävien suorittamiseen.

Jos haluat lisätä tällaisen käyttökokemuksen sovellukseen, sinun on ymmärrettävä käsitteitä, kuten kehotteet ja täydennykset, ja valittava kirjasto, jonka kanssa työskentelet. Juuri tämän opit tässä luvussa.

## Johdanto

Tässä luvussa:

- Tutustut openai-kirjastoon ja sen keskeisiin käsitteisiin.
- Rakennat tekstintuotantosovelluksen openai-kirjaston avulla.
- Opit käyttämään käsitteitä, kuten kehote, lämpötila ja tokenit, tekstintuotantosovelluksen rakentamiseen.

## Oppimistavoitteet

Tämän oppitunnin päätteeksi osaat:

- selittää, mikä tekstintuotantosovellus on.
- rakentaa tekstintuotantosovelluksen openai-kirjaston avulla.
- määrittää sovelluksesi käyttämään enemmän tai vähemmän tokeneita ja muuttaa myös lämpötilaa tulosten vaihtelun lisäämiseksi.

## Mikä on tekstintuotantosovellus?

Tavallisesti sovellusta rakentaessasi siinä on jonkinlainen käyttöliittymä, kuten seuraava:

- Komentopohjainen. Konsolisovellukset ovat tyypillisiä sovelluksia, joissa kirjoitat komennon ja sovellus suorittaa tehtävän. Esimerkiksi `git` on komentopohjainen sovellus.
- Käyttöliittymä (käyttöliittymä). Joissakin sovelluksissa on graafinen käyttöliittymä (graafinen käyttöliittymä) , jossa napsautat painikkeita, syötät tekstiä, valitset vaihtoehtoja ja paljon muuta.

### Konsoli- ja käyttöliittymäsovellusten rajoitukset

Vertaa sitä komentopohjaiseen sovellukseen, jossa kirjoitat komennon:

- **Se on rajoitettu**. Et voi kirjoittaa mitä tahansa komentoa, vaan ainoastaan sellaisia, joita sovellus tukee.
- **Kielikohtainen**. Jotkin sovellukset tukevat useita kieliä, mutta oletusarvoisesti sovellus on rakennettu tiettyä kieltä varten, vaikka siihen voikin lisätä tuen muille kielille.

### Tekstintuotantosovellusten edut

Miten tekstintuotantosovellus siis eroaa muista?

Tekstintuotantosovellus on joustavampi: et ole sidottu komentojoukkoon tai tiettyyn syöttökieleen. Sen sijaan voit käyttää luonnollista kieltä vuorovaikutukseen sovelluksen kanssa. Toinen etu on, että käytössäsi on jo valmiiksi tietolähde, joka on koulutettu valtavalla tietomäärällä, kun taas perinteinen sovellus saattaa rajoittua tietokannassa olevaan sisältöön.

### Mitä tekstintuotantosovelluksella voi rakentaa?

Voit rakentaa monenlaisia sovelluksia. Esimerkiksi:

- **Chatbotin**. Chatbot, joka vastaa esimerkiksi yritystäsi ja sen tuotteita koskeviin kysymyksiin, voi olla hyvä käyttökohde.
- **Apuohjelman**. LLM-kielimallit soveltuvat erinomaisesti esimerkiksi tekstin tiivistämiseen, tekstistä oivallusten löytämiseen sekä tekstin, kuten ansioluetteloiden, tuottamiseen.
- **Koodausavustajan**. Käyttämästäsi kielimallista riippuen voit rakentaa koodausavustajan, joka auttaa sinua kirjoittamaan koodia. Voit esimerkiksi käyttää GitHub Copilotin kaltaista tuotetta tai ChatGPT:tä koodin kirjoittamisen apuna.

## Miten pääsen alkuun?

Sinun täytyy löytää tapa integroida LLM-kielimalli, mikä tarkoittaa yleensä jompaakumpaa seuraavista lähestymistavoista:

- Käytä rajapintaa. Tällöin muodostat verkkopyyntöjä kehotteesi kanssa ja saat takaisin tuotettua tekstiä.
- Käytä kirjastoa. Kirjastot kapseloivat rajapintakutsut ja helpottavat niiden käyttöä.

Microsoft Foundrya varten noudata ohjeita, jotka koskevat [palveluntarjoajan ja elinkaaren määrityksiä](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
ennen käyttöönottoa. Esimerkki [itsenäisestä Python-reseptistä](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
tukee joko sallittua resurssiavainta tai [avaimetonta Microsoft Entra ID -todennusta](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Tämä todennustavan vaihto koskee vain tätä skriptiä; muistikirjoissa ja
TypeScript-esimerkeissä käytetään edelleen dokumentoitua avainpohjaista määritystä.

## Kirjastot/SDK:t

LLM-kielimallien kanssa työskentelyyn on muutamia tunnettuja kirjastoja, kuten:

- **openai**, tämän kirjaston avulla voit helposti muodostaa yhteyden malliin ja lähettää sille kehotteita.

Lisäksi on korkeamman tason kirjastoja, kuten:

- **Langchain**. Langchain on tunnettu ja tukee Pythonia.
- **Semantic Kernel**. Semantic Kernel on Microsoftin kirjasto, joka tukee kieliä C#, Python ja Java.

## Ensimmäinen sovellus openai-kirjastolla

Katsotaan, miten rakennamme ensimmäisen sovelluksemme, mitä kirjastoja tarvitsemme ja paljonko siihen tarvitaan.

### openai-kirjaston asentaminen

OpenAI:n tai Azure OpenAI:n kanssa vuorovaikutukseen on saatavilla monia kirjastoja. Käytettävissä on myös lukuisia ohjelmointikieliä, kuten C#, Python, JavaScript, Java ja monet muut. Olemme valinneet käytettäväksi `openai` Python-kirjaston, joten käytämme komentoa `pip` sen asentamiseen.

```bash
pip install openai
```

### Resurssin luominen

Suorita seuraavat vaiheet:

- Luo Azure-tili [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Hanki Azure OpenAI -käyttöoikeus. Siirry osoitteeseen [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) ja pyydä käyttöoikeutta.

  > [!NOTE]
  > Tätä kirjoitettaessa Azure OpenAI -käyttöoikeutta on haettava erikseen.

- Asenna Python <https://www.python.org/>
- Luo Azure OpenAI Service -resurssi. Tässä oppaassa kerrotaan, miten voit [luoda resurssin](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Etsi API-avain ja päätepiste

Tässä vaiheessa sinun on kerrottava `openai` kirjastolle, mitä API-avainta käytetään. Etsi API-avain Azure OpenAI -resurssisi osiosta ”Keys and Endpoint” ja kopioi ”Key 1” -arvo.

![Azure-portaalin Keys and Endpoint -resurssinäkymä](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Kun olet kopioinut nämä tiedot, määritetään kirjastot käyttämään niitä.

> [!NOTE]
> API-avain kannattaa pitää erillään koodista. Voit tehdä tämän käyttämällä ympäristömuuttujia.
>
> - Aseta ympäristömuuttuja `OPENAI_API_KEY` API-avaimesi arvoksi.
>   `export OPENAI_API_KEY='sk-...'`

### Azure-määritysten asetukset

Jos käytät Azure OpenAIta (joka on nyt osa Microsoft Foundrya), määritykset tehdään seuraavasti. Käytämme tavallista `OpenAI` asiakasohjelmaa, joka osoittaa Azure OpenAI `/openai/v1/` -päätepisteeseen. Se toimii Responses API:n kanssa eikä vaadi `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Yllä määritämme seuraavat:

- `api_key`, tämä on Azure-portaalista tai Microsoft Foundry -portaalista löytyvä API-avaimesi.
- `base_url`, tämä on Foundry-resurssisi päätepiste, johon on `/openai/v1/` liitetty. Vakaa v1-päätepiste toimii sekä OpenAI:n että Azure OpenAI:n kanssa ilman `api_version` hallintaa.

> [!NOTE] > `os.environ` lukee ympäristömuuttujia. Sen avulla voit lukea esimerkiksi ympäristömuuttujia `AZURE_OPENAI_API_KEY` ja `AZURE_OPENAI_ENDPOINT`. Aseta nämä ympäristömuuttujat päätteessäsi tai käyttämällä kirjastoa, kuten `dotenv`.

## Tekstin tuottaminen

Tekstiä tuotetaan käyttämällä Responses API:a metodin `responses.create` kautta. Tässä on esimerkki:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Yllä olevassa koodissa luomme vastauksen ja välitämme sille käytettävän mallin ja kehotteen. Tulostamme sitten tuotetun tekstin komennolla `response.output_text`.

### Usean vuoron keskustelut

Responses API soveltuu hyvin sekä yksittäisen vuoron tekstintuotantoon että usean vuoron chatbotteihin – muodostat keskustelun antamalla luettelon viesteistä `input` :

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Tästä toiminnallisuudesta lisää tulevassa luvussa.

## Harjoitus – ensimmäinen tekstintuotantosovelluksesi

Nyt kun olemme oppineet määrittämään ja konfiguroimaan openai-kirjaston, on aika rakentaa ensimmäinen tekstintuotantosovelluksesi. Rakenna sovelluksesi seuraavasti:

1. Luo virtuaaliympäristö ja asenna openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Jos käytät Windowsia, kirjoita `venv\Scripts\activate` komennon sijaan `source venv/bin/activate`.

   > [!NOTE]
   > Etsi Azure OpenAI -avaimesi siirtymällä osoitteeseen [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) ja etsi `Open AI` ja valitse `Open AI resource` ja valitse sitten `Keys and Endpoint` ja kopioi `Key 1` arvo.

1. Luo tiedosto _app.py_ ja lisää siihen seuraava koodi:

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
   > Jos käytät tavallista OpenAIta (etkä Azurea), käytä asetusta `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ei `base_url`) ja välitä käyttöönottomäärityksen nimen sijasta mallin nimi, kuten `gpt-6-luna` . Tutustu [palveluntarjoajakohtaiseen elinkaaritarkistukseen](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azuren ja suoran OpenAI-käytön aikataulut eroavat toisistaan.

   Tulosteen pitäisi näyttää esimerkiksi tältä:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Erilaisia kehotteita eri tarkoituksiin

Olet nyt nähnyt, miten tekstiä tuotetaan kehotteen avulla. Sinulla on jopa käynnissä oleva ohjelma, jota voit muokata ja muuttaa tuottamaan erilaisia tekstejä.

Kehotteita voi käyttää kaikenlaisiin tehtäviin. Esimerkiksi:

- **Tekstin tyypin tuottaminen**. Voit esimerkiksi tuottaa runon tai tietokilpailun kysymyksiä.
- **Tietojen etsiminen**. Voit etsiä tietoja kehotteiden avulla, kuten seuraavassa esimerkissä: ”Mitä CORS tarkoittaa verkkokehityksessä?”
- **Koodin tuottaminen**. Voit tuottaa koodia kehotteiden avulla, esimerkiksi kehittää säännöllisen lausekkeen sähköpostiosoitteiden vahvistamiseen tai vaikkapa tuottaa kokonaisen ohjelman, kuten verkkosovelluksen.

## Käytännöllisempi käyttötapaus: reseptigeneraattori

Kuvittele, että sinulla on kotona raaka-aineita ja haluat valmistaa ruokaa. Tarvitset siihen reseptin. Voit etsiä reseptejä hakukoneella tai pyytää siihen apua LLM-kielimallilta.

Voisit kirjoittaa esimerkiksi tällaisen kehotteen:

> ”Näytä viisi reseptiä ruokaan, jossa käytetään seuraavia aineksia: kanaa, perunoita ja porkkanoita. Luettele kunkin reseptin kaikki käytetyt ainekset.”

Edellä olevan kehotteen perusteella saatat saada esimerkiksi seuraavanlaisen vastauksen:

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

Tämä tulos on hyvä, sillä nyt tiedän, mitä kokata. Tässä vaiheessa hyödyllisiä parannuksia voisivat olla:

- Niiden ainesten suodattaminen pois, joista en pidä tai joille olen allerginen.
- Ostoslistan laatiminen siltä varalta, ettei minulla ole kaikkia aineksia kotona.

Lisätään edellä mainittuja tapauksia varten uusi kehote:

> ”Poista reseptit, joissa on valkosipulia, sillä olen sille allerginen, ja korvaa se jollakin muulla. Laadi myös reseptien ostoslista ottaen huomioon, että minulla on jo kotona kanaa, perunoita ja porkkanoita.”

Nyt saat uuden tuloksen, nimittäin:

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

Tässä ovat viisi reseptiäsi. Niissä ei ole mainittu valkosipulia, ja mukana on myös ostoslista, jossa on huomioitu, mitä sinulla jo on kotona.

## Harjoitus – rakenna reseptigeneraattori

Nyt kun olemme käyneet läpi esimerkkitilanteen, kirjoitetaan sitä vastaava koodi. Toimi seuraavasti:

1. Käytä olemassa olevaa tiedostoa _app.py_ lähtökohtana
1. Etsi muuttuja `prompt` ja muuta sen koodi seuraavaksi:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Jos suoritat nyt koodin, tulosteen pitäisi olla esimerkiksi seuraavanlainen:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > HUOMAUTUS: LLM-kielimallisi ei ole deterministinen, joten saatat saada eri tuloksia joka kerta, kun suoritat ohjelman.

   Hienoa, katsotaan, miten voimme parantaa tätä. Haluamme tehdä koodista joustavan, jotta aineksia ja reseptien määrää voi muuttaa ja mukauttaa.

1. Muokataan koodia seuraavasti:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Kun koodi suoritetaan testiksi, tulos voi näyttää tältä:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Paranna lisäämällä suodatin ja ostoslista

Meillä on nyt toimiva sovellus, joka pystyy tuottamaan reseptejä ja on joustava, sillä se käyttää käyttäjän syötteitä sekä reseptien määrän että käytettävien ainesten osalta.

Voimme parantaa sitä vielä lisäämällä seuraavat ominaisuudet:

- **Ainesten suodattaminen pois**. Haluamme voida suodattaa pois ainekset, joista emme pidä tai joille olemme allergisia. Voimme tehdä tämän muokkaamalla olemassa olevaa kehotetta ja lisäämällä sen loppuun suodatusehdon näin:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Yllä lisäämme `{filter}` kehotteen loppuun ja tallennamme myös käyttäjän antaman suodatusarvon.

  Ohjelman suorittamisen syöte voi nyt näyttää esimerkiksi tältä:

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

  Kuten huomaat, kaikki maitoa sisältävät reseptit on suodatettu pois. Jos kuitenkin olet laktoosi-intolerantikko, saatat haluta suodattaa pois myös juustoa sisältävät reseptit, joten suodatusehto on määriteltävä tarkasti.

- **Ostoslistan laatiminen**. Haluamme laatia ostoslistan ottaen huomioon, mitä meillä jo on kotona.

  Tämän toiminnallisuuden toteuttamiseen voisimme yrittää ratkaista kaiken yhdellä kehotteella tai jakaa tehtävän kahdeksi kehotteeksi. Kokeillaan jälkimmäistä tapaa. Ehdotamme tässä uuden kehotteen lisäämistä, mutta sen toimimiseksi ensimmäisen kehotteen tulos on lisättävä toisen kehotteen kontekstiksi.

  Etsi koodista kohta, jossa ensimmäisen kehotteen tulos tulostetaan, ja lisää sen alle seuraava koodi:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Huomaa seuraava:

  1. Rakennamme uuden kehotteen lisäämällä ensimmäisen kehotteen tuloksen uuteen kehotteeseen:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Teemme uuden pyynnön, mutta huomioimme myös ensimmäisessä kehotteessa pyytämämme tokenien määrän, joten tällä kertaa sanomme `max_output_tokens` on 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Kun kokeilemme tätä koodia, saamme seuraavan tuloksen:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Paranna asetuksiasi

Tähän mennessä meillä on toimivaa koodia, mutta voimme tehdä muutamia muutoksia parantaaksemme sitä entisestään. Kannattaa esimerkiksi:

- **Erottaa salaisuudet koodista**, kuten API-avain. Salaisuudet eivät kuulu koodiin, vaan ne tulee tallentaa turvalliseen paikkaan. Voimme erottaa salaisuudet koodista ympäristömuuttujien ja esimerkiksi `python-dotenv` kaltaisten kirjastojen avulla, jotta ne voidaan ladata tiedostosta. Tältä se näyttäisi koodissa:

  1. Luo `.env` tiedosto, jonka sisältö on seuraava:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Huomaa, että Azure OpenAI in Microsoft Foundrya varten sinun on asetettava sen sijaan seuraavat ympäristömuuttujat:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     Koodissa ympäristömuuttujat ladataan näin:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Muutama sana tokenien pituudesta**. Kannattaa miettiä, kuinka monta tokenia tarvitsemme haluamamme tekstin tuottamiseen. Tokenit maksavat, joten meidän tulisi mahdollisuuksien mukaan käyttää niitä säästeliäästi. Voimmeko esimerkiksi muotoilla kehotteen niin, että tarvitsemme vähemmän tokeneita?

  Käytettävien tokenien määrää voi muuttaa käyttämällä `max_output_tokens` parametria. Jos haluat esimerkiksi käyttää 100 tokenia, toimisit näin:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Lämpötilan kokeileminen**. Emme ole vielä maininneet lämpötilaa, mutta se vaikuttaa merkittävästi ohjelmamme toimintaan. Mitä suurempi lämpötila-arvo on, sitä satunnaisempi tulos on. Vastaavasti mitä pienempi lämpötila-arvo on, sitä ennakoitavampi tulos on. Mieti, haluatko tuloksiisi vaihtelua vai et.

  Lämpötilaa voi muuttaa käyttämällä `temperature` parametria. Jos haluat esimerkiksi käyttää lämpötilaa 0,5, toimisit näin:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Huomaa, että mitä lähempänä arvo on lukua 1,0, sitä vaihtelevampi tulos on.

- **Näytteistys riippuu mallista ja päättelyasetuksesta**. Näissä esimerkeissä käytetään `gpt-6-luna` päättely pois käytöstä. Lämpötilaa käsittelevät muistikirjat ja JavaScript-esimerkki `githubmodels-*` käyttävät Chat Completionsia, joten niissä asetetaan `reasoning_effort="none"` ja `max_completion_tokens` sen sijaan. Säilytä tämä asetus lämpötiloja vertaillessasi. Vanhemmat `gpt-5-mini` esimerkit eivät tukeneet näitä näytteistyksen säätimiä, ja aiempi ylläpidetty Llama-vaihtoehto poistuu käytöstä ennen tarkastelun takarajaa. Käytä seuraavaa asetusta mallissa, jossa päättely on käytössä:
  - **Kehotesuunnittelu** – selkeät ohjeet, esimerkit ja jäsennelty tuloste (katso oppitunti [04 – Kehotesuunnittelu](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) hoitavat sen työn, jota näytteistyksen säätimet aiemmin tekivät.
  - **Päättelyn säätimet** – esimerkiksi päättelyn voimakkuuden kaltaiset parametrit/ja vastauspituus tasapainottavat päättelyn syvyyttä, viivettä ja kustannuksia.

  Tutustu [GPT-6-parametrien ohjeisiin](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) ja [Azuren päättelytukeen](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) ennen mallien vaihtamista. Päättelyä tukeva malli ei automaattisesti hyväksy näytteistyksen säätimiä. Pieni tokeniraja sisältää myös päättelytokenit, joten näissä lyhyissä harjoituksissa päättely poistetaan käytöstä, jotta näkyvälle tulosteelle jää tilaa.

## Tehtävä

Tässä tehtävässä voit valita, mitä rakennat.

Tässä muutamia ehdotuksia:

- Muokkaa reseptigeneraattorisovellusta ja paranna sitä. Kokeile eri lämpötila-arvoja ja kehotteita nähdäksesi, mitä saat aikaan.
- Rakenna ”opiskelukaveri”. Sovelluksen pitäisi pystyä vastaamaan jotakin aihetta, esimerkiksi Pythonia, koskeviin kysymyksiin. Voit käyttää esimerkiksi kehotetta ”Mikä on jokin tietty Pythonin aihe?” tai kehotetta, jossa pyydetään näyttämään koodia jostakin aiheesta.
- Historiabotti: herätä historia eloon ohjeistamalla botti esittämään tiettyä historiallista henkilöä ja esitä sille kysymyksiä hänen elämästään ja aikakaudestaan.

## Ratkaisu

### Opiskelukaveri

Alla on aloituskehote. Katso, miten voit käyttää ja muokata sitä mieleiseksesi.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Historiabotti

Tässä muutamia kehotteita, joita voit käyttää:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Tietotesti

Mitä lämpötilakäsite tekee?

1. Se säätelee, kuinka satunnainen tulos on.
1. Se säätelee, kuinka pitkä vastaus on.
1. Se säätelee käytettyjen tokenien määrää.

## 🚀 Haaste

Kun teet tehtävää, kokeile eri lämpötiloja, esimerkiksi arvoja 0, 0,5 ja 1. Muista, että 0 tuottaa vähiten vaihtelua ja 1 eniten. Mikä arvo sopii sovellukseesi parhaiten?

## Hienoa työtä! Jatka oppimistasi

Kun olet suorittanut tämän oppitunnin, tutustu [Generatiivisen tekoälyn oppimiskokoelmaan](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) jatkaaksesi generatiivisen tekoälyn osaamisesi kehittämistä!

Siirry oppitunnille 7, jossa tarkastelemme, miten [rakennetaan keskustelusovelluksia](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->