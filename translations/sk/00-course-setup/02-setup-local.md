# Miestne nastavenie 🖥️

**Túto príručku použite, ak chcete všetko spúšťať na vlastnom notebooku.**   
Máte dve možnosti: **(A) natívny Python + virtuálne prostredie** alebo **(B) VS Code Dev Container s Dockerom**.  
Vyberte si, čo vám viac vyhovuje – obe možnosti vás prevedú rovnakými lekciami.

## 1. Požiadavky

| Nástroj               | Verzia / Poznámky                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) odporúčané; minimálne Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) pre ukážky TypeScriptu v lekciách 6 – 9 a 11 |
| **Git**            | Najnovšia (dodáva sa s Xcode / Git pre Windows / správca balíkov systému Linux)                   |
| **VS Code**        | Voliteľné, ale odporúčané <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Iba* pre možnosť B. Bezplatná inštalácia: <https://docs.docker.com/desktop/>                |

> 💡 **Tip** – Overte nástroje v termináli:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

V prípade ukážok TypeScriptu skontrolujte `node --version` pred inštaláciou závislostí. V adresári každej ukážky spustite `npm ci`, `npm run build`, a `npm start`. Používajte pribalený kompilátor TypeScript 5: ukážky využívajú `ts-node`, ktoré vyžaduje API kompilátora, ktoré TypeScript 7 neposkytuje.

