# ဤသင်တန်းကို စတင်လေ့လာခြင်း

ဤသင်တန်းကို စတင်လေ့လာပြီး Generative AI ဖြင့် ဖန်တီးရန် သင်စိတ်ကူးရလာသည့်အရာများကို မြင်တွေ့ရမည်ကို ကျွန်ုပ်တို့ အလွန်စိတ်လှုပ်ရှားမိပါသည်!

အောင်မြင်စွာ လေ့လာနိုင်ရန် ဤစာမျက်နှာတွင် စတင်ပြင်ဆင်ရမည့် အဆင့်များ၊ နည်းပညာဆိုင်ရာ လိုအပ်ချက်များနှင့် လိုအပ်ပါက အကူအညီရယူနိုင်မည့် နေရာများကို ဖော်ပြထားပါသည်။

## စတင်ပြင်ဆင်ရန် အဆင့်များ

ဤသင်တန်းကို စတင်လေ့လာရန် အောက်ပါအဆင့်များကို ပြီးမြောက်ရန် လိုအပ်ပါသည်။

### ၁။ ဤ Repo ကို Fork လုပ်ပါ

[ဤ repo တစ်ခုလုံးကို Fork လုပ်ပါ](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) ကုဒ်များကို ပြင်ဆင်ပြီး စိန်ခေါ်မှုများကို ပြီးမြောက်နိုင်ရန် သင့်ကိုယ်ပိုင် GitHub အကောင့်သို့။ ထို့အပြင် [ကြယ်အမှတ်ပေးနိုင်သည် (🌟) ဤ repo ကို](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) ၎င်းနှင့် ဆက်စပ်သော repo များကို ပိုမိုလွယ်ကူစွာ ရှာနိုင်ရန်။

### ၂။ Codespace တစ်ခု ဖန်တီးပါ

