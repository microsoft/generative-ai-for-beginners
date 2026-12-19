# AGENTS.md

## Prehľad projektu

Tento repozitár obsahuje komplexné učebné osnovy s 21 lekciami, ktoré učia základy generatívnej AI a vývoj aplikácií. Kurz je určený začiatočníkom a pokrýva všetko od základných konceptov až po tvorbu aplikácií pripravených na produkčné nasadenie.

**Kľúčové technológie:**
- Python 3.12+ (odporúča sa Python 3.14.11) s knižnicami: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript s Node.js a knižnicami: `openai` (Azure OpenAI a Microsoft Foundry Models, obe cez `/openai/v1/` koncový bod)
- beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK bolo ukončené 2026-08-26; nepoužívajte ho – namiesto toho použite `openai` SDK s koncovým bodom Foundry `/openai/v1/` namiesto toho
- Azure OpenAI Service, OpenAI API a Microsoft Foundry Models (GitHub Models bolo ukončené koncom júla 2026)
- Jupyter Notebooks na interaktívne učenie
- Dev Containers na zabezpečenie konzistentného vývojového prostredia

**Štruktúra repozitára:**
- 21 očíslovaných adresárov lekcií (00-21) obsahujúcich súbory README, ukážky kódu a zadania
- Viacero implementácií: ukážky v jazykoch Python, TypeScript a niekedy .NET
- Adresár s prekladmi do viac ako 40 jazykov
- Centralizovaná konfigurácia cez súbor `.env` súbor (použite `.env.copy` ako šablónu)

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

Pre nové prostredia použite Python 3.14.11. Minimálna podporovaná verzia Pythonu je 3.12.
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

### Nastavenie Dev Containeru (Odporúčané)

Repozitár obsahuje `.devcontainer` konfiguráciu pre GitHub Codespaces alebo VS Code Dev Containers:

1. Otvorte repozitár v GitHub Codespaces alebo vo VS Code s rozšírením Dev Containers
2. Dev Container automaticky:
   - Nainštaluje závislosti Pythonu zo súboru `requirements.txt`
   - Spustí skript po vytvorení (`.devcontainer/post-create.sh`)
   - Nastaví jadro Jupyter

## Pracovný postup vývoja

### Premenné prostredia

Všetky lekcie vyžadujúce prístup k API používajú premenné prostredia definované v `.env`:

