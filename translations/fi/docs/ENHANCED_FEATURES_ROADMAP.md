# Parannettujen ominaisuuksien ja kehitystoimien tiekartta

Tässä asiakirjassa esitetään suositeltuja parannuksia Generative AI for Beginners -opetussuunnitelmaan. Suositukset perustuvat kattavaan koodikatselmukseen ja alan parhaiden käytäntöjen analyysiin.

## Yhteenveto

Koodikantaa on analysoitu tietoturvan, koodin laadun ja opetuksen vaikuttavuuden näkökulmista. Tässä asiakirjassa annetaan suosituksia välittömistä korjauksista, lähiajan parannuksista ja tulevista kehitystoimista.

---

## 1. Tietoturvan parannukset (Prioriteetti: kriittinen)

### 1.1 Välittömät korjaukset (Valmis)

| Ongelma | Vaikutuksen alaiset tiedostot | Tila |
|-------|----------------|--------|
| Kovakoodattu SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Korjattu |
| Ympäristömuuttujien tarkistus puuttuu | Useita JS-/TS-tiedostoja | Korjattu |
| Turvattomat funktiokutsut | `11-integrating-with-function-calling/js-githubmodels/app.js` | Korjattu |
| Tiedostokahvojen vuodot | `08-building-search-applications/scripts/` | Korjattu |
| Pyyntöjen aikakatkaisut puuttuvat | `09-building-image-applications/python/` | Korjattu |

### 1.2 Muita suositeltuja tietoturvaominaisuuksia

1. **Nopeusrajoitusesimerkit**
   - Lisää esimerkkikoodia, joka näyttää, miten API-kutsuille toteutetaan nopeusrajoitus
   - Esittele eksponentiaalisen viiveen malleja

2. **API-avainten kierrätys**
   - Lisää dokumentaatiota API-avainten kierrätyksen parhaista käytännöistä
   - Lisää esimerkkejä Azure Key Vaultin tai vastaavien palvelujen käytöstä

3. **Sisällön turvallisuuden integrointi**
   - Lisää esimerkkejä Azure Content Safety API:n käytöstä
   - Esittele syötteen/ja tulosteen moderointimalleja

---

## 2. Koodin laadun parannukset

### 2.1 Lisätyt määritystiedostot

| Tiedosto | Tarkoitus |
|------|---------|
| `.eslintrc.json` | JavaScriptin/TypeScriptin linttaussäännöt |
| `.prettierrc` | Koodin muotoilustandardit |
| `pyproject.toml` | Pythonin työkalujen määritys (Black, Ruff, mypy) |

### 2.2 Luodut jaetut apuohjelmat

Uusi `shared/python/` moduuli, joka sisältää:
- `env_utils.py` Ympäristömuuttujien käsittely
- `input_validation.py` Syötteen validointi ja puhdistus
- `api_utils.py` Turvalliset API-pyyntöjen kääreet

### 2.3 Suositellut koodiparannukset

1. **Tyyppivihjeiden kattavuus**
   - Lisää tyyppivihjeet kaikkiin Python-tiedostoihin
   - Ota tiukka TypeScript-tila käyttöön kaikissa TS-projekteissa

2. **Dokumentointistandardit**
   - Lisää docstring-kuvaukset kaikkiin Python-funktioihin
   - Lisää JSDoc-kommentit kaikkiin JavaScript-/ja TypeScript-funktioihin

3. **Testauskehys**
   - Lisää pytest-määritys ja esimerkkitestit _(valmis: pytest-määritys tiedostossa `pyproject.toml`; esimerkkitestit jaetuille apuohjelmille tiedostossa [`tests/`](../../../tests) suoritetaan CI:ssä)_
   - Lisää Jest-määritys JavaScript-/ja TypeScript-koodille

---

## 3. Opetuksen parannukset

### 3.1 Uudet oppituntiaiheet