Projekt Python poskytuje pre Python 3.14 opravy chýb a bezpečnostné aktualizácie. Verzie Pythonu
3.12 a 3.13 naďalej dostávajú bezpečnostné aktualizácie, ale pre nové prostredie sa
neodporúčajú ako východiskový bod. Pozrite si [stav verzií Pythonu](https://devguide.python.org/versions/)
pri výbere interpretra.

Začnite odporúčanou verziou a nepredpokladajte, že novšie vydanie Pythonu
má balíky pre každú lekciu. Najmä knižnica FAISS používaná v lekcii 20
potrebuje zostavenie pre vašu verziu Pythonu a operačný systém.

## 2. Možnosť A – Natívny Python (najrýchlejšia)

### Krok 1 Klonovanie tohto repozitára

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Krok 2 Vytvorenie a aktivácia virtuálneho prostredia

Najprv spustite `python --version` a skontrolujte, ktorý interpreter používa váš terminál.
Ak aktualizujete existujúce prostredie, vytvorte nové pomocou novšej
inštalácie Pythonu namiesto kopírovania starého prostredia. Virtuálne prostredie
uchováva balíky tohto kurzu oddelene od ostatných projektov.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Výzva by sa teraz mala začínať reťazcom (.venv)— to znamená, že ste vo virtuálnom prostredí.

### Krok 3 Inštalácia závislostí

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Ak má lekcia vlastný `requirements.txt`, vytvorte pre ňu samostatné virtuálne prostredie
a namiesto toho nainštalujte tento súbor. Tak zostanú verzie jej SDK pohromade;
napríklad lekcia 17 používa samostatne pripnutú sadu Agent Framework.

Preskočte na časť 3 o [kľúčoch API](#3-add-your-api-keys)

## 2. Možnosť B – VS Code Dev Container (Docker)

Tento repozitár a kurz sme nastavili pomocou [vývojového kontajnera](https://containers.dev?WT.mc_id=academic-105485-koreyst) ktorý obsahuje nástroje .NET, Node.js a Java v obraze Universal a vyberá Python 3.14.11. Konfigurácia sa nachádza v `.devcontainer/devcontainer.json`. Pri otvorení zápisníka vyberte jadro **Python (kurzu GenAI)** .

>**Prečo si vybrať túto možnosť?**
>Rovnaké prostredie ako v Codespaces; bez rozdielov v závislostiach.

### Krok 0 Inštalácia doplnkov

Docker Desktop – overte, že ```docker --version``` funguje.
Rozšírenie VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Krok 1 Otvorenie repozitára vo VS Code

Súbor ▸ Otvoriť priečinok… → generative-ai-for-beginners

VS Code rozpozná .devcontainer/ a zobrazí výzvu.

### Krok 2 Znovuotvorenie v kontajneri

Kliknite na „Znovu otvoriť v kontajneri“. Prvé zostavenie môže trvať niekoľko minút, kým sa nainštaluje Python a balíky kurzu.
Keď sa zobrazí výzva terminálu, budete v kontajneri.

## 2. Možnosť C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) je odľahčený inštalátor na inštaláciu [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythonu a niekoľkých balíkov.
Conda je správca balíkov, ktorý uľahčuje nastavenie a prepínanie medzi rôznymi virtuálnymi prostrediami Pythonu [**virtuálne prostredia**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) a balíkmi. Hodí sa aj na inštaláciu balíkov, ktoré nie sú dostupné cez `pip`.

### Krok 0 Inštalácia Minicondy

Postupujte podľa [inštalačnej príručky MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) a nastavte ju.

```bash
conda --version
```

### Krok 1 Vytvorenie virtuálneho prostredia

Použite poskytnutý `.devcontainer/environment.yml` súbor z koreňového adresára repozitára.

### Krok 2 Vyplnenie súboru prostredia

Súbor vyberá najnovšiu opravnú verziu Pythonu 3.14 dostupnú v kanáli Conda `defaults`
. Balíky Conda môžu byť dostupné neskôr než vydanie na Python.org; použite možnosť A,
ak potrebujete okamžite presne interpreter Python 3.14.11.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Krok 3 Vytvorenie prostredia Conda

Spustite nižšie uvedené príkazy v/termináli príkazového riadka

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

V prípade problémov si pozrite [príručku k prostrediam Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

## 2. Možnosť D – Klasický Jupyter / Jupyter Lab (v prehliadači)

> **Pre koho je táto možnosť určená?**  
> Pre každého, kto má rád klasické rozhranie Jupyter alebo chce spúšťať zápisníky bez VS Code.  

### Krok 1 Uistite sa, že je nainštalovaný Jupyter

Ak chcete spustiť Jupyter lokálne, otvorte terminál/príkazového riadka, prejdite do adresára kurzu a spustite:

```bash
jupyter notebook
```

alebo

```bash
jupyterhub
```

Spustí sa inštancia Jupyteru a adresa URL na jej otvorenie sa zobrazí v okne príkazového riadka.

Po otvorení adresy URL by ste mali vidieť osnovu kurzu a mať možnosť prejsť na ľubovoľný `*.ipynb` súbor. Napríklad `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Pridanie kľúčov API

Pri vytváraní aplikácií akéhokoľvek typu je dôležité chrániť kľúče API. Odporúčame neukladať kľúče API priamo do kódu. Uverejnenie týchto údajov vo verejnom repozitári môže spôsobiť bezpečnostné problémy a dokonca aj nechcené náklady, ak ich zneužije útočník.
Tu je podrobný návod na vytvorenie `.env` súboru pre Python a pridanie prihlasovacích údajov Microsoft Foundry Models:

> **Poznámka:** Tento návod používa [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Lekcia 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) používa rovnakú minimálnu verziu Pythonu a overovanie pomocou Microsoft Entra ID namiesto kľúčov API modelu; postupujte podľa nastavenia v danej lekcii. Chcete pracovať úplne offline? Pozrite si [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Prejdite do adresára projektu**: Otvorte terminál alebo príkazový riadok a prejdite do koreňového adresára projektu, v ktorom chcete vytvoriť `.env` súbor.

   ```bash
   cd path/to/your/project
   ```

2. **Vytvorte `.env` súbor**: . Ak používate príkazový riadok, môžete použiť `.env`v systémoch Unix `touch` (v systémoch založených na Unixe) alebo `echo` (v systéme Windows):

   Systémy založené na Unixe:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Upravte `.env` súbor**: Otvorte `.env` súbor (v textovom editore, napríklad VS Code, Notepad++ alebo inom editore). Pridajte do súboru nasledujúce riadky a nahraďte zástupné hodnoty skutočným koncovým bodom projektu Microsoft Foundry a kľúčom API:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Uložte súbor**: Uložte zmeny a zatvorte textový editor.

5. **Inštalácia `python-dotenv`**: Ak ste to ešte neurobili, budete musieť nainštalovať balík `python-dotenv` na načítanie premenných prostredia zo súboru `.env` do aplikácie Python. Môžete ho nainštalovať pomocou `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Načítanie premenných prostredia v skripte Python**: V skripte Python použite balík `python-dotenv` na načítanie premenných prostredia zo súboru `.env` :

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

Hotovo! Úspešne ste vytvorili `.env` súbor, pridali prihlasovacie údaje Microsoft Foundry Models a načítali ich do aplikácie Python.

🔐 Nikdy neukladajte .env do repozitára – už je v súbore .gitignore.
Úplné pokyny pre poskytovateľov nájdete v [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Čo ďalej?

| Chcem…          | Prejsť na…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Začať lekciu 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Nastaviť poskytovateľa LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Zoznámiť sa s ostatnými študentmi | [Pridať sa na náš Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Riešenie problémov

| Príznak                                   | Riešenie                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Pridajte Python do PATH alebo po inštalácii znova otvorte terminál            |
| `pip` nemožno zostaviť wheels (Windows)       | `pip install --upgrade pip setuptools wheel` a skúste to znova.        |
| `ModuleNotFoundError: dotenv`             | Spustite `pip install -r requirements.txt` (prostredie nebolo nainštalované).   |
| Zostavenie Dockeru zlyhá *Nedostatok miesta*        | Docker Desktop ▸ *Nastavenia* ▸ *Zdroje* → zväčšite veľkosť disku. |
| VS Code opakovane žiada znovuotvorenie         | Možno máte aktívne obe možnosti; vyberte jednu (virtuálne prostredie **alebo** kontajner)|
| Chyba OpenAI 401 / chyby 429                   | Skontrolujte `OPENAI_API_KEY` hodnotu / a limity rýchlosti požiadaviek.             |
| Conda nedokáže nájsť požadovanú verziu Pythonu    | Skontrolujte dostupné verzie vo vybratom kanáli alebo použite možnosť A pre vydanie z Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->