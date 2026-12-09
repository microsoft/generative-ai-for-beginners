# Ominaisuuksien ja parannusten etenemissuunnitelma

Tässä dokumentissa esitellään Generative AI for Beginners -opintokokonaisuuteen suositeltuja parannuksia, jotka perustuvat kattavaan koodikatselmointiin ja alan parhaiden käytäntöjen analyysiin.

## Tiivistelmä

Koodikanta on analysoitu tietoturvan, koodin laadun ja opetuksellisen vaikuttavuuden näkökulmista. Tässä dokumentissa annetaan suosituksia välittömistä korjauksista, lähiajan parannuksista ja tulevista kehityskohteista.

---

## 1. Tietoturvan parannukset (prioriteetti: kriittinen)

### 1.1 Välittömät korjaukset (valmiit)

| Ongelma | Tiedostot, joita ongelma koskee | Tila |
|-------|----------------|--------|
| Kovakoodattu SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Korjattu |
| Ympäristömuuttujien validointi puuttuu | Useita JS/TS-tiedostoja | Korjattu |
| Turvattomat funktiokutsut | `11-integrating-with-function-calling/js-githubmodels/app.js` | Korjattu |
| Tiedostokahvojen vuodot | `08-building-search-applications/scripts/` | Korjattu |
| Pyyntöjen aikakatkaisut puuttuvat | `09-building-image-applications/python/` | Korjattu |

### 1.2 Suositellut lisätietoturvaominaisuudet

1. **Esimerkkejä kutsumäärän rajoittamisesta**
   - Lisää esimerkkikoodia, joka näyttää, miten API-kutsujen määrää rajoitetaan
   - Havainnollista eksponentiaalisesti kasvavan uudelleenyritysviiveen malleja

2. **API-avainten kierrätys**
   - Lisää dokumentaatiota API-avainten kierrätyksen parhaista käytännöistä
   - Sisällytä esimerkkejä Azure Key Vaultin tai vastaavien palveluiden käytöstä

3. **Sisältöturvallisuuden integrointi**
   - Lisää esimerkkejä Azure Content Safety API:n käytöstä
   - Havainnollista syötteiden ja tulosteiden moderointimalleja

---

## 2. Koodin laadun parannukset

### 2.1 Lisätyt asetustiedostot

| Tiedosto | Tarkoitus |
|------|---------|
| `.eslintrc.json` | JavaScriptin/TypeScriptin linttaussäännöt |
| `.prettierrc` | Koodin muotoilustandardit |
| `pyproject.toml` | Python-työkalujen asetukset (Black, Ruff, mypy) |

### 2.2 Luodut yhteiset apuohjelmat

Uusi `shared/python/`-moduuli, joka sisältää:
- `env_utils.py` - Ympäristömuuttujien käsittely
- `input_validation.py` - Syötteiden validointi ja puhdistus
- `api_utils.py` - Turvalliset API-pyyntöjen käärefunktiot

### 2.3 Suositellut koodin parannukset

1. **Tyyppivihjeiden kattavuus**
   - Lisää tyyppivihjeet kaikkiin Python-tiedostoihin
   - Ota TypeScriptin tiukka tila käyttöön kaikissa TS-projekteissa

2. **Dokumentointistandardit**
   - Lisää dokumentointimerkkijonot kaikkiin Python-funktioihin
   - Lisää JSDoc-kommentit kaikkiin JavaScript/TypeScript-funktioihin

3. **Testauskehys**
   - Lisää pytest-asetukset ja esimerkkitestit _(tehty: pytest-asetukset tiedostossa `pyproject.toml`; yhteisten apuohjelmien esimerkkitestit kohdassa [`tests/`](../../../tests) suoritetaan CI:ssä)_
   - Lisää Jest-asetukset JavaScriptille/TypeScriptille

---

## 3. Opetukselliset parannukset

### 3.1 Uudet oppituntien aiheet

1. **Tekoälysovellusten tietoturva** (ehdotettu oppitunti 22)
   - Kehoteinjektiohyökkäykset ja niiltä puolustautuminen
   - API-avainten hallinta
   - Sisällön moderointi
   - Kutsumäärän rajoittaminen ja väärinkäytösten ehkäisy

2. **Tuotantokäyttöönotto** (ehdotettu oppitunti 23)
   - Kontitus Dockerilla
   - CI/CD-putket
   - Valvonta ja lokitus
   - Kustannusten hallinta

3. **Edistyneet RAG-tekniikat** (ehdotettu oppitunti 24)
   - Hybridihaku (avainsana + semanttinen)
   - Uudelleenjärjestelystrategiat
   - Multimodaalinen RAG
   - Arviointimittarit

