# Začíname s týmto kurzom

Veľmi sa tešíme, že začínate tento kurz, a sme zvedaví, čo vás inšpiruje vytvoriť pomocou generatívnej AI!

Aby ste kurz úspešne zvládli, na tejto stránke nájdete postup nastavenia, technické požiadavky a informácie o tom, kde v prípade potreby získať pomoc.

## Kroky nastavenia

Ak chcete začať s týmto kurzom, musíte vykonať nasledujúce kroky.

### 1. Vytvorte fork tohto repozitára

[Vytvorte fork celého tohto repozitára](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) do svojho účtu GitHub, aby ste mohli upravovať kód a plniť úlohy. Môžete tiež [označiť hviezdičkou (🌟) tento repozitár](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) a ľahšie tak nájsť tento aj súvisiace repozitáre.

### 2. Vytvorte codespace

Aby ste sa vyhli problémom so závislosťami pri spúšťaní kódu, odporúčame absolvovať tento kurz v prostredí [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Vo svojom forku: **Code –> Codespaces –> New on main**

![Dialógové okno zobrazujúce tlačidlá na vytvorenie codespace](../../../translated_images/sk/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Pridajte tajný údaj pre príklady s OpenAI

1. ⚙️ Ikona ozubeného kolieska –> Paleta príkazov –> Codespaces : Spravovať tajné údaje používateľa –> Pridať nový tajný údaj.
2. Názov OPENAI_API_KEY, vložte svoj kľúč a kliknite na Save.

V prípade [lekcie 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)tento krok s kľúčom API preskočte. Jej ukážky v jazykoch Python a .NET používajú na prihlásenie Microsoft Entra ID s projektom Foundry. Postupujte podľa vlastných pokynov lekcie na nastavenie závislostí a prostredia vrátane Pythonu 3.12 alebo novšej verzie (odporúča sa verzia 3.14.11) alebo súpravy SDK .NET 8 či novšej.

### 3. Čo ďalej?

| Chcem…          | Prejsť na…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Začať lekciu 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Pracovať offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Nastaviť poskytovateľa LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Zoznámiť sa s ostatnými študentmi | [Pridajte sa na náš Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Riešenie problémov


| Príznak                                   | Riešenie                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Zostavenie kontajnera sa zaseklo > 10 min            | **Codespaces ➜ „Rebuild Container“”**                            |
| `python: command not found`               | Terminál sa nepripojil; kliknite na **+** ➜ *bash*                    |
| `401 Unauthorized` z OpenAI            | Nesprávny / platnosť vypršala `OPENAI_API_KEY`                                |
| Vo VS Code sa zobrazuje „Dev container mounting…“   | Obnovte kartu prehliadača — Codespaces občas stratí pripojenie   |
| Chýba jadro notebooku                   | Ponuka Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Systémy založené na Unixe:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Upravte `.env` súbor**: Otvorte `.env` súbor v textovom editore (napríklad vo VS Code, Notepad++ alebo inom editore). Do súboru pridajte nasledujúce riadky a zástupné hodnoty nahraďte skutočným koncovým bodom a kľúčom Microsoft Foundry Models (pozrite si [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) ako ich získať):

   > **Poznámka:** Použite [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) pre modely hostované v cloude. [Lekcia 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) používa Microsoft Entra ID namiesto kľúčov API modelu; postupujte podľa pokynov na nastavenie v danej lekcii.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Uložte súbor**: Uložte zmeny a zatvorte textový editor.

5. **Nainštalujte `python-dotenv`**: Ak ste tak ešte neurobili, budete musieť nainštalovať `python-dotenv` balík na načítanie premenných prostredia zo `.env` súboru do svojej aplikácie v Pythone. Môžete ho nainštalovať pomocou `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Načítanie premenných prostredia v skripte Pythonu**: V skripte Pythonu použite `python-dotenv` balík na načítanie premenných prostredia zo `.env` súboru:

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

To je všetko! Úspešne ste vytvorili `.env` súbor, pridali prihlasovacie údaje Microsoft Foundry Models a načítali ich do aplikácie v Pythone.

## Ako spustiť kurz lokálne v počítači

Ak chcete lokálne spúšťať ukážky v Pythone, [nainštalujte Python 3.14.11](https://www.python.org/downloads/release/python-31411/) a postupujte podľa [príručky na lokálne nastavenie](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Minimálnou požadovanou verziou Pythonu pre kurz je 3.12. Lekcia 17 má vlastné závislosti; jej alternatíva v .NET vyžaduje súpravu SDK .NET 8 alebo novšiu.

Potom budete musieť repozitár naklonovať:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Keď budete mať všetko stiahnuté, môžete začať!

## Voliteľné kroky

### Inštalácia Minicondy

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) je odľahčený inštalátor na inštaláciu [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythonu a niekoľkých balíkov.
Conda je správca balíkov, ktorý uľahčuje nastavenie a prepínanie medzi rôznymi prostrediami [**virtuálnymi**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) a balíkmi. Hodí sa aj na inštaláciu balíkov, ktoré nie sú dostupné cez `pip`.

Môžete postupovať podľa [sprievodcu inštaláciou MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) a nastaviť ju.

Po nainštalovaní Minicondy musíte naklonovať [repozitár](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ak ste tak ešte neurobili)

Použite dodaný `.devcontainer/environment.yml` súbor. Vyberá najnovšiu verziu Pythonu
3.14 dostupnú v kanáli `defaults` Conda:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Vydania Conda môžu zaostávať za Python.org. Ak chcete použiť presne vydanie Pythonu 3.14.11,
postupujte podľa možnosti natívneho Pythonu v [príručke na lokálne nastavenie](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Ak má lekcia vlastný súbor požiadaviek, vytvorte samostatné prostredie a
nainštalujte tieto požiadavky namiesto kombinovania súprav SDK.

Teraz môžete vytvoriť prostredie Conda spustením nasledujúcich príkazov v príkazovom riadku/termináli

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Ak narazíte na problémy, pozrite si [sprievodcu prostrediami Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Používanie Visual Studio Code s rozšírením podpory Pythonu

Odporúčame používať editor [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) s nainštalovaným [rozšírením podpory Pythonu](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) pre tento kurz. Ide však skôr o odporúčanie než o povinnú požiadavku

> **Poznámka**: Keď otvoríte repozitár kurzu vo VS Code, môžete projekt nastaviť v kontajneri. Umožňuje to [špeciálny `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) adresár v repozitári kurzu. Viac sa o tom dozviete neskôr.

> **Poznámka**: Keď naklonujete a otvoríte adresár vo VS Code, automaticky sa zobrazí návrh na inštaláciu rozšírenia podpory Pythonu.

> **Poznámka**: Ak vám VS Code navrhne opätovné otvorenie repozitára v kontajneri, odmietnite túto požiadavku, aby ste mohli používať lokálne nainštalovanú verziu Pythonu.

### Používanie Jupyteru v prehliadači

Na projekte môžete pracovať aj pomocou prostredia [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) priamo v prehliadači. Klasický Jupyter aj [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) ponúkajú veľmi príjemné vývojové prostredie s funkciami, ako sú automatické dopĺňanie, zvýrazňovanie kódu a podobne.

Ak chcete lokálne spustiť Jupyter, otvorte terminál/príkazový riadok, prejdite do adresára kurzu a spustite:

```bash
jupyter notebook
```

alebo

```bash
jupyterhub
```

Spustí sa inštancia Jupyteru a v okne príkazového riadka sa zobrazí URL adresa, pomocou ktorej k nej získate prístup.

Po otvorení URL adresy by ste mali vidieť prehľad kurzu a môcť prejsť na ľubovoľný `*.ipynb` súbor. Napríklad, `08-building-search-applications/python/oai-solution.ipynb`.

### Spustenie v kontajneri

Alternatívou k nastavovaniu všetkého v počítači alebo v prostredí Codespace je použitie [kontajnera](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Špeciálny `.devcontainer` priečinok v repozitári kurzu umožňuje VS Code nastaviť projekt v kontajneri. Mimo služby Codespaces si to bude vyžadovať inštaláciu Dockeru a, úprimne povedané, je s tým trochu práce, preto túto možnosť odporúčame len tým, ktorí majú skúsenosti s prácou s kontajnermi.

Jedným z najlepších spôsobov, ako zabezpečiť kľúče API pri používaní GitHub Codespaces, je používať tajné údaje Codespaces. Ďalšie informácie nájdete v [sprievodcovi správou tajných údajov Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) .


## Lekcie a technické požiadavky

Kurz obsahuje lekcie „Učiť sa“, ktoré vysvetľujú pojmy generatívnej AI, a lekcie „Tvoriť“ s praktickými ukážkami kódu v jazykoch **Python** a **TypeScript** všade, kde je to možné.

V lekciách s kódovaním používame Azure OpenAI v Microsoft Foundry. Budete potrebovať predplatné Azure a kľúč API. Prístup je otvorený — nie je potrebná žiadna žiadosť — takže môžete [vytvoriť prostriedok Microsoft Foundry a nasadiť model](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) a získať tak koncový bod a kľúč.

Každá lekcia s kódovaním obsahuje aj `README.md` súbor, v ktorom si môžete pozrieť kód a výstupy bez spúšťania čohokoľvek.

## Prvé použitie služby Azure OpenAI

Ak so službou Azure OpenAI pracujete prvýkrát, postupujte podľa tohto sprievodcu, ktorý vysvetľuje, ako [vytvoriť a nasadiť prostriedok služby Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Prvé použitie rozhrania API OpenAI

Ak rozhranie API OpenAI používate prvýkrát, postupujte podľa sprievodcu, ktorý vysvetľuje, ako [vytvoriť a používať rozhranie.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Zoznámte sa s ostatnými študentmi

V našom oficiálnom serveri [AI Community Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) sme vytvorili kanály, kde sa môžete stretnúť s ostatnými študentmi. Je to skvelý spôsob, ako nadviazať kontakty s podobne zmýšľajúcimi podnikateľmi, tvorcami, študentmi a každým, kto sa chce zdokonaliť v generatívnej AI.

[![Pridajte sa do kanála Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Tím projektu bude na tomto serveri Discord tiež pomáhať študentom.

## Prispievanie

Tento kurz je iniciatívou s otvoreným zdrojovým kódom. Ak nájdete priestor na zlepšenie alebo problém, vytvorte [požiadavku na stiahnutie zmien](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) alebo nahláste [problém na GitHube](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Tím projektu bude sledovať všetky príspevky. Prispievanie k projektom s otvoreným zdrojovým kódom je skvelý spôsob, ako budovať kariéru v oblasti generatívnej AI.

Pri väčšine príspevkov je potrebné súhlasiť s dohodou o licencii prispievateľa (CLA) , v ktorej vyhlasujete, že máte právo udeliť nám práva na použitie svojho príspevku a skutočne nám ich udeľujete. Podrobnosti nájdete na stránke [CLA, webovej stránke dohody o licencii prispievateľa](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Dôležité: pri prekladaní textu v tomto repozitári nepoužívajte strojový preklad. Preklady budeme overovať v komunite, preto sa, prosím, zapájajte len do prekladov v jazykoch, ktoré ovládate.

Po odoslaní požiadavky na stiahnutie zmien bot CLA automaticky určí, či musíte poskytnúť CLA, a príslušne označí požiadavku (napríklad štítkom alebo komentárom). Jednoducho postupujte podľa pokynov bota. Tento postup budete musieť absolvovať iba raz vo všetkých našich repozitároch, na ktoré sa vzťahuje naše CLA.

Tento projekt prijal [Kódex správania pre open source projekty spoločnosti Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Ďalšie informácie nájdete v často kladených otázkach ku Kódexu správania alebo kontaktujte [e-mailom tím opencode](mailto:opencode@microsoft.com) v prípade ďalších otázok alebo pripomienok.

## Začnime

Teraz, keď ste dokončili potrebné kroky na absolvovanie tohto kurzu, môžeme začať a prejsť si [úvod do generatívnej AI a LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->