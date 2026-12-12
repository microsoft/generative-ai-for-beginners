# Začnite s tem tečajem

Zelo smo veseli, da boste začeli ta tečaj in videli, kaj vas bo navdihnilo za ustvarjanje z generativno UI!

Da boste uspešni, so na tej strani opisani koraki za nastavitev, tehnične zahteve in možnosti za pomoč, če jo boste potrebovali.

## Koraki za nastavitev

Če želite začeti ta tečaj, morate opraviti naslednje korake.

### 1. Ustvarite razcep tega repozitorija

[Ustvarite razcep celotnega repozitorija](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) v svojem računu GitHub, da boste lahko spreminjali kodo in opravili izzive. Lahko tudi [označite z zvezdico (🌟) ta repozitorij](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) da ga boste lažje našli, prav tako pa tudi povezane repozitorije.

### 2. Ustvarite codespace

Da bi se izognili težavam z odvisnostmi pri izvajanju kode, priporočamo, da ta tečaj izvajate v okolju [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

V svojem razcepu: **Code –> Codespaces –> New on main**

![Pogovorno okno z gumbi za ustvarjanje codespaca](../../../translated_images/sl/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Dodajte skrivnost za primere z OpenAI

1. ⚙️ Ikona zobnika –> Ukazna paleta –> Codespaces: upravljanje uporabniških skrivnosti –> Dodaj novo skrivnost.
2. Ime OPENAI_API_KEY, prilepite svoj ključ in kliknite »Save«.

Za [lekcijo 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), preskočite ta korak z API-ključem. V njenih primerih za Python in .NET se uporablja prijava z Microsoft Entra ID in projekt Foundry. Upoštevajte navodila za nastavitev odvisnosti in okolja v sami lekciji, vključno z zahtevo za Python 3.12 ali novejši (priporočamo 3.14.11) ali SDK za .NET 8 ali novejši.

### 3. Kaj sledi?

| Želim …          | Pojdi na …                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Začeti 1. lekcijo      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Delati brez povezave        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Nastaviti ponudnika LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Spoznati druge udeležence | [Pridružite se našemu strežniku Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Odpravljanje težav


| Simptom                                   | Rešitev                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Gradnja vsebnika se je zataknila > 10 min            | **Codespaces ➜ »Rebuild Container«”**                            |
| `python: command not found`               | Terminal se ni priključil; kliknite **+** ➜ *bash*                    |
| `401 Unauthorized` iz OpenAI            | Napačen / potekel `OPENAI_API_KEY`                                |
| V VS Code je prikazano »Dev container mounting…«   | Osvežite zavihek brskalnika – povezava s Codespaces se včasih prekine   |
| Manjka jedro beležnice                   | Meni beležnice ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Sistemi na osnovi Unixa:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Uredite `.env` datoteko**: Odprite `.env` datoteko v urejevalniku besedila (npr. VS Code, Notepad++ ali katerem koli drugem urejevalniku). V datoteko dodajte naslednje vrstice in nadomestite nadomestne vrednosti z dejanskim končno točko in ključem za Microsoft Foundry Models (oglejte si [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) kako ju pridobiti):

   > **Opomba:** Uporabite [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) za gostovane modele. [Lekcija 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) uporablja Microsoft Entra ID namesto ključev API-ja za modele; upoštevajte navodila za nastavitev v sami lekciji.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Shranite datoteko**: Shranite spremembe in zaprite urejevalnik besedila.

5. **Namestite `python-dotenv`**: Če tega še niste storili, boste morali namestiti paket `python-dotenv` za nalaganje spremenljivk okolja iz datoteke `.env` v svojo aplikacijo Python. Namestite ga lahko z ukazom `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Nalaganje spremenljivk okolja v skriptu Python**: V skriptu Python uporabite paket `python-dotenv` za nalaganje spremenljivk okolja iz datoteke `.env` :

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

To je vse! Uspešno ste ustvarili datoteko `.env` , dodali poverilnice za Microsoft Foundry Models in jih naložili v svojo aplikacijo Python.

## Kako program zagnati lokalno v računalniku

Če želite primere za Python zagnati lokalno, [namestite Python 3.14.11](https://www.python.org/downloads/release/python-31411/) in upoštevajte [navodila za lokalno nastavitev](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Najnižja zahtevana različica Pythona za tečaj je 3.12. Lekcija 17 ima svoje odvisnosti; za njeno alternativo v .NET potrebujete SDK za .NET 8 ali novejši.

Repozitorij morate najprej klonirati:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Ko imate vse preneseno, lahko začnete!

## Izbirni koraki

### Namestitev Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) je lahek namestitveni program za namestitev [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythona in nekaj paketov.
Conda je upravljalnik paketov, ki olajša nastavitev in preklapljanje med različnimi [**navideznimi okolji**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Python ter paketi. Priročen je tudi za nameščanje paketov, ki niso na voljo prek `pip`.

Za nastavitev lahko upoštevate [navodila za namestitev MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) .

Ko namestite Miniconda, morate klonirati [repozitorij](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (če tega še niste storili)

Uporabite priloženo datoteko `.devcontainer/environment.yml` . Izbere najnovejšo različico Pythona
3.14, ki je na voljo v Condinem kanalu `defaults` :

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Izdaje Conda lahko zaostajajo za Python.org. Če želite uporabiti točno različico Python 3.14.11,
upoštevajte možnost za izvorni Python v [navodilih za lokalno nastavitev](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Za lekcijo z lastno datoteko zahtev uporabite ločeno okolje in
namestite te zahteve, namesto da mešate nabore SDK-jev.

Ko to opravite, lahko ustvarite okolje Conda tako, da v ukazni vrstici zaženete spodnje ukaze/terminala

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Če naletite na težave, si oglejte [vodnik za okolja Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Uporaba Visual Studio Code z razširitvijo za podporo Pythonu

Priporočamo uporabo urejevalnika [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) z nameščeno [razširitvijo za podporo Pythonu](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) za ta tečaj. Vendar je to le priporočilo in ne obvezna zahteva

> **Opomba**: Ko odprete repozitorij tečaja v VS Code, lahko projekt nastavite znotraj vsebnika. To omogoča [poseben `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) imenik v repozitoriju tečaja. Več o tem v nadaljevanju.

> **Opomba**: Ko klonirate in odprete imenik v VS Code, vam bo program samodejno predlagal namestitev razširitve za podporo Pythonu.

> **Opomba**: Če vam VS Code predlaga, da repozitorij znova odprete v vsebniku, predlog zavrnite, da boste uporabljali lokalno nameščeno različico Pythona.

### Uporaba Jupytra v brskalniku

Pri projektu lahko delate tudi z uporabo okolja [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) neposredno v brskalniku. Klasični Jupyter in [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) ponujata zelo prijetno razvojno okolje s funkcijami, kot so samodokončanje, označevanje sintakse in drugo.

Če želite Jupyter zagnati lokalno, odprite terminal/ukazno vrstico, se pomaknite do imenika tečaja in zaženite:

```bash
jupyter notebook
```

ali

```bash
jupyterhub
```

S tem boste zagnali primerek Jupytra; URL za dostop bo prikazan v oknu ukazne vrstice.

Ko odprete URL, bi morali videti oris tečaja in se pomakniti do katere koli `*.ipynb` datoteke. Na primer, `08-building-search-applications/python/oai-solution.ipynb`.

### Zagon v vsebniku

Namesto da vse nastavite v računalniku ali Codespaceu, lahko uporabite [vsebnik](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Posebna `.devcontainer` mapa v repozitoriju tečaja omogoča, da VS Code nastavi projekt v vsebniku. Zunaj okolja Codespaces boste morali namestiti Docker, kar zahteva nekaj dela, zato to priporočamo le tistim z izkušnjami pri delu z vsebniki.

Eden najboljših načinov za zaščito ključev API-ja pri uporabi GitHub Codespaces je uporaba skrivnosti Codespaces. Za več informacij si oglejte [vodnik za upravljanje skrivnosti Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) .


## Lekcije in tehnične zahteve

Tečaj vključuje lekcije »Learn«, ki pojasnjujejo koncepte generativne UI, in lekcije »Build« s praktičnimi primeri kode v jezikih **Python** in **TypeScript** kjer je to mogoče.

Pri lekcijah s programiranjem uporabljamo Azure OpenAI v Microsoft Foundry. Potrebovali boste naročnino Azure in ključ API-ja. Dostop je odprt – prijava ni potrebna – zato lahko [ustvarite vir Microsoft Foundry in uvedete model](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) ter pridobite končno točko in ključ.

Vsaka lekcija s programiranjem vključuje tudi datoteko `README.md` , v kateri si lahko ogledate kodo in rezultate, ne da bi karkoli zagnali.

## Prva uporaba storitve Azure OpenAI

Če storitev Azure OpenAI uporabljate prvič, upoštevajte ta vodnik, ki pojasnjuje, kako [ustvarite in uvedete vir storitve Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Prva uporaba API-ja OpenAI

Če API OpenAI uporabljate prvič, upoštevajte vodnik, ki pojasnjuje, kako [ustvariti in uporabljati vmesnik.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Spoznajte druge udeležence

Na našem uradnem strežniku [AI Community Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) smo ustvarili kanale za spoznavanje drugih udeležencev. To je odličen način za navezovanje stikov z drugimi podjetniki, ustvarjalci, študenti in vsemi, ki želijo izboljšati svoje znanje generativne UI.

[![Pridružite se kanalu Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Ekipa projekta bo na tem strežniku Discord prav tako na voljo za pomoč udeležencem.

## Prispevajte

Ta tečaj je odprtokodna pobuda. Če opazite možnosti za izboljšave ali težave, ustvarite [zahtevek za združitev](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ali prijavite [težavo na GitHubu](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Ekipa projekta bo spremljala vse prispevke. Prispevanje k odprtokodnim projektom je odličen način za razvoj kariere na področju generativne UI.

Za večino prispevkov se morate strinjati s pogodbo o licenciranju prispevkov (CLA) , v kateri potrjujete, da imate pravico podeliti in dejansko podeljujete pravice za uporabo svojega prispevka. Podrobnosti najdete na spletnem mestu [CLA, spletno mesto pogodbe o licenciranju prispevkov](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Pomembno: pri prevajanju besedila v tem repozitoriju ne uporabljajte strojnega prevajanja. Prevode bomo preverjali v skupnosti, zato se ponudite za prevajanje samo v jezike, ki jih dobro obvladate.

Ko pošljete zahtevek za združitev, bo bot CLA samodejno ugotovil, ali morate predložiti CLA, in ustrezno označil zahtevek PR (npr. z oznako ali komentarjem). Preprosto upoštevajte navodila bota. To boste morali opraviti samo enkrat za vse repozitorije, ki uporabljajo naš CLA.

Ta projekt je sprejel [Microsoftov kodeks ravnanja za odprtokodno skupnost](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Več informacij najdete v pogostih vprašanjih o kodeksu ravnanja ali pa pišite na [E-pošta za opencode](mailto:opencode@microsoft.com) z morebitnimi dodatnimi vprašanji ali pripombami.

## Začnimo

Zdaj, ko ste opravili potrebne korake za dokončanje tečaja, lahko začnemo z [uvodom v generativno UI in LLM-je.](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->