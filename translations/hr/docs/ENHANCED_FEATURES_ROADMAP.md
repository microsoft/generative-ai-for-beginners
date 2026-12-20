# Plan poboljšanih značajki i unaprjeđenja

Ovaj dokument prikazuje preporučena poboljšanja i unaprjeđenja kurikuluma Generative AI for Beginners, na temelju sveobuhvatnog pregleda koda i analize najboljih praksi u industriji.

## Sažetak

Baza koda analizirana je s obzirom na sigurnost, kvalitetu koda i učinkovitost u obrazovanju. Ovaj dokument sadrži preporuke za hitne popravke, kratkoročna poboljšanja i buduća unaprjeđenja.

---

## 1. Sigurnosna poboljšanja (Prioritet: kritičan)

### 1.1 Hitni popravci (Dovršeno)

| Problem | Obuhvaćene datoteke | Status |
|-------|----------------|--------|
| Tvrdo kodirani SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Ispravljeno |
| Nedostaje provjera env varijabli | Više JS/datoteka TS | Ispravljeno |
| Nesigurni pozivi funkcija | `11-integrating-with-function-calling/js-githubmodels/app.js` | Ispravljeno |
| Curenje rukovatelja datotekama | `08-building-search-applications/scripts/` | Ispravljeno |
| Nedostaju vremenska ograničenja zahtjeva | `09-building-image-applications/python/` | Ispravljeno |

### 1.2 Dodatne preporučene sigurnosne značajke

1. **Primjeri ograničavanja broja zahtjeva**
   - Dodati primjer koda koji prikazuje implementaciju ograničavanja broja API poziva
   - Prikazati obrasce eksponencijalnog čekanja

2. **Rotacija API ključeva**
   - Dodati dokumentaciju o najboljim praksama za rotaciju API ključeva
   - Uključiti primjere korištenja usluge Azure Key Vault ili sličnih usluga

3. **Integracija sigurnosti sadržaja**
   - Dodati primjere koji koriste API usluge Azure Content Safety
   - Prikazati obrasce moderiranja/ulaznih i izlaznih podataka

---

## 2. Poboljšanja kvalitete koda

### 2.1 Dodane konfiguracijske datoteke

| Datoteka | Namjena |
|------|---------|
| `.eslintrc.json` | Pravila lintanja za JavaScript/Pravila lintanja za TypeScript |
| `.prettierrc` | Standardi oblikovanja koda |
| `pyproject.toml` | Konfiguracija alata za Python (Black, Ruff, mypy) |

### 2.2 Stvoreni zajednički alati

Novi `shared/python/` modul sadrži:
- `env_utils.py` - Rukovanje varijablama okruženja
- `input_validation.py` - Provjeru i sanitizaciju ulaznih podataka
- `api_utils.py` - Sigurne omotače za API zahtjeve

### 2.3 Preporučena poboljšanja koda

1. **Pokrivenost tipnim anotacijama**
   - Dodati tipne anotacije u sve Python datoteke
   - Omogućiti strogi način rada za TypeScript u svim projektima TS

2. **Standardi dokumentacije**
   - Dodati docstringove svim Python funkcijama
   - Dodati komentare JSDoc svim JavaScript/i TypeScript funkcijama

3. **Okvir za testiranje**
   - Dodati konfiguraciju pytesta i ogledne testove _(dovršeno: konfiguracija pytesta u `pyproject.toml`; ogledni testovi za zajedničke alate u [`tests/`](../../../tests) pokreću se u CI-ju)_
   - Dodati konfiguraciju Jesta za JavaScript/i TypeScript

---

## 3. Obrazovna poboljšanja

### 3.1 Nove teme lekcija

1. **Sigurnost u aplikacijama umjetne inteligencije** (Predložena lekcija 22)
   - Napadi ubrizgavanjem upita i obrana od njih
   - Upravljanje API ključevima
   - Moderiranje sadržaja
   - Ograničavanje broja zahtjeva i sprječavanje zloupotrebe

2. **Implementacija u produkciji** (Predložena lekcija 23)
   - Kontejnerizacija s Dockerom
   - CI/i CD cjevovodi
   - Nadzor i zapisivanje u zapisnike
   - Upravljanje troškovima

3. **Napredne RAG tehnike** (Predložena lekcija 24)
   - Hibridno pretraživanje (ključna riječ + semantičko)
   - Strategije ponovnog rangiranja
   - Višemodalni RAG
   - Metrički pokazatelji evaluacije

