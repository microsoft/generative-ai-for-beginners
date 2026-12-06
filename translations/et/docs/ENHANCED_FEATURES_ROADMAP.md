# Täiustatud funktsioonide ja paranduste teekaart

See dokument kirjeldab soovitatud täiustusi ja parandusi Generative AI for Beginners õppekavale, tuginedes põhjalikule koodi ülevaatele ja tööstusharu parimate tavade analüüsile.

## Kokkuvõte

Koodibaasi on analüüsitud turvalisuse, koodi kvaliteedi ja haridusliku efektiivsuse osas. See dokument annab soovitusi koheseks parandamiseks, lähiajal tehtavateks täiustusteks ja tulevasteks täiustusteks.

---

## 1. Turvalisuse täiustused (Prioriteet: Kriitiline)

### 1.1 Kohesed parandused (Lõpetatud)

| Probleem | Mõjutatud failid | Staatus |
|-------|----------------|--------|
| Kõvakodeeritud SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Parandatud |
| Keskkonnamuutujate valideerimise puudumine | Mitmed JS/TS failid | Parandatud |
| Ebaturvalised funktsioonikutseid | `11-integrating-with-function-calling/js-githubmodels/app.js` | Parandatud |
| Failikäitlejate lekked | `08-building-search-applications/scripts/` | Parandatud |
| Puuduvad päringu ajalõpud | `09-building-image-applications/python/` | Parandatud |

### 1.2 Soovitatud täiendavad turvafunktsioonid

1. **Kiirusepiirangu näited**
   - Lisa näitekood API kutsete kiiruse piiramiseks
   - Tutvusta eksponentsiaalse tagasilöögi mustreid

2. **API võtmete pööramine**
   - Lisa dokumentatsioon API võtmete rotatsiooni parimate tavade kohta
   - Kaasa näited Azure Key Vaulti või sarnaste teenuste kasutamisest

3. **Sisuturvalisuse integreerimine**
   - Lisa näited Azure Content Safety API kasutamisest
   - Näita sisendi/väljundi modereerimise mustreid

---

## 2. Koodi kvaliteedi parandused

### 2.1 Lisatud konfiguratsioonifailid

| Fail | Eesmärk |
|------|---------|
| `.eslintrc.json` | JavaScript/TypeScript lintimise reeglid |
| `.prettierrc` | Koodi vormistamise standardid |
| `pyproject.toml` | Pythoni tööriistade konfiguratsioon (Black, Ruff, mypy) |

### 2.2 Loodud jagatud utiliidid

Uus `shared/python/` moodul sisaldab:
- `env_utils.py` - Keskkonnamuutujate haldamine
- `input_validation.py` - Sisendi valideerimine ja sanitiseerimine
- `api_utils.py` - Turvalised API päringute mähised

### 2.3 Soovitatud koodiparandused

1. **Tüüpide vihjete katvus**
   - Lisa tüübimärgendid kõikidesse Pythoni failidesse
   - Lülita kõigis TS projektides sisse range TypeScripti režiim

2. **Dokumenteerimise standardid**
   - Lisa docstringid kõikidele Python funktsioonidele
   - Lisa JSDoc kommentaarid kõikidele JavaScript/TypeScript funktsioonidele

3. **Testimisraamistik**
   - Lisa pytest konfiguratsioon ja näidetestid _(valmis: pytest konfiguratsioon `pyproject.toml`; näitetestid jagatud utiliitide jaoks [`tests/`](../../../tests), mida CI-s jooksutatakse)_
   - Lisa Jest konfiguratsioon JavaScript/TypeScript jaoks

---

## 3. Hariduslikud täiustused

### 3.1 Uued loenguteemad

1. **Turvalisus tehisintellekti rakendustes** (Soovitatud loeng 22)
   - Prompt-süstimise rünnakud ja kaitsemeetodid
   - API võtmete haldamine
   - Sisumodereerimine
   - Kiirusepiirang ja väärkasutuse ennetamine

2. **Tootmiskeskkonna juurutamine** (Soovitatud loeng 23)
   - Konteinerite haldus Dockeriga
   - CI/CD torujuhtmed
   - Jälgimine ja logimine
   - Kulu jälgimine

3. **Täpsemad RAG meetodid** (Soovitatud loeng 24)
   - Hübriidotsing (märksõna + semantiline)
   - Taaskorraldamise strateegiad
   - Mitmemodaalne RAG
   - Hindamismeetrikud