1. **Tietoturva tekoälysovelluksissa** (Ehdotettu oppitunti 22)
   - Prompt-injektiot ja niiltä suojautuminen
   - API-avainten hallinta
   - Sisällön moderointi
   - Nopeusrajoitus ja väärinkäytön estäminen

2. **Tuotantoon käyttöönotto** (Ehdotettu oppitunti 23)
   - Konttien käyttö Dockerilla
   - CI-/CD-putket
   - Valvonta ja lokitus
   - Kustannusten hallinta

3. **Edistyneet RAG-tekniikat** (Ehdotettu oppitunti 24)
   - Hybridihaku (avainsana- ja semanttinen haku)
   - Tulosten uudelleenjärjestämisen strategiat
   - Monimuotoinen RAG
   - Arviointimittarit

### 3.2 Olemassa olevien oppituntien parannukset

| Oppitunti | Suositeltu parannus |
|--------|------------------------|
| 06 – Tekstin generointi | Lisää esimerkkejä virtautetuista vastauksista |
| 07 – Keskustelusovellukset | Lisää malleja keskustelumuistin toteuttamiseen |
| 08 – Hakusovellukset | Lisää vektoritietokantojen vertailu |
| 09 – Kuvien generointi | Lisää kuvien muokkaus-/ja muunnelmaesimerkkejä |
| 11 – Funktiokutsut | Lisää rinnakkaisia funktiokutsuja |
| 15 – RAG | Lisää lohkomisstrategioiden vertailu |
| 17 – Tekoälyagentit | Lisää usean agentin orkestrointi |

---

## 4. API-rajapintojen uudistaminen

### 4.1 Vanhentuneet API-mallit (Siirto valmis)

Kaikki Python- ja TypeScript- **chat-** esimerkit on siirretty Chat Completions API:sta **Responses API:in** (`client.responses.create(...)` → `response.output_text`).

| Vanha malli | Uusi malli | Tila |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Valmis |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Valmis |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` paketti `client.responses.create()` → `response.output_text` | Valmis |
| `df.append()` (pandas) | `pd.concat()` | Valmis |

> **Huomautus:** Beeta- `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) poistui käytöstä 2026-08-26. Microsoft Foundry Models -esimerkeissä käytetään nyt `openai` SDK:ta Foundry- `/openai/v1/` päätepisteessä: `client.responses.create()` OpenAI-malleille, kuten `gpt-5-mini`, ja `client.chat.completions.create()` muille kuin OpenAI-malleille (esim. Llama) sekä `temperature` demonstraatiossa. `AzureOpenAI()` säilytetään tarkoituksella siellä, missä se on edelleen kelvollinen (upotuksille ja kuvien generoinnille).

### 4.2 Uudet API-ominaisuudet esiteltäviksi

1. **Jäsennellyt tulosteet** (OpenAI)
   - JSON-tila
   - Funktiokutsut tiukoilla skeemoilla

2. **Näkökykyominaisuudet**
   - Kuva-analyysi GPT-4o:lla (Vision)
   - Monimuotoiset kehotteet

3. **Responses API:n sisäänrakennetut työkalut** (korvaa vanhan Assistants API:n)
   - Koodin tulkitsin
   - Tiedostohaku
   - Verkkohaku ja mukautetut työkalut

---

## 5. Infrastruktuurin parannukset

### 5.1 CI-/CD-parannukset

Toteutettu tiedostossa [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): Pythonin linttaus/ja muotoilu (Ruff + Black) on **pakollinen** ylläpidetyssä `shared/` apuohjelmamoduulissa ja suoritetaan **ohjeellisena** koko muun opetussuunnitelman osalta. Lisäksi JavaScript- ja TypeScript-koodille suoritetaan ohjeellinen ESLint-tarkistus. Havainnollistava lähtötaso oli:/Esimerkinomainen lähtötaso oli:

