# Lokálne nastavenie 🖥️

**Túto príručku použite, ak chcete všetko spúšťať na vlastnom notebooku.**   
Máte dve možnosti: **(A) natívny Python + virtuálne prostredie** alebo **(B) kontajner VS Code Dev Container s Dockerom**.  
Vyberte si, čo vám viac vyhovuje – obe možnosti vás prevedú rovnakými lekciami.

**Lokálny kód a lokálne odvodzovanie sú dve rôzne veci.** Nižšie uvedené možnosti nainštalujú nástroje kurzu
do vášho počítača; cloudové príklady stále vyžadujú príslušného poskytovateľa. Na odvodzovanie priamo v zariadení
použite natívne prostredie a [diagnostiku Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces nemajú prístup k spätnej adresnej slučke vášho notebooku a v kontajneri
`localhost` označuje tento kontajner, nie hostiteľský počítač.

## 1. Požiadavky

| Nástroj               | Verzia / Poznámky                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) odporúčaný; minimálne Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) pre ukážky TypeScriptu v lekciách 6 – 9 a 11 |
| **Git**            | Najnovšia (dodáva sa s Xcode / Git pre Windows / správca balíkov Linuxu)                   |
| **VS Code**        | Voliteľné, ale odporúčané <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Len* pre možnosť B. Bezplatná inštalácia: <https://docs.docker.com/desktop/>                |

> 💡 **Tip** – Overte nástroje v termináli:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Pri ukážkach TypeScriptu skontrolujte `node --version` pred inštaláciou závislostí. V adresári každej ukážky spustite `npm ci`, `npm run build`, a `npm start`. Ponechajte pribalený kompilátor TypeScript 5: ukážky používajú `ts-node`, ktoré vyžaduje API kompilátora, ktoré TypeScript 7 neposkytuje.

