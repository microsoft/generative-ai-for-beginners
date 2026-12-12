# Aloitus tällä kurssilla

Olemme todella innoissamme siitä, että aloitat tämän kurssin ja näemme, mitä inspiroidut rakentamaan generatiivisen tekoälyn avulla!

Varmistaaksemme onnistumisesi tällä sivulla kerrotaan käyttöönoton vaiheet, tekniset vaatimukset ja mistä saat tarvittaessa apua.

## Käyttöönoton vaiheet

Aloittaaksesi kurssin sinun on suoritettava seuraavat vaiheet.

### 1. Haarauta tämä repositorio

[Haarauta koko tämä repositorio](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) omaan GitHub-tiliisi, jotta voit muokata koodia ja suorittaa haasteet. Voit myös [lisätä tähden (🌟) tälle repositoriolle](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) jotta löydät sen ja siihen liittyvät repositoriot helpommin.

### 2. Luo Codespace

Jotta välttyisit koodin suorittamiseen liittyviltä riippuvuusongelmilta, suosittelemme suorittamaan tämän kurssin [GitHub Codespacesissa](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Omassa haarautetussa repositoriossasi: **Code -> Codespaces -> New on main**

![Valintaikkuna, jossa näkyvät Codespacen luomispainikkeet](../../../translated_images/fi/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Lisää salaisuus OpenAI-esimerkkejä varten

1. ⚙️ rataskuvake -> Command Pallete-> Codespaces : Manage user secret -> Lisää uusi salaisuus.
2. Nimi OPENAI_API_KEY, liitä avaimesi ja valitse Save.

Oppitunnin [17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)kohdalla ohita tämä API-avainta koskeva vaihe. Sen Python- ja .NET-esimerkeissä kirjaudutaan Microsoft Entra ID:llä Foundry-projektiin. Noudata oppitunnin omia riippuvuus- ja ympäristöasetuksia, mukaan lukien Python 3.12+ (suositus on 3.14.11) tai .NET 8 SDK tai uudempi.

### 3. Mitä seuraavaksi?

| Haluan…          | Siirry…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Aloittaa oppitunnin 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Työskennellä offline-tilassa        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Määrittää LLM-palveluntarjoajan | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Tavata muita oppijoita | [Liity Discord-palvelimellemme](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Vianmääritys


| Ongelma                                   | Korjaus                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Säilön koonti jumissa > 10 min            | **Codespaces ➜ ”Rebuild Container”**                            |
| `python: command not found`               | Päätettä ei liitetty; napsauta **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAIsta            | Virheellinen / vanhentunut `OPENAI_API_KEY`                                |
| VS Code näyttää ”Dev container mounting…”   | Päivitä selaimen välilehti — Codespaces-yhteys katkeaa toisinaan   |
| Notebook-ydin puuttuu                   | Notebook-valikko ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-pohjaiset järjestelmät:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Muokkaa `.env` tiedostoa**: Avaa `.env` tiedosto tekstieditorissa (esim. VS Codessa, Notepad++:ssa tai missä tahansa muussa editorissa). Lisää tiedostoon seuraavat rivit ja korvaa paikkamerkit Microsoft Foundry Models -päätepisteelläsi ja avaimellasi (katso [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) ohjeet niiden hankkimiseen):

   > **Huomautus:** Käytä [Microsoft Foundry Modelsia](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) isännöidyille malleille. [Oppitunnissa 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) käytetään Microsoft Entra ID:tä mallien API-avainten sijasta; noudata oppitunnin omia määritysohjeita.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Tallenna tiedosto**: Tallenna muutokset ja sulje tekstieditori.

5. **Asenna `python-dotenv`**: Jos et ole vielä tehnyt niin, sinun on asennettava `python-dotenv` paketti, jolla ympäristömuuttujat ladataan `.env` tiedostosta Python-sovellukseesi. Voit asentaa sen komennolla `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Lataa ympäristömuuttujat Python-komentosarjassasi**: Käytä Python-komentosarjassasi `python-dotenv` pakettia ympäristömuuttujien lataamiseen `.env` tiedostosta:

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

## Suorittaminen paikallisesti tietokoneellasi

Suorittaaksesi Python-esimerkkejä paikallisesti [asenna Python 3.14.11](https://www.python.org/downloads/release/python-31411/) ja noudata [paikallisen käyttöönoton opasta](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 on kurssin vähimmäisversio. Oppitunnilla 17 on omat riippuvuutensa; sen .NET-vaihtoehto edellyttää .NET 8 SDK:ta tai uudempaa.

Käyttääksesi repositoriota sinun on ensin kloonattava se:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Kun olet saanut kaiken haettua, voit aloittaa!

## Valinnaiset vaiheet

### Minicondan asentaminen

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) on kevyt asennusohjelma, jolla voit asentaa [Condan](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythonin ja muutamia paketteja.
Conda on itsessään paketinhallintaohjelma, jonka avulla on helppo määrittää ja vaihtaa eri Python- [**virtuaaliympäristöjen**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ja pakettien välillä. Se on kätevä myös sellaisten pakettien asentamiseen, joita ei ole saatavilla `pip`.

Voit noudattaa [MiniCondan asennusopasta](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) sen määrittämiseksi.

Kun Miniconda on asennettu, sinun on kloonattava [repositorio](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (jos et ole jo tehnyt niin)

Käytä mukana toimitettua `.devcontainer/environment.yml` tiedostoa. Se valitsee Condan
kanavasta uusimman saatavilla olevan Pythonin 3.14-korjausversion `defaults` :

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda-julkaisut voivat laahata Python.orgin julkaisujen perässä. Jos haluat käyttää täsmälleen Python 3.14.11 -versiota,
noudata [paikallisen käyttöönoton oppaan](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
natiivin Pythonin ohjeita. Jos oppitunnilla on oma vaatimustiedostonsa, luo erillinen ympäristö ja
asenna kyseiset vaatimukset sen sijaan, että sekoittaisit SDK-pinoja.

Nyt voit luoda Conda-ympäristön suorittamalla alla olevat komennot komentorivilläsi/päätteessä

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Katso [Conda-ympäristöjen opasta](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) jos kohtaat ongelmia.

### Visual Studio Coden käyttäminen Python-tukilaajennuksen kanssa

Suosittelemme käyttämään [Visual Studio Codea (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) -editoria, johon on asennettu [Python-tukilaajennus](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) tätä kurssia varten. Tämä on kuitenkin vain suositus, ei ehdoton vaatimus

> **Huomautus**: Kun avaat kurssin repositorion VS Codessa, voit määrittää projektin säilön sisälle. Tämä johtuu repositorion [erityisestä `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) kansiosta. Tästä lisää myöhemmin.

> **Huomautus**: Kun kloonaat kansion ja avaat sen VS Codessa, ohjelma ehdottaa automaattisesti Python-tukilaajennuksen asentamista.

> **Huomautus**: Jos VS Code ehdottaa repositorion avaamista uudelleen säilössä, hylkää ehdotus, jotta voit käyttää paikallisesti asennettua Python-versiota.

### Jupyterin käyttäminen selaimessa

Voit työskennellä projektin parissa myös käyttämällä [Jupyter-ympäristöä](https://jupyter.org?WT.mc_id=academic-105485-koreyst) suoraan selaimessasi. Sekä perinteinen Jupyter että [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) tarjoavat varsin miellyttävän kehitysympäristön, jossa on esimerkiksi automaattinen täydennys ja koodin korostus.

Käynnistä Jupyter paikallisesti avaamalla pääte/siirry komentorivillä kurssin kansioon ja suorita:

```bash
jupyter notebook
```

tai

```bash
jupyterhub
```

Tämä käynnistää Jupyter-instanssin, ja sen käyttöön tarvittava URL-osoite näkyy komentorivi-ikkunassa.

Kun avaat URL-osoitteen, sinun pitäisi nähdä kurssin sisällysluettelo ja voida siirtyä mihin tahansa `*.ipynb` tiedostoon. Esimerkiksi `08-building-search-applications/python/oai-solution.ipynb`.

### Suorittaminen säilössä

Vaihtoehtona kaiken asentamiselle tietokoneellesi tai Codespaceen voit käyttää [säilöä](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Kurssirepositorion erityisen `.devcontainer` kansion avulla VS Code voi määrittää projektin säilön sisälle. Codespacesin ulkopuolella tämä edellyttää Dockerin asentamista, ja rehellisesti sanottuna siinä on hieman työtä, joten suosittelemme tätä vain säilöjen kanssa työskentelyyn perehtyneille.

Yksi parhaista tavoista suojata API-avaimet GitHub Codespacesia käyttäessäsi on Codespace-salaisuuksien käyttäminen. Lue lisää [Codespaces-salaisuuksien hallintaoppaasta](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) .


## Oppitunnit ja tekniset vaatimukset

Kurssilla on generatiivisen tekoälyn käsitteitä selittäviä ”Learn”-oppitunteja ja käytännön koodiesimerkkejä sisältäviä ”Build”-oppitunteja sekä **Pythonilla** että **TypeScriptillä** silloin kun mahdollista.

Koodausoppitunneilla käytämme Azure OpenAIta Microsoft Foundryssa. Tarvitset Azure-tilauksen ja API-avaimen. Käyttöoikeus on avoin eikä hakemusta tarvita, joten voit [luoda Microsoft Foundry -resurssin ja ottaa mallin käyttöön](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) saadaksesi päätepisteen ja avaimen.

Jokaisella koodausoppitunnilla on myös `README.md` tiedosto, josta voit tarkastella koodia ja tuloksia suorittamatta mitään.

## Azure OpenAI -palvelun käyttäminen ensimmäistä kertaa

Jos käytät Azure OpenAI -palvelua ensimmäistä kertaa, tutustu tähän oppaaseen, jossa kerrotaan, miten voit [luoda ja ottaa käyttöön Azure OpenAI -palveluresurssin.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API:n käyttäminen ensimmäistä kertaa

Jos käytät OpenAI API:a ensimmäistä kertaa, tutustu oppaaseen, jossa kerrotaan, miten voit [luoda ja käyttää käyttöliittymää.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Tapaa muita oppijoita

Olemme luoneet kanavia viralliselle [AI Community Discord -palvelimellemme](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) muiden oppijoiden tapaamista varten. Se on loistava tapa verkostoitua muiden samanhenkisten yrittäjien, rakentajien, opiskelijoiden ja kaikkien generatiivisen tekoälyn osaamistaan kehittävien kanssa.

[![Liity Discord-kanavalle](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Myös projektitiimi on tällä Discord-palvelimella auttamassa oppijoita.

## Osallistu

Tämä kurssi on avoimen lähdekoodin hanke. Jos huomaat parannettavaa tai ongelmia, luo [vetopyyntö](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) tai tee [GitHub-ongelmailmoitus](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Projektitiimi seuraa kaikkia osallistumisia. Osallistuminen avoimen lähdekoodin projekteihin on loistava tapa edistää uraasi generatiivisen tekoälyn alalla.

Useimmat osallistumiset edellyttävät osallistujan lisenssisopimuksen hyväksymistä (CLA) jossa vakuutat, että sinulla on oikeus myöntää meille oikeudet käyttää osallistumistasi ja että todella myönnät ne. Lisätietoja saat sivustolta [CLA, osallistujan lisenssisopimuksen verkkosivusto](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Tärkeää: Kun käännät tämän repositorion tekstiä, älä käytä konekäännöstä. Yhteisö tarkistaa käännökset, joten ilmoittaudu kääntämään vain kielille, joita osaat hyvin.

Kun lähetät vetopyynnön, CLA-botti selvittää automaattisesti, pitääkö sinun toimittaa CLA-sopimus, ja merkitsee vetopyynnön asianmukaisesti (esim. tunnisteella tai kommentilla). Noudata vain botin antamia ohjeita. Tämä tarvitsee tehdä vain kerran kaikissa repositorioissa, jotka käyttävät CLA-sopimustamme.

Tässä projektissa on otettu käyttöön [Microsoftin avoimen lähdekoodin käytännesäännöt](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Lisätietoja saat käytännesääntöjen usein kysytyistä kysymyksistä tai ottamalla yhteyttä osoitteeseen [Lähetä sähköpostia opencode-osoitteeseen](mailto:opencode@microsoft.com) jos sinulla on kysyttävää tai kommentoitavaa.

## Aloitetaan

Nyt kun olet suorittanut kurssin suorittamiseen tarvittavat vaiheet, aloitetaan tutustumalla [generatiiviseen tekoälyyn ja LLM-malleihin.](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->