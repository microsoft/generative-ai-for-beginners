# AGENTS.md

## Přehled projektu

Toto úložiště obsahuje komplexní osnovu 21 lekcí, která učí základy generativní AI a vývoj aplikací. Kurz je určen začátečníkům a pokrývá vše od základních konceptů až po tvorbu aplikací připravených k produkčnímu nasazení.

**Klíčové technologie:**
- Python 3.12+ (doporučujeme Python 3.14.11) s knihovnami: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript s Node.js a knihovnami: `openai` (Azure OpenAI a modely Microsoft Foundry, obojí prostřednictvím `/openai/v1/` koncového bodu)
- Beta verze `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK bylo ukončeno 26. 8. 2026; nepoužívejte ho – místo něj použijte `openai` SDK vůči koncovému bodu Foundry `/openai/v1/` místo něj
- Azure OpenAI Service, OpenAI API a modely Microsoft Foundry (Služba GitHub Models byla ukončena na konci července 2026)
- Notebooky Jupyter pro interaktivní výuku
- Dev Containers pro konzistentní vývojové prostředí

**Struktura úložiště:**
- 21 číslovaných adresářů lekcí (00-21) obsahujících soubory README, příklady kódu a úkoly
- Více implementací: příklady v jazycích Python, TypeScript a někdy .NET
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

Pro nová prostředí používejte Python 3.14.11. Minimální podporovaná verze je Python 3.12.
Pro lekce, které mají vlastní soubor požadavků, vytvořte samostatné prostředí.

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

Úložiště obsahuje `.devcontainer` konfiguraci pro GitHub Codespaces nebo VS Code Dev Containers:

1. Otevřete úložiště v GitHub Codespaces nebo ve VS Code s rozšířením Dev Containers
2. Dev Container automaticky:
   - Nainstaluje závislosti Pythonu ze souboru `requirements.txt`
   - Spustí skript po vytvoření (`.devcontainer/post-create.sh`)
   - Nastaví jádro Jupyter

## Postup vývoje

### Proměnné prostředí

Všechny lekce vyžadující přístup k API používají proměnné prostředí definované v `.env`:

- `OPENAI_API_KEY` - Pro OpenAI API
- `OPENAI_IMAGE_MODEL` - Volitelné přímé přepsání snímku image pro OpenAI (výchozí: `gpt-image-2.5-flare-2026-09-08`; podmínka životního cyklu zůstává otevřená)
- `AZURE_OPENAI_API_KEY` - Pro Azure OpenAI v Microsoft Foundry (Azure OpenAI Service je nyní součástí Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Adresa URL koncového bodu Azure OpenAI (koncový bod prostředku Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Název nasazení textového modelu (kandidát pro kurz: `gpt-6-luna`, verze Azure `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Název nasazení modelu embeddings (výchozí nastavení kurzu: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Samostatné nasazení image pro lekci 09; nikdy nepoužívejte nasazení textového modelu
- `AZURE_OPENAI_API_VERSION` - Verze API (výchozí: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Pro modely Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - Základní adresa URL prostředku Microsoft Foundry (např. `https://<resource-name>.services.ai.azure.com`, bez `/models` přípony) pro katalog modelů s více poskytovateli; ukázky připojují `/openai/v1/` a používají `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Klíč API pro modely Microsoft Foundry (nahrazuje ukončené `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Pouze samostatná ukázka receptu Pythonu pro lekci 06: `key` (výchozí) nebo `entra` s použitím přihlašovacích údajů Azure CLI. Ostatní ukázky používající klíč toto přepínání nečtou.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` nasazení použité samostatným receptem pro lekci 06 a `temperature` ukázky s vypnutým uvažováním
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` nasazení použité pro embeddings dokumentů i dotazů v lekci 20

### Konvence modelů (důležité)

- **Posuzujte zastarávání a ukončení podpory samostatně.** Posouzení datované **2026-12-11** se týká **2027-06-11**. Zaznamenejte poskytovatele, cestu hostingu, přesnou verzi, typ nasazení, fázi životního cyklu a data. Označení GA ani chybějící datum nezaručují podporu. Viz [kontrolní seznam životního cyklu poskytovatele](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Kandidátem pro migraci textového modelu je `gpt-6-luna`**, používající Responses API. Jeho ověřené spuštění Azure GA dne `2026-09-22` spolu s běžnou dvanáctiměsíční politikou poskytuje hranici zastarávání odvozenou z této politiky: `2027-09-22`; plánované ukončení podpory je samostatně `2028-03-11`. To podporuje období posouzení, nikoli dokončení praktických cvičení. Neodvozujte data pouze z řetězců verzí. Datum ukončení podpory embedding verze 1 nedokládá dostupnost pro nová předplatná po celé toto období. OpenAI Direct má samostatný životní cyklus.
- **Podpora vzorkování se liší podle modelu.** Lekce 04/a cvičení v lekci 06 používají `gpt-6-luna` prostřednictvím Chat Completions s `reasoning_effort="none"`, `temperature`/`top_p` a `max_completion_tokens`. Neposílejte `max_tokens` ani nepředpokládejte, že jiná uvažovací nastavení modely přijímají.
- **Zachovejte použitelnost malých rozpočtů výstupu.** Jednoduchá textová cvičení s přísnými limity tokenů vypínají uvažování (`reasoning={"effort": "none"}` pro Responses). U cvičení vyžadujících uvažování počítejte také s tokeny uvažování, nejen s viditelným výstupem. Při vracení výsledků volání funkcí zachovejte všechny položky odpovědi.
- **Zachovejte blokované cíle.** Cvičení SFT v lekci 18 a lekce 20/a generování Mistral/Meta zůstávají po dobu posouzení blokovány. Podpora inference ani RFT nenahrazuje SFT; jiný vydavatel není ekvivalentem laboratoře Mistral/Meta. Lekce 20 znovu generuje všechny vektory dokumentů/a dotazů i svůj index FAISS pomocí stejného nasazení embeddingů.
- **Image používají samostatné nasazení a API.** Kandidátní Python implementace pro lekci 09/Migrace TypeScriptu používá `gpt-image-2.5-flare` s Images API v1, střední kvalitou a výstupem PNG/v kódování base64, bez datované verze API ani staršího `response_format`. Přesný životní cyklus a ověření živého zpracování image zůstávají blokovány; cesta .NET není ověřena.
- **Foundry Local není zaměnitelný cloudový koncový bod.** Ověřená textová diagnostika CLI 0.14.0 používá `/v1/chat/completions`, nikoli cloudové `/openai/v1/responses`. Doba podpory ve verzi Preview není vyřešena. Uložená textová odpověď Phi neověřuje embeddings, image, hostované agenty, SFT, Mistral ani Meta. Na stažené váhy nikdy nevztahujte data ukončení podpory hostované služby Azure.
- **Omezte místní diagnostiku.** `19-slm/python/foundrylocal-chat.py` zjišťuje dynamický port existujícího serveru a ID modelu z mezipaměti, aniž by spouštěl server nebo stahoval modely. Použijte nativní hostitele, nikoli rozhraní loopback Codespace nebo kontejneru.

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

### Spouštění notebooků Jupyter

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Práce s různými typy lekcí

- **"Lekce „Learn“**: Zaměřují se na dokumentaci README.md a koncepty
- **"Lekce „Build“**: Obsahují funkční příklady kódu v jazycích Python a TypeScript
- Každá lekce má soubor README.md s teorií, průvodcem kódem a odkazy na videoobsah

## Pokyny pro styl kódu

### Python

- Používejte `python-dotenv` pro správu proměnných prostředí
- Importujte knihovnu `openai` pro interakci s API
- Používejte `pylint` pro lintování (některé příklady obsahují `# pylint: disable=all` pro jednoduchost)
- Dodržujte konvence pojmenování PEP 8
- Ukládejte přihlašovací údaje API do souboru `.env` , nikdy do kódu

### TypeScript

- Používejte `dotenv` balíček pro proměnné prostředí
- Konfiguraci TypeScriptu nastavte v `tsconfig.json` pro každou aplikaci
- Používejte balíček `openai` pro Azure OpenAI a modely Microsoft Foundry (nasměrujte klienta na `/openai/v1/` koncový bod). Použijte `client.responses.create` pro ukázky textu a volání funkcí s použitím `gpt-6-luna`; pro modely specifické pro poskytovatele a ukázky teploty s výslovnou konfigurací použijte `client.chat.completions.create` pro modely specifické pro poskytovatele a ukázky teploty s výslovnou konfigurací
- Používejte `nodemon` pro vývoj s automatickým opětovným načítáním
- Před spuštěním sestavte: `npm run build` a poté `npm start`

### Obecné konvence

- Udržujte příklady kódu jednoduché a výukové
- Přidávejte komentáře vysvětlující klíčové koncepty
- Kód každé lekce by měl být samostatný a spustitelný
- Používejte jednotné názvy: `aoai-` předpona pro Azure OpenAI, `oai-` pro OpenAI API, `githubmodels-` pro modely Microsoft Foundry (starší předpona zachovaná z období GitHub Models)

## Pokyny pro dokumentaci

### Styl Markdownu

- Používejte popisné odkazy Markdown, jejichž text je v hranatých závorkách a adresa URL v kulatých závorkách
- Relativní odkazy musí začínat na `./` nebo `../`
- Všechny odkazy na domény Microsoft musí obsahovat ID sledování: `?WT.mc_id=academic-105485-koreyst`
- Odkazy do vygenerovaného adresáře `translations/` ID sledování nepotřebují; cílové soubory však musí existovat
- V adresách URL nepoužívejte místní nastavení specifická pro zemi (vyhněte se `/en-us/`)
- Obrázky ukládejte do složky `./images` s popisnými názvy
- V názvech souborů používejte anglické znaky, číslice a pomlčky

### Podpora překladů

- Úložiště podporuje více než 40 jazyků prostřednictvím automatizovaných akcí GitHub Actions
- Překlady jsou uloženy v adresáři `translations/` adresáři
- Neodesílejte neúplné překlady
- Strojové překlady nejsou přijímány
- Přeložené obrázky jsou uloženy v adresáři `translated_images/` adresáři

## Testování a ověřování

### Kontroly před odesláním

Toto úložiště používá k ověřování GitHub Actions. Před odesláním PR:

1. **Zkontrolujte odkazy Markdown**:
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
   - Ověřte správnou konfiguraci proměnných prostředí
   - Zkontrolujte, že klíče API fungují s příklady kódu

3. **Příklady kódu**:
   - Zajistěte, aby veškerý kód běžel bez chyb
   - Je-li to vhodné, testujte s Azure OpenAI i OpenAI API
   - Ověřte, že příklady fungují s podporovanými modely Microsoft Foundry

### Automatizované testy

Spusťte testy sdílených utilit a regresní kontroly vědeckých ukázek z kořene úložiště:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Vědecké kontroly spouštějí kód notebooků se skutečnými numerickými knihovnami a syntetickými
odpověďmi poskytovatelů. Neověřují dostupnost živých modelů, přihlašovací údaje ani
chování služeb. Kontroly živých poskytovatelů provádějte samostatně a nikdy neukládejte jejich tajné údaje do úložiště.
Testy požadavků na model používají skutečné Python OpenAI SDK s imitovaným HTTP transportem;
ověřují serializaci požadavků a zpracování odpovědí, nikoli hostovanou inferenci.

## Pokyny pro žádosti o změnu

### Před odesláním

1. Je-li to vhodné, otestujte změny kódu v Pythonu i TypeScriptu
2. Spusťte kontrolu Markdownu (automaticky spuštěnou při PR)
3. Ověřte, že všechny adresy URL Microsoftu obsahují ID sledování
4. Zkontrolujte platnost relativních odkazů
5. Ověřte správné odkazování na obrázky

### Formát názvu PR

- Používejte popisné názvy: `[Lesson 06] Fix Python example typo` nebo `Update README for lesson 08`
- Je-li to vhodné, uveďte čísla souvisejících problémů: `Fixes #123`

### Popis PR

- Vysvětlete, co se změnilo a proč
- Odkazujte na související problémy
- U změn kódu uveďte, které příklady byly otestovány
- U PR s překlady zahrňte všechny soubory potřebné k úplnému překladu

### Požadavky na přispívání

- Podepište Microsoft CLA (automaticky při prvním PR)
- Než začnete provádět změny, vytvořte fork úložiště do svého účtu
- Jedno PR na jednu logickou změnu (Nekombinujte nesouvisející opravy)
- Pokud možno udržujte PR zaměřené a malé

## Běžné pracovní postupy

### Přidání nového příkladu kódu

1. Přejděte do příslušného adresáře lekce
2. Vytvořte příklad v podadresáři `python/` nebo `typescript/` podadresáři
3. Dodržujte konvenci pojmenování: `{provider}-{example-name}.{py|ts|js}`
4. Otestujte pomocí skutečných přihlašovacích údajů API
5. Zdokumentujte všechny nové proměnné prostředí v souboru README lekce

### Aktualizace dokumentace

1. Upravte soubor README.md v adresáři lekce
2. Dodržujte pokyny pro Markdown (ID sledování, relativní odkazy)
3. Aktualizaci překladů zajišťuje GitHub Actions (neupravujte je ručně)
4. Ověřte platnost všech odkazů

### Práce s Dev Containers

1. Úložiště obsahuje `.devcontainer/devcontainer.json`
2. Skript po vytvoření automaticky nainstaluje závislosti Pythonu
3. Rozšíření pro Python a Jupyter jsou předem nakonfigurována
4. Prostředí vychází z `mcr.microsoft.com/devcontainers/universal:2.13`, přičemž funkce Pythonu vybírá Python 3.14.11

## Nasazení a publikování

Jde o výukové úložiště – proces nasazení zde není. Osnovu kurzu lze využívat prostřednictvím:

1. **Úložiště GitHub**: Přímý přístup ke kódu a dokumentaci
2. **GitHub Codespaces**: Okamžité vývojové prostředí s předkonfigurovaným nastavením
3. **Microsoft Learn**: Obsah může být publikován na oficiální vzdělávací platformě
4. **docsify**: Web s dokumentací vytvořený v Markdownu (viz `docsifytopdf.js` a `package.json`)

### Vytvoření webu s dokumentací

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Řešení potíží

### Běžné problémy

**Chyby při importu Pythonu**:
- Zkontrolujte, zda je aktivováno virtuální prostředí
- Spusťte `pip install -r requirements.txt`
- Zkontrolujte, zda je verze Pythonu 3.12 nebo novější (doporučuje se 3.14.11)

**Chyby při sestavení TypeScriptu**:
- Spusťte `npm install` v konkrétním adresáři aplikace
- Zkontrolujte, zda je verze Node.js kompatibilní
- Vymažte `node_modules` a v případě potřeby znovu nainstalujte

**Chyby při ověřování přístupu k API**:
- Ověřte, zda `.env` soubor existuje a obsahuje správné hodnoty
- Zkontrolujte, zda jsou klíče API platné a jejich platnost nevypršela
- Zkontrolujte, zda jsou adresy URL koncových bodů správné pro váš region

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

## Poznámky ke konkrétním projektům

- Jedná se o **vzdělávací repozitář** zaměřený na učení, nikoli na produkční kód
- Příklady jsou záměrně jednoduché a zaměřené na výuku konceptů
- Kvalita kódu je vyvážena srozumitelností pro výuku
- Každá lekce je samostatná a lze ji absolvovat nezávisle
- Repozitář podporuje několik poskytovatelů API: Azure OpenAI, OpenAI, Microsoft Foundry Models a offline poskytovatele, jako jsou Foundry Local a Ollama
- Obsah je vícejazyčný a využívá automatizované pracovní postupy překladu
- Aktivní komunita na Discordu, kde můžete klást otázky a získat podporu

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->