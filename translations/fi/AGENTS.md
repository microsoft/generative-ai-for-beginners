# AGENTS.md

## Projektin yleiskuva

Tämä repositorio sisältää kattavan 21 oppitunnin opetussuunnitelman, jossa opetetaan generatiivisen tekoälyn perusteita ja sovelluskehitystä. Kurssi on suunnattu aloittelijoille, ja se kattaa kaiken peruskäsitteistä tuotantovalmiiden sovellusten rakentamiseen.

**Keskeiset teknologiat:**
- Python 3.12+ (suositus on Python 3.14.11) ja kirjastot: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript Node.js:n ja kirjastojen kanssa: `openai` (Azure OpenAI ja Microsoft Foundry Models, molemmat käyttäen `/openai/v1/` päätepistettä)
- Beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK poistui käytöstä 2026-08-26; älä käytä sitä – käytä `openai` SDK:ta Foundry- `/openai/v1/` päätepisteen kanssa
- Azure OpenAI Service, OpenAI API ja Microsoft Foundry Models (GitHub Models poistui käytöstä heinäkuun 2026 lopussa)
- Jupyter Notebookit vuorovaikutteiseen opiskeluun
- Dev Containers yhdenmukaiseen kehitysympäristöön

**Repositorion rakenne:**
- 21 numeroitua oppituntihakemistoa (00-21) joissa on README-tiedostoja, koodiesimerkkejä ja tehtäviä
- Useita toteutuksia: Python-, TypeScript- ja toisinaan .NET-esimerkkejä
- Käännöshakemisto, jossa on yli 40 kieliversiota
- Keskitetty määritys tiedoston `.env` avulla (käytä `.env.copy` mallina)

## Asennuskomennot

### Repositorion alkuasetukset

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python-ympäristön määritys

Käytä uusissa ympäristöissä Python 3.14.11:tä. Python 3.12 on tuettu vähimmäisversio.
Luo erillinen ympäristö oppitunneille, joilla on oma requirements-tiedostonsa.

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js:n/TypeScriptin määritys

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Dev Containerin määritys (Suositeltu)

Repositoriossa on `.devcontainer` määritys GitHub Codespacesia tai VS Code Dev Containersia varten:

1. Avaa repositorio GitHub Codespacesissa tai VS Codessa, jossa on Dev Containers -laajennus
2. Dev Container tekee automaattisesti seuraavaa:
   - Asentaa Python-riippuvuudet tiedostosta `requirements.txt`
   - Suorittaa luomisen jälkeisen komentosarjan (`.devcontainer/post-create.sh`)
   - Määrittää Jupyter-ytimen

## Kehitystyönkulku

### Ympäristömuuttujat

Kaikki API-yhteyttä vaativat oppitunnit käyttävät ympäristömuuttujia, jotka on määritetty tiedostossa `.env`:

