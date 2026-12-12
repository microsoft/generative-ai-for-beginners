# Paikallinen käyttöönotto 🖥️

**Käytä tätä opasta, jos haluat suorittaa kaiken omalla kannettavallasi.**   
Voit valita kahdesta vaihtoehdosta: **(A) natiivi Python + virtuaaliympäristö** tai **(B) VS Code -kehityssäilö Dockerilla**.  
Valitse kumpi tahansa tuntuu helpommalta – molemmat vievät samoihin oppitunteihin.

## 1.  Edellytykset

| Työkalu               | Versio / Huomautuksia                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) suositus; vähintään Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) oppituntien 6–9 ja 11 TypeScript-esimerkkejä varten |
| **Git**            | Uusin (sisältyy Xcodeen / Git for Windows / Linuxin paketinhallinta)                   |
| **VS Code**        | Valinnainen, mutta suositeltava <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Vain* vaihtoehtoa B varten. Maksuton asennus: <https://docs.docker.com/desktop/>                |

> 💡 **Vinkki** – Tarkista työkalut päätteessä:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Tarkista TypeScript-esimerkkejä varten `node --version` ennen riippuvuuksien asentamista. Suorita kunkin esimerkkihakemiston sisällä `npm ci`, `npm run build`, ja `npm start`. Säilytä mukana toimitettu TypeScript 5 -kääntäjä: esimerkit käyttävät `ts-node`, joka tarvitsee kääntäjän rajapinnan, jota TypeScript 7 ei tarjoa.