### 3.2 Poboljšanja postojećih lekcija

| Lekcija | Preporučeno poboljšanje |
|--------|------------------------|
| 06 - Generiranje teksta | Dodati primjere odgovora u toku |
| 07 - Aplikacije za čavrljanje | Dodati obrasce za pamćenje razgovora |
| 08 - Aplikacije za pretraživanje | Dodati usporedbu vektorskih baza podataka |
| 09 - Generiranje slika | Dodati primjere uređivanja slika/i varijacija |
| 11 - Pozivanje funkcija | Dodati paralelno pozivanje funkcija |
| 15 - RAG | Dodati usporedbu strategija podjele na dijelove |
| 17 - Agenti umjetne inteligencije | Dodati orkestraciju više agenata |

---

## 4. Modernizacija API-ja

### 4.1 Zastarjeli obrasci API-ja (Migracija dovršena)

Svi Python i TypeScript **čavrljanje** uzorci su migrirani s API-ja Chat Completions na API **Responses** (`client.responses.create(...)` → `response.output_text`).

| Stari obrazac | Novi obrazac | Status |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (čavrljanje) | `OpenAI(base_url="<endpoint>/openai/v1/")` (API Responses) | Dovršeno |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Dovršeno |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` paket `client.responses.create()` → `response.output_text` | Dovršeno |
| `df.append()` (pandas) | `pd.concat()` | Dovršeno |

> **Napomena:** Beta `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) ukinuta je 26. 8. 2026. Uzorci za Microsoft Foundry Models sada koriste `openai` SDK uz krajnju točku Foundry `/openai/v1/` : `client.responses.create()` za modele OpenAI kao što su `gpt-5-mini`, a `client.chat.completions.create()` za modele koji nisu OpenAI (npr. Llama) i `temperature` demonstracije. `AzureOpenAI()` namjerno je zadržan ondje gdje je i dalje valjan (ugradnje i generiranje slika).

### 4.2 Nove značajke API-ja za prikaz

1. **Strukturirani izlazi** (OpenAI)
   - Način JSON
   - Pozivanje funkcija sa strogim shemama

2. **Mogućnosti vida**
   - Analiza slika s GPT-4o (vision)
   - Višemodalni upiti

3. **Ugrađeni alati API-ja Responses** (zamjenjuje naslijeđeni API Assistants)
   - Tumač koda
   - Pretraživanje datoteka
   - Pretraživanje weba i prilagođeni alati

---

## 5. Poboljšanja infrastrukture

### 5.1 CI/i CD poboljšanja

Implementirano u [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): lintanje Pythona/oblikovanje (Ruff + Black) je **obvezno** za održavani `shared/` modul alata i pokreće se **uz savjetodavni status** u ostatku kurikuluma, uz savjetodavnu provjeru ESLintom za JavaScript/i TypeScript. Ogledna početna konfiguracija bila je:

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

Implementirano u [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): analiza CodeQL-om za Python i JavaScript/i TypeScript (pri svakom slanju promjena, zahtjevu za povlačenje i prema tjednom rasporedu) uz pregled ovisnosti u zahtjevima za povlačenje. Ogledna početna konfiguracija bila je:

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

## 6. Poboljšanja iskustva razvojnih inženjera

### 6.1 Poboljšanja DevContainera

Implementirano u [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) i [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): spremnik sada uključuje proširenja Pylance, Black formatter, Ruff, ESLint, Prettier i Copilot, omogućuje formatiranje pri spremanju povezano s konfiguracijom Black/i Prettier u repozitoriju te instalira razvojne alate (`ruff`, `black`, `mypy`, `pytest`) kako bi se [tijek rada za kvalitetu koda](../../../.github/workflows/code-quality.yml) mogao reproducirati lokalno. Osnovna slika `mcr.microsoft.com/devcontainers/universal` već sadrži Python i Node, pa dodatne značajke nisu potrebne. Ogledna početna konfiguracija bila je:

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

### 6.2 Interaktivno okruženje za eksperimentiranje

Razmotrite dodavanje:
- Jupyter bilježnica s unaprijed ispunjenim API ključevima (putem okruženja)
- Gradio/demonstracija u Streamlitu za vizualne učenike
- Interaktivnih kvizova za provjeru znanja

