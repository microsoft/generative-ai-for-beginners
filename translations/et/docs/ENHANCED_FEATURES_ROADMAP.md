# Täiustatud funktsioonide ja parenduste tegevuskava

Selles dokumendis kirjeldatakse Generatiivse tehisintellekti algajatele õppekava soovitatavaid täiendusi ja parendusi, mis põhinevad põhjalikul koodiülevaatusel ja valdkonna parimate tavade analüüsil.

## Kokkuvõte

Koodihoidlat on analüüsitud turvalisuse, koodikvaliteedi ja õppe tõhususe seisukohast. Selles dokumendis antakse soovitusi koheste paranduste, lähiaja täiustuste ja tulevaste täienduste kohta.

---

## 1. Turbetäiustused (Prioriteet: kriitiline)

### 1.1 Kohesed parandused (Lõpetatud)

| Probleem | Mõjutatud failid | Olek |
|-------|----------------|--------|
| Kõvakodeeritud SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Parandatud |
| Puuduv keskkonnamuutujate valideerimine | Mitu JS/TS-faili | Parandatud |
| Ebaturvalised funktsioonikutsed | `11-integrating-with-function-calling/js-githubmodels/app.js` | Parandatud |
| Failikäepidemete lekked | `08-building-search-applications/scripts/` | Parandatud |
| Päringute ajalõppude puudumine | `09-building-image-applications/python/` | Parandatud |

### 1.2 Soovitatavad täiendavad turbefunktsioonid

1. **Päringute sageduse piiramise näited**
   - Lisage näidiskood, mis näitab, kuidas API-kutsete sagedust piirata
   - Näidake eksponentsiaalse viivitusega korduskatsete mustreid

2. **API-võtmete vahetamine**
   - Lisage dokumentatsioon API-võtmete vahetamise parimate tavade kohta
   - Lisage näiteid Azure Key Vaulti või sarnaste teenuste kasutamisest

3. **Sisuturbe integreerimine**
   - Lisage näiteid Azure Content Safety API kasutamise kohta
   - Näidake sisendi/ja väljundi modereerimise mustreid

---

## 2. Koodikvaliteedi täiustused

### 2.1 Lisatud konfiguratsioonifailid

| Fail | Eesmärk |
|------|---------|
| `.eslintrc.json` | JavaScripti/TypeScripti lintimisreeglid |
| `.prettierrc` | Koodi vormindamise standardid |
| `pyproject.toml` | Pythoni tööriistade konfiguratsioon (Black, Ruff, mypy) |

### 2.2 Loodud jagatud utiliidid

Uus `shared/python/` moodul sisaldab järgmist:
- `env_utils.py` - Keskkonnamuutujate haldus
- `input_validation.py` - Sisendi valideerimine ja puhastamine
- `api_utils.py` - Turvalised API-päringute ümbrised

### 2.3 Soovitatavad koodiparandused

1. **Tüübivihjete katvus**
   - Lisage tüübivihjed kõigile Pythoni failidele
   - Lubage kõigis TS-projektides TypeScripti range režiim

2. **Dokumentatsiooni standardid**
   - Lisage kõigile Pythoni funktsioonidele docstringid
   - Lisage kõigile JavaScripti/ja TypeScripti funktsioonidele JSDoc-kommentaarid

3. **Testimisraamistik**
   - Lisage pytesti konfiguratsioon ja näidistestid _(valmis: pytesti konfiguratsioon failis `pyproject.toml`; jagatud utiliitide näidistestid failis [`tests/`](../../../tests) käivitatakse CI-s)_
   - Lisage JavaScripti jaoks Jesti konfiguratsioon/ja TypeScripti jaoks

---

## 3. Õppematerjali täiustused

### 3.1 Uued õppetundide teemad

1. **Tehisintellektirakenduste turvalisus** (Kavandatav 22. õppetund)
   - Prompt injection'i ründed ja kaitsemeetmed
   - API-võtmete haldamine
   - Sisu modereerimine
   - Päringute sageduse piiramine ja väärkasutuse ennetamine

2. **Tootmiskeskkonda juurutamine** (Kavandatav 23. õppetund)
   - Konteineriseerimine Dockeriga
   - CI/CD-konveierid
   - Seire ja logimine
   - Kulude haldus

3. **Täiustatud RAG-tehnikad** (Kavandatav 24. õppetund)
   - Hübriidotsing (märksõna- ja semantiline otsing)
   - Ümberjärjestamise strateegiad
   - Mitmemodaalne RAG
   - Hindamismõõdikud

