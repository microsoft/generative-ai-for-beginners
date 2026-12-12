# ဤသင်တန်းကို စတင်လေ့လာခြင်း

ဤသင်တန်းကို သင်စတင်လေ့လာပြီး Generative AI ဖြင့် တည်ဆောက်ရန် စိတ်ကူးစိတ်သန်းများ ရရှိလာသည်ကို မြင်တွေ့ရမည်ဖြစ်၍ ကျွန်ုပ်တို့ အလွန်စိတ်လှုပ်ရှားမိပါသည်!

သင် အောင်မြင်စွာ လေ့လာနိုင်စေရန် ဤစာမျက်နှာတွင် စနစ်ထည့်သွင်းရန် အဆင့်များ၊ နည်းပညာဆိုင်ရာ လိုအပ်ချက်များနှင့် အကူအညီရယူနိုင်မည့်နေရာများကို ဖော်ပြထားပါသည်။

## စနစ်ထည့်သွင်းရန် အဆင့်များ

ဤသင်တန်းကို စတင်လေ့လာရန် အောက်ပါအဆင့်များကို လုပ်ဆောင်ရန် လိုအပ်ပါသည်။

### ၁။ ဤ Repo ကို Fork လုပ်ပါ

[ဤ Repo တစ်ခုလုံးကို Fork လုပ်ပါ](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) ကုဒ်များကို ပြင်ဆင်နိုင်ပြီး စိန်ခေါ်မှုများကို ဖြေရှင်းနိုင်ရန် သင့်ကိုယ်ပိုင် GitHub အကောင့်သို့။ သင်သည် [ကြယ်ပွင့်ပေးပြီး (🌟) ဤ repo ကို](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) ရှာဖွေရန်နှင့် ဆက်စပ်သော repo များကို ပိုမိုလွယ်ကူစွာ ရှာတွေ့ရန်လည်း လုပ်နိုင်ပါသည်။

### ၂။ Codespace တစ်ခု ဖန်တီးပါ

