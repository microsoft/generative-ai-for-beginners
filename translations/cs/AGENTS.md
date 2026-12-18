# AGENTS.md

## Přehled projektu

Toto úložiště obsahuje komplexní osnovu 21 lekcí, která vyučuje základy generativní AI a vývoj aplikací. Kurz je určen začátečníkům a zahrnuje vše od základních konceptů až po tvorbu aplikací připravených pro produkční nasazení.

**Klíčové technologie:**
- Python 3.12+ (doporučená verze Pythonu 3.14.11) s knihovnami: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript s Node.js a knihovnami: `openai` (Azure OpenAI a modely Microsoft Foundry, obojí prostřednictvím `/openai/v1/` koncového bodu)
- Beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK bylo ukončeno 26. 8. 2026; nepoužívejte ho – místo něj použijte `openai` SDK pro Foundry `/openai/v1/` koncový bod
- Azure OpenAI Service, OpenAI API a modely Microsoft Foundry (GitHub Models bylo ukončeno na konci července 2026)
- Notebooky Jupyter pro interaktivní výuku
- Dev Containers pro jednotné vývojové prostředí

**Struktura úložiště:**
- 21 očíslovaných adresářů lekcí (00-21) obsahujících soubory README, ukázky kódu a zadání
- Více implementací: ukázky v Pythonu, TypeScriptu a někdy také .NET
- Adresář překladů s více než 40 jazykovými verzemi
- Centralizovaná konfigurace prostřednictvím souboru `.env` souboru (použijte `.env.copy` jako šablonu)

## Příkazy pro nastavení

### Počáteční nastavení úložiště

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Nastavení prostředí Python

Pro nová prostředí použijte Python 3.14.11. Minimální podporovaná verze je Python 3.12.
Pro lekce s vlastním souborem požadavků vytvořte samostatné prostředí.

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

### Nastavení Dev Containeru (Doporučeno)

Úložiště obsahuje konfiguraci `.devcontainer` pro GitHub Codespaces nebo VS Code Dev Containers:

1. Otevřete úložiště v GitHub Codespaces nebo ve VS Code s rozšířením Dev Containers
2. Dev Container automaticky:
   - Nainstaluje závislosti Pythonu z `requirements.txt`
   - Spustí skript po vytvoření kontejneru (`.devcontainer/post-create.sh`)
   - Nastaví kernel Jupyter

## Pracovní postup vývoje

### Proměnné prostředí

Všechny lekce vyžadující přístup k API používají proměnné prostředí definované v `.env`:

