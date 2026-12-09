# Načrt izboljšanih funkcij in nadgradenj

Ta dokument predstavlja priporočene nadgradnje in izboljšave učnega načrta Generative AI for Beginners na podlagi celovitega pregleda kode in analize najboljših praks v panogi.

## Povzetek za vodstvo

Zbirka kode je bila analizirana z vidika varnosti, kakovosti kode in učinkovitosti pri učenju. Ta dokument vsebuje priporočila za takojšnje popravke, kratkoročne izboljšave in prihodnje nadgradnje.

---

## 1. Varnostne izboljšave (prednostna naloga: kritično)

### 1.1 Takojšnji popravki (dokončano)

| Težava | Prizadete datoteke | Stanje |
|-------|----------------|--------|
| Trdo kodiran SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Popravljeno |
| Manjkajoče preverjanje env | Več datotek JS/TS | Popravljeno |
| Nevarni klici funkcij | `11-integrating-with-function-calling/js-githubmodels/app.js` | Popravljeno |
| Puščanje ročic datotek | `08-building-search-applications/scripts/` | Popravljeno |
| Manjkajoče časovne omejitve zahtev | `09-building-image-applications/python/` | Popravljeno |

### 1.2 Priporočene dodatne varnostne funkcije

1. **Primeri omejevanja hitrosti**
   - Dodajte vzorčno kodo, ki prikazuje, kako implementirati omejevanje hitrosti za klice API-ja
   - Predstavite vzorce eksponentnega čakanja pred ponovnim poskusom

2. **Menjava ključev API-ja**
   - Dodajte dokumentacijo o najboljših praksah za menjavo ključev API-ja
   - Vključite primere uporabe storitve Azure Key Vault ali podobnih storitev

3. **Integracija varnosti vsebine**
   - Dodajte primere uporabe API-ja Azure Content Safety
   - Predstavite vzorce moderiranja vhodnih in izhodnih podatkov

---

## 2. Izboljšave kakovosti kode

### 2.1 Dodane konfiguracijske datoteke

| Datoteka | Namen |
|------|---------|
| `.eslintrc.json` | Pravila za preverjanje kode JavaScript/TypeScript |
| `.prettierrc` | Standardi za oblikovanje kode |
| `pyproject.toml` | Konfiguracija orodij Python (Black, Ruff, mypy) |

### 2.2 Ustvarjeni skupni pripomočki

Nov modul `shared/python/` z:
- `env_utils.py` - Upravljanje spremenljivk okolja
- `input_validation.py` - Preverjanje in očiščenje vhodnih podatkov
- `api_utils.py` - Varni ovoji za zahteve API-ja

### 2.3 Priporočene izboljšave kode

1. **Pokritost z namigi za tipe**
   - Dodajte namige za tipe vsem datotekam Python
   - V vseh projektih TS omogočite strogi način TypeScripta

2. **Standardi dokumentacije**
   - Dodajte docstringe vsem funkcijam Python
   - Dodajte komentarje JSDoc vsem funkcijam JavaScript/TypeScript

3. **Oglasno ogrodje za testiranje**
   - Dodajte konfiguracijo pytest in vzorčne teste _(opravljeno: konfiguracija pytest v `pyproject.toml`; vzorčni testi za skupne pripomočke v [`tests/`](../../../tests) se izvajajo v CI)_
   - Dodajte konfiguracijo Jest za JavaScript/TypeScript

---

## 3. Izobraževalne izboljšave

### 3.1 Nove teme lekcij

1. **Varnost v aplikacijah umetne inteligence** (predlagana lekcija 22)
   - Napadi z vbrizgavanjem pozivov in zaščita pred njimi
   - Upravljanje ključev API-ja
   - Moderiranje vsebine
   - Omejevanje hitrosti in preprečevanje zlorab

2. **Uvajanje v produkcijo** (predlagana lekcija 23)
   - Kontejnerizacija z Dockerjem
   - Cevovodi CI/CD
   - Spremljanje in beleženje
   - Upravljanje stroškov

3. **Napredne tehnike RAG** (predlagana lekcija 24)
   - Hibridno iskanje (ključne besede + semantično)
   - Strategije prerazvrščanja
   - Večmodalni RAG
   - Merila za vrednotenje

