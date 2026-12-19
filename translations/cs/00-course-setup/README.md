# Začínáme s tímto kurzem

Velmi se těšíme, až se do kurzu pustíte a uvidíte, co vás inspiruje k vytvoření s generativní AI!

Abychom vám pomohli uspět, tato stránka popisuje kroky nastavení, technické požadavky a možnosti, kde získat pomoc, pokud ji budete potřebovat.

## Kroky nastavení

Abyste mohli začít s kurzem, je třeba dokončit následující kroky.

Nejprve vyberte, kde bude váš **model** běžet. Spuštění Pythonu na vašem počítači
automaticky neznamená, že lekce běží offline: cloudové ukázky stále odesílají požadavky
poskytovateli, který je pro ně nakonfigurován. Před výběrem modelu nebo platbou za nasazení si přečtěte [průvodce poskytovateli a životním cyklem](./03-providers.md?WT.mc_id=academic-105485-koreyst)
.

| Váš cíl | Výchozí bod |
| --- | --- |
| Používat cloudové modely Microsoft Foundry | Postupujte podle [nastavení cloudového poskytovatele](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Každý model vyžaduje nasazení, povolenou metodu ověřování a kontrolu životního cyklu. |
| Používat prostředek Foundry se zakázanými klíči API | Použijte [ukázku Pythonu z lekce 06 bez klíče](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) nebo vlastní nastavení lekce 17. Jiné ukázky založené na klíčích je třeba upravit; samotné přihlášení přes CLI jejich ověřování nezmění. |
| Prohlédnout stažený model na vlastním zařízení | Postupujte podle [textové diagnostiky Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). Jde o volitelnou předběžnou kontrolu, nikoli o náhradu cloudových cvičení schválenou na šest měsíců. Spusťte ji nativně, mimo Codespaces. |

### 1. Vytvořte fork tohoto repozitáře

[Vytvořte fork celého tohoto repozitáře](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) do svého účtu GitHub, abyste mohli měnit libovolný kód a plnit úkoly. Můžete také [označit hvězdičkou (🌟) tento repozitář](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) a snadněji tak najít jej i související repozitáře.

### 2. Vytvořte codespace

Abyste předešli problémům se závislostmi při spouštění kódu, doporučujeme absolvovat tento kurz v prostředí [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Ve svém forku vyberte: **Code –> Codespaces –> New on main**

![Dialogové okno s tlačítky pro vytvoření codespace](../../../translated_images/cs/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Přidejte tajný klíč pro ukázky OpenAI

1. ⚙️ Ikona ozubeného kola –> Paleta příkazů –> Codespaces: Správa uživatelských tajných klíčů –> Přidat nový tajný klíč.
2. Název OPENAI_API_KEY, vložte svůj klíč a klikněte na Save.

V případě [lekce 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)tento krok s klíčem API přeskočte. Její ukázky v Pythonu a .NET používají přihlášení Microsoft Entra ID k projektu Foundry. Postupujte podle vlastního nastavení závislostí a prostředí v lekci, včetně Pythonu 3.12+ (doporučujeme 3.14.11) nebo .NET 8 SDK či novější.

### 3. Co dál?

| Chci…          | Přejít na…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Začít lekci 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Pracovat offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Nastavit poskytovatele LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Seznámit se s ostatními účastníky | [Připojit se k našemu Discordu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Řešení problémů


| Příznak                                   | Řešení                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Sestavení kontejneru se zaseklo > 10 min            | **Codespaces ➜ „Rebuild Container“”**                            |
| `python: command not found`               | Terminál se nepřipojil; klikněte na **+** ➜ *bash*                    |
| `401 Unauthorized` od OpenAI            | Nesprávný / vypršelý `OPENAI_API_KEY`                                |
| VS Code zobrazuje „Připojování vývojového kontejneru…“   | Obnovte kartu prohlížeče — Codespaces někdy ztratí připojení   |
| Chybí jádro notebooku                   | Nabídka notebooku ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Systémy Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Upravte `.env` soubor**: Otevřete `.env` soubor v textovém editoru (například VS Code, Notepad++ nebo jiném editoru). Přidejte do souboru následující řádky a zástupné hodnoty nahraďte skutečným koncovým bodem a klíčem pro Microsoft Foundry Models (viz [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) jak je získat):

   > **Poznámka:** Pro hostované modely použijte [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) . [Lekce 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) používá Microsoft Entra ID namísto klíčů API modelu; postupujte podle pokynů pro nastavení přímo v této lekci.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Uložte soubor**: Uložte změny a zavřete textový editor.

5. **Nainstalujte `python-dotenv`**: Pokud jste to ještě neudělali, budete muset nainstalovat `python-dotenv` balíček pro načítání proměnných prostředí ze `.env` souboru do aplikace v Pythonu. Můžete ho nainstalovat pomocí `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Načtení proměnných prostředí ve skriptu Pythonu**: Ve skriptu Pythonu použijte `python-dotenv` balíček k načtení proměnných prostředí ze `.env` souboru:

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

A je to! Úspěšně jste vytvořili `.env` soubor, přidali přihlašovací údaje Microsoft Foundry Models a načetli je do aplikace v Pythonu.

## Jak spustit kurz lokálně na počítači

Chcete-li spouštět ukázky v Pythonu lokálně, [nainstalujte Python 3.14.11](https://www.python.org/downloads/release/python-31411/) a postupujte podle [průvodce místním nastavením](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Minimální verze Pythonu pro kurz je 3.12. Lekce 17 má vlastní závislosti; její alternativa v .NET vyžaduje .NET 8 SDK nebo novější.

Chcete-li pak používat repozitář, musíte ho naklonovat:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Jakmile budete mít vše stažené, můžete začít!

## Volitelné kroky

### Instalace Minicondy

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) je odlehčený instalační program pro instalaci [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythonu a několika dalších balíčků.
Conda je správce balíčků, který usnadňuje nastavení a přepínání mezi různými prostředími Pythonu [**virtuálními prostředími**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) a balíčky. Hodí se také k instalaci balíčků, které nejsou dostupné prostřednictvím `pip`.

Při instalaci můžete postupovat podle [průvodce instalací MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) .

Po instalaci Minicondy je třeba naklonovat [repozitář](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (pokud jste to ještě neudělali)

Použijte dodaný `.devcontainer/environment.yml` soubor. Vybere nejnovější dostupnou verzi Pythonu
3.14 v kanálu Conda `defaults` :

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Vydání Condy mohou zaostávat za Python.org. Chcete-li použít přesně verzi Python 3.14.11,
postupujte podle možnosti nativní instalace Pythonu v [průvodci místním nastavením](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
U lekce s vlastním souborem požadavků vytvořte samostatné prostředí a
nainstalujte požadavky do něj, místo abyste kombinovali sady SDK.

Nyní můžete vytvořit prostředí Conda spuštěním níže uvedených příkazů v příkazovém řádku/terminálu

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Pokud narazíte na problémy, podívejte se na [průvodce prostředími Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Použití Visual Studio Code s rozšířením podpory Pythonu

Doporučujeme používat editor [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) s nainstalovaným [rozšířením podpory Pythonu](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) . Pro tento kurz ho však pouze doporučujeme, nejde o nezbytnou podmínku.

> **Poznámka**: Když otevřete repozitář kurzu ve VS Code, můžete projekt nastavit v kontejneru. Umožňuje to [speciální `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) adresář v repozitáři kurzu. Více se o tom dozvíte později.

> **Poznámka**: Po naklonování a otevření adresáře ve VS Code se automaticky zobrazí návrh na instalaci rozšíření podpory Pythonu.

> **Poznámka**: Pokud vám VS Code navrhne znovu otevřít repozitář v kontejneru, odmítněte, abyste mohli používat místně nainstalovanou verzi Pythonu.

### Použití Jupyteru v prohlížeči

Na projektu můžete pracovat také v prostředí [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) přímo v prohlížeči. Klasický Jupyter i [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) nabízejí velmi příjemné vývojové prostředí s funkcemi, jako je automatické doplňování, zvýrazňování kódu apod.

Chcete-li Jupyter spustit lokálně, přejděte do/příkazového řádku, přejděte do adresáře kurzu a spusťte:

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

Alternativou k nastavení všeho na počítači nebo v Codespace je použití [kontejneru](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Speciální `.devcontainer` složka v repozitáři kurzu umožňuje VS Code nastavit projekt v kontejneru. Mimo Codespaces to vyžaduje instalaci Dockeru a, upřímně řečeno, také určitou práci, proto tuto možnost doporučujeme jen těm, kdo mají zkušenosti s kontejnery.

Jedním z nejlepších způsobů, jak zabezpečit klíče API při používání GitHub Codespaces, je využít tajné klíče Codespaces. Další informace najdete v [průvodci správou tajných klíčů Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) .


## Lekce a technické požadavky

Kurz obsahuje lekce „Learn“, které vysvětlují koncepty generativní AI, a lekce „Build“ s praktickými ukázkami kódu v jazycích **Python** a **TypeScript** tam, kde je to možné.

V mnoha lekcích s programováním se používá Azure OpenAI v Microsoft Foundry. Potřebujete předplatné Azure
, vhodné nasazení modelu a metodu ověřování podporovanou
danou ukázkou. Dostupnost modelů, oblast, kvóta a životní cyklus se liší. Postupujte podle pokynů pro
[nastavení poskytovatele](./03-providers.md?WT.mc_id=academic-105485-koreyst) a
nepředpokládejte, že každý prostředek umožňuje použití klíčů API nebo že lze nasadit každý model z katalogu.

Součástí každé lekce s programováním je také `README.md` soubor, ve kterém si můžete prohlédnout kód a výstupy, aniž byste cokoli spouštěli.

## První použití služby Azure OpenAI

Pokud se službou Azure OpenAI pracujete poprvé, přečtěte si tohoto průvodce, který vysvětluje, jak [vytvořit a nasadit prostředek služby Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## První použití rozhraní OpenAI API

Pokud s rozhraním OpenAI API pracujete poprvé, přečtěte si průvodce, který vysvětluje, jak [vytvořit a používat rozhraní.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Seznamte se s ostatními účastníky

Na našem oficiálním serveru [AI Community Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) jsme vytvořili kanály pro setkávání s ostatními účastníky. Je to skvělý způsob, jak navázat kontakty s podobně smýšlejícími podnikateli, tvůrci, studenty a všemi, kdo chtějí posunout své znalosti generativní AI na vyšší úroveň.

[![Připojit se ke kanálu Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Tým projektu bude také na tomto serveru Discord a pomůže všem účastníkům.

## Přispějte

Tento kurz je iniciativa s otevřeným zdrojovým kódem. Pokud objevíte možnosti ke zlepšení nebo problémy, vytvořte [požadavek na začlenění změn](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) nebo nahlaste [problém na GitHubu](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Tým projektu bude sledovat všechny příspěvky. Přispívání do projektů s otevřeným zdrojovým kódem je skvělý způsob, jak budovat kariéru v oblasti generativní AI.

Většina příspěvků vyžaduje, abyste souhlasili se smlouvou Contributor License Agreement ((CLA)) a prohlásili, že máte právo udělit nám oprávnění k použití svého příspěvku a že nám je skutečně udělujete. Podrobnosti najdete na stránce [CLA, webové stránce smlouvy Contributor License Agreement](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Důležité: při překladu textu v tomto repozitáři nepoužívejte strojový překlad. Překlady ověříme prostřednictvím komunity, proto se prosím hlaste pouze k překladům do jazyků, které dobře ovládáte.

Po odeslání požadavku na začlenění změn robot CLA automaticky určí, zda je třeba poskytnout smlouvu CLA, a odpovídajícím způsobem označí požadavek (například štítkem nebo komentářem). Stačí postupovat podle pokynů robota. Tento krok budete muset provést pouze jednou pro všechny repozitáře, které naši smlouvu CLA používají.

Tento projekt přijal [zásady chování pro open source od Microsoftu](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Další informace najdete v často kladených otázkách k zásadám chování nebo se obraťte na [e-mailovou adresu opencode](mailto:opencode@microsoft.com) s dalšími dotazy či připomínkami.

## Pojďme začít

Nyní, když jste dokončili potřebné kroky k absolvování tohoto kurzu, začněme tím, že si přečteme [úvod do generativní umělé inteligence a velkých jazykových modelů](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->