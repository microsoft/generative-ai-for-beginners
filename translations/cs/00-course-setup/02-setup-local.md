# Místní nastavení 🖥️

**Tento průvodce použijte, pokud chcete vše spouštět na vlastním notebooku.**   
Máte dvě možnosti: **(A) nativní Python + virtuální prostředí** nebo **(B) kontejner VS Code Dev Container s Dockerem**.  
Vyberte si, co vám připadá jednodušší – obě možnosti vedou ke stejným lekcím.

## 1. Předpoklady

| Nástroj               | Verze / Poznámky                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) doporučeno; minimálně Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) pro ukázky TypeScriptu v lekcích 6–9 a 11 |
| **Git**            | Nejnovější (je součástí Xcode / Git pro Windows / správce balíčků Linuxu)                   |
| **VS Code**        | Volitelné, ale doporučené <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Pouze* pro možnost B. Bezplatná instalace: <https://docs.docker.com/desktop/>                |

> 💡 **Tip** – Ověřte nástroje v terminálu:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

U ukázek TypeScriptu zkontrolujte `node --version` před instalací závislostí. V adresáři každé ukázky spusťte `npm ci`, `npm run build`, a `npm start`. Zachovejte přiložený kompilátor TypeScript 5: ukázky používají `ts-node`, které vyžaduje API kompilátoru, jež TypeScript 7 neposkytuje.