- `OPENAI_API_KEY` - Pro OpenAI API
- `AZURE_OPENAI_API_KEY` - Pro Azure OpenAI v Microsoft Foundry (Azure OpenAI Service je nyní součástí Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Adresa URL koncového bodu Azure OpenAI (Koncový bod prostředku Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Název nasazení modelu pro dokončování chatu (výchozí hodnota kurzu: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Název nasazení modelu pro vkládání (výchozí hodnota kurzu: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Verze API (výchozí hodnota: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Pro modely Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - Základní adresa URL prostředku Microsoft Foundry (např. `https://<resource-name>.services.ai.azure.com`, bez přípony `/models` přípona) pro katalog modelů s více poskytovateli; ukázky přidávají `/openai/v1/` a používají `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Klíč API Microsoft Foundry Models (nahrazuje ukončené `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Model bez uvažování (např. `Llama-3.3-70B-Instruct`) používaný ukázkami `temperature` ukázek, protože modely s uvažováním nepodporují ovládací prvky vzorkování

### Konvence pro modely (důležité)

- **Výchozí model chatu je `gpt-5-mini`** - aktuální, nezastaralý model **s uvažováním** . V roce 2026 jsou starší modely „mini“ podporující parametr temperature (`gpt-4o-mini`, `gpt-4.1-mini`) ve fázi *vyřazování*, proto osnova kurzu standardizuje rodinu GPT-5.
- **Modely s uvažováním odmítají parametry `temperature` a `top_p`**, a používají `max_output_tokens` (Responses API) / `max_completion_tokens` (dokončování chatu) místo `max_tokens`. Nepřidávejte **parametr** do `temperature`/`top_p`/`max_tokens` ukázek volajících `gpt-5-mini`.
- **Pro demonstraci `temperature`**, ukázky používají model **Llama** prostřednictvím koncového bodu Microsoft Foundry Models (`Llama-3.3-70B-Instruct`) model (`AZURE_INFERENCE_CHAT_MODEL`). Modely s uvažováním směrujte pomocí prompt engineeringu a ovládacích prvků uvažování, nikoli pomocí parametrů vzorkování.
- **Jemné doladění (lekce 18)** zachovává `gpt-4.1-mini`: GPT-5 podporuje pouze jemné doladění pomocí posilovaného učení (RFT), nikoli jemné doladění s dohledem (SFT) předvedené v této lekci.
- Lekce 20 (Mistral) a 21 (Meta) zachovávají `temperature`/`max_tokens` , protože se zaměřují na modely Mistral/a Llama, které je podporují.

### Spouštění ukázek v Pythonu

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Spouštění ukázek v TypeScriptu

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Spouštění notebooků Jupyter

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Práce s různými typy lekcí

- **"Lekce „Learn“**: Zaměřují se na dokumentaci README.md a koncepty
- **"Lekce „Build“**: Obsahují funkční ukázky kódu v Pythonu a TypeScriptu
- Každá lekce obsahuje soubor README.md s teorií, průvodcem kódem a odkazy na videoobsah

## Pokyny ke stylu kódu

### Python

- Používejte `python-dotenv` pro správu proměnných prostředí
- Importujte knihovnu `openai` pro interakci s API
- Používejte `pylint` pro kontrolu stylu kódu (některé ukázky pro zjednodušení obsahují `# pylint: disable=all` pro jednoduchost)
- Dodržujte konvence pojmenování PEP 8
- Ukládejte přihlašovací údaje k API do souboru `.env` , nikdy ne do kódu

### TypeScript

- Používejte `dotenv` balíček pro proměnné prostředí
- Konfiguraci TypeScriptu nastavte v souboru `tsconfig.json` pro každou aplikaci
- Používejte balíček `openai` pro Azure OpenAI i Microsoft Foundry Models (nastavte klienta tak, aby používal koncový bod `/openai/v1/` endpoint). Použijte `client.responses.create` pro modely OpenAI, například `gpt-5-mini`; pro modely jiných poskytovatelů než OpenAI použijte `client.chat.completions.create` pro modely mimo OpenAI (např. Llama, Mistral) a pro ukázky `temperature` ukázky
- Používejte `nodemon` pro vývoj s automatickým opětovným načítáním
- Před spuštěním sestavte: `npm run build` poté `npm start`

### Obecné konvence

- Udržujte ukázky kódu jednoduché a vzdělávací
- Doplňujte komentáře vysvětlující klíčové koncepty
- Kód každé lekce by měl být samostatný a spustitelný
- Používejte jednotné pojmenování: `aoai-` předpona pro Azure OpenAI, `oai-` pro OpenAI API, `githubmodels-` pro Microsoft Foundry Models (zachovaná starší předpona z doby GitHub Models)

## Pokyny k dokumentaci

### Styl Markdownu

- Používejte výstižné odkazy Markdown, s textem odkazu v hranatých závorkách a adresou URL v závorkách
- Relativní odkazy musí začínat na `./` nebo `../`
- Všechny odkazy na domény Microsoftu musí obsahovat ID sledování: `?WT.mc_id=academic-105485-koreyst`
- Odkazy do vygenerovaného adresáře `translations/` ID sledování nepotřebují; cílové soubory ale musí existovat
- V adresách URL nepoužívejte místní nastavení pro konkrétní zemi (vyhněte se `/en-us/`)
- Obrázky ukládejte do složky `./images` s výstižnými názvy
- V názvech souborů používejte anglické znaky, číslice a pomlčky

### Podpora překladů

- Úložiště podporuje více než 40 jazyků prostřednictvím automatizovaných akcí GitHub Actions
- Překlady se ukládají do adresáře `translations/` adresář
- Neodesílejte neúplné překlady
- Strojové překlady nejsou přijímány
- Přeložené obrázky se ukládají do adresáře `translated_images/` adresář

## Testování a ověřování

### Kontroly před odesláním

Toto úložiště používá k ověřování GitHub Actions. Před odesláním žádostí PR:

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
   - Otestujte ukázky v Pythonu: aktivujte venv a spusťte skripty
   - Otestujte ukázky v TypeScriptu: `npm install`, `npm run build`, `npm start`
   - Ověřte správné nastavení proměnných prostředí
   - Zkontrolujte, zda klíče API fungují s ukázkami kódu

3. **Ukázky kódu**:
   - Zajistěte, aby se veškerý kód spouštěl bez chyb
   - Je-li to relevantní, otestujte s Azure OpenAI i OpenAI API
   - Ověřte, zda ukázky fungují s Microsoft Foundry Models, pokud jsou podporovány

### Automatizované testy

Spusťte testy sdílených utilit a regresní kontroly vědeckých ukázek z kořenového adresáře úložiště:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Vědecké kontroly spouštějí kód notebooku se skutečnými numerickými knihovnami a syntetickými odpověďmi
poskytovatelů. Neověřují dostupnost živých modelů, přihlašovací údaje ani chování
služby. Kontroly živých poskytovatelů provádějte odděleně a nikdy neukládejte jejich tajné údaje do úložiště.

## Pokyny pro žádosti PR

### Před odesláním

1. Je-li to relevantní, otestujte změny kódu v Pythonu i TypeScriptu
2. Spusťte kontrolu Markdownu (spouštěnou automaticky při žádosti PR)
3. Zajistěte, aby všechny adresy URL Microsoftu obsahovaly ID sledování
4. Zkontrolujte platnost relativních odkazů
5. Ověřte správné odkazování na obrázky

### Formát názvu žádosti PR

- Používejte výstižné názvy: `[Lesson 06] Fix Python example typo` nebo `Update README for lesson 08`
- V příslušných případech uveďte čísla požadavků: `Fixes #123`

### Popis žádosti PR

- Vysvětlete, co se změnilo a proč
- Odkazujte na související požadavky
- U změn kódu uveďte, které ukázky byly otestovány
- U žádostí PR s překlady zahrňte všechny soubory potřebné pro úplný překlad

### Požadavky na přispívání

- Podepište smlouvu Microsoft CLA (automaticky při první žádosti PR)
- Než začnete provádět změny, vytvořte si fork úložiště do svého účtu
- Jedna žádost PR na jednu logickou změnu (Nekombinujte nesouvisející opravy)
- Pokud možno udržujte žádosti PR zaměřené a malé

## Běžné pracovní postupy

### Přidání nové ukázky kódu

1. Přejděte do příslušného adresáře lekce
2. Vytvořte ukázku v podadresáři `python/` nebo `typescript/` podadresáři
3. Dodržujte konvenci pojmenování: `{provider}-{example-name}.{py|ts|js}`
4. Otestujte s platnými přihlašovacími údaji API
5. V souboru README lekce zdokumentujte všechny nové proměnné prostředí

### Aktualizace dokumentace

1. Upravte soubor README.md v adresáři lekce
2. Dodržujte pokyny pro Markdown (ID sledování, relativní odkazy)
3. Aktualizaci překladů zajišťuje GitHub Actions (neupravujte je ručně)
4. Ověřte platnost všech odkazů

### Práce s Dev Containers

1. Úložiště obsahuje `.devcontainer/devcontainer.json`
2. Skript po vytvoření automaticky nainstaluje závislosti Pythonu
3. Rozšíření pro Python a Jupyter jsou předem nakonfigurována
4. Prostředí je založeno na `mcr.microsoft.com/devcontainers/universal:2.13`, přičemž funkce Pythonu vybírá Python 3.14.11

## Nasazení a publikování

Jde o vzdělávací úložiště – žádný proces nasazení neexistuje. Osnovu kurzu lze využít prostřednictvím:

1. **Úložiště GitHub**: Přímý přístup ke kódu a dokumentaci
2. **GitHub Codespaces**: Okamžité vývojové prostředí s přednastavenou konfigurací
3. **Microsoft Learn**: Obsah může být zařazen na oficiální vzdělávací platformu
4. **docsify**: Dokumentační web vytvořený z Markdownu (viz `docsifytopdf.js` a `package.json`)

### Vytvoření dokumentačního webu

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Řešení problémů

### Časté problémy

**Chyby při importu v Pythonu**:
- Zkontrolujte, zda je aktivní virtuální prostředí
- Spusťte `pip install -r requirements.txt`
- Zkontrolujte, zda je verze Pythonu 3.12 nebo novější (doporučuje se 3.14.11)

**Chyby při sestavování TypeScriptu**:
- Spusťte `npm install` v adresáři příslušné aplikace
- Zkontrolujte kompatibilitu verze Node.js
- Vymažte `node_modules` a v případě potřeby proveďte opětovnou instalaci

**Chyby ověřování API**:
- Ověřte, že soubor `.env` existuje a obsahuje správné hodnoty
- Zkontrolujte platnost klíčů API a ověřte, že jejich platnost nevypršela
- Zkontrolujte správnost adres URL koncových bodů pro váš region

**Chybějící proměnné prostředí**:
- Zkopírujte `.env.copy` do `.env`
- Vyplňte všechny požadované hodnoty pro lekci, na které pracujete
- Po aktualizaci aplikaci restartujte `.env`

## Další zdroje

- [Průvodce nastavením kurzu](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Pokyny pro přispívání](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Kodex chování](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Zásady zabezpečení](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Sbírka pokročilých ukázek kódu](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Poznámky ke konkrétnímu projektu

- Jde o **vzdělávací úložiště** zaměřené na výuku, nikoli na produkční kód
- Ukázky jsou záměrně jednoduché a zaměřené na výuku konceptů
- Kvalita kódu je vyvážena srozumitelností pro výuku
- Každá lekce je samostatná a lze ji absolvovat nezávisle
- Úložiště podporuje více poskytovatelů API: Azure OpenAI, OpenAI, Microsoft Foundry Models a poskytovatele pro offline použití, jako jsou Foundry Local a Ollama
- Obsah je vícejazyčný díky automatizovaným překladovým procesům
- Aktivní komunita na Discordu pro dotazy a podporu

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->