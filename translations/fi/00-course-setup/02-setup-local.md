# Paikallinen käyttöönotto 🖥️

**Käytä tätä opasta, jos haluat suorittaa kaiken omalla kannettavallasi.**   
Käytettävissäsi on kaksi vaihtoehtoa: **(A) natiivi Python + virtuaaliympäristö** tai **(B) VS Code Dev Container Dockerilla**.  
Valitse itsellesi helpompi vaihtoehto – molemmat johtavat samoihin oppitunteihin.

**Paikallinen koodi ja paikallinen päättely ovat eri asioita.** Alla olevat vaihtoehdot asentavat kurssin
työkalut koneellesi; pilviesimerkit edellyttävät silti palveluntarjoajaansa. Laitteella tapahtuvaa
päättelyä varten käytä natiivia ympäristöä ja [Foundry Local -diagnostiikkaa](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces ei pääse käsiksi kannettavasi loopback-osoitteeseen, eikä kontin
`localhost` viittaa kyseiseen konttiin, ei isäntäkoneeseen.

## 1. Edellytykset

| Työkalu               | Versio / Huomautuksia                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) suositus; vähintään Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) oppituntien 6–9 ja 11 TypeScript-esimerkkejä varten |
| **Git**            | Uusin (sisältyy Xcodeen / Git for Windows / Linuxin pakettienhallinta)                   |
| **VS Code**        | Valinnainen mutta suositeltava <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Vain* vaihtoehtoa B varten. Ilmainen asennus: <https://docs.docker.com/desktop/>                |

> 💡 **Vinkki** – Tarkista työkalut päätteessä:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Tarkista TypeScript-esimerkkejä varten `node --version` ennen riippuvuuksien asentamista. Suorita kussakin esimerkkihakemistossa `npm ci`, `npm run build`, ja `npm start`. Säilytä mukana tuleva TypeScript 5 -kääntäjä: esimerkeissä käytetään `ts-node`, joka tarvitsee kääntäjän API:n, jota TypeScript 7 ei tarjoa.

