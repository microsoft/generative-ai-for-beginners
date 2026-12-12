# Začínáme s tímto kurzem

Máme velkou radost, že začínáte tento kurz, a těšíme se, čím vás generativní AI inspiruje k tvorbě!

Abychom vám zajistili úspěch, tato stránka popisuje kroky nastavení, technické požadavky a možnosti, kde získat pomoc.

## Kroky nastavení

Než začnete tento kurz, je třeba dokončit následující kroky.

### 1. Forkněte tento repozitář

[Forkněte celý tento repozitář](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) do svého účtu GitHub, abyste mohli upravovat kód a plnit úkoly. Můžete také [označit hvězdičkou (🌟) tento repozitář](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) , abyste ho i související repozitáře snadněji našli.

### 2. Vytvořte codespace

Abyste se vyhnuli problémům se závislostmi při spouštění kódu, doporučujeme absolvovat tento kurz v prostředí [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Ve svém forku: **Kód –> Codespaces –> Nový v hlavní větvi**

![Dialogové okno s tlačítky pro vytvoření codespace](../../../translated_images/cs/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Přidejte tajný klíč pro ukázky OpenAI

1. ⚙️ Ikona ozubeného kola –> Paleta příkazů –> Codespaces: Spravovat uživatelský tajný klíč –> Přidat nový tajný klíč.
2. Název OPENAI_API_KEY, vložte svůj klíč a klikněte na Save.

V lekci [Lekce 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)tento krok s klíčem API přeskočte. Ukázky Pythonu a .NET používají přihlášení pomocí Microsoft Entra ID s projektem Foundry. Postupujte podle pokynů lekce pro nastavení závislostí a prostředí, včetně Pythonu 3.12+ (doporučujeme 3.14.11) nebo .NET 8 SDK či novější.

### 3. Co dál?

| Chci…          | Přejít na…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Začít lekci 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Pracovat offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Nastavit poskytovatele LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Seznámit se s ostatními studenty | [Připojit se k našemu Discordu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Řešení problémů


| Příznak                                   | Řešení                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Sestavení kontejneru se zaseklo > 10 min            | **Codespaces ➜ „Znovu sestavit kontejner”**                            |
| `python: command not found`               | Terminál se nepřipojil; klikněte na **+** ➜ *bash*                    |
| `401 Unauthorized` z OpenAI            | Nesprávný / nebo vypršel `OPENAI_API_KEY`                                |
| Ve VS Code se zobrazuje „Dev container mounting…“   | Obnovte kartu prohlížeče — Codespaces někdy ztratí připojení   |
| Chybí jádro notebooku                   | Nabídka Notebook ➜ **Jádro ▸ Vybrat jádro ▸ Python 3**           |

   Systémy založené na Unixu:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Upravte `.env` soubor**: Otevřete `.env` soubor v textovém editoru (např. ve VS Code, Notepad++ nebo jiném editoru). Do souboru přidejte následující řádky a zástupné symboly nahraďte skutečným koncovým bodem a klíčem Microsoft Foundry Models (viz [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) jak je získat):

   > **Poznámka:** Použijte [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) pro hostované modely. [Lekce 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) používá místo klíčů API modelu přihlášení pomocí Microsoft Entra ID; postupujte podle pokynů pro nastavení uvedených přímo v lekci.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Uložte soubor**: Uložte změny a zavřete textový editor.

5. **Instalujte `python-dotenv`**: Pokud jste to ještě neudělali, budete muset nainstalovat `python-dotenv` balíček pro načítání proměnných prostředí ze `.env` souboru do aplikace Python. Nainstalovat ho můžete pomocí `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Načtení proměnných prostředí ve skriptu Python**: Ve skriptu Python použijte `python-dotenv` balíček k načtení proměnných prostředí ze `.env` souboru:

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

A je to! Úspěšně jste vytvořili `.env` soubor, přidali přihlašovací údaje Microsoft Foundry Models a načetli je do aplikace Python.

## Jak spustit kurz místně na počítači

Chcete-li spouštět ukázky Pythonu místně, [nainstalujte Python 3.14.11](https://www.python.org/downloads/release/python-31411/) a postupujte podle [průvodce místním nastavením](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Minimální verze Pythonu pro kurz je 3.12. Lekce 17 má vlastní závislosti; její alternativa pro .NET vyžaduje .NET 8 SDK nebo novější.

Poté, abyste mohli používat repozitář, musíte ho naklonovat:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Jakmile máte vše naklonováno, můžete začít!

## Volitelné kroky

### Instalace Minicondy

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) je odlehčený instalační program pro instalaci [Condy](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythonu a několika balíčků.
Conda je správce balíčků, který usnadňuje nastavení a přepínání mezi různými prostředími Pythonu [**virtuálními prostředími**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) a balíčky. Hodí se také k instalaci balíčků, které nejsou dostupné prostřednictvím `pip`.

Můžete postupovat podle [průvodce instalací MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) a nastavit ji.

Po instalaci Minicondy je třeba naklonovat [repozitář](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (pokud jste to ještě neudělali)

Použijte poskytnutý `.devcontainer/environment.yml` soubor. Vybere nejnovější verzi Pythonu
3.14 dostupnou v kanálu Condy `defaults` :

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Vydání Condy mohou zaostávat za Python.org. Chcete-li použít přesně Python 3.14.11,
postupujte podle nativní možnosti Pythonu v [průvodci místním nastavením](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
U lekce s vlastním souborem požadavků vytvořte samostatné prostředí a
nainstalujte tyto požadavky, místo abyste kombinovali různé sady SDK.

Po dokončení můžete vytvořit prostředí Conda spuštěním níže uvedených příkazů v příkazovém/terminálu

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Pokud narazíte na problémy, podívejte se do [průvodce prostředími Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Použití Visual Studio Code s rozšířením podpory Pythonu

Doporučujeme používat editor [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) s nainstalovaným [rozšířením podpory Pythonu](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) pro tento kurz. Jde však spíše o doporučení než o striktní požadavek

> **Poznámka**: Otevřete-li repozitář kurzu ve VS Code, můžete projekt nastavit v kontejneru. Je to díky [speciálnímu `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) adresáři v repozitáři kurzu. Více o tom později.

> **Poznámka**: Jakmile naklonujete a otevřete adresář ve VS Code, automaticky se zobrazí návrh na instalaci rozšíření podpory Pythonu.

> **Poznámka**: Pokud VS Code navrhne znovu otevřít repozitář v kontejneru, odmítněte, abyste mohli používat místně nainstalovanou verzi Pythonu.

### Použití Jupyteru v prohlížeči

Na projektu můžete pracovat také pomocí prostředí [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) přímo v prohlížeči. Klasický Jupyter i [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) nabízejí velmi příjemné vývojové prostředí s funkcemi, jako je automatické doplňování, zvýrazňování kódu apod.

Chcete-li Jupyter spustit místně, přejděte do terminálu/příkazového řádku, přejděte do adresáře kurzu a spusťte:

```bash
jupyter notebook
```

nebo

```bash
jupyterhub
```

Tím se spustí instance Jupyteru a adresa URL pro její otevření se zobrazí v okně příkazového řádku.

Po otevření adresy URL byste měli vidět osnovu kurzu a mít možnost přejít do libovolného `*.ipynb` souboru. Například `08-building-search-applications/python/oai-solution.ipynb`.

### Spuštění v kontejneru

Alternativou k nastavování všeho na počítači nebo v Codespace je použití [kontejneru](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Speciální `.devcontainer` složka v repozitáři kurzu umožňuje VS Code nastavit projekt v kontejneru. Mimo Codespaces to vyžaduje instalaci Dockeru a upřímně řečeno to dá trochu práce, proto to doporučujeme jen těm, kdo mají zkušenosti s kontejnery.

Jedním z nejlepších způsobů, jak při používání GitHub Codespaces zabezpečit klíče API, je využít tajné klíče Codespaces. Další informace najdete v [průvodci správou tajných klíčů Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) .


## Lekce a technické požadavky

Kurz obsahuje lekce „Learn“, které vysvětlují koncepty generativní AI, a lekce „Build“ s praktickými ukázkami kódu v jazycích **Python** a **TypeScript** všude, kde je to možné.

V lekcích zaměřených na programování používáme Azure OpenAI v Microsoft Foundry. Budete potřebovat předplatné Azure a klíč API. Přístup je otevřený – není třeba podávat žádost – takže můžete [vytvořit prostředek Microsoft Foundry a nasadit model](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) , abyste získali koncový bod a klíč.

Každá lekce programování obsahuje také `README.md` soubor, kde si můžete prohlédnout kód a výstupy, aniž byste cokoli spouštěli.

## První použití služby Azure OpenAI

Pokud se službou Azure OpenAI pracujete poprvé, postupujte podle tohoto průvodce, který vysvětluje, jak [vytvořit a nasadit prostředek služby Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## První použití rozhraní OpenAI API

Pokud s rozhraním OpenAI API pracujete poprvé, postupujte podle průvodce, který vysvětluje, jak [vytvořit a používat rozhraní.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Seznamte se s ostatními studenty

Na našem oficiálním serveru [AI Community Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) jsme vytvořili kanály, kde se můžete seznámit s ostatními studenty. Je to skvělý způsob, jak navázat kontakty s podobně smýšlejícími podnikateli, tvůrci, studenty i dalšími lidmi, kteří chtějí zlepšit své dovednosti v generativní AI.

[![Připojit se ke kanálu Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Tým projektu bude také na tomto serveru Discord a bude studentům pomáhat.

## Přispívání

Tento kurz je open-source projekt. Pokud objevíte něco, co lze zlepšit, nebo nějaký problém, vytvořte [žádost o začlenění změn (pull request)](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) nebo založte [issue na GitHubu](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Tým projektu bude sledovat všechny příspěvky. Přispívání do open source je skvělý způsob, jak budovat kariéru v oblasti generativní AI.

Většina příspěvků vyžaduje souhlas s licenční smlouvou přispěvatele (CLA) , v níž prohlašujete, že máte právo udělit nám práva k použití svého příspěvku a že nám je skutečně udělujete. Podrobnosti najdete na [webu CLA (Contributor License Agreement)](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Důležité: Při překladu textu v tomto repozitáři nepoužívejte strojový překlad. Překlady ověříme prostřednictvím komunity, proto se prosím zapojujte pouze do překladů jazyků, které dobře ovládáte.

Po odeslání žádosti o začlenění změn bot CLA automaticky určí, zda musíte poskytnout CLA, a příslušným způsobem označí PR (např. štítkem nebo komentářem). Stačí postupovat podle pokynů bota. To budete muset udělat pouze jednou pro všechny repozitáře, které používají naše CLA.

Tento projekt přijal [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Další informace najdete v častých dotazech ke kodexu chování nebo se obraťte na [e-mail opencode](mailto:opencode@microsoft.com) v případě dalších dotazů nebo připomínek.

## Pusťme se do toho

Nyní, když jste dokončili potřebné kroky k absolvování tohoto kurzu, můžeme začít úvodem do [generativní AI a LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->