Python 3.14 dostáva od projektu Python opravy chýb a bezpečnostné aktualizácie. Python
3.12 a 3.13 naďalej dostávajú bezpečnostné aktualizácie, ale neodporúčajú sa ako
východiskový bod pre nové prostredie. Pozrite si [stav verzií Pythonu](https://devguide.python.org/versions/)
pri výbere interpretra.

Začnite odporúčanou verziou a nepredpokladajte, že novšie vydanie Pythonu
má balíky pre každú lekciu. Najmä knižnica FAISS použitá v lekcii 20
vyžaduje zostavenie pre vašu verziu Pythonu a operačný systém.

## 2. Možnosť A – Natívny Python (najrýchlejšia)

### Krok 1 Naklonujte toto úložisko

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Krok 2 Vytvorte a aktivujte virtuálne prostredie

Najprv spustite `python --version` a zistite, ktorý interpret používa váš terminál.
Ak aktualizujete existujúce prostredie, vytvorte nové pomocou novšej
inštalácie Pythonu namiesto kopírovania starého prostredia. Virtuálne prostredie
udržiava balíky tohto kurzu oddelene od ostatných projektov.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Výzva by sa teraz mala začínať na (.venv)—to znamená, že ste v prostredí.

### Krok 3 Nainštalujte závislosti

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Ak má lekcia vlastný `requirements.txt`, vytvorte pre túto lekciu samostatné virtuálne prostredie
a nainštalujte namiesto neho tento súbor. Tak zostanú verzie súprav SDK zladené;
napríklad lekcia 17 používa samostatnú, presne určenú súpravu Agent Framework.

Prejdite na časť 3 o [kľúčoch API](#3-add-your-api-keys)

## 2. Možnosť B – VS Code Dev Container (Docker)

Toto úložisko a kurz sme nastavili pomocou [vývojového kontajnera](https://containers.dev?WT.mc_id=academic-105485-koreyst) ktorý obsahuje nástroje .NET, Node.js a Java z univerzálneho obrazu a vyberá Python 3.14.11. Konfigurácia je v súbore `.devcontainer/devcontainer.json`. Pri otvorení poznámkového bloku vyberte jadro **Python (kurzu GenAI)** .

>**Prečo si vybrať túto možnosť?**
>Rovnaké prostredie ako v Codespaces; bez zmien závislostí.

### Krok 0 Nainštalujte doplnky

Docker Desktop – overte, že ```docker --version``` funguje.
rozšírenie VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Krok 1 Otvorte úložisko vo VS Code

Súbor ▸ Otvoriť priečinok… → generative-ai-for-beginners

VS Code rozpozná .devcontainer/ a zobrazí výzvu.

### Krok 2 Znovu otvorte v kontajneri

Kliknite na „Znovu otvoriť v kontajneri“. Prvé zostavenie môže trvať niekoľko minút, kým sa nainštaluje Python a balíky kurzu.
Keď sa zobrazí výzva terminálu, ste v kontajneri.

## 2. Možnosť C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) je odľahčený inštalátor na inštaláciu [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythonu aj niekoľkých balíkov.
Conda je správca balíkov, ktorý uľahčuje nastavenie a prepínanie medzi rôznymi virtuálnymi prostrediami Pythonu [**a balíkmi**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) a hodí sa aj na inštaláciu balíkov, ktoré nie sú dostupné cez `pip`.

### Krok 0 Nainštalujte Minicondu

Postupujte podľa [inštalačnej príručky MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) a nastavte ju.

```bash
conda --version
```

### Krok 1 Vytvorte virtuálne prostredie

Použite poskytnutý `.devcontainer/environment.yml` súbor z koreňového adresára úložiska.

### Krok 2 Vyplňte súbor prostredia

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

### Krok 3 Vytvorte prostredie Conda

Spustite nižšie uvedené príkazy v termináli/príkazového riadka

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Ak narazíte na problémy, pozrite si [príručku o prostrediach Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

## 2. Možnosť D – klasický Jupyter / Jupyter Lab (v prehliadači)

> **Pre koho je táto možnosť určená?**  
> Pre každého, kto má rád klasické rozhranie Jupyter alebo chce spúšťať poznámkové bloky bez VS Code.  

### Krok 1 Skontrolujte, či je Jupyter nainštalovaný

Ak chcete spustiť Jupyter lokálne, otvorte terminál/príkazového riadka, prejdite do adresára kurzu a spustite:

```bash
jupyter notebook
```

alebo

```bash
jupyterhub
```

Tým sa spustí inštancia Jupyteru a adresa URL na jej otvorenie sa zobrazí v okne príkazového riadka.

Po otvorení adresy URL by ste mali vidieť osnovu kurzu a môcť prejsť na ľubovoľný `*.ipynb` súbor. Napríklad `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Pridajte kľúče API

Pri vytváraní akejkoľvek aplikácie je dôležité uchovávať kľúče API v bezpečí. Odporúčame neukladať kľúče API priamo do kódu. Zverejnenie týchto údajov vo verejnom úložisku môže spôsobiť bezpečnostné problémy, a dokonca aj neželané náklady, ak ich zneužije útočník.
Tu je podrobný návod na vytvorenie súboru `.env` pre Python a pridanie prihlasovacích údajov Microsoft Foundry Models:

> **Poznámka:** Táto časť nastavuje príklady [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) využívajúce kľúče. Ak váš prostriedok nepovoľuje kľúče API, nepovoľujte ich len kvôli kurzu: použite [nastavenie bez kľúča v lekcii 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) alebo [lekciu 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). Foundry Local nepotrebuje cloudový kľúč, ale úvodné sťahovanie modelov/vyžaduje sieťové pripojenie a doba podpory ukážkovej verzie zatiaľ nie je potvrdená.

1. **Prejdite do adresára projektu**: Otvorte terminál alebo príkazový riadok a prejdite do koreňového adresára projektu, v ktorom chcete vytvoriť `.env` súbor.

   ```bash
   cd path/to/your/project
   ```

2. **Vytvorte `.env` súbor**: V preferovanom textovom editore vytvorte nový súbor s názvom `.env`. Ak používate príkazový riadok, môžete použiť `touch` (v systémoch založených na Unixe) alebo `echo` (v systéme Windows):

   Systémy založené na Unixe:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Upravte `.env` súbor**: Otvorte `.env` súbor v textovom editore (napríklad VS Code, Notepad++ alebo inom editore). Pridajte do súboru nasledujúce riadky a zástupné hodnoty nahraďte skutočným koncovým bodom projektu Microsoft Foundry a kľúčom API:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Uložte súbor**: Uložte zmeny a zatvorte textový editor.

5. **Nainštalujte `python-dotenv`**: Ak ste to ešte neurobili, budete musieť nainštalovať balík `python-dotenv` na načítanie premenných prostredia zo súboru `.env` do aplikácie Python. Môžete ho nainštalovať pomocou `pip`:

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

Hotovo! Úspešne ste vytvorili súbor `.env` , pridali prihlasovacie údaje Microsoft Foundry Models a načítali ich do aplikácie Python.

🔐 Nikdy neukladajte .env do úložiska – už je v .gitignore.
Úplné pokyny pre poskytovateľov nájdete v [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Čo ďalej?

| Chcem…          | Prejsť na…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Začať lekciu 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Nastaviť poskytovateľa LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Spoznať ďalších študentov | [Pridajte sa na náš Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Riešenie problémov

| Príznak                                   | Riešenie                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Pridajte Python do PATH alebo po inštalácii znova otvorte terminál            |
| `pip` nemožno zostaviť wheel balíky (Windows)       | `pip install --upgrade pip setuptools wheel` a skúste to znova.        |
| `ModuleNotFoundError: dotenv`             | Spustite `pip install -r requirements.txt` (prostredie nebolo nainštalované).   |
| Zostavenie Dockeru zlyhá *Nedostatok miesta*        | Docker Desktop ▸ *Nastavenia* ▸ *Prostriedky* → zväčšite veľkosť disku. |
| VS Code opakovane žiada znovuotvorenie         | Možno máte aktívne obe možnosti; vyberte jednu (virtuálne prostredie **alebo** kontajner)|
| Chyba OpenAI 401 / chyby 429                   | Skontrolujte `OPENAI_API_KEY` hodnotu / a limity rýchlosti požiadaviek.             |
| Conda nemôže nájsť požadovanú verziu Pythonu    | Skontrolujte dostupné verzie vo vybranom kanáli alebo použite možnosť A pre vydanie z Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->