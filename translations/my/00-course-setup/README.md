# ဤသင်တန်းကို စတင်လေ့လာခြင်း

ဤသင်တန်းကို စတင်လေ့လာပြီး Generative AI ဖြင့် တည်ဆောက်ရန် သင်စိတ်အားတက်ကြွလာသည့်အရာများကို မြင်တွေ့ရမည်ကို ကျွန်ုပ်တို့ အလွန်စိတ်လှုပ်ရှားမိပါသည်!

သင်အောင်မြင်စွာ လေ့လာနိုင်ရန်အတွက် ဤစာမျက်နှာတွင် စနစ်ထည့်သွင်းရန် အဆင့်များ၊ နည်းပညာဆိုင်ရာ လိုအပ်ချက်များနှင့် အကူအညီလိုအပ်ပါက ရယူနိုင်သည့်နေရာများကို ဖော်ပြထားပါသည်။

## စနစ်ထည့်သွင်းရန် အဆင့်များ

ဤသင်တန်းကို စတင်လေ့လာရန် အောက်ပါအဆင့်များကို ပြီးမြောက်ရန် လိုအပ်ပါသည်။

ပထမဦးစွာ သင့် **မော်ဒယ်** ကို မည်သည့်နေရာတွင် လည်ပတ်မည်ကို ရွေးချယ်ပါ။ သင့်လက်ပ်တော့ပေါ်တွင် Python ကို လည်ပတ်ခြင်းသည် သင်ခန်းစာကို အော့ဖ်လိုင်းဖြစ်စေသည်ဟု
အလိုအလျောက် မဆိုလိုပါ။ Cloud နမူနာများသည် သတ်မှတ်ထားသော
ဝန်ဆောင်မှုပေးသူထံ တောင်းဆိုမှုများကို ပေးပို့နေဆဲဖြစ်သည်။ မော်ဒယ်တစ်ခုကို ရွေးချယ်ခြင်း သို့မဟုတ် ဖြန့်ချိခြင်းအတွက် ငွေပေးချေခြင်းမပြုမီ [ဝန်ဆောင်မှုပေးသူနှင့် lifecycle လမ်းညွှန်](./03-providers.md?WT.mc_id=academic-105485-koreyst)
ကို စစ်ဆေးပါ။

| သင့်ရည်မှန်းချက် | စတင်ရန် |
| --- | --- |
| Microsoft Foundry cloud မော်ဒယ်များကို အသုံးပြုရန် | လိုက်နာပါ— [cloud ဝန်ဆောင်မှုပေးသူ စနစ်ထည့်သွင်းနည်း](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal)။ မော်ဒယ်တစ်ခုစီအတွက် deployment တစ်ခု၊ ခွင့်ပြုထားသော အထောက်အထားစိစစ်နည်းတစ်ခုနှင့် lifecycle စစ်ဆေးမှုတစ်ခု လိုအပ်ပါသည်။ |
| API key များကို ပိတ်ထားသော Foundry resource ကို အသုံးပြုရန် | အသုံးပြုပါ— [keyless Lesson 06 Python နမူနာ](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) သို့မဟုတ် Lesson 17 ၏ ကိုယ်ပိုင်စနစ်ထည့်သွင်းမှုကို အသုံးပြုပါ။ အခြား key အသုံးပြုသော နမူနာများကို ပြုပြင်ပြောင်းလဲရန် လိုအပ်ပါသည်။ CLI တွင် sign-in ဝင်ရုံဖြင့် ၎င်းတို့၏ အထောက်အထားစိစစ်နည်း မပြောင်းလဲပါ။ |
| ဒေါင်းလုဒ်လုပ်ထားသော မော်ဒယ်ကို ကိုယ်ပိုင်စက်တွင် စစ်ဆေးရန် | လိုက်နာပါ— [Foundry Local စာသားစစ်ဆေးမှု](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)။ ၎င်းသည် ရွေးချယ်နိုင်သော preview စစ်ဆေးမှုသာဖြစ်ပြီး ခြောက်လကြာ အတည်ပြုထားသော cloud lab များ၏ အစားထိုးတစ်ခု မဟုတ်ပါ။ Codespaces ပြင်ပတွင် စက်ပေါ်၌ တိုက်ရိုက်လည်ပတ်ပါ။ |