---

## 7. Podrška za više jezika

### 7.1 Trenutačna jezična pokrivenost

| Tehnologija | Obuhvaćene lekcije | Status |
|------------|-----------------|--------|
| Python | Sve | Potpuno |
| TypeScript | 06-09, 11 | Djelomično |
| JavaScript | 06-08, 11 | Djelomično |
| .NET/C# | Neke | Djelomično |

### 7.2 Preporučeni dodaci

1. **Go** - Sve više alata za umjetnu inteligenciju/i strojno učenje
2. **Rust** - Aplikacije s visokim zahtjevima za performansama
3. **Java/Kotlin** - Poslovne aplikacije

---

## 8. Optimizacije performansi

### 8.1 Optimizacije na razini koda

1. **Obrasci/async/await**
   - Dodati asinkrone primjere za skupnu obradu
   - Prikazati istodobne API pozive

2. **Strategije predmemoriranja**
   - Dodati primjere predmemoriranja ugradnji
   - Prikazati obrasce predmemoriranja odgovora

3. **Optimizacija tokena**
   - Dodati primjere korištenja tiktokena
   - Prikazati tehnike sažimanja upita

### 8.2 Primjeri optimizacije troškova

Dodati primjere koji prikazuju:
- Odabir modela na temelju složenosti zadatka
- Inženjering upita radi učinkovitog korištenja tokena
- Skupnu obradu za masovne operacije

---

## 9. Pristupačnost i internacionalizacija

### 9.1 Trenutačni status prijevoda

Svi su prijevodi **dovršeni** i automatski ih generira [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), koji izrađuje i održava više od 50 jezičnih verzija kurikuluma usklađenima s izvornikom na engleskom jeziku. Prevedeni sadržaj nalazi se u `translations/` a lokalizirane slike u `translated_images/`; potpuni popis dostupnih jezika objavljen je na vrhu datoteke README u repozitoriju.

| Aspekt | Status |
|--------|--------|
| Pokrivenost prijevodima | Potpuna — više od 50 jezika, sve lekcije |
| Način prevođenja | Automatizirano putem [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Usklađenost s izvornikom na engleskom jeziku | Da — automatski se ponovno generira |

### 9.2 Poboljšanja pristupačnosti

1. Dodati zamjenski tekst svim slikama
2. Pobrinuti se da uzorci koda imaju pravilno isticanje sintakse
3. Dodati transkripte za sav videosadržaj
4. Pobrinuti se da kontrast boja zadovoljava smjernice WCAG-a

---

## 10. Prioriteti implementacije

### Faza 1: Neposredno (1.–2. tjedan)
- [x] Ispraviti kritične sigurnosne probleme
- [x] Dodati konfiguraciju kvalitete koda
- [x] Stvoriti zajedničke alate
- [x] Dokumentirati sigurnosne smjernice

### Faza 2: Kratkoročno (3.–4. tjedan)
- [x] Ažurirati zastarjele obrasce API-ja (Chat Completions → Responses API, Python + TypeScript)
- [ ] Dodati tipne anotacije u sve Python datoteke (dovršeno za održavani `shared/` modul; uzorci u lekcijama ostaju jednostavni)
- [x] Dodati CI/i CD tijekove rada za kvalitetu koda
- [x] Stvoriti tijek rada za sigurnosno skeniranje

### Faza 3: Srednjoročno (2.–3. mjesec)
- [ ] Dodati novu lekciju o sigurnosti
- [ ] Dodati lekciju o implementaciji u produkciji
- [x] Poboljšati postavljanje DevContainera
- [ ] Dodati interaktivne demonstracije

### Faza 4: Dugoročno (4. mjesec i nadalje)
- [ ] Dodati naprednu lekciju o RAG-u
- [ ] Proširiti jezičnu pokrivenost
- [ ] Dodati sveobuhvatan skup testova
- [ ] Stvoriti program certificiranja

---

## Zaključak

Ovaj plan pruža strukturiran pristup poboljšanju kurikuluma Generative AI for Beginners. Rješavanjem sigurnosnih pitanja, modernizacijom API-ja i dodavanjem obrazovnog sadržaja, tečaj će bolje pripremiti polaznike za razvoj stvarnih aplikacija umjetne inteligencije.

Ako imate pitanja ili želite pridonijeti, otvorite prijavu u GitHub repozitoriju.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->