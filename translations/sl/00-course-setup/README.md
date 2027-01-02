# Uvod v ta tečaj

Zelo smo veseli, da boste začeli ta tečaj in videli, kaj vas bo navdihnilo, da ustvarite z generativno umetno inteligenco!

Da boste uspešni, so na tej strani opisani koraki za nastavitev, tehnične zahteve in informacije o tem, kje poiskati pomoč, če jo boste potrebovali.

## Koraki za nastavitev

Za začetek tega tečaja morate opraviti naslednje korake.

Najprej izberite, kje bo deloval vaš **model** . Če Python izvajate na svojem prenosniku, to še ne pomeni
samodejno, da lekcija deluje brez povezave: vzorčni primeri v oblaku še vedno pošiljajo zahteve
izbranemu ponudniku. Preden izberete model ali plačate za uvedbo, si oglejte [vodnik za ponudnike in življenjski cikel](./03-providers.md?WT.mc_id=academic-105485-koreyst)
.

| Vaš cilj | Izhodišče |
| --- | --- |
| Uporaba modelov v oblaku Microsoft Foundry | Upoštevajte [navodila za nastavitev ponudnika v oblaku](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Vsak model potrebuje uvedbo, dovoljen način preverjanja pristnosti in preverjanje življenjskega cikla. |
| Uporaba vira Foundry, v katerem so ključi API onemogočeni | Uporabite [vzorec v Pythonu za lekcijo 06 brez ključa](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) ali lastna navodila za nastavitev iz lekcije 17. Druge vzorce, ki uporabljajo ključe, je treba prilagoditi; sama prijava v CLI ne spremeni njihovega načina preverjanja pristnosti. |
| Pregled prenesenega modela v svoji napravi | Upoštevajte [diagnostiko besedila Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). To je neobvezno predhodno preverjanje, ne pa odobrena šestmesečna zamenjava za laboratorijske vaje v oblaku. Zaženite ga izvorno, zunaj okolja Codespaces. |

### 1. Ustvarite svojo vejo tega repozitorija

[Ustvarite vejo celotnega repozitorija](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) v svojem računu GitHub, da boste lahko spreminjali kodo in opravili izzive. Lahko tudi [označite z zvezdico (🌟) ta repozitorij](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) in sorodne repozitorije boste tako lažje našli.

### 2. Ustvarite okolje Codespace

Da bi se izognili težavam z odvisnostmi pri izvajanju kode, priporočamo, da ta tečaj izvajate v okolju [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

V svoji veji: **Code –> Codespaces –> New on main**

![Pogovorno okno z gumbi za ustvarjanje okolja Codespace](../../../translated_images/sl/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Dodajte skrivnost za primere OpenAI

1. Ikona zobnika –> Command Palette –> Codespaces: Manage user secret –> Dodajte novo skrivnost.
2. Ime OPENAI_API_KEY, prilepite svoj ključ in kliknite Save.

Pri [lekciji 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)ta korak z uporabo ključa API preskočite. Njena vzorca za Python in .NET uporabljata prijavo z Microsoft Entra ID in projektom Foundry. Upoštevajte lastna navodila lekcije za odvisnosti in nastavitev okolja, vključno s Pythonom 3.12 ali novejšim (priporočena je različica 3.14.11) ali kompletom SDK za .NET 8 oziroma novejšim.

### 3. Kaj sledi?

| Želim …          | Pojdi na …                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Začeti lekcijo 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Delati brez povezave        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Nastaviti ponudnika LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Spoznati druge udeležence | [Pridružite se našemu strežniku Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Odpravljanje težav


| Simptom                                   | Rešitev                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Ustvarjanje vsebnika se je zataknilo > 10 min            | **Codespaces ➜ »Rebuild Container«”**                            |
| `python: command not found`               | Terminal se ni povezal; kliknite **+** ➜ *bash*                    |
| `401 Unauthorized` iz OpenAI            | Napačen / potekel `OPENAI_API_KEY`                                |
| V VS Code je prikazano »Dev container mounting…«   | Osvežite zavihek brskalnika — včasih okolje Codespaces izgubi povezavo   |
| Manjka jedro beležnice                   | Meni beležnice ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Sistemi Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Uredite `.env` datoteko**: Odprite `.env` datoteko v urejevalniku besedila (npr. VS Code, Notepad++ ali katerem koli drugem urejevalniku). V datoteko dodajte naslednje vrstice ter nadomestne vrednosti zamenjajte z dejanskim končnim naslovom in ključem za Microsoft Foundry Models (glejte [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) navodila za pridobitev teh podatkov):

   > **Opomba:** Za gostovane modele uporabite [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) . [Lekcija 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) namesto ključev API za modele uporablja Microsoft Entra ID; upoštevajte lokalna navodila za nastavitev v lekciji.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Shranite datoteko**: Shranite spremembe in zaprite urejevalnik besedila.

5. **Namestite `python-dotenv`**: Če tega še niste storili, morate namestiti paket `python-dotenv` za nalaganje spremenljivk okolja iz datoteke `.env` v svojo aplikacijo Python. Namestite ga lahko z `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Naložite spremenljivke okolja v skript Python**: V skriptu Python uporabite paket `python-dotenv` za nalaganje spremenljivk okolja iz datoteke `.env` :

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

## Kako lokalno zagnati program v računalniku

Če želite primere za Python izvajati lokalno, [namestite Python 3.14.11](https://www.python.org/downloads/release/python-31411/) in upoštevajte [navodila za lokalno nastavitev](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Najnižja zahtevana različica Pythona za tečaj je 3.12. Lekcija 17 ima lastne odvisnosti; njena alternativa za .NET zahteva komplet SDK za .NET 8 ali novejši.

Nato morate za uporabo repozitorija klonirati:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Ko imate vse preneseno, lahko začnete!

## Izbirni koraki

### Namestitev Miniconde

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) je lahek namestitveni program za namestitev [Conde](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythona in nekaj paketov.
Conda je upravljalnik paketov, ki olajša nastavitev in preklapljanje med različnimi [**navideznimi okolji**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Python in paketi. Priročen je tudi za nameščanje paketov, ki niso na voljo prek `pip`.

Upoštevate lahko [navodila za namestitev MiniConde](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) in jo nastavite.

Ko namestite Minicondo, morate klonirati [repozitorij](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (če tega še niste storili)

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

Izdaje Conde lahko zaostajajo za Python.org. Če želite uporabiti natančno izdajo Pythona 3.14.11,
upoštevajte izvorno možnost za Python v [navodilih za lokalno nastavitev](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Za lekcijo z lastno datoteko zahtev ustvarite ločeno okolje in
namesto mešanja skladov SDK namestite te zahteve.

Ko to opravite, lahko ustvarite okolje Conda tako, da v ukazni vrstici zaženete spodnje ukaze/terminala

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Če naletite na težave, si oglejte [vodnik za okolja Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Uporaba Visual Studio Code z razširitvijo za podporo Pythonu

Priporočamo uporabo urejevalnika [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) z nameščeno [razširitvijo za podporo Pythonu](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) za ta tečaj. Vendar je to priporočilo in ne obvezna zahteva

> **Opomba**: Ko odprete repozitorij tečaja v VS Code, ga lahko nastavite v vsebniku. To omogoča [posebni imenik `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) v repozitoriju tečaja. Več o tem pozneje.

> **Opomba**: Ko klonirate in odprete imenik v VS Code, vam bo program samodejno predlagal namestitev razširitve za podporo Pythonu.

> **Opomba**: Če vam VS Code predlaga, da znova odprete repozitorij v vsebniku, to zavrnite, če želite uporabiti lokalno nameščeno različico Pythona.

### Uporaba Jupyterja v brskalniku

Pri projektu lahko delate tudi v okolju [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) neposredno v brskalniku. Tako klasični Jupyter kot [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) zagotavljata zelo prijetno razvojno okolje s funkcijami, kot so samodokončanje, označevanje sintakse kode itd.

Če želite Jupyter zagnati lokalno, odprite terminal/ukazno vrstico, pomaknite se do imenika tečaja in izvedite:

```bash
jupyter notebook
```

ali

```bash
jupyterhub
```

S tem boste zagnali instanco Jupyterja, naslov URL za dostop do nje pa bo prikazan v oknu ukazne vrstice.

Ko odprete naslov URL, bi morali videti oris tečaja in se pomakniti do poljubne `*.ipynb` datoteke. Na primer, `08-building-search-applications/python/oai-solution.ipynb`.

### Zagon v vsebniku

Namesto nastavljanja vsega v računalniku ali okolju Codespace lahko uporabite [vsebnik](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Posebna mapa `.devcontainer` v repozitoriju tečaja omogoča, da VS Code nastavi projekt v vsebniku. Zunaj okolja Codespaces je treba namestiti Docker, kar iskreno povedano zahteva nekaj dela, zato to priporočamo le tistim, ki imajo izkušnje z vsebniki.

Eden najboljših načinov za zaščito ključev API pri uporabi storitve GitHub Codespaces je uporaba skrivnosti za Codespaces. Več o tem preberite v [vodniku za upravljanje skrivnosti Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) .


## Lekcije in tehnične zahteve

Tečaj vključuje lekcije »Learn«, ki pojasnjujejo koncepte generativne umetne inteligence, in lekcije »Build« s praktičnimi primeri kode v jezikih **Python** in **TypeScript** kjer je to mogoče.

V številnih lekcijah programiranja se uporablja Azure OpenAI v Microsoft Foundry. Potrebujete naročnino na Azure
, primerno uvedbo modela in način preverjanja pristnosti, ki ga podpira
zadevni vzorec. Dostop do modelov, regija, kvota in življenjski cikel se razlikujejo. Upoštevajte navodila za
[nastavitev ponudnika](./03-providers.md?WT.mc_id=academic-105485-koreyst) in ne
predpostavljajte, da vsak vir dovoljuje ključe API ali da je mogoče uvesti vsak model iz kataloga.

Vsaka lekcija programiranja vključuje tudi datoteko `README.md` , v kateri si lahko ogledate kodo in rezultate, ne da bi karkoli zagnali.

## Prva uporaba storitve Azure OpenAI

Če storitev Azure OpenAI uporabljate prvič, upoštevajte ta navodila za [ustvarjanje in uvedbo vira storitve Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Prva uporaba API-ja OpenAI

Če API OpenAI uporabljate prvič, upoštevajte navodila za [ustvarjanje in uporabo vmesnika.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Spoznajte druge udeležence

V našem uradnem strežniku [Discord skupnosti AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) smo ustvarili kanale, kjer lahko spoznate druge udeležence. To je odličen način za navezovanje stikov z drugimi podjetniki, ustvarjalci, študenti in vsemi, ki želijo izboljšati svoje znanje generativne umetne inteligence.

[![Pridružite se kanalu Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Ekipa projekta bo prav tako na tem strežniku Discord in bo pomagala udeležencem.

## Prispevajte

Ta tečaj je odprtokodna pobuda. Če opazite možnosti za izboljšave ali težave, ustvarite [zahtevo za združitev](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ali prijavite [težavo v GitHubu](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Ekipa projekta bo spremljala vse prispevke. Prispevanje k odprtokodnim projektom je odličen način za razvoj kariere na področju generativne umetne inteligence.

Za večino prispevkov se morate strinjati s pogodbo o licenciranju prispevkov ((CLA),) s katero izjavljate, da imate pravico podeliti in dejansko podeljujete pravice za uporabo svojega prispevka. Podrobnosti so na voljo na spletnem mestu [CLA, Contributor License Agreement](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Pomembno: pri prevajanju besedila v tem repozitoriju ne uporabljajte strojnega prevajanja. Prevode bomo preverili s pomočjo skupnosti, zato se prijavite za prevajanje le v jezike, ki jih dobro obvladate.

Ko oddate zahtevo za združitev, bo bot CLA samodejno preveril, ali morate predložiti CLA, in ustrezno označil zahtevo (npr. z oznako ali komentarjem). Preprosto upoštevajte navodila bota. To boste morali storiti samo enkrat za vse repozitorije, ki uporabljajo naš CLA.

Ta projekt je sprejel [Microsoftov kodeks ravnanja za odprtokodne projekte](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Več informacij je na voljo v pogostih vprašanjih o kodeksu ravnanja; lahko pa se obrnete tudi na [e-pošto opencode](mailto:opencode@microsoft.com) z dodatnimi vprašanji ali komentarji.

## Začnimo

Zdaj, ko ste opravili potrebne korake za dokončanje tega tečaja, začnimo z [uvodom v generativno umetno inteligenco in LLMs](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->