### 1. ဤ Repo ကို Fork လုပ်ပါ

[ဤ repo တစ်ခုလုံးကို Fork လုပ်ပြီး](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) မည်သည့်ကုဒ်ကိုမဆို ပြောင်းလဲနိုင်ကာ စိန်ခေါ်မှုများကို ပြီးမြောက်စေရန် သင့်ကိုယ်ပိုင် GitHub အကောင့်သို့ ထည့်ပါ။ ထို့အပြင် [ကြယ်ပွင့်ပေး (🌟) ဤ repo ကို](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) လည်း ပြုလုပ်နိုင်ပြီး ၎င်းနှင့် ဆက်စပ်သော repo များကို ပိုမိုလွယ်ကူစွာ ရှာဖွေနိုင်ပါသည်။

### 2. codespace တစ်ခု ဖန်တီးပါ

ကုဒ်ကို လည်ပတ်သည့်အခါ dependency ပြဿနာများ မဖြစ်စေရန် ဤသင်တန်းကို [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

တွင် လည်ပတ်ရန် အကြံပြုပါသည်။ သင့် fork ထဲတွင်— **Code -> Codespaces -> main ပေါ်တွင် အသစ်**

![codespace ဖန်တီးရန် ခလုတ်များကို ပြသထားသော dialog](../../../translated_images/my/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI နမူနာများအတွက် secret တစ်ခု ထည့်ပါ

1. ⚙️ ဂီယာသင်္ကေတ -> Command Pallete-> Codespaces : Manage user secret -> Secret အသစ်တစ်ခု ထည့်ပါ။
2. အမည် OPENAI_API_KEY, သင့် key ကို ကူးထည့်ပြီး Save ကိုနှိပ်ပါ။

အတွက် [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ဤ API key အဆင့်ကို ကျော်ပါ။ ၎င်း၏ Python နှင့် .NET နမူနာများသည် Foundry project ဖြင့် Microsoft Entra ID sign-in ကို အသုံးပြုသည်။ Python 3.12+ အပါအဝင် သင်ခန်းစာ၏ ကိုယ်ပိုင် dependency နှင့် environment စနစ်ထည့်သွင်းမှုကို လိုက်နာပါ (3.14.11 ကို အကြံပြုသည်) သို့မဟုတ် .NET 8 SDK နှင့် နောက်ပိုင်းဗားရှင်းများ။

### 3. နောက်တစ်ဆင့် ဘာလုပ်မလဲ။

| ကျွန်ုပ် လုပ်လိုသည်မှာ…          | သွားရန်…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Lesson 1 ကို စတင်ရန်      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| အော့ဖ်လိုင်း လုပ်ဆောင်ရန်        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM ဝန်ဆောင်မှုပေးသူကို စနစ်ထည့်သွင်းရန် | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| အခြားသင်ယူသူများနှင့် တွေ့ဆုံရန် | [ကျွန်ုပ်တို့၏ Discord သို့ ဝင်ရန်](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ပြဿနာဖြေရှင်းခြင်း


| လက္ခဏာ                                   | ဖြေရှင်းနည်း                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Container တည်ဆောက်မှု ရပ်နေသည် > 10 မိနစ်            | **Codespaces ➜ “Rebuild Container” ကိုနှိပ်ပါ”**                            |
| `python: command not found`               | Terminal မချိတ်ဆက်ပါ။ နှိပ်ပါ— **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI မှ            | မှားယွင်းနေသော / သက်တမ်းကုန်သွားသော `OPENAI_API_KEY`                                |
| VS Code တွင် “Dev container mounting…” ဟုပြနေသည်   | ဘရောက်ဆာတဘ်ကို ပြန်ဖွင့်ပါ—တစ်ခါတစ်ရံ Codespaces ချိတ်ဆက်မှု ပြတ်သွားတတ်သည်။   |
| Notebook kernel မရှိပါ                   | Notebook မီနူး ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix အခြေပြု စနစ်များ—

   ```bash
   touch .env
   ```

   Windows—

   ```cmd
   echo . > .env
   ```

3. **ပြင်ဆင်ပါ— `.env` ဖိုင်**: ဖိုင်ကို ဖွင့်ပါ `.env` စာသားတည်းဖြတ်သည့် ပရိုဂရမ်တွင် (ဥပမာ VS Code၊ Notepad++ သို့မဟုတ် အခြား မည်သည့်တည်းဖြတ်ပရိုဂရမ်မဆို)။ နေရာလွတ်အမှတ်အသားများကို သင့် Microsoft Foundry Models endpoint နှင့် key အစစ်များဖြင့် အစားထိုးကာ အောက်ပါစာကြောင်းများကို ဖိုင်ထဲသို့ ထည့်ပါ (ရယူနည်းကို ကြည့်ပါ [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) ဤအရာများ):

   > **မှတ်ချက်:** အသုံးပြုပါ— [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) လက်ခံဝန်ဆောင်မှုပေးထားသော မော်ဒယ်များအတွက်။ [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) သည် မော်ဒယ် API key များအစား Microsoft Entra ID ကို အသုံးပြုသည်။ ၎င်းသင်ခန်းစာအတွင်းရှိ စနစ်ထည့်သွင်းမှုကို လိုက်နာပါ။

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ဖိုင်ကို သိမ်းဆည်းပါ**: ပြောင်းလဲမှုများကို သိမ်းဆည်းပြီး စာသားတည်းဖြတ်ပရိုဂရမ်ကို ပိတ်ပါ။

5. **ထည့်သွင်းပါ `python-dotenv`**: မထည့်သွင်းရသေးပါက `python-dotenv` ပတ်ကေ့ချ်ကို ထည့်သွင်းရန် လိုအပ်ပါမည်။ ၎င်းသည် environment variable များကို `.env` ဖိုင်မှ Python အက်ပလီကေးရှင်းထဲသို့ တင်ပေးသည်။ အောက်ပါအတိုင်း ထည့်သွင်းနိုင်သည်— `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **သင့် Python Script ထဲတွင် Environment Variable များကို တင်ပါ**: သင့် Python script ထဲတွင် `python-dotenv` ပတ်ကေ့ချ်ကို အသုံးပြုပြီး `.env` ဖိုင်မှ environment variable များကို တင်ပါ—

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

ဒါပါပဲ! သင်သည် `.env` ဖိုင်တစ်ခုကို အောင်မြင်စွာ ဖန်တီးပြီး Microsoft Foundry Models အထောက်အထားများကို ထည့်ကာ Python အက်ပလီကေးရှင်းထဲသို့ တင်ပြီးဖြစ်ပါသည်။

## သင့်ကွန်ပျူတာတွင် စက်တွင်း၌ မည်သို့ လည်ပတ်မည်

Python နမူနာများကို စက်တွင်း၌ လည်ပတ်ရန် [Python 3.14.11 ကို ထည့်သွင်းပါ](https://www.python.org/downloads/release/python-31411/) နှင့် [စက်တွင်း စနစ်ထည့်သွင်းမှု လမ်းညွှန်](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)ကို လိုက်နာပါ။ ဤသင်တန်းအတွက် Python 3.12 သည် အနည်းဆုံးလိုအပ်ချက်ဖြစ်သည်။ Lesson 17 တွင် ကိုယ်ပိုင် dependency များရှိပြီး ၎င်း၏ .NET အစားထိုးရွေးချယ်မှုအတွက် .NET 8 SDK သို့မဟုတ် နောက်ပိုင်းဗားရှင်း လိုအပ်သည်။

ထို့နောက် repository ကို အသုံးပြုရန် ၎င်းကို clone လုပ်ရပါမည်—

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

အားလုံးကို စစ်ဆေးထုတ်ယူပြီးသည်နှင့် စတင်နိုင်ပါပြီ!

## ရွေးချယ်နိုင်သော အဆင့်များ

### Miniconda ကို ထည့်သွင်းခြင်း

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ကို ထည့်သွင်းရန်အတွက် ပေါ့ပါးသော installer တစ်ခုဖြစ်သည် [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)၊ Python နှင့် ပတ်ကေ့ချ်အနည်းငယ်ကိုလည်း ထည့်သွင်းပေးသည်။
Conda ကိုယ်တိုင်သည် ပတ်ကေ့ချ်မန်နေဂျာတစ်ခုဖြစ်ပြီး မတူညီသော Python [**virtual environment များ**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) နှင့် ပတ်ကေ့ချ်များအကြား စနစ်ထည့်သွင်းခြင်းနှင့် ပြောင်းလဲအသုံးပြုခြင်းကို လွယ်ကူစေသည်။ ထို့အပြင် `pip`.

မှတစ်ဆင့် မရရှိနိုင်သော ပတ်ကေ့ချ်များကို ထည့်သွင်းရာတွင်လည်း အသုံးဝင်သည်။ သတ်မှတ်ရန် [MiniConda တပ်ဆင်မှု လမ်းညွှန်](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ကို လိုက်နာနိုင်ပါသည်။

Miniconda ထည့်သွင်းပြီးပါက [repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ကို မလုပ်ရသေးလျှင် clone လုပ်ရန် လိုအပ်ပါသည်။)

ပေးထားသော `.devcontainer/environment.yml` ဖိုင်ကို အသုံးပြုပါ။ ၎င်းသည် နောက်ဆုံးရရှိနိုင်သော Python
3.14 patch ကို Conda ၏ `defaults` channel မှ ရွေးချယ်ပေးသည်—

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda တွင် Python.org ထက် ထုတ်ဝေမှုများ နောက်ကျနိုင်သည်။ Python 3.14.11 ကို အတိအကျ အသုံးပြုရန်
ရှိ native Python ရွေးချယ်မှုကို [စက်တွင်း စနစ်ထည့်သွင်းမှု လမ်းညွှန်](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
တွင် လိုက်နာပါ။ ကိုယ်ပိုင်လိုအပ်ချက်ဖိုင်ရှိသော သင်ခန်းစာတစ်ခုအတွက် သီးခြား environment တစ်ခု ဖန်တီးပြီး
SDK အစုအဝေးများကို ရောမသုံးဘဲ ထိုလိုအပ်ချက်များကို ထည့်သွင်းပါ။

အဆိုပါအဆင့်များ ပြီးပါက အောက်ပါ command များကို သင့် command line/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

တွင် လည်ပတ်၍ Conda environment ကို ဖန်တီးနိုင်ပါသည်။ ပြဿနာတစ်စုံတစ်ရာရှိပါက [Conda environment များ လမ်းညွှန်](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ကို ကိုးကားပါ။

### Python ပံ့ပိုးမှု extension ဖြင့် Visual Studio Code ကို အသုံးပြုခြင်း

ဤသင်တန်းအတွက် [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) တည်းဖြတ်ပရိုဂရမ်တွင် [Python ပံ့ပိုးမှု extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ကို ထည့်သွင်းအသုံးပြုရန် အကြံပြုပါသည်။ သို့သော် ၎င်းသည် အကြံပြုချက်သာဖြစ်ပြီး မဖြစ်မနေ လိုအပ်ချက်မဟုတ်ပါ။

> **မှတ်ချက်**: သင်တန်း repository ကို VS Code တွင် ဖွင့်ပါက project ကို container အတွင်း စနစ်ထည့်သွင်းရန် ရွေးချယ်နိုင်ပါသည်။ အကြောင်းမှာ [အထူး `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) လမ်းညွှန်ဖိုင်တွဲသည် သင်တန်း repository အတွင်းရှိသောကြောင့် ဖြစ်သည်။ ဤအကြောင်းကို နောက်ပိုင်းတွင် ထပ်မံဖော်ပြပါမည်။

> **မှတ်ချက်**: VS Code တွင် လမ်းညွှန်ကို clone လုပ်ပြီး ဖွင့်လိုက်သည်နှင့် Python ပံ့ပိုးမှု extension တစ်ခု ထည့်သွင်းရန် အလိုအလျောက် အကြံပြုပါလိမ့်မည်။

> **မှတ်ချက်**: VS Code က repository ကို container ထဲတွင် ပြန်ဖွင့်ရန် အကြံပြုပါက စက်တွင်း၌ ထည့်သွင်းထားသော Python ဗားရှင်းကို အသုံးပြုရန် ဤတောင်းဆိုမှုကို ငြင်းပယ်ပါ။

### ဘရောက်ဆာတွင် Jupyter ကို အသုံးပြုခြင်း

project ကို [Jupyter environment](https://jupyter.org?WT.mc_id=academic-105485-koreyst) ကို သင့်ဘရောက်ဆာထဲတွင် တိုက်ရိုက်အသုံးပြု၍လည်း လုပ်ဆောင်နိုင်ပါသည်။ ပုံမှန် Jupyter နှင့် [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) နှစ်မျိုးစလုံးသည် အလိုအလျောက်ဖြည့်ပေးခြင်း၊ ကုဒ်အရောင်ပြခြင်း စသည့် လုပ်ဆောင်ချက်များပါဝင်သော သက်တောင့်သက်သာရှိသည့် ဖွံ့ဖြိုးရေးပတ်ဝန်းကျင်ကို ပေးစွမ်းသည်။

Jupyter ကို စက်တွင်း၌ စတင်ရန် terminal/command line သို့သွားပြီး သင်တန်းလမ်းညွှန်သို့ ဝင်ကာ အောက်ပါ command ကို လည်ပတ်ပါ—

```bash
jupyter notebook
```

သို့မဟုတ်

```bash
jupyterhub
```

ဤနည်းဖြင့် Jupyter instance တစ်ခု စတင်မည်ဖြစ်ပြီး ၎င်းကို ဝင်ရောက်အသုံးပြုရန် URL ကို command line ဝင်းဒိုးတွင် ပြသပါလိမ့်မည်။

URL ကို ဝင်ရောက်ပြီးသည်နှင့် သင်တန်းအကြောင်းအရာစာရင်းကို မြင်ရမည်ဖြစ်ပြီး မည်သည့် `*.ipynb` ဖိုင်ကိုမဆို ဖွင့်ကြည့်နိုင်ပါသည်။ ဥပမာ— `08-building-search-applications/python/oai-solution.ipynb`.

### container တစ်ခုတွင် လည်ပတ်ခြင်း

သင့်ကွန်ပျူတာ သို့မဟုတ် Codespace တွင် အားလုံးကို စနစ်ထည့်သွင်းခြင်း၏ အခြားနည်းလမ်းမှာ [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)တစ်ခုကို အသုံးပြုခြင်းဖြစ်သည်။ အထူး `.devcontainer` ဖိုင်တွဲကြောင့် VS Code သည် project ကို container အတွင်း စနစ်ထည့်သွင်းနိုင်သည်။ Codespaces ပြင်ပတွင် Docker ကို ထည့်သွင်းရန် လိုအပ်ပြီး ရိုးရိုးသားသားပြောရလျှင် အလုပ်အနည်းငယ်ရှိသဖြင့် container များနှင့် အလုပ်လုပ်ဖူးသူများကိုသာ ဤနည်းလမ်းကို အကြံပြုပါသည်။

GitHub Codespaces ကို အသုံးပြုသည့်အခါ API key များကို လုံခြုံစေရန် အကောင်းဆုံးနည်းလမ်းများထဲမှ တစ်ခုမှာ Codespace Secrets ကို အသုံးပြုခြင်းဖြစ်သည်။ ပိုမိုလေ့လာရန် [Codespaces secrets စီမံခန့်ခွဲမှု](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) လမ်းညွှန်ကို လိုက်နာပါ။


## သင်ခန်းစာများနှင့် နည်းပညာဆိုင်ရာ လိုအပ်ချက်များ

ဤသင်တန်းတွင် Generative AI အယူအဆများကို ရှင်းပြသော “Learn” သင်ခန်းစာများနှင့် လက်တွေ့ကုဒ်နမူနာများပါဝင်သော “Build” သင်ခန်းစာများရှိပြီး ဖြစ်နိုင်သည့်နေရာများတွင် **Python** နှင့် **TypeScript** နှစ်မျိုးလုံးကို အသုံးပြုထားပါသည်။

ကုဒ်ရေးသားရသော သင်ခန်းစာအများအပြားတွင် Microsoft Foundry ရှိ Azure OpenAI ကို အသုံးပြုထားသည်။ သင်သည် Azure
subscription တစ်ခု၊ အသုံးပြုခွင့်ရှိသော မော်ဒယ် deployment တစ်ခုနှင့် ထိုနမူနာက ပံ့ပိုးသည့် အထောက်အထားစိစစ်နည်းတစ်ခု လိုအပ်ပါသည်။
မော်ဒယ်အသုံးပြုခွင့်၊ ဒေသ၊ quota နှင့် lifecycle တို့သည် ကွဲပြားနိုင်ပါသည်။
[ဝန်ဆောင်မှုပေးသူ စနစ်ထည့်သွင်းနည်း](./03-providers.md?WT.mc_id=academic-105485-koreyst) ကို လိုက်နာပြီး
resource တိုင်းတွင် API key များကို အသုံးပြုခွင့်ရှိသည် သို့မဟုတ် catalog ရှိ မော်ဒယ်တိုင်းကို ဖြန့်ချိနိုင်သည်ဟု မယူဆပါနှင့်။

ကုဒ်ရေးသားရသော သင်ခန်းစာတစ်ခုစီတွင် `README.md` ဖိုင်တစ်ခုလည်း ပါဝင်ပြီး မည်သည့်အရာကိုမျှ လည်ပတ်စရာမလိုဘဲ ကုဒ်နှင့် ရလဒ်များကို ကြည့်ရှုနိုင်ပါသည်။

## Azure OpenAI Service ကို ပထမဆုံးအကြိမ် အသုံးပြုခြင်း

Azure OpenAI service ကို ပထမဆုံးအကြိမ် အသုံးပြုခြင်းဖြစ်ပါက အောက်ပါလမ်းညွှန်ကို လိုက်နာ၍ [Azure OpenAI Service resource တစ်ခု ဖန်တီးပြီး ဖြန့်ချိပါ။](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API ကို ပထမဆုံးအကြိမ် အသုံးပြုခြင်း

OpenAI API ကို ပထမဆုံးအကြိမ် အသုံးပြုခြင်းဖြစ်ပါက အောက်ပါလမ်းညွှန်ကို လိုက်နာ၍ [Interface ကို ဖန်တီးပြီး အသုံးပြုပါ။](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## အခြားသင်ယူသူများနှင့် တွေ့ဆုံပါ

ကျွန်ုပ်တို့၏ တရားဝင် [AI Community Discord ဆာဗာ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) တွင် အခြားသင်ယူသူများနှင့် တွေ့ဆုံရန် ချန်နယ်များ ဖန်တီးထားပါသည်။ တူညီသောစိတ်ကူးရှိသည့် စွန့်ဦးတီထွင်သူများ၊ တည်ဆောက်သူများ၊ ကျောင်းသားများနှင့် Generative AI နယ်ပယ်တွင် တိုးတက်လိုသူ မည်သူမဆိုနှင့် ချိတ်ဆက်ရန် အလွန်ကောင်းသော နည်းလမ်းဖြစ်သည်။

[![Discord ချန်နယ်သို့ ဝင်ပါ](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

သင်ယူသူများကို ကူညီပေးရန် project အဖွဲ့လည်း ဤ Discord ဆာဗာတွင် ရှိနေပါမည်။

## ပါဝင်ကူညီပါ

ဤသင်တန်းသည် open-source အစီအစဉ်တစ်ခုဖြစ်သည်။ တိုးတက်အောင်လုပ်နိုင်သည့် နေရာများ သို့မဟုတ် ပြဿနာများကို တွေ့ရှိပါက [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) တစ်ခု ဖန်တီးပါ သို့မဟုတ် [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

တစ်ခု ဖွင့်ပါ။ Project အဖွဲ့သည် ပံ့ပိုးကူညီမှုအားလုံးကို စောင့်ကြည့်ပါမည်။ Open source တွင် ပါဝင်ကူညီခြင်းသည် Generative AI နယ်ပယ်တွင် သင့်အသက်မွေးဝမ်းကြောင်းကို တည်ဆောက်ရန် အံ့ဩဖွယ်နည်းလမ်းတစ်ခုဖြစ်သည်။

ပံ့ပိုးမှုများစွာအတွက် Contributor License Agreement ကို သဘောတူရန် လိုအပ်သည် (CLA) ဖြင့် သင့်ပံ့ပိုးမှုကို အသုံးပြုရန် အခွင့်အရေးရှိကြောင်းနှင့် အဆိုပါအခွင့်အရေးများကို ကျွန်ုပ်တို့အား အမှန်တကယ် ပေးအပ်ကြောင်း ကြေညာရပါသည်။ အသေးစိတ်အတွက် [CLA၊ Contributor License Agreement ဝက်ဘ်ဆိုက်](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

အရေးကြီးသည်—ဤ repo ရှိ စာသားများကို ဘာသာပြန်သည့်အခါ စက်ဘာသာပြန်ကို မသုံးပါနှင့်။ ဘာသာပြန်ချက်များကို အသိုင်းအဝိုင်းက စစ်ဆေးမည်ဖြစ်သောကြောင့် သင်ကျွမ်းကျင်သော ဘာသာစကားများအတွက်သာ ဘာသာပြန်ရန် စေတနာ့ဝန်ထမ်းပါ။

Pull Request တင်သွင်းသည့်အခါ CLA လိုအပ်မလို CLA-bot က အလိုအလျောက် ဆုံးဖြတ်ပြီး PR ကို သင့်လျော်သလို အမှတ်အသားပြုပါလိမ့်မည် (ဥပမာ၊ label သို့မဟုတ် comment)။ Bot က ပေးသော ညွှန်ကြားချက်များကိုသာ လိုက်နာပါ။ ကျွန်ုပ်တို့၏ CLA ကို အသုံးပြုသည့် repository အားလုံးအတွက် ဤလုပ်ငန်းစဉ်ကို တစ်ကြိမ်သာ လုပ်ဆောင်ရန် လိုအပ်ပါသည်။

ဤ project သည် [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)ကို လက်ခံကျင့်သုံးထားပါသည်။ ပိုမိုသိရှိရန် Code of Conduct FAQ ကို ဖတ်ပါ သို့မဟုတ် [Email opencode](mailto:opencode@microsoft.com) သို့ ဆက်သွယ်ပြီး မေးခွန်းများ သို့မဟုတ် မှတ်ချက်များကို ပေးပို့ပါ။

## စတင်ကြပါစို့

ဤသင်တန်းကို ပြီးမြောက်ရန် လိုအပ်သော အဆင့်များကို ယခု သင်ပြီးစီးသွားပြီဖြစ်သဖြင့်၊ အောက်ပါအကြောင်းအရာကို မိတ်ဆက်လေ့လာခြင်းဖြင့် စတင်ကြပါစို့— [Generative AI နှင့် LLM များ](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->