### 3.2 Olemasolevate õppetundide täiustused

| Õppetund | Soovitatav täiustus |
|--------|------------------------|
| 06 – Teksti genereerimine | Lisage voogedastusega vastuste näiteid |
| 07 – Vestlusrakendused | Lisage vestluse mälu kasutamise mustreid |
| 08 – Otsingurakendused | Lisage vektorandmebaaside võrdlus |
| 09 – Piltide genereerimine | Lisage piltide redigeerimise/ja variatsioonide näiteid |
| 11 – Funktsioonide kutsumine | Lisage paralleelse funktsioonikutsumise näiteid |
| 15 – RAG | Lisage tükeldamisstrateegiate võrdlus |
| 17 – Tehisintellekti agendid | Lisage mitme agendi orkestreerimine |

---

## 4. API-de ajakohastamine

### 4.1 Aegunud API-mustrid (Migreerimine lõpetatud)

Kõik Pythoni ja TypeScripti **vestluse** näidised on migreeritud Chat Completions API-lt **Responses API-le** (`client.responses.create(...)` → `response.output_text`).

| Vana muster | Uus muster | Olek |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (vestlus) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Lõpetatud |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Lõpetatud |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScripti) | `openai` pakett `client.responses.create()` → `response.output_text` | Lõpetatud |
| `df.append()` (pandas) | `pd.concat()` | Lõpetatud |