### 3.2 Izboljšave obstoječih lekcij

| Lekcija | Priporočena izboljšava |
|--------|------------------------|
| 06 - Generiranje besedila | Dodajte primere pretočnih odzivov |
| 07 - Klepetalne aplikacije | Dodajte vzorce pomnilnika pogovora |
| 08 - Iskalne aplikacije | Dodajte primerjavo vektorskih podatkovnih baz |
| 09 - Generiranje slik | Dodajte primere urejanja in variacij slik |
| 11 - Klicanje funkcij | Dodajte vzporedno klicanje funkcij |
| 15 - RAG | Dodajte primerjavo strategij razčlenjevanja na odseke |
| 17 - Agenti umetne inteligence | Dodajte orkestracijo več agentov |

---

## 4. Posodobitev API-jev

### 4.1 Zastareli vzorci API-jev (selitev dokončana)

Vsi vzorci **klepeta** v Pythonu in TypeScriptu so bili preseljeni z API-ja Chat Completions na **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Stari vzorec | Novi vzorec | Stanje |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (klepet) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Dokončano |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Dokončano |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | Paket `openai` `client.responses.create()` → `response.output_text` | Dokončano |
| `df.append()` (pandas) | `pd.concat()` | Dokončano |

> **Opomba:** Beta SDK `azure-ai-inference` / `@azure-rest/ai-inference` (`client.complete()`) je bil ukinjen 2026-08-26. Vzorci Microsoft Foundry Models zdaj uporabljajo SDK `openai` z vstopno točko Foundry `/openai/v1/`: `client.responses.create()` za modele OpenAI, kot je `gpt-5-mini`, in `client.chat.completions.create()` za modele, ki niso OpenAI (npr. Llama), ter predstavitve `temperature`. `AzureOpenAI()` je namenoma ohranjen tam, kjer je še veljaven (vdelave in generiranje slik).

### 4.2 Nove funkcije API-ja za predstavitev

1. **Strukturirani izhodi** (OpenAI)
   - Način JSON
   - Klicanje funkcij s strogimi shemami

2. **Zmožnosti vida**
   - Analiza slik z GPT-4o (vid)
   - Večmodalni pozivi

3. **Vgrajena orodja Responses API** (nadomeščajo zastareli Assistants API)
   - Tolmač kode
   - Iskanje po datotekah
   - Spletno iskanje in orodja po meri

---

## 5. Izboljšave infrastrukture

### 5.1 Izboljšave CI/CD

Implementirano v [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): preverjanje in oblikovanje kode Python (Ruff + Black) se **obvezno** izvaja v vzdrževanem modulu pripomočkov `shared/`, v preostalem učnem načrtu pa **svetovalno**; poleg tega se svetovalno izvaja ESLint za JavaScript/TypeScript. Izhodiščna ponazoritev je bila:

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

### 5.2 Varnostno pregledovanje

Implementirano v [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): analiza CodeQL za Python in JavaScript/TypeScript (ob potisku sprememb, zahtevi za povleci in tedensko) ter pregled odvisnosti pri zahtevah za povlek. Izhodiščna ponazoritev je bila:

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

## 6. Izboljšave izkušnje razvijalcev

### 6.1 Izboljšave DevContainerja

Implementirano v [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) in [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): vsebnik zdaj vključuje razširitve Pylance, oblikovalnik Black, Ruff, ESLint, Prettier in Copilot, omogoča oblikovanje ob shranjevanju, povezano s konfiguracijo Black/Prettier v repozitoriju, ter namesti orodja za razvijalce (`ruff`, `black`, `mypy`, `pytest`), tako da je mogoče [potek dela za kakovost kode](../../../.github/workflows/code-quality.yml) ponoviti lokalno. Osnovna slika `mcr.microsoft.com/devcontainers/universal` že vključuje Python in Node, zato dodatne funkcije niso potrebne. Izhodiščna ponazoritev je bila:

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

### 6.2 Interaktivno okolje

Razmislite o dodajanju:
- Zvezkov Jupyter z vnaprej izpolnjenimi ključi API-ja (prek okolja)
- Predstavitev Gradio/Streamlit za vizualne učence
- Interaktivnih kvizov za preverjanje znanja

---

## 7. Podpora za več programskih jezikov

