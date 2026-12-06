# Plan za napredne značajke i poboljšanja

Ovaj dokument opisuje preporučena poboljšanja i nadogradnje kurikuluma Generativna umjetna inteligencija za početnike, na temelju sveobuhvatnog pregleda koda i analize najboljih praksi u industriji.

## Sažetak

Baza koda analizirana je s obzirom na sigurnost, kvalitetu koda i učinkovitost učenja. Ovaj dokument sadrži preporuke za hitne popravke, kratkoročna poboljšanja i buduće nadogradnje.

---

## 1. Sigurnosna poboljšanja (prioritet: kritično)

### 1.1 Hitni popravci (dovršeno)

| Problem | Pogođene datoteke | Status |
|-------|----------------|--------|
| Tvrdo kodirani SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Riješeno |
| Nedostaje provjera env varijabli | Više JS/TS datoteka | Riješeno |
| Nesigurni pozivi funkcija | `11-integrating-with-function-calling/js-githubmodels/app.js` | Riješeno |
| Propuštanje rukovatelja datotekama | `08-building-search-applications/scripts/` | Riješeno |
| Nedostaju vremenska ograničenja zahtjeva | `09-building-image-applications/python/` | Riješeno |

### 1.2 Preporučene dodatne sigurnosne značajke

1. **Primjeri ograničavanja stope zahtjeva**
   - Dodati primjer koda koji prikazuje kako implementirati ograničavanje stope zahtjeva za API pozive
   - Prikazati obrasce eksponencijalnog povlačenja

2. **Rotacija API ključeva**
   - Dodati dokumentaciju o najboljim praksama za rotaciju API ključeva
   - Uključiti primjere upotrebe Azure Key Vaulta ili sličnih usluga

3. **Integracija sigurnosti sadržaja**
   - Dodati primjere upotrebe API-ja Azure Content Safety
   - Prikazati obrasce moderiranja ulaznih i izlaznih podataka

---

## 2. Poboljšanja kvalitete koda

### 2.1 Dodane konfiguracijske datoteke

| Datoteka | Svrha |
|------|---------|
| `.eslintrc.json` | Pravila lintiranja za JavaScript/TypeScript |
| `.prettierrc` | Standardi oblikovanja koda |
| `pyproject.toml` | Konfiguracija alata za Python (Black, Ruff, mypy) |

### 2.2 Stvoreni zajednički uslužni programi

Novi modul `shared/python/` sadrži:
- `env_utils.py` - Rukovanje varijablama okruženja
- `input_validation.py` - Provjera valjanosti i sanitizacija ulaznih podataka
- `api_utils.py` - Sigurni omotači za API zahtjeve

### 2.3 Preporučena poboljšanja koda

1. **Pokrivenost tipskim naznakama**
   - Dodati tipske naznake u sve Python datoteke
   - Omogućiti strogi način rada TypeScripta u svim TS projektima

2. **Standardi dokumentacije**
   - Dodati docstringove svim Python funkcijama
   - Dodati JSDoc komentare svim JavaScript/TypeScript funkcijama

3. **Okvir za testiranje**
   - Dodati konfiguraciju pytesta i primjere testova _(dovršeno: konfiguracija pytesta u `pyproject.toml`; primjeri testova za zajedničke uslužne programe u [`tests/`](../../../tests) pokreću se u CI-ju)_
   - Dodati konfiguraciju Jest za JavaScript/TypeScript

---

## 3. Obrazovna poboljšanja

### 3.1 Nove teme lekcija

1. **Sigurnost u aplikacijama umjetne inteligencije** (predložena lekcija 22)
   - Napadi ubrizgavanjem upita i obrana od njih
   - Upravljanje API ključevima
   - Moderiranje sadržaja
   - Ograničavanje stope zahtjeva i sprječavanje zloupotrebe

2. **Implementacija u produkciji** (predložena lekcija 23)
   - Kontejnerizacija pomoću Dockera
   - CI/CD cjevovodi
   - Nadzor i zapisivanje
   - Upravljanje troškovima

3. **Napredne tehnike RAG-a** (predložena lekcija 24)
   - Hibridno pretraživanje (ključne riječi + semantičko)
   - Strategije ponovnog rangiranja
   - Multimodalni RAG
   - Mjerni pokazatelji evaluacije