### 3.2 Olemasolevate loengute täiustused

| Loeng | Soovitatud täiustus |
|--------|------------------------|
| 06 - Teksti genereerimine | Lisa voogedastuse vastuste näited |
| 07 - Vestlusrakendused | Lisa vestluse mälu mustrid |
| 08 - Otsingurakendused | Lisa võrdlus vektordatabaasidega |
| 09 - Pildi genereerimine | Lisa pildi redigeerimise ja variatsiooni näited |
| 11 - Funktsioonide kutsumine | Lisa paralleelsete funktsioonikõnede tugi |
| 15 - RAG | Lisa tükkide strateegiate võrdlus |
| 17 - AI Agendid | Lisa mitmeagendi korraldus |

---

## 4. API moderniseerimine

### 4.1 Mahakantud API mustrid (Migratsioon lõpetatud)

Kõik Python ja TypeScript **vestluse** näited on üle viidud Chat Completions API-st **Responses API-sse** (`client.responses.create(...)` → `response.output_text`).

| Vana Muster | Uus Muster | Staatus |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (vestlus) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Lõpetatud |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Lõpetatud |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` pakett `client.responses.create()` → `response.output_text` | Lõpetatud |
| `df.append()` (pandas) | `pd.concat()` | Lõpetatud |

> **Märkus:** Beetaversiooni `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) pensionile viidi 2026-08-26. Microsoft Foundry mudelite näited kasutavad nüüd `openai` SDK-d Foundry `/openai/v1/` lõpp-punkti vastu: `client.responses.create()` OpenAI mudelite jaoks nagu `gpt-5-mini`, ja `client.chat.completions.create()` mittek-OpenAI mudelite (nt Llama) ning `temperature` demo-de jaoks. `AzureOpenAI()` hoitakse teadlikult alles seal, kus see on endiselt kehtiv (embeddingud ja pildigeneratsioon).

### 4.2 Uued API-funktsioonid demonstreerimiseks

1. **Struktureeritud väljundid** (OpenAI)
   - JSON režiim
   - Funktsioonide kutsumine rangete skeemidega

2. **Nägemisvõimed**
   - Pildi analüüs GPT-4o (nägemine) abil
   - Mitmemodaalsed promptid

3. **Responses API sisseehitatud tööriistad** (asendab vananenud Assistants API)
   - Koodi tõlgendaja
   - Faili otsing
   - Veebi otsing ja kohandatud tööriistad

---

## 5. Taristu paranemised

### 5.1 CI/CD täiustused

Rakendatud [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): Python koodi kontroll/formaateerimine (Ruff + Black) on **sunni korras** hoitud maintenis olevas `shared/` abimoodulis ja jookseb **soovitavalt** ülejäänud õppekavas, lisaks on soovitav ESLinti kontroll JavaScript/TypeScript puhul. Illustratiivne baas oli:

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

### 5.2 Turvalisuskontroll