> **Märkus:** Beeta- `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) jäeti 2026-08-26 kasutuselt. Microsoft Foundry Modelsi näidised kasutavad nüüd `openai` SDK-d Foundry `/openai/v1/` lõpp-punktiga: `client.responses.create()` selliste OpenAI mudelite jaoks nagu `gpt-5-mini`ja `client.chat.completions.create()` mitte-OpenAI mudelite jaoks (nt Llama) ja `temperature` demod. `AzureOpenAI()` jäetakse sihilikult alles, kui see on endiselt asjakohane (manuste ja piltide genereerimine).

### 4.2 Uued API funktsioonid, mida tutvustada

1. **Struktureeritud väljundid** (OpenAI)
   - JSON-režiim
   - Funktsioonikutsumine rangete skeemidega

2. **Nägemisvõimekus**
   - Piltide analüüs GPT-4o (visioniga)
   - Mitmemodaalsed viibad

3. **Responses API sisseehitatud tööriistad** (asendab pärandrakenduse Assistants API)
   - Kooditõlgendaja
   - Failiotsing
   - Veebiotsing ja kohandatud tööriistad

---

## 5. Taristu täiustused

### 5.1 CI/CD täiustused

Rakendatud failis [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): Pythoni lintimine/ja vormindamine (Ruff + Black) on **kohustuslik** hallatavas `shared/` utiliitide moodulis ning käivitatakse ka **soovituslikult** ülejäänud õppekava ulatuses; lisaks käivitatakse JavaScripti ja TypeScripti jaoks soovituslik ESLinti kontroll. Näitlik lähteseadistus oli järgmine:/Illustratiivne lähteseadistus oli järgmine:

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

### 5.2 Turbe skannimine

Rakendatud failis [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): CodeQL-i analüüs Pythoni ja JavaScripti/ning TypeScripti jaoks (iga push'i, tõmbetaotluse ja iganädalase ajakava alusel) ning lisaks sõltuvuste ülevaatus tõmbetaotlustes. Näitlik lähteseadistus oli järgmine:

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

## 6. Arendajakogemuse täiustused

### 6.1 DevContaineri täiustused

Rakendatud failides [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) ja [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): konteiner sisaldab nüüd Pylance'i, Blacki vormindajat, Ruffi, ESLinti, Prettierit ja Copiloti laiendusi, salvestamisel vormindamine kasutab hoidla Blacki/ja Prettieri konfiguratsiooni ning paigaldab arendustööriistad (`ruff`, `black`, `mypy`, `pytest`) nii et [koodikvaliteedi töövoogu](../../../.github/workflows/code-quality.yml) saab kohapeal korrata. Baasimage `mcr.microsoft.com/devcontainers/universal` sisaldab juba Pythonit ja Node'i, seega pole lisafunktsioone vaja. Näitlik lähteseadistus oli järgmine:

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

### 6.2 Interaktiivne mänguväljak

Kaaluge järgmise lisamist:
- Jupyteri märkmikud eeltäidetud API-võtmetega (keskkonnamuutujate kaudu)
- Gradio/Streamliti demod visuaalsetele õppijatele
- Interaktiivsed viktoriinid teadmiste hindamiseks

---

## 7. Mitme keele tugi

### 7.1 Praegune keelte katvus

| Tehnoloogia | Kaetud õppetunnid | Olek |
|------------|-----------------|--------|
| Python | Kõik | Täielik |
| TypeScript | 06-09, 11 | Osaline |
| JavaScript | 06-08, 11 | Osaline |
| .NET/C# | Mõned | Osaline |

### 7.2 Soovitatavad lisandused

1. **Go** - Tehisintellekti/ja masinõppe tööriistad koguvad populaarsust
2. **Rust** - Jõudluskriitilised rakendused
3. **Java/Kotlin** - Ettevõtterakendused

---

## 8. Jõudluse optimeerimine

### 8.1 Kooditaseme optimeerimine

1. **Asünkroonse/ootamise mustrid**
   - Lisage asünkroonseid näiteid paketttöötluse jaoks
   - Näidake samaaegseid API-kutseid

2. **Vahemällu salvestamise strateegiad**
   - Lisage embedding'ute vahemällu salvestamise näiteid
   - Näidake vastuste vahemällu salvestamise mustreid

3. **Tokenite optimeerimine**
   - Lisage tiktokeni kasutamise näiteid
   - Näidake viipade tihendamise tehnikaid

### 8.2 Kulude optimeerimise näited

Lisage näiteid, mis demonstreerivad järgmist:
- Mudeli valimine ülesande keerukuse põhjal
- Viipade koostamine tokenite tõhusaks kasutamiseks
- Paketttöötlus hulgitoimingute jaoks

---

## 9. Juurdepääsetavus ja rahvusvahelistamine

### 9.1 Tõlgete praegune olek

Kõik tõlked on **valmis** ja need loob automaatselt [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), mis loob õppekavast üle 50 keeleversiooni ning hoiab need ingliskeelse lähtetekstiga sünkroonis. Tõlgitud sisu asub kataloogis `translations/` ja lokaliseeritud pildid kataloogis `translated_images/`; saadaolevate keelte täielik loend on avaldatud hoidla README-faili alguses.

| Aspekt | Olek |
|--------|--------|
| Tõlgete katvus | Täielik — üle 50 keele, kõik õppetunnid |
| Tõlkimise meetod | Automaatne, kasutades [Azure Co-op Translatorit](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Hoitud ingliskeelse lähtetekstiga sünkroonis | Jah — luuakse automaatselt uuesti |

### 9.2 Juurdepääsetavuse täiustused

1. Lisage kõigile piltidele alternatiivtekst
2. Veenduge, et koodinäidetes oleks korrektne süntaksi esiletõstmine
3. Lisage kogu videosisule transkriptsioonid
4. Veenduge, et värvikontrast vastaks WCAG-i juhistele

---

## 10. Rakendamise prioriteedid

### 1. etapp: kohe (1.–2. nädal)
- [x] Parandage kriitilised turbeprobleemid
- [x] Lisage koodikvaliteedi konfiguratsioon
- [x] Looge jagatud utiliidid
- [x] Dokumenteerige turbejuhised

### 2. etapp: lühiajaline (3.–4. nädal)
- [x] Uuendage aegunud API-mustreid (Chat Completions → Responses API, Python + TypeScript)
- [ ] Lisage kõigile Pythoni failidele tüübivihjed (valmis hallatavas `shared/` moodulis; õppetundide näidised on jäetud lihtsaks)
- [x] Lisage CI/CD töövood koodikvaliteedi tagamiseks
- [x] Looge turbe skannimise töövoog

### 3. etapp: keskmise tähtajaga (2.–3. kuu)
- [ ] Lisage uus turbeõppetund
- [ ] Lisage tootmiskeskkonda juurutamise õppetund
- [x] Täiustage DevContaineri seadistust
- [ ] Lisage interaktiivsed demod

### 4. etapp: pikaajaline (4. kuu ja edasi)
- [ ] Lisage täiustatud RAG-i õppetund
- [ ] Laiendage keelte katvust
- [ ] Lisage põhjalik testikomplekt
- [ ] Looge sertifitseerimisprogramm

---

## Kokkuvõte

See tegevuskava pakub struktureeritud lähenemisviisi Generatiivse tehisintellekti algajatele õppekava täiustamiseks. Turbeprobleemide lahendamise, API-de ajakohastamise ja õppematerjali lisamise abil valmistab kursus õppijaid paremini ette tehisintellektirakenduste arendamiseks pärismaailmas.

Küsimuste või kaastööde korral avage GitHubi hoidlas probleem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->