### 3.2 Poboljšanja postojećih lekcija

| Lekcija | Preporučeno poboljšanje |
|--------|------------------------|
| 06 - Generiranje teksta | Dodati primjere odgovora u toku |
| 07 - Aplikacije za razgovor | Dodati obrasce memorije razgovora |
| 08 - Aplikacije za pretraživanje | Dodati usporedbu vektorskih baza podataka |
| 09 - Generiranje slika | Dodati primjere uređivanja/varijacija slika |
| 11 - Pozivanje funkcija | Dodati paralelno pozivanje funkcija |
| 15 - RAG | Dodati usporedbu strategija razdvajanja u odsječke |
| 17 - AI agenti | Dodati orkestraciju više agenata |

---

## 4. Modernizacija API-ja

### 4.1 Zastarjeli obrasci API-ja (migracija dovršena)

Svi Python i TypeScript primjeri za **razgovor** migrirani su s API-ja Chat Completions na **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Stari obrazac | Novi obrazac | Status |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (razgovor) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Dovršeno |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Dovršeno |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | paket `openai` `client.responses.create()` → `response.output_text` | Dovršeno |
| `df.append()` (pandas) | `pd.concat()` | Dovršeno |

> **Napomena:** Beta SDK `azure-ai-inference` / `@azure-rest/ai-inference` (`client.complete()`) povučen je 2026-08-26. Primjeri za Microsoft Foundry Models sada upotrebljavaju SDK `openai` s krajnjom točkom Foundry `/openai/v1/`: `client.responses.create()` za modele OpenAI kao što je `gpt-5-mini` i `client.chat.completions.create()` za modele koji nisu OpenAI (npr. Llama) te demonstracije `temperature`. `AzureOpenAI()` namjerno je zadržan ondje gdje je i dalje valjan (ugradnje i generiranje slika).

### 4.2 Nove značajke API-ja za prikaz

1. **Strukturirani izlazi** (OpenAI)
   - Način rada JSON
   - Pozivanje funkcija sa strogim shemama

2. **Mogućnosti vizualne obrade**
   - Analiza slika pomoću GPT-4o (vizualna obrada)
   - Multimodalni upiti

3. **Ugrađeni alati Responses API-ja** (zamjenjuju zastarjeli Assistants API)
   - Tumač koda
   - Pretraživanje datoteka
   - Pretraživanje weba i prilagođeni alati

---

## 5. Poboljšanja infrastrukture

### 5.1 Poboljšanja CI/CD-a

Implementirano u [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): lintiranje/oblikovanje Pythona (Ruff + Black) **obvezno** je za održavani modul uslužnih programa `shared/` i provodi se **savjetodavno** na ostatku kurikuluma, uz savjetodavnu provjeru ESLintom za JavaScript/TypeScript. Primjer početne konfiguracije bio je:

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

### 5.2 Sigurnosno skeniranje

Implementirano u [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): analiza CodeQL za Python i JavaScript/TypeScript (pri slanju promjena, zahtjevima za povlačenje i prema tjednom rasporedu) te pregled ovisnosti pri zahtjevima za povlačenje. Primjer početne konfiguracije bio je:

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

## 6. Poboljšanja iskustva razvojnog programera

### 6.1 Poboljšanja DevContainera

Implementirano u [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) i [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): kontejner sada uključuje proširenja Pylance, Black formatter, Ruff, ESLint, Prettier i Copilot, omogućuje oblikovanje pri spremanju povezano s konfiguracijom Black/Prettier u repozitoriju te instalira razvojne alate (`ruff`, `black`, `mypy`, `pytest`) kako bi se tijek rada [kvalitete koda](../../../.github/workflows/code-quality.yml) mogao reproducirati lokalno. Osnovna slika `mcr.microsoft.com/devcontainers/universal` već uključuje Python i Node pa nisu potrebne dodatne značajke. Primjer početne konfiguracije bio je:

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

### 6.2 Interaktivno igralište

Razmotrite dodavanje:
- Jupyter bilježnica s unaprijed ispunjenim API ključevima (putem okruženja)
- Gradio/Streamlit demonstracija za vizualne učenike
- Interaktivnih kvizova za procjenu znanja

---

## 7. Podrška za više jezika

### 7.1 Trenutačna pokrivenost jezika