Python 3.14 saa Python-projektilta virhekorjauksia ja tietoturvapäivityksiä. Python
3.12 ja 3.13 saavat edelleen tietoturvapäivityksiä, mutta niitä ei suositella
uuden ympäristön lähtökohdaksi. Tarkista [Python-versioiden tila](https://devguide.python.org/versions/)
tulkkia valitessasi.

Aloita suositellulla versiolla sen sijaan, että olettaisit uudemman Python-version
sisältävän paketit jokaiseen oppituntiin. Erityisesti oppitunnissa 20 käytettävä FAISS-kirjasto
edellyttää koontiversiota Python-versiollesi ja käyttöjärjestelmällesi.

## 2. Vaihtoehto A – Natiivi Python (nopein)

### Vaihe 1 Kloonaa tämä repositorio

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Vaihe 2 Luo ja aktivoi virtuaaliympäristö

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
esimerkiksi oppitunnissa 17 käytetään erikseen lukittua Agent Framework -pinoa.

Siirry osioon 3, jossa käsitellään [API-avaimia](#3-add-your-api-keys)

## 2. Vaihtoehto B – VS Code Dev Container (Docker)

Olemme määrittäneet tämän repositorion ja kurssin käyttämään [kehityskonttia](https://containers.dev?WT.mc_id=academic-105485-koreyst) joka sisältää Universal-kuvan .NET-, Node.js- ja Java-työkalut ja valitsee Python 3.14.11:n. Määritys on tiedostossa `.devcontainer/devcontainer.json`. Kun avaat muistikirjan, valitse **Python (GenAI-kurssin)** ydin.

>**Miksi valita tämä?**
>Ympäristö on sama kuin Codespacesissa; riippuvuudet eivät pääse ajautumaan erilleen.

### Vaihe 0 Asenna lisäosat

Docker Desktop – varmista, että ```docker --version``` toimii.
VS Code Remote – Containers -laajennus (Tunnus: ms-vscode-remote.remote-containers).

### Vaihe 1 Avaa repositorio VS Codessa

Tiedosto ▸ Avaa kansio… → generative-ai-for-beginners

VS Code tunnistaa .devcontainer-kansion/ ja näyttää kehotteen.

### Vaihe 2 Avaa uudelleen kontissa

Napsauta ”Avaa uudelleen kontissa”. Ensimmäinen koontiversion luonti voi kestää useita minuutteja, kun Python ja kurssin paketit asennetaan.
Kun päätteen kehote tulee näkyviin, olet kontin sisällä.

## 2. Vaihtoehto C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) on kevyt asennusohjelma seuraavien asentamiseen: [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python sekä muutamia paketteja.
Conda itsessään on paketinhallintaohjelma, jonka avulla eri Python- [**virtuaaliympäristöjen**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ja pakettien määrittäminen ja vaihtaminen on helppoa. Siitä on hyötyä myös asennettaessa paketteja, joita ei ole saatavilla `pip`.

### Vaihe 0 Asenna Miniconda

Seuraa [MiniConda-asennusopasta](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) määrittääksesi sen.

```bash
conda --version
```

### Vaihe 1 Luo virtuaaliympäristö

Käytä repositorion juuresta löytyvää `.devcontainer/environment.yml` tiedostoa.

### Vaihe 2 Täytä ympäristötiedosto

Tiedosto valitsee uusimman Python 3.14 -korjausversion Condan `defaults`
kanavasta. Conda-paketit voivat saapua myöhemmin kuin Python.org-julkaisu; käytä vaihtoehtoa A,
jos tarvitset täsmälleen Python 3.14.11 -tulkin heti.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Vaihe 3 Luo Conda-ympäristö

Suorita alla olevat komennot komentorivillä/päätteessä

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Katso [Conda-ympäristöoppaasta](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) , jos kohtaat ongelmia.

## 2. Vaihtoehto D – Perinteinen Jupyter / Jupyter Lab (selaimessasi)

> **Kenelle tämä sopii?**  
> Kaikille, jotka pitävät perinteisestä Jupyter-käyttöliittymästä tai haluavat suorittaa muistikirjoja ilman VS Codea.  

### Vaihe 1 Varmista, että Jupyter on asennettu

Käynnistä Jupyter paikallisesti siirtymällä päätteen/komentorivillä kurssihakemistoon ja suorittamalla:

```bash
jupyter notebook
```

tai

```bash
jupyterhub
```

Tämä käynnistää Jupyter-instanssin, ja sen käyttöön tarvittava URL-osoite näytetään komentorivi-ikkunassa.

Kun avaat URL-osoitteen, näet kurssin sisällysluettelon ja voit siirtyä mihin tahansa `*.ipynb` tiedostoon. Esimerkiksi `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Lisää API-avaimesi

API-avainten pitäminen turvassa on tärkeää kaikenlaisten sovellusten rakentamisessa. Suosittelemme, ettei API-avaimia tallenneta suoraan koodiin. Näiden tietojen vieminen julkiseen repositorioon voi aiheuttaa tietoturvaongelmia ja jopa ei-toivottuja kuluja, jos pahantahtoinen toimija käyttää niitä.
Tässä on vaiheittainen opas siitä, miten luot `.env` tiedoston Pythonia varten ja lisäät siihen Microsoft Foundry Models -tunnistetietosi:

> **Huomautus:** Tässä osiossa määritetään avainpohjaisia [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) esimerkkejä. Jos resurssisi ei salli API-avaimia, älä ota avaimia käyttöön vain kurssia varten: käytä [oppitunnin 06 avaimetonta määritystä](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) tai [oppituntia 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). Foundry Local ei tarvitse pilviavainta, mutta mallin ensimmäinen/ajonaikainen lataus edellyttää verkkoyhteyttä, eikä esikatselun tuen aikahorisonttia ole vahvistettu.

1. **Siirry projektihakemistoosi**: Avaa pääte tai komentokehote ja siirry projektisi juurihakemistoon, johon haluat luoda `.env` tiedoston.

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

3. **Muokkaa `.env` tiedostoa**: Avaa `.env` tiedosto tekstieditorissa (esimerkiksi VS Codessa, Notepad++:ssa tai missä tahansa muussa editorissa). Lisää tiedostoon seuraavat rivit ja korvaa paikkamerkit Microsoft Foundry -projektisi todellisella päätepisteellä ja API-avaimella:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Tallenna tiedosto**: Tallenna muutokset ja sulje tekstieditori.

5. **Asenna `python-dotenv`**: Jos et ole vielä tehnyt niin, sinun on asennettava `python-dotenv` paketti, jolla ympäristömuuttujat ladataan `.env` tiedostosta Python-sovellukseesi. Voit asentaa sen komennolla `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Lataa ympäristömuuttujat Python-komentosarjaan**: Käytä Python-komentosarjassasi `python-dotenv` pakettia, jolla lataat ympäristömuuttujat `.env` tiedostosta:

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

Siinä kaikki! Olet luonut onnistuneesti `.env` tiedoston, lisännyt siihen Microsoft Foundry Models -tunnistetietosi ja ladannut ne Python-sovellukseesi.

🔐 Älä koskaan vie .env-tiedostoa versionhallintaan – se on jo .gitignoressa.
Täydelliset palveluntarjoajakohtaiset ohjeet ovat osoitteessa [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Mitä seuraavaksi?

| Haluan…          | Siirry…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Aloita oppitunti 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Määritä LLM-palveluntarjoaja | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Tutustu muihin oppijoihin | [Liity Discord-palvelimellemme](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Vianmääritys

| Oire                                   | Korjaus                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Lisää Python PATH-muuttujaan tai avaa pääte uudelleen asennuksen jälkeen            |
| `pip` wheel-pakettien koonti epäonnistuu (Windows)       | `pip install --upgrade pip setuptools wheel` ja yritä uudelleen.        |
| `ModuleNotFoundError: dotenv`             | Suorita `pip install -r requirements.txt` (ympäristöä ei ole asennettu).   |
| Docker-koonti epäonnistuu *Levytila lopussa*        | Docker Desktop ▸ *Asetukset* ▸ *Resurssit* → suurenna levyn kokoa. |
| VS Code kehottaa jatkuvasti avaamaan uudelleen         | Sinulla voi olla molemmat vaihtoehdot käytössä; valitse jompikumpi: (venv **tai** kontti)|
| OpenAI 401 / 429-virheet                   | Tarkista `OPENAI_API_KEY` arvo / pyyntöjen nopeusrajoitukset.             |
| Conda ei löydä pyydettyä Python-versiota    | Tarkista valitun kanavan saatavilla olevat versiot tai käytä vaihtoehtoa A Python.org-julkaisua varten. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->