ကုဒ်ကို လည်ပတ်သည့်အခါ dependency ဆိုင်ရာ ပြဿနာများကို ရှောင်ရှားနိုင်ရန် ဤသင်တန်းကို [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

သင့် fork ထဲတွင်- **Code -> Codespaces -> New on main**

![Codespace ဖန်တီးရန် ခလုတ်များကို ပြသထားသော dialog](../../../translated_images/my/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### ၂.၁ OpenAI ဥပမာများအတွက် secret တစ်ခု ထည့်ပါ

1. ⚙️ ဂီယာပုံ အိုင်ကွန် -> Command Palette-> Codespaces : Manage user secret -> secret အသစ်တစ်ခု ထည့်ပါ။
2. အမည် OPENAI_API_KEY, သင့် key ကို ကူးထည့်ပြီး Save ကိုနှိပ်ပါ။

အတွက် [သင်ခန်းစာ ၁၇](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)ဤ API key အဆင့်ကို ကျော်ပါ။ ၎င်းရှိ Python နှင့် .NET နမူနာများသည် Foundry project တစ်ခုဖြင့် Microsoft Entra ID မှတစ်ဆင့် အကောင့်ဝင်အသုံးပြုသည်။ Python 3.11+ သို့မဟုတ် .NET 8 SDK နှင့်အထက် အပါအဝင် သင်ခန်းစာ၏ ကိုယ်ပိုင် dependency နှင့် environment ပြင်ဆင်မှုများကို လိုက်နာပါ။

### ၃။ နောက်ဘာလုပ်မလဲ။

| ကျွန်ုပ် လုပ်ချင်သည်မှာ…          | သွားရန်…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| သင်ခန်းစာ ၁ ကို စတင်ပါ      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| အော့ဖ်လိုင်း လုပ်ဆောင်ပါ        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM Provider တစ်ခုကို ပြင်ဆင်သတ်မှတ်ပါ | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| အခြားသင်တန်းသားများနှင့် တွေ့ဆုံပါ | [ကျွန်ုပ်တို့၏ Discord သို့ ဝင်ပါ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ပြဿနာဖြေရှင်းခြင်း


| လက္ခဏာ                                   | ဖြေရှင်းနည်း                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Container တည်ဆောက်မှုတွင် ရပ်နေသည် > ၁၀ မိနစ်            | **Codespaces ➜ “Rebuild Container””**                            |
| `python: command not found`               | Terminal ချိတ်ဆက်မလာပါက၊ နှိပ်ပါ **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI မှ            | မမှန်ပါ / သက်တမ်းကုန်သွားသည် `OPENAI_API_KEY`                                |
| VS Code တွင် “Dev container mounting…” ဟု ပြနေသည်   | ဘရောက်ဇာတက်ဘ်ကို ပြန်လည်ဖွင့်ပါ—တစ်ခါတစ်ရံ Codespaces ချိတ်ဆက်မှုပြတ်တောက်တတ်သည်   |
| Notebook kernel မတွေ့ပါ                   | Notebook မီနူး ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix အခြေပြုစနစ်များ-

   ```bash
   touch .env
   ```

   Windows-

   ```cmd
   echo . > .env
   ```

3. **ပြင်ဆင်ပါ `.env` ဖိုင်ကို**: ဖွင့်ပါ `.env` စာသားတည်းဖြတ်သည့် ပရိုဂရမ်တစ်ခုတွင် (ဥပမာ VS Code၊ Notepad++ သို့မဟုတ် အခြားတည်းဖြတ်သည့် ပရိုဂရမ်တစ်ခုခု)။ အောက်ပါစာကြောင်းများကို ဖိုင်ထဲသို့ ထည့်ပြီး placeholder များကို သင့် Microsoft Foundry Models endpoint နှင့် key အစစ်များဖြင့် အစားထိုးပါ (ရယူပုံကို ကြည့်ရန် [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) ၎င်းတို့ကို):

   > **မှတ်ချက်:** အသုံးပြုပါ [Microsoft Foundry Models ကို](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) hosted model များအတွက်။ [သင်ခန်းစာ ၁၇](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) တွင် model API key များအစား Microsoft Entra ID ကို အသုံးပြုသည်။ သင်ခန်းစာအတွင်း ဖော်ပြထားသော ပြင်ဆင်မှုအဆင့်များကို လိုက်နာပါ။

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ဖိုင်ကို သိမ်းပါ**: ပြောင်းလဲမှုများကို သိမ်းပြီး စာသားတည်းဖြတ်သည့် ပရိုဂရမ်ကို ပိတ်ပါ။

5. **ထည့်သွင်းပါ `python-dotenv`**: မထည့်သွင်းရသေးပါက `python-dotenv` package ကို ထည့်သွင်းရန် လိုအပ်ပါမည်။ ၎င်းသည် environment variable များကို `.env` ဖိုင်မှ သင့် Python အက်ပ်ထဲသို့ ဖတ်ယူရန် အသုံးပြုသည်။ ၎င်းကို အောက်ပါအတိုင်း ထည့်သွင်းနိုင်သည် `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **သင့် Python Script တွင် Environment Variable များကို ဖတ်ယူပါ**: သင့် Python script တွင် `python-dotenv` package ကို အသုံးပြုပြီး environment variable များကို `.env` ဖိုင်မှ ဖတ်ယူပါ-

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

ဒါပါပဲ! သင် အောင်မြင်စွာ ဖန်တီးပြီးပါပြီ `.env` ဖိုင်တစ်ခု၊ သင့် Microsoft Foundry Models အထောက်အထားများကို ထည့်သွင်းပြီး Python အက်ပ်ထဲသို့ ဖတ်ယူပြီးပါပြီ။

## သင့်ကွန်ပျူတာတွင် စက်တွင်း လည်ပတ်ပုံ

Python ဥပမာများကို စက်တွင်းတွင် လည်ပတ်ရန် [Python ကို ထည့်သွင်းပါ](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) ပြီးနောက် သင့်သင်ခန်းစာအတွက် လိုအပ်ချက်များကို စစ်ဆေးပါ။ သင်ခန်းစာ ၁၇ အတွက် Python 3.11+ နှင့် ၎င်း၏ကိုယ်ပိုင် dependency များ လိုအပ်သည်။ .NET ဖြင့် အသုံးပြုမည့် အစားထိုးနည်းလမ်းအတွက် .NET 8 SDK နှင့်အထက် လိုအပ်သည်။

ထို့နောက် repository ကို အသုံးပြုရန် ၎င်းကို clone လုပ်ရန် လိုအပ်သည်-

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

အားလုံးကို checkout လုပ်ပြီးပါက စတင်နိုင်ပါပြီ!

## ရွေးချယ်နိုင်သော အဆင့်များ

### Miniconda ထည့်သွင်းခြင်း

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ထည့်သွင်းရန်အတွက် ပေါ့ပါးသော installer တစ်ခုဖြစ်သည် [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)အပြင် Python နှင့် package အချို့ကိုပါ။
Conda ကိုယ်တိုင်သည် package manager တစ်ခုဖြစ်ပြီး မတူညီသော Python [**virtual environment များ**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) နှင့် package များအကြား ပြင်ဆင်သတ်မှတ်ခြင်းနှင့် ပြောင်းလဲအသုံးပြုခြင်းကို လွယ်ကူစေသည်။ ၎င်းသည် `pip`.

မှတစ်ဆင့် မရရှိနိုင်သော package များကို ထည့်သွင်းရာတွင်လည်း အသုံးဝင်သည်။ [MiniConda ထည့်သွင်းခြင်း လမ်းညွှန်](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ကို လိုက်နာ၍ စတင်ပြင်ဆင်နိုင်ပါသည်။

Miniconda ကို ထည့်သွင်းပြီးပါက [repository ကို clone လုပ်ရန် လိုအပ်ပါသည်](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (မလုပ်ရသေးပါက)

ထို့နောက် virtual environment တစ်ခု ဖန်တီးရန် လိုအပ်ပါသည်။ Conda ဖြင့် ပြုလုပ်ရန် environment ဖိုင်အသစ်တစ်ခုကို ဖန်တီးပါ (_environment.yml_)။ Codespaces ကို အသုံးပြုနေပါက ၎င်းကို `.devcontainer` directory အတွင်း ဖန်တီးပါ၊ ထို့ကြောင့် `.devcontainer/environment.yml`.

အောက်ပါ code အတိုအထွာဖြင့် သင့် environment ဖိုင်ကို ဖြည့်ပါ-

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

conda အသုံးပြုရာတွင် အမှားများ ကြုံတွေ့ပါက Microsoft AI Libraries များကို terminal တွင် အောက်ပါ command ဖြင့် ကိုယ်တိုင် ထည့်သွင်းနိုင်ပါသည်။

```
conda install -c microsoft azure-ai-ml
```

environment ဖိုင်တွင် ကျွန်ုပ်တို့ လိုအပ်သော dependency များကို သတ်မှတ်ထားသည်။ `<environment-name>` သည် သင့် Conda environment အတွက် အသုံးပြုလိုသော အမည်ကို ရည်ညွှန်းပြီး `<python-version>` သည် အသုံးပြုလိုသော Python ဗားရှင်းဖြစ်သည်။ သင်ခန်းစာ ၁၇ အတွက် `3.11` သို့မဟုတ် ၎င်းထက်နောက်ပိုင်းဗားရှင်းကို ရွေးချယ်ပြီး ယေဘုယျ environment တစ်ခုတည်းကို အားမကိုးဘဲ သင်ခန်းစာအတွင်း သတ်မှတ်ထားသော လိုအပ်ချက်များကို ထည့်သွင်းပါ။

ထိုအဆင့်ပြီးပါက command line/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

တွင် အောက်ပါ command များကို လုပ်ဆောင်၍ Conda environment ကို ဖန်တီးနိုင်ပါသည်။ [Conda environment လမ်းညွှန်](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ကို ကိုးကားပါ

### Visual Studio Code တွင် Python support extension ကို အသုံးပြုခြင်း

အသုံးပြုရန် အကြံပြုသည်မှာ [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) တည်းဖြတ်သည့် ပရိုဂရမ်နှင့် [Python support extension ကို](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ဤသင်တန်းအတွက် ထည့်သွင်းအသုံးပြုခြင်းဖြစ်သည်။ သို့သော် ဤအရာသည် အကြံပြုချက်သာဖြစ်ပြီး မဖြစ်မနေ လိုအပ်ချက်မဟုတ်ပါ

> **မှတ်ချက်**: သင်တန်း repository ကို VS Code တွင် ဖွင့်ပါက project ကို container အတွင်း ပြင်ဆင်သတ်မှတ်နိုင်သည်။ အကြောင်းရင်းမှာ သင်တန်း repository အတွင်း [အထူး `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) directory တစ်ခု ပါဝင်သောကြောင့်ဖြစ်သည်။ ဤအကြောင်းကို နောက်တွင် ထပ်မံဖော်ပြပါမည်။

> **မှတ်ချက်**: repository ကို clone လုပ်ပြီး VS Code တွင် ဖွင့်သောအခါ Python support extension တစ်ခု ထည့်သွင်းရန် အလိုအလျောက် အကြံပြုပါလိမ့်မည်။

> **မှတ်ချက်**: VS Code က repository ကို container အတွင်း ပြန်ဖွင့်ရန် အကြံပြုပါက စက်တွင်းတွင် ထည့်သွင်းထားသော Python ဗားရှင်းကို အသုံးပြုရန် ထိုတောင်းဆိုချက်ကို ငြင်းပယ်ပါ။

### ဘရောက်ဇာတွင် Jupyter ကို အသုံးပြုခြင်း

project ကို အသုံးပြုပြီးလည်း လုပ်ဆောင်နိုင်ပါသည် [Jupyter environment](https://jupyter.org?WT.mc_id=academic-105485-koreyst) ကို ဘရောက်ဇာအတွင်း တိုက်ရိုက် အသုံးပြုနိုင်သည်။ Classic Jupyter နှင့် [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) နှစ်မျိုးစလုံးတွင် အလိုအလျောက်ဖြည့်စွက်ခြင်း၊ ကုဒ်အရောင်ခွဲပြခြင်း စသည့် လုပ်ဆောင်ချက်များပါဝင်ပြီး သက်တောင့်သက်သာရှိသော development environment ကို ပေးစွမ်းသည်။

Jupyter ကို စက်တွင်းတွင် စတင်ရန် terminal/သို့ သွားပြီး command line တွင် သင်တန်း directory သို့ ရွှေ့ကာ အောက်ပါ command ကို လုပ်ဆောင်ပါ-

```bash
jupyter notebook
```

သို့မဟုတ်

```bash
jupyterhub
```

၎င်းသည် Jupyter instance တစ်ခုကို စတင်ပေးမည်ဖြစ်ပြီး ၎င်းကို အသုံးပြုနိုင်မည့် URL ကို command line window တွင် ပြသပါလိမ့်မည်။

URL ကို ဝင်ရောက်ကြည့်ရှုပြီးနောက် သင်တန်း၏ အကြမ်းဖျင်းကို မြင်ရပြီး မည်သည့် `*.ipynb` ဖိုင်ကိုမဆို ဝင်ရောက်ကြည့်ရှုနိုင်ပါမည်။ ဥပမာ၊ `08-building-search-applications/python/oai-solution.ipynb`.

### Container အတွင်း လည်ပတ်ခြင်း

သင့်ကွန်ပျူတာ သို့မဟုတ် Codespace တွင် အားလုံးကို ပြင်ဆင်သတ်မှတ်မည့်အစား အခြားရွေးချယ်စရာတစ်ခုမှာ [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)ကို အသုံးပြုခြင်းဖြစ်သည်။ အထူး `.devcontainer` သင်တန်း repository အတွင်းရှိ folder ကြောင့် VS Code သည် project ကို container အတွင်း ပြင်ဆင်သတ်မှတ်နိုင်သည်။ Codespaces ပြင်ပတွင် Docker ကို ထည့်သွင်းရန် လိုအပ်မည်ဖြစ်ပြီး အမှန်အတိုင်းဆိုရလျှင် အလုပ်အနည်းငယ် ရှုပ်ထွေးသဖြင့် container များနှင့် အလုပ်လုပ်ဖူးသော အတွေ့အကြုံရှိသူများကိုသာ ဤနည်းလမ်းကို အကြံပြုပါသည်။

GitHub Codespaces ကို အသုံးပြုသည့်အခါ သင့် API key များကို လုံခြုံစွာ ထိန်းသိမ်းရန် အကောင်းဆုံးနည်းလမ်းများထဲမှ တစ်ခုမှာ Codespace Secrets ကို အသုံးပြုခြင်းဖြစ်သည်။ [Codespaces secrets စီမံခန့်ခွဲမှု](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) လမ်းညွှန်ကို လိုက်နာပြီး ပိုမိုလေ့လာပါ။


## သင်ခန်းစာများနှင့် နည်းပညာဆိုင်ရာ လိုအပ်ချက်များ

သင်တန်းတွင် Generative AI သဘောတရားများကို ရှင်းပြသည့် “Learn” သင်ခန်းစာများနှင့် လက်တွေ့ကုဒ်နမူနာများပါဝင်သည့် “Build” သင်ခန်းစာများ ပါဝင်ပြီး ဖြစ်နိုင်သည့်အခါ **Python** နှင့် **TypeScript** နှစ်မျိုးစလုံးကို အသုံးပြုထားပါသည်။

ကုဒ်ရေးသားသည့် သင်ခန်းစာများတွင် Microsoft Foundry ရှိ Azure OpenAI ကို အသုံးပြုပါသည်။ Azure subscription နှင့် API key တစ်ခု လိုအပ်ပါမည်။ ဝင်ရောက်အသုံးပြုခွင့်ကို ဖွင့်ပေးထားပြီး လျှောက်ထားရန် မလိုအပ်ပါ—ထို့ကြောင့် [Microsoft Foundry resource တစ်ခု ဖန်တီးပြီး model တစ်ခု deploy လုပ်နိုင်သည်](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) ထို့နောက် သင့် endpoint နှင့် key ကို ရယူပါ။

ကုဒ်ရေးသားသည့် သင်ခန်းစာတိုင်းတွင် `README.md` ဖိုင်တစ်ခုလည်း ပါဝင်ပြီး မည်သည့်အရာကိုမျှ လည်ပတ်စရာမလိုဘဲ ကုဒ်နှင့် output များကို ကြည့်ရှုနိုင်ပါသည်။

## Azure OpenAI Service ကို ပထမဆုံးအကြိမ် အသုံးပြုခြင်း

Azure OpenAI service ကို ပထမဆုံးအကြိမ် အသုံးပြုခြင်းဖြစ်ပါက [Azure OpenAI Service resource တစ်ခု ဖန်တီးပြီး deploy လုပ်ပုံကို ဤလမ်းညွှန်တွင် လိုက်နာပါ။](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API ကို ပထမဆုံးအကြိမ် အသုံးပြုခြင်း

OpenAI API ကို ပထမဆုံးအကြိမ် အသုံးပြုခြင်းဖြစ်ပါက [Interface ကို ဖန်တီးပြီး အသုံးပြုပုံ လမ်းညွှန်ကို လိုက်နာပါ။](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## အခြားသင်တန်းသားများနှင့် တွေ့ဆုံပါ

ကျွန်ုပ်တို့၏ တရားဝင် [AI Community Discord server](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) တွင် အခြားသင်တန်းသားများနှင့် တွေ့ဆုံရန် channel များကို ဖန်တီးထားပါသည်။ Generative AI တွင် ပိုမိုတိုးတက်လိုသော စိတ်တူကိုယ်တူ စွန့်ဦးတီထွင်သူများ၊ ဖန်တီးသူများ၊ ကျောင်းသားများနှင့် အခြားသူများနှင့် အဆက်အသွယ်ရရန် ဤနေရာသည် အလွန်ကောင်းမွန်ပါသည်။

[![Discord channel သို့ ဝင်ပါ](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

သင်တန်းသားများကို ကူညီပေးရန် project အဖွဲ့လည်း ဤ Discord server တွင် ရှိနေပါမည်။

## ပါဝင်ကူညီပါ

ဤသင်တန်းသည် open-source လုပ်ဆောင်မှုတစ်ခုဖြစ်သည်။ တိုးတက်စေနိုင်သည့် အချက်များ သို့မဟုတ် ပြဿနာများကို တွေ့ရှိပါက [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) တစ်ခု ပြုလုပ်ပါ သို့မဟုတ် [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

တစ်ခု တင်ပြပါ။ Project အဖွဲ့သည် ပါဝင်ကူညီမှုအားလုံးကို စောင့်ကြည့်သွားပါမည်။ Open source တွင် ပါဝင်ကူညီခြင်းသည် Generative AI နယ်ပယ်တွင် သင့်အလုပ်အကိုင် တည်ဆောက်ရန် အံ့ဩဖွယ်နည်းလမ်းတစ်ခုဖြစ်သည်။

ပါဝင်ကူညီမှုအများစုအတွက် Contributor License Agreement ကို သဘောတူရန် လိုအပ်ပါသည် (CLA) ဖြစ်ပြီး သင့်ပါဝင်ကူညီမှုကို အသုံးပြုခွင့်ပေးရန် သင့်တွင် အခွင့်အရေးရှိကြောင်းနှင့် အမှန်တကယ် ခွင့်ပြုကြောင်း ဖော်ပြထားပါသည်။ အသေးစိတ်အတွက် [CLA, Contributor License Agreement ဝဘ်ဆိုက်](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

အရေးကြီးသည်- ဤ repo ရှိ စာသားများကို ဘာသာပြန်သည့်အခါ စက်ဘာသာပြန်စနစ်ကို အသုံးမပြုကြောင်း သေချာပါစေ။ ဘာသာပြန်များကို community မှ စစ်ဆေးမည်ဖြစ်သောကြောင့် သင်ကျွမ်းကျင်သော ဘာသာစကားများအတွက်သာ ဘာသာပြန်ရန် စေတနာ့ဝန်ထမ်းပါ။

Pull Request တင်သွင်းသည့်အခါ CLA-bot သည် CLA ပေးရန် လိုအပ်ခြင်း ရှိ၊ မရှိကို အလိုအလျောက် ဆုံးဖြတ်ပြီး PR ကို သင့်လျော်စွာ အမှတ်အသားပြုပါလိမ့်မည် (ဥပမာ၊ label၊ comment)။ bot က ပေးထားသော ညွှန်ကြားချက်များကို လိုက်နာပါ။ ကျွန်ုပ်တို့၏ CLA ကို အသုံးပြုသည့် repository အားလုံးအတွက် ဤအဆင့်ကို တစ်ကြိမ်သာ လုပ်ဆောင်ရန် လိုအပ်ပါမည်။

ဤ project သည် [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)ကို လက်ခံကျင့်သုံးထားပါသည်။ အသေးစိတ်အတွက် Code of Conduct FAQ ကို ဖတ်ရှုပါ သို့မဟုတ် [opencode သို့ အီးမေးလ်ပို့ပါ](mailto:opencode@microsoft.com) ထပ်မံမေးမြန်းလိုသည်များ သို့မဟုတ် မှတ်ချက်များရှိပါက။

## စတင်လိုက်ကြစို့

ဤသင်တန်းကို ပြီးမြောက်ရန် လိုအပ်သော အဆင့်များကို ပြီးစီးသွားပြီဖြစ်သဖြင့် ယခု [Generative AI နှင့် LLM များအကြောင်း မိတ်ဆက်ခြင်းကို လေ့လာပြီး စတင်လိုက်ကြစို့။](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->