ကုဒ်ကို လုပ်ဆောင်ရာတွင် dependency ဆိုင်ရာ ပြဿနာများ မဖြစ်စေရန် ဤသင်တန်းကို [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

သင့် fork ထဲတွင်- **Code -> Codespaces -> New on main**

![Codespace တစ်ခု ဖန်တီးရန် ခလုတ်များကို ပြသထားသည့် Dialog](../../../translated_images/my/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### ၂.၁ OpenAI နမူနာများအတွက် secret တစ်ခု ထည့်ပါ

1. ⚙️ ဂီယာပုံအိုင်ကွန် -> Command Pallete-> Codespaces : Manage user secret -> Secret အသစ်တစ်ခု ထည့်ပါ။
2. အမည် OPENAI_API_KEY, သင့် key ကို ကူးထည့်ပြီး Save ကိုနှိပ်ပါ။

အတွက် [သင်ခန်းစာ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)ဤ API key အဆင့်ကို ကျော်လိုက်ပါ။ ၎င်း၏ Python နှင့် .NET နမူနာများသည် Foundry ပရောဂျက်ဖြင့် Microsoft Entra ID အကောင့်ဝင်ခြင်းကို အသုံးပြုပါသည်။ Python 3.12+ အပါအဝင် သင်ခန်းစာတွင် ဖော်ပြထားသော dependency နှင့် ပတ်ဝန်းကျင် စနစ်ထည့်သွင်းမှုကို လိုက်နာပါ (3.14.11 ကို အကြံပြုပါသည်) သို့မဟုတ် .NET 8 SDK နှင့် နောက်ပိုင်းဗားရှင်းကို အသုံးပြုပါ။

### ၃။ နောက်တစ်ဆင့် ဘာလုပ်မလဲ။

| ကျွန်ုပ် လုပ်လိုသည်မှာ…          | သွားရန်…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| သင်ခန်းစာ 1 ကို စတင်ရန်      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| အင်တာနက်မရှိဘဲ အလုပ်လုပ်ရန်        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM ပံ့ပိုးသူကို စနစ်ထည့်သွင်းရန် | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| အခြားသင်တန်းသားများနှင့် တွေ့ဆုံရန် | [ကျွန်ုပ်တို့၏ Discord သို့ ဝင်ပါ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ပြဿနာဖြေရှင်းခြင်း


| လက္ခဏာ                                   | ဖြေရှင်းနည်း                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| ကွန်တိန်နာ တည်ဆောက်မှု ရပ်တန့်နေသည် > ၁၀ မိနစ်            | **Codespaces ➜ “Rebuild Container””**                            |
| `python: command not found`               | Terminal ချိတ်ဆက်မလာပါက နှိပ်ပါ **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI မှ            | မမှန်ကန်သော / သက်တမ်းကုန်သွားသော `OPENAI_API_KEY`                                |
| VS Code တွင် “Dev container mounting…” ဟုပြနေသည်   | ဘရောက်ဇာတက်ဘ်ကို Refresh လုပ်ပါ—တစ်ခါတစ်ရံ Codespaces သည် ချိတ်ဆက်မှု ပျောက်ဆုံးသွားတတ်သည်   |
| Notebook kernel မရှိပါ                   | Notebook မီနူး ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix အခြေပြု စနစ်များ-

   ```bash
   touch .env
   ```

   Windows-

   ```cmd
   echo . > .env
   ```

3. **ကို တည်းဖြတ်ပါ `.env` ဖိုင်**: ကို ဖွင့်ပါ `.env` ဖိုင်ကို စာသားတည်းဖြတ်ကိရိယာဖြင့် ((ဥပမာ VS Code၊ Notepad++ သို့မဟုတ် အခြားတည်းဖြတ်ကိရိယာတစ်ခုခု))ဖိုင်ထဲသို့ အောက်ပါစာကြောင်းများကို ထည့်ပါ။ နေရာလွတ်များတွင် သင့်ကိုယ်ပိုင် Microsoft Foundry Models endpoint နှင့် key ကို အစားထိုးပါ (ရယူနည်းကို ကြည့်ရန် [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) ဤအရာများ):

   > **မှတ်ချက်:** ကို အသုံးပြုပါ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) host လုပ်ထားသော မော်ဒယ်များအတွက်။ [သင်ခန်းစာ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) သည် မော်ဒယ် API key များအစား Microsoft Entra ID ကို အသုံးပြုသည်။ ၎င်းသင်ခန်းစာတွင် ဖော်ပြထားသော စနစ်ထည့်သွင်းမှုကို လိုက်နာပါ။

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ဖိုင်ကို သိမ်းဆည်းပါ**: ပြောင်းလဲမှုများကို သိမ်းဆည်းပြီး စာသားတည်းဖြတ်ကိရိယာကို ပိတ်ပါ။

5. **ထည့်သွင်းပါ `python-dotenv`**: မထည့်သွင်းရသေးပါက `python-dotenv` ဖိုင်မှ ပတ်ဝန်းကျင် variable များကို Python အက်ပ်ထဲသို့ ထည့်သွင်းရန် `.env` package ကို ထည့်သွင်းရန် လိုအပ်ပါသည်။ ၎င်းကို အောက်ပါအတိုင်း ထည့်သွင်းနိုင်ပါသည် `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **သင့် Python Script တွင် ပတ်ဝန်းကျင် Variable များကို ဖတ်ယူပါ**: သင့် Python script တွင် `python-dotenv` ဖိုင်မှ ပတ်ဝန်းကျင် variable များကို ဖတ်ယူရန် package ကို အသုံးပြုပါ `.env` ဖိုင်-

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

ဒါပါပဲ! သင်သည် `.env` ဖိုင်တစ်ခုကို အောင်မြင်စွာ ဖန်တီးပြီး၊ သင်၏ Microsoft Foundry Models အထောက်အထားအချက်အလက်များကို ထည့်ကာ ၎င်းတို့ကို Python အက်ပ်ထဲသို့ ဖတ်ယူပြီးဖြစ်ပါသည်။

## သင့်ကွန်ပျူတာတွင် ဒေသတွင်း လုပ်ဆောင်နည်း

Python နမူနာများကို ဒေသတွင်းတွင် လုပ်ဆောင်ရန် [Python 3.14.11 ကို ထည့်သွင်းပါ](https://www.python.org/downloads/release/python-31411/) နှင့် [ဒေသတွင်း စနစ်ထည့်သွင်းမှု လမ်းညွှန်](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)ကို လိုက်နာပါ။ ဤသင်တန်းအတွက် အနည်းဆုံး Python 3.12 လိုအပ်ပါသည်။ သင်ခန်းစာ 17 တွင် သီးခြား dependency များ ရှိပြီး ၎င်း၏ .NET အစားထိုးနည်းလမ်းအတွက် .NET 8 SDK သို့မဟုတ် နောက်ပိုင်းဗားရှင်း လိုအပ်ပါသည်။

ထို့နောက် repository ကို အသုံးပြုရန် ၎င်းကို clone လုပ်ရန် လိုအပ်ပါသည်-

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

အားလုံးကို checkout လုပ်ပြီးသည်နှင့် စတင်နိုင်ပါပြီ!

## ရွေးချယ်နိုင်သော အဆင့်များ

### Miniconda ကို ထည့်သွင်းခြင်း

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) သည် [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)နှင့် Python အပြင် package အနည်းငယ်ကို ထည့်သွင်းရန် ပေါ့ပါးသော installer တစ်ခုဖြစ်သည်။
Conda ကိုယ်တိုင်သည် Python [**virtual environment**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) နှင့် package များအကြား အလွယ်တကူ စနစ်ထည့်သွင်း၍ ပြောင်းလဲအသုံးပြုနိုင်စေသည့် package manager တစ်ခုဖြစ်သည်။ ၎င်းကိုလည်း `pip`.

မှ မရရှိနိုင်သော package များကို ထည့်သွင်းရာတွင် အသုံးဝင်ပါသည်။ [MiniConda ထည့်သွင်းမှုလမ်းညွှန်](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ကို လိုက်နာ၍ စနစ်ထည့်သွင်းနိုင်ပါသည်။

Miniconda ကို ထည့်သွင်းပြီးသည်နှင့်၊ မလုပ်ရသေးပါက [repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ကို clone လုပ်ရန် လိုအပ်ပါသည်)

ပေးထားသော `.devcontainer/environment.yml` ဖိုင်ကို အသုံးပြုပါ။ ၎င်းသည် Conda ၏
channel တွင် ရနိုင်သည့် နောက်ဆုံးထွက် Python `defaults` 3.14 patch ဗားရှင်းကို ရွေးချယ်ပေးသည်-

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda ထုတ်ဝေမှုများသည် Python.org ထက် နောက်ကျနိုင်ပါသည်။ Python 3.14.11 ဗားရှင်းကို အတိအကျ အသုံးပြုရန်
ဒေသတွင်း စနစ်ထည့်သွင်းမှု လမ်းညွှန်ပါရှိ [မူလ Python ရွေးချယ်မှု](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
ကို လိုက်နာပါ။ ကိုယ်ပိုင် requirements ဖိုင်ရှိသော သင်ခန်းစာအတွက် သီးခြားပတ်ဝန်းကျင်တစ်ခု ဖန်တီးပြီး
SDK stack များကို ရောနှောမသုံးဘဲ ထိုလိုအပ်ချက်များကို ထည့်သွင်းပါ။

ထိုသို့ ပြင်ဆင်ပြီးပါက အောက်ပါ command များကို command line/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

တွင် လုပ်ဆောင်၍ Conda ပတ်ဝန်းကျင်ကို ဖန်တီးနိုင်ပါသည် [Conda ပတ်ဝန်းကျင် လမ်းညွှန်](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ကို ကြည့်ပါ။ ပြဿနာတစ်စုံတစ်ရာ ကြုံတွေ့ပါက။

### Python ပံ့ပိုးမှု extension ဖြင့် Visual Studio Code ကို အသုံးပြုခြင်း

ဤသင်တန်းအတွက် [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) တည်းဖြတ်ကိရိယာနှင့် [Python ပံ့ပိုးမှု extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ကို ထည့်သွင်းအသုံးပြုရန် အကြံပြုပါသည်။ သို့သော် ၎င်းသည် အကြံပြုချက်သာဖြစ်ပြီး မဖြစ်မနေလိုအပ်ချက် မဟုတ်ပါ။

> **မှတ်ချက်**: သင်တန်း repository ကို VS Code တွင် ဖွင့်ခြင်းဖြင့် ပရောဂျက်ကို ကွန်တိန်နာအတွင်း စနစ်ထည့်သွင်းရန် ရွေးချယ်နိုင်ပါသည်။ အကြောင်းမှာ သင်တန်း repository အတွင်းတွင် [အထူး `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) directory တစ်ခု ပါဝင်သောကြောင့် ဖြစ်ပါသည်။ ဤအကြောင်းကို နောက်ပိုင်းတွင် ထပ်မံရှင်းပြပါမည်။

> **မှတ်ချက်**: repository ကို clone လုပ်ပြီး VS Code တွင် ဖွင့်လိုက်သည်နှင့် Python ပံ့ပိုးမှု extension တစ်ခုကို ထည့်သွင်းရန် အလိုအလျောက် အကြံပြုပါလိမ့်မည်။

> **မှတ်ချက်**: VS Code က repository ကို ကွန်တိန်နာအတွင်း ပြန်ဖွင့်ရန် အကြံပြုပါက ဒေသတွင်းတွင် ထည့်သွင်းထားသော Python ဗားရှင်းကို အသုံးပြုနိုင်ရန် ထိုတောင်းဆိုချက်ကို ငြင်းပယ်ပါ။

### ဘရောက်ဇာတွင် Jupyter ကို အသုံးပြုခြင်း

ပရောဂျက်ကို [Jupyter ပတ်ဝန်းကျင်](https://jupyter.org?WT.mc_id=academic-105485-koreyst) ကို အသုံးပြုပြီး ဘရောက်ဇာအတွင်းမှာပင် လုပ်ဆောင်နိုင်ပါသည်။ Classic Jupyter နှင့် [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) နှစ်မျိုးလုံးတွင် အလိုအလျောက်ဖြည့်ပေးခြင်း၊ ကုဒ်အရောင်ခွဲပြသခြင်း စသည့် လုပ်ဆောင်ချက်များပါဝင်သည့် သက်တောင့်သက်သာရှိသော ဖွံ့ဖြိုးရေးပတ်ဝန်းကျင်ကို ပေးထားပါသည်။

Jupyter ကို ဒေသတွင်းတွင် စတင်ရန် terminal/command line သို့ သွားပြီး သင်တန်း directory သို့ ရွှေ့ကာ အောက်ပါ command ကို လုပ်ဆောင်ပါ-

```bash
jupyter notebook
```

သို့မဟုတ်

```bash
jupyterhub
```

၎င်းသည် Jupyter instance တစ်ခုကို စတင်ပေးမည်ဖြစ်ပြီး ၎င်းကို ဝင်ရောက်အသုံးပြုရန် URL ကို command line ဝင်းဒိုးတွင် ပြသပေးပါမည်။

URL ကို ဝင်ရောက်ပြီးသည်နှင့် သင်တန်း၏ အကြောင်းအရာစာရင်းကို တွေ့မြင်ရပြီး မည်သည့် `*.ipynb` ဖိုင်ကိုမဆို ဝင်ရောက်ကြည့်ရှုနိုင်ပါသည်။ ဥပမာ၊ `08-building-search-applications/python/oai-solution.ipynb`.

### ကွန်တိန်နာအတွင်း လုပ်ဆောင်ခြင်း

သင့်ကွန်ပျူတာ သို့မဟုတ် Codespace တွင် အားလုံးကို စနစ်ထည့်သွင်းခြင်းအစား အခြားနည်းလမ်းတစ်ခုမှာ [ကွန်တိန်နာ](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)ကို အသုံးပြုခြင်းဖြစ်သည်။ အထူး `.devcontainer` folder သည် VS Code အနေဖြင့် ပရောဂျက်ကို ကွန်တိန်နာအတွင်း စနစ်ထည့်သွင်းနိုင်စေပါသည်။ Codespaces ပြင်ပတွင် အသုံးပြုပါက Docker ကို ထည့်သွင်းရန် လိုအပ်ပြီး အမှန်အတိုင်းပြောရလျှင် အလုပ်အနည်းငယ် ပါဝင်သောကြောင့် ကွန်တိန်နာများနှင့် အတွေ့အကြုံရှိသူများကိုသာ အသုံးပြုရန် အကြံပြုပါသည်။

GitHub Codespaces အသုံးပြုစဉ် သင့် API key များကို လုံခြုံစွာ ထိန်းသိမ်းရန် အကောင်းဆုံးနည်းလမ်းများထဲမှ တစ်ခုမှာ Codespace Secrets ကို အသုံးပြုခြင်းဖြစ်သည်။ ပိုမိုလေ့လာရန် [Codespaces secret များကို စီမံခန့်ခွဲခြင်း](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) လမ်းညွှန်ကို လိုက်နာပါ။


## သင်ခန်းစာများနှင့် နည်းပညာဆိုင်ရာ လိုအပ်ချက်များ

ဤသင်တန်းတွင် Generative AI အယူအဆများကို ရှင်းပြသည့် “Learn” သင်ခန်းစာများနှင့် လက်တွေ့ကုဒ်နမူနာများပါရှိသည့် “Build” သင်ခန်းစာများ ပါဝင်သည်။ ဖြစ်နိုင်သည့်နေရာများတွင် **Python** နှင့် **TypeScript** နှစ်မျိုးလုံး ပါဝင်ပါသည်။

ကုဒ်ရေးသားရသော သင်ခန်းစာများအတွက် Microsoft Foundry ရှိ Azure OpenAI ကို အသုံးပြုပါသည်။ Azure subscription နှင့် API key တစ်ခု လိုအပ်ပါမည်။ လျှောက်ထားရန် မလိုဘဲ အားလုံး ဝင်ရောက်အသုံးပြалах боломж ရှိသဖြင့် သင် [Microsoft Foundry resource တစ်ခု ဖန်တီးပြီး မော်ဒယ်တစ်ခုကို deploy လုပ်၍](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) သင့် endpoint နှင့် key ကို ရယူနိုင်ပါသည်။

ကုဒ်ရေးသားရသော သင်ခန်းစာတိုင်းတွင်လည်း `README.md` ဖိုင်တစ်ခု ပါဝင်ပြီး မည်သည့်အရာကိုမျှ မလုပ်ဆောင်ဘဲ ကုဒ်နှင့် ရလဒ်များကို ကြည့်ရှုနိုင်ပါသည်။

## Azure OpenAI Service ကို ပထမဆုံးအကြိမ် အသုံးပြုခြင်း

Azure OpenAI service ကို ပထမဆုံးအကြိမ် အသုံးပြုခြင်းဖြစ်ပါက အောက်ပါလမ်းညွှန်အတိုင်း [Azure OpenAI Service resource တစ်ခု ဖန်တီးပြီး deploy လုပ်နည်းကို လိုက်နာပါ။](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API ကို ပထမဆုံးအကြိမ် အသုံးပြုခြင်း

OpenAI API ကို ပထမဆုံးအကြိမ် အသုံးပြုခြင်းဖြစ်ပါက အောက်ပါလမ်းညွှန်အတိုင်း [Interface ကို ဖန်တီးအသုံးပြုနည်းကို လိုက်နာပါ။](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## အခြားသင်တန်းသားများနှင့် တွေ့ဆုံပါ

ကျွန်ုပ်တို့၏ တရားဝင် [AI Community Discord server](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) တွင် အခြားသင်တန်းသားများနှင့် တွေ့ဆုံရန် channel များ ဖန်တီးထားပါသည်။ Generative AI နယ်ပယ်တွင် ပိုမိုတိုးတက်လိုသော အမြင်တူ စွန့်ဦးတီထွင်သူများ၊ တည်ဆောက်သူများ၊ ကျောင်းသားများနှင့် အခြားသူများနှင့် အဆက်အသွယ်ကောင်းများ တည်ဆောက်ရန် ဤနေရာသည် အကောင်းဆုံးနည်းလမ်းတစ်ခုဖြစ်သည်။

[![Discord channel သို့ ဝင်ရန်](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

ပရောဂျက်အဖွဲ့သည်လည်း သင်တန်းသားများကို ကူညီရန် ဤ Discord server တွင် ရှိနေပါမည်။

## ပံ့ပိုးပါ

ဤသင်တန်းသည် open-source ပဏာမခြေလှမ်းတစ်ခုဖြစ်သည်။ တိုးတက်အောင်ပြုလုပ်နိုင်သည့် နေရာများ သို့မဟုတ် ပြဿနာများကို တွေ့ပါက [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) တစ်ခု ဖန်တီးပါ သို့မဟုတ် [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

တစ်ခု တင်ပါ။ ပရောဂျက်အဖွဲ့သည် ပံ့ပိုးမှုအားလုံးကို စောင့်ကြည့်သွားပါမည်။ Open source တွင် ပါဝင်ပံ့ပိုးခြင်းသည် Generative AI နယ်ပယ်တွင် သင့်အသက်မွေးဝမ်းကျောင်းကို တည်ဆောက်ရန် အလွန်ကောင်းမွန်သော နည်းလမ်းတစ်ခုဖြစ်သည်။

ပံ့ပိုးမှုအများစုတွင် Contributor License Agreement ကို သဘောတူရန် လိုအပ်ပါသည် (CLA) ဖြစ်ပြီး၊ သင့်ပံ့ပိုးမှုကို အသုံးပြုခွင့်များ ပေးအပ်ရန် သင့်တွင် အခွင့်အရေးရှိကြောင်းနှင့် ထိုသို့ အမှန်တကယ် ခွင့်ပြုကြောင်း ကြေညာခြင်းဖြစ်သည်။ အသေးစိတ်အတွက် [ပံ့ပိုးသူလိုင်စင် သဘောတူညီချက်ဆိုင်ရာ CLA ဝဘ်ဆိုက်](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

အရေးကြီးသည်- ဤ repo ရှိ စာသားများကို ဘာသာပြန်သည့်အခါ စက်ဘာသာပြန်ကို အသုံးမပြုပါနှင့်။ ဘာသာပြန်ချက်များကို အသိုင်းအဝိုင်းမှ စစ်ဆေးမည်ဖြစ်သောကြောင့် သင်ကျွမ်းကျင်သော ဘာသာစကားများအတွက်သာ ဘာသာပြန်ရန် စေတနာ့ဝန်ထမ်းပါ။

သင် pull request တင်သွင်းသည့်အခါ CLA-bot သည် CLA ပေးရန် လိုအပ်ခြင်း ရှိမရှိကို အလိုအလျောက် ဆုံးဖြတ်ပြီး PR ကို သင့်လျော်သလို အမှတ်အသားပြုပါမည် ((ဥပမာ၊ label သို့မဟုတ် comment))။ Bot ပေးထားသော ညွှန်ကြားချက်များကိုသာ လိုက်နာပါ။ ကျွန်ုပ်တို့၏ CLA ကို အသုံးပြုသည့် repository အားလုံးအတွက် ဤအဆင့်ကို တစ်ကြိမ်သာ လုပ်ဆောင်ရန် လိုအပ်ပါမည်။

ဤပရောဂျက်သည် [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)ကို လက်ခံကျင့်သုံးထားပါသည်။ ပိုမိုသိရှိရန် Code of Conduct FAQ ကို ဖတ်ရှုပါ သို့မဟုတ် [opencode သို့ အီးမေးလ်ပို့ပါ](mailto:opencode@microsoft.com) နောက်ထပ် မေးခွန်းများ သို့မဟုတ် မှတ်ချက်များရှိပါက။

## စတင်ကြပါစို့

ဤသင်တန်းကို ပြီးမြောက်ရန် လိုအပ်သော အဆင့်များကို သင်ပြီးစီးသွားပြီဖြစ်သည့်အတွက် ယခု [Generative AI နှင့် LLM များအကြောင်း မိတ်ဆက်ခြင်းဖြင့် စတင်ကြပါစို့](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->