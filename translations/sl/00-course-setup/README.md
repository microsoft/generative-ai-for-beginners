# Začetek tečaja

Z veseljem pričakujemo, da začnete tečaj in odkrijete, kaj vas bo navdihnilo za ustvarjanje z generativno umetno inteligenco!

Na tej strani so opisani koraki za nastavitev, tehnične zahteve in mesta, kjer lahko po potrebi poiščete pomoč.

## Koraki za nastavitev

Za začetek tečaja morate opraviti naslednje korake.

### 1. Ustvarite razcep tega repozitorija

[Ustvarite razcep celotnega repozitorija](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) v svojem računu GitHub, da boste lahko spreminjali kodo in reševali izzive. Repozitorij lahko tudi [označite z zvezdico (🌟)](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst), da boste njega in sorodne repozitorije lažje našli.

### 2. Ustvarite codespace

Da bi se izognili težavam z odvisnostmi pri izvajanju kode, priporočamo, da tečaj izvajate v okolju [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

V svojem razcepu: **Code -> Codespaces -> New on main**

![Pogovorno okno z gumbi za ustvarjanje okolja codespace](../../../translated_images/sl/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Dodajte skrivnost za primere OpenAI

1. ⚙️ Ikona zobnika -> Command Pallete-> Codespaces : Manage user secret -> Add a new secret.
2. Poimenujte OPENAI_API_KEY, prilepite svoj ključ, shranite.

Pri [lekciji 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) preskočite ta korak s ključem API. Njeni primeri v Pythonu in .NET uporabljajo prijavo z Microsoft Entra ID in projektom Foundry. Upoštevajte navodila za nastavitev odvisnosti in okolja v sami lekciji, vključno s Python 3.11+ ali .NET 8 SDK oziroma novejšo različico.

### 3.  Kaj sledi?

| Želim …          | Pojdite na …                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Začeti lekcijo 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Delati brez povezave        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Nastaviti ponudnika LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Spoznati druge udeležence | [Pridružite se nam na Discordu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Odpravljanje težav


| Težava                                   | Rešitev                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Gradnja vsebnika traja več kot 10 minut            | **Codespaces ➜ “Rebuild Container”**                            |
| `python: command not found`               | Terminal se ni povezal; kliknite **+** ➜ *bash*                    |
| `401 Unauthorized` od OpenAI            | Napačen / potekel `OPENAI_API_KEY`                                |
| VS Code prikazuje “Dev container mounting…”   | Osvežite zavihek brskalnika—Codespaces včasih izgubi povezavo   |
| Jedro zvezka manjka                   | Meni zvezka ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Sistemi, ki temeljijo na Unixu:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Uredite datoteko `.env`**: Odprite datoteko `.env` v urejevalniku besedila (npr. VS Code, Notepad++ ali katerem koli drugem urejevalniku). V datoteko dodajte naslednje vrstice in nadomestne oznake zamenjajte z dejansko končno točko in ključem Microsoft Foundry Models (navodila za pridobitev so na voljo v [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)):

   > **Opomba:** Za gostovane modele uporabite [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Lekcija 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) namesto ključev API za modele uporablja Microsoft Entra ID; upoštevajte navodila za nastavitev v sami lekciji.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Shranite datoteko**: Shranite spremembe in zaprite urejevalnik besedila.

5. **Namestite `python-dotenv`**: Če tega še niste storili, morate namestiti paket `python-dotenv`, da v aplikacijo Python naložite okoljske spremenljivke iz datoteke `.env`. Namestite ga lahko z `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Naložite okoljske spremenljivke v skript Python**: V skriptu Python uporabite paket `python-dotenv` za nalaganje okoljskih spremenljivk iz datoteke `.env`:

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

To je vse! Uspešno ste ustvarili datoteko `.env`, dodali svoje poverilnice Microsoft Foundry Models in jih naložili v aplikacijo Python.

## Lokalni zagon v računalniku

Za lokalno izvajanje primerov v Pythonu [namestite Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) in preverite zahteve za svojo lekcijo. Lekcija 17 zahteva Python 3.11+ in lastne odvisnosti; njena različica za .NET zahteva .NET 8 SDK ali novejšo različico.

Za uporabo repozitorija ga morate najprej klonirati:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Ko ste vse prenesli, lahko začnete!

## Izbirni koraki

### Namestitev Miniconde

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) je preprost namestitveni program za namestitev [Conde](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythona in nekaj paketov.
Conda je upravitelj paketov, ki omogoča preprosto nastavitev različnih Pythonovih [**virtualnih okolij**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) in paketov ter preklapljanje med njimi. Prav tako je uporabna za nameščanje paketov, ki niso na voljo prek `pip`.

Pri nastavitvi si lahko pomagate z [navodili za namestitev Miniconde](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst).

Ko je Miniconda nameščena, morate klonirati [repozitorij](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (če tega še niste storili)

Nato morate ustvariti virtualno okolje. Če želite to storiti s Condo, ustvarite novo datoteko okolja (_environment.yml_). Če uporabljate Codespaces, jo ustvarite v imeniku `.devcontainer`, torej `.devcontainer/environment.yml`.

V datoteko okolja vnesite spodnji izsek:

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

Če pri uporabi conda naletite na napake, lahko knjižnice Microsoft AI Libraries ročno namestite z naslednjim ukazom v terminalu.

```
conda install -c microsoft azure-ai-ml
```

Datoteka okolja določa odvisnosti, ki jih potrebujemo. `<environment-name>` se nanaša na ime, ki ga želite uporabiti za svoje okolje Conda, `<python-version>` pa je različica Pythona, ki jo želite uporabljati. Za lekcijo 17 izberite `3.11` ali novejšo različico in namestite zahteve iz same lekcije, namesto da bi se zanašali samo na to splošno okolje.

Nato lahko ustvarite svoje okolje Conda tako, da v ukazni vrstici/terminalu zaženete spodnje ukaze

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Če naletite na težave, si oglejte [vodnik za okolja Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst).

### Uporaba Visual Studio Code z razširitvijo za podporo Pythonu

Za ta tečaj priporočamo uporabo urejevalnika [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) z nameščeno [razširitvijo za podporo Pythonu](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst). To je zgolj priporočilo in ne obvezna zahteva

> **Opomba**: Ko repozitorij tečaja odprete v VS Code, lahko projekt nastavite v vsebniku. To omogoča [posebni imenik `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) v repozitoriju tečaja. Več o tem pozneje.

> **Opomba**: Ko klonirate in odprete imenik v VS Code, vam bo ta samodejno predlagal namestitev razširitve za podporo Pythonu.

> **Opomba**: Če vam VS Code predlaga, da repozitorij znova odprete v vsebniku, predlog zavrnite, da boste lahko uporabljali lokalno nameščeno različico Pythona.

### Uporaba Jupyterja v brskalniku

Pri projektu lahko delate tudi z [okoljem Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) neposredno v brskalniku. Tako klasični Jupyter kot [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) zagotavljata prijetno razvojno okolje s funkcijami, kot so samodejno dokončevanje, označevanje sintakse kode itd.

Če želite Jupyter zagnati lokalno, odprite terminal/ukazno vrstico, se pomaknite v imenik tečaja in izvedite:

```bash
jupyter notebook
```

ali

```bash
jupyterhub
```

S tem boste zagnali primerek Jupyterja, URL za dostop do njega pa bo prikazan v oknu ukazne vrstice.

Ko odprete URL, bi morali videti pregled tečaja in se lahko pomakniti do katere koli datoteke `*.ipynb`. Na primer, `08-building-search-applications/python/oai-solution.ipynb`.

### Izvajanje v vsebniku

Namesto da vse nastavite v računalniku ali okolju Codespace, lahko uporabite [vsebnik](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Posebna mapa `.devcontainer` v repozitoriju tečaja omogoča, da VS Code nastavi projekt v vsebniku. Zunaj okolja Codespaces je za to potrebna namestitev Dockerja in, odkrito povedano, kar nekaj dela, zato to priporočamo le tistim z izkušnjami pri delu z vsebniki.

Eden najboljših načinov za varovanje ključev API pri uporabi GitHub Codespaces je uporaba skrivnosti Codespace Secrets. Za več informacij si oglejte vodnik za [upravljanje skrivnosti Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst).


## Lekcije in tehnične zahteve

Tečaj vsebuje lekcije »Učenje«, ki pojasnjujejo koncepte generativne umetne inteligence, in lekcije »Ustvarjanje« s praktičnimi primeri kode, kjer je mogoče, v **Pythonu** in **TypeScriptu**.

Pri lekcijah s programiranjem uporabljamo Azure OpenAI v Microsoft Foundry. Potrebovali boste naročnino na Azure in ključ API. Dostop je odprt – prijava ni potrebna – zato lahko [ustvarite vir Microsoft Foundry in uvedete model](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst), da pridobite končno točko in ključ.

Vsaka lekcija s programiranjem vsebuje tudi datoteko `README.md`, v kateri si lahko ogledate kodo in rezultate, ne da bi kar koli zagnali.

## Prva uporaba storitve Azure OpenAI

Če prvič uporabljate storitev Azure OpenAI, sledite tem navodilom za [ustvarjanje in uvedbo vira storitve Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Prva uporaba OpenAI API

Če prvič uporabljate OpenAI API, sledite navodilom za [ustvarjanje in uporabo vmesnika.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Spoznajte druge udeležence

Na našem uradnem [strežniku Discord skupnosti AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) smo ustvarili kanale za spoznavanje drugih udeležencev. To je odlična priložnost za povezovanje s podobno mislečimi podjetniki, ustvarjalci, študenti in vsemi, ki želijo nadgraditi svoje znanje generativne umetne inteligence.

[![Pridružite se kanalu Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Na tem strežniku Discord bo tudi projektna ekipa, ki bo pomagala udeležencem.

## Prispevajte

Ta tečaj je odprtokodna pobuda. Če opazite možnosti za izboljšave ali težave, ustvarite [zahtevo za združitev](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ali prijavite [težavo na GitHubu](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Projektna ekipa bo spremljala vse prispevke. Prispevanje k odprti kodi je odličen način za gradnjo kariere na področju generativne umetne inteligence.

Za večino prispevkov se morate strinjati z licenčno pogodbo za sodelavce (CLA), s katero izjavite, da imate pravico in nam dejansko podeljujete pravice za uporabo svojega prispevka. Za podrobnosti obiščite [spletno stran licenčne pogodbe za sodelavce CLA](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Pomembno: pri prevajanju besedila v tem repozitoriju ne uporabljajte strojnega prevajanja. Prevode bo preverila skupnost, zato se za prevajanje prijavite le v jezike, ki jih dobro obvladate.

Ko oddate zahtevo za združitev, bo CLA-bot samodejno ugotovil, ali morate predložiti CLA, in zahtevo ustrezno označil (npr. z oznako ali komentarjem). Preprosto sledite navodilom bota. To boste morali storiti le enkrat za vse repozitorije, ki uporabljajo našo CLA.

Ta projekt je sprejel [Microsoftov kodeks ravnanja za odprto kodo](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Za več informacij preberite pogosta vprašanja o kodeksu ravnanja ali se z dodatnimi vprašanji oziroma pripombami obrnite na [e-poštni naslov opencode](mailto:opencode@microsoft.com).

## Začnimo

Zdaj, ko ste opravili potrebne korake za ta tečaj, začnimo z [uvodom v generativno umetno inteligenco in velike jezikovne modele](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->