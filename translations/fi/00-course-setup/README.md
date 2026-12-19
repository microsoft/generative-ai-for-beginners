# Kurssin aloittaminen

Olemme todella innoissamme siitä, että aloitat tämän kurssin ja näemme, mitä innostut rakentamaan generatiivisen tekoälyn avulla!

Varmistaaksemme onnistumisesi tällä sivulla kuvataan käyttöönoton vaiheet, tekniset vaatimukset ja se, mistä saat tarvittaessa apua.

## Käyttöönoton vaiheet

Aloittaaksesi kurssin sinun on suoritettava seuraavat vaiheet.

Valitse ensin, missä **mallisi** suoritetaan. Pythonin suorittaminen kannettavallasi ei
tee oppitunnista automaattisesti offline-tilassa käytettävää: pilvinäytteet lähettävät edelleen pyyntöjä
määritetylle palveluntarjoajalle. Tarkista [palveluntarjoajan ja elinkaaren opas](./03-providers.md?WT.mc_id=academic-105485-koreyst)
ennen mallin valitsemista tai käyttöönotosta maksamista.

| Tavoitteesi | Lähtökohta |
| --- | --- |
| Käytä Microsoft Foundryn pilvimalleja | Seuraa [pilvipalveluntarjoajan käyttöönotto-ohjetta](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Jokainen malli tarvitsee käyttöönoton, sallitun todennusmenetelmän ja elinkaaren tarkistuksen. |
| Käytä Foundry-resurssia, jossa API-avaimet on poistettu käytöstä | Käytä [Lesson 06:n avaimetonta Python-näytettä](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) tai Lesson 17:n omaa käyttöönottoa. Muut avainpohjaiset näytteet vaativat mukauttamista; pelkkä CLI-kirjautuminen ei muuta niiden todennusta. |
| Tarkastele ladattua mallia omalla laitteellasi | Seuraa [Foundry Localin tekstidiagnostiikkaa](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). Se on valinnainen esikatselutarkistus, ei kuuden kuukauden ajan hyväksytty korvaaja pilvilaboratorioille. Suorita se paikallisesti, Codespacesin ulkopuolella. |

### 1. Forkkaa tämä repositorio

[Forkkaa koko tämä repositorio](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) omaan GitHub-tiliisi, jotta voit muuttaa koodia ja suorittaa haasteet. Voit myös [tähdätä (🌟) tämän repositorion](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) löytääksesi sen ja siihen liittyvät repositoriot helpommin.

### 2. Luo codespace

Koodia suoritettaessa ilmenevien riippuvuusongelmien välttämiseksi suosittelemme suorittamaan tämän kurssin [GitHub Codespacesissa](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Forkissasi: **Code -> Codespaces -> New on main**

![Valintaikkuna, jossa näkyvät codespacen luomiseen tarkoitetut painikkeet](../../../translated_images/fi/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Lisää salaisuus OpenAI-esimerkkejä varten

1. ⚙️ Rataskuvake -> Komentopaletti-> Codespaces : Hallitse käyttäjän salaisuutta -> Lisää uusi salaisuus.
2. Nimi OPENAI_API_KEY, liitä avaimesi ja valitse Save.

Jos käytät [Lesson 17:ää](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ohita tämä API-avaimen vaihe. Sen Python- ja .NET-näytteissä kirjaudutaan Microsoft Entra ID:llä Foundry-projektiin. Noudata oppitunnin omia riippuvuus- ja ympäristöasetuksia, mukaan lukien Python 3.12+ (suositus on 3.14.11) tai .NET 8 SDK:ta tai uudempaa.

### 3. Mitä seuraavaksi?

| Haluan…          | Siirry…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Aloita Lesson 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Työskentele offline-tilassa        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Määritä LLM-palveluntarjoaja | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Tutustu muihin oppijoihin | [Liity Discordiin](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Vianmääritys


| Oire                                   | Korjaus                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Kontin muodostaminen jumissa > 10 min            | **Codespaces ➜ ”Muodosta kontti uudelleen”**                            |
| `python: command not found`               | Pääte ei avautunut; napsauta **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI:lta            | Väärä / vanhentunut `OPENAI_API_KEY`                                |
| VS Code näyttää ”Dev container mounting…”   | Päivitä selaimen välilehti — Codespaces-yhteys katkeaa toisinaan   |
| Notebook-ydin puuttuu                   | Notebook-valikko ➜ **Ydin ▸ Valitse ydin ▸ Python 3**           |

   Unix-pohjaiset järjestelmät:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Muokkaa `.env` Tiedosto**: Avaa `.env` tiedosto tekstieditorissa (esim. VS Codessa, Notepad++:ssa tai missä tahansa muussa editorissa). Lisää tiedostoon seuraavat rivit ja korvaa paikkamerkit omalla Microsoft Foundry Models -päätepisteelläsi ja avaimellasi (katso [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) ohjeet niiden hankkimiseen):

   > **Huomautus:** Käytä [Microsoft Foundry Modelsia](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) isännöityihin malleihin. [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) käyttää mallin API-avainten sijasta Microsoft Entra ID:tä; noudata sen oppituntikohtaisia määritysohjeita.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Tallenna tiedosto**: Tallenna muutokset ja sulje tekstieditori.

5. **Asenna `python-dotenv`**: Jos et ole jo tehnyt niin, sinun on asennettava `python-dotenv` paketti ympäristömuuttujien lataamiseksi `.env` tiedostosta Python-sovellukseesi. Voit asentaa sen komennolla `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Lataa ympäristömuuttujat Python-skriptissäsi**: Käytä Python-skriptissäsi `python-dotenv` pakettia ympäristömuuttujien lataamiseen `.env` tiedostosta:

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

Suorita Python-esimerkkejä paikallisesti [asentamalla Python 3.14.11](https://www.python.org/downloads/release/python-31411/) ja noudattamalla [paikallisen käyttöönoton ohjetta](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 on kurssin vähimmäisvaatimus. Lesson 17:llä on omat riippuvuutensa; sen .NET-vaihtoehto vaatii .NET 8 SDK:n tai uudemman.

Jotta voit käyttää repositoriota, sinun on kloonattava se:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Kun olet saanut kaiken haettua, voit aloittaa!

## Valinnaiset vaiheet

### Minicondan asentaminen

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) on kevyt asennusohjelma, jolla asennetaan [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python sekä muutamia paketteja.
Conda on pakettienhallintaohjelma, jonka avulla on helppo määrittää ja vaihtaa eri Python- [**virtuaaliympäristöjen**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ja pakettien välillä. Se on kätevä myös sellaisten pakettien asentamiseen, joita ei ole saatavilla `pip`.

Voit määrittää sen seuraamalla [Minicondan asennusopasta](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) .

Kun Miniconda on asennettu, sinun on kloonattava [repositorio](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (jos et ole jo tehnyt niin)

Käytä mukana toimitettua `.devcontainer/environment.yml` tiedostoa. Se valitsee Condan
kanavasta uusimman saatavilla olevan Pythonin `defaults` 3.14-korjausversion:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Condan julkaisut voivat laahata Python.orgin perässä. Jos haluat käyttää täsmälleen Python 3.14.11 -versiota,
noudata [paikallisen käyttöönoton oppaan](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Pythonin natiiviasennusta koskevaa vaihtoehtoa. Jos oppitunnilla on oma vaatimustiedostonsa, luo erillinen ympäristö ja
asenna sen vaatimukset sen sijaan, että sekoittaisit SDK-pinoja.

Kun tämä on tehty, voit luoda Conda-ympäristön suorittamalla alla olevat komennot komentorivin/päätteessä

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Jos kohtaat ongelmia, katso [Conda-ympäristöjen opasta](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Visual Studio Coden käyttö Python-tukilaajennuksen kanssa

Suosittelemme käyttämään [Visual Studio Codea (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) -editoria, johon on asennettu [Python-tukilaajennus](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) tätä kurssia varten. Tämä on kuitenkin vain suositus, ei ehdoton vaatimus

> **Huomautus**: Kun avaat kurssirepositorion VS Codessa, voit halutessasi määrittää projektin konttiin. Tämä johtuu kurssirepositorion [erityisestä `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) hakemistosta. Tästä lisää myöhemmin.

> **Huomautus**: Kun kloonaat hakemiston ja avaat sen VS Codessa, ohjelma ehdottaa automaattisesti Python-tukilaajennuksen asentamista.

> **Huomautus**: Jos VS Code ehdottaa repositorion avaamista uudelleen kontissa, hylkää pyyntö, jotta voit käyttää paikallisesti asennettua Python-versiota.

### Jupyterin käyttäminen selaimessa

Voit työskennellä projektin parissa myös käyttämällä [Jupyter-ympäristöä](https://jupyter.org?WT.mc_id=academic-105485-koreyst) suoraan selaimessasi. Sekä perinteinen Jupyter että [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) tarjoavat varsin miellyttävän kehitysympäristön, jossa on esimerkiksi automaattinen täydennys ja koodin korostus.

Käynnistä Jupyter paikallisesti siirtymällä pääteikkunaan/komentorivillä, siirtymällä kurssihakemistoon ja suorittamalla:

```bash
jupyter notebook
```

tai

```bash
jupyterhub
```

Tämä käynnistää Jupyter-instanssin, ja sen käyttöön tarvittava URL-osoite näytetään komentorivi-ikkunassa.

Kun avaat URL-osoitteen, näet kurssin sisällysluettelon ja voit siirtyä mihin tahansa `*.ipynb` tiedostoon. Esimerkiksi `08-building-search-applications/python/oai-solution.ipynb`.

### Suorittaminen kontissa

Vaihtoehto kaiken määrittämiselle tietokoneellasi tai Codespacessa on käyttää [konttia](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Repositorion erityisen `.devcontainer` kansion avulla VS Code voi määrittää projektin konttiin. Codespacesin ulkopuolella tämä edellyttää Dockerin asentamista ja, rehellisesti sanottuna, vaatii hieman työtä, joten suosittelemme tätä vain niille, joilla on kokemusta konteista.

Yksi parhaista tavoista pitää API-avaimet turvassa GitHub Codespacesia käytettäessä on käyttää Codespace Secrets -salaisuuksia. Lisätietoja saat tutustumalla [Codespaces-salaisuuksien hallintaoppaaseen](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) .


## Oppitunnit ja tekniset vaatimukset

Kurssilla on generatiivisen tekoälyn käsitteitä selittäviä ”Learn”-oppitunteja sekä käytännön koodiesimerkkejä sisältäviä ”Build”-oppitunteja, joissa käytetään mahdollisuuksien mukaan sekä **Pythonia** että **TypeScriptiä** .

Monissa koodausoppitunneissa käytetään Azure OpenAIta Microsoft Foundryssa. Tarvitset Azure-
tilauksen, kelvollisen mallin käyttöönoton ja esimerkin tukeman todennusmenetelmän. Mallien käyttöoikeudet, alueet, kiintiöt ja elinkaaret vaihtelevat. Noudata
palveluntarjoajan määritysohjetta
[sen sijaan, että](./03-providers.md?WT.mc_id=academic-105485-koreyst) olettaisit jokaisen resurssin sallivan API-avaimet tai jokaisen luettelon mallin olevan käyttöönotettavissa.
Jokaisen koodausoppitunnin yhteydessä on myös

tiedosto, josta voit tarkastella koodia ja tuloksia suorittamatta mitään. `README.md` Azure OpenAI -palvelun käyttäminen ensimmäistä kertaa

## Jos käytät Azure OpenAI -palvelua ensimmäistä kertaa, seuraa tätä ohjetta, jossa neuvotaan, miten

luot ja otat käyttöön Azure OpenAI -palveluresurssin. [OpenAI API:n käyttäminen ensimmäistä kertaa](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Jos käytät OpenAI API:a ensimmäistä kertaa, seuraa ohjetta, jossa neuvotaan, miten

luot ja käytät rajapintaa. [Tutustu muihin oppijoihin](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Olemme luoneet kanavia viralliselle

AI Community Discord -palvelimellemme [muiden oppijoiden tapaamista varten. Tämä on erinomainen tapa verkostoitua samanhenkisten yrittäjien, rakentajien, opiskelijoiden ja kaikkien generatiivisen tekoälyn osaamistaan kehittävien kanssa.](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) Liity Discord-kanavalle

[![Projektiryhmä on myös tällä Discord-palvelimella auttamassa oppijoita.](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Osallistu

## Tämä kurssi on avoimen lähdekoodin hanke. Jos huomaat parannettavaa tai ongelmia, luo

vetopyyntö [tai tee](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) GitHub-ongelmailmoitus [.](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Projektiryhmä seuraa kaikkia osallistumisia. Osallistuminen avoimen lähdekoodin projekteihin on erinomainen tapa edistää uraasi generatiivisen tekoälyn alalla.

Useimpien osallistumistapojen yhteydessä sinun on hyväksyttävä osallistujan lisenssisopimus (CLA) , jossa vakuutat, että sinulla on oikeus myöntää meille oikeudet käyttää osallistumistasi ja että todella myönnät nämä oikeudet. Lisätietoja on osoitteessa [CLA-sivusto, osallistujan lisenssisopimus](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Tärkeää: kun käännät tämän repositorion tekstiä, älä käytä konekäännöstä. Yhteisö tarkistaa käännökset, joten ilmoittaudu kääntämään vain kieliä, joita osaat hyvin.

Kun lähetät vetopyynnön, CLA-botti selvittää automaattisesti, pitääkö sinun toimittaa CLA, ja merkitsee vetopyynnön asianmukaisesti (esim. tunnisteella tai kommentilla). Noudata vain botin antamia ohjeita. Tämä tarvitsee tehdä vain kerran kaikissa repositorioissa, joissa käytetään CLA:ta.

Tässä projektissa noudatetaan [Microsoftin avoimen lähdekoodin toimintatapoja](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Lisätietoja saat lukemalla toimintatapaohjeiden usein kysytyt kysymykset tai ottamalla yhteyttä osoitteeseen [Lähetä sähköpostia opencode-osoitteeseen](mailto:opencode@microsoft.com) jos sinulla on lisäkysymyksiä tai kommentteja.

## Aloitetaan

Nyt kun olet suorittanut tämän kurssin suorittamiseen tarvittavat vaiheet, aloitetaan tutustumalla aiheeseen [generatiivinen tekoäly ja suuret kielimallit](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->