### 3.2 Nykyisten oppituntien parannukset

| Oppitunti | Suositeltu parannus |
|--------|------------------------|
| 06 - Tekstin generointi | Lisää esimerkkejä suoratoistetuista vastauksista |
| 07 - Chat-sovellukset | Lisää keskustelumuistin toteutusmalleja |
| 08 - Hakusovellukset | Lisää vektoritietokantojen vertailu |
| 09 - Kuvien generointi | Lisää esimerkkejä kuvien muokkauksesta ja variaatioista |
| 11 - Funktiokutsut | Lisää rinnakkaiset funktiokutsut |
| 15 - RAG | Lisää paloittelustrategioiden vertailu |
| 17 - Tekoälyagentit | Lisää usean agentin orkestrointi |

---

## 4. API-rajapintojen modernisointi

### 4.1 Vanhentuneet API-mallit (siirto valmis)

Kaikki Pythonin ja TypeScriptin **chat**-esimerkit on siirretty Chat Completions API:sta **Responses API:in** (`client.responses.create(...)` → `response.output_text`).

| Vanha malli | Uusi malli | Tila |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Valmis |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Valmis |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai`-paketti `client.responses.create()` → `response.output_text` | Valmis |
| `df.append()` (pandas) | `pd.concat()` | Valmis |

> **Huomautus:** Beta-vaiheen `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) poistettiin käytöstä 2026-08-26. Microsoft Foundry Models -esimerkit käyttävät nyt `openai` SDK:ta Foundryn `/openai/v1/`-päätepisteen kanssa: `client.responses.create()` OpenAI-malleille kuten `gpt-5-mini` sekä `client.chat.completions.create()` muille kuin OpenAI-malleille (esim. Llama) ja `temperature`-demoille. `AzureOpenAI()` säilytetään tarkoituksellisesti siellä, missä se on edelleen käyttökelpoinen (upotukset ja kuvien generointi).

### 4.2 Havainnollistettavat uudet API-ominaisuudet

1. **Rakenteiset tulosteet** (OpenAI)
   - JSON-tila
   - Funktiokutsut tiukkojen skeemojen kanssa

2. **Kuvantunnistusominaisuudet**
   - Kuva-analyysi GPT-4o:lla (vision)
   - Multimodaaliset kehotteet

3. **Responses API:n sisäänrakennetut työkalut** (korvaa vanhan Assistants API:n)
   - Kooditulkki
   - Tiedostohaku
   - Verkkohaku ja mukautetut työkalut

---

## 5. Infrastruktuurin parannukset

### 5.1 CI/CD-parannukset

Toteutettu kohdassa [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): Pythonin linttaus ja muotoilu (Ruff + Black) ovat **pakollisia** ylläpidetylle `shared/`-apuohjelmamoduulille ja **suositusluonteisia** muualla opintokokonaisuudessa, minkä lisäksi JavaScriptille/TypeScriptille suoritetaan suositusluonteinen ESLint-tarkistus. Havainnollistava lähtökohta oli:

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

### 5.2 Tietoturvaskannaus

Toteutettu kohdassa [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): CodeQL-analyysi Pythonille ja JavaScriptille/TypeScriptille (push- ja pull request -tapahtumissa sekä viikoittain) sekä riippuvuuksien tarkistus pull request -pyynnöissä. Havainnollistava lähtökohta oli:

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

Toteutettu kohdissa [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) ja [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): kontti sisältää nyt Pylance-, Black-muotoilu-, Ruff-, ESLint-, Prettier- ja Copilot-laajennukset, ottaa käyttöön tallennuksen yhteydessä tehtävän muotoilun tietovaraston Black/Prettier-asetusten mukaisesti ja asentaa kehittäjätyökalut (`ruff`, `black`, `mypy`, `pytest`), jotta [koodin laadun työnkulku](../../../.github/workflows/code-quality.yml) voidaan suorittaa paikallisesti. `mcr.microsoft.com/devcontainers/universal`-peruslevykuva sisältää jo Pythonin ja Noden, joten lisäominaisuuksia ei tarvita. Havainnollistava lähtökohta oli:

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

### 6.2 Interaktiivinen kokeiluympäristö

Harkitse seuraavien lisäämistä:
- Jupyter-muistikirjat, joissa API-avaimet on täytetty valmiiksi (ympäristöstä)
- Gradio/Streamlit-demot visuaalisille oppijoille
- Interaktiiviset tietovisat osaamisen arviointiin

---

## 7. Usean ohjelmointikielen tuki

### 7.1 Nykyinen kielikattavuus

| Teknologia | Katetut oppitunnit | Tila |
|------------|-----------------|--------|
| Python | Kaikki | Kattava |
| TypeScript | 06-09, 11 | Osittainen |
| JavaScript | 06-08, 11 | Osittainen |
| .NET/C# | Jotkin | Osittainen |