```yaml
# .github/workflows/code-quality.yml
name: Code Quality

on: [push, pull_request]

jobs:
  python-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.10'
      - run: pip install ruff black mypy
      - run: ruff check .
      - run: black --check .

  js-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - run: npx eslint .
```

### 5.2 Tietoturvan tarkistus

Toteutettu tiedostossa [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): CodeQL-analyysi Python- ja JavaScript-/sekä TypeScript-koodille (push-tapahtumien, pull requestien ja viikoittaisen aikataulun yhteydessä) sekä riippuvuuksien tarkistus pull requesteissa. Havainnollistava lähtötaso oli:

```yaml
# .github/workflows/security.yml
name: Security Scan

on: [push, pull_request]

jobs:
  codeql:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: github/codeql-action/init@v3
        with:
          languages: javascript, python
      - uses: github/codeql-action/analyze@v3

  dependency-review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/dependency-review-action@v4
```

---

## 6. Kehittäjäkokemuksen parannukset

### 6.1 DevContainer-parannukset

Toteutettu tiedostoissa [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) ja [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): kontti sisältää nyt Pylance-, Black-muotoilu-, Ruff-, ESLint-, Prettier- ja Copilot-laajennukset, ottaa käyttöön tallennuksen yhteydessä tehtävän muotoilun, joka käyttää repositorion Black-/ja Prettier-määrityksiä, ja asentaa kehittäjän työkalut (`ruff`, `black`, `mypy`, `pytest`) jotta [koodin laadun työnkulku](../../../.github/workflows/code-quality.yml) voidaan toistaa paikallisesti. Perusnäköistiedosto `mcr.microsoft.com/devcontainers/universal` sisältää jo Pythonin ja Noden, joten lisäominaisuuksia ei tarvita. Havainnollistava lähtötaso oli:

```json
{
  "name": "Generative AI for Beginners",
  "image": "mcr.microsoft.com/devcontainers/universal:2",
  "features": {
    "ghcr.io/devcontainers/features/python:1": {
      "version": "3.11"
    },
    "ghcr.io/devcontainers/features/node:1": {
      "version": "20"
    }
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python",
        "ms-python.vscode-pylance",
        "ms-toolsai.jupyter",
        "dbaeumer.vscode-eslint",
        "esbenp.prettier-vscode",
        "github.copilot"
      ],
      "settings": {
        "python.formatting.provider": "black",
        "editor.formatOnSave": true
      }
    }
  },
  "postCreateCommand": "pip install -e .[dev] && npm install"
}
```

### 6.2 Interaktiivinen leikkikenttä

Harkitse seuraavien lisäämistä:
- Jupyter-muistikirjat, joissa API-avaimet on täytetty valmiiksi (ympäristömuuttujien kautta)
- Gradio-/ja Streamlit-demoja visuaalisesti oppiville
- Interaktiivisia tietokilpailuja osaamisen arviointiin

---

## 7. Monikielisyys

### 7.1 Nykyinen kielikattavuus

| Teknologia | Oppitunnit katettu | Tila |
|------------|-----------------|--------|
| Python | Kaikki | Valmis |
| TypeScript | 06-09, 11 | Osittainen |
| JavaScript | 06-08, 11 | Osittainen |
| .NET/C# | Joitakin | Osittainen |

### 7.2 Suositellut lisäykset

1. **Go** – Tekoäly- ja/ML-työkalujen kasvava käyttö
2. **Rust** – Suorituskykykriittiset sovellukset
3. **Java/Kotlin** – Yrityssovellukset

---

## 8. Suorituskyvyn optimoinnit

### 8.1 Kooditason optimoinnit

1. **Asynkronointi- ja/await-mallit**
   - Lisää asynkronisia esimerkkejä eräkäsittelyyn
   - Esittele samanaikaisia API-kutsuja

2. **Välimuististrategiat**
   - Lisää esimerkkejä upotusten välimuistiin tallentamisesta
   - Esittele vastausten välimuistiin tallentamisen malleja

