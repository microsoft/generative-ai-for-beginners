# Místní nastavení 🖥️

**Tento návod použijte, pokud chcete vše spouštět na vlastním notebooku.**   
Máte dvě možnosti: **(A) nativní Python + virtuální prostředí** nebo **(B) kontejner VS Code Dev Container s Dockerem**.  
Zvolte tu, která vám připadá snazší – obě vedou ke stejným lekcím.

## 1.  Předpoklady

| Nástroj               | Verze / poznámky                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (získejte ho z <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) pro ukázky TypeScriptu v lekcích 6–9 a 11 |
| **Git**            | Nejnovější (součástí Xcode / Git for Windows / správce balíčků Linuxu)                   |
| **VS Code**        | Nepovinný, ale doporučený <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Pouze* pro možnost B. Instalace zdarma: <https://docs.docker.com/desktop/>                |

> 💡 **Tip** – Ověřte nástroje v terminálu:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

U ukázek TypeScriptu před instalací závislostí zkontrolujte `node --version`. V adresáři každé ukázky spusťte `npm ci`, `npm run build` a `npm start`. Ponechte přiložený kompilátor TypeScriptu 5: ukázky používají `ts-node`, který vyžaduje API kompilátoru, jež TypeScript 7 neposkytuje.

## 2.  Možnost A – nativní Python (nejrychlejší)

### Krok 1  Naklonujte toto úložiště

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Krok 2 Vytvořte a aktivujte virtuální prostředí

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Výzva by nyní měla začínat na (.venv) — to znamená, že jste uvnitř prostředí.

### Krok 3 Nainstalujte závislosti

```bash
pip install -r requirements.txt
```

