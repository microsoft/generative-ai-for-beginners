# AGENTS.md

## Prehľad projektu

Tento repozitár obsahuje komplexný kurz pozostávajúci z 21 lekcií, ktorý vyučuje základy generatívnej AI a vývoj aplikácií. Kurz je navrhnutý pre začiatočníkov a pokrýva všetko od základných pojmov až po tvorbu aplikácií pripravených na produkciu.

**Kľúčové technológie:**
- Python 3.9+ s knižnicami: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript s Node.js a knižnicami: `openai` (Azure OpenAI a Microsoft Foundry Models, oba cez endpoint `/openai/v1/`)
- Beta SDK `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) bolo vyradené 26.08.2026; nepoužívajte ho - použite SDK `openai` proti endpointu Foundry `/openai/v1/` namiesto toho
- Azure OpenAI Service, OpenAI API a Microsoft Foundry Models (GitHub Models bolo vyradené koncom júla 2026)
- Jupyter Notebooks na interaktívne učenie
- Dev Containers pre konzistentné vývojové prostredie

**Štruktúra repozitára:**
- 21 číslovaných adresárov lekcií (00-21) obsahujúcich README, príklady kódu a úlohy
- Viaceré implementácie: Python, TypeScript, a niekedy príklady v .NET
- Adresár s prekladmi s viac ako 40 jazykovými verziami
- Centralizovaná konfigurácia prostredníctvom súboru `.env` (použite `.env.copy` ako šablónu)

## Príkazy na nastavenie

### Počiatočné nastavenie repozitára

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Nastavenie Python prostredia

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

### Nastavenie Node.js/TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Nastavenie Dev Container (odporúčané)

Repozitár obsahuje konfiguráciu `.devcontainer` pre GitHub Codespaces alebo VS Code Dev Containers:

1. Otvorte repozitár v GitHub Codespaces alebo vo VS Code s rozšírením Dev Containers
2. Dev Container automaticky:
   - Nainštaluje Python závislosti z `requirements.txt`
   - Spustí post-create skript (`.devcontainer/post-create.sh`)
   - Nastaví Jupyter kernel

## Vývojový postup

### Premenné prostredia

Všetky lekcie vyžadujúce prístup k API používajú premenné prostredia definované v `.env`:

- `OPENAI_API_KEY` - Pre OpenAI API
- `AZURE_OPENAI_API_KEY` - Pre Azure OpenAI v Microsoft Foundry (Azure OpenAI Service je teraz súčasťou Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL endpointu Azure OpenAI (Foundry resource endpoint)
- `AZURE_OPENAI_DEPLOYMENT` - Meno nasadenia modelu na chatovú konverzáciu (predvolené meno pre kurz: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Meno nasadenia modelu pre embeddings (predvolené pre kurz: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Verzia API (predvolená: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Pre Hugging Face modely
- `AZURE_INFERENCE_ENDPOINT` - Základná URL Microsoft Foundry resource (napr. `https://<resource-name>.services.ai.azure.com`, bez prípony `/models`) pre katalóg modelov viacerých poskytovateľov; príklady dopĺňajú `/openai/v1/` a používajú SDK `openai`
- `AZURE_INFERENCE_CREDENTIAL` - API kľúč Microsoft Foundry Models (nahrádza vyradené `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Model bez odôvodňovania (napr. `Llama-3.3-70B-Instruct`) používaný v príkladoch `temperature`, pretože odôvodňovacie modely nepodporujú kontrolu samplingov

### Konvencie modelov (dôležité)

- **Predvolený chatovací model je `gpt-5-mini`** - aktuálny, nepoužívaný **model pre uvažovanie**. Od roku 2026 staršie "mini" modely s možnosťou teploty (`gpt-4o-mini`, `gpt-4.1-mini`) sú *v procese zastarania*, preto je osnovou štandardizovaná rodina GPT-5.
- **Modely pre uvažovanie odmietajú `temperature` a `top_p`** a používajú `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) namiesto `max_tokens`. **Nepřidávajte** `temperature`/`top_p`/`max_tokens` do príkladov, ktoré volajú `gpt-5-mini`.
- **Na demonštráciu `temperature`** príklady používajú **Llama** model (`Llama-3.3-70B-Instruct`) cez Microsoft Foundry Models endpoint (`AZURE_INFERENCE_CHAT_MODEL`). Riadiť modely pre uvažovanie pomocou prompt engineering + ovládania uvažovania, nie pomocou ovládačov sampling.
- **Doladenie (lekcia 18)** zostáva `gpt-4.1-mini`: GPT-5 podporuje iba posilňovacie doladenie (RFT), nie riadené doladenie (SFT) ako je tam uvedené.
- Lekcie 20 (Mistral) a 21 (Meta) zostávajú `temperature`/`max_tokens`, pretože cielia na modely Mistral/Llama, ktoré ich podporujú.