3. **Tokenien optimointi**
   - Lisää esimerkkejä tiktokenin käytöstä
   - Esittele kehotteiden pakkaustekniikoita

### 8.2 Esimerkkejä kustannusten optimoinnista

Lisää esimerkkejä seuraavista:
- Mallin valinta tehtävän monimutkaisuuden perusteella
- Kehotteiden suunnittelu tokenien käytön tehostamiseksi
- Eräkäsittely suurille operaatiomäärille

---

## 9. Esteettömyys ja kansainvälistäminen

### 9.1 Käännösten nykytila

Kaikki käännökset ovat **valmiita** ja ne luodaan automaattisesti [Azure Co-op Translatorilla](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), joka tuottaa yli 50 kieliversiota opetussuunnitelmasta ja pitää ne synkronoituina englanninkielisen lähteen kanssa. Käännetty sisältö sijaitsee hakemistossa `translations/` ja lokalisoidut kuvat hakemistossa `translated_images/`; saatavilla olevien kielten täydellinen luettelo on julkaistu repositorion README-tiedoston alussa.

| Osa-alue | Tila |
|--------|--------|
| Käännösten kattavuus | Valmis – yli 50 kieltä, kaikki oppitunnit |
| Käännösmenetelmä | Automaattinen, käytössä [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Synkronoitu englanninkielisen lähteen kanssa | Kyllä – luodaan uudelleen automaattisesti |

### 9.2 Esteettömyyden parannukset

1. Lisää vaihtoehtoinen teksti kaikkiin kuviin
2. Varmista, että koodiesimerkeissä on asianmukainen syntaksin korostus
3. Lisää tekstitykset kaikkiin videosisältöihin
4. Varmista, että värikontrasti täyttää WCAG-ohjeet

---

## 10. Toteutuksen prioriteetit

### Vaihe 1: Välittömät toimet (Viikot 1–2)
- [x] Korjaa kriittiset tietoturvaongelmat
- [x] Lisää koodin laadun määritykset
- [x] Luo jaetut apuohjelmat
- [x] Dokumentoi tietoturvaohjeet

### Vaihe 2: Lyhyen aikavälin toimet (Viikot 3–4)
- [x] Päivitä vanhentuneet API-mallit (Chat Completions → Responses API, Python + TypeScript)
- [ ] Lisää tyyppivihjeet kaikkiin Python-tiedostoihin (valmis ylläpidetyssä `shared/` moduulissa; oppituntien esimerkit pidetty yksinkertaisina)
- [x] Lisää CI-/ja CD-työnkulut koodin laadun varmistamiseksi
- [x] Luo tietoturvan tarkistustyönkulku

### Vaihe 3: Keskipitkän aikavälin toimet (Kuukaudet 2–3)
- [ ] Lisää uusi tietoturvaoppitunti
- [ ] Lisää tuotantoon käyttöönottoa käsittelevä oppitunti
- [x] Paranna DevContainer-määrityksiä
- [ ] Lisää interaktiivisia demoja

### Vaihe 4: Pitkän aikavälin toimet (Kuukausi 4 ja sen jälkeen)
- [ ] Lisää edistynyt RAG-oppitunti
- [ ] Laajenna kielikattavuutta
- [ ] Lisää kattava testikokonaisuus
- [ ] Luo sertifiointiohjelma

---

## Yhteenveto

Tässä tiekartassa esitetään jäsennelty tapa parantaa Generative AI for Beginners -opetussuunnitelmaa. Tietoturvaongelmiin puuttuminen, API-rajapintojen uudistaminen ja opetussisällön lisääminen valmistavat opiskelijoita paremmin tosielämän tekoälysovellusten kehittämiseen.

Jos sinulla on kysyttävää tai haluat osallistua, avaa issue GitHub-repositorioon.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->