# Kuanza na kozi hii

Tunafurahi sana kwamba unaanza kozi hii na kuona utakachohamasishwa kujenga kwa kutumia AI zalishi!

Ili kuhakikisha unafanikiwa, ukurasa huu unaeleza hatua za usanidi, mahitaji ya kiufundi na mahali pa kupata usaidizi ikihitajika.

## Hatua za Usanidi

Ili kuanza kozi hii, utahitaji kukamilisha hatua zifuatazo.

Kwanza chagua mahali ambapo **modeli yako** itaendeshwa. Kuendesha Python kwenye kompyuta yako ya mkononi hakumaanishi moja kwa moja kwamba somo halihitaji intaneti: mifano ya wingu bado hutuma maombi kwa
mtoa huduma aliyesanidiwa. Angalia
mwongozo wa mtoa huduma na mzunguko wa maisha [kabla ya kuchagua modeli au kulipia uwekaji.](./03-providers.md?WT.mc_id=academic-105485-koreyst)
kabla ya kuchagua modeli au kulipia uwekaji.

| Lengo lako | Mahali pa kuanzia |
| --- | --- |
| Tumia modeli za wingu za Microsoft Foundry | Fuata [usanidi wa mtoa huduma wa wingu](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Kila modeli inahitaji uwekaji, mbinu ya uthibitishaji inayoruhusiwa na ukaguzi wa mzunguko wa maisha. |
| Tumia rasilimali ya Foundry iliyozimwa funguo za API | Tumia [mfano usiohitaji ufunguo wa Python wa Somo la 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) au usanidi wake wenyewe wa Somo la 17. Mifano mingine inayotumia funguo inahitaji kurekebishwa; kuingia kwa CLI pekee hakubadilishi uthibitishaji wake. |
| Kagua modeli iliyopakuliwa kwenye kifaa chako | Fuata [uchunguzi wa maandishi wa Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). Huu ni ukaguzi wa hiari wa awali, si mbadala ulioidhinishwa kwa miezi sita wa maabara za wingu. Uendeshe moja kwa moja kwenye kifaa, nje ya Codespaces. |

### 1. Fanya Fork ya Repo Hii

[Fanya fork ya repo hii yote](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) kwenye akaunti yako ya GitHub ili uweze kubadilisha msimbo wowote na kukamilisha changamoto. Unaweza pia [kuweka nyota (🌟) kwenye repo hii](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) ili iwe rahisi kuipata pamoja na repo zinazohusiana.

### 2. Unda codespace

Ili kuepuka matatizo yoyote ya vitegemezi unapoendesha msimbo, tunapendekeza uendeshe kozi hii katika [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Katika fork yako: **Msimbo -> Codespaces -> Mpya kwenye main**

![Kidirisha kinachoonyesha vitufe vya kuunda codespace](../../../translated_images/sw/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Ongeza siri kwa mifano ya OpenAI

1. ⚙️ Aikoni ya gia -> Paleti ya Amri-> Codespaces : Dhibiti siri za mtumiaji -> Ongeza siri mpya.
2. Jina OPENAI_API_KEY, bandika ufunguo wako, kisha Hifadhi.

Kwa [Somo la 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ruka hatua hii ya ufunguo wa API. Mifano yake ya Python na .NET hutumia kuingia kwa Microsoft Entra ID pamoja na mradi wa Foundry. Fuata usanidi wa vitegemezi na mazingira wa somo hilo, ikijumuisha Python 3.12+ (3.14.11 inapendekezwa) au .NET 8 SDK au toleo jipya zaidi.

### 3. Nini kinafuata?

| Ninataka…          | Nenda kwa…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Anza Somo la 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Fanya kazi bila intaneti        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Sanidi mtoa huduma wa LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Kutana na wanafunzi wengine | [Jiunge na Discord yetu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Utatuzi wa matatizo


| Dalili                                   | Suluhisho                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Uundaji wa kontena umekwama > dakika 10            | **Codespaces ➜ “Unda upya kontena”**                            |
| `python: command not found`               | Terminal haikuunganishwa; bofya **+** ➜ *bash*                    |
| `401 Unauthorized` kutoka OpenAI            | Si sahihi / muda wake umeisha `OPENAI_API_KEY`                                |
| VS Code inaonyesha “Dev container inawekwa…”   | Onyesha upya kichupo cha kivinjari—wakati mwingine Codespaces hupoteza muunganisho   |
| Kernel ya Notebook haipo                   | Menyu ya Notebook ➜ **Kernel ▸ Chagua Kernel ▸ Python 3**           |

   Mifumo inayotumia Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Hariri `.env` Faili**: Fungua `.env` faili katika kihariri maandishi (kwa mfano, VS Code, Notepad++, au kihariri kingine chochote). Ongeza mistari ifuatayo kwenye faili, ukibadilisha viwakilishi kwa endpoint na ufunguo wako halisi wa Microsoft Foundry Models (tazama [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) jinsi ya kuvipata):

   > **Kumbuka:** Tumia [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) kwa modeli zinazopangishwa. [Somo la 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) hutumia Microsoft Entra ID badala ya funguo za API za modeli; fuata usanidi wa somo hilo.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Hifadhi Faili**: Hifadhi mabadiliko na ufunge kihariri maandishi.

5. **Sakinisha `python-dotenv`**: Ikiwa bado hujasakinisha, utahitaji kusakinisha `python-dotenv` kifurushi cha kupakia vigeu vya mazingira kutoka kwenye `.env` faili hadi kwenye programu yako ya Python. Unaweza kukisakinisha kwa kutumia `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Pakia Vigeu vya Mazingira katika Hati Yako ya Python**: Katika hati yako ya Python, tumia `python-dotenv` kifurushi kupakia vigeu vya mazingira kutoka kwenye `.env` faili:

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

Ni hayo tu! Umefanikiwa kuunda `.env` faili, kuongeza kitambulisho chako cha Microsoft Foundry Models na kuvipakia kwenye programu yako ya Python.

## Jinsi ya Kuendesha Kwenye Kompyuta Yako

Ili kuendesha mifano ya Python ndani ya kompyuta yako, [sakinisha Python 3.14.11](https://www.python.org/downloads/release/python-31411/) na ufuate [mwongozo wa usanidi wa ndani](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 ndiyo kiwango cha chini kinachohitajika kwa kozi. Somo la 17 lina vitegemezi vyake; mbadala wake wa .NET unahitaji .NET 8 SDK au toleo jipya zaidi.

Kisha, ili kutumia repo, unahitaji kuiklonisha:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Baada ya kupata kila kitu, unaweza kuanza!

## Hatua za Hiari

### Kusakinisha Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ni kisakinishi chepesi cha kusakinisha [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python na vifurushi vichache.
Conda yenyewe ni kidhibiti vifurushi kinachorahisisha kusanidi na kubadilisha kati ya [**mazingira pepe**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) tofauti za Python na vifurushi. Pia husaidia kusakinisha vifurushi ambavyo havipatikani kupitia `pip`.

Unaweza kufuata [mwongozo wa usakinishaji wa MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ili kukisanidi.

Baada ya kusakinisha Miniconda, unahitaji kuiklonisha [repo](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ikiwa bado hujafanya hivyo)

Tumia iliyotolewa `.devcontainer/environment.yml` faili. Huchagua toleo jipya zaidi la Python
3.14 linalopatikana katika `defaults` chaneli ya Conda:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Matoleo ya Conda yanaweza kuchelewa kuliko Python.org. Ili kutumia toleo halisi la Python 3.14.11,
fuata chaguo la Python asilia katika [mwongozo wa usanidi wa ndani](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Kwa somo lenye faili yake ya mahitaji, tengeneza mazingira tofauti na
usakinishe mahitaji hayo badala ya kuchanganya rundo la SDK.

Baada ya kufanya hivyo, unaweza kuunda mazingira yako ya Conda kwa kutekeleza amri zilizo hapa chini kwenye/terminal ya

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Rejelea [mwongozo wa mazingira ya Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ukikumbana na matatizo yoyote.

### Kutumia Visual Studio Code pamoja na kiendelezi cha usaidizi wa Python

Tunapendekeza utumie [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) kihariri pamoja na [kiendelezi cha usaidizi wa Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) kilichosakinishwa kwa ajili ya kozi hii. Hata hivyo, hili ni pendekezo tu wala si sharti la lazima

> **Kumbuka**: Kwa kufungua repo ya kozi katika VS Code, unaweza kusanidi mradi ndani ya kontena. Hii inawezekana kutokana na [maalum `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) saraka iliyopo ndani ya repo ya kozi. Tutaeleza zaidi baadaye.

> **Kumbuka**: Ukiklonisha na kufungua saraka katika VS Code, itakupendekezea kiotomatiki kusakinisha kiendelezi cha usaidizi wa Python.

> **Kumbuka**: VS Code ikikupendekezea kufungua tena repo ndani ya kontena, kataa ombi hilo ili utumie toleo la Python lililosakinishwa ndani ya kompyuta yako.

### Kutumia Jupyter kwenye Kivinjari

Unaweza pia kufanya kazi kwenye mradi kwa kutumia [mazingira ya Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) moja kwa moja kwenye kivinjari chako. Jupyter ya kawaida na [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) hutoa mazingira mazuri ya ukuzaji yenye vipengele kama vile ukamilishaji otomatiki, uangaziaji wa msimbo na kadhalika.

Ili kuanzisha Jupyter ndani ya kompyuta yako, nenda kwenye/mstari wa amri wa terminal, elekea kwenye saraka ya kozi na utekeleze:

```bash
jupyter notebook
```

au

```bash
jupyterhub
```

Hii itaanzisha mfano wa Jupyter na URL ya kuufikia itaonyeshwa kwenye dirisha la mstari wa amri.

Ukifungua URL, unapaswa kuona muhtasari wa kozi na uweze kwenda kwenye `*.ipynb` faili yoyote. Kwa mfano, `08-building-search-applications/python/oai-solution.ipynb`.

### Kuendesha ndani ya kontena

Mbadala wa kusanidi kila kitu kwenye kompyuta yako au Codespace ni kutumia [kontena](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Folda maalum ya `.devcontainer` ndani ya repo ya kozi huwezesha VS Code kusanidi mradi ndani ya kontena. Nje ya Codespaces, hili litahitaji usakinishaji wa Docker, na kusema kweli linahitaji juhudi kiasi, kwa hiyo tunapendekeza chaguo hili kwa wale tu walio na uzoefu wa kutumia makontena.

Mojawapo ya njia bora za kulinda funguo zako za API unapotumia GitHub Codespaces ni kutumia Codespace Secrets. Tafadhali fuata [mwongozo wa usimamizi wa siri za Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) ili upate maelezo zaidi.


## Masomo na Mahitaji ya Kiufundi

Kozi hii ina masomo ya “Jifunze” yanayoeleza dhana za AI zalishi na masomo ya “Jenga” yenye mifano ya vitendo ya msimbo katika **Python** na **TypeScript** pale inapowezekana.

Masomo mengi ya usimbaji hutumia Azure OpenAI katika Microsoft Foundry. Unahitaji
usajili wa Azure, uwekaji wa modeli unaostahiki na mbinu ya uthibitishaji inayoungwa mkono
na mfano huo. Ufikiaji wa modeli, eneo, kiwango cha matumizi na mzunguko wa maisha hutofautiana. Fuata
[mwongozo wa usanidi wa mtoa huduma](./03-providers.md?WT.mc_id=academic-105485-koreyst) badala ya
kudhani kwamba kila rasilimali huruhusu funguo za API au kila modeli ya katalogi inaweza kuwekwa.

Kila somo la usimbaji pia lina `README.md` faili ambamo unaweza kuona msimbo na matokeo bila kuendesha chochote.

## Kutumia Azure OpenAI Service kwa mara ya kwanza

Ikiwa hii ndiyo mara yako ya kwanza kutumia Azure OpenAI service, tafadhali fuata mwongozo huu wa jinsi ya [kuunda na kuweka rasilimali ya Azure OpenAI Service.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Kutumia OpenAI API kwa mara ya kwanza

Ikiwa hii ndiyo mara yako ya kwanza kutumia OpenAI API, tafadhali fuata mwongozo wa jinsi ya [kuunda na kutumia Interface.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Kutana na Wanafunzi Wengine

Tumeunda chaneli katika [seva rasmi ya Discord ya Jumuiya ya AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) kwa ajili ya kukutana na wanafunzi wengine. Hii ni njia nzuri ya kuungana na wajasiriamali, wajenzi, wanafunzi na yeyote anayetaka kuimarisha ujuzi wake katika AI zalishi.

[![Jiunge na chaneli ya Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Timu ya mradi pia itakuwepo kwenye seva hii ya Discord ili kuwasaidia wanafunzi.

## Changia

Kozi hii ni mpango wa programu huria. Ukiona maeneo yanayohitaji kuboreshwa au matatizo, tafadhali fungua [Ombi la Kuvuta Mabadiliko](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) au ripoti [tatizo la GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Timu ya mradi itafuatilia michango yote. Kuchangia katika programu huria ni njia nzuri sana ya kujenga taaluma yako katika AI zalishi.

Michango mingi inakuhitaji ukubali Mkataba wa Leseni ya Mchangiaji (CLA) unaotangaza kwamba una haki ya kutupa, na kwa hakika unatupa, haki za kutumia mchango wako. Kwa maelezo, tembelea [tovuti ya CLA, Mkataba wa Leseni ya Mchangiaji](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Muhimu: unapotafsiri maandishi katika repo hii, tafadhali hakikisha hutumii tafsiri ya mashine. Tutathibitisha tafsiri kupitia jumuiya, kwa hiyo tafadhali jitolee kutafsiri katika lugha ambazo unaimudu vizuri tu.

Unapotuma ombi la kuvuta mabadiliko, CLA-bot itabaini kiotomatiki ikiwa unahitaji kutoa CLA na itaweka alama zinazofaa kwenye PR (kwa mfano, lebo au maoni). Fuata tu maagizo yanayotolewa na roboti. Utahitaji kufanya hivi mara moja tu kwa repo zote zinazotumia CLA yetu.

Mradi huu umepitisha [Kanuni za Maadili za Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Kwa maelezo zaidi, soma Maswali Yanayoulizwa Mara kwa Mara kuhusu Kanuni za Maadili au wasiliana na [Tuma barua pepe kwa opencode](mailto:opencode@microsoft.com) ukiwa na maswali au maoni mengine yoyote.

## Tuanze

Sasa kwa kuwa umekamilisha hatua zinazohitajika ili kukamilisha kozi hii, tuanze kwa kupata [utangulizi kuhusu AI zalishi na LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->