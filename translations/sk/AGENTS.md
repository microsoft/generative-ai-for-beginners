# AGENTS.md

## Prehľad projektu

Tento repozitár obsahuje komplexné učebné osnovy s 21 lekciami, ktoré učia základy generatívnej umelej inteligencie a vývoj aplikácií. Kurz je určený začiatočníkom a pokrýva všetko od základných konceptov až po tvorbu aplikácií pripravených na produkčné nasadenie.

**Kľúčové technológie:**
- Python 3.12+ (Odporúča sa Python 3.14.11) s knižnicami: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript s Node.js a knižnicami: `openai` (Azure OpenAI a modely Microsoft Foundry, oba prostredníctvom `/openai/v1/` koncového bodu)
- Beta verzia `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK bolo 26. 8. 2026 vyradené; nepoužívajte ho – namiesto toho použite `openai` SDK s koncovým bodom Foundry `/openai/v1/` namiesto toho
- Azure OpenAI Service, OpenAI API a modely Microsoft Foundry (GitHub Models boli vyradené koncom júla 2026)
- Notebooky Jupyter na interaktívne učenie
- Dev Containers na zabezpečenie konzistentného vývojového prostredia

**Štruktúra repozitára:**
- 21 očíslovaných adresárov lekcií (00-21) obsahujúcich súbory README, ukážky kódu a zadania
- Viacero implementácií: ukážky v jazykoch Python, TypeScript a niekedy aj .NET
- Adresár s prekladmi vo viac ako 40 jazykoch
- Centralizovaná konfigurácia prostredníctvom súboru `.env` súbor (použite `.env.copy` ako šablónu)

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

### Nastavenie prostredia Python

Pri vytváraní nových prostredí použite Python 3.14.11. Minimálna podporovaná verzia je Python 3.12.
Pre lekcie s vlastným súborom požiadaviek vytvorte samostatné prostredie.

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

### Node.js/Nastavenie TypeScriptu

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Nastavenie Dev Container (Odporúčané)

Repozitár obsahuje konfiguráciu `.devcontainer` pre GitHub Codespaces alebo VS Code Dev Containers:

1. Otvorte repozitár v GitHub Codespaces alebo vo VS Code s rozšírením Dev Containers
2. Dev Container automaticky:
   - Nainštaluje závislosti Pythonu zo súboru `requirements.txt`
   - Spustí skript po vytvorení (`.devcontainer/post-create.sh`)
   - Nastaví jadro Jupyter

## Postup vývoja

### Premenné prostredia

Všetky lekcie vyžadujúce prístup k API používajú premenné prostredia definované v `.env`:

- `OPENAI_API_KEY` - Pre OpenAI API
- `AZURE_OPENAI_API_KEY` - Pre Azure OpenAI v Microsoft Foundry (Azure OpenAI Service je teraz súčasťou Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL koncového bodu Azure OpenAI (Koncový bod prostriedku Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Názov nasadenia modelu na dokončovanie chatu (predvolená hodnota kurzu: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Názov nasadenia modelu na vkladanie (predvolená hodnota kurzu: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Verzia API (predvolená hodnota: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Pre modely Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - Základná URL adresa prostriedku Microsoft Foundry (napr. `https://<resource-name>.services.ai.azure.com`, bez `/models` prípony) pre katalóg modelov s viacerými poskytovateľmi; ukážky dopĺňajú `/openai/v1/` a používajú `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Kľúč API Microsoft Foundry Models (nahrádza vyradené `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Model bez uvažovania (napr. `Llama-3.3-70B-Instruct`) používaný v ukážkach `temperature` , pretože modely s uvažovaním nepodporujú ovládacie prvky vzorkovania

### Konvencie týkajúce sa modelov (dôležité)

- **Predvolený model chatu je `gpt-5-mini`** - aktuálny, nezastaraný **uvažovací** model. V roku 2026 sú staršie modely „mini“ podporujúce teplotu (`gpt-4o-mini`, `gpt-4.1-mini`) vo fáze *vyraďovania*, preto učebné osnovy štandardizujú rodinu GPT-5.
- **Modely s uvažovaním odmietajú `temperature` a `top_p`**, a používajú `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) namiesto `max_tokens`. Nepridávajte **ich** do ukážok, ktoré volajú `temperature`/`top_p`/`max_tokens` . `gpt-5-mini`.
- **Na ukážku `temperature`**, ukážky používajú model **Llama** prostredníctvom koncového bodu Microsoft Foundry Models (`Llama-3.3-70B-Instruct`) . Modely s uvažovaním usmerňujte pomocou prompt engineeringu a ovládacích prvkov uvažovania namiesto nastavení vzorkovania. (`AZURE_INFERENCE_CHAT_MODEL`).
- **Doladenie (lekcia 18)** naďalej používa `gpt-4.1-mini`: GPT-5 podporuje iba doladenie pomocou posilňovaného učenia (RFT), nie doladenie s učiteľom (SFT) uvedené tam.
- Lekcie 20 (Mistral) a 21 (Meta) naďalej používajú `temperature`/`max_tokens` pretože sú určené pre modely Mistral/a Llama, ktoré ich podporujú.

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

### Spúšťanie notebookov Jupyter

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Práca s rôznymi typmi lekcií

- **"Lekcie „Learn“**: Zameriavajú sa na dokumentáciu README.md a koncepty
- **"Lekcie „Build“**: Obsahujú funkčné ukážky kódu v Pythone a TypeScripte
- Každá lekcia obsahuje súbor README.md s teóriou, vysvetlením kódu a odkazmi na videoobsah

## Pokyny pre štýl kódu

### Python

- Používajte `python-dotenv` na správu premenných prostredia
- Importujte `openai` knižnicu na interakciu s API
- Používajte `pylint` na kontrolu štýlu kódu (niektoré ukážky používajú `# pylint: disable=all` pre jednoduchosť)
- Dodržiavajte konvencie pomenúvania PEP 8
- Ukladajte prihlasovacie údaje API do súboru `.env` , nikdy nie priamo do kódu