- `OPENAI_API_KEY` - Pre OpenAI API
- `OPENAI_IMAGE_MODEL` - Voliteľné priame prepísanie snímky obrázka OpenAI (predvolené: `gpt-image-2.5-flare-2026-09-08`; brána životného cyklu zostáva otvorená)
- `AZURE_OPENAI_API_KEY` - Pre Azure OpenAI v Microsoft Foundry (Azure OpenAI Service je teraz súčasťou Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL koncového bodu Azure OpenAI (Koncový bod prostriedku Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Názov nasadenia textového modelu (kandidát kurzu: `gpt-6-luna`, verzia Azure `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Názov nasadenia modelu na vkladanie (predvolená hodnota kurzu: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Samostatné nasadenie obrázkov pre lekciu 09; nikdy nepoužívajte nasadenie textového modelu
- `AZURE_OPENAI_API_VERSION` - Verzia API (predvolené: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Pre modely Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - Základná URL prostriedku Microsoft Foundry (napr. `https://<resource-name>.services.ai.azure.com`, bez `/models` prípony) pre katalóg modelov s viacerými poskytovateľmi; ukážky pripájajú `/openai/v1/` a používajú `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Kľúč API Microsoft Foundry Models (nahrádza ukončené `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Iba samostatná ukážková receptúra Pythonu pre lekciu 06: `key` (predvolené) alebo `entra` pomocou poverení Azure CLI. Ostatné ukážky založené na kľúčoch toto prepínanie nečítajú.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` nasadenie používané samostatnou receptúrou lekcie 06 a `temperature` ukážky s vypnutým uvažovaním
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` nasadenie používané pre vkladanie dokumentov aj dopytov v lekcii 20

### Konvencie modelov (dôležité)

- **Posudzujte zastaranie a ukončenie používania samostatne.** Posúdenie z dátumu **2026-12-11** sa týka **2027-06-11**. Zaznamenajte poskytovateľa, spôsob hostovania, presnú verziu, typ nasadenia, fázu životného cyklu a dátumy. Označenie GA ani chýbajúci dátum nezaručujú podporu. Pozrite si [kontrolný zoznam životného cyklu poskytovateľa](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Kandidátom na migráciu textu je `gpt-6-luna`**, s použitím Responses API. Jeho overené spustenie Azure GA dňa `2026-09-22` spolu s bežnou dvanásťmesačnou politikou dáva hranicu zastarania odvodenú z politiky `2027-09-22`; plánované ukončenie používania je uvedené samostatne `2028-03-11`. Toto podporuje obdobie posúdenia, nie dokončenie praktických úloh. Neodvodzujte dátumy len z reťazcov verzií. Dátum ukončenia používania verzie 1 vkladania nedokazuje jej dostupnosť pre nové predplatné počas celého obdobia. OpenAI priamo má samostatný životný cyklus.
- **Podpora vzorkovania závisí od modelu.** Lekcie 04/a 06 používajú `gpt-6-luna` cez Chat Completions s `reasoning_effort="none"`, `temperature`/`top_p` a `max_completion_tokens`. Neposielajte `max_tokens` ani nepredpokladajte, že iné modely uvažovania tieto nastavenia podporujú.
- **Zachovajte použiteľnosť malých limitov výstupu.** Jednoduché textové cvičenia s prísnymi limitmi tokenov vypínajú uvažovanie (`reasoning={"effort": "none"}` pre Responses). Pri cvičeniach vyžadujúcich uvažovanie počítajte s tokenmi na uvažovanie aj s viditeľným výstupom. Pri vracaní výsledkov funkcií zachovajte všetky položky výstupu odpovede.
- **Zachovajte blokované ciele.** Cvičenie SFT v lekcii 18 a lekcie 20 a/21 týkajúce sa Mistralu/a generovania Meta zostávajú počas obdobia posúdenia blokované. Podpora inferencie ani RFT nie sú náhradou za SFT; iný vydavateľ nie je ekvivalentom laboratória Mistral/Meta. Lekcia 20 znova generuje všetky vektory dokumentov/a dopytov a svoj index FAISS s použitím rovnakého nasadenia modelu na vkladanie.
- **Obrázky používajú samostatné nasadenie a API.** Kandidátska migrácia Pythonu/a TypeScriptu pre lekciu 09 používa `gpt-image-2.5-flare` s Images API v1, strednou kvalitou a výstupom PNG/vo formáte base64, bez datovanej verzie API alebo zastaraného `response_format`. Presný životný cyklus a overenie živého generovania obrázkov zostávajú blokované; cesta .NET nie je overená.
- **Foundry Local nie je priamou náhradou cloudového koncového bodu.** Overená textová diagnostika CLI 0.14.0 používa `/v1/chat/completions`, nie cloudové `/openai/v1/responses`. Horizont podpory verzie Preview nie je vyriešený. Odpoveď Phi v texte z vyrovnávacej pamäte neoveruje vkladania, obrázky, hostovaných agentov, SFT, Mistral ani Meta. Nikdy neuplatňujte dátumy ukončenia používania Azure hostovaných modelov na stiahnuté váhy.
- **Udržujte lokálnu diagnostiku v obmedzenom rozsahu.** `19-slm/python/foundrylocal-chat.py` zistí dynamický port existujúceho servera a ID modelu z vyrovnávacej pamäte bez spustenia servera alebo sťahovania modelov. Používajte natívneho hostiteľa, nie rozhranie loopback Codespace alebo kontajnera.

### Spúšťanie ukážok Pythonu

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Spúšťanie ukážok TypeScriptu

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Spúšťanie Jupyter Notebooks

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Práca s rôznymi typmi lekcií

- **"Lekcie „Learn“**: Zamerajte sa na dokumentáciu a koncepty v README.md
- **"Lekcie „Build“**: Zahrňte funkčné ukážky kódu v Pythone a TypeScripte
- Každá lekcia obsahuje README.md s teóriou, vysvetlením kódu a odkazmi na videoobsah

## Pokyny pre štýl kódu

### Python

- Používajte `python-dotenv` na správu premenných prostredia
- Importujte `openai` knižnicu na interakciu s API
- Používajte `pylint` na kontrolu štýlu kódu (niektoré ukážky zahŕňajú `# pylint: disable=all` pre jednoduchosť)
- Dodržiavajte konvencie pomenovania PEP 8
- Ukladajte poverenia API do súboru `.env` nikdy nie priamo do kódu

### TypeScript

- Používajte `dotenv` balík pre premenné prostredia
- Konfiguráciu TypeScriptu nastavte v `tsconfig.json` pre každú aplikáciu
- Používajte balík `openai` pre Azure OpenAI a Microsoft Foundry Models (nasmerujte klienta na `/openai/v1/` koncový bod). Používajte `client.responses.create` pre ukážky textu a volania funkcií s použitím `gpt-6-luna`; používajte `client.chat.completions.create` pre modely špecifické pre poskytovateľa a ukážky s výslovne nakonfigurovanou teplotou
- Používajte `nodemon` na vývoj s automatickým opätovným načítaním
- Pred spustením zostavte: `npm run build` potom `npm start`

### Všeobecné konvencie

- Udržujte ukážky kódu jednoduché a poučné
- Pridávajte komentáre vysvetľujúce kľúčové koncepty
- Kód každej lekcie by mal byť samostatný a spustiteľný
- Používajte konzistentné pomenovanie: `aoai-` prefix pre Azure OpenAI, `oai-` pre OpenAI API, `githubmodels-` pre Microsoft Foundry Models (zachovaný zastaraný prefix z obdobia GitHub Models)

## Pokyny pre dokumentáciu

### Štýl Markdownu

- Používajte výstižné odkazy Markdownu, pričom text odkazu je v hranatých zátvorkách a URL v okrúhlych zátvorkách
- Relatívne odkazy musia začínať na `./` alebo `../`
- Všetky odkazy na domény Microsoftu musia obsahovať identifikátor sledovania: `?WT.mc_id=academic-105485-koreyst`
- Odkazy do vygenerovaného adresára `translations/` nepotrebujú identifikátory sledovania; cieľové súbory však musia existovať
- V URL adresách nepoužívajte miestne nastavenia pre konkrétne krajiny (vyhnite sa `/en-us/`)
- Obrázky ukladajte do priečinka `./images` a používajte výstižné názvy
- V názvoch súborov používajte anglické znaky, čísla a pomlčky

### Podpora prekladov

- Repozitár podporuje viac ako 40 jazykov prostredníctvom automatizovaných GitHub Actions
- Preklady sa ukladajú do adresára `translations/` adresár
- Neodosielajte čiastočné preklady
- Strojové preklady sa neprijímajú
- Preložené obrázky sa ukladajú do adresára `translated_images/` adresár

## Testovanie a overovanie

### Kontroly pred odoslaním

Tento repozitár používa na overovanie GitHub Actions. Pred odoslaním PR:

1. **Skontrolujte odkazy Markdownu**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Manuálne testovanie**:
   - Otestujte ukážky Pythonu: aktivujte venv a spustite skripty
   - Otestujte ukážky TypeScriptu: `npm install`, `npm run build`, `npm start`
   - Overte správne nastavenie premenných prostredia
   - Skontrolujte, či kľúče API fungujú s ukážkami kódu

3. **Ukážky kódu**:
   - Uistite sa, že sa všetok kód spúšťa bez chýb
   - Ak je to relevantné, otestujte s Azure OpenAI aj OpenAI API
   - Overte, či ukážky fungujú s Microsoft Foundry Models tam, kde je táto možnosť podporovaná

### Automatizované testy

Spustite testy zdieľaných nástrojov a regresné kontroly vedeckých ukážok z koreňového adresára repozitára:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Vedecké kontroly spúšťajú kód notebookov so skutočnými numerickými knižnicami a syntetickými
odpoveďami poskytovateľov. Neoverujú dostupnosť živých modelov, poverenia ani
správanie služby. Kontroly živých poskytovateľov vykonávajte oddelene a nikdy neodosielajte ich tajné údaje.
Testy požiadaviek na model používajú skutočné Python SDK OpenAI s imitovaným HTTP transportom;
overujú serializáciu požiadaviek a spracovanie odpovedí, nie inferenciu na hostovanej službe.

## Pokyny pre žiadosti o začlenenie

### Pred odoslaním

1. Ak je to relevantné, otestujte zmeny kódu v Pythone aj TypeScripte
2. Spustite kontrolu Markdownu (spúšťa sa automaticky pri PR)
3. Uistite sa, že všetky URL adresy Microsoftu obsahujú identifikátory sledovania
4. Skontrolujte platnosť relatívnych odkazov
5. Overte správne uvedenie obrázkov

### Formát názvu PR

- Používajte výstižné názvy: `[Lesson 06] Fix Python example typo` alebo `Update README for lesson 08`
- V prípade potreby uveďte čísla súvisiacich problémov: `Fixes #123`

### Opis PR

- Vysvetlite, čo sa zmenilo a prečo
- Pridajte odkazy na súvisiace problémy
- Pri zmenách kódu uveďte, ktoré ukážky boli otestované
- Pri PR s prekladmi zahrňte všetky súbory potrebné na kompletný preklad

### Požiadavky na prispievanie

- Podpíšte Microsoft CLA (automaticky pri prvom PR)
- Pred vykonaním zmien forknite repozitár do svojho účtu
- Jeden PR na jednu logickú zmenu (nekombinujte nesúvisiace opravy)
- Ak je to možné, udržujte PR zamerané na konkrétnu tému a malé

## Bežné pracovné postupy

### Pridanie novej ukážky kódu

1. Prejdite do príslušného adresára lekcie
2. Vytvorte ukážku v podadresári `python/` alebo `typescript/` podadresár
3. Dodržiavajte konvenciu pomenovania: `{provider}-{example-name}.{py|ts|js}`
4. Otestujte so skutočnými povereniami API
5. Zdokumentujte všetky nové premenné prostredia v súbore README lekcie

### Aktualizácia dokumentácie

1. Upravte README.md v adresári lekcie
2. Dodržiavajte pokyny pre Markdown (identifikátory sledovania, relatívne odkazy)
3. Aktualizácie prekladov spracúvajú GitHub Actions (neupravujte ich manuálne)
4. Skontrolujte platnosť všetkých odkazov

### Práca s Dev Containers

1. Repozitár obsahuje `.devcontainer/devcontainer.json`
2. Skript po vytvorení automaticky nainštaluje závislosti Pythonu
3. Rozšírenia pre Python a Jupyter sú predkonfigurované
4. Prostredie je založené na `mcr.microsoft.com/devcontainers/universal:2.13`, pričom funkcia Pythonu vyberá Python 3.14.11

## Nasadenie a publikovanie

Ide o vzdelávací repozitár – proces nasadenia neexistuje. Učebné osnovy sa používajú prostredníctvom:

1. **Repozitár GitHub**: Priamy prístup ku kódu a dokumentácii
2. **GitHub Codespaces**: Okamžité vývojové prostredie s predkonfigurovaným nastavením
3. **Microsoft Learn**: Obsah sa môže publikovať aj na oficiálnej vzdelávacej platforme
4. **docsify**: Dokumentačná stránka vytvorená z Markdownu (pozrite si `docsifytopdf.js` a `package.json`)

### Vytvorenie dokumentačnej stránky

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Riešenie problémov

### Bežné problémy

**Chyby pri importe v Pythone**:
- Skontrolujte, či je aktivované virtuálne prostredie
- Spustite `pip install -r requirements.txt`
- Skontrolujte, či je verzia Pythonu 3.12 alebo novšia (odporúča sa 3.14.11)

**Chyby pri zostavovaní TypeScriptu**:
- Spustite `npm install` v konkrétnom adresári aplikácie
- Skontrolujte, či je verzia Node.js kompatibilná
- Vymažte `node_modules` a v prípade potreby ich znova nainštalujte

**Chyby pri overovaní API**:
- Overte, či `.env` súbor existuje a obsahuje správne hodnoty
- Skontrolujte, či sú kľúče API platné a či nevypršala ich platnosť
- Uistite sa, že adresy URL koncových bodov sú správne pre váš región

**Chýbajúce premenné prostredia**:
- Skopírujte `.env.copy` do `.env`
- Vyplňte všetky požadované hodnoty pre lekciu, na ktorej pracujete
- Po aktualizácii reštartujte aplikáciu `.env`

## Ďalšie zdroje

- [Sprievodca nastavením kurzu](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Pokyny na prispievanie](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Pravidlá správania](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Bezpečnostné zásady](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI na Discorde](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Zbierka pokročilých ukážok kódu](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Poznámky ku konkrétnemu projektu

- Toto je **vzdelávací repozitár** zameraný na učenie, nie na produkčný kód
- Príklady sú zámerne jednoduché a zamerané na výučbu konceptov
- Kvalita kódu sa vyvažuje s jeho zrozumiteľnosťou na vzdelávacie účely
- Každá lekcia je samostatná a možno ju absolvovať nezávisle
- Repozitár podporuje viacerých poskytovateľov API: Azure OpenAI, OpenAI, Microsoft Foundry Models a offline poskytovateľov, ako sú Foundry Local a Ollama
- Obsah je viacjazyčný a prekladové procesy sú automatizované
- Aktívna komunita na Discorde, kde môžete klásť otázky a získať podporu

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->