| Tehnologija | Obuhvaćene lekcije | Status |
|------------|-----------------|--------|
| Python | Sve | Potpuno |
| TypeScript | 06-09, 11 | Djelomično |
| JavaScript | 06-08, 11 | Djelomično |
| .NET/C# | Neke | Djelomično |

### 7.2 Preporučeni dodaci

1. **Go** - Sve zastupljeniji u alatima za AI/ML
2. **Rust** - Aplikacije osjetljive na performanse
3. **Java/Kotlin** - Poslovne aplikacije

---

## 8. Optimizacije performansi

### 8.1 Optimizacije na razini koda

1. **Obrasci Async/Await**
   - Dodati asinkrone primjere za skupnu obradu
   - Prikazati istodobne API pozive

2. **Strategije predmemoriranja**
   - Dodati primjere predmemoriranja ugradnji
   - Prikazati obrasce predmemoriranja odgovora

3. **Optimizacija tokena**
   - Dodati primjere upotrebe tiktokena
   - Prikazati tehnike sažimanja upita

### 8.2 Primjeri optimizacije troškova

Dodati primjere koji prikazuju:
- Odabir modela na temelju složenosti zadatka
- Inženjering upita za učinkovitu upotrebu tokena
- Skupnu obradu za masovne operacije

---

## 9. Pristupačnost i internacionalizacija

### 9.1 Trenutačni status prijevoda

Svi su prijevodi **dovršeni** i automatski ih generira [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), koji izrađuje i održava više od 50 jezičnih verzija kurikuluma usklađenima s izvornikom na engleskom jeziku. Prevedeni sadržaj nalazi se u `translations/`, a lokalizirane slike u `translated_images/`; potpuni popis dostupnih jezika objavljen je na vrhu README datoteke repozitorija.

| Aspekt | Status |
|--------|--------|
| Pokrivenost prijevodima | Dovršena — više od 50 jezika, sve lekcije |
| Način prevođenja | Automatizirano putem [Azure Co-op Translatora](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Usklađenost s izvornikom na engleskom jeziku | Da — automatski se ponovno generira |

### 9.2 Poboljšanja pristupačnosti

1. Dodati alternativni tekst svim slikama
2. Osigurati pravilno isticanje sintakse u primjerima koda
3. Dodati transkripte za sve videosadržaje
4. Osigurati da kontrast boja zadovoljava smjernice WCAG-a

---

## 10. Prioritet implementacije

### Faza 1: Neposredno (1.–2. tjedan)
- [x] Riješiti kritične sigurnosne probleme
- [x] Dodati konfiguraciju kvalitete koda
- [x] Stvoriti zajedničke uslužne programe
- [x] Dokumentirati sigurnosne smjernice

### Faza 2: Kratkoročno (3.–4. tjedan)
- [x] Ažurirati zastarjele obrasce API-ja (Chat Completions → Responses API, Python + TypeScript)
- [ ] Dodati tipske naznake svim Python datotekama (dovršeno za održavani modul `shared/`; primjeri iz lekcija ostavljeni su jednostavnima)
- [x] Dodati CI/CD tijekove rada za kvalitetu koda
- [x] Stvoriti tijek rada za sigurnosno skeniranje

### Faza 3: Srednjoročno (2.–3. mjesec)
- [ ] Dodati novu lekciju o sigurnosti
- [ ] Dodati lekciju o implementaciji u produkciji
- [x] Poboljšati postavke DevContainera
- [ ] Dodati interaktivne demonstracije

### Faza 4: Dugoročno (4. mjesec i nadalje)
- [ ] Dodati naprednu lekciju o RAG-u
- [ ] Proširiti pokrivenost jezika
- [ ] Dodati sveobuhvatan skup testova
- [ ] Izraditi program certificiranja

---

## Zaključak

Ovaj plan pruža strukturirani pristup poboljšanju kurikuluma Generativna umjetna inteligencija za početnike. Rješavanjem sigurnosnih problema, modernizacijom API-ja i dodavanjem obrazovnog sadržaja tečaj će bolje pripremiti polaznike za razvoj aplikacija umjetne inteligencije u stvarnim uvjetima.

Ako imate pitanja ili želite doprinijeti, otvorite prijavu u GitHub repozitoriju.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->