Projekt Pythonu poskytuje pro Python 3.14 opravy chyb a zabezpečení. Python
3.12 a 3.13 jsou nadále podporovány bezpečnostními aktualizacemi, ale nejsou doporučeným
výchozím bodem pro nové prostředí. Při výběru interpretru se podívejte na [stav verzí Pythonu](https://devguide.python.org/versions/)
.

Začněte doporučenou verzí, místo abyste předpokládali, že novější vydání Pythonu
má balíčky pro každou lekci. Zejména knihovna FAISS používaná v lekci 20
vyžaduje sestavení pro vaši verzi Pythonu a operační systém.

## 2. Možnost A – nativní Python (nejrychlejší)

### Krok 1 Naklonujte toto úložiště

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Krok 2 Vytvořte a aktivujte virtuální prostředí

Nejprve spusťte `python --version` a zjistěte, který interpret používá váš terminál.
Pokud aktualizujete stávající prostředí, vytvořte nové pomocí novější instalace
Pythonu, místo abyste kopírovali staré prostředí. Virtuální prostředí
udržuje balíčky tohoto kurzu oddělené od ostatních projektů.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Výzva by nyní měla začínat na (.venv)— to znamená, že jste uvnitř prostředí.

### Krok 3 Nainstalujte závislosti

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Pokud má lekce vlastní `requirements.txt`, vytvořte pro ni samostatné virtuální prostředí
a místo toho nainstalujte tento soubor. Tím zůstanou verze její sady SDK pohromadě;
například lekce 17 používá samostatně uzamčenou sadu Agent Framework.

Přejděte k části 3 o [klíčích API](#3-add-your-api-keys)

## 2. Možnost B – VS Code Dev Container (Docker)

Toto úložiště a kurz jsme připravili pomocí [vývojového kontejneru](https://containers.dev?WT.mc_id=academic-105485-koreyst) který obsahuje nástroje .NET, Node.js a Java z univerzálního obrazu a vybírá Python 3.14.11. Konfigurace je v souboru `.devcontainer/devcontainer.json`. Při otevírání zápisníku vyberte jádro **Python (kurzu GenAI)** .

>**Proč zvolit tuto možnost?**
>Stejné prostředí jako v Codespaces; žádné rozdíly v závislostech.

### Krok 0 Nainstalujte doplňky

Ověřte, že ```docker --version``` Docker Desktop funguje.
Rozšíření VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Krok 1 Otevřete úložiště ve VS Code

Soubor ▸ Otevřít složku… → generative-ai-for-beginners

VS Code rozpozná .devcontainer/ a zobrazí výzvu.

### Krok 2 Znovu otevřete v kontejneru

Klikněte na „Znovu otevřít v kontejneru“. První sestavení může trvat několik minut, než se nainstaluje Python a balíčky kurzu.
Až se zobrazí výzva terminálu, budete uvnitř kontejneru.

## 2. Možnost C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) je odlehčený instalační program pro instalaci [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythonu i několika balíčků.
Conda je správce balíčků, který usnadňuje nastavení a přepínání mezi různými virtuálními prostředími Pythonu [**virtuální prostředí**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) a balíčky. Hodí se také k instalaci balíčků, které nejsou dostupné prostřednictvím `pip`.

### Krok 0 Nainstalujte Minicondu

Postupujte podle [průvodce instalací MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) a nastavte ji.

```bash
conda --version
```

### Krok 1 Vytvořte virtuální prostředí

Použijte dodaný `.devcontainer/environment.yml` soubor z kořenového adresáře úložiště.

### Krok 2 Naplňte soubor prostředí

Soubor vybírá nejnovější opravnou verzi Pythonu 3.14 dostupnou v kanálu Conda `defaults`
. Balíčky Conda mohou být dostupné později než vydání na Python.org; pokud potřebujete ihned přesně interpret Pythonu 3.14.11, použijte možnost A
.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Krok 3 Vytvořte prostředí Conda

Spusťte níže uvedené příkazy v terminálu/příkazového řádku

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Pokud narazíte na problémy, nahlédněte do [průvodce prostředími Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

## 2. Možnost D – klasický Jupyter / Jupyter Lab (v prohlížeči)

> **Pro koho je tato možnost určena?**  
> Pro každého, kdo má rád klasické rozhraní Jupyter nebo chce spouštět zápisníky bez VS Code.  

### Krok 1 Ověřte, že je nainstalován Jupyter

Chcete-li spustit Jupyter místně, otevřete terminál/příkazového řádku, přejděte do adresáře kurzu a spusťte:

```bash
jupyter notebook
```

nebo

```bash
jupyterhub
```

Tím se spustí instance Jupyteru a adresa URL pro její přístup se zobrazí v okně příkazového řádku.

Po otevření adresy URL byste měli vidět osnovu kurzu a mít možnost přejít na libovolný `*.ipynb` soubor. Například `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Přidejte klíče API

Při vytváření jakéhokoli typu aplikace je důležité uchovávat klíče API v bezpečí. Doporučujeme neukládat žádné klíče API přímo do kódu. Zveřejnění těchto údajů ve veřejném úložišti může vést k bezpečnostním problémům, a dokonce i k nechtěným nákladům, pokud je zneužije útočník.
Tady je podrobný návod, jak vytvořit soubor `.env` pro Python a přidat do něj přihlašovací údaje Microsoft Foundry Models:

> **Poznámka:** Tento návod používá [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Lekce 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) používá stejné minimální požadavky na Python a ověřování Microsoft Entra ID namísto klíčů API modelu; postupujte podle nastavení v rámci této lekce. Chcete pracovat zcela offline? Podívejte se na [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Přejděte do adresáře projektu**: Otevřete terminál nebo příkazový řádek a přejděte do kořenového adresáře projektu, ve kterém chcete vytvořit `.env` soubor.

   ```bash
   cd path/to/your/project
   ```

2. **Vytvořte `.env` soubor**: Pomocí oblíbeného textového editoru vytvořte nový soubor s názvem `.env`. Pokud používáte příkazový řádek, můžete použít `touch` (v systémech založených na Unixu) nebo `echo` (v systému Windows):

   Systémy založené na Unixu:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Upravte `.env` soubor**: Otevřete `.env` soubor v textovém editoru (například VS Code, Notepad++ nebo jiném editoru). Přidejte do souboru následující řádky a zástupné hodnoty nahraďte skutečným koncovým bodem projektu Microsoft Foundry a klíčem API:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Uložte soubor**: Uložte změny a zavřete textový editor.

5. **Nainstalujte `python-dotenv`**: Pokud jste to ještě neudělali, budete muset nainstalovat balíček `python-dotenv` pro načítání proměnných prostředí ze souboru `.env` do aplikace Python. Můžete ho nainstalovat pomocí `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Načtěte proměnné prostředí ve skriptu Pythonu**: Ve skriptu Pythonu použijte balíček `python-dotenv` k načtení proměnných prostředí ze souboru `.env` :

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

A je to! Úspěšně jste vytvořili soubor `.env` , přidali přihlašovací údaje Microsoft Foundry Models a načetli je do aplikace Python.

🔐 Nikdy neukládejte .env do úložiště – soubor už je uveden v .gitignore.
Úplné pokyny pro poskytovatele najdete v [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Co dál?

| Chci…          | Přejít na…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Začít lekcí 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Nastavit poskytovatele LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Poznat další studenty | [Připojit se k našemu Discordu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Řešení problémů

| Příznak                                   | Řešení                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Přidejte Python do PATH nebo po instalaci znovu otevřete terminál            |
| `pip` nelze sestavit wheels (Windows)       | `pip install --upgrade pip setuptools wheel` a zkuste to znovu.        |
| `ModuleNotFoundError: dotenv`             | Spusťte `pip install -r requirements.txt` (prostředí nebylo nainstalováno).   |
| Sestavení Dockeru selže *Nedostatek místa*        | Docker Desktop ▸ *Nastavení* ▸ *Zdroje* → zvětšete velikost disku. |
| VS Code stále nabízí opětovné otevření         | Možná máte aktivní obě možnosti; vyberte buď (venv **nebo** kontejner)|
| chyba OpenAI 401 / chyby 429                   | Zkontrolujte `OPENAI_API_KEY` hodnotu / a limity rychlosti požadavků.             |
| Conda nemůže najít požadovanou verzi Pythonu    | Zkontrolujte dostupné verze ve vybraném kanálu nebo použijte možnost A pro vydání z Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->