### TypeScript

- Používajte `dotenv` balík na premenné prostredia
- Konfiguráciu TypeScriptu nastavte v súbore `tsconfig.json` pre každú aplikáciu
- Používajte `openai` balík pre Azure OpenAI aj Microsoft Foundry Models (nasmerujte klienta na koncový bod `/openai/v1/` . Volajte)pre modely OpenAI, ako je `client.responses.create` ; pre modely, ktoré nie sú od OpenAI, použite `gpt-5-mini`napríklad Llama, Mistral `client.chat.completions.create` a pre ukážky (.) Používajte `temperature` na vývoj s automatickým opätovným načítaním
- Pred spustením zostavte projekt: `nodemon` a potom
- . `npm run build` Všeobecné konvencie `npm start`

### Udržujte ukážky kódu jednoduché a poučné

- Pridávajte komentáre vysvetľujúce kľúčové koncepty
- Kód každej lekcie by mal byť samostatný a spustiteľný
- Používajte konzistentné pomenúvanie:
- predpona pre Azure OpenAI, `aoai-` pre OpenAI API, `oai-` pre Microsoft Foundry Models `githubmodels-` predpona prevzatá zo staršieho obdobia GitHub Models (Pokyny pre dokumentáciu)

## Štýl Markdownu

### Používajte výstižné odkazy Markdown, pričom text odkazu je v hranatých zátvorkách a URL v okrúhlych zátvorkách

- Relatívne odkazy sa musia začínať na
- alebo `./` Všetky odkazy na domény Microsoftu musia obsahovať identifikátor sledovania: `../`
- Odkazy do vygenerovaného adresára `?WT.mc_id=academic-105485-koreyst`
- nepotrebujú identifikátory sledovania; cieľové súbory však musia existovať `translations/` V URL adresách nepoužívajte miestne nastavenia špecifické pre jednotlivé krajiny
- vyhnite sa (Obrázky ukladajte do priečinka `/en-us/`)
- s výstižnými názvami `./images` V názvoch súborov používajte anglické znaky, čísla a pomlčky
- Podpora prekladov

### Repozitár podporuje viac ako 40 jazykov prostredníctvom automatizovaných akcií GitHub Actions

- Preklady sa ukladajú do adresára
- . `translations/` Neodosielajte neúplné preklady
- Strojové preklady nie sú prijateľné
- Preložené obrázky sa ukladajú do adresára
- . `translated_images/` Testovanie a overovanie

## Kontroly pred odoslaním

### Tento repozitár používa na overovanie GitHub Actions. Pred odoslaním PR:

Skontrolujte odkazy v Markdown súboroch

1. **Manuálne testovanie**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Otestujte príklady v Pythone: aktivujte venv a spustite skripty**:
   - Otestujte príklady v TypeScripte:
   - Overte, či sú premenné prostredia správne nakonfigurované `npm install`, `npm run build`, `npm start`
   - Skontrolujte, či kľúče API fungujú s ukážkami kódu
   - Ukážky kódu

3. **Uistite sa, že všetok kód beží bez chýb**:
   - Ak je to relevantné, otestujte s Azure OpenAI aj OpenAI API
   - Overte, či ukážky fungujú s Microsoft Foundry Models, ak sú podporované
   - Automatizované testy

### Spustite testy zdieľaných nástrojov a regresné kontroly vedeckých ukážok z koreňového adresára repozitára:

Vedecké kontroly spúšťajú kód notebookov so skutočnými numerickými knižnicami a syntetickými

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

odpoveďami poskytovateľov. Neoverujú dostupnosť živých modelov, prihlasovacie údaje ani
správanie služby. Kontroly živých poskytovateľov vykonávajte samostatne a nikdy neukladajte ich tajné údaje do repozitára.
Pokyny pre žiadosti o začlenenie zmien

## Pred odoslaním

### Ak je to relevantné, otestujte zmeny kódu v Pythone aj TypeScripte

