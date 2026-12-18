# Početak rada s ovim tečajem

Jako nam je drago što započinjete ovaj tečaj i jedva čekamo vidjeti što ćete biti nadahnuti izraditi uz generativnu umjetnu inteligenciju!

Kako biste bili uspješni, na ovoj su stranici navedeni koraci za postavljanje, tehnički preduvjeti i informacije o tome gdje zatražiti pomoć ako vam zatreba.

## Koraci za postavljanje

Da biste započeli ovaj tečaj, morat ćete dovršiti sljedeće korake.

### 1. Forkajte ovaj repozitorij

[Forkajte cijeli ovaj repozitorij](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) na vlastiti GitHub račun kako biste mogli mijenjati kôd i dovršavati izazove. Možete i [označiti zvjezdicom (🌟) ovaj repozitorij](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) kako biste ga i povezane repozitorije lakše pronašli.

### 2. Izradite codespace

Kako biste izbjegli probleme s ovisnostima pri pokretanju kôda, preporučujemo da ovaj tečaj pohađate u okruženju [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

U svojoj forkanoj kopiji: **Code -> Codespaces -> New on main**

![Dijaloški okvir s gumbima za izradu codespacea](../../../translated_images/hr/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Dodajte tajnu za primjere s OpenAI-jem

1. ⚙️ Ikona zupčanika -> Command Pallete-> Codespaces : Manage user secret -> Dodaj novu tajnu.
2. Naziv OPENAI_API_KEY, zalijepite svoj ključ i spremite.

Za [Lekciju 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), preskočite ovaj korak s API ključem. Njezini primjeri u Pythonu i .NET-u koriste prijavu putem Microsoft Entra ID-a uz projekt Foundry. Slijedite upute za postavljanje ovisnosti i okruženja koje su navedene u samoj lekciji, uključujući Python 3.12 ili noviji (preporučuje se 3.14.11) ili .NET 8 SDK ili noviji.

### 3. Što slijedi?

| Želim…          | Ići na…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Započeti lekciju 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Raditi izvan mreže        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Postaviti LLM pružatelja | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Upoznati druge polaznike | [Pridružite se našem Discordu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Otklanjanje poteškoća


| Simptom                                   | Rješenje                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Izrada spremnika zaglavila je > 10 min            | **Codespaces ➜ „Rebuild Container””**                            |
| `python: command not found`               | Terminal se nije povezao; kliknite **+** ➜ *bash*                    |
| `401 Unauthorized` iz OpenAI-ja            | Pogrešan / istekao `OPENAI_API_KEY`                                |
| VS Code prikazuje „Dev container mounting…”   | Osvježite karticu preglednika — Codespaces ponekad izgubi vezu   |
| Nedostaje jezgra bilježnice                   | Izbornik Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Sustavi temeljeni na Unixu:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Uredite `.env` datoteku**: Otvorite `.env` datoteku u uređivaču teksta (npr. VS Code, Notepad++ ili bilo kojem drugom uređivaču). Dodajte sljedeće retke u datoteku i zamijenite rezervirana mjesta stvarnom krajnjom točkom i ključem za Microsoft Foundry Models (pogledajte [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) kako ih nabaviti):

   > **Napomena:** Koristite [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) za modele koji se hostiraju. [Lekcija 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) koristi Microsoft Entra ID umjesto API ključeva modela; slijedite upute za postavljanje unutar te lekcije.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Spremite datoteku**: Spremite promjene i zatvorite uređivač teksta.

5. **Instalirajte `python-dotenv`**: Ako to još niste učinili, morat ćete instalirati paket `python-dotenv` za učitavanje varijabli okruženja iz datoteke `.env` u svoju Python aplikaciju. Možete ga instalirati pomoću `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Učitajte varijable okruženja u Python skriptu**: U Python skripti upotrijebite paket `python-dotenv` za učitavanje varijabli okruženja iz datoteke `.env` :

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

To je to! Uspješno ste izradili datoteku `.env` , dodali vjerodajnice za Microsoft Foundry Models i učitali ih u svoju Python aplikaciju.

## Kako lokalno pokrenuti na računalu

Da biste lokalno pokrenuli primjere u Pythonu, [instalirajte Python 3.14.11](https://www.python.org/downloads/release/python-31411/) i slijedite [upute za lokalno postavljanje](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 minimalna je potrebna verzija za tečaj. Lekcija 17 ima vlastite ovisnosti; njezina alternativa za .NET zahtijeva .NET 8 SDK ili noviji.

Zatim, da biste koristili repozitorij, trebate ga klonirati:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Kad sve preuzmete, možete početi!

## Izborni koraci

### Instaliranje Miniconde

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) je lagani instalacijski program za instaliranje [Conde](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythona i nekoliko paketa.
Conda je upravitelj paketa koji olakšava postavljanje i prebacivanje između različitih Pythonovih [**virtualnih okruženja**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) i paketa. Korisna je i za instaliranje paketa koji nisu dostupni putem `pip`.

Možete slijediti [upute za instalaciju MiniConde](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) kako biste je postavili.

Nakon instalacije Miniconde trebate klonirati [repozitorij](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ako to već niste učinili)

Upotrijebite priloženu `.devcontainer/environment.yml` datoteku. Ona odabire najnoviju dostupnu verziju Pythona
3.14 u Condinu `defaults` kanalu:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Izdanja Conda mogu kasniti za izdanjima na Python.org. Da biste koristili točno izdanje Python 3.14.11,
slijedite upute za izvornu instalaciju Pythona u [uputama za lokalno postavljanje](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Za lekciju koja ima vlastitu datoteku sa zahtjevima izradite zasebno okruženje i
instalirajte te zahtjeve umjesto da miješate SDK-ove.

Kad to učinite, možete izraditi svoje Conda okruženje tako da pokrenete sljedeće naredbe u naredbenom retku/terminala

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Ako naiđete na probleme, pogledajte [vodič za Conda okruženja](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Korištenje Visual Studio Codea s proširenjem za podršku za Python

Preporučujemo da za ovaj tečaj koristite uređivač [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) s instaliranim [proširenjem za podršku za Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) . Međutim, to je samo preporuka, a ne strogi preduvjet

> **Napomena**: Kada otvorite repozitorij tečaja u VS Codeu, možete postaviti projekt unutar spremnika. To je moguće zahvaljujući [posebnom `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) direktoriju u repozitoriju tečaja. O tome više poslije.

> **Napomena**: Nakon što klonirate i otvorite direktorij u VS Codeu, automatski će vam ponuditi instalaciju proširenja za podršku za Python.

> **Napomena**: Ako VS Code predloži da ponovno otvorite repozitorij u spremniku, odbijte kako biste koristili lokalno instaliranu verziju Pythona.

### Korištenje Jupytera u pregledniku

Projekt možete raditi i pomoću okruženja [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) izravno u pregledniku. I klasični Jupyter i [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) pružaju vrlo ugodno razvojno okruženje sa značajkama kao što su automatsko dovršavanje, isticanje kôda i drugo.

Da biste lokalno pokrenuli Jupyter, otvorite terminal/naredbenog retka, prijeđite u direktorij tečaja i pokrenite:

```bash
jupyter notebook
```

ili

```bash
jupyterhub
```

Time će se pokrenuti instanca Jupytera, a URL za pristup prikazat će se u prozoru naredbenog retka.

Nakon što otvorite URL, trebali biste vidjeti pregled tečaja i moći prijeći na bilo koju `*.ipynb` datoteku. Na primjer, `08-building-search-applications/python/oai-solution.ipynb`.

### Pokretanje u spremniku

Umjesto postavljanja svega na računalu ili u okruženju Codespace možete koristiti [spremnik](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Posebna `.devcontainer` mapa u repozitoriju tečaja omogućuje VS Codeu da postavi projekt unutar spremnika. Izvan okruženja Codespaces to zahtijeva instalaciju Dockera, a iskreno govoreći, uključuje i nešto posla, pa to preporučujemo samo onima koji imaju iskustva s radom u spremnicima.

Jedan od najboljih načina da zaštitite API ključeve pri korištenju GitHub Codespacesa jest upotreba tajni za Codespaces. Slijedite [vodič za upravljanje tajnama u Codespacesu](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) kako biste saznali više.


## Lekcije i tehnički preduvjeti

Tečaj obuhvaća lekcije „Learn”, koje objašnjavaju koncepte generativne umjetne inteligencije, i lekcije „Build” s praktičnim primjerima kôda u jezicima **Python** i **TypeScript** gdje je to moguće.

Za lekcije s programiranjem koristimo Azure OpenAI u Microsoft Foundryju. Trebat će vam pretplata na Azure i API ključ. Pristup je otvoren — nije potrebna prijava — pa možete [izraditi resurs Microsoft Foundry i implementirati model](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) kako biste dobili krajnju točku i ključ.

Svaka lekcija s programiranjem sadrži i `README.md` datoteku u kojoj možete pregledati kôd i rezultate bez ičega pokretanja.

## Prvo korištenje usluge Azure OpenAI

Ako prvi put radite s uslugom Azure OpenAI, slijedite ovaj vodič o tome kako [izraditi i implementirati resurs Azure OpenAI Service.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Prvo korištenje OpenAI API-ja

Ako prvi put radite s OpenAI API-jem, slijedite vodič o tome kako [izraditi sučelje i koristiti ga.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Upoznajte druge polaznike

Izradili smo kanale na našem službenom [Discord poslužitelju AI zajednice](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) za upoznavanje drugih polaznika. To je sjajan način za povezivanje s poduzetnicima, autorima, studentima i svima koji žele unaprijediti svoje vještine u području generativne umjetne inteligencije.

[![Pridružite se kanalu na Discordu](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Tim projekta također će biti na ovom Discord poslužitelju kako bi pomagao polaznicima.

## Doprinesite

Ovaj je tečaj inicijativa otvorenog koda. Ako primijetite što bi se moglo poboljšati ili naiđete na probleme, pošaljite [zahtjev za povlačenje](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ili prijavite [problem na GitHubu](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Tim projekta pratit će sve doprinose. Doprinošenje projektima otvorenog koda izvrstan je način za izgradnju karijere u području generativne umjetne inteligencije.

Za većinu doprinosa potrebno je da prihvatite Licencni ugovor za doprinositelje (CLA) kojim izjavljujete da imate pravo dodijeliti nam prava na korištenje svojeg doprinosa i da nam ih doista dodjeljujete. Pojedinosti potražite na [web-stranici CLA-a, Licencnog ugovora za doprinositelje](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Važno: pri prevođenju teksta u ovom repozitoriju nemojte koristiti strojno prevođenje. Prijevode ćemo provjeravati uz pomoć zajednice, stoga se prijavite za prevođenje samo na jezike kojima se dobro služite.

Kada pošaljete zahtjev za povlačenje, CLA-bot automatski će utvrditi trebate li prihvatiti CLA i prema tome označiti zahtjev za povlačenje (npr. oznakom ili komentarom). Jednostavno slijedite upute koje vam bot prikaže. To trebate učiniti samo jednom za sve repozitorije koji koriste naš CLA.

Ovaj je projekt prihvatio [Microsoftov kodeks ponašanja za otvoreni kod](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Više informacija potražite u čestim pitanjima o kodeksu ponašanja ili se obratite na adresu [E-pošta za opencode](mailto:opencode@microsoft.com) ako imate dodatnih pitanja ili komentara.

## Započnimo

Sada kada ste dovršili potrebne korake za pohađanje ovog tečaja, započnimo s [uvodom u generativnu umjetnu inteligenciju i LLM-ove](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->