Python 3.14 saa Python-projektilta virhe- ja tietoturvakorjauksia. Python
3.12 ja 3.13 saavat edelleen tietoturvakorjauksia, mutta niitä ei suositella
uuden ympäristön lähtökohdaksi. Tarkista [Python-versioiden tila](https://devguide.python.org/versions/)
tulkkia valitessasi.

Aloita suositellusta versiosta sen sijaan, että olettaisit uudemman Python-version
pakettien olevan saatavilla joka oppitunnille. Erityisesti oppitunnilla 20 käytetty FAISS-kirjasto
edellyttää Python-versiollesi ja käyttöjärjestelmällesi sopivaa koontiversiota.

## 2.  Vaihtoehto A – Natiivi Python (nopein)

### Vaihe 1  Kloonaa tämä repositorio

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Vaihe 2 Luo virtuaaliympäristö ja aktivoi se

Suorita ensin `python --version` tarkistaaksesi, mitä tulkkia pääte käyttää.
Jos päivität olemassa olevaa ympäristöä, luo uusi uudemmalla
Python-asennuksella sen sijaan, että kopioisit vanhan ympäristön. Virtuaaliympäristö
pitää tämän kurssin paketit erillään muista projekteista.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Kehotteen pitäisi nyt alkaa merkkijonolla (.venv)— se tarkoittaa, että olet ympäristön sisällä.

### Vaihe 3 Asenna riippuvuudet

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Jos oppitunnilla on oma `requirements.txt`, luo kyseistä oppituntia varten erillinen virtuaaliympäristö
ja asenna sen sijaan kyseinen tiedosto. Näin sen SDK-versiot pysyvät yhdessä;
esimerkiksi oppitunnilla 17 käytetään erikseen lukittua Agent Framework -pakettikokonaisuutta.

Siirry osioon 3, jossa käsitellään [API-avaimia](#3-add-your-api-keys)

## 2. Vaihtoehto B – VS Code -kehityssäilö (Docker)

Tämä repositorio ja kurssi on määritetty käyttämään [kehityssäilöä](https://containers.dev?WT.mc_id=academic-105485-koreyst) joka sisältää Universal-kuvan .NET-, Node.js- ja Java-työkalut ja valitsee Python 3.14.11:n. Määritys on tiedostossa `.devcontainer/devcontainer.json`. Kun avaat muistikirjan, valitse **Python (GenAI course)** ydin.

>**Miksi valita tämä?**
>Sama ympäristö kuin Codespacesissa; riippuvuudet eivät pääse muuttumaan.

### Vaihe 0 Asenna lisäosat

Varmista, että Docker Desktop ```docker --version``` toimii.
VS Code Remote – Containers -laajennus (Tunnus: ms-vscode-remote.remote-containers).

### Vaihe 1 Avaa repositorio VS Codessa

Tiedosto ▸ Avaa kansio… → generative-ai-for-beginners

VS Code tunnistaa .devcontainer-kansion/ ja näyttää kehotteen.

### Vaihe 2 Avaa uudelleen säilössä

Valitse ”Avaa uudelleen säilössä”. Ensimmäinen koonti voi kestää useita minuutteja, kun Python ja kurssipaketit asennetaan.
Kun päätteen kehote tulee näkyviin, olet säilön sisällä.

## 2.  Vaihtoehto C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) on kevyt asennusohjelma, jolla voi asentaa [Condan](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)ja Pythonin sekä muutamia paketteja.
Conda on itsessään paketinhallintaohjelma, jonka avulla eri Python-ympäristöjen määrittäminen ja niiden välillä vaihtaminen on helppoa [**virtuaaliympäristöjen**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ja pakettien osalta. Se on kätevä myös sellaisten pakettien asentamiseen, joita ei ole saatavilla `pip`.

### Vaihe 0  Asenna Miniconda

Noudata [MiniCondan asennusopasta](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) sen määrittämiseksi.

```bash
conda --version
```

### Vaihe 1 Luo virtuaaliympäristö

Käytä repositorion juurihakemistossa olevaa `.devcontainer/environment.yml` tiedostoa.

### Vaihe 2  Täydennä ympäristötiedosto

Tiedosto valitsee Condan `defaults`
kanavasta saatavilla olevan uusimman Python 3.14 -päivitysversion. Conda-paketit voivat ilmestyä myöhemmin kuin Python.org-julkaisu; käytä vaihtoehtoa A,
jos tarvitset heti täsmälleen Python 3.14.11 -tulkin.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Vaihe 3 Luo Conda-ympäristö

Suorita alla olevat komennot komentorivin/päätteessä

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Katso [Conda-ympäristöjen opas](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) jos kohtaat ongelmia.

## 2  Vaihtoehto D – Perinteinen Jupyter / Jupyter Lab (selaimessasi)

> **Kenelle tämä sopii?**  
> Kaikille, jotka pitävät perinteisestä Jupyter-käyttöliittymästä tai haluavat suorittaa muistikirjoja ilman VS Codea.  

### Vaihe 1  Varmista, että Jupyter on asennettu

Käynnistä Jupyter paikallisesti avaamalla pääte/komentoriviltä, siirtymällä kurssihakemistoon ja suorittamalla:

```bash
jupyter notebook
```

tai

```bash
jupyterhub
```

Tämä käynnistää Jupyter-instanssin, ja sen käyttöosoite näytetään komentorivi-ikkunassa.

Kun avaat osoitteen, näet kurssin sisällysluettelon ja voit siirtyä mihin tahansa `*.ipynb` tiedostoon. Esimerkiksi `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Lisää API-avaimesi

API-avainten pitäminen turvassa on tärkeää kaikenlaisten sovellusten rakentamisessa. Suosittelemme, ettei API-avaimia tallenneta suoraan koodiin. Näiden tietojen lisääminen julkiseen repositorioon voi aiheuttaa tietoturvaongelmia ja jopa ei-toivottuja kustannuksia, jos pahantahtoinen toimija käyttää niitä.
Tässä on vaiheittainen opas siihen, miten luot `.env` Pythonia varten ja lisäät siihen Microsoft Foundry Models -tunnistetietosi:

> **Huomautus:** Tässä oppaassa käytetään [Microsoft Foundry Modelsia](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Oppitunnilla 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) käytetään samoja Pythonin vähimmäisvaatimuksia ja Microsoft Entra ID -todennusta mallin API-avainten sijaan; noudata oppituntikohtaisia käyttöönotto-ohjeita. Haluatko työskennellä kokonaan offline-tilassa? Katso [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Siirry projektihakemistoosi**: Avaa pääte tai komentokehote ja siirry projektin juurihakemistoon, johon haluat luoda `.env` tiedoston.

   ```bash
   cd path/to/your/project
   ```

2. **Luo `.env` tiedosto**: Luo haluamallasi tekstieditorilla uusi tiedosto nimeltä `.env`. Jos käytät komentoriviä, voit käyttää komentoa `touch` (Unix-pohjaisissa järjestelmissä) tai `echo` (Windowsissa):

   Unix-pohjaiset järjestelmät:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Muokkaa `.env` tiedostoa**: Avaa `.env` tiedosto tekstieditorissa (esimerkiksi VS Codessa, Notepad++:ssa tai muussa editorissa). Lisää tiedostoon seuraavat rivit ja korvaa paikkamerkit omalla Microsoft Foundry -projektisi päätepisteellä ja API-avaimella:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Tallenna tiedosto**: Tallenna muutokset ja sulje tekstieditori.

5. **Asenna `python-dotenv`**: Jos et ole vielä tehnyt niin, sinun on asennettava `python-dotenv` paketti, jolla ympäristömuuttujat ladataan `.env` tiedostosta Python-sovellukseen. Voit asentaa sen komennolla `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Lataa ympäristömuuttujat Python-skriptiin**: Käytä Python-skriptissäsi `python-dotenv` pakettia, jolla ympäristömuuttujat ladataan `.env` tiedostosta:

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

Valmista! Olet luonut onnistuneesti `.env` tiedoston, lisännyt siihen Microsoft Foundry Models -tunnistetietosi ja ladannut ne Python-sovellukseesi.

🔐 Älä koskaan lisää .env-tiedostoa repositorioon – se on jo .gitignoressa.
Palveluntarjoajakohtaiset täydelliset ohjeet ovat osoitteessa [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Mitä seuraavaksi?

| Haluan…          | Siirry…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Aloita oppitunti 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Määritä LLM-palveluntarjoaja | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Tutustu muihin oppijoihin | [Liity Discordiin](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Vianmääritys

| Oire                                   | Korjaus                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Lisää Python PATH-muuttujaan tai avaa pääte uudelleen asennuksen jälkeen            |
| `pip` wheel-pakettien koonti epäonnistuu (Windows)       | `pip install --upgrade pip setuptools wheel` ja yritä uudelleen.        |
| `ModuleNotFoundError: dotenv`             | Suorita `pip install -r requirements.txt` (ympäristöä ei asennettu).   |
| Docker-koonti epäonnistuu *Levytila lopussa*        | Docker Desktop ▸ *Asetukset* ▸ *Resurssit* → suurenna levyn kokoa. |
| VS Code kehottaa jatkuvasti avaamaan uudelleen         | Sinulla voi olla molemmat vaihtoehdot käytössä; valitse joko (venv **tai** säilö)|
| OpenAI 401 / 429-virheet                   | Tarkista `OPENAI_API_KEY` arvo ja / pyyntöjen nopeusrajoitukset.             |
| Conda ei löydä pyydettyä Python-versiota    | Tarkista valitun kanavan saatavilla olevat versiot tai käytä Python.org-julkaisua varten vaihtoehtoa A. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->