- `OPENAI_API_KEY` - OpenAI API:a varten
- `OPENAI_IMAGE_MODEL` - Valinnainen suora OpenAI-kuvan tilannevedoksen ohitus (oletus: `gpt-image-2.5-flare-2026-09-08`; elinkaarirajoitus on edelleen voimassa)
- `AZURE_OPENAI_API_KEY` - Azure OpenAI:ta varten Microsoft Foundryssa (Azure OpenAI Service kuuluu nyt Microsoft Foundryyn: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI -päätepisteen URL-osoite (Foundry-resurssin päätepiste)
- `AZURE_OPENAI_DEPLOYMENT` - Tekstimallin käyttöönoton nimi (kurssilla mahdollinen vaihtoehto: `gpt-6-luna`, Azure-versio `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Upotusten mallin käyttöönoton nimi (kurssin oletus: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Erillinen kuvien käyttöönotto oppitunnille 09; älä koskaan käytä tekstin käyttöönottoa
- `AZURE_OPENAI_API_VERSION` - API-versio (oletus: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face -malleja varten
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry -resurssin perus-URL-osoite (esim. `https://<resource-name>.services.ai.azure.com`, ei `/models` jälkiliitettä) monen tarjoajan malliluetteloa varten; esimerkit lisäävät `/openai/v1/` ja käyttävät `openai` SDK:ta
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models -API-avain (korvaa käytöstä poistuneen `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Vain itsenäinen oppitunnin 06 Python-reseptiesimerkki: `key` (oletus) tai `entra` käyttäen Azure CLI -tunnistetietoja. Muut avainpohjaiset esimerkit eivät lue tätä valitsinta.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` itsenäisessä oppitunnin 06 reseptissä käytettävä käyttöönotto ja `temperature` esimerkit, joissa päättely on pois käytöstä
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` käyttöönotto, jota käytetään sekä dokumentti- että kyselyupotuksiin oppitunnilla 20

### Mallien käytännöt (tärkeää)

- **Tarkastele vanhentumista ja käytöstä poistamista erikseen.** Päivämäärällä **2026-12-11** tehty tarkastelu koskee **2027-06-11**. Kirjaa palveluntarjoaja, isännöintitapa, tarkka versio, käyttöönoton tyyppi, elinkaaren vaihe ja päivämäärät. GA-merkintä tai puuttuva päivämäärä ei takaa tukea. Katso [palveluntarjoajan elinkaaren tarkistuslista](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Tekstin siirron ehdokas on `gpt-6-luna`**, joka käyttää Responses API:a. Sen vahvistettu Azure GA -julkaisu `2026-09-22` sekä tavanomainen 12 kuukauden käytäntö tarkoittavat, että käytäntöön perustuva vanhentumisraja on `2027-09-22`; suunniteltu käytöstä poistaminen on erikseen `2028-03-11`. Tämä tukee tarkastelujaksoa, ei reaaliaikaisen labratyön valmistumista. Älä päättele päivämääriä pelkästään versiomerkkijonoista. Upotusversion 1 käytöstä poistamisen päivämäärä ei osoita, että se olisi uusien tilausten saatavilla koko tarkastelujakson ajan. Suoralla OpenAI-palvelulla on erillinen elinkaari.
- **Näytteenoton tuki riippuu mallista.** Oppitunnin 04/ja oppitunnin 06 harjoituksissa käytetään `gpt-6-luna` Chat Completionsin kautta, yhdessä asetusten `reasoning_effort="none"`, `temperature`/`top_p` ja `max_completion_tokens`kanssa. Älä lähetä `max_tokens` äläkä oleta, että muut päättelymallit hyväksyvät nämä asetukset.
- **Pidä pienet tulostebudjetit käyttökelpoisina.** Tiukat token-rajat sisältävissä yksinkertaisissa tekstiharjoituksissa päättely poistetaan käytöstä (`reasoning={"effort": "none"}` Responses API:a varten). Harjoituksissa, jotka tarvitsevat päättelyä, varaa tokeneita sekä päättelyyn että näkyvään tulosteeseen. Säilytä kaikki vastauksen tulosteet, kun palautat funktiotuloksia.
- **Säilytä estetyt tavoitteet.** Oppitunnin 18 SFT-harjoitus sekä oppituntien 20/ja 21 Mistral-/Meta-generointi pysyy estettynä tarkastelujakson ajan. Päättelytuki tai RFT ei korvaa SFT:tä; toinen julkaisija ei vastaa Mistral-/Meta-labraa. Oppitunti 20 luo uudelleen kaikki dokumentti-/ja kyselyvektorit sekä FAISS-indeksinsä käyttäen samaa upotusten käyttöönottoa.
- **Kuvat käyttävät erillistä käyttöönottoa ja API:a.** Oppitunnin 09 Python-ehdokkaan/TypeScript-siirrossa käytetään `gpt-image-2.5-flare` v1 Images API:n kanssa, keskitasoisella laadulla ja PNG-/base64-tulosteella, ilman päivättyä API-versiota tai vanhaa `response_format`-määritystä. Tarkka elinkaari ja reaaliaikaisen kuvatoiminnon validointi ovat edelleen estettyjä; .NET-polku ei ole validoitu.
- **Foundry Local ei ole suoraan korvaava pilvipäätepiste.** Vahvistetussa CLI 0.14.0:n tekstidiagnostiikassa käytetään `/v1/chat/completions`, ei pilven `/openai/v1/responses`. Esikatseluversion tukijakso on selvittämättä. Välimuistissa oleva Phi-tekstivastaus ei validoi upotuksia, kuvia, isännöityjä agentteja, SFT:tä, Mistralia tai Metaa. Älä koskaan sovella Azure-isännöityjen palvelujen käytöstä poistamisen päivämääriä ladattuihin painoihin.
- **Pidä paikallinen diagnostiikka rajattuna.** `19-slm/python/foundrylocal-chat.py` etsii käynnissä olevan palvelimen dynaamisen portin ja välimuistissa olevan mallin tunnuksen käynnistämättä palvelinta tai lataamatta malleja. Käytä isäntäkoneen natiiviliittymää, älä Codespacen tai säilön loopback-liittymää.

### Python-esimerkkien suorittaminen

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### TypeScript-esimerkkien suorittaminen

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Jupyter Notebookien suorittaminen

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Eri oppituntityyppien käyttäminen

- **"Opi-oppitunnit**: Keskity README.md-dokumentaatioon ja käsitteisiin
- **"Rakenna-oppitunnit**: Sisällytä toimivia koodiesimerkkejä Pythonilla ja TypeScriptillä
- Jokaisessa oppitunnissa on README.md, joka sisältää teoriaa, koodin läpikäynnin ja linkkejä videosisältöön

## Koodityyliohjeet

### Python

- Käytä `python-dotenv` ympäristömuuttujien hallintaan
- Tuo `openai` kirjasto API-yhteyksiä varten
- Käytä `pylint` linttaukseen (joissakin esimerkeissä on mukana `# pylint: disable=all` yksinkertaisuuden vuoksi)
- Noudata PEP 8:n nimeämiskäytäntöjä
- Tallenna API-tunnistetiedot tiedostoon `.env` , älä koskaan koodiin

### TypeScript

- Käytä `dotenv` pakettia ympäristömuuttujia varten
- Määritä TypeScript-asetukset tiedostossa `tsconfig.json` kullekin sovellukselle
- Käytä `openai` pakettia Azure OpenAIa ja Microsoft Foundry Modelsia varten (aseta asiakkaan kohteeksi `/openai/v1/` päätepiste). Kutsu `client.responses.create` tekstin ja funktiokutsujen esimerkeissä käyttäen `gpt-6-luna`; käytä `client.chat.completions.create` palveluntarjoajakohtaisissa malleissa sekä erikseen määritetyissä lämpötilademoissa
- Käytä `nodemon` kehitykseen automaattisella uudelleenlatauksella
- Koosta ennen suorittamista: `npm run build` sen jälkeen `npm start`

### Yleiset käytännöt

- Pidä koodiesimerkit yksinkertaisina ja opettavaisina
- Lisää kommentteja, jotka selittävät keskeisiä käsitteitä
- Kunkin oppitunnin koodin tulee olla itsenäinen ja suoritettavissa
- Käytä johdonmukaista nimeämistä: `aoai-` etuliite Azure OpenAI:lle, `oai-` OpenAI API:lle, `githubmodels-` Microsoft Foundry Modelsille (GitHub Modelsin aikakaudelta periytynyt vanha etuliite)

## Dokumentointiohjeet

### Markdown-tyyli

- Käytä kuvaavia Markdown-linkkejä: linkkiteksti hakasulkeisiin ja URL-osoite sulkeisiin
- Suhteellisten linkkien on alettava merkillä `./` tai `../`
- Kaikissa Microsoft-verkkotunnuksiin johtavissa linkeissä on oltava seuranta­tunnus: `?WT.mc_id=academic-105485-koreyst`
- Luotuun `translations/` hakemistoon johtavat linkit eivät tarvitse seurantatunnuksia, mutta kohdetiedostojen on silti oltava olemassa
- Älä käytä URL-osoitteissa maakohtaisia kielialueita (vältä esimerkiksi `/en-us/`)
- Kuvat tallennetaan hakemistoon `./images` kuvaavilla nimillä
- Käytä tiedostonimissä englannin kirjaimia, numeroita ja väliviivoja

### Käännöstuki

- Repositorio tukee yli 40:tä kieltä automatisoitujen GitHub Actions -työnkulkujen avulla
- Käännökset tallennetaan hakemistoon `translations/` -hakemistoon
- Älä lähetä osittaisia käännöksiä
- Konekäännöksiä ei hyväksytä
- Käännetyt kuvat tallennetaan hakemistoon `translated_images/` -hakemistoon

## Testaus ja validointi

### Lähetystä edeltävät tarkistukset

Tämä repositorio käyttää validointiin GitHub Actionsia. Ennen PR-pyyntöjen lähettämistä:

1. **Tarkista Markdown-linkit**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Manuaalinen testaus**:
   - Testaa Python-esimerkit: aktivoi venv ja suorita komentosarjat
   - Testaa TypeScript-esimerkit: `npm install`, `npm run build`, `npm start`
   - Varmista, että ympäristömuuttujat on määritetty oikein
   - Tarkista, että API-avaimet toimivat koodiesimerkkien kanssa

3. **Koodiesimerkit**:
   - Varmista, että kaikki koodi toimii virheittä
   - Testaa tarvittaessa sekä Azure OpenAIlla että OpenAI API:lla
   - Varmista, että esimerkit toimivat Microsoft Foundry Modelsilla, jos sitä tuetaan

### Automaattiset testit

Suorita jaetun apuohjelman testit ja tieteellisten esimerkkien regressiotarkistukset repositorion juuresta:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Tieteellisissä tarkistuksissa suoritetaan Notebook-koodia oikeilla numeerisilla kirjastoilla ja synteettisillä
palveluntarjoajavastauksilla. Niissä ei validoida mallien reaaliaikaista saatavuutta, tunnistetietoja tai
palvelun toimintaa. Pidä reaaliaikaisen palveluntarjoajan tarkistukset erillään äläkä koskaan tallenna niiden salaisuuksia repositorioon.
Mallipyyntötestit käyttävät oikeaa Python OpenAI SDK:ta vale-HTTP-siirtokerroksen kanssa;
ne validoivat pyyntöjen sarjallistamisen ja vastausten käsittelyn, eivät isännöityä päättelyä.

## Pull request -ohjeet

### Ennen lähettämistä

1. Testaa koodimuutokset sekä Pythonilla että TypeScriptillä, jos se on sovellettavissa
2. Suorita Markdown-validointi (käynnistyy automaattisesti PR-pyynnössä)
3. Varmista, että kaikissa Microsoft-URL-osoitteissa on seurantatunnukset
4. Tarkista, että suhteelliset linkit ovat kelvollisia
5. Varmista, että kuviin viitataan oikein

### PR-otsikon muoto

- Käytä kuvaavia otsikoita: `[Lesson 06] Fix Python example typo` tai `Update README for lesson 08`
- Viittaa tarvittaessa ongelmanumeroihin: `Fixes #123`

### PR-kuvaus

- Selitä, mitä muutettiin ja miksi
- Linkitä aiheeseen liittyviin ongelmiin
- Koodimuutosten yhteydessä ilmoita, mitkä esimerkit testattiin
- Käännös-PR-pyyntöjen yhteydessä sisällytä kaikki täydellisen käännöksen tiedostot

### Osallistumisvaatimukset

- Allekirjoita Microsoft CLA (tehdään automaattisesti ensimmäisen PR-pyynnön yhteydessä)
- Haarauta repositorio omalle tilillesi ennen muutosten tekemistä
- Yksi PR-pyyntö kutakin loogista muutosta kohden (älä yhdistä toisiinsa liittymättömiä korjauksia)
- Pidä PR-pyynnöt mahdollisuuksien mukaan rajattuina ja pieninä

## Yleiset työnkulut

### Uuden koodiesimerkin lisääminen

1. Siirry sopivaan oppituntihakemistoon
2. Luo esimerkki hakemistoon `python/` tai `typescript/` alihakemistoon
3. Noudata nimeämiskäytäntöä: `{provider}-{example-name}.{py|ts|js}`
4. Testaa oikeilla API-tunnistetiedoilla
5. Dokumentoi uudet ympäristömuuttujat oppitunnin README-tiedostossa

### Dokumentaation päivittäminen

1. Muokkaa oppituntihakemiston README.md-tiedostoa
2. Noudata Markdown-ohjeita (seurantatunnukset ja suhteelliset linkit)
3. GitHub Actions huolehtii käännösten päivittämisestä (älä muokkaa niitä käsin)
4. Testaa, että kaikki linkit ovat kelvollisia

### Dev Containerien käyttäminen

1. Repositorio sisältää `.devcontainer/devcontainer.json`
2. Luomisen jälkeinen komentosarja asentaa Python-riippuvuudet automaattisesti
3. Pythonin ja Jupyterin laajennukset on määritetty valmiiksi
4. Ympäristö perustuu versioon `mcr.microsoft.com/devcontainers/universal:2.13`, ja Python-ominaisuus valitsee Python 3.14.11:n

## Käyttöönotto ja julkaiseminen

Tämä on oppimisrepositorio – sillä ei ole käyttöönottoprosessia. Opetussuunnitelmaa käytetään seuraavasti:

1. **GitHub-repositorio**: Suora pääsy koodiin ja dokumentaatioon
2. **GitHub Codespaces**: Välitön kehitysympäristö, jossa on valmiiksi määritetyt asetukset
3. **Microsoft Learn**: Sisältöä voidaan julkaista virallisella oppimisalustalla
4. **docsify**: Markdownista rakennettu dokumentaatiosivusto (katso `docsifytopdf.js` ja `package.json`)

### Dokumentaatiosivuston rakentaminen

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Vianmääritys

### Yleisiä ongelmia

**Pythonin tuontivirheet**:
- Varmista, että virtuaaliympäristö on aktivoitu
- Suorita `pip install -r requirements.txt`
- Tarkista, että Pythonin versio on 3.12 tai uudempi (suositus on 3.14.11)

**TypeScript-koontivirheet**:
- Suorita `npm install` kyseisen sovelluksen hakemistossa
- Tarkista, että Node.js-versio on yhteensopiva
- Tyhjennä `node_modules` ja asenna uudelleen tarvittaessa

**API-todennusvirheet**:
- Varmista, että `.env` tiedosto on olemassa ja sen arvot ovat oikein
- Tarkista, että API-avaimet ovat kelvollisia eivätkä ole vanhentuneet
- Varmista, että päätepisteiden URL-osoitteet ovat oikein alueellasi

**Puuttuvat ympäristömuuttujat**:
- Kopioi `.env.copy` tiedostoon `.env`
- Täytä kaikki tarvittavat arvot käsittelemääsi oppituntia varten
- Käynnistä sovellus uudelleen päivityksen jälkeen `.env`

## Lisäresurssit

- [Kurssin käyttöönotto-opas](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Osallistumisohjeet](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Toimintaohjeet](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Tietoturvakäytäntö](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI -Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Kokoelma edistyneitä koodiesimerkkejä](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Projektikohtaisia huomioita

- Tämä on **opetuskäyttöön tarkoitettu tietovarasto** jonka painopiste on oppimisessa, ei tuotantokoodissa
- Esimerkit ovat tarkoituksella yksinkertaisia ja keskittyvät käsitteiden opettamiseen
- Koodin laatu on tasapainotettu opetuksen selkeyden kanssa
- Jokainen oppitunti on itsenäinen ja suoritettavissa erikseen
- Tietovarasto tukee useita API-palveluntarjoajia: Azure OpenAI, OpenAI, Microsoft Foundry Models sekä offline-palveluntarjoajia, kuten Foundry Local ja Ollama
- Sisältö on monikielistä, ja sen käännöstyönkulut ovat automatisoituja
- Discordissa on aktiivinen yhteisö, josta saa vastauksia kysymyksiin ja tukea

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->