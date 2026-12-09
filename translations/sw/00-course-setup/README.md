# Kuanza na kozi hii

Tunafurahi sana kwamba unaanza kozi hii na kuona utakachohamasishwa kujenga kwa kutumia AI zalishi!

Ili kuhakikisha unafanikiwa, ukurasa huu unaeleza hatua za usanidi, mahitaji ya kiufundi na mahali pa kupata usaidizi ukihitaji.

## Hatua za Usanidi

Ili kuanza kozi hii, utahitaji kukamilisha hatua zifuatazo.

### 1. Fanya Fork ya Repo Hii

[Fanya fork ya repo hii yote](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) kwenye akaunti yako ya GitHub ili uweze kubadilisha msimbo wowote na kukamilisha changamoto. Unaweza pia [kuweka nyota (🌟) kwenye repo hii](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) ili iwe rahisi kuipata pamoja na repo zinazohusiana.

### 2. Unda Codespace

Ili kuepuka matatizo ya utegemezi unapoendesha msimbo, tunapendekeza uendeshe kozi hii katika [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Kwenye fork yako: **Code -> Codespaces -> Mpya kwenye main**

![Kidirisha kinachoonyesha vitufe vya kuunda codespace](../../../translated_images/sw/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Ongeza siri kwa mifano ya OpenAI

1. ⚙️ Aikoni ya gia -> Paleti ya Amri-> Codespaces : Dhibiti siri za mtumiaji -> Ongeza siri mpya.
2. Jina OPENAI_API_KEY, bandika ufunguo wako, kisha ubofye Save.

Kwa [Somo la 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ruka hatua hii ya ufunguo wa API. Mifano yake ya Python na .NET hutumia kuingia kwa Microsoft Entra ID pamoja na mradi wa Foundry. Fuata usanidi wa utegemezi na mazingira wa somo lenyewe, ikiwemo Python 3.11+ au .NET 8 SDK au matoleo ya baadaye.

### 3. Nini kinafuata?

| Nataka…          | Nenda kwenye…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Anza Somo la 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Fanya kazi bila mtandao        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Sanidi Mtoa Huduma wa LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Kutana na wanafunzi wengine | [Jiunge na Discord yetu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Utatuzi wa Matatizo


| Dalili                                   | Suluhisho                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Ujenzi wa kontena umekwama > dakika 10            | **Codespaces ➜ “Jenga Upya Kontena”**                            |
| `python: command not found`               | Terminal haijaunganishwa; bofya **+** ➜ *bash*                    |
| `401 Unauthorized` kutoka OpenAI            | Si sahihi / muda wake umeisha `OPENAI_API_KEY`                                |
| VS Code inaonyesha “Dev container mounting…”   | Onyesha upya kichupo cha kivinjari—wakati mwingine Codespaces hupoteza muunganisho   |
| Kernel ya Notebook haipo                   | Menyu ya Notebook ➜ **Kernel ▸ Chagua Kernel ▸ Python 3**           |

   Mifumo inayotumia Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Hariri `.env` Faili**: Fungua `.env` faili katika kihariri cha maandishi (kwa mfano, VS Code, Notepad++ au kihariri kingine chochote). Ongeza mistari ifuatayo kwenye faili, ukibadilisha viwakilishi kwa endpoint na ufunguo wako halisi wa Microsoft Foundry Models (tazama [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) jinsi ya kuvipata):

   > **Kumbuka:** Tumia [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) kwa modeli zinazopangishwa. [Somo la 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) hutumia Microsoft Entra ID badala ya funguo za API za modeli; fuata usanidi wa somo husika.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Hifadhi Faili**: Hifadhi mabadiliko na ufunge kihariri cha maandishi.

5. **Sakinisha `python-dotenv`**: Ikiwa bado hujafanya hivyo, utahitaji kusakinisha kifurushi cha `python-dotenv` kupakia vigeu vya mazingira kutoka kwenye faili ya `.env` kwenye programu yako ya Python. Unaweza kukisakinisha kwa kutumia `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Pakia Vigeu vya Mazingira kwenye Skripti Yako ya Python**: Katika skripti yako ya Python, tumia kifurushi cha `python-dotenv` kupakia vigeu vya mazingira kutoka kwenye faili ya `.env` :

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

Hayo tu! Umefanikiwa kuunda faili ya `.env` , kuongeza vitambulisho vyako vya Microsoft Foundry Models na kuvipakia kwenye programu yako ya Python.

## Jinsi ya Kuendesha Kwenye Kompyuta Yako

Ili kuendesha mifano ya Python kwenye kompyuta yako, [sakinisha Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) na ukague mahitaji ya somo lako. Somo la 17 linahitaji Python 3.11+ na vitegemezi vyake; mbadala wa .NET unahitaji .NET 8 SDK au matoleo ya baadaye.

Kisha ili kutumia repo, unahitaji kuifanyia clone:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Ukishapakua kila kitu, unaweza kuanza!

## Hatua za Hiari

### Kusakinisha Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ni kisakinishi chepesi cha kusakinisha [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, na vifurushi vingine vichache.
Conda yenyewe ni kidhibiti vifurushi kinachorahisisha kusanidi na kubadilisha kati ya mazingira tofauti ya Python [**ya mtandaoni**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) na vifurushi. Pia husaidia kusakinisha vifurushi ambavyo havipatikani kupitia `pip`.

Unaweza kufuata [mwongozo wa usakinishaji wa Miniconda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ili kukisanidi.

Baada ya kusakinisha Miniconda, unahitaji kuifanyia clone [repo](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ikiwa bado hujafanya hivyo)

Kisha, unahitaji kuunda mazingira ya mtandaoni. Ili kufanya hivi kwa Conda, unda faili mpya ya mazingira (_environment.yml_). Ikiwa unafuata maelekezo kwa kutumia Codespaces, unda faili hii ndani ya saraka ya `.devcontainer` , hivyo `.devcontainer/environment.yml`.

Jaza faili ya mazingira yako kwa kipande cha msimbo kilicho hapa chini:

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

Ukipata hitilafu unapotumia conda, unaweza kusakinisha mwenyewe Microsoft AI Libraries kwa kutumia amri ifuatayo kwenye terminal.

```
conda install -c microsoft azure-ai-ml
```

Faili ya mazingira hutaja vitegemezi tunavyohitaji. `<environment-name>` hurejelea jina unalotaka kutumia kwa mazingira yako ya Conda, na `<python-version>` ni toleo la Python unalotaka kutumia. Kwa Somo la 17, chagua `3.11` au matoleo ya baadaye, kisha sakinisha mahitaji mahususi ya somo badala ya kutegemea mazingira haya ya jumla pekee.

Baada ya hapo, unaweza kuunda mazingira yako ya Conda kwa kutekeleza amri zilizo hapa chini kwenye/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Rejelea [mwongozo wa mazingira ya Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ukikumbana na matatizo yoyote.

### Kutumia Visual Studio Code pamoja na kiendelezi cha Python

Tunapendekeza utumie kihariri cha [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) pamoja na kiendelezi cha usaidizi wa [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) kilichosakinishwa kwa kozi hii. Hata hivyo, hili ni pendekezo tu wala si hitaji la lazima

> **Kumbuka**: Kwa kufungua repo ya kozi katika VS Code, unaweza kusanidi mradi ndani ya kontena. Hii inawezekana kwa sababu ya saraka ya [kipekee `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) iliyo ndani ya repo ya kozi. Tutaeleza zaidi baadaye.

> **Kumbuka**: Ukifanya clone ya saraka na kuifungua katika VS Code, itakupendekezea kiotomatiki usakinishe kiendelezi cha usaidizi wa Python.

> **Kumbuka**: Ikiwa VS Code itakupendekezea kufungua repo upya ndani ya kontena, kataa ombi hilo ili utumie toleo la Python lililosakinishwa kwenye kompyuta yako.

### Kutumia Jupyter kwenye Kivinjari

Unaweza pia kufanya kazi kwenye mradi kwa kutumia mazingira ya [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) moja kwa moja kwenye kivinjari chako. Jupyter ya kawaida na [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) hutoa mazingira mazuri ya uendelezaji yenye vipengele kama vile ukamilishaji otomatiki na uangazishaji wa msimbo.

Ili kuanzisha Jupyter kwenye kompyuta yako, fungua/mstari wa amri wa terminal, nenda kwenye saraka ya kozi na utekeleze:

```bash
jupyter notebook
```

au

```bash
jupyterhub
```

Hii itaanzisha Jupyter na URL ya kuifikia itaonyeshwa kwenye dirisha la mstari wa amri.

Ukifungua URL hiyo, unapaswa kuona muhtasari wa kozi na kuweza kwenda kwenye faili yoyote ya `*.ipynb` . Kwa mfano, `08-building-search-applications/python/oai-solution.ipynb`.

### Kuendesha ndani ya kontena

Njia mbadala ya kusanidi kila kitu kwenye kompyuta yako au Codespace ni kutumia [kontena](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Folda maalum ya `.devcontainer` ndani ya repo ya kozi huwezesha VS Code kusanidi mradi ndani ya kontena. Nje ya Codespaces, utahitaji kusakinisha Docker, na kusema kweli, hili linahitaji juhudi kiasi, kwa hiyo tunapendekeza njia hii kwa wale tu wenye uzoefu wa kufanya kazi na kontena.

Mojawapo ya njia bora za kulinda funguo zako za API unapotumia GitHub Codespaces ni kutumia Codespace Secrets. Tafadhali fuata mwongozo wa [usimamizi wa siri za Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) ili ujifunze zaidi kuhusu hili.


## Masomo na Mahitaji ya Kiufundi

Kozi hii ina masomo ya “Jifunze” yanayoeleza dhana za AI zalishi na masomo ya “Jenga” yenye mifano ya msimbo ya vitendo katika **Python** na **TypeScript** panapowezekana.

Katika masomo ya usimbaji, tunatumia Azure OpenAI katika Microsoft Foundry. Utahitaji usajili wa Azure na ufunguo wa API. Ufikiaji uko wazi—hakuna ombi linalohitajika—kwa hiyo unaweza [kuunda rasilimali ya Microsoft Foundry na kupeleka modeli](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) ili kupata endpoint na ufunguo wako.

Kila somo la usimbaji pia lina faili ya `README.md` ambapo unaweza kuona msimbo na matokeo bila kuendesha chochote.

## Kutumia Azure OpenAI Service kwa mara ya kwanza

Ikiwa hii ndiyo mara yako ya kwanza kutumia huduma ya Azure OpenAI, tafadhali fuata mwongozo huu wa jinsi ya [kuunda na kupeleka rasilimali ya Azure OpenAI Service.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Kutumia OpenAI API kwa mara ya kwanza

Ikiwa hii ndiyo mara yako ya kwanza kutumia OpenAI API, tafadhali fuata mwongozo wa jinsi ya [kuunda na kutumia Kiolesura.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Kutana na Wanafunzi Wengine

Tumeunda chaneli katika seva yetu rasmi ya [Discord ya Jumuiya ya AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) kwa ajili ya kukutana na wanafunzi wengine. Hii ni njia nzuri ya kujuana na wajasiriamali, wajenzi, wanafunzi na yeyote anayetaka kukuza ujuzi wake katika AI zalishi.

[![Jiunge na chaneli ya Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Timu ya mradi pia itakuwepo kwenye seva hii ya Discord kuwasaidia wanafunzi.

## Changia

Kozi hii ni mradi wa programu huria. Ukiona maeneo yanayoweza kuboreshwa au matatizo, tafadhali fungua [Ombi la Mabadiliko](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) au ripoti [tatizo la GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Timu ya mradi itafuatilia michango yote. Kuchangia kwenye programu huria ni njia nzuri sana ya kujenga taaluma yako katika AI zalishi.

Michango mingi inahitaji ukubali Mkataba wa Leseni ya Mchangiaji (CLA) unaoeleza kwamba una haki ya kutupatia, na kwa hakika unatupatia, haki za kutumia mchango wako. Kwa maelezo zaidi, tembelea [tovuti ya CLA, Mkataba wa Leseni ya Mchangiaji](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Muhimu: unapotafsiri maandishi katika repo hii, tafadhali hakikisha hutumii tafsiri ya mashine. Tutathibitisha tafsiri kupitia jumuiya, kwa hiyo tafadhali jitolee kutafsiri katika lugha ambazo una ujuzi nazo tu.

Unapowasilisha ombi la mabadiliko, CLA-bot itaamua kiotomatiki kama unahitaji kutoa CLA na itaweka alama zinazofaa kwenye PR (kwa mfano, lebo au maoni). Fuata tu maagizo yatakayotolewa na roboti. Utahitaji kufanya hivi mara moja tu kwa repo zote zinazotumia CLA yetu.

Mradi huu umepitisha [Kanuni za Maadili za Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Kwa maelezo zaidi, soma Maswali Yanayoulizwa Mara kwa Mara kuhusu Kanuni za Maadili au wasiliana na [Tuma barua pepe kwa opencode](mailto:opencode@microsoft.com) ukiwa na maswali au maoni yoyote ya ziada.

## Tuanze

Sasa kwa kuwa umekamilisha hatua zinazohitajika kwa kozi hii, tuanze kwa kupata [utangulizi wa AI zalishi na LLMs](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->