### Spúšťanie príkladov v Pythone

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Spúšťanie príkladov v TypeScripte

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Spúšťanie Jupyter notebookov

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Práca s rôznymi typmi lekcií

- **"Learn" lekcie**: Zamerajte sa na dokumentáciu README.md a koncepty
- **"Build" lekcie**: Obsahujú funkčné ukážky kódu v Pythone a TypeScripte
- Každá lekcia má README.md s teóriou, prechádzaním kódu a odkazmi na video obsah

## Smernice pre štýl kódu

### Python

- Používajte `python-dotenv` pre správu environmentálnych premenných
- Importujte knižnicu `openai` pre interakcie s API
- Používajte `pylint` na lintovanie (niektoré príklady používajú `# pylint: disable=all` pre jednoduchosť)
- Dodržujte pomenovacie konvencie PEP 8
- Ukladajte API poverenia do súboru `.env`, nikdy nie priamo do kódu

### TypeScript

- Používajte balík `dotenv` pre environmentálne premenné
- Konfigurácia TypeScriptu v `tsconfig.json` pre každú aplikáciu
- Používajte balík `openai` pre Azure OpenAI a Microsoft Foundry Models (nasmerujte klienta na endpoint `/openai/v1/`). Volajte `client.responses.create` pre OpenAI modely ako `gpt-5-mini`; používajte `client.chat.completions.create` pre ne-OpenAI modely (napr. Llama, Mistral) a pre `temperature` ukážky
- Používajte `nodemon` na vývoj s automatickým znovunačítaním
- Pred spustením zbuildujte: `npm run build` a potom `npm start`

### Všeobecné konvencie

- Držte príklady kódu jednoduché a vzdelávacie
- Pridávajte komentáre vysvetľujúce kľúčové koncepty
- Kód každej lekcie by mal byť samostatný a spustiteľný
- Používajte konzistentné pomenovanie: `aoai-` prefix pre Azure OpenAI, `oai-` pre OpenAI API, `githubmodels-` pre Microsoft Foundry Models (zachovaný starý prefix z éry GitHub Models)

## Pokyny pre dokumentáciu

### Štýl Markdown

- Všetky URL musia byť uzavreté v formáte `[text](../../url)` bez ďalších medzier
- Relatívne odkazy musia začínať na `./` alebo `../`
- Všetky odkazy na domény Microsoft musia obsahovať sledovacie ID: `?WT.mc_id=academic-105485-koreyst`
- Žiadne jazyky špecifické pre krajinu v URL (vyhnúť sa `/en-us/`)
- Obrázky uložené v priečinku `./images` s popisnými názvami
- Používajte anglické znaky, čísla a pomlčky v názvoch súborov

### Podpora pre preklady

- Repozitár podporuje viac ako 40 jazykov cez automatizované GitHub Actions
- Preklady uložené v adresári `translations/`
- Neposielajte čiastočné preklady
- Strojové preklady nie sú akceptované
- Preložené obrázky uložené v adresári `translated_images/`

## Testovanie a validácia

### Kontroly pred odoslaním

Tento repozitár používa GitHub Actions na validáciu. Pred odoslaním PR:

1. **Skontrolujte odkazy v Markdown**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Manuálne testovanie**:
   - Testujte príklady v Pythone: aktivujte venv a spustite skripty
   - Testujte príklady v TypeScripte: `npm install`, `npm run build`, `npm start`
   - Overte správnu konfiguráciu premenných prostredia
   - Skontrolujte, či API kľúče fungujú s ukážkami kódu

3. **Príklady kódu**:
   - Uistite sa, že všetok kód beží bez chýb
   - Testujte s Azure OpenAI aj OpenAI API, kde je to možné
   - Overte, či príklady fungujú s Microsoft Foundry Models, ak sú podporované

### Žiadne automatizované testy

Toto je vzdelávací repozitár zameraný na tutoriály a príklady. Nie sú tu jednotkové ani integračné testy. Validácia spočíva predovšetkým v:
- Manuálnom testovaní príkladov kódu
- GitHub Actions na validáciu Markdownu
- Komunitnom hodnotení vzdelávacieho obsahu

## Pokyny pre Pull Requesty

### Pred odoslaním

1. Testujte zmeny v kóde v Pythone aj TypeScripte, kde je to možné
2. Spustite validáciu Markdownu (automaticky spustená pri PR)
3. Uistite sa, že všetky Microsoft URL obsahujú sledovacie ID
4. Skontrolujte platnosť relatívnych odkazov
5. Overte správne odkazy na obrázky

