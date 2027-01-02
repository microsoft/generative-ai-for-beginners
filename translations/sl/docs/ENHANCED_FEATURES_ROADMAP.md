# Načrt izboljšanih funkcij in izboljšav

Ta dokument opisuje priporočene nadgradnje in izboljšave učnega načrta Generative AI for Beginners na podlagi celovitega pregleda kode in analize najboljših praks v panogi.

## Povzetek za vodstvo

Kodna zbirka je bila analizirana z vidika varnosti, kakovosti kode in učinkovitosti poučevanja. Ta dokument vsebuje priporočila za takojšnje popravke, kratkoročne izboljšave in prihodnje nadgradnje.

---

## 1. Varnostne izboljšave (Prednostna naloga: kritično)

### 1.1 Takojšnji popravki (Dokončano)

| Težava | Prizadete datoteke | Stanje |
|-------|----------------|--------|
| Trdo kodiran SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Popravljeno |
| Manjkajoče preverjanje spremenljivk okolja | Več datotek JS/TS | Popravljeno |
| Nevarni klici funkcij | `11-integrating-with-function-calling/js-githubmodels/app.js` | Popravljeno |
| Puščanje datotečnih ročajev | `08-building-search-applications/scripts/` | Popravljeno |
| Manjkajoče časovne omejitve zahtev | `09-building-image-applications/python/` | Popravljeno |

### 1.2 Priporočene dodatne varnostne funkcije

1. **Primeri omejevanja hitrosti**
   - Dodajte vzorčno kodo, ki prikazuje izvajanje omejevanja hitrosti za klice API-ja
   - Prikažite vzorce eksponentnega povečevanja čakalnega časa

2. **Menjava ključev API**
   - Dodajte dokumentacijo o najboljših praksah za menjavo ključev API
   - Vključite primere uporabe Azure Key Vault ali podobnih storitev

3. **Vključitev varnosti vsebine**
   - Dodajte primere uporabe API-ja Azure Content Safety
   - Prikažite vzorce moderiranja vhodnih/in izhodnih podatkov

---

## 2. Izboljšave kakovosti kode

### 2.1 Dodane konfiguracijske datoteke

| Datoteka | Namen |
|------|---------|
| `.eslintrc.json` | Pravila za lintanje JavaScripta/in TypeScripta |
| `.prettierrc` | Standardi za oblikovanje kode |
| `pyproject.toml` | Konfiguracija orodij za Python (Black, Ruff, mypy) |

### 2.2 Ustvarjeni pripomočki v skupni rabi

Nov `shared/python/` modul z naslednjim:
- `env_utils.py` - Upravljanje spremenljivk okolja
- `input_validation.py` - Preverjanje in sanitizacija vhodnih podatkov
- `api_utils.py` - Varni ovoji za zahteve API-ja

### 2.3 Priporočene izboljšave kode

1. **Pokritost z namigi za tipe**
   - Dodajte namige za tipe vsem datotekam Python
   - V vseh projektih TS omogočite strogi način TypeScripta

2. **Standardi dokumentacije**
   - Dodajte docstringe vsem funkcijam Python
   - Dodajte komentarje JSDoc vsem funkcijam JavaScript/in TypeScript

3. **Ogrodje za testiranje**
   - Dodajte konfiguracijo pytest in vzorčne teste _(končano: konfiguracija pytest v `pyproject.toml`; vzorčni testi pripomočkov v skupni rabi v [`tests/`](../../../tests) se izvajajo v CI)_
   - Dodajte konfiguracijo Jest za JavaScript/in TypeScript

---

## 3. Izobraževalne izboljšave

### 3.1 Nove teme lekcij

1. **Varnost v aplikacijah umetne inteligence** (Predlagana lekcija 22)
   - Napadi z vbrizgavanjem pozivov in zaščita pred njimi
   - Upravljanje ključev API
   - Moderiranje vsebine
   - Omejevanje hitrosti in preprečevanje zlorab

2. **Uvedba v produkcijsko okolje** (Predlagana lekcija 23)
   - Kontejnerizacija z Dockerjem
   - Cevovodi CI/in CD
   - Spremljanje in beleženje
   - Upravljanje stroškov

3. **Napredne tehnike RAG** (Predlagana lekcija 24)
   - Hibridno iskanje (po ključnih besedah + semantično)
   - Strategije prerazvrščanja
   - Večmodalni RAG
   - Metrike vrednotenja

