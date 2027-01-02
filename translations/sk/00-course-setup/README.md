# Začíname s týmto kurzom

Veľmi sa tešíme, že začnete tento kurz a uvidíte, čo vás inšpiruje vytvoriť pomocou generatívnej AI!

Aby ste boli úspešní, táto stránka uvádza kroky nastavenia, technické požiadavky a informácie o tom, kde v prípade potreby získať pomoc.

## Kroky nastavenia

Ak chcete začať s týmto kurzom, musíte vykonať tieto kroky.

Najprv si vyberte, kde bude váš **model** bežať. Spustenie Pythonu na vašom notebooku
automaticky neznamená, že lekcia bude fungovať offline: cloudové ukážky stále odosielajú požiadavky na
nakonfigurovaného poskytovateľa. Pred výberom modelu alebo platením za nasadenie si pozrite [sprievodcu poskytovateľmi a životným cyklom](./03-providers.md?WT.mc_id=academic-105485-koreyst)
.

| Váš cieľ | Východiskový bod |
| --- | --- |
| Používať cloudové modely Microsoft Foundry | Postupujte podľa pokynov na [nastavenie cloudového poskytovateľa](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Každý model potrebuje nasadenie, povolenú metódu overovania a kontrolu životného cyklu. |
| Používať prostriedok Foundry s vypnutými kľúčmi API | Použite [ukážku Pythonu z lekcie 06 bez kľúča](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) alebo vlastné nastavenie v lekcii 17. Ostatné ukážky založené na kľúčoch treba upraviť; samotné prihlásenie cez CLI ich spôsob overovania nezmení. |
| Skontrolovať stiahnutý model vo vlastnom zariadení | Postupujte podľa [textovej diagnostiky Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). Ide o voliteľnú predbežnú kontrolu, nie o náhradu cloudových cvičení schválenú na šesť mesiacov. Spustite ju natívne, mimo Codespaces. |

### 1. Vytvorte fork tohto repozitára

[Vytvorte fork celého tohto repozitára](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) vo svojom účte GitHub, aby ste mohli meniť ľubovoľný kód a plniť výzvy. Môžete tiež [dať hviezdičku (🌟) tomuto repozitáru](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) a ľahšie ho tak nájsť spolu so súvisiacimi repozitármi.

### 2. Vytvorte codespace

Aby ste sa vyhli problémom so závislosťami pri spúšťaní kódu, odporúčame absolvovať tento kurz v prostredí [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Vo svojom forku vyberte: **Code –> Codespaces –> New on main**

![Dialógové okno s tlačidlami na vytvorenie codespace](../../../translated_images/sk/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Pridajte tajný kľúč pre ukážky OpenAI

1. Ikona ozubeného kolieska –> Command Pallete-> Codespaces : Manage user secret -> Add a new secret.
2. Názov OPENAI_API_KEY, vložte svoj kľúč a kliknite na Save.

V prípade [lekcie 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)tento krok s kľúčom API preskočte. Jej ukážky v jazykoch Python a .NET používajú prihlásenie cez Microsoft Entra ID s projektom Foundry. Postupujte podľa vlastných pokynov lekcie na nastavenie závislostí a prostredia vrátane Pythonu 3.12+ (odporúčame 3.14.11) alebo .NET 8 SDK či novší.

### 3. Čo ďalej?

| Chcem…          | Prejsť na…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Začať lekciu 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Pracovať offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Nastaviť poskytovateľa LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Spoznávať ostatných študentov | [Pripojiť sa k nášmu Discordu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Riešenie problémov


| Príznak                                   | Riešenie                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Zostavovanie kontajnera sa zaseklo > 10 min            | **Codespaces ➜ „Rebuild Container“”**                            |
| `python: command not found`               | Terminál sa nepripojil; kliknite na **+** ➜ *bash*                    |
| `401 Unauthorized` z OpenAI            | Nesprávny / vypršaný `OPENAI_API_KEY`                                |
| VS Code zobrazuje „Dev container mounting…“   | Obnovte kartu prehliadača — Codespaces niekedy stratí spojenie   |
| Chýba jadro notebooku                   | Ponuka notebooku ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Systémy založené na Unixe:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Upravte `.env` súbor**: Otvorte `.env` súbor v textovom editore (napríklad VS Code, Notepad++ alebo ľubovoľnom inom editore). Pridajte do súboru nasledujúce riadky a zástupné hodnoty nahraďte skutočným koncovým bodom a kľúčom Microsoft Foundry Models (pozrite si [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) informácie o ich získaní):

   > **Poznámka:** Použite [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) pre hosťované modely. [Lekcia 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) používa Microsoft Entra ID namiesto kľúčov API modelu; postupujte podľa pokynov na nastavenie priamo v lekcii.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Uložte súbor**: Uložte zmeny a zatvorte textový editor.

5. **Inštalácia `python-dotenv`**: Ak ste to ešte neurobili, budete musieť nainštalovať `python-dotenv` balík na načítanie premenných prostredia zo `.env` súboru do aplikácie Python. Môžete ho nainštalovať pomocou `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Načítanie premenných prostredia v skripte Python**: V skripte Python použite `python-dotenv` balík na načítanie premenných prostredia zo `.env` súboru:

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

A je to! Úspešne ste vytvorili `.env` súbor, pridali prihlasovacie údaje Microsoft Foundry Models a načítali ich do aplikácie Python.

## Ako spúšťať lokálne na počítači

Ak chcete lokálne spúšťať ukážky v jazyku Python, [nainštalujte Python 3.14.11](https://www.python.org/downloads/release/python-31411/) a postupujte podľa [sprievodcu lokálnym nastavením](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Minimálnou verziou Pythonu pre kurz je Python 3.12. Lekcia 17 má vlastné závislosti; jej alternatíva v .NET vyžaduje .NET 8 SDK alebo novší.

Ak chcete používať repozitár, musíte ho naklonovať:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Po stiahnutí všetkých súborov môžete začať!

## Voliteľné kroky

### Inštalácia Minicondy

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) je odľahčený inštalátor na inštaláciu [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythonu a niekoľkých balíkov.
Conda je správca balíkov, ktorý uľahčuje nastavenie a prepínanie medzi rôznymi prostrediami Pythonu [**virtuálnymi prostrediami**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) a balíkmi. Hodí sa aj na inštaláciu balíkov, ktoré nie sú dostupné cez `pip`.

Môžete postupovať podľa [sprievodcu inštaláciou MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) a nastaviť ju.

Po nainštalovaní Minicondy musíte naklonovať [repozitár](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ak ste to ešte neurobili)

Použite poskytnutý `.devcontainer/environment.yml` súbor. Vyberie najnovšiu verziu Pythonu
3.14 dostupnú v kanáli Conda `defaults` :

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Vydania Condy môžu zaostávať za Python.org. Ak chcete použiť presnú verziu Python 3.14.11,
postupujte podľa možnosti natívneho Pythonu v [sprievodcovi lokálnym nastavením](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Ak má lekcia vlastný súbor s požiadavkami, vytvorte samostatné prostredie a
nainštalujte tieto požiadavky namiesto kombinovania sád SDK.

Potom môžete vytvoriť prostredie Conda spustením nasledujúcich príkazov v príkazovom riadku/termináli

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Ak narazíte na problémy, pozrite si [sprievodcu prostrediami Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Používanie Visual Studio Code s rozšírením podpory Pythonu

Odporúčame používať editor [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) s nainštalovaným [rozšírením podpory Pythonu](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) pre tento kurz. Ide však len o odporúčanie, nie o nevyhnutnú požiadavku

> **Poznámka**: Po otvorení repozitára kurzu vo VS Code môžete projekt nastaviť v kontajneri. Je to vďaka [špeciálnemu `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) priečinku v repozitári kurzu. Viac sa o tom dozviete neskôr.

> **Poznámka**: Po naklonovaní a otvorení priečinka vo VS Code sa automaticky zobrazí návrh na inštaláciu rozšírenia podpory Pythonu.

> **Poznámka**: Ak vám VS Code navrhne opätovné otvorenie repozitára v kontajneri, odmietnite túto požiadavku, aby ste mohli používať lokálne nainštalovanú verziu Pythonu.

### Používanie Jupyteru v prehliadači

Na projekte môžete pracovať aj pomocou prostredia [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) priamo v prehliadači. Klasický Jupyter aj [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) poskytujú veľmi príjemné vývojové prostredie s funkciami, ako je automatické dopĺňanie, zvýrazňovanie kódu a podobne.

Ak chcete spustiť Jupyter lokálne, otvorte terminál/príkazového riadka, prejdite do adresára kurzu a spustite:

```bash
jupyter notebook
```

alebo

```bash
jupyterhub
```

Spustí sa inštancia Jupyteru a URL adresa na jej otvorenie sa zobrazí v okne príkazového riadka.

Po otvorení URL adresy by ste mali vidieť prehľad kurzu a mať možnosť prejsť na ľubovoľný `*.ipynb` súbor. Napríklad `08-building-search-applications/python/oai-solution.ipynb`.

### Spustenie v kontajneri

Alternatívou k nastaveniu všetkého na počítači alebo v prostredí Codespace je použitie [kontajnera](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Špeciálny `.devcontainer` priečinok v repozitári kurzu umožňuje VS Code nastaviť projekt v kontajneri. Mimo Codespaces si to vyžaduje nainštalovanie Dockeru a, úprimne povedané, trochu práce, preto túto možnosť odporúčame len tým, ktorí majú skúsenosti s prácou s kontajnermi.

Jedným z najlepších spôsobov, ako zabezpečiť kľúče API pri používaní GitHub Codespaces, je používať tajné kľúče Codespaces. Viac sa dozviete v [sprievodcovi správou tajných kľúčov Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) .


## Lekcie a technické požiadavky

Kurz obsahuje lekcie „Learn“, ktoré vysvetľujú koncepty generatívnej AI, a lekcie „Build“ s praktickými ukážkami kódu v jazykoch **Python** a **TypeScript** všade tam, kde je to možné.

V mnohých lekciách programovania sa používa Azure OpenAI v Microsoft Foundry. Potrebujete predplatné Azure
, oprávnené nasadenie modelu a metódu overovania podporovanú
danou ukážkou. Prístup k modelom, oblasť, kvóta a životný cyklus sa líšia. Postupujte podľa pokynov na
[nastavenie poskytovateľa](./03-providers.md?WT.mc_id=academic-105485-koreyst) a ne
predpokladajte, že každý prostriedok povoľuje kľúče API alebo že možno nasadiť každý model z katalógu.

Každá lekcia programovania obsahuje aj `README.md` súbor, v ktorom si môžete zobraziť kód a výstupy bez toho, aby ste čokoľvek spúšťali.

## Prvé použitie služby Azure OpenAI

Ak so službou Azure OpenAI pracujete prvýkrát, postupujte podľa tohto sprievodcu, ktorý vysvetľuje, ako [vytvoriť a nasadiť prostriedok služby Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Prvé použitie rozhrania API OpenAI

Ak rozhranie API OpenAI používate prvýkrát, postupujte podľa sprievodcu, ktorý vysvetľuje, ako [vytvoriť a používať rozhranie.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Spoznajte ostatných študentov

V našom oficiálnom serveri [AI Community Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) sme vytvorili kanály na zoznámenie s ostatnými študentmi. Je to skvelý spôsob, ako nadviazať kontakty s podnikateľmi, tvorcami, študentmi a každým, kto chce zlepšiť svoje zručnosti v oblasti generatívnej AI.

[![Pripojte sa ku kanálu Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Tím projektu bude na tomto serveri Discord tiež pomáhať študentom.

## Prispejte

Tento kurz je iniciatívou s otvoreným zdrojovým kódom. Ak nájdete priestor na zlepšenie alebo problém, vytvorte [žiadosť o začlenenie zmien](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) alebo nahláste [problém na GitHube](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Tím projektu bude sledovať všetky príspevky. Prispievanie k projektom s otvoreným zdrojovým kódom je skvelý spôsob, ako budovať kariéru v oblasti generatívnej AI.

Pri väčšine príspevkov musíte súhlasiť s licenčnou zmluvou prispievateľa (CLA) a vyhlásiť, že máte právo udeliť nám práva na používanie svojho príspevku a že nám ich skutočne udeľujete. Podrobnosti nájdete na stránke [CLA, webovej stránke licenčnej zmluvy prispievateľa](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Dôležité: pri preklade textu v tomto repozitári nepoužívajte strojový preklad. Preklady overíme prostredníctvom komunity, preto sa hláste na preklady iba v jazykoch, ktoré dobre ovládate.

Po odoslaní žiadosti o začlenenie zmien robot CLA automaticky určí, či musíte poskytnúť CLA, a príslušne označí žiadosť (napríklad štítkom alebo komentárom). Jednoducho postupujte podľa pokynov robota. Tento postup budete musieť absolvovať len raz pre všetky repozitáre, ktoré používajú našu CLA.

Tento projekt prijal [kódex správania pre projekty s otvoreným zdrojovým kódom Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Ďalšie informácie nájdete v častých otázkach ku kódexu správania alebo kontaktujte [e-mail opencode](mailto:opencode@microsoft.com) v prípade ďalších otázok alebo pripomienok.

## Začíname

Teraz, keď ste dokončili potrebné kroky na absolvovanie tohto kurzu, začnime tým, že získame [úvod do generatívnej AI a veľkých jazykových modelov](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->