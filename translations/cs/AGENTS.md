# AGENTS.md

## Přehled projektu

Tento repozitář obsahuje komplexní učební osnovu o 21 lekcích, která vyučuje základy generativní AI a vývoj aplikací. Kurz je určen začátečníkům a pokrývá vše od základních pojmů po vytváření aplikací připravených k produkčnímu nasazení.

**Klíčové technologie:**
- Python 3.9+ s knihovnami: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript s Node.js a knihovnami: `openai` (Azure OpenAI a Microsoft Foundry Models, obojí prostřednictvím koncového bodu `/openai/v1/` – koncový bod)
- Beta verze SDK `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) byla ukončena 26. 8. 2026; nepoužívejte ji – místo ní použijte SDK `openai` s koncovým bodem Foundry `/openai/v1/` – koncový bod
- Azure OpenAI Service, OpenAI API a Microsoft Foundry Models (GitHub Models byl ukončen na konci července 2026)
- Jupyter Notebooks pro interaktivní výuku
- Dev Containers pro konzistentní vývojové prostředí

**Struktura repozitáře:**
- 21 očíslovaných adresářů lekcí (00-21) obsahujících soubory README, příklady kódu a zadání
- Více implementací: příklady v Pythonu, TypeScriptu a někdy i .NET
- Adresář překladů s více než 40 jazykovými verzemi
- Centralizovaná konfigurace prostřednictvím souboru `.env` – soubor (jako šablonu použijte `.env.copy` – šablona)

## Příkazy pro nastavení

### Počáteční nastavení repozitáře

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Nastavení prostředí Python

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

### Node.js/Nastavení TypeScriptu

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Nastavení Dev Container (Doporučeno)

Repozitář obsahuje `.devcontainer` konfiguraci pro GitHub Codespaces nebo VS Code Dev Containers:

1. Otevřete repozitář v GitHub Codespaces nebo ve VS Code s rozšířením Dev Containers
2. Dev Container automaticky:
   - Nainstaluje závislosti Pythonu ze souboru `requirements.txt`
   - Spustí skript po vytvoření (`.devcontainer/post-create.sh`)
   - Nastaví jádro Jupyter

## Vývojový postup

### Proměnné prostředí

Všechny lekce vyžadující přístup k API používají proměnné prostředí definované v `.env`:

- `OPENAI_API_KEY` – pro OpenAI API
- `AZURE_OPENAI_API_KEY` – pro Azure OpenAI v Microsoft Foundry (Azure OpenAI Service je nyní součástí Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` – URL koncového bodu Azure OpenAI (koncový bod prostředku Foundry)
- `AZURE_OPENAI_DEPLOYMENT` – název nasazení modelu pro dokončování chatu (výchozí hodnota kurzu: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` – název nasazení modelu pro embeddingy (výchozí hodnota kurzu: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` – verze API (výchozí hodnota: `2024-10-21`)
- `HUGGING_FACE_API_KEY` – pro modely Hugging Face
- `AZURE_INFERENCE_ENDPOINT` – základní URL prostředku Microsoft Foundry (např. `https://<resource-name>.services.ai.azure.com`, bez `/models` jako přípony) pro katalog modelů od více poskytovatelů; příklady připojují `/openai/v1/` a používají SDK `openai` – SDK
- `AZURE_INFERENCE_CREDENTIAL` – klíč API pro Microsoft Foundry Models (nahrazuje ukončený `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` – model bez uvažování (např. `Llama-3.3-70B-Instruct`) používaný v příkladech `temperature` , protože modely s uvažováním nepodporují nastavení vzorkování

### Konvence pro modely (důležité)

- **Výchozím modelem pro chat je `gpt-5-mini`** – aktuální, nezastaralý model **s uvažováním** . Od roku 2026 se starší modely „mini“ podporující nastavení teploty (`gpt-4o-mini`, `gpt-4.1-mini`) postupně *vyřazují*, proto učební osnova standardizuje řadu GPT-5.
- **Modely s uvažováním odmítají `temperature` a `top_p`**, a používají `max_output_tokens` (Responses API) / `max_completion_tokens` (dokončování chatu) místo `max_tokens`. **Nepřidávejte** parametry `temperature`/`top_p`/`max_tokens` do příkladů, které volají `gpt-5-mini`.
- **Pro ukázku `temperature`**, používají příklady model **Llama** – model (`Llama-3.3-70B-Instruct`) prostřednictvím koncového bodu Microsoft Foundry Models (`AZURE_INFERENCE_CHAT_MODEL`). Modely s uvažováním řiďte pomocí návrhu promptů a nastavení uvažování namísto parametrů vzorkování.
- **Dolaďování (lekce 18)** ponechává `gpt-4.1-mini`: GPT-5 podporuje pouze dolaďování pomocí zpětnovazebního učení (RFT), nikoli dolaďování s učitelem (SFT) které je tam uvedeno.
- Lekce 20 (Mistral) a 21 (Meta) ponechávají `temperature`/`max_tokens` protože cílí na modely Mistral/Llama, které je podporují.

### Spouštění příkladů v Pythonu

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Spouštění příkladů v TypeScriptu

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Spouštění Jupyter Notebooks

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Práce s různými typy lekcí

- **"lekce Learn**: Zaměřují se na dokumentaci README.md a koncepty
- **"lekce Build**: Obsahují funkční příklady kódu v Pythonu a TypeScriptu
- Každá lekce obsahuje soubor README.md s teorií, průvodci kódem a odkazy na videa

## Pravidla stylu kódu

### Python

- Používejte `python-dotenv` pro správu proměnných prostředí
- Importujte `openai` knihovnu pro komunikaci s API
- Používejte `pylint` pro lintování (některé příklady pro jednoduchost obsahují `# pylint: disable=all` – pro jednoduchost)
- Dodržujte konvence pojmenování PEP 8
- Přihlašovací údaje k API ukládejte do souboru `.env` , nikdy ne do kódu

### TypeScript

- Používejte balíček `dotenv` pro proměnné prostředí
- Konfigurace TypeScriptu je v `tsconfig.json` pro každou aplikaci
- Používejte balíček `openai` pro Azure OpenAI i Microsoft Foundry Models (nasměrujte klienta na koncový bod `/openai/v1/` – koncový bod). Volejte `client.responses.create` pro modely OpenAI, například `gpt-5-mini`; použijte `client.chat.completions.create` pro modely jiných poskytovatelů než OpenAI (např. Llama, Mistral) a pro ukázky `temperature` – ukázky
- Používejte `nodemon` pro vývoj s automatickým opětovným načítáním
- Před spuštěním sestavte: `npm run build` poté `npm start`

### Obecné konvence

- Udržujte příklady kódu jednoduché a názorné
- Přidávejte komentáře vysvětlující klíčové koncepty
- Kód každé lekce by měl být samostatný a spustitelný
- Používejte konzistentní pojmenování: `aoai-` jako předponu pro Azure OpenAI, `oai-` pro OpenAI API, `githubmodels-` pro Microsoft Foundry Models (starší předpona zachovaná z éry GitHub Models)

## Pravidla pro dokumentaci

### Styl Markdownu

- Všechny URL musí být zapsány ve formátu `[text](../../url)` bez nadbytečných mezer
- Relativní odkazy musí začínat na `./` nebo `../`
- Všechny odkazy na domény Microsoftu musí obsahovat ID sledování: `?WT.mc_id=academic-105485-koreyst`
- V URL nepoužívejte národní jazykové varianty (vyhněte se `/en-us/`)
- Obrázky ukládejte do složky `./images` s popisnými názvy
- V názvech souborů používejte anglické znaky, číslice a pomlčky

### Podpora překladů

- Repozitář podporuje více než 40 jazyků prostřednictvím automatizovaných GitHub Actions
- Překlady jsou uloženy v adresáři `translations/` – adresář
- Nezasílejte částečné překlady
- Strojové překlady nejsou přijímány
- Přeložené obrázky jsou uloženy v adresáři `translated_images/` – adresář

## Testování a ověřování

### Kontroly před odesláním

Tento repozitář používá k ověřování GitHub Actions. Před odesláním PR:

1. **Zkontrolujte odkazy v Markdownu**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Ruční testování**:
   - Otestujte příklady v Pythonu: aktivujte venv a spusťte skripty
   - Otestujte příklady v TypeScriptu: `npm install`, `npm run build`, `npm start`
   - Ověřte správné nastavení proměnných prostředí
   - Zkontrolujte, zda klíče API fungují s příklady kódu

3. **Příklady kódu**:
   - Ujistěte se, že veškerý kód běží bez chyb
   - Tam, kde je to relevantní, otestujte Azure OpenAI i OpenAI API
   - Ověřte, že příklady fungují s Microsoft Foundry Models tam, kde je to podporováno

### Žádné automatizované testy

Toto je vzdělávací repozitář zaměřený na návody a příklady. Nejsou zde žádné jednotkové ani integrační testy ke spuštění. Ověřování spočívá především v:
- Ručním testování příkladů kódu
- Ověřování Markdownu pomocí GitHub Actions
- Kontrole vzdělávacího obsahu komunitou

## Pravidla pro pull requesty

### Před odesláním

1. Tam, kde je to relevantní, otestujte změny kódu v Pythonu i TypeScriptu
2. Spusťte ověření Markdownu (spouští se automaticky při PR)
3. Ujistěte se, že všechny URL Microsoftu obsahují ID sledování
4. Zkontrolujte platnost relativních odkazů
5. Ověřte správné odkazy na obrázky

### Formát názvu PR

- Používejte popisné názvy: `[Lesson 06] Fix Python example typo` nebo `Update README for lesson 08`
- Tam, kde je to relevantní, uvádějte čísla issues: `Fixes #123`

### Popis PR

- Vysvětlete, co se změnilo a proč
- Odkazujte na související issues
- U změn kódu uveďte, které příklady byly otestovány
- U PR s překladem zahrňte všechny soubory potřebné pro úplný překlad

### Požadavky na příspěvky

- Podepište Microsoft CLA (automaticky při prvním PR)
- Před provedením změn vytvořte fork repozitáře ve svém účtu
- Jeden PR na jednu logickou změnu (nekombinujte nesouvisející opravy)
- Pokud možno udržujte PR malé a věcně zaměřené

## Běžné pracovní postupy

### Přidání nového příkladu kódu

1. Přejděte do adresáře příslušné lekce
2. Vytvořte příklad v podadresáři `python/` nebo `typescript/` – podadresář
3. Dodržujte konvenci pojmenování: `{provider}-{example-name}.{py|ts|js}`
4. Otestujte se skutečnými přihlašovacími údaji k API
5. Všechny nové proměnné prostředí zdokumentujte v README lekce

### Aktualizace dokumentace

1. Upravte README.md v adresáři lekce
2. Dodržujte pravidla Markdownu (ID sledování, relativní odkazy)
3. Aktualizace překladů zajišťují GitHub Actions (neupravujte je ručně)
4. Ověřte platnost všech odkazů

### Práce s Dev Containers

1. Repozitář obsahuje `.devcontainer/devcontainer.json`
2. Skript po vytvoření automaticky instaluje závislosti Pythonu
3. Rozšíření pro Python a Jupyter jsou předem nakonfigurována
4. Prostředí je založeno na `mcr.microsoft.com/devcontainers/universal:2.11.2`

## Nasazení a publikování

Toto je vzdělávací repozitář – neexistuje žádný proces nasazení. Učební osnova je využívána prostřednictvím:

1. **GitHub Repository**: Přímý přístup ke kódu a dokumentaci
2. **GitHub Codespaces**: Okamžitě dostupné vývojové prostředí s předem připravenou konfigurací
3. **Microsoft Learn**: Obsah může být publikován na oficiální vzdělávací platformě
4. **docsify**: Dokumentační web vytvořený z Markdownu (viz `docsifytopdf.js` a `package.json`)

### Sestavení dokumentačního webu

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Řešení problémů

### Běžné problémy

**Chyby importu v Pythonu**:
- Ujistěte se, že je aktivováno virtuální prostředí
- Spusťte `pip install -r requirements.txt`
- Zkontrolujte, že verze Pythonu je 3.9 nebo novější

**Chyby sestavení TypeScriptu**:
- Spusťte `npm install` v adresáři příslušné aplikace
- Zkontrolujte, zda je verze Node.js kompatibilní
- Vymažte `node_modules` a v případě potřeby proveďte opětovnou instalaci

**Chyby ověřování API**:
- Ověřte, že soubor `.env` existuje a obsahuje správné hodnoty
- Zkontrolujte, zda jsou klíče API platné a nevypršela jejich platnost
- Ujistěte se, že URL koncových bodů odpovídají vaší oblasti

**Chybějící proměnné prostředí**:
- Zkopírujte `.env.copy` do `.env`
- Vyplňte všechny požadované hodnoty pro lekci, na které pracujete
- Po aktualizaci restartujte aplikaci `.env`

## Další zdroje

- [Průvodce nastavením kurzu](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Pravidla pro přispívání](./CONTRIBUTING.md)
- [Kodex chování](./CODE_OF_CONDUCT.md)
- [Bezpečnostní zásady](./SECURITY.md)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Sbírka pokročilých příkladů kódu](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Poznámky specifické pro projekt

- Toto je **vzdělávací repozitář** zaměřený na výuku, nikoli na produkční kód
- Příklady jsou záměrně jednoduché a zaměřené na výuku konceptů
- Kvalita kódu je vyvážena srozumitelností pro výuku
- Každá lekce je samostatná a lze ji absolvovat nezávisle
- Repozitář podporuje více poskytovatelů API: Azure OpenAI, OpenAI, Microsoft Foundry Models a offline poskytovatele jako Foundry Local a Ollama
- Obsah je vícejazyčný a používá automatizované postupy překladu
- Aktivní komunita na Discordu pro dotazy a podporu

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->