### 3.2 Izboljšave obstoječih lekcij

| Lekcija | Priporočena izboljšava |
|--------|------------------------|
| 06 – Generiranje besedila | Dodajte primere pretočnih odgovorov |
| 07 – Aplikacije za klepet | Dodajte vzorce pomnilnika pogovorov |
| 08 – Iskalne aplikacije | Dodajte primerjavo vektorskih podatkovnih zbirk |
| 09 – Generiranje slik | Dodajte primere urejanja slik/in spreminjanja različic |
| 11 – Klicanje funkcij | Dodajte vzporedno klicanje funkcij |
| 15 – RAG | Dodajte primerjavo strategij razčlenjevanja na dele |
| 17 – Agenti umetne inteligence | Dodajte orkestracijo več agentov |

---

## 4. Posodobitev API-jev

### 4.1 Zastareli vzorci API-jev (Selitev je dokončana)

Vsi primeri Python in TypeScript **za klepet** so bili preseljeni z API-ja Chat Completions na API **Responses** (`client.responses.create(...)` → `response.output_text`).

| Stari vzorec | Novi vzorec | Stanje |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (klepet) | `OpenAI(base_url="<endpoint>/openai/v1/")` (API Responses) | Dokončano |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Dokončano |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` paket `client.responses.create()` → `response.output_text` | Dokončano |
| `df.append()` (pandas) | `pd.concat()` | Dokončano |

> **Opomba:** Beta različica `azure-ai-inference` / `@azure-rest/ai-inference` SDK-ja (`client.complete()`) je bila ukinjena 2026-08-26. Primeri Microsoft Foundry Models zdaj uporabljajo `openai` SDK za končno točko Foundry `/openai/v1/` : `client.responses.create()` za modele OpenAI, kot je `gpt-5-mini`, in `client.chat.completions.create()` za modele, ki niso OpenAI (npr. Llama) ter `temperature` predstavitve. `AzureOpenAI()` je namenoma ohranjen tam, kjer je še vedno ustrezen (vdelave in generiranje slik).

### 4.2 Nove funkcije API-ja za prikaz

1. **Strukturirani izhodi** (OpenAI)
   - Način JSON
   - Klicanje funkcij s strogimi shemami

2. **Zmogljivosti za vid**
   - Analiza slik z GPT-4o (vision)
   - Večmodalni pozivi

3. **Vgrajena orodja API-ja Responses** (nadomešča zastareli API Assistants)
   - Tolmač kode
   - Iskanje datotek
   - Spletno iskanje in orodja po meri

---

## 5. Izboljšave infrastrukture

### 5.1 CI/in izboljšave CD

Izvedeno v [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): lintanje Pythona/in oblikovanje (Ruff + Black) je **uveljavljeno** v vzdrževanem `shared/` modulu pripomočkov, izvaja pa se **svetovalno** v preostalem delu učnega načrta, poleg tega pa se svetovalno izvaja tudi ESLint za JavaScript/in TypeScript. Izhodiščno stanje za ponazoritev je bilo:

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

Izvedeno v [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): analiza CodeQL za Python in JavaScript/in TypeScript (ob potisku, zahtevi za združitev in po tedenskem urniku) ter pregled odvisnosti pri zahtevah za združitev. Izhodiščno stanje za ponazoritev je bilo:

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

Izvedeno v [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) in [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): vsebnik zdaj vključuje razširitve Pylance, oblikovalnik Black, Ruff, ESLint, Prettier in Copilot, omogoča oblikovanje ob shranjevanju, povezano s konfiguracijo Black/in Prettier v repozitoriju, ter namesti orodja za razvijalce (`ruff`, `black`, `mypy`, `pytest`) tako da je [potek dela za kakovost kode](../../../.github/workflows/code-quality.yml) mogoče ponoviti lokalno. Osnovna `mcr.microsoft.com/devcontainers/universal` slika že vključuje Python in Node, zato dodatne funkcije niso potrebne. Izhodiščno stanje za ponazoritev je bilo:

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

### 6.2 Interaktivno igrišče

Razmislite o dodajanju:
- zvezkov Jupyter z vnaprej izpolnjenimi ključi API (prek okolja)
- predstavitev Gradio/in Streamlit za vizualne učence
- Interaktivni kvizi za preverjanje znanja

---

## 7. Podpora za več jezikov

### 7.1 Trenutna jezikovna pokritost

| Tehnologija | Zajete lekcije | Stanje |
|------------|-----------------|--------|
| Python | Vse | Dokončano |
| TypeScript | 06-09, 11 | Delno |
| JavaScript | 06-08, 11 | Delno |
| .NET/C# | Nekaj | Delno |

### 7.2 Priporočene dopolnitve

1. **Go** – Vse več orodij za umetno inteligenco/in strojno učenje
2. **Rust** – Aplikacije, kritične za zmogljivost
3. **Java/Kotlin** – Podjetniške aplikacije

---

## 8. Optimizacije zmogljivosti

### 8.1 Optimizacije na ravni kode

1. **Vzorci async/in await**
   - Dodajte primere async za paketno obdelavo
   - Prikažite sočasne klice API-ja

2. **Strategije predpomnjenja**
   - Dodajte primere predpomnjenja vdelav
   - Prikažite vzorce predpomnjenja odgovorov

3. **Optimizacija žetonov**
   - Dodajte primere uporabe tiktoken
   - Prikažite tehnike stiskanja pozivov

### 8.2 Primeri optimizacije stroškov

Dodajte primere, ki prikazujejo:
- Izbiro modela glede na zahtevnost naloge
- Inženiring pozivov za učinkovito rabo žetonov
- Paketno obdelavo za množične operacije

---

## 9. Dostopnost in internacionalizacija

### 9.1 Trenutno stanje prevodov

Vsi prevodi so **dokončani** in jih samodejno ustvarja [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), ki ustvarja in usklajuje več kot 50 jezikovnih različic učnega načrta z angleškim izvirnikom. Prevedena vsebina je shranjena v `translations/` lokalizirane slike pa v `translated_images/`; celoten seznam razpoložljivih jezikov je objavljen na vrhu README-ja repozitorija.

| Vidik | Stanje |
|--------|--------|
| Pokritost prevodov | Dokončana — več kot 50 jezikov, vse lekcije |
| Način prevajanja | Samodejno s pomočjo [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Usklajevanje z angleškim izvirnikom | Da — samodejno se znova ustvari |

### 9.2 Izboljšave dostopnosti

1. Vsem slikam dodajte nadomestno besedilo
2. Zagotovite ustrezno označevanje sintakse v vzorcih kode
3. Vsem videovsebinam dodajte prepise
4. Zagotovite, da barvni kontrast ustreza smernicam WCAG

---

## 10. Prednostne naloge izvedbe

### 1. faza: takoj (1.–2. teden)
- [x] Odpravite kritične varnostne težave
- [x] Dodajte konfiguracijo za kakovost kode
- [x] Ustvarite pripomočke v skupni rabi
- [x] Dokumentirajte varnostne smernice

### 2. faza: kratkoročno (3.–4. teden)
- [x] Posodobite zastarele vzorce API-jev (Chat Completions → Responses API, Python + TypeScript)
- [ ] Vsem datotekam Python dodajte namige za tipe (je končano v vzdrževanem `shared/` modulu; vzorci v lekcijah so ostali preprosti)
- [x] Dodajte poteke dela CI/in CD za kakovost kode
- [x] Ustvarite potek dela za varnostno pregledovanje

### 3. faza: srednjeročno (2.–3. mesec)
- [ ] Dodajte novo lekcijo o varnosti
- [ ] Dodajte lekcijo o uvedbi v produkcijsko okolje
- [x] Izboljšajte nastavitev DevContainerja
- [ ] Dodajte interaktivne predstavitve

### 4. faza: dolgoročno (4. mesec in pozneje)
- [ ] Dodajte napredno lekcijo o RAG
- [ ] Razširite jezikovno pokritost
- [ ] Dodajte celovit nabor testov
- [ ] Ustvarite program certificiranja

---

## Zaključek

Ta načrt ponuja strukturiran pristop k izboljšanju učnega načrta Generative AI for Beginners. Z odpravljanjem varnostnih tveganj, posodobitvijo API-jev in dodajanjem izobraževalnih vsebin bo tečaj bolje pripravil študente na razvoj aplikacij umetne inteligence za uporabo v resničnem svetu.

Za vprašanja ali prispevke odprite prijavo v repozitoriju GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->