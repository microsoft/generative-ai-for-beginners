# Začíname s týmto kurzom

Sme veľmi nadšení, že začínate tento kurz a uvidíte, čo vás inšpiruje vytvoriť s generatívnou AI!

Aby ste mali úspech, táto stránka uvádza kroky nastavenia, technické požiadavky a kde získať pomoc, ak je to potrebné.

## Kroky nastavenia

Na začatie tohto kurzu budete musieť dokončiť nasledujúce kroky.

### 1. Vytvorte si fork tohto úložiska

[Rozvetviť celý tento repozitár](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) do svojho vlastného GitHub účtu, aby ste mohli meniť akýkoľvek kód a dokončiť výzvy. Môžete tiež [hviezdičkovať (🌟) tento repozitár](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst), aby ste ho a príbuzné repozitáre našli ľahšie.

### 2. Vytvorte codespace

Aby ste sa vyhli akýmkoľvek problémom so závislosťami pri spúšťaní kódu, odporúčame spúšťať tento kurz v [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Vo vašom rozvetvení: **Code -> Codespaces -> New on main**

![Dialóg zobrazujúci tlačidlá na vytvorenie codespace](../../../translated_images/sk/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Pridajte tajný kľúč pre OpenAI príklady

1. ⚙️ Ikona ozubeného kolieska -> Command Pallete-> Codespaces : Manage user secret -> Add a new secret.
2. Názov OPENAI_API_KEY, vložte svoj kľúč, Uložiť.

Pre [Lekciu 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) tento krok s API kľúčom preskočte. Jej príklady v Pythone a .NET používajú prihlasovanie Microsoft Entra ID s projektom Foundry. Dodržujte nastavenie závislostí a prostredia podľa lekcie, vrátane Pythonu 3.11+ alebo .NET 8 SDK alebo novšieho.

### 3. Čo ďalej?

| Chcem…             | Ísť na…                                                                |
|---------------------|-------------------------------------------------------------------------|
| Začať Lekciu 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Pracovať offline    | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Nastaviť LLM poskytovateľa | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Spoznajte ostatných študentov | [Pripojte sa k nášmu Discordu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Riešenie problémov


| Symptóm                                  | Riešenie                                                        |
|-----------------------------------------|-----------------------------------------------------------------|
| Stavba kontajnera zaseknutá > 10 min    | **Codespaces ➜ „Rebuild Container“**                            |
| `python: command not found`             | Terminál sa nepripojil; kliknite **+** ➜ *bash*                  |
| `401 Unauthorized` od OpenAI            | Nesprávny / expirovaný `OPENAI_API_KEY`                        |
| VS Code zobrazuje „Dev container mounting…“ | Aktualizujte prehliadačovú kartu—Codespaces niekedy stratí spojenie |
| Chýba jadro notebooku                   | Menu notebooku ➜ **Kernel ▸ Select Kernel ▸ Python 3**          |

   Unixové systémy:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Upravte `.env` súbor**: Otvorte súbor `.env` v textovom editore (napr. VS Code, Notepad++ alebo inom editore). Pridajte do súboru nasledujúce riadky, pričom nahradíte zástupné symboly vašim aktuálnym koncovým bodom a kľúčom Microsoft Foundry Models (pozrite si [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) ako ich získať):

   > **Poznámka:** Použite [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) pre hostované modely. [Lekcia 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) používa Microsoft Entra ID namiesto API kľúčov modelov; riaďte sa nastavením v rámci lekcie.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Uložte súbor**: Uložte zmeny a zatvorte textový editor.

5. **Nainštalujte `python-dotenv`**: Ak ste to ešte neurobili, budete musieť nainštalovať balík `python-dotenv` na načítanie premenných prostredia zo súboru `.env` do vašej Python aplikácie. Môžete ho nainštalovať pomocou `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Načítajte premenné prostredia vo vašom Python skripte**: Vo vašom Python skripte použite balík `python-dotenv` na načítanie premenných prostredia zo súboru `.env`:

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

To je všetko! Úspešne ste vytvorili súbor `.env`, pridali svoje prihlasovacie údaje Microsoft Foundry Models a načítali ich do vašej Python aplikácie.

## Ako spustiť lokálne na vašom počítači

Na spustenie Python príkladov lokálne si [nainštalujte Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) a skontrolujte požiadavky pre vašu lekciu. Lekcia 17 vyžaduje Python 3.11+ a svoje vlastné závislosti; jej alternatíva pre .NET vyžaduje .NET 8 SDK alebo novší.

Na použitie repozitára ho najprv sklonujte:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Keď máte všetko sklonované, môžete začať!

## Nepovinné kroky

### Inštalácia Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) je ľahký inštalátor na inštaláciu [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythonu a niekoľkých balíkov.
Conda sama o sebe je správca balíkov, ktorý uľahčuje nastavenie a prepínanie medzi rôznymi Python [**virtuálnymi prostrediami**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) a balíkmi. Tiež sa hodí na inštalovanie balíkov, ktoré nie sú dostupné cez `pip`.

Môžete si nasledovať [návod na inštaláciu MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) a nastaviť ju.

Po inštalácii Miniconda je potrebné sklonovať [repozitár](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ak ste to ešte neurobili)

Ďalej je potrebné vytvoriť virtuálne prostredie. Na to pomocou Conda vytvorte nový súbor prostredia (_environment.yml_). Ak používate Codespaces, vytvorte ho v priečinku `.devcontainer`, teda `.devcontainer/environment.yml`.

Nahrajte do súboru prostredia nasledovný kód:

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

Ak pri používaní conda dostávate chyby, môžete manuálne nainštalovať Microsoft AI knižnice pomocou nasledujúceho príkazu v termináli.

```
conda install -c microsoft azure-ai-ml
```

Súbor prostredia špecifikuje závislosti, ktoré potrebujeme. `<environment-name>` je názov, ktorý chcete použiť pre svoje Conda prostredie a `<python-version>` je verzia Pythonu, ktorú chcete používať. Pre lekciu 17 vyberte `3.11` alebo novší a nainštalujte jej miestne závislosti namiesto spoliehania sa len na toto všeobecné prostredie.

Potom môžete vytvoriť svoje Conda prostredie spustením príkazov nižšie vo vašom príkazovom riadku/termináli

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Ak narazíte na problémy, pozrite si [návod na Conda prostredia](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst).

### Použitie Visual Studio Code s rozšírením pre Python

Odporúčame použiť editor [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) s nainštalovaným [rozšírením pre podporu Pythona](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) pre tento kurz. Ide však skôr o odporúčanie a nie o povinnú požiadavku.

> **Poznámka**: Otvorením repozitára kurzu vo VS Code máte možnosť nastaviť projekt v kontajneri. Je to kvôli [špeciálnemu `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) adresáru, ktorý je v repozitári kurzu. O tom si povieme neskôr viac.

> **Poznámka**: Po sklonovaní a otvorení adresára vo VS Code vám automaticky navrhne inštalovať rozšírenie pre podporu Pythona.

> **Poznámka**: Ak vám VS Code navrhne opätovne otvoriť repozitár v kontajneri, túto požiadavku odmietnite, aby ste mohli použiť lokálne nainštalovanú verziu Pythonu.

### Používanie Jupyter v prehliadači

Môžete tiež pracovať na projekte pomocou [prostredia Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) priamo vo svojom prehliadači. Klasický Jupyter aj [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) poskytujú veľmi príjemné vývojové prostredie s funkciami ako automatické dopĺňanie, zvýrazňovanie kódu a pod.

Ak chcete spustiť Jupyter lokálne, prejdite do terminálu/príkazového riadku, navigujte do adresára kurzu a zadajte:

```bash
jupyter notebook
```

alebo

```bash
jupyterhub
```

Týmto sa spustí inštancia Jupyter a URL adresa na jej prístup sa zobrazí v okne príkazového riadku.

Po prístupe na URL by ste mali vidieť osnovu kurzu a môcť navigovať na ktorýkoľvek `*.ipynb` súbor. Napríklad `08-building-search-applications/python/oai-solution.ipynb`.

### Spúšťanie v kontajneri

Alternatívou k nastaveniu všetkého na vašom počítači alebo Codespace je použitie [kontajnera](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Špeciálny priečinok `.devcontainer` v repozitári kurzu umožňuje VS Code nastaviť projekt v kontajneri. Mimo Codespaces to bude vyžadovať inštaláciu Dockeru a úprimne povedané, je to trochu náročnejšie, preto to odporúčame len tým, ktorí majú skúsenosti s prácou s kontajnermi.

Jedným z najlepších spôsobov, ako uchovať svoje API kľúče bezpečné pri používaní GitHub Codespaces, je použitie Codespace Secrets. Prosím, riadte sa príručkou [Codespaces secrets management](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) pre viac informácií.


## Lekcie a technické požiadavky

Kurz obsahuje „Learn“ lekcie, ktoré vysvetľujú koncepty Generatívnej AI, a „Build“ lekcie s praktickými príkladmi kódu v **Pythone** a tam, kde je to možné, aj v **TypeScripte**.

Pre kódovacie lekcie používame Azure OpenAI v Microsoft Foundry. Budete potrebovať predplatné Azure a API kľúč. Prístup je otvorený – nie je potrebná žiadna žiadosť – takže si môžete [vytvoriť zdroj Microsoft Foundry a nasadiť model](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) a získať tak svoj endpoint a kľúč.

Každá kódovacia lekcia obsahuje aj súbor `README.md`, kde si môžete pozrieť kód a výstupy bez potreby čohokoľvek spúšťať.

## Použitie Azure OpenAI služby po prvýkrát

Ak pracujete so službou Azure OpenAI prvýkrát, riaďte sa touto príručkou, ako [vytvoriť a nasadiť zdroj služby Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Používanie OpenAI API po prvýkrát

Ak pracujete s OpenAI API prvýkrát, postupujte podľa návodu, ako [vytvoriť a používať rozhranie.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Spoznajte ďalších študentov

Vytvorili sme kanály na našom oficiálnom [AI Community Discord serveri](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst), kde môžete spoznať ďalších študentov. Je to skvelý spôsob, ako nadviazať kontakty s ostatnými podnikateľmi, tvorcami, študentmi a každým, kto chce pokročiť v generatívnej AI.

[![Pripojiť sa na discord kanál](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Projektový tím bude tiež na tomto Discord serveri, aby pomáhal všetkým študentom.

## Prispievajte

Tento kurz je open-source iniciatíva. Ak vidíte priestor na zlepšenie alebo chyby, vytvorte prosím [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) alebo nahrajte [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Projektový tím bude sledovať všetky príspevky. Prispievanie do open source je výborný spôsob, ako rozvíjať svoju kariéru v generatívnej AI.

Väčšina príspevkov vyžaduje súhlas s Contributor License Agreement (CLA), kde potvrdzujete, že máte právo a skutočne nám udeľujete práva na použitie vášho príspevku. Podrobnosti nájdete na webovej stránke [CLA, Contributor License Agreement](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Dôležité: pri preklade textov v tomto repozitári nepoužívajte strojový preklad. Preklady budú overené komunitou, preto sa zapájajte len do prekladov jazykov, ktorým dobre rozumiete.

Po odoslaní pull requestu bot CLA automaticky zistí, či potrebujete poskytnúť CLA, a adekvátne označí PR (napr. štítkom, komentárom). Stačí postupovať podľa pokynov bota. Tento proces budete musieť absolvovať iba raz vo všetkých repozitároch používajúcich náš CLA.

Tento projekt prijal [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Pre viac informácií si prečítajte FAQ o Code of Conduct alebo kontaktujte [Email opencode](mailto:opencode@microsoft.com) v prípade ďalších otázok alebo pripomienok.

## Poďme začať

Teraz, keď ste splnili potrebné kroky na dokončenie tohto kurzu, poďme začať s [úvodom do generatívnej AI a LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->