Rakendatud [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): CodeQL analüüs Pythonile ja JavaScript/TypeScriptile (push'i, pull request’i ja iganädalase ajakava alusel) ning sõltuvuste ülevaade pull request’idel. Illustreeriv baas oli:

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

## 6. Arendajakogemuse parendused

### 6.1 DevContaineri täiustused

Rakendatud [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) ja [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): konteiner sisaldab nüüd Pylance’i, Black vormindajat, Ruffi, ESLinti, Prettierit ja Copiloti laiendusi, võimaldab salvestamisel vormindamist repo Black/Prettier konfiguratsiooni alusel ja installeerib arendustööriistad (`ruff`, `black`, `mypy`, `pytest`), et [koodi kvaliteedi töövoog](../../../.github/workflows/code-quality.yml) saaks lokaalselt reprodutseerida. `mcr.microsoft.com/devcontainers/universal` baaspilt sisaldab juba Pythoni ja Node’i, seega lisafunktsioone pole vaja. Illustreeriv baas oli:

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

### 6.2 Interaktiivne mänguplats

Kaalu lisamist:
- Jupyter märkmikud eeltäidetud API võtmest (keskkonna kaudu)
- Gradio/Streamlit demo’d visuaalsetele õppijatele
- Interaktiivsed viktoriinid teadmiste hindamiseks

---

## 7. Mitmekeelne tugi

### 7.1 Praegune keeled katvus

| Tehnoloogia | Kaetud õppetunnid | Staatus |
|------------|-----------------|--------|
| Python | Kõik | Täielik |
| TypeScript | 06-09, 11 | Osaline |
| JavaScript | 06-08, 11 | Osaline |
| .NET/C# | Mõned | Osaline |

### 7.2 Soovitatud lisandid

1. **Go** - kasvav AI/ML tööriistade tugi
2. **Rust** - jõudlust kriitilised rakendused
3. **Java/Kotlin** - ettevõtte rakendused

---

## 8. Jõudluse optimeerimine

### 8.1 Koodi taseme optimeerimised

1. **Async/Await muster**
   - Lisa asünkroonsed näited partiitöötluseks
   - Näita samaaegseid API kõnesid

2. **Vahemällu salvestamise strateegiad**
   - Lisa manuste vahemällu salvestamise näited
   - Näita vastuse vahemällu salvestamise mustreid

3. **Tokeni optimeerimine**
   - Lisa tiktoken kasutusnäited
   - Näita prompti pakkimise tehnikaid

### 8.2 Kuluoptimeerimise näited

Lisa näited, mis näitavad:
- Mudeli valikut vastavalt ülesande keerukusele
- Prompt inseneeriat tokenite efektiivseks kasutamiseks
- Partiilise töötluse kasutamist mahulisteks operatsioonideks

---

## 9. Juurdepääsetavus ja rahvusvahelistumine

### 9.1 Praegune tõlke staatus

Kõik tõlked on **valmis** ja genereeritud automaatselt [Azure Co-op Translator’i](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) poolt, mis toodab ja hoiab 50+ keeleversiooni õppekavast sünkroonis ingliskeelse lähtega. Tõlgitud sisu asub all `translations/` ja lokaliseeritud pildid `translated_images/`; täispikk nimekiri kättesaadavatest keeltest on avaldatud repositooriumi README alguses.

| Aspekt | Staatus |
|--------|--------|
| Tõlke katvus | Täielik — 50+ keelt, kõik õppetunnid |
| Tõlkemeetod | Automatiseeritud kaudu [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Hoitud kooskõlas ingliskeelse originaaliga | Jah — automaatselt uuesti genereeritud |

### 9.2 Juurdepääsetavuse parendused

1. Lisa kõigile piltidele alt-tekst
2. Tagada koodinäidete korralik süntaksi esiletõstmine
3. Lisa videote tekstiväljatrükid kogu videomaterjalile
4. Tagada värvikontrasti vastavus WCAG juhistele

---

## 10. Rakenduse prioriteet

### Faas 1: Kohene (nädal 1-2)
- [x] Paranda kriitilised turvaaugud
- [x] Lisa koodikvaliteedi konfiguratsioon
- [x] Loo jagatud abivahendid
- [x] Dokumenteeri turva juhised

### Faas 2: Lühiajaline (nädal 3-4)
- [x] Uuenda aegunud API-mustreid (Chat Completions → Responses API, Python + TypeScript)
- [ ] Lisa tüübimärgendid kõigile Python-failidele (tehtud hooldatud `shared/` mooduli jaoks; õppekavade näited jäid lihtsaks)
- [x] Lisa CI/CD töövood koodikvaliteedile
- [x] Loo turvakontrolli töövoog

### Faas 3: Keskmise tähtajaga (kuu 2-3)
- [ ] Lisa uus turvakursus
- [ ] Lisa tootmisse juurutamise kursus
- [x] Paranda DevContainer seadistust
- [ ] Lisa interaktiivsed demo'd

### Faas 4: Pikaajaline (kuu 4+)
- [ ] Lisa täiustatud RAG-kursus
- [ ] Laienda keeltevalikut
- [ ] Lisa põhjalik testikomplekt
- [ ] Loo sertifitseerimisprogramm

---

## Kokkuvõte

See tegevusplaan annab struktureeritud lähenemise Generative AI for Beginners õppekava parandamiseks. Turvaaukude käsitlemise, API-de moderniseerimise ja haridusliku sisu lisamise kaudu valmistab kursus õppijaid paremini ette pärismaailma AI-rakenduste arenduseks.

Küsimuste või panuste korral palun ava probleem GitHubi hoidlas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->