### 7.2 Suositellut lisäykset

1. **Go** - Yleistyy tekoäly- ja koneoppimistyökaluissa
2. **Rust** - Suorituskykykriittiset sovellukset
3. **Java/Kotlin** - Yrityssovellukset

---

## 8. Suorituskyvyn optimointi

### 8.1 Kooditason optimoinnit

1. **Async/Await-mallit**
   - Lisää asynkronisia esimerkkejä eräkäsittelystä
   - Havainnollista samanaikaisia API-kutsuja

2. **Välimuististrategiat**
   - Lisää esimerkkejä upotusten välimuistitallennuksesta
   - Havainnollista vastausten välimuistitallennuksen malleja

3. **Tokenien käytön optimointi**
   - Lisää tiktokenin käyttöesimerkkejä
   - Havainnollista kehotteiden tiivistämistekniikoita

### 8.2 Esimerkkejä kustannusten optimoinnista

Lisää esimerkkejä, jotka havainnollistavat:
- Mallin valintaa tehtävän monimutkaisuuden perusteella
- Kehotesuunnittelua tokenien tehokasta käyttöä varten
- Eräkäsittelyä suurille työmäärille

---

## 9. Saavutettavuus ja kansainvälistäminen

### 9.1 Käännösten nykytila

Kaikki käännökset ovat **valmiita** ja automaattisesti [Azure Co-op Translatorin](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) tuottamia. Se tuottaa opintokokonaisuudesta yli 50 kieliversiota ja pitää ne synkronoituina englanninkielisen lähteen kanssa. Käännetty sisältö sijaitsee kohdassa `translations/` ja lokalisoidut kuvat kohdassa `translated_images/`; täydellinen luettelo saatavilla olevista kielistä on julkaistu tietovaraston README-tiedoston alussa.

| Osa-alue | Tila |
|--------|--------|
| Käännösten kattavuus | Täydellinen — yli 50 kieltä, kaikki oppitunnit |
| Käännösmenetelmä | Automaattinen, [Azure Co-op Translatorilla](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Synkronoitu englanninkielisen lähteen kanssa | Kyllä — luodaan uudelleen automaattisesti |

### 9.2 Saavutettavuuden parannukset

1. Lisää vaihtoehtoinen teksti kaikkiin kuviin
2. Varmista, että koodiesimerkeissä on asianmukainen syntaksin korostus
3. Lisää tekstivastineet kaikkeen videosisältöön
4. Varmista, että värikontrasti täyttää WCAG-ohjeistuksen vaatimukset

---

## 10. Toteutuksen priorisointi

### Vaihe 1: Välitön (viikot 1-2)
- [x] Korjaa kriittiset tietoturvaongelmat
- [x] Lisää koodin laadun asetukset
- [x] Luo yhteiset apuohjelmat
- [x] Dokumentoi tietoturvaohjeet

### Vaihe 2: Lyhyt aikaväli (viikot 3-4)
- [x] Päivitä vanhentuneet API-mallit (Chat Completions → Responses API, Python + TypeScript)
- [ ] Lisää tyyppivihjeet kaikkiin Python-tiedostoihin (tehty ylläpidetylle `shared/`-moduulille; oppituntien esimerkit pidetty yksinkertaisina)
- [x] Lisää CI/CD-työnkulut koodin laadun tarkistamiseen
- [x] Luo tietoturvaskannauksen työnkulku

### Vaihe 3: Keskipitkä aikaväli (kuukaudet 2-3)
- [ ] Lisää uusi tietoturvaoppitunti
- [ ] Lisää tuotantokäyttöönottoa käsittelevä oppitunti
- [x] Paranna DevContainer-asetuksia
- [ ] Lisää interaktiivisia demoja

### Vaihe 4: Pitkä aikaväli (kuukaudesta 4 alkaen)
- [ ] Lisää edistynyt RAG-oppitunti
- [ ] Laajenna ohjelmointikielten kattavuutta
- [ ] Lisää kattava testikokoelma
- [ ] Luo sertifiointiohjelma

---

## Yhteenveto

Tämä etenemissuunnitelma tarjoaa jäsennellyn lähestymistavan Generative AI for Beginners -opintokokonaisuuden parantamiseen. Tietoturvaongelmien ratkaiseminen, API-rajapintojen modernisointi ja opetussisällön lisääminen valmistavat opiskelijoita paremmin tekoälysovellusten kehittämiseen käytännössä.

Jos sinulla on kysyttävää tai haluat osallistua kehitykseen, avaa issue GitHub-tietovarastossa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->