Přejděte k části 3 o [klíčích API](#3-add-your-api-keys)

## 2. Možnost B – VS Code Dev Container (Docker)

Toto úložiště a kurz jsme připravili s [vývojovým kontejnerem](https://containers.dev?WT.mc_id=academic-105485-koreyst), který má univerzální běhové prostředí podporující vývoj v Pythonu 3, .NET, Node.js a Javě. Související konfigurace je definována v souboru `devcontainer.json` umístěném ve složce `.devcontainer/` v kořenovém adresáři tohoto úložiště.

>**Proč zvolit tuto možnost?**
>Prostředí je totožné s Codespaces; nedochází k rozdílům v závislostech.

### Krok 0 Nainstalujte doplňky

Docker Desktop – ověřte, že ```docker --version``` funguje.
Rozšíření VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Krok 1 Otevřete úložiště ve VS Code

Soubor ▸ Otevřít složku…  → generative-ai-for-beginners

VS Code rozpozná .devcontainer/ a zobrazí výzvu.

### Krok 2 Znovu otevřete v kontejneru

Klikněte na „Znovu otevřít v kontejneru“. Docker vytvoří obraz (poprvé přibližně 3 minuty).
Jakmile se zobrazí výzva terminálu, jste uvnitř kontejneru.

## 2.  Možnost C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) je odlehčený instalační program pro instalaci [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythonu a také několika balíčků.
Samotná Conda je správce balíčků, který usnadňuje nastavení a přepínání mezi různými [**virtuálními prostředími**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Pythonu a balíčky. Hodí se také k instalaci balíčků, které nejsou dostupné prostřednictvím `pip`.

### Krok 0  Nainstalujte Minicondu

Při nastavení postupujte podle [instalační příručky k MiniCondě](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst).

```bash
conda --version
```

### Krok 1 Vytvořte virtuální prostředí

Vytvořte nový soubor prostředí (*environment.yml*). Pokud postupujete podle návodu v Codespaces, vytvořte ho ve složce `.devcontainer`, tedy `.devcontainer/environment.yml`.

### Krok 2  Vyplňte soubor prostředí

Do souboru `environment.yml` přidejte následující úryvek

```yml
name: <environment-name>
channels:
 - defaults
 - microsoft
dependencies:
- python=<python-version>
- openai
- python-dotenv
- pip
- pip:
    - azure-ai-ml

```

### Krok 3 Vytvořte prostředí Conda

Spusťte následující příkazy v příkazovém řádku/terminálu

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Pokud narazíte na potíže, podívejte se do [příručky k prostředím Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst).

## 2  Možnost D – klasický Jupyter / Jupyter Lab (v prohlížeči)

> **Pro koho je to určeno?**  
> Pro každého, kdo má rád klasické rozhraní Jupyter nebo chce spouštět notebooky bez VS Code.  

### Krok 1  Zkontrolujte, zda je Jupyter nainstalovaný

Pokud chcete Jupyter spustit místně, otevřete terminál/příkazový řádek, přejděte do adresáře kurzu a spusťte:

```bash
jupyter notebook
```

nebo

```bash
jupyterhub
```

Tím se spustí instance Jupyteru a adresa URL pro její otevření se zobrazí v okně příkazového řádku.

Po otevření adresy URL byste měli vidět osnovu kurzu a mít možnost přejít do libovolného souboru `*.ipynb`. Například `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Přidejte své klíče API

Při vytváření jakéhokoli typu aplikace je důležité uchovávat klíče API v bezpečí. Doporučujeme neukládat žádné klíče API přímo do kódu. Uložení těchto údajů do veřejného úložiště může vést k bezpečnostním problémům a dokonce i k nechtěným nákladům, pokud je zneužije útočník.
Zde je podrobný návod, jak vytvořit soubor `.env` pro Python a přidat do něj přihlašovací údaje k Microsoft Foundry Models:

> **Poznámka:** Tento návod používá [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Lekce 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) vyžaduje Python 3.11+ a místo klíčů API modelu používá ověřování Microsoft Entra ID; postupujte podle pokynů k nastavení uvedených přímo v lekci. Chcete pracovat zcela offline? Podívejte se na [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Přejděte do adresáře projektu**: Otevřete terminál nebo příkazový řádek a přejděte do kořenového adresáře projektu, ve kterém chcete vytvořit soubor `.env`.

   ```bash
   cd path/to/your/project
   ```

2. **Vytvořte soubor `.env`**: Pomocí preferovaného textového editoru vytvořte nový soubor s názvem `.env`. Pokud používáte příkazový řádek, můžete použít `touch` (v systémech založených na Unixu) nebo `echo` (v systému Windows):

   Systémy založené na Unixu:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Upravte soubor `.env`**: Otevřete soubor `.env` v textovém editoru (např. VS Code, Notepad++ nebo jiném editoru). Přidejte do souboru následující řádky a nahraďte zástupné hodnoty skutečným koncovým bodem projektu Microsoft Foundry a klíčem API:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Uložte soubor**: Uložte změny a zavřete textový editor.

5. **Nainstalujte `python-dotenv`**: Pokud jste to ještě neudělali, budete muset nainstalovat balíček `python-dotenv`, který načte proměnné prostředí ze souboru `.env` do vaší aplikace Python. Nainstalovat ho můžete pomocí `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Načtěte proměnné prostředí ve skriptu Python**: Ve skriptu Python použijte balíček `python-dotenv` k načtení proměnných prostředí ze souboru `.env`:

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

A je to! Úspěšně jste vytvořili soubor `.env`, přidali přihlašovací údaje k Microsoft Foundry Models a načetli je do své aplikace Python.

🔐 Soubor .env nikdy neukládejte do commitu – už je uveden v .gitignore.
Úplné pokyny pro poskytovatele najdete v [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Co dál?

| Chci…          | Přejít na…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Začít lekci 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Nastavit poskytovatele LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Seznámit se s ostatními studenty | [Připojte se k našemu Discordu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Řešení problémů

| Příznak                                   | Řešení                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Přidejte Python do PATH nebo po instalaci znovu otevřete terminál            |
| `pip` nemůže sestavit wheels (Windows)       | `pip install --upgrade pip setuptools wheel` a zkuste to znovu.        |
| `ModuleNotFoundError: dotenv`             | Spusťte `pip install -r requirements.txt` (prostředí nebylo nainstalováno).   |
| Sestavení Dockeru selže *No space left*        | Docker Desktop ▸ *Nastavení* ▸ *Prostředky* → zvětšete velikost disku. |
| VS Code stále žádá o opětovné otevření         | Možná máte aktivní obě možnosti; zvolte jednu (venv **nebo** kontejner)|
| Chyby OpenAI 401 / 429                   | Zkontrolujte hodnotu `OPENAI_API_KEY` / limity rychlosti požadavků.             |
| Chyby při používání Conda                        | Nainstalujte knihovny Microsoft AI pomocí `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->