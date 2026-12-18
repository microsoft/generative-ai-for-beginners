# Kuanza na kozi hii

Tunafurahi sana kwamba unaanza kozi hii na kuona utakachohamasishwa kujenga kwa kutumia AI zalishi!

Ili kuhakikisha unafanikiwa, ukurasa huu unaeleza hatua za usanidi, mahitaji ya kiufundi na mahali pa kupata usaidizi ukihitaji.

## Hatua za Usanidi

Ili kuanza kozi hii, utahitaji kukamilisha hatua zifuatazo.

### 1. Fork hazina hii

[Fanya fork ya hazina hii yote](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) kwenye akaunti yako ya GitHub ili uweze kubadilisha msimbo wowote na kukamilisha changamoto. Unaweza pia [kuweka nyota kwenye (🌟) hazina hii](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) ili uipate na upate hazina zinazohusiana kwa urahisi zaidi.

### 2. Unda codespace

Ili kuepuka matatizo yoyote ya vitegemezi unapoendesha msimbo, tunapendekeza uendeshe kozi hii katika [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Katika fork yako: **Msimbo -> Codespaces -> Mpya kwenye main**

![Kidirisha kinachoonyesha vitufe vya kuunda codespace](../../../translated_images/sw/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Ongeza siri kwa mifano ya OpenAI

1. ⚙️ Aikoni ya gia -> Paleti ya Amri-> Codespaces : Dhibiti siri ya mtumiaji -> Ongeza siri mpya.
2. Jina OPENAI_API_KEY, bandika ufunguo wako, kisha uhifadhi.

Kwa [Somo la 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ruka hatua hii ya ufunguo wa API. Sampuli zake za Python na .NET hutumia kuingia kwa Microsoft Entra ID pamoja na mradi wa Foundry. Fuata usanidi wa vitegemezi na mazingira wa somo husika, ikijumuisha Python 3.12+ (3.14.11 inapendekezwa) au .NET 8 SDK au matoleo mapya zaidi.

### 3. Nini kinafuata?

| Nataka…          | Nenda kwenye…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Anza Somo la 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Fanya kazi bila intaneti        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Sanidi Mtoa huduma wa LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Kutana na wanafunzi wengine | [Jiunge na Discord yetu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Utatuzi wa matatizo


| Dalili                                   | Suluhisho                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Ujenzi wa kontena umekwama > dakika 10            | **Codespaces ➜ “Jenga upya kontena”**                            |
| `python: command not found`               | Terminal haikuunganishwa; bofya **+** ➜ *bash*                    |
| `401 Unauthorized` kutoka OpenAI            | Si sahihi / imeisha muda wake `OPENAI_API_KEY`                                |
| VS Code inaonyesha “Dev container mounting…”   | Onyesha upya kichupo cha kivinjari—wakati mwingine Codespaces hupoteza muunganisho   |
| Kernel ya daftari haipo                   | Menyu ya daftari ➜ **Kernel ▸ Chagua Kernel ▸ Python 3**           |

   Mifumo inayotumia Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Hariri `.env` Faili**: Fungua `.env` faili katika kihariri cha maandishi (kwa mfano, VS Code, Notepad++ au kihariri kingine chochote). Ongeza mistari ifuatayo kwenye faili, ukibadilisha vishikilia nafasi kwa endpoint na ufunguo wako halisi wa Microsoft Foundry Models (tazama [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) kwa maelekezo ya jinsi ya kuzipata):

   > **Kumbuka:** Tumia [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) kwa modeli zinazopangishwa. [Somo la 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) hutumia Microsoft Entra ID badala ya funguo za API za modeli; fuata usanidi wa somo hilo.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Hifadhi faili**: Hifadhi mabadiliko na ufunge kihariri cha maandishi.

5. **Sakinisha `python-dotenv`**: Ikiwa bado hujasakinisha, utahitaji kusakinisha `python-dotenv` kifurushi cha kupakia vigezo vya mazingira kutoka kwenye `.env` faili hadi kwenye programu yako ya Python. Unaweza kukisakinisha kwa kutumia `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Pakia vigezo vya mazingira kwenye hati yako ya Python**: Katika hati yako ya Python, tumia `python-dotenv` kifurushi kupakia vigezo vya mazingira kutoka kwenye `.env` faili:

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

Ni hayo tu! Umefanikiwa kuunda `.env` faili, kuongeza kitambulisho chako cha Microsoft Foundry Models na kukipakia kwenye programu yako ya Python.

## Jinsi ya kuendesha kwenye kompyuta yako

Ili kuendesha mifano ya Python kwenye kompyuta yako, [sakinisha Python 3.14.11](https://www.python.org/downloads/release/python-31411/) na ufuate [mwongozo wa usanidi wa ndani](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 ndiyo toleo la chini linalohitajika kwa kozi. Somo la 17 lina vitegemezi vyake; mbadala wake wa .NET unahitaji .NET 8 SDK au toleo jipya zaidi.

Kisha, ili kutumia hazina, unahitaji kuiklonisha:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Baada ya kupakua kila kitu, unaweza kuanza!

## Hatua za Hiari

### Kusakinisha Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ni kisakinishi chepesi cha kusakinisha [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, pamoja na vifurushi vichache.
Conda yenyewe ni kidhibiti vifurushi kinachorahisisha kusanidi na kubadilisha kati ya mazingira tofauti ya Python [**ya mtandaoni**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) na vifurushi. Pia husaidia kusakinisha vifurushi ambavyo havipatikani kupitia `pip`.

Unaweza kufuata [mwongozo wa usakinishaji wa MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ili kukisanidi.

Baada ya kusakinisha Miniconda, unahitaji kuiklonisha [hazina](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ikiwa bado hujafanya hivyo)

Tumia faili `.devcontainer/environment.yml` iliyotolewa. Huchagua toleo dogo la hivi karibuni la Python
3.14 linalopatikana kwenye `defaults` chaneli:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Matoleo ya Conda yanaweza kuchelewa ikilinganishwa na Python.org. Ili kutumia toleo halisi la Python 3.14.11,
fuata chaguo la Python asilia katika [mwongozo wa usanidi wa ndani](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Kwa somo lenye faili yake ya mahitaji, unda mazingira tofauti na
usakinishe mahitaji hayo badala ya kuchanganya mifumo ya SDK.

Baada ya kufanya hivyo, unaweza kuunda mazingira yako ya Conda kwa kutekeleza amri zilizo hapa chini kwenye/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Rejelea [mwongozo wa mazingira ya Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ikiwa utakumbana na matatizo yoyote.

### Kutumia Visual Studio Code pamoja na kiendelezi cha usaidizi wa Python

Tunapendekeza utumie [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) kihariri chenye [kiendelezi cha usaidizi wa Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) kilichosakinishwa kwa ajili ya kozi hii. Hata hivyo, hili ni pendekezo tu, si sharti kamili

> **Kumbuka**: Kwa kufungua hazina ya kozi katika VS Code, unaweza kusanidi mradi ndani ya kontena. Hii inawezekana kwa sababu ya [maalum `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) saraka inayopatikana ndani ya hazina ya kozi. Tutaeleza zaidi baadaye.

> **Kumbuka**: Baada ya kuiklonisha na kufungua saraka katika VS Code, itakupendekezea kiotomatiki usakinishe kiendelezi cha usaidizi wa Python.

> **Kumbuka**: VS Code ikikupendekezea kufungua upya hazina ndani ya kontena, kataa ombi hilo ili kutumia toleo la Python lililosakinishwa ndani ya kompyuta yako.

### Kutumia Jupyter kwenye Kivinjari

Unaweza pia kufanya kazi kwenye mradi kwa kutumia [mazingira ya Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) moja kwa moja kwenye kivinjari chako. Jupyter ya kawaida na [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) hutoa mazingira mazuri ya uendelezaji yenye vipengele kama vile kukamilisha msimbo kiotomatiki, kuangazia msimbo na kadhalika.

Ili kuanzisha Jupyter kwenye kompyuta yako, fungua/mstari wa amri wa terminal, nenda kwenye saraka ya kozi, kisha tekeleza:

```bash
jupyter notebook
```

au

```bash
jupyterhub
```

Hii itaanzisha tukio la Jupyter, na URL ya kulifikia itaonyeshwa kwenye dirisha la mstari wa amri.

Ukifungua URL hiyo, unapaswa kuona muhtasari wa kozi na uweze kwenda kwenye faili yoyote ya `*.ipynb` kozi. Kwa mfano, `08-building-search-applications/python/oai-solution.ipynb`.

### Kuendesha ndani ya kontena

Badala ya kusanidi kila kitu kwenye kompyuta yako au Codespace, unaweza kutumia [kontena](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Folda maalum ya `.devcontainer` ndani ya hazina ya kozi huwezesha VS Code kusanidi mradi ndani ya kontena. Nje ya Codespaces, utahitaji kusakinisha Docker; kusema kweli, hili linahitaji kazi kiasi, kwa hiyo tunapendekeza njia hii kwa wale tu walio na uzoefu wa kutumia kontena.

Mojawapo ya njia bora za kuweka funguo zako za API salama unapotumia GitHub Codespaces ni kutumia Siri za Codespace. Tafadhali fuata [mwongozo wa usimamizi wa siri za Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) ili kujifunza zaidi kuhusu hili.


## Masomo na Mahitaji ya Kiufundi

Kozi hii ina masomo ya “Jifunze” yanayoeleza dhana za AI zalishi na masomo ya “Jenga” yenye mifano ya vitendo ya msimbo katika **Python** na **TypeScript** inapowezekana.

Katika masomo ya kuandika msimbo, tunatumia Azure OpenAI katika Microsoft Foundry. Utahitaji usajili wa Azure na ufunguo wa API. Ufikiaji uko wazi—hakuna maombi yanayohitajika—kwa hiyo unaweza [kuunda rasilimali ya Microsoft Foundry na kusambaza modeli](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) ili kupata endpoint na ufunguo wako.

Kila somo la kuandika msimbo pia lina `README.md` faili ambapo unaweza kuona msimbo na matokeo bila kuendesha chochote.

## Kutumia Azure OpenAI Service kwa mara ya kwanza

Ikiwa hii ndiyo mara yako ya kwanza kutumia huduma ya Azure OpenAI, tafadhali fuata mwongozo huu wa jinsi ya [kuunda na kusambaza rasilimali ya Azure OpenAI Service.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Kutumia OpenAI API kwa mara ya kwanza

Ikiwa hii ndiyo mara yako ya kwanza kutumia OpenAI API, tafadhali fuata mwongozo wa jinsi ya [kuunda na kutumia Kiolesura.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Kutana na Wanafunzi Wengine

Tumeunda chaneli katika seva yetu rasmi ya [Discord ya Jumuiya ya AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) kwa ajili ya kukutana na wanafunzi wengine. Hii ni njia nzuri ya kujuana na wajasiriamali, wajenzi, wanafunzi na yeyote anayetaka kuboresha ujuzi wake katika AI zalishi.

[![Jiunge na chaneli ya Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Timu ya mradi pia itakuwepo kwenye seva hii ya Discord kusaidia wanafunzi.

## Changia

Kozi hii ni mradi huria. Ukiona maeneo yanayoweza kuboreshwa au matatizo, tafadhali fungua [Ombi la Kuvuta Mabadiliko](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) au ripoti [tatizo kwenye GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Timu ya mradi itafuatilia michango yote. Kuchangia miradi huria ni njia nzuri ya kujenga taaluma yako katika AI zalishi.

Michango mingi inakuhitaji ukubali (Mkataba wa Leseni ya Mchangiaji (CLA)) unaotangaza kwamba una haki ya kutupatia, na unaturuhusu, haki za kutumia mchango wako. Kwa maelezo, tembelea [tovuti ya CLA, Mkataba wa Leseni ya Mchangiaji](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Muhimu: unapotafsiri maandishi katika hazina hii, tafadhali hakikisha hutumii tafsiri ya mashine. Tutathibitisha tafsiri kupitia jumuiya, kwa hiyo jitolee tu kutafsiri katika lugha unazozimudu.

Unapowasilisha ombi la kuvuta mabadiliko, roboti ya CLA itabaini kiotomatiki ikiwa unahitaji kutoa CLA na kuweka lebo zinazofaa kwenye PR (kwa mfano, lebo au maoni). Fuata tu maagizo yaliyotolewa na roboti. Utahitaji kufanya hivi mara moja tu katika hazina zote zinazotumia CLA yetu.

Mradi huu umepitisha [Kanuni za Maadili za Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Kwa maelezo zaidi, soma Maswali Yanayoulizwa Mara kwa Mara kuhusu Kanuni za Maadili au wasiliana na [tuma barua pepe kwa opencode](mailto:opencode@microsoft.com) ukiwa na maswali au maoni yoyote ya ziada.

## Tuanze

Sasa kwa kuwa umekamilisha hatua zinazohitajika kwa kozi hii, tuanze kwa kupata [utangulizi wa AI zalishi na LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->