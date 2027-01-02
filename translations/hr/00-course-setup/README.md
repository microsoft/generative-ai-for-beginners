# Početak rada s ovim tečajem

Jako nam je drago što ćete započeti ovaj tečaj i vidjeti što će vas nadahnuti da izradite pomoću generativne umjetne inteligencije!

Kako biste osigurali svoj uspjeh, na ovoj su stranici navedeni koraci za postavljanje, tehnički zahtjevi i mjesta na kojima možete zatražiti pomoć ako vam zatreba.

## Koraci za postavljanje

Da biste započeli ovaj tečaj, morat ćete dovršiti sljedeće korake.

Najprije odaberite gdje će se vaš **model** izvoditi. Izvođenje Pythona na vašem prijenosnom računalu ne znači
automatski da se lekcija može izvoditi izvan mreže: uzorci u oblaku i dalje šalju zahtjeve
konfiguriranom pružatelju usluge. Prije odabira modela ili plaćanja implementacije provjerite [vodič za pružatelje usluga i životni ciklus](./03-providers.md?WT.mc_id=academic-105485-koreyst)
.

| Vaš cilj | Početna točka |
| --- | --- |
| Koristiti modele u oblaku Microsoft Foundry | Slijedite upute za [postavljanje pružatelja usluge u oblaku](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Za svaki model potrebni su implementacija, dopuštena metoda provjere autentičnosti i provjera životnog ciklusa. |
| Koristiti resurs Foundryja s onemogućenim API ključevima | Upotrijebite [Pythonov uzorak iz lekcije 06 bez ključa](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) ili vlastite upute za postavljanje iz lekcije 17. Ostale uzorke koji se temelje na ključevima potrebno je prilagoditi; sama prijava putem CLI-ja ne mijenja njihovu provjeru autentičnosti. |
| Pregledati preuzeti model na vlastitom uređaju | Slijedite [dijagnostiku teksta za Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). To je neobavezna preliminarna provjera, a ne zamjena za laboratorijske vježbe u oblaku odobrena za šest mjeseci. Pokrenite je izvorno, izvan Codespacesa. |

### 1. Izradite račvanje ovog repozitorija

[Razgranajte cijeli ovaj repozitorij](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) na vlastiti GitHub račun kako biste mogli mijenjati bilo koji kod i dovršavati izazove. Možete i [označiti zvjezdicom (🌟) ovaj repozitorij](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) kako biste ga lakše pronašli, kao i povezane repozitorije.

### 2. Izradite codespace

Kako biste izbjegli probleme s ovisnostima pri pokretanju koda, preporučujemo da ovaj tečaj pohađate u okruženju [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

U svom račvanju: **Code –> Codespaces –> New on main**

![Dijaloški okvir s gumbima za izradu codespacea](../../../translated_images/hr/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Dodajte tajnu za primjere OpenAI-ja

1. ⚙️ Ikona zupčanika –> Paleta naredbi –> Codespaces: Manage user secret –> Dodaj novu tajnu.
2. Naziv OPENAI_API_KEY, zalijepite svoj ključ i kliknite Save.

Za [lekciju 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), preskočite ovaj korak s API ključem. U njezinim uzorcima za Python i .NET upotrebljava se prijava putem Microsoft Entra ID-ja uz projekt Foundry. Slijedite vlastite upute lekcije za ovisnosti i postavljanje okruženja, uključujući Python 3.12+ (preporučuje se 3.14.11) ili .NET 8 SDK ili noviji.

### 3. Što slijedi?

| Želim…          | Idi na…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Započeti 1. lekciju      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Raditi izvan mreže        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Postaviti pružatelja LLM-a | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Upoznati druge polaznike | [Pridružite se našem Discordu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Rješavanje problema


| Simptom                                   | Rješenje                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Izrada spremnika je zastala > 10 min            | **Codespaces ➜ „Rebuild Container””**                            |
| `python: command not found`               | Terminal se nije povezao; kliknite **+** ➜ *bash*                    |
| `401 Unauthorized` iz OpenAI-ja            | Pogrešan / istekao `OPENAI_API_KEY`                                |
| VS Code prikazuje „Dev container mounting…”   | Osvježite karticu preglednika — Codespaces ponekad izgubi vezu   |
| Nedostaje jezgra bilježnice                   | Izbornik bilježnice ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Sustavi temeljeni na Unixu:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Uredite `.env` datoteku**: Otvorite `.env` datoteku u uređivaču teksta (npr. VS Codeu, Notepad++-u ili bilo kojem drugom uređivaču). Dodajte sljedeće retke u datoteku i zamijenite rezervirana mjesta stvarnom krajnjom točkom i ključem za Microsoft Foundry Models (pogledajte [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) kako ih nabaviti):

   > **Napomena:** Upotrijebite [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) za hostane modele. [Lekcija 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) upotrebljava Microsoft Entra ID umjesto API ključeva modela; slijedite upute za postavljanje u samoj lekciji.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Spremite datoteku**: Spremite promjene i zatvorite uređivač teksta.

5. **Instalirajte `python-dotenv`**: Ako to već niste učinili, morat ćete instalirati paket `python-dotenv` za učitavanje varijabli okruženja iz datoteke `.env` u svoju Pythonovu aplikaciju. Možete ga instalirati pomoću `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Učitajte varijable okruženja u Pythonovu skriptu**: U Pythonovoj skripti upotrijebite paket `python-dotenv` za učitavanje varijabli okruženja iz datoteke `.env` :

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

To je to! Uspješno ste izradili datoteku `.env` , dodali svoje vjerodajnice za Microsoft Foundry Models i učitali ih u Pythonovu aplikaciju.

## Kako lokalno pokrenuti na računalu

Da biste primjere za Python pokretali lokalno, [instalirajte Python 3.14.11](https://www.python.org/downloads/release/python-31411/) i slijedite [vodič za lokalno postavljanje](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 minimalna je verzija za ovaj tečaj. Lekcija 17 ima vlastite ovisnosti; njezina alternativa za .NET zahtijeva .NET 8 SDK ili noviji.

Zatim, da biste upotrebljavali repozitorij, morate ga klonirati:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Kad sve preuzmete, možete početi!

## Neobavezni koraci

### Instalacija Miniconde

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) lagani je instalacijski program za instalaciju [Conde](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythona i nekoliko paketa.
Conda je upravitelj paketa koji olakšava postavljanje i prebacivanje između različitih Pythonovih [**virtualnih okruženja**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) i paketa. Korisna je i za instalaciju paketa koji nisu dostupni putem `pip`.

Možete slijediti [vodič za instalaciju Miniconde](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) kako biste je postavili.

Nakon instalacije Miniconde klonirajte [repozitorij](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ako to već niste učinili)

Upotrijebite priloženu `.devcontainer/environment.yml` datoteku. Ona odabire najnoviju verziju Pythona
3.14 dostupnu u Condinu `defaults` kanalu:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Izdanja Conde mogu kasniti za izdanjima na Python.orgu. Da biste upotrijebili točno izdanje Python 3.14.11,
slijedite upute za izvornu instalaciju Pythona u [vodiču za lokalno postavljanje](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Za lekciju s vlastitom datotekom zahtjeva izradite zasebno okruženje i
instalirajte te zahtjeve umjesto da miješate skupove SDK-ova.

Nakon toga možete izraditi svoje Condino okruženje pokretanjem naredbi u nastavku u naredbenom retku/terminala

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Ako naiđete na probleme, pogledajte [vodič za Condina okruženja](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Korištenje Visual Studio Codea s proširenjem za podršku za Python

Preporučujemo uređivač [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) s instaliranim [proširenjem za podršku za Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) za ovaj tečaj. To je ipak samo preporuka, a ne obavezan zahtjev

> **Napomena**: Otvaranjem repozitorija tečaja u VS Codeu možete postaviti projekt unutar spremnika. To je moguće zahvaljujući [posebnom `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) direktoriju u repozitoriju tečaja. O tome više poslije.

> **Napomena**: Kad klonirate i otvorite direktorij u VS Codeu, program će automatski predložiti instalaciju proširenja za podršku za Python.

> **Napomena**: Ako VS Code predloži da ponovno otvorite repozitorij u spremniku, odbijte zahtjev kako biste upotrebljavali lokalno instaliranu verziju Pythona.

### Korištenje Jupytera u pregledniku

Na projektu možete raditi i koristeći [okruženje Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) izravno u pregledniku. I klasični Jupyter i [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) pružaju vrlo ugodno razvojno okruženje sa značajkama kao što su automatsko dovršavanje, isticanje sintakse i drugo.

Da biste lokalno pokrenuli Jupyter, otvorite terminal/naredbenog retka, prijeđite u direktorij tečaja i pokrenite:

```bash
jupyter notebook
```

ili

```bash
jupyterhub
```

Time će se pokrenuti instanca Jupytera, a URL za pristup prikazat će se u prozoru naredbenog retka.

Nakon što otvorite URL, trebali biste vidjeti pregled tečaja i moći pristupiti bilo kojoj `*.ipynb` datoteci. Na primjer, `08-building-search-applications/python/oai-solution.ipynb`.

### Pokretanje u spremniku

Umjesto da sve postavljate na računalu ili u Codespaceu, možete upotrijebiti [spremnik](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Posebna mapa `.devcontainer` u repozitoriju tečaja omogućuje VS Codeu da postavi projekt unutar spremnika. Izvan Codespacesa za to ćete morati instalirati Docker, a iskreno govoreći, postupak zahtijeva nešto truda, pa to preporučujemo samo onima koji imaju iskustva sa spremnicima.

Jedan od najboljih načina za zaštitu API ključeva pri korištenju GitHub Codespacesa jest upotreba tajni za Codespaces. Dodatne informacije potražite u [vodiču za upravljanje tajnama u Codespacesu](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) .


## Lekcije i tehnički zahtjevi

Tečaj obuhvaća lekcije „Učenje”, koje objašnjavaju koncepte generativne umjetne inteligencije, i lekcije „Izrada”, s praktičnim primjerima koda u jezicima **Python** i **TypeScript** kad god je to moguće.

U mnogim se lekcijama s kodiranjem upotrebljava Azure OpenAI u Microsoft Foundryju. Potrebni su vam Azureova
pretplata, implementacija prihvatljivog modela i metoda provjere autentičnosti koju podržava
taj uzorak. Dostupnost modela, regija, kvota i životni ciklus razlikuju se. Slijedite upute za
[postavljanje pružatelja usluge](./03-providers.md?WT.mc_id=academic-105485-koreyst) umjesto da
pretpostavite kako svaki resurs dopušta API ključeve ili da se svaki model iz kataloga može implementirati.

Svaka lekcija s kodiranjem sadrži i `README.md` datoteku u kojoj možete pregledavati kod i rezultate bez pokretanja bilo čega.

## Prva upotreba usluge Azure OpenAI

Ako prvi put radite s uslugom Azure OpenAI, slijedite ovaj vodič za [stvaranje i implementaciju resursa usluge Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Prva upotreba API-ja OpenAI

Ako prvi put radite s API-jem OpenAI, slijedite vodič za [stvaranje sučelja i njegovu upotrebu.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Upoznajte druge polaznike

Izradili smo kanale na našem službenom [Discord poslužitelju zajednice AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) za upoznavanje drugih polaznika. To je sjajan način povezivanja s drugim poduzetnicima, stvarateljima, studentima i svima koji žele unaprijediti svoje znanje generativne umjetne inteligencije.

[![Pridružite se kanalu na Discordu](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Tim projekta također će biti na ovom Discord poslužitelju kako bi pomagao polaznicima.

## Doprinesite

Ovaj je tečaj inicijativa otvorenog koda. Ako uočite što bi se moglo poboljšati ili neki problem, izradite [zahtjev za povlačenje](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ili prijavite [problem na GitHubu](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Tim projekta pratit će sve doprinose. Doprinošenje projektima otvorenog koda sjajan je način za izgradnju karijere u području generativne umjetne inteligencije.

Za većinu doprinosa potrebno je da prihvatite Ugovor o licenciranju doprinosa (CLA) kojim izjavljujete da imate pravo dodijeliti nam, i da nam doista dodjeljujete, prava na korištenje svojeg doprinosa. Pojedinosti potražite na [mrežnom mjestu CLA-e, Ugovora o licenciranju doprinosa](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Važno: pri prevođenju teksta u ovom repozitoriju nemojte upotrebljavati strojno prevođenje. Prijevode ćemo provjeravati uz pomoć zajednice, stoga se prijavite za prevođenje samo na jezike kojima se dobro služite.

Kad pošaljete zahtjev za povlačenje, bot za CLA automatski će utvrditi trebate li dostaviti CLA i na odgovarajući način označiti zahtjev za povlačenje (npr. oznakom ili komentarom). Jednostavno slijedite upute bota. To ćete trebati učiniti samo jednom za sve repozitorije koji upotrebljavaju naš CLA.

Ovaj je projekt prihvatio [Microsoftov kodeks ponašanja za otvoreni kod](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Više informacija potražite u često postavljanim pitanjima o kodeksu ponašanja ili se obratite adresi [E-pošta za opencode](mailto:opencode@microsoft.com) ako imate dodatnih pitanja ili komentara.

## Započnimo

Sada kada ste dovršili potrebne korake za završetak ovog tečaja, započnimo s [uvodom u generativnu umjetnu inteligenciju i velike jezične modele](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->