# Početak rada s ovim tečajem

Jako nam je drago što započinjete ovaj tečaj i jedva čekamo vidjeti što ćete nadahnuti izgraditi uz generativnu umjetnu inteligenciju!

Kako bismo vam osigurali uspjeh, na ovoj su stranici opisani koraci za postavljanje, tehnički preduvjeti i mjesta na kojima možete dobiti pomoć ako vam zatreba.

## Koraci za postavljanje

Da biste započeli ovaj tečaj, morate izvršiti sljedeće korake.

### 1. Izradite fork ovog repozitorija

[Izradite fork cijelog ovog repozitorija](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) na vlastitom GitHub računu kako biste mogli mijenjati bilo koji kôd i riješiti izazove. Možete i [označiti zvjezdicom (🌟) ovaj repozitorij](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) kako biste ga i povezane repozitorije lakše pronašli.

### 2. Stvorite codespace

Da biste izbjegli probleme s ovisnostima pri pokretanju koda, preporučujemo da ovaj tečaj pohađate u okruženju [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

U svom forku: **Code -> Codespaces -> New on main**

![Dijaloški okvir s gumbima za stvaranje codespacea](../../../translated_images/hr/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Dodajte tajnu za primjere za OpenAI

1. ⚙️ Ikona zupčanika -> Paleta naredbi-> Codespaces : Upravljanje korisničkom tajnom -> Dodaj novu tajnu.
2. Unesite naziv OPENAI_API_KEY, zalijepite ključ i spremite.

Za [lekciju 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) preskočite ovaj korak s API ključem. U njezinim primjerima za Python i .NET koristi se prijava putem Microsoft Entra ID-a s projektom Foundry. Slijedite upute za ovisnosti i postavljanje okruženja navedene u samoj lekciji, uključujući Python 3.11+ ili .NET 8 SDK ili noviju verziju.

### 3.  Što slijedi?

| Želim…             | Idi na…                                                                 |
|---------------------|-------------------------------------------------------------------------|
| Započeti lekciju 1  | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Raditi izvanmrežno | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Postaviti LLM davatelja usluga | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Upoznati druge polaznike | [Pridružite se našem Discordu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Otklanjanje poteškoća


| Simptom                                   | Rješenje                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Izrada spremnika traje dulje od 10 min    | **Codespaces ➜ „Rebuild Container”**                            |
| `python: command not found`               | Terminal se nije povezao; kliknite **+** ➜ *bash*                    |
| `401 Unauthorized` iz OpenAI                | Pogrešan / istekao `OPENAI_API_KEY`                                |
| VS Code prikazuje „Dev container mounting…” | Osvježite karticu preglednika — Codespaces ponekad izgubi vezu   |
| Nedostaje jezgra bilježnice                 | Izbornik bilježnice ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Sustavi temeljeni na Unixu:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Uredite datoteku `.env`**: Otvorite datoteku `.env` u uređivaču teksta (npr. VS Code, Notepad++ ili nekom drugom uređivaču). U datoteku dodajte sljedeće retke i zamijenite rezervirana mjesta stvarnom krajnjom točkom i ključem za Microsoft Foundry Models (upute za njihovo pronalaženje potražite u odjeljku [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)):

   > **Napomena:** Za hostane modele upotrijebite [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). U [lekciji 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) koristi se Microsoft Entra ID umjesto API ključeva modela; slijedite upute za postavljanje navedene u toj lekciji.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Spremite datoteku**: Spremite promjene i zatvorite uređivač teksta.

5. **Instalirajte `python-dotenv`**: Ako to već niste učinili, trebate instalirati paket `python-dotenv` da biste učitali varijable okruženja iz datoteke `.env` u svoju Python aplikaciju. Možete ga instalirati pomoću `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Učitajte varijable okruženja u Python skriptu**: U Python skripti upotrijebite paket `python-dotenv` za učitavanje varijabli okruženja iz datoteke `.env`:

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

To je to! Uspješno ste stvorili datoteku `.env`, dodali vjerodajnice za Microsoft Foundry Models i učitali ih u svoju Python aplikaciju.

## Kako lokalno pokrenuti tečaj na računalu

Da biste primjere za Python pokretali lokalno, [instalirajte Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) i provjerite preduvjete za svoju lekciju. Za lekciju 17 potreban je Python 3.11+ i vlastite ovisnosti; za alternativnu verziju u .NET-u potreban je .NET 8 SDK ili novija verzija.

Zatim, da biste upotrebljavali ovaj repozitorij, morate ga klonirati:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Kad sve preuzmete, možete početi!

## Izborni koraci

### Instalacija Miniconde

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) je lagani instalacijski program za instaliranje sustava [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythona i nekoliko paketa.
Conda je upravitelj paketa koji olakšava postavljanje i prebacivanje između različitih [**virtualnih okruženja**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) za Python te paketa. Korisna je i za instaliranje paketa koji nisu dostupni putem `pip`.

Za njezino postavljanje slijedite [vodič za instalaciju Miniconde](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst).

Nakon instalacije Miniconde klonirajte [repozitorij](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ako to već niste učinili).

Zatim morate stvoriti virtualno okruženje. Da biste to učinili pomoću Conde, stvorite novu datoteku okruženja (_environment.yml_). Ako pratite upute u Codespacesu, stvorite je u direktoriju `.devcontainer`, odnosno `.devcontainer/environment.yml`.

Ispunite datoteku okruženja isječkom u nastavku:

```yml
name: <environment-name>
channels:
  - defaults
  - microsoft
dependencies:
  - python=<python-version>
  - openai
  - python-dotenv
  - pip
  - pip:
      - azure-ai-ml
```

Ako se pri upotrebi Conde pojave pogreške, biblioteke Microsoft AI možete ručno instalirati pomoću sljedeće naredbe u terminalu.

```
conda install -c microsoft azure-ai-ml
```

Datoteka okruženja navodi ovisnosti koje su nam potrebne. `<environment-name>` označava naziv koji želite dodijeliti Conda okruženju, a `<python-version>` verziju Pythona koju želite upotrebljavati. Za lekciju 17 odaberite `3.11` ili noviju verziju i instalirajte ovisnosti navedene u toj lekciji umjesto da se oslanjate samo na ovo općenito okruženje.

Nakon toga možete stvoriti Conda okruženje pokretanjem naredbi u nastavku u naredbenom retku/terminalu.

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Ako naiđete na probleme, pogledajte [vodič za Conda okruženja](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst).

### Upotreba Visual Studio Codea s proširenjem za podršku za Python

Za ovaj tečaj preporučujemo uređivač [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) s instaliranim [proširenjem za podršku za Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst). To je, međutim, samo preporuka, a ne strogi preduvjet.

> **Napomena**: Ako otvorite repozitorij tečaja u VS Codeu, projekt možete postaviti unutar spremnika. To je moguće zahvaljujući [posebnom direktoriju `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) koji se nalazi u repozitoriju tečaja. Više o tome poslije.

> **Napomena**: Kad klonirate i otvorite direktorij u VS Codeu, automatski će vam se predložiti instalacija proširenja za podršku za Python.

> **Napomena**: Ako vam VS Code predloži ponovno otvaranje repozitorija u spremniku, odbijte zahtjev kako biste upotrebljavali lokalno instaliranu verziju Pythona.

### Upotreba Jupytera u pregledniku

Na projektu možete raditi i pomoću [okruženja Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) izravno u pregledniku. I klasični Jupyter i [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) pružaju vrlo ugodno razvojno okruženje sa značajkama kao što su automatsko dovršavanje, isticanje koda itd.

Da biste lokalno pokrenuli Jupyter, otvorite terminal/naredbeni redak, prijeđite u direktorij tečaja i pokrenite:

```bash
jupyter notebook
```

ili

```bash
jupyterhub
```

Time će se pokrenuti instanca Jupytera, a URL za pristup prikazat će se u prozoru naredbenog retka.

Nakon što otvorite URL, trebali biste vidjeti pregled tečaja i moći prijeći na bilo koju datoteku `*.ipynb`. Na primjer, `08-building-search-applications/python/oai-solution.ipynb`.

### Pokretanje u spremniku

Umjesto da sve postavljate na računalu ili u okruženju Codespace, možete upotrijebiti [spremnik](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Posebna mapa `.devcontainer` u repozitoriju tečaja omogućuje VS Codeu da postavi projekt unutar spremnika. Izvan okruženja Codespaces to zahtijeva instalaciju Dockera i, iskreno, podrazumijeva nešto više posla, pa ovu mogućnost preporučujemo samo onima s iskustvom u radu sa spremnicima.

Jedan od najboljih načina za zaštitu API ključeva pri upotrebi usluge GitHub Codespaces jest korištenje tajni u Codespacesu. Više o tome saznajte u [vodiču za upravljanje tajnama u Codespacesu](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst).


## Lekcije i tehnički preduvjeti

Tečaj sadrži lekcije „Učenje” u kojima se objašnjavaju koncepti generativne umjetne inteligencije i lekcije „Izrada” s praktičnim primjerima koda u **Pythonu** i **TypeScriptu**, gdje je to moguće.

Za lekcije s kodiranjem upotrebljavamo Azure OpenAI u Microsoft Foundryju. Trebat će vam pretplata na Azure i API ključ. Pristup je otvoren — prijava nije potrebna — pa možete [stvoriti resurs Microsoft Foundry i implementirati model](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) kako biste dobili krajnju točku i ključ.

Svaka lekcija s kodiranjem sadrži i datoteku `README.md` u kojoj možete pregledati kôd i rezultate bez pokretanja.

## Prva upotreba usluge Azure OpenAI

Ako prvi put upotrebljavate uslugu Azure OpenAI, slijedite ovaj vodič za [stvaranje i implementaciju resursa usluge Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Prva upotreba API-ja OpenAI

Ako prvi put upotrebljavate API OpenAI, slijedite vodič za [stvaranje i upotrebu sučelja.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Upoznajte druge polaznike

Na našem službenom [Discord poslužitelju zajednice AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) stvorili smo kanale na kojima možete upoznati druge polaznike. To je odličan način za povezivanje s drugim poduzetnicima, graditeljima, studentima i svima koji žele napredovati u području generativne umjetne inteligencije.

[![Pridružite se Discord kanalu](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Tim projekta također će biti na ovom Discord poslužitelju kako bi pomagao polaznicima.

## Doprinesite

Ovaj je tečaj inicijativa otvorenog koda. Ako uočite mogućnosti za poboljšanje ili probleme, pošaljite [zahtjev za povlačenje](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ili prijavite [problem na GitHubu](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Tim projekta pratit će sve doprinose. Doprinošenje projektima otvorenog koda sjajan je način za izgradnju karijere u području generativne umjetne inteligencije.

Za većinu doprinosa potrebno je pristati na Ugovor o licenci za doprinos (CLA), kojim izjavljujete da imate pravo dodijeliti nam prava za upotrebu svojeg doprinosa i da nam ih doista dodjeljujete. Pojedinosti potražite na [web-mjestu CLA-a, Ugovora o licenci za doprinos](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Važno: pri prevođenju teksta u ovom repozitoriju nemojte upotrebljavati strojno prevođenje. Prijevode ćemo provjeravati uz pomoć zajednice, stoga se ponudite za prevođenje samo na jezike koje dobro poznajete.

Kad pošaljete zahtjev za povlačenje, bot za CLA automatski će utvrditi trebate li dostaviti CLA i pravilno označiti zahtjev za povlačenje (npr. oznakom ili komentarom). Jednostavno slijedite upute bota. To ćete morati učiniti samo jednom za sve repozitorije koji upotrebljavaju naš CLA.

Ovaj je projekt prihvatio [Microsoftov kodeks ponašanja za otvoreni kod](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Za više informacija pročitajte često postavljana pitanja o kodeksu ponašanja ili se s dodatnim pitanjima ili komentarima obratite na adresu [Email opencode](mailto:opencode@microsoft.com).

## Započnimo

Sad kad ste dovršili potrebne korake za pohađanje ovog tečaja, započnimo [uvodom u generativnu umjetnu inteligenciju i LLM-ove](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->