### 7.1 Trenutna pokritost jezikov

| Tehnologija | Zajete lekcije | Stanje |
|------------|-----------------|--------|
| Python | Vse | Dokončano |
| TypeScript | 06-09, 11 | Delno |
| JavaScript | 06-08, 11 | Delno |
| .NET/C# | Nekatere | Delno |

### 7.2 Priporočene dopolnitve

1. **Go** - Vse bolj razširjen v orodjih za AI/ML
2. **Rust** - Aplikacije, kjer je zmogljivost ključnega pomena
3. **Java/Kotlin** - Poslovne aplikacije

---

## 8. Optimizacije zmogljivosti

### 8.1 Optimizacije na ravni kode

1. **Vzorci async/await**
   - Dodajte asinhrone primere za paketno obdelavo
   - Predstavite sočasne klice API-ja

2. **Strategije predpomnjenja**
   - Dodajte primere predpomnjenja vdelav
   - Predstavite vzorce predpomnjenja odzivov

3. **Optimizacija žetonov**
   - Dodajte primere uporabe tiktoken
   - Predstavite tehnike stiskanja pozivov

### 8.2 Primeri optimizacije stroškov

Dodajte primere, ki prikazujejo:
- Izbiro modela glede na zahtevnost naloge
- Inženiring pozivov za učinkovito rabo žetonov
- Paketno obdelavo za operacije v velikem obsegu

---

## 9. Dostopnost in internacionalizacija

### 9.1 Trenutno stanje prevodov

Vsi prevodi so **dokončani** in jih samodejno ustvari [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), ki pripravi in ohranja več kot 50 jezikovnih različic učnega načrta usklajenih z angleškim izvirnikom. Prevedena vsebina je shranjena v `translations/`, lokalizirane slike pa v `translated_images/`; celoten seznam razpoložljivih jezikov je objavljen na vrhu datoteke README v repozitoriju.

| Vidik | Stanje |
|--------|--------|
| Pokritost prevodov | Dokončano — več kot 50 jezikov, vse lekcije |
| Način prevajanja | Samodejno prek [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Usklajenost z angleškim izvirnikom | Da — samodejno se znova ustvari |

### 9.2 Izboljšave dostopnosti

1. Dodajte nadomestno besedilo vsem slikam
2. Poskrbite za ustrezno označevanje sintakse v vzorcih kode
3. Dodajte prepise za vse videoposnetke
4. Poskrbite, da barvni kontrast ustreza smernicam WCAG

---

## 10. Prednostni vrstni red implementacije

### Faza 1: Takoj (1.–2. teden)
- [x] Odpravite kritične varnostne težave
- [x] Dodajte konfiguracijo za kakovost kode
- [x] Ustvarite skupne pripomočke
- [x] Dokumentirajte varnostne smernice

### Faza 2: Kratkoročno (3.–4. teden)
- [x] Posodobite zastarele vzorce API-jev (Chat Completions → Responses API, Python + TypeScript)
- [ ] Dodajte namige za tipe vsem datotekam Python (opravljeno za vzdrževani modul `shared/`; vzorci lekcij so ostali preprosti)
- [x] Dodajte poteke dela CI/CD za kakovost kode
- [x] Ustvarite potek dela za varnostno pregledovanje

### Faza 3: Srednjeročno (2.–3. mesec)
- [ ] Dodajte novo lekcijo o varnosti
- [ ] Dodajte lekcijo o uvajanju v produkcijo
- [x] Izboljšajte nastavitev DevContainerja
- [ ] Dodajte interaktivne predstavitve

### Faza 4: Dolgoročno (4. mesec in pozneje)
- [ ] Dodajte napredno lekcijo RAG
- [ ] Razširite podporo za jezike
- [ ] Dodajte celovit nabor testov
- [ ] Ustvarite program certificiranja

---

## Zaključek

Ta načrt predstavlja strukturiran pristop k izboljšanju učnega načrta Generative AI for Beginners. Z obravnavo varnostnih vprašanj, posodobitvijo API-jev in dodajanjem izobraževalnih vsebin bo tečaj študente bolje pripravil na razvoj aplikacij umetne inteligence v resničnem svetu.

Če imate vprašanja ali želite prispevati, odprite prijavo v repozitoriju GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->