### Formát názvu PR

- Používajte popisné názvy: `[Lesson 06] Fix Python example typo` alebo `Update README for lesson 08`
- Ak je to možné, odkazujte na čísla issue: `Fixes #123`

### Popis PR

- Vysvetlite, čo bolo zmenené a prečo
- Priložte odkazy na súvisiace issue
- Pri zmenách v kóde uveďte, ktoré príklady boli testované
- Pri PR na preklad priložte všetky súbory, aby bol preklad kompletný

### Požiadavky na príspevky

- Podpíšte Microsoft CLA (automatické pri prvom PR)
- Pred vykonaním zmien forkajte repozitár na svoj účet
- Jeden PR na jednu logickú zmenu (nekombinujte nesúvisiace opravy)
- Držte PR čo najviac zamerané a malé

## Bežné pracovné postupy

### Pridanie nového príkladu kódu

1. Navigujte do príslušného adresára lekcie
2. Vytvorte príklad v podadresári `python/` alebo `typescript/`
3. Dodržujte konvenciu pomenovania: `{provider}-{example-name}.{py|ts|js}`
4. Testujte so skutočnými API povereniami
5. Zdokumentujte akékoľvek nové premenné prostredia v README lekcie

### Aktualizácia dokumentácie

1. Upraviť README.md v adresári lekcie
2. Dodržiavať pravidlá Markdown (sledovanie ID, relatívne odkazy)
3. Aktualizácie prekladov sú spravované cez GitHub Actions (neupravovať manuálne)
4. Otestovať, či sú všetky odkazy platné

### Práca s Dev Containers

1. Repozitár obsahuje `.devcontainer/devcontainer.json`
2. Skript po vytvorení automaticky inštaluje Python závislosti
3. Rozšírenia pre Python a Jupyter sú predkonfigurované
4. Prostredie je založené na `mcr.microsoft.com/devcontainers/universal:2.11.2`

## Nasadzovanie a publikovanie

Toto je študijný repozitár - neexistuje žiadny proces nasadzovania. Kurz je využívaný:

1. **GitHub Repozitár**: Priamy prístup ku kódu a dokumentácii
2. **GitHub Codespaces**: Okamžité vývojové prostredie s prednastavením
3. **Microsoft Learn**: Obsah môže byť syndikován na oficiálnu vzdelávaciu platformu
4. **docsify**: Dokumentačná stránka vytvorená z Markdownu (pozri `docsifytopdf.js` a `package.json`)

### Budovanie dokumentačnej stránky

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Riešenie problémov

### Bežné problémy

**Chyby importu Pythonu**:
- Overte, či je virtuálne prostredie aktivované
- Spustite `pip install -r requirements.txt`
- Skontrolujte, či je verzia Pythonu 3.9+

**Chyby zostavenia TypeScriptu**:
- Spustite `npm install` v konkrétnom adresári aplikácie
- Skontrolujte kompatibilnú verziu Node.js
- Vyčistite `node_modules` a prípadne preinštalujte

**Chyby autentifikácie API**:
- Overte existenciu súboru `.env` a správnosť hodnôt
- Skontrolujte platnosť a neexspiráciu API kľúčov
- Uistite sa, že URL koncových bodov je správna pre váš región

**Chýbajúce premenné prostredia**:
- Skopírujte `.env.copy` do `.env`
- Vyplňte všetky potrebné hodnoty pre danú lekciu, na ktorej pracujete
- Po aktualizácii `.env` reštartujte aplikáciu

## Dodatočné zdroje

- [Sprievodca nastavením kurzu](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Zásady prispievania](./CONTRIBUTING.md)
- [Kódex správania](./CODE_OF_CONDUCT.md)
- [Bezpečnostná politika](./SECURITY.md)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Zoznam pokročilých ukážok kódu](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Poznámky k projektu

- Toto je **výchovný repozitár** zameraný na učenie, nie produkčný kód
- Príklady sú zámerne jednoduché a zamerané na výučbu konceptov
- Kvalita kódu je vyvážená s výchovnou zrozumiteľnosťou
- Každá lekcia je samostatná a dá sa dokončiť nezávisle
- Repozitár podporuje viacero poskytovateľov API: Azure OpenAI, OpenAI, Microsoft Foundry Models a offline poskytovateľov ako Foundry Local a Ollama
- Obsah je viacjazyčný s automatickými prekladovými pracovnými tokmi
- Aktívna komunita na Discorde pre otázky a podporu

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->