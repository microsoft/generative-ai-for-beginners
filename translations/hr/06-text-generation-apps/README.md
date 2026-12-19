# Izrada aplikacija za generiranje teksta

[![Izrada aplikacija za generiranje teksta](../../../translated_images/hr/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Kliknite gornju sliku da biste pogledali videozapis ove lekcije)_

Dosad ste u ovom kurikulumu vidjeli da postoje osnovni pojmovi poput uputa, pa čak i cijela disciplina koja se naziva „inženjerstvo uputa”. Mnogi alati s kojima možete raditi, poput ChatGPT-a, Officea 365, Microsoft Power Platforma i drugih, omogućuju vam da pomoću uputa ostvarite neki cilj.

Da biste takvu mogućnost dodali aplikaciji, morate razumjeti pojmove poput uputa i dovršetaka te odabrati biblioteku kojom ćete se služiti. Upravo ćete to naučiti u ovom poglavlju.

## Uvod

U ovom ćete poglavlju:

- Naučiti o biblioteci openai i njezinim osnovnim konceptima.
- Izraditi aplikaciju za generiranje teksta pomoću biblioteke openai.
- Naučiti kako upotrijebiti pojmove kao što su uputa, temperatura i tokeni za izradu aplikacije za generiranje teksta.

## Ciljevi učenja

Na kraju ove lekcije moći ćete:

- Objasniti što je aplikacija za generiranje teksta.
- Izraditi aplikaciju za generiranje teksta pomoću biblioteke openai.
- Konfigurirati aplikaciju tako da upotrebljava više ili manje tokena te promijeniti temperaturu radi raznolikijeg izlaza.

## Što je aplikacija za generiranje teksta?

Kada izrađujete aplikaciju, ona obično ima neku vrstu sučelja, primjerice:

- Sučelje temeljeno na naredbama. Konzolne aplikacije tipični su primjeri aplikacija u kojima upisujete naredbu, a aplikacija izvršava zadatak. Na primjer, `git` je aplikacija temeljena na naredbama.
- Korisničko sučelje (UI). Neke aplikacije imaju grafička korisnička sučelja (GUI) u kojima klikate gumbe, unosite tekst, odabirete mogućnosti i drugo.

### Konzolne aplikacije i aplikacije s korisničkim sučeljem imaju ograničenja

Usporedite to s aplikacijom temeljenom na naredbama u koju upisujete naredbu:

- **Ograničena je**. Ne možete upisati bilo koju naredbu, već samo one koje aplikacija podržava.
- **Vezana je uz određeni jezik**. Neke aplikacije podržavaju mnogo jezika, ali aplikacija je u pravilu izrađena za određeni jezik, čak i ako se može dodati podrška za druge jezike.

### Prednosti aplikacija za generiranje teksta

Po čemu se, dakle, razlikuje aplikacija za generiranje teksta?

U aplikaciji za generiranje teksta imate više fleksibilnosti: niste ograničeni skupom naredbi ni određenim jezikom unosa. Umjesto toga, za interakciju s aplikacijom možete upotrebljavati prirodni jezik. Dodatna je prednost to što već radite s izvorom podataka treniranim na golemom korpusu informacija, dok je tradicionalna aplikacija možda ograničena na ono što se nalazi u bazi podataka.

### Što mogu izraditi pomoću aplikacije za generiranje teksta?

Možete izraditi mnogo toga. Na primjer:

- **Razgovornog bota**. Razgovorni bot koji odgovara na pitanja o temama poput vaše tvrtke i njezinih proizvoda mogao bi biti dobar izbor.
- **Pomoćnika**. Veliki jezični modeli izvrsni su u zadacima poput sažimanja teksta, izvlačenja uvida iz teksta, pisanja životopisa i drugog.
- **Pomoćnika za pisanje koda**. Ovisno o jezičnom modelu koji upotrebljavate, možete izraditi pomoćnika koji vam pomaže pisati kod. Na primjer, za pomoć pri pisanju koda možete upotrijebiti proizvod poput GitHub Copilota ili ChatGPT-a.

## Kako mogu započeti?

Trebate pronaći način integracije s velikim jezičnim modelom, što obično uključuje jedan od dvaju pristupa:

- Upotrijebite API. Svoju uputu šaljete u web-zahtjevu i zauzvrat dobivate generirani tekst.
- Upotrijebite biblioteku. Biblioteke obuhvaćaju API pozive i olakšavaju njihovu upotrebu.

Za Microsoft Foundry prije implementacije slijedite [upute za postavljanje pružatelja usluge i životnog ciklusa](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
. [Samostalni primjer recepta u Pythonu](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
podržava dopušteni ključ resursa ili [provjeru autentičnosti putem Microsoft Entra ID-a bez ključa](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Ta se promjena načina provjere autentičnosti odnosi samo na ovu skriptu; bilježnice i
primjeri u TypeScriptu zadržavaju dokumentiranu konfiguraciju temeljenu na ključu.

## Biblioteke/SDK-ovi

Postoji nekoliko poznatih biblioteka za rad s velikim jezičnim modelima, kao što je:

- **openai**, ova biblioteka olakšava povezivanje s modelom i slanje uputa.

Postoje i biblioteke koje rade na višoj razini, kao što su:

- **Langchain**. Langchain je poznat i podržava Python.
- **Semantic Kernel**. Semantic Kernel Microsoftova je biblioteka koja podržava jezike C#, Python i Java.

## Prva aplikacija pomoću biblioteke openai

Pogledajmo kako možemo izraditi svoju prvu aplikaciju, koje su nam biblioteke potrebne, koliko je posla potrebno i slično.

### Instalacija biblioteke openai

Postoje mnoge biblioteke za interakciju s uslugama OpenAI ili Azure OpenAI. Moguće je upotrebljavati i brojne programske jezike kao što su C#, Python, JavaScript, Java i drugi. Odlučili smo se za Python biblioteku `openai` pa ćemo upotrijebiti `pip` da bismo je instalirali.

```bash
pip install openai
```

### Stvaranje resursa

Trebate izvršiti sljedeće korake:

- Stvorite račun na platformi Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Pribavite pristup usluzi Azure OpenAI. Posjetite [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) i zatražite pristup.

  > [!NOTE]
  > U trenutku pisanja ovog teksta potrebno je podnijeti zahtjev za pristup usluzi Azure OpenAI.

- Instalirajte Python <https://www.python.org/>
- Stvorite resurs Azure OpenAI Service. U ovom vodiču saznajte kako [stvoriti resurs](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Pronalaženje API ključa i krajnje točke

Sada svojoj biblioteci `openai` morate navesti koji API ključ treba upotrijebiti. Da biste pronašli API ključ, otvorite odjeljak „Keys and Endpoint” svojeg resursa Azure OpenAI i kopirajte vrijednost „Key 1”.

![Okno resursa Keys and Endpoint na portalu Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Sada kada ste kopirali te podatke, navedimo bibliotekama da ih upotrebljavaju.

> [!NOTE]
> Dobro je odvojiti API ključ od koda. To možete učiniti pomoću varijabli okruženja.
>
> - Postavite varijablu okruženja `OPENAI_API_KEY` na svoj API ključ.
>   `export OPENAI_API_KEY='sk-...'`

### Postavljanje konfiguracije za Azure

Ako upotrebljavate Azure OpenAI (koji je sada dio usluge Microsoft Foundry), evo kako postaviti konfiguraciju. Upotrebljavamo standardni klijent `OpenAI` usmjeren na krajnju točku Azure OpenAI `/openai/v1/` , koji radi s API-jem Responses i ne zahtijeva `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Iznad postavljamo sljedeće:

- `api_key`, ovo je vaš API ključ koji se nalazi na portalu Azure ili Microsoft Foundry.
- `base_url`, ovo je krajnja točka vašeg resursa Foundry s dodanim `/openai/v1/` . Stabilna krajnja točka v1 radi s uslugama OpenAI i Azure OpenAI bez upravljanja stavkom `api_version` .

> [!NOTE] > `os.environ` čita varijable okruženja. Možete ga upotrijebiti za čitanje varijabli okruženja kao što su `AZURE_OPENAI_API_KEY` i `AZURE_OPENAI_ENDPOINT`. Postavite te varijable okruženja u terminalu ili pomoću biblioteke kao što je `dotenv`.

## Generiranje teksta

Tekst se generira putem API-ja Responses, pomoću metode `responses.create` . Evo primjera:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

U gornjem kodu stvaramo odgovor te prosljeđujemo model koji želimo upotrijebiti i uputu. Zatim ispisujemo generirani tekst pomoću `response.output_text`.

### Razgovori s više izmjena

API Responses prikladan je za generiranje teksta u jednoj izmjeni i za razgovorne botove s više izmjena: za izgradnju razgovora navodite popis poruka u `input` :

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Više o toj funkcionalnosti u jednom od sljedećih poglavlja.

## Vježba – vaša prva aplikacija za generiranje teksta

Sada kada smo naučili kako instalirati i konfigurirati openai, vrijeme je da izradite svoju prvu aplikaciju za generiranje teksta. Slijedite ove korake:

1. Stvorite virtualno okruženje i instalirajte openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Ako upotrebljavate Windows, upišite `venv\Scripts\activate` umjesto `source venv/bin/activate`.

   > [!NOTE]
   > Pronađite ključ za Azure OpenAI tako da posjetite [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) i potražite `Open AI` te odaberete `Open AI resource` a zatim odaberete `Keys and Endpoint` i kopirate vrijednost `Key 1` .

1. Stvorite datoteku _app.py_ i u nju unesite sljedeći kod:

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
   > Ako upotrebljavate izravno OpenAI (ne Azure), upotrijebite `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (bez `base_url`) i proslijedite naziv modela kao što je `gpt-6-luna` umjesto naziva implementacije. Pogledajte [pregled životnog ciklusa za pojedinog pružatelja usluge](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure i izravni OpenAI imaju različite rasporede.

   Trebali biste vidjeti izlaz sličan sljedećem:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Različite vrste uputa za različite zadatke

Sada ste vidjeli kako generirati tekst pomoću upute. Imate čak i pokrenut program koji možete prilagoditi i mijenjati kako biste generirali različite vrste teksta.

Upute se mogu upotrebljavati za razne zadatke. Na primjer:

- **Generiranje određene vrste teksta**. Možete, primjerice, generirati pjesmu, pitanja za kviz i slično.
- **Traženje informacija**. Upute možete upotrijebiti za traženje informacija, kao u sljedećem primjeru: „Što znači CORS u web-razvoju?”.
- **Generiranje koda**. Upute možete upotrijebiti za generiranje koda, na primjer za izradu regularnog izraza za provjeru adresa e-pošte ili čak cijelog programa, poput web-aplikacije.

## Praktičniji primjer: generator recepata

Zamislite da kod kuće imate sastojke i želite nešto skuhati. Za to vam je potreban recept. Recepte možete pronaći pomoću tražilice ili velikog jezičnog modela.

Možete napisati ovakvu uputu:

> „Prikaži mi 5 recepata za jelo sa sljedećim sastojcima: piletina, krumpir i mrkva. Za svaki recept navedi sve upotrijebljene sastojke.”

Na temelju gornje upute mogli biste dobiti odgovor sličan ovome:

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

Ovaj je rezultat odličan, sada znam što kuhati. U ovom trenutku korisna bi bila sljedeća poboljšanja:

- Izbacivanje sastojaka koje ne volim ili na koje sam alergičan.
- Izrada popisa za kupnju ako kod kuće nemam sve sastojke.

Za navedene slučajeve dodajmo još jednu uputu:

> „Ukloni recepte s češnjakom jer sam alergičan na njega i zamijeni ga nečim drugim. Također izradi popis za kupnju za recepte, uzimajući u obzir da kod kuće već imam piletinu, krumpir i mrkvu.”

Sada imate novi rezultat:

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

To je vaših pet recepata bez spominjanja češnjaka, a imate i popis za kupnju koji uzima u obzir ono što već imate kod kuće.

## Vježba – izrada generatora recepata

Sada kada smo prošli scenarij, napišimo kod koji mu odgovara. Slijedite ove korake:

1. Kao polazište upotrijebite postojeću datoteku _app.py_ .
1. Pronađite varijablu `prompt` i promijenite njezin kod u sljedeći:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Ako sada pokrenete kod, trebali biste vidjeti izlaz sličan ovome:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > NAPOMENA: vaš veliki jezični model nije deterministički, pa pri svakom pokretanju programa možete dobiti drukčije rezultate.

   Odlično, pogledajmo kako možemo poboljšati rješenje. Želimo osigurati da kod bude fleksibilan kako bismo mogli prilagođavati i mijenjati sastojke i broj recepata.

1. Promijenimo kod na sljedeći način:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Probno pokretanje koda moglo bi izgledati ovako:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Poboljšanje dodavanjem filtra i popisa za kupnju

Sada imamo funkcionalnu aplikaciju koja može izrađivati recepte. Fleksibilna je jer se oslanja na korisnički unos broja recepata i sastojaka.

Da bismo je dodatno poboljšali, želimo dodati sljedeće:

- **Filtriranje sastojaka**. Želimo omogućiti uklanjanje sastojaka koje ne volimo ili na koje smo alergični. Da bismo to postigli, možemo urediti postojeću uputu i na njezin kraj dodati uvjet filtriranja:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Iznad dodajemo `{filter}` na kraj upute te od korisnika prihvaćamo vrijednost filtra.

  Primjer unosa pri pokretanju programa sada može izgledati ovako:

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

  Kao što vidite, svi recepti koji sadržavaju mlijeko uklonjeni su. Međutim, ako ne podnosite laktozu, možda želite ukloniti i recepte sa sirom, pa je važno biti precizan.

- **Izrada popisa za kupnju**. Želimo izraditi popis za kupnju uzimajući u obzir ono što već imamo kod kuće.

  Za ovu funkcionalnost možemo pokušati sve riješiti jednom uputom ili zadatak podijeliti u dvije upute. Pokušajmo s drugim pristupom. Predlažemo dodavanje još jedne upute, no da bi to funkcioniralo, moramo dodati rezultat prve upute kao kontekst drugoj.

  Pronađite dio koda koji ispisuje rezultat prve upute i ispod njega dodajte sljedeći kod:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Obratite pozornost na sljedeće:

  1. Izrađujemo novi prompt tako da rezultatu iz prvog prompta dodamo novi prompt:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Šaljemo novi zahtjev, uzimajući u obzir i broj tokena koji smo zatražili u prvom promptu, pa ovaj put kažemo `max_output_tokens` iznosi 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Isprobajmo ovaj kod i pogledajmo kakav ćemo izlaz dobiti:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Poboljšajte svoje postavke

Dosad imamo kod koji funkcionira, no možemo napraviti nekoliko prilagodbi kako bismo ga dodatno poboljšali. Trebali bismo:

- **Odvojiti tajne od koda**, poput API ključa. Tajne ne pripadaju kodu i treba ih pohraniti na sigurno mjesto. Kako bismo odvojili tajne od koda, možemo upotrijebiti varijable okruženja i biblioteke poput `python-dotenv` za njihovo učitavanje iz datoteke. Ovako bi to izgledalo u kodu:

  1. Izradite `.env` datoteku sa sljedećim sadržajem:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Napomena: za Azure OpenAI u Microsoft Foundryju umjesto toga trebate postaviti sljedeće varijable okruženja:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     U kodu biste varijable okruženja učitali ovako:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Napomena o duljini tokena**. Trebali bismo razmotriti koliko nam je tokena potrebno za generiranje željenog teksta. Tokeni koštaju, stoga bismo, kad god je to moguće, trebali nastojati štedjeti na njihovu broju. Možemo li, primjerice, drukčije formulirati prompt kako bismo upotrijebili manje tokena?

  Broj upotrijebljenih tokena možete promijeniti pomoću parametra `max_output_tokens` . Primjerice, ako želite upotrijebiti 100 tokena, učinili biste sljedeće:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Eksperimentiranje s temperaturom**. Dosad nismo spomenuli temperaturu, no ona je važan čimbenik koji utječe na rad našeg programa. Što je vrijednost temperature viša, izlaz će biti nasumičniji. Suprotno tome, što je vrijednost temperature niža, izlaz će biti predvidljiviji. Razmislite želite li da vaš izlaz bude raznolik.

  Temperaturu možete promijeniti pomoću parametra `temperature` . Primjerice, ako želite postaviti temperaturu na 0,5, učinili biste sljedeće:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Napomena: što je vrijednost bliža 1,0, izlaz će biti raznolikiji.

- **Uzorkovanje ovisi o modelu i postavci zaključivanja**. U ovim se primjerima upotrebljava `gpt-6-luna` uz isključeno zaključivanje. Bilježnice za temperaturu i primjer u JavaScriptu upotrebljavaju Chat Completions, pa postavljaju `githubmodels-*` i `reasoning_effort="none"` umjesto toga. Zadržite tu postavku pri usporedbi temperatura. Stariji `max_completion_tokens` primjeri nisu podržavali ove kontrole uzorkovanja, a prethodno odabrani Llama model koji se posluživao u oblaku povlači se prije našeg krajnjeg roka za pregled. Za model koji radi s uključenim zaključivanjem upotrijebite: `gpt-5-mini` Inženjerstvo promptova
  - **- jasne upute, primjeri i strukturirani izlaz** - parametri poput uloženog napora u zaključivanje (Pogledajte lekciju [04 – Inženjerstvo promptova](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) obavljaju posao koji su prije obavljale postavke uzorkovanja.
  - **Kontrole zaključivanja** - parametri poput uloženog napora u zaključivanje/i sažetosti predstavljaju kompromis između dubine zaključivanja, latencije i troška.

  Pogledajte [smjernice za parametre GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) i [podršku za zaključivanje u Azureu](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) prije prelaska na drugi model. Model koji podržava zaključivanje ne prihvaća automatski kontrole uzorkovanja. Ograničenje broja tokena uključuje i tokene za zaključivanje, pa je u ovim kratkim vježbama zaključivanje isključeno kako bi ostalo mjesta za vidljiv izlaz.

## Zadatak

Za ovaj zadatak možete odabrati što ćete izraditi.

Evo nekoliko prijedloga:

- Dodatno prilagodite aplikaciju za generiranje recepata. Eksperimentirajte s vrijednostima temperature i promptovima da biste vidjeli što možete postići.
- Izradite „pomoćnika za učenje”. Ta bi aplikacija trebala moći odgovarati na pitanja o nekoj temi, primjerice Pythonu. Mogli biste joj zadati promptove poput „Što je određena tema u Pythonu?” ili prompt kojim se traži da prikaže kod za određenu temu.
- Bot za povijest: oživite povijest tako da botu zadate ulogu neke povijesne osobe, a zatim ga pitate o njezinu životu i vremenu u kojem je živjela.

## Rješenje

### Pomoćnik za učenje

U nastavku je početni prompt. Pogledajte kako ga možete upotrijebiti i prilagoditi svojim željama.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Bot za povijest

Evo nekoliko promptova koje biste mogli upotrijebiti:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Provjera znanja

Čemu služi koncept temperature?

1. Određuje koliko će izlaz biti nasumičan.
1. Određuje opseg odgovora.
1. Određuje koliko se tokena upotrebljava.

## 🚀 Izazov

Dok radite na zadatku, isprobajte različite vrijednosti temperature: 0, 0,5 i 1. Imajte na umu da je izlaz najmanje raznolik pri vrijednosti 0, a najraznolikiji pri vrijednosti 1. Koja vrijednost najbolje odgovara vašoj aplikaciji?

## Odlično obavljeno! Nastavite učiti

Nakon što završite ovu lekciju, pogledajte našu [zbirku sadržaja za učenje o generativnoj umjetnoj inteligenciji](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste nastavili produbljivati svoje znanje o generativnoj umjetnoj inteligenciji!

Prijeđite na lekciju 7, u kojoj ćemo pogledati kako [izraditi aplikacije za razgovor](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->