1. Spustite overenie Markdownu
2. spúšťa sa automaticky pri vytvorení PR (Uistite sa, že všetky URL adresy Microsoftu obsahujú identifikátory sledovania)
3. Skontrolujte, či sú relatívne odkazy platné
4. Overte, či sú obrázky správne uvedené
5. Formát názvu PR

### Používajte výstižné názvy:

- alebo `[Lesson 06] Fix Python example typo` Ak je to relevantné, uveďte čísla súvisiacich problémov: `Update README for lesson 08`
- Opis PR `Fixes #123`

### Vysvetlite, čo sa zmenilo a prečo

- Pridajte odkazy na súvisiace problémy
- Pri zmenách kódu uveďte, ktoré ukážky ste otestovali
- Pri PR s prekladmi zahrňte všetky súbory potrebné na dokončenie prekladu
- Požiadavky na prispievanie

### Podpíšte Microsoft CLA

- automaticky pri prvom PR (Pred vykonaním zmien vytvorte fork repozitára do svojho účtu)
- Jeden PR na jednu logickú zmenu
- nekombinujte nesúvisiace opravy (Ak je to možné, udržujte PR zamerané na konkrétnu tému a malé)
- Bežné pracovné postupy

## Pridanie novej ukážky kódu

### Prejdite do príslušného adresára lekcie

1. Vytvorte ukážku v podadresári
2. alebo `python/` . `typescript/` Dodržiavajte konvenciu pomenúvania:
3. Otestujte pomocou platných prihlasovacích údajov API `{provider}-{example-name}.{py|ts|js}`
4. Zdokumentujte všetky nové premenné prostredia v súbore README lekcie
5. Aktualizácia dokumentácie

### Upravte súbor README.md v adresári lekcie

1. Dodržiavajte pokyny pre Markdown
2. identifikátory sledovania, relatívne odkazy (Aktualizáciu prekladov zabezpečujú GitHub Actions)
3. neupravujte ich ručne (Overte platnosť všetkých odkazov)
4. Práca s Dev Containers

### Repozitár obsahuje

1. Skript po vytvorení automaticky nainštaluje závislosti Pythonu `.devcontainer/devcontainer.json`
2. Rozšírenia pre Python a Jupyter sú predkonfigurované
3. Prostredie je založené na
4. , pričom funkcia Pythonu vyberá Python 3.14.11 `mcr.microsoft.com/devcontainers/universal:2.13`Nasadenie a publikovanie

## Toto je vzdelávací repozitár – nemá proces nasadzovania. Učebné osnovy sa používajú prostredníctvom:

Repozitár GitHub

1. **Priamy prístup ku kódu a dokumentácii**: GitHub Codespaces
2. **Okamžité vývojové prostredie s predkonfigurovaným nastavením**: Microsoft Learn
3. **Obsah môže byť publikovaný na oficiálnej vzdelávacej platforme**: docsify
4. **Dokumentačná lokalita vytvorená zo súborov Markdown**: pozrite si (a `docsifytopdf.js` Vytvorenie dokumentačnej lokality `package.json`)

### Riešenie problémov

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Bežné problémy

### Chyby pri importe v Pythone

**Uistite sa, že je aktivované virtuálne prostredie**:
- Spustite
- Skontrolujte, či je verzia Pythonu 3.12 alebo novšia `pip install -r requirements.txt`
- odporúča sa 3.14.11 (Chyby pri zostavovaní TypeScriptu)

**Spustite**:
- v adresári konkrétnej aplikácie `npm install` Skontrolujte kompatibilitu verzie Node.js
- Vymažte
- a v prípade potreby ich znova nainštalujte `node_modules` Chyby pri overovaní API

**Overte, či súbor**:
- existuje a obsahuje správne hodnoty `.env` Skontrolujte, či sú kľúče API platné a neexpirované
- Uistite sa, že URL adresy koncových bodov sú správne pre váš región
- Chýbajúce premenné prostredia

**Skopírujte**:
- do `.env.copy` Vyplňte všetky požadované hodnoty pre lekciu, na ktorej pracujete `.env`
- Po aktualizácii reštartujte aplikáciu
- Ďalšie zdroje `.env`

## Príručka na nastavenie kurzu

- [Pokyny na prispievanie](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Pravidlá správania](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Bezpečnostné zásady](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Zbierka pokročilých ukážok kódu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Poznámky špecifické pre projekt](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Ide o

- vzdelávací repozitár **zameraný na učenie, nie na produkčný kód** Ukážky sú zámerne jednoduché a zamerané na výučbu konceptov
- Kvalita kódu je vyvážená s ohľadom na zrozumiteľnosť pri výučbe
- Každá lekcia je samostatná a možno ju absolvovať nezávisle
- Repozitár podporuje viacerých poskytovateľov API: Azure OpenAI, OpenAI, Microsoft Foundry Models a offline poskytovateľov, ako sú Foundry Local a Ollama
- .
- Obsah je viacjazyčný vďaka automatizovaným pracovným postupom prekladu
- Aktívna komunita na Discorde pre otázky a podporu

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->