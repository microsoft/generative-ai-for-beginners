# Lokálne nastavenie 🖥️

**Použite tento návod, ak uprednostňujete spustiť všetko na vlastnom notebooku.**   
Máte dve možnosti: **(A) natívny Python + virtual-env** alebo **(B) VS Code Dev Container s Dockerom**.  
Vyberte si, čo vám príde jednoduchšie – obe vedú k rovnakým lekciám.

## 1. Požiadavky

| Nástroj            | Verzia / Poznámky                                                                    |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10+ (stiahnuť z <https://python.org>)                                                |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) pre TypeScript príklady v lekciách 6-9 a 11       |
| **Git**            | Najnovšia verzia (prichádza s Xcode / Git pre Windows / Linux package manager)          |
| **VS Code**        | Nepovinné, ale odporúčané <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Iba* pre možnosť B. Bezplatná inštalácia: <https://docs.docker.com/desktop/>                  |

> 💡 **Tip** – Overte nástroje v termináli:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Pre TypeScript príklady skontrolujte `node --version` pred inštaláciou závislostí. V každom adresári príkladu spustite `npm ci`, `npm run build` a `npm start`. Zachovajte zahrnutý TypeScript 5 kompilátor: príklady používajú `ts-node`, ktorý potrebuje API kompilátora, ktoré TypeScript 7 neposkytuje.

## 2. Možnosť A – Natívny Python (najrýchlejšie)

### Krok 1  Klonujte tento repozitár

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Krok 2 Vytvorte a aktivujte virtuálne prostredie

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ V príkazovom riadku by sa malo zobraziť (.venv)—to znamená, že ste vo vnútri prostredia.

### Krok 3 Nainštalujte závislosti

```bash
pip install -r requirements.txt
```

Preskočte na sekciu 3 o [API kľúčoch](#3-add-your-api-keys)

## 2. Možnosť B – VS Code Dev Container (Docker)

Tento repozitár a kurz sme nastavili s [vývojárskym kontajnerom](https://containers.dev?WT.mc_id=academic-105485-koreyst), ktorý obsahuje univerzálne prostredie podporujúce vývoj v Pythone3, .NET, Node.js a Jave. Súvisiaca konfigurácia je definovaná v súbore `devcontainer.json`, ktorý sa nachádza v priečinku `.devcontainer/` v koreňovom adresári tohto repozitára.

>**Prečo si vybrať túto možnosť?**
>Identické prostredie ako v Codespaces; bez posunu závislostí.

### Krok 0 Nainštalujte doplnky

Docker Desktop – overte, že ```docker --version``` funguje.
Rozšírenie VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Krok 1 Otvorte repozitár vo VS Code

Súbor ▸ Otvoriť priečinok…  → generative-ai-for-beginners

VS Code zistí priečinok .devcontainer/ a zobrazí výzvu.

### Krok 2 Znova otvorte v kontajneri

Kliknite na „Reopen in Container“. Docker vytvorí obraz (≈ 3 minúty pri prvom spustení).
Keď sa zobrazí terminálový prompt, ste vo vnútri kontajnera.

## 2. Možnosť C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) je ľahký inštalátor na inštaláciu [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythonu a pár ďalších balíkov.
Samotný Conda je správca balíkov, ktorý umožňuje ľahko nastavovať a prepínať medzi rôznymi Python [**virtuálnymi prostrediami**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) a balíkmi. Je tiež užitočný na inštaláciu balíkov, ktoré nie sú dostupné cez `pip`.

### Krok 0  Nainštalujte Miniconda

Postupujte podľa [návodu na inštaláciu MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst).

```bash
conda --version
```

### Krok 1 Vytvorte virtuálne prostredie

Vytvorte nový súbor prostredia (*environment.yml*). Ak používate Codespaces, vytvorte ho v priečinku `.devcontainer`, teda `.devcontainer/environment.yml`.

### Krok 2  Vyplňte súbor prostredia

Pridajte nasledujúci úryvok do vášho súboru `environment.yml`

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

### Krok 3 Vytvorte svoje Conda prostredie

Spustite tieto príkazy v príkazovom riadku/termináli

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Ak narazíte na problémy, pozrite si [návod na Conda prostredia](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst).

## 2  Možnosť D – Klasický Jupyter / Jupyter Lab (v prehliadači)

> **Pre koho je to určené?**  
> Pre každého, kto má rád klasické rozhranie Jupyter alebo chce spúšťať notebooky bez VS Code.  

### Krok 1  Overte, či máte nainštalovaný Jupyter

Pre spustenie Jupyter lokálne, v termináli/příkazovom riadku prejdite do adresára kurzu a spustite:

```bash
jupyter notebook
```

alebo

```bash
jupyterhub
```

Týmto sa spustí inštancia Jupyter a URL na prístup sa zobrazí v okne príkazového riadku.

Po prístupe na URL uvidíte osnovu kurzu a môžete prechádzať do ľubovoľných `*.ipynb` súborov. Napríklad `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Pridajte svoje API kľúče

Uchovávanie API kľúčov bezpečne je dôležité pri tvorbe akýchkoľvek aplikácií. Odporúčame neukladať API kľúče priamo do kódu. Zverejnenie týchto údajov v verejnom repozitári môže viesť k bezpečnostným problémom a neželaným nákladom, ak ich zneužije niekto zlý.
Tu je krok za krokom návod, ako vytvoriť `.env` súbor v Pythone a pridať prihlasovacie údaje k Microsoft Foundry Models:

> **Poznámka:** Tento návod používa [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Lekcia 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) vyžaduje Python 3.11+ a používa autentifikáciu Microsoft Entra ID namiesto modelových API kľúčov; postupujte podľa jej lokálneho nastavenia v lekcii. Chcete pracovať úplne offline? Pozrite si [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Prejdite do svojho projektového adresára**: Otvorte terminál alebo príkazový riadok a prejdite do koreňového adresára svojho projektu, kde chcete vytvoriť `.env` súbor.

   ```bash
   cd path/to/your/project
   ```

2. **Vytvorte súbor `.env`**: Použite svoj preferovaný textový editor na vytvorenie nového súboru s názvom `.env`. Ak používate príkazový riadok, môžete použiť `touch` (na Unixových systémoch) alebo `echo` (na Windows):

   Unixové systémy:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Upravte súbor `.env`**: Otvorte súbor `.env` v textovom editore (napríklad VS Code, Notepad++ alebo inom editore). Pridajte nasledujúce riadky, pričom nahraďte zástupné údaje vašim skutočným Microsoft Foundry endpointom a API kľúčom:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Uložte súbor**: Uložte zmeny a zatvorte textový editor.

5. **Nainštalujte `python-dotenv`**: Ak ste tak ešte neurobili, budete musieť nainštalovať balík `python-dotenv`, ktorý načíta premenné prostredia zo súboru `.env` do vašej Python aplikácie. Môžete ho nainštalovať pomocou `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Načítajte premenné prostredia vo svojom Python skripte**: Vo vašom Python skripte použite balík `python-dotenv` na načítanie premenných prostredia zo súboru `.env`:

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

Hotovo! Úspešne ste vytvorili `.env` súbor, pridali prihlasovacie údaje Microsoft Foundry Models a načítali ich do vašej Python aplikácie.

🔐 Nikdy necommitujte .env – už je pridaný v .gitignore.
Kompletné inštrukcie poskytovateľa nájdete v [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Čo ďalej?

| Chcem…             | Ísť na…                                                             |
|---------------------|-------------------------------------------------------------------|
| Začať lekciu 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)                     |
| Nastaviť poskytovateľa LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                           |
| Spoznajte iných študentov | [Pripojte sa k nášmu Discordu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)           |

## 5. Riešenie problémov

| Príznak                                   | Riešenie                                                      |
|-------------------------------------------|--------------------------------------------------------------|
| `python not found`                        | Pridajte Python do PATH alebo znova otvorte terminál po inštalácii  |
| `pip` nemôže vytvoriť kolieska (Windows) | Nainštalujte `pip install --upgrade pip setuptools wheel` a skúste znova.          |
| `ModuleNotFoundError: dotenv`             | Spustite `pip install -r requirements.txt` (prostredie nebolo nainštalované).      |
| Docker build zlyháva *No space left*        | Docker Desktop ▸ *Settings* ▸ *Resources* → zväčšite veľkosť disku. |
| VS Code stále žiada o znovuotvorenie         | Môžete mať aktívne obe možnosti; vyberte jednu (venv **alebo** kontajner)|
| OpenAI chyby 401 / 429                   | Skontrolujte hodnotu `OPENAI_API_KEY` / limity požiadaviek.         |
| Chyby pri používaní Conda                       | Nainštalujte Microsoft AI knižnice pomocou `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->