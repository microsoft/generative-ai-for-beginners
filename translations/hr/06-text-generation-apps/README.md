# Izrada aplikacija za generiranje teksta

[![Izrada aplikacija za generiranje teksta](../../../translated_images/hr/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Kliknite gornju sliku da biste pogledali videozapis ove lekcije)_

U dosadašnjem ste dijelu ovog kurikuluma vidjeli da postoje temeljni koncepti kao što su promptovi, pa čak i cijela disciplina koja se zove „inženjerstvo promptova”. Mnogi alati s kojima možete komunicirati, kao što su ChatGPT, Office 365, Microsoft Power Platform i drugi, omogućuju vam da pomoću promptova nešto postignete.

Da biste takvo iskustvo dodali u aplikaciju, trebate razumjeti koncepte kao što su promptovi i dovršeci te odabrati biblioteku s kojom ćete raditi. Upravo ćete to naučiti u ovom poglavlju.

## Uvod

U ovom ćete poglavlju:

- Upoznati biblioteku openai i njezine temeljne koncepte.
- Izraditi aplikaciju za generiranje teksta pomoću biblioteke openai.
- Razumjeti kako upotrijebiti koncepte kao što su prompt, temperatura i tokeni za izradu aplikacije za generiranje teksta.

## Ciljevi učenja

Na kraju ove lekcije moći ćete:

- Objasniti što je aplikacija za generiranje teksta.
- Izraditi aplikaciju za generiranje teksta pomoću biblioteke openai.
- Konfigurirati aplikaciju tako da upotrebljava više ili manje tokena te promijeniti temperaturu radi raznolikijih rezultata.

## Što je aplikacija za generiranje teksta?

Aplikacija koju izradite obično ima neko sučelje poput sljedećih:

- Temeljeno na naredbama. Konzolne su aplikacije tipičan primjer aplikacija u kojima upišete naredbu, a ona izvrši zadatak. Primjerice, `git` je aplikacija temeljena na naredbama.
- Korisničko sučelje (UI). Neke aplikacije imaju grafičko korisničko sučelje (GUI) u kojem klikate gumbe, unosite tekst, odabirete mogućnosti i drugo.

### Konzolne aplikacije i aplikacije s korisničkim sučeljem imaju ograničenja

Usporedite to s aplikacijom temeljenom na naredbama, u kojoj upisujete naredbu:

- **Ograničena je**. Ne možete upisati bilo koju naredbu, već samo one koje aplikacija podržava.
- **Ovisi o jeziku**. Neke aplikacije podržavaju mnoge jezike, no aplikacija je prema zadanim postavkama izrađena za određeni jezik, čak i ako možete dodati podršku za druge jezike.

### Prednosti aplikacija za generiranje teksta

Po čemu se onda aplikacija za generiranje teksta razlikuje?

Aplikacija za generiranje teksta pruža vam veću fleksibilnost jer niste ograničeni skupom naredbi ili određenim jezikom unosa. Umjesto toga, s aplikacijom možete komunicirati prirodnim jezikom. Još jedna prednost jest to što već komunicirate s izvorom podataka koji je treniran na golemom korpusu informacija, dok tradicionalna aplikacija može biti ograničena sadržajem baze podataka.

### Što mogu izraditi pomoću aplikacije za generiranje teksta?

Možete izraditi mnogo toga. Primjerice:

- **Čavrljalicu**. Čavrljalica koja odgovara na pitanja o temama kao što su vaša tvrtka i njezini proizvodi može biti dobar odabir.
- **Pomoćnika**. Veliki jezični modeli izvrsni su za zadatke kao što su sažimanje teksta, izdvajanje uvida iz teksta i sastavljanje tekstova poput životopisa.
- **Pomoćnika za kodiranje**. Ovisno o jezičnom modelu koji upotrebljavate, možete izraditi pomoćnika za kodiranje koji će vam pomoći pisati kod. Primjerice, možete upotrebljavati proizvode kao što su GitHub Copilot i ChatGPT kako biste si pomogli u pisanju koda.

## Kako mogu početi?

Trebate pronaći način za integraciju s velikim jezičnim modelom, što obično uključuje sljedeća dva pristupa:

- Upotreba API-ja. Ovdje sastavljate web-zahtjeve sa svojim promptom i dobivate generirani tekst.
- Upotreba biblioteke. Biblioteke obuhvaćaju API pozive i olakšavaju njihovu upotrebu.

## Biblioteke/SDK-ovi

Postoji nekoliko poznatih biblioteka za rad s velikim jezičnim modelima, kao što su:

- **openai**, ova biblioteka olakšava povezivanje s vašim modelom i slanje promptova.

Tu su i biblioteke koje djeluju na višoj razini, kao što su:

- **Langchain**. Langchain je poznat i podržava Python.
- **Semantic Kernel**. Semantic Kernel je Microsoftova biblioteka koja podržava jezike C#, Python i Java.

## Prva aplikacija pomoću biblioteke openai

Pogledajmo kako možemo izraditi prvu aplikaciju, koje su nam biblioteke potrebne, koliko je toga potrebno i slično.

### Instalacija biblioteke openai

Postoje brojne biblioteke za interakciju s OpenAI-jem ili Azure OpenAI-jem. Dostupni su i brojni programski jezici kao što su C#, Python, JavaScript, Java i drugi. Odlučili smo upotrijebiti biblioteku Python `openai`, pa ćemo je instalirati pomoću `pip`.

```bash
pip install openai
```

### Stvaranje resursa

Trebate izvršiti sljedeće korake:

- Stvorite račun na servisu Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Dobijte pristup servisu Azure OpenAI. Idite na [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) i zatražite pristup.

  > [!NOTE]
  > U trenutku pisanja ovog teksta trebate zatražiti pristup servisu Azure OpenAI.

- Instalirajte Python <https://www.python.org/>
- Stvorite resurs Azure OpenAI Service. U ovom vodiču saznajte kako [stvoriti resurs](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Pronalaženje API ključa i krajnje točke

U ovom trenutku trebate navesti biblioteci `openai` koji API ključ treba upotrijebiti. Da biste pronašli API ključ, otvorite odjeljak „Ključevi i krajnja točka” resursa Azure OpenAI i kopirajte vrijednost „Ključ 1”.

![Okno resursa Ključevi i krajnja točka na portalu Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Sad kad ste kopirali te podatke, uputimo biblioteke da ih upotrijebe.

> [!NOTE]
> Preporučuje se da API ključ držite odvojeno od koda. To možete učiniti pomoću varijabli okruženja.
>
> - Postavite varijablu okruženja `OPENAI_API_KEY` na vrijednost API ključa.
>   `export OPENAI_API_KEY='sk-...'`

### Postavljanje konfiguracije za Azure

Ako upotrebljavate Azure OpenAI (sada dio platforme Microsoft Foundry), konfiguraciju postavite ovako. Upotrebljavamo standardni klijent `OpenAI` usmjeren na krajnju točku Azure OpenAI `/openai/v1/`, koja radi s API-jem Responses i ne zahtijeva `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Iznad postavljamo sljedeće:

- `api_key`, ovo je vaš API ključ koji možete pronaći na portalu Azure ili Microsoft Foundry.
- `base_url`, ovo je krajnja točka vašeg resursa Foundry kojoj je dodan `/openai/v1/`. Stabilna krajnja točka v1 radi s uslugama OpenAI i Azure OpenAI bez upravljanja pomoću `api_version`.

> [!NOTE] > `os.environ` čita varijable okruženja. Možete ga upotrijebiti za čitanje varijabli okruženja kao što su `AZURE_OPENAI_API_KEY` i `AZURE_OPENAI_ENDPOINT`. Postavite te varijable okruženja u terminalu ili pomoću biblioteke kao što je `dotenv`.

## Generiranje teksta

Tekst možete generirati pomoću API-ja Responses putem metode `responses.create`. Evo primjera:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

U gornjem kodu stvaramo odgovor i prosljeđujemo model koji želimo upotrijebiti te prompt. Zatim ispisujemo generirani tekst pomoću `response.output_text`.

### Razgovori s više izmjena

API Responses prikladan je i za generiranje teksta u jednom koraku i za čavrljalice s više izmjena – navedite popis poruka u `input` da biste sastavili razgovor:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Više o ovoj funkcionalnosti saznat ćete u nadolazećem poglavlju.

## Vježba – prva aplikacija za generiranje teksta

Sad kad smo naučili postaviti i konfigurirati biblioteku openai, vrijeme je da izradite prvu aplikaciju za generiranje teksta. Slijedite ove korake:

1. Stvorite virtualno okruženje i instalirajte biblioteku openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Ako upotrebljavate Windows, upišite `venv\Scripts\activate` umjesto `source venv/bin/activate`.

   > [!NOTE]
   > Pronađite ključ za Azure OpenAI tako da otvorite [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst), potražite `Open AI`, odaberete `Open AI resource`, zatim odaberete `Keys and Endpoint` i kopirate vrijednost `Key 1`.

1. Stvorite datoteku _app.py_ i dodajte joj sljedeći kod:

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
   > Ako upotrebljavate obični OpenAI (ne Azure), upotrijebite `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (bez `base_url`) i proslijedite naziv modela kao što je `gpt-5-mini` umjesto naziva implementacije.

   Trebali biste vidjeti izlaz sličan sljedećem:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Različite vrste promptova za različite namjene

Sad ste vidjeli kako generirati tekst pomoću prompta. Imate čak i program koji radi, a možete ga prilagoditi i izmijeniti da biste generirali različite vrste teksta.

Promptove možete upotrebljavati za razne zadatke. Primjerice:

- **Generiranje određene vrste teksta**. Primjerice, možete generirati pjesmu, pitanja za kviz itd.
- **Pronalaženje informacija**. Promptove možete upotrijebiti za pronalaženje informacija, kao u sljedećem primjeru: „Što znači CORS u web-razvoju?”
- **Generiranje koda**. Promptove možete upotrijebiti za generiranje koda, primjerice za izradu regularnog izraza kojim se provjeravaju adrese e-pošte. Možete čak generirati i cijeli program, kao što je web-aplikacija.

## Praktičniji primjer: generator recepata

Zamislite da kod kuće imate namirnice i želite nešto skuhati. Za to vam je potreban recept. Recepte možete pronaći pomoću tražilice ili velikog jezičnog modela.

Možete napisati prompt poput ovog:

> „Pokaži mi 5 recepata za jelo sa sljedećim sastojcima: piletinom, krumpirom i mrkvom. Za svaki recept navedi sve upotrijebljene sastojke.”

Na temelju gornjeg prompta mogli biste dobiti odgovor sličan sljedećem:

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

Ovo je odličan rezultat, znam što skuhati. U ovom bi trenutku korisna poboljšanja mogla biti:

- Uklanjanje sastojaka koje ne volim ili na koje sam alergičan.
- Izrada popisa za kupnju za slučaj da nemam sve sastojke kod kuće.

Za navedene slučajeve dodajmo još jedan prompt:

> „Ukloni recepte s češnjakom jer sam alergičan i zamijeni ga nečim drugim. Sastavi i popis za kupnju za recepte, uzimajući u obzir da već imam piletinu, krumpir i mrkvu.”

Sad imate novi rezultat, odnosno:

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

To je vaših pet recepata, bez spomenutog češnjaka, a imate i popis za kupnju koji uzima u obzir ono što već imate kod kuće.

## Vježba – izradite generator recepata

Sad kad smo prošli kroz jedan scenarij, napišimo kod koji odgovara prikazanom scenariju. Slijedite ove korake:

1. Upotrijebite postojeću datoteku _app.py_ kao početnu točku
1. Pronađite varijablu `prompt` i zamijenite njezin kod sljedećim:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Ako sad pokrenete kod, trebali biste vidjeti izlaz sličan sljedećem:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > NAPOMENA: vaš veliki jezični model nije deterministički, stoga svaki put kad pokrenete program možete dobiti različite rezultate.

   Sjajno, pogledajmo kako možemo poboljšati stvari. Želimo osigurati da kod bude fleksibilan kako bismo mogli prilagođavati i mijenjati sastojke i broj recepata.

1. Promijenimo kod na sljedeći način:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Probno pokrenuti kod mogao bi izgledati ovako:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Poboljšanje dodavanjem filtra i popisa za kupnju

Sad imamo funkcionalnu aplikaciju koja može sastavljati recepte, a fleksibilna je jer se oslanja na korisničke unose, i za broj recepata i za upotrijebljene sastojke.

Da bismo je dodatno poboljšali, želimo dodati sljedeće:

- **Filtriranje sastojaka**. Želimo moći filtrirati sastojke koje ne volimo ili na koje smo alergični. Da bismo to postigli, možemo urediti postojeći prompt i na njegov kraj dodati uvjet za filtriranje, ovako:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Iznad dodajemo `{filter}` na kraj prompta, a od korisnika prikupljamo i vrijednost filtra.

  Primjer unosa pri pokretanju programa sad može izgledati ovako:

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

  Kao što vidite, filtrirani su svi recepti koji sadrže mlijeko. No ako ne podnosite laktozu, možda ćete htjeti filtrirati i recepte sa sirom, pa to trebate jasno navesti.

- **Izrada popisa za kupnju**. Želimo sastaviti popis za kupnju uzimajući u obzir ono što već imamo kod kuće.

  Tu funkcionalnost možemo pokušati riješiti jednim promptom ili je podijeliti na dva prompta. Isprobajmo drugi pristup. Predlažemo dodavanje još jednog prompta, no da bi to funkcioniralo, rezultat prvog prompta moramo dodati kao kontekst drugom promptu.

  Pronađite dio koda koji ispisuje rezultat prvog prompta i ispod njega dodajte sljedeći kod:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Obratite pozornost na sljedeće:

  1. Sastavljamo novi prompt tako da mu dodamo rezultat prvog prompta:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  Šaljemo novi zahtjev, ali uzimamo u obzir i broj tokena koji smo zatražili u prvom promptu, pa ovaj put navodimo da je `max_output_tokens` 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     Kad pokrenemo ovaj kod, dobivamo sljedeći izlaz:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Poboljšajte postavke

Dosad imamo kôd koji radi, ali trebali bismo napraviti nekoliko prilagodbi kako bismo ga dodatno poboljšali. Evo što bismo trebali učiniti:

- **Odvojiti tajne podatke od koda**, primjerice API ključ. Tajne podatke ne treba uključivati u kôd, već ih treba pohraniti na sigurno mjesto. Da bismo tajne podatke odvojili od koda, možemo upotrijebiti varijable okruženja i biblioteke poput `python-dotenv` za njihovo učitavanje iz datoteke. Evo kako bi to izgledalo u kodu:

  1. Izradite datoteku `.env` sa sljedećim sadržajem:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Napomena: za Azure OpenAI u Microsoft Foundryju umjesto toga morate postaviti sljedeće varijable okruženja:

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

- **Nešto o duljini tokena**. Trebali bismo razmotriti koliko tokena trebamo za generiranje željenog teksta. Tokeni koštaju, stoga bismo trebali nastojati štedljivo upotrebljavati tokene kad god je to moguće. Primjerice, možemo li preoblikovati upit tako da upotrijebimo manje tokena?

  Broj upotrijebljenih tokena možete promijeniti parametrom `max_output_tokens`. Primjerice, ako želite upotrijebiti 100 tokena, postupite ovako:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Eksperimentiranje s temperaturom**. Dosad nismo spomenuli temperaturu, no ona je važan čimbenik koji utječe na rad našeg programa. Što je vrijednost temperature viša, izlaz će biti nasumičniji. S druge strane, što je vrijednost temperature niža, izlaz će biti predvidljiviji. Razmislite želite li da se izlaz razlikuje ili ne.

  Temperaturu možete promijeniti parametrom `temperature`. Primjerice, ako želite postaviti temperaturu na 0.5, postupite ovako:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Napomena: što je vrijednost bliža 1.0, izlaz će biti raznolikiji.

- **Modeli za zaključivanje ne upotrebljavaju `temperature`**. Ovo je važna promjena u 2026. Trenutačni modeli u Microsoft Foundryju za koje nije najavljeno ukidanje **modeli su za zaključivanje** (obitelj GPT-5 i modeli serije o) - i **ne podržavaju `temperature` ni `top_p`** (ni `max_tokens`; upotrijebite `max_output_tokens`). Ako pošaljete `temperature` u `gpt-5-mini`, dobit ćete pogrešku „parametar nije podržan”. Stoga za isprobavanje gornjeg primjera s temperaturom odaberite model koji još podržava kontrole uzorkovanja - primjerice otvoreni model **Llama**, kao što je `Llama-3.3-70B-Instruct` iz [kataloga modela Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), pozvan putem krajnje točke Foundry Models / Azure AI Inference (na isti način kao u primjerima `githubmodels-*`). Za modele za zaključivanje poput GPT-5 izlaz usmjeravate na drukčiji način:
  - **Inženjering upita** - jasne upute, primjeri i strukturirani izlaz (pogledajte lekciju [04 - Inženjering upita](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) zamjenjuju kontrole uzorkovanja.
  - **Kontrole zaključivanja** - parametri poput razine zaključivanja i opširnosti usklađuju dubinu zaključivanja s kašnjenjem i troškom.

  Ukratko: `temperature`/`top_p` i dalje vrijede za mnoge modele (Llama, Mistral, Phi i obitelj GPT-4.x - iako se GPT-4.x postupno ukida), no smjer razvoja modela za zaključivanje poput GPT-5 jest inženjering upita i kontrole zaključivanja.

## Zadatak

Za ovaj zadatak možete odabrati što ćete izraditi.

Evo nekoliko prijedloga:

- Dodatno poboljšajte aplikaciju za generiranje recepata. Poigrajte se vrijednostima temperature i upitima da biste vidjeli što možete osmisliti.
- Izradite „partnera za učenje”. Ova bi aplikacija trebala moći odgovarati na pitanja o nekoj temi, primjerice Pythonu. Možete upotrijebiti upite poput „Što je određena tema u Pythonu?” ili zatražiti prikaz koda za određenu temu i slično.
- Bot za povijest: oživite povijest tako da uputite bota da glumi određenu povijesnu osobu i postavljate mu pitanja o njezinu životu i vremenu.

## Rješenje

### Partner za učenje

U nastavku je početni upit. Pogledajte kako ga možete upotrijebiti i prilagoditi svojim željama.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Bot za povijest

Evo nekoliko upita koje biste mogli upotrijebiti:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Provjera znanja

Što radi koncept temperature?

1. Određuje koliko je izlaz nasumičan.
1. Određuje koliki će biti odgovor.
1. Određuje koliko se tokena upotrebljava.

## 🚀 Izazov

Dok radite na zadatku, pokušajte mijenjati temperaturu: postavite je na 0, 0.5 i 1. Imajte na umu da je 0 najmanje raznoliko, a 1 najraznolikije. Koja vrijednost najbolje odgovara vašoj aplikaciji?

## Odličan posao! Nastavite učiti

Nakon što dovršite ovu lekciju, pogledajte našu [zbirku sadržaja za učenje generativne umjetne inteligencije](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste nastavili produbljivati svoje znanje o generativnoj umjetnoj inteligenciji!

Prijeđite na lekciju 7, u kojoj ćemo pogledati kako [izraditi aplikacije za čavrljanje](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->