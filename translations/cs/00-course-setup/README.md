# Začínáme s tímto kurzem

Velmi se těšíme, že se do tohoto kurzu pustíte, a jsme zvědaví, co vás inspiruje vytvořit pomocí generativní AI!

Abychom vám pomohli uspět, tato stránka popisuje kroky nastavení, technické požadavky a možnosti, kde získat pomoc.

## Kroky nastavení

Než začnete s kurzem, je třeba provést následující kroky.

### 1. Vytvořte fork tohoto repozitáře

[Vytvořte fork celého tohoto repozitáře](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) do svého účtu GitHub, abyste mohli měnit kód a plnit úkoly. Můžete také [dát hvězdičku (🌟) tomuto repozitáři](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) abyste ho i související repozitáře snadněji našli.

### 2. Vytvořte codespace

Abyste předešli problémům se závislostmi při spouštění kódu, doporučujeme absolvovat tento kurz v prostředí [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Ve svém forku: **Code –> Codespaces –> New on main**

![Dialogové okno s tlačítky pro vytvoření codespace](../../../translated_images/cs/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Přidejte tajný klíč pro příklady s OpenAI

1. ⚙️ Ikona ozubeného kola –> Command Palette –> Codespaces : Manage user secret –> Přidejte nový tajný klíč.
2. Název OPENAI_API_KEY, vložte svůj klíč a klikněte na Save.

U lekce [17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)tento krok s klíčem API přeskočte. Její ukázky v Pythonu a .NET používají přihlášení přes Microsoft Entra ID s projektem Foundry. Postupujte podle pokynů k nastavení závislostí a prostředí uvedených v samotné lekci, včetně Pythonu 3.11+ nebo sady .NET 8 SDK či novější.

### 3. Co dál?

| Chci…          | Přejít na…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Začít lekci 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Pracovat offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Nastavit poskytovatele LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Seznámit se s ostatními účastníky | [Připojte se k našemu Discordu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Řešení problémů


| Problém                                   | Řešení                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Sestavování kontejneru se zaseklo > 10 min            | **Codespaces ➜ „Znovu sestavit kontejner”**                            |
| `python: command not found`               | Terminál se nepřipojil; klikněte na **+** ➜ *bash*                    |
| `401 Unauthorized` od OpenAI            | Nesprávný / platnost vypršela `OPENAI_API_KEY`                                |
| Ve VS Code se zobrazuje „Připojování vývojového kontejneru…“   | Obnovte kartu prohlížeče – Codespaces občas ztratí připojení   |
| Chybí jádro notebooku                   | Nabídka Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Systémy založené na Unixu:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Upravte `.env` soubor**: Otevřete `.env` soubor v textovém editoru (například ve VS Code, Notepad++ nebo jiném editoru). Přidejte do souboru následující řádky a nahraďte zástupné hodnoty skutečným koncovým bodem a klíčem Microsoft Foundry Models (podívejte se [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) jak je získat):

   > **Poznámka:** Použijte [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) pro hostované modely. [Lekce 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) používá Microsoft Entra ID namísto klíčů API modelů; postupujte podle pokynů k nastavení přímo v této lekci.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Uložte soubor**: Uložte změny a zavřete textový editor.

5. **Nainstalujte `python-dotenv`**: Pokud jste to ještě neudělali, budete si muset nainstalovat balíček `python-dotenv` pro načítání proměnných prostředí ze souboru `.env` do své aplikace v Pythonu. Můžete ho nainstalovat pomocí `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Načtení proměnných prostředí ve skriptu Python**: Ve svém skriptu Python použijte balíček `python-dotenv` pro načtení proměnných prostředí ze souboru `.env` :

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

A je to! Úspěšně jste vytvořili `.env` soubor, přidali přihlašovací údaje Microsoft Foundry Models a načetli je do své aplikace v Pythonu.

## Jak projekt spustit lokálně na počítači

Chcete-li spouštět příklady v Pythonu lokálně, [nainstalujte Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) a zkontrolujte požadavky pro svou lekci. Lekce 17 vyžaduje Python 3.11+ a vlastní závislosti; její alternativa v .NET vyžaduje sadu .NET 8 SDK nebo novější.

Abyste mohli repozitář používat, je třeba ho naklonovat:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Jakmile budete mít vše stažené, můžete začít!

## Volitelné kroky

### Instalace Minicondy

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) je odlehčený instalátor pro instalaci [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythonu a několika dalších balíčků.
Conda je správce balíčků, který usnadňuje nastavení a přepínání mezi různými prostředími Pythonu [**virtuálními prostředími**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) a balíčky. Hodí se také k instalaci balíčků, které nejsou dostupné prostřednictvím `pip`.

Při instalaci můžete postupovat podle [průvodce instalací MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) .

Po instalaci Minicondy je třeba naklonovat [repozitář](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (pokud jste to ještě neudělali)

Dále je třeba vytvořit virtuální prostředí. Pomocí Condy ho vytvoříte tak, že založíte nový soubor prostředí (_environment.yml_). Pokud postupujete podle návodu v Codespaces, vytvořte tento soubor v adresáři `.devcontainer` , tedy `.devcontainer/environment.yml`.

Vyplňte soubor prostředí následujícím úryvkem kódu:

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

Pokud při používání Condy narazíte na chyby, můžete knihovny Microsoft AI nainstalovat ručně pomocí následujícího příkazu v terminálu.

```
conda install -c microsoft azure-ai-ml
```

Soubor prostředí určuje závislosti, které potřebujeme. `<environment-name>` označuje název, který chcete použít pro prostředí Conda, a `<python-version>` je verze Pythonu, kterou chcete používat. Pro lekci 17 zvolte `3.11` nebo novější verzi a nainstalujte závislosti uvedené přímo v této lekci; nespoléhejte se pouze na toto obecné prostředí.

Teď můžete vytvořit prostředí Conda spuštěním následujících příkazů v příkazovém řádku/terminálu

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Pokud narazíte na problémy, podívejte se na [příručku k prostředím Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Použití Visual Studio Code s rozšířením pro podporu Pythonu

Doporučujeme používat editor [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) s nainstalovaným rozšířením [pro podporu Pythonu](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) . Jde však pouze o doporučení, nikoli o závazný požadavek

> **Poznámka**: Když otevřete repozitář kurzu ve VS Code, můžete projekt nastavit v kontejneru. Umožňuje to [speciální `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) adresář v repozitáři kurzu. Více informací najdete níže.

> **Poznámka**: Jakmile naklonujete adresář a otevřete ho ve VS Code, editor vám automaticky nabídne instalaci rozšíření pro podporu Pythonu.

> **Poznámka**: Pokud vám VS Code nabídne znovu otevřít repozitář v kontejneru, odmítněte tuto možnost, abyste mohli používat lokálně nainstalovanou verzi Pythonu.

### Použití Jupyteru v prohlížeči

Na projektu můžete pracovat také pomocí prostředí [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) přímo v prohlížeči. Klasický Jupyter i [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) nabízejí příjemné vývojové prostředí s funkcemi, jako je automatické doplňování, zvýrazňování kódu a další.

Chcete-li spustit Jupyter lokálně, otevřete terminál/příkazový řádek, přejděte do adresáře kurzu a spusťte:

```bash
jupyter notebook
```

nebo

```bash
jupyterhub
```

Tím se spustí instance Jupyteru a adresa URL, na které k ní lze přistupovat, se zobrazí v okně příkazového řádku.

Po otevření adresy URL byste měli vidět osnovu kurzu a mít možnost přejít na libovolný `*.ipynb` soubor. Například `08-building-search-applications/python/oai-solution.ipynb`.

### Spuštění v kontejneru

Alternativou k nastavení všeho na počítači nebo v Codespace je použití [kontejneru](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Speciální `.devcontainer` složka v repozitáři kurzu umožňuje VS Code nastavit projekt v kontejneru. Pokud nepoužíváte Codespaces, bude třeba nainstalovat Docker a upřímně řečeno to vyžaduje trochu práce, proto tuto možnost doporučujeme jen těm, kdo mají zkušenosti s kontejnery.

Jedním z nejlepších způsobů, jak zabezpečit své klíče API při používání GitHub Codespaces, je využít tajné klíče Codespaces. Další informace najdete v [příručce ke správě tajných klíčů Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) .


## Lekce a technické požadavky

Kurz obsahuje lekce „Learn“, které vysvětlují koncepty generativní AI, a lekce „Build“ s praktickými ukázkami kódu v jazycích **Python** a **TypeScript** tam, kde je to možné.

V lekcích zaměřených na programování používáme Azure OpenAI v Microsoft Foundry. Budete potřebovat předplatné Azure a klíč API. Přístup je otevřený – není třeba podávat žádost – můžete tedy [vytvořit prostředek Microsoft Foundry a nasadit model](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) a získat tak svůj koncový bod a klíč.

Součástí každé lekce zaměřené na programování je také `README.md` soubor, ve kterém si můžete prohlédnout kód a výstupy, aniž byste cokoli spouštěli.

## První použití služby Azure OpenAI

Pokud se službou Azure OpenAI pracujete poprvé, přečtěte si tento návod, který vysvětluje, jak [vytvořit a nasadit prostředek služby Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## První použití rozhraní OpenAI API

Pokud rozhraní OpenAI API používáte poprvé, postupujte podle návodu, který vysvětluje, jak [vytvořit a používat rozhraní.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Seznamte se s ostatními účastníky

Na našem oficiálním serveru [AI Community Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) jsme vytvořili kanály určené k setkávání s ostatními účastníky. Je to skvělý způsob, jak navázat kontakty s podobně smýšlejícími podnikateli, tvůrci, studenty a všemi, kdo chtějí zdokonalit své znalosti generativní AI.

[![Připojit se ke kanálu Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Tým projektu bude na tomto serveru Discord také pomáhat účastníkům kurzu.

## Přispějte

Tento kurz je open source projekt. Pokud objevíte něco, co by se dalo vylepšit, nebo narazíte na problém, vytvořte [požadavek na začlenění změn](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) nebo nahlaste [problém na GitHubu](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Tým projektu bude všechny příspěvky sledovat. Přispívání do open source je skvělý způsob, jak budovat svou kariéru v oblasti generativní AI.

Většina příspěvků vyžaduje souhlas s licenční smlouvou přispěvatele (CLA) která potvrzuje, že máte právo udělit nám oprávnění k použití svého příspěvku a že nám toto oprávnění skutečně udělujete. Podrobnosti najdete na [webu CLA, licenční smlouvy přispěvatele](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Důležité: Při překladu textů v tomto repozitáři nepoužívejte strojový překlad. Překlady ověříme prostřednictvím komunity, proto se prosím zapojte pouze do překladů jazyků, které dobře ovládáte.

Když odešlete požadavek na začlenění změn, bot CLA automaticky určí, zda musíte poskytnout CLA, a příslušně označí požadavek (například štítkem nebo komentářem). Jednoduše postupujte podle pokynů, které bot zobrazí. Tento krok stačí provést pouze jednou pro všechny repozitáře, které používají naši CLA.

Tento projekt přijal [zásady chování pro open source projekty společnosti Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Další informace najdete v často kladených otázkách k zásadám chování nebo kontaktujte [e-mailovou adresu opencode](mailto:opencode@microsoft.com) s případnými dalšími dotazy nebo připomínkami.

## Začněme

Teď, když jste dokončili potřebné kroky k absolvování tohoto kurzu, můžeme začít úvodem do [generativní AI a LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->