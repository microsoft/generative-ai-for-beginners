# စက်တွင်းတပ်ဆင်ခြင်း 🖥️

**အရာအားလုံးကို ကိုယ့်လက်ပ်တော့ပေါ်မှာပဲ လုပ်ဆောင်လိုပါက ဤလမ်းညွှန်ကို အသုံးပြုပါ.**   
ရွေးချယ်စရာ နှစ်ခုရှိသည်- **(A) မူရင်း Python + virtual-env** သို့မဟုတ် **(B) Docker ပါသော VS Code Dev Container**.  
ပိုလွယ်သည်ဟု ထင်ရသည့်နည်းလမ်းကို ရွေးပါ—နှစ်ခုစလုံးက သင်ခန်းစာများဆီသို့ တူညီစွာ ပို့ဆောင်ပေးသည်။

## ၁။ ကြိုတင်လိုအပ်ချက်များ

| ကိရိယာ               | ဗားရှင်း / မှတ်ချက်များ                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) အကြံပြုထားသည်၊ အနည်းဆုံး Python 3.12 လိုအပ်သည် |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) သင်ခန်းစာ ၆-၉ နှင့် ၁၁ ရှိ TypeScript နမူနာများအတွက် |
| **Git**            | နောက်ဆုံးထွက် (Xcode နှင့်အတူ ပါဝင်သည် / Windows အတွက် Git / Linux ပက်ကေ့ဂျ်မန်နေဂျာ)                   |
| **VS Code**        | ရွေးချယ်နိုင်သော်လည်း အကြံပြုထားသည် <https://code.visualstudio.com>                             |
| **Docker Desktop** | *သာ* ရွေးချယ်စရာ B အတွက်။ အခမဲ့ထည့်သွင်းနိုင်သည်- <https://docs.docker.com/desktop/>                |

> 💡 **အကြံပြုချက်** – Terminal တွင် ကိရိယာများကို စစ်ဆေးပါ-  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript နမူနာများအတွက် ထည့်သွင်းမှုများကို မတပ်ဆင်မီ `node --version` ကို စစ်ဆေးပါ။ နမူနာလမ်းညွှန်တစ်ခုစီတွင် `npm ci`, `npm run build`ကို လုပ်ဆောင်ပြီး `npm start`ကို လုပ်ဆောင်ပါ။ ပါဝင်ပြီးသား TypeScript 5 compiler ကို ထားရှိပါ- နမူနာများတွင် `ts-node`ကို အသုံးပြုထားပြီး TypeScript 7 တွင် မပံ့ပိုးသော compiler API လိုအပ်သည်။

Python 3.14 အတွက် Python ပရောဂျက်က ချို့ယွင်းချက်ပြင်ဆင်မှုများနှင့် လုံခြုံရေးပြင်ဆင်မှုများကို ပံ့ပိုးပေးသည်။ Python
3.12 နှင့် 3.13 တို့အတွက်လည်း လုံခြုံရေးပြင်ဆင်မှုများကို ဆက်လက်ပံ့ပိုးပေးသော်လည်း၊ ပတ်ဝန်းကျင်အသစ်တစ်ခုအတွက် အကြံပြုထားသော စတင်ဗားရှင်းများ မဟုတ်ပါ။
ကို ကြည့်ပါ [Python ဗားရှင်းအခြေအနေ](https://devguide.python.org/versions/)
interpreter ရွေးချယ်ရာတွင်။

ပိုသစ်သော Python ဗားရှင်းတိုင်းတွင် သင်ခန်းစာအားလုံးအတွက် ပက်ကေ့ဂျ်များ ရှိမည်ဟု မယူဆဘဲ အကြံပြုထားသော ဗားရှင်းဖြင့် စတင်ပါ။
အထူးသဖြင့် သင်ခန်းစာ ၂၀ တွင် အသုံးပြုသော FAISS စာကြည့်တိုက်သည်
သင့် Python ဗားရှင်းနှင့် လည်ပတ်မှုစနစ်အတွက် တည်ဆောက်ထားသောဗားရှင်း လိုအပ်သည်။

## ၂။ ရွေးချယ်စရာ A – မူရင်း Python (အမြန်ဆုံး)

### အဆင့် ၁။ ဤ repo ကို Clone လုပ်ပါ

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### အဆင့် ၂။ virtual environment တစ်ခု ဖန်တီးပြီး အသက်သွင်းပါ

ပထမဦးစွာ `python --version` ကို လုပ်ဆောင်ပြီး သင့် terminal က ဘယ် interpreter ကို အသုံးပြုနေသည်ကို စစ်ဆေးပါ။
ရှိပြီးသား environment တစ်ခုကို အဆင့်မြှင့်နေပါက အဟောင်းကို ကူးယူမည့်အစား
Python တပ်ဆင်မှုအသစ်ဖြင့် environment အသစ်တစ်ခု ဖန်တီးပါ။ Virtual environment သည်
ဤသင်တန်း၏ ပက်ကေ့ဂျ်များကို အခြားပရောဂျက်များနှင့် သီးခြားထားပေးသည်။

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Prompt သည် ယခု (.venv)ဖြင့် စတင်သင့်သည်—ဆိုလိုသည်မှာ env အတွင်း ရောက်နေပြီဖြစ်သည်။

### အဆင့် ၃။ မှီခိုပက်ကေ့ဂျ်များကို ထည့်သွင်းပါ

```bash
python -m pip install -r requirements.txt
python -m pip check
```

သင်ခန်းစာတစ်ခုတွင် သီးသန့် `requirements.txt`ရှိပါက ထိုသင်ခန်းစာအတွက် သီးခြား virtual environment တစ်ခု ဖန်တီးပြီး
ထိုဖိုင်ကို အသုံးပြု၍ ထည့်သွင်းပါ။ ၎င်းက SDK ဗားရှင်းများကို တစ်စုတစ်စည်းတည်း ထားပေးသည်။
ဥပမာ၊ သင်ခန်းစာ ၁၇ တွင် သီးခြားသတ်မှတ်ထားသော Agent Framework အစုအဝေးကို အသုံးပြုသည်။

သို့ သွား၍ အပိုင်း ၃ တွင် [API keys](#3-add-your-api-keys)

## ၂။ ရွေးချယ်စရာ B – VS Code Dev Container (Docker)

ဤ repository နှင့် သင်တန်းကို [development container](https://containers.dev?WT.mc_id=academic-105485-koreyst) ဖြင့် ပြင်ဆင်ထားပြီး Universal image ၏ .NET၊ Node.js နှင့် Java ကိရိယာများကို ထိန်းသိမ်းကာ Python 3.14.11 ကို ရွေးချယ်အသုံးပြုသည်။ ဖွဲ့စည်းပုံသတ်မှတ်ချက်များကို `.devcontainer/devcontainer.json`တွင် တွေ့နိုင်သည်။ Notebook တစ်ခုဖွင့်သည့်အခါ **Python (GenAI course)** kernel ကို ရွေးပါ။

>**ဤနည်းလမ်းကို ဘာကြောင့် ရွေးသင့်သလဲ?**
>Codespaces နှင့် တူညီသောပတ်ဝန်းကျင်ဖြစ်ပြီး dependency များ ကွဲလွဲမှုမရှိပါ။

### အဆင့် ၀။ အပိုဆောင်းအရာများကို ထည့်သွင်းပါ

Docker Desktop – ```docker --version``` အလုပ်လုပ်ကြောင်း အတည်ပြုပါ။
VS Code Remote – Containers extension (ID: ms-vscode-remote.remote-containers).

### အဆင့် ၁။ repo ကို VS Code တွင် ဖွင့်ပါ

File ▸ Open Folder…  → generative-ai-for-beginners

VS Code က .devcontainer ကို သိရှိပြီး/ အချက်ပြစာတစ်ခု ပြသလာမည်။

### အဆင့် ၂။ Container ထဲတွင် ပြန်ဖွင့်ပါ

“Reopen in Container” ကို နှိပ်ပါ။ Python နှင့် သင်တန်းပက်ကေ့ဂျ်များ ထည့်သွင်းနေစဉ် ပထမဆုံး build လုပ်ခြင်းသည် မိနစ်အတော်ကြာနိုင်သည်။
Terminal prompt ပေါ်လာသောအခါ သင်သည် container အတွင်းသို့ ရောက်နေပါပြီ။

## ၂။ ရွေးချယ်စရာ C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) သည် [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)နှင့် Python, мөн ပက်ကေ့ဂျ်အချို့ကို ထည့်သွင်းရန်အတွက် ပေါ့ပါးသော installer ဖြစ်သည်။
Conda ကိုယ်တိုင်သည် မတူညီသော Python [**virtual environment**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) များနှင့် ပက်ကေ့ဂျ်များအကြား လွယ်ကူစွာ ပြင်ဆင်ပြီး ပြောင်းလဲနိုင်စေသော ပက်ကေ့ဂျ်မန်နေဂျာဖြစ်သည်။ ထို့အပြင် `pip`.

### အဆင့် ၀။ Miniconda ကို ထည့်သွင်းပါ

ကို လိုက်နာပြီး [MiniConda ထည့်သွင်းမှုလမ်းညွှန်](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) အတိုင်း ပြင်ဆင်ပါ။

```bash
conda --version
```

### အဆင့် ၁။ virtual environment တစ်ခု ဖန်တီးပါ

ပေးထားသော `.devcontainer/environment.yml` ဖိုင်ကို repository ၏ root မှ အသုံးပြုပါ။

### အဆင့် ၂။ သင့် environment ဖိုင်ကို ဖြည့်စွက်ပါ

ဤဖိုင်က Conda ၏ `defaults`
channel တွင် ရရှိနိုင်သော နောက်ဆုံး Python 3.14 patch ဗားရှင်းကို ရွေးချယ်သည်။ Conda ပက်ကေ့ဂျ်များသည် Python.org ထုတ်ဝေမှုထက် နောက်ကျမှ ရောက်လာနိုင်သည်။ Python 3.14.11 interpreter ကို ချက်ချင်းတိတိကျကျ လိုအပ်ပါက
ရွေးချယ်စရာ A ကို အသုံးပြုပါ။

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### အဆင့် ၃။ သင်၏ Conda environment ကို ဖန်တီးပါ

အောက်ပါ command များကို သင့် command line/terminal

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

ကို ကြည့်ပါ [Conda environments လမ်းညွှန်](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ပြဿနာတစ်စုံတစ်ရာ ကြုံတွေ့ပါက။

## ၂။ ရွေးချယ်စရာ D – Classic Jupyter / Jupyter Lab (သင့် browser တွင်)

> **ဤနည်းလမ်းသည် ဘယ်သူတွေအတွက်လဲ?**  
> Classic Jupyter မျက်နှာပြင်ကို နှစ်သက်သူများ သို့မဟုတ် VS Code မသုံးဘဲ notebook များကို လုပ်ဆောင်လိုသူများအတွက် ဖြစ်သည်။  

### အဆင့် ၁။ Jupyter ထည့်သွင်းထားကြောင်း သေချာပါစေ

Jupyter ကို စက်တွင်းတွင် စတင်ရန် terminal သို့/သွားပါ၊ သင်တန်းလမ်းညွှန်သို့ ဝင်ပြီး အောက်ပါအတိုင်း လုပ်ဆောင်ပါ-

```bash
jupyter notebook
```

သို့မဟုတ်

```bash
jupyterhub
```

၎င်းက Jupyter instance တစ်ခုကို စတင်ပေးမည်ဖြစ်ပြီး ၎င်းကို ဝင်ရောက်အသုံးပြုရန် URL ကို command line ဝင်းဒိုးတွင် ပြသပေးမည်။

URL သို့ ဝင်ရောက်ပြီးနောက် သင်တန်း၏ အကြမ်းဖျင်းအစီအစဉ်ကို မြင်ရပြီး မည်သည့် `*.ipynb` ဖိုင်ကိုမဆို ဖွင့်ကြည့်နိုင်ပါသည်။ ဥပမာ၊ `08-building-search-applications/python/oai-solution.ipynb`.

## ၃။ သင့် API Keys များကို ထည့်ပါ

မည်သည့်အက်ပ်အမျိုးအစားကိုမဆို တည်ဆောက်ရာတွင် API keys များကို လုံခြုံစိတ်ချစွာ ထိန်းသိမ်းရန် အရေးကြီးသည်။ API keys များကို သင့်ကုဒ်ထဲတွင် တိုက်ရိုက်သိမ်းဆည်းခြင်းကို မပြုလုပ်ရန် အကြံပြုပါသည်။ ထိုအချက်အလက်များကို အများမြင်နိုင်သော repository တစ်ခုသို့ commit လုပ်ခြင်းသည် လုံခြုံရေးပြဿနာများနှင့် မလိုလားအပ်သော ကုန်ကျစရိတ်များကို ဖြစ်စေနိုင်သည်။
ဤနေရာတွင် `.env` ဖိုင်တစ်ခု ဖန်တီးပြီး Microsoft Foundry Models အထောက်အထားများ ထည့်သွင်းနည်းကို အဆင့်ဆင့် လမ်းညွှန်ထားသည်-

> **မှတ်ချက်:** ဤလမ်းညွှန်တွင် [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [ကို အသုံးပြုထားသည်။](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) သင်ခန်းစာ ၁၇ တွင် အနည်းဆုံးလိုအပ်သော Python ဗားရှင်းတူညီပြီး model API keys များအစား Microsoft Entra ID authentication ကို အသုံးပြုသည်။ ထိုသင်ခန်းစာအတွက် သီးခြားသတ်မှတ်ထားသော ပြင်ဆင်မှုအဆင့်များကို လိုက်နာပါ။ အင်တာနက်မချိတ်ဆက်ဘဲ အပြည့်အဝ လုပ်ဆောင်လိုပါသလား။ [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **သင့်ပရောဂျက်လမ်းညွှန်သို့ သွားပါ**: Terminal သို့မဟုတ် command prompt ကို ဖွင့်ပြီး `.env` ဖိုင်ကို ဖန်တီးလိုသည့် သင့်ပရောဂျက်၏ root လမ်းညွှန်သို့ သွားပါ။

   ```bash
   cd path/to/your/project
   ```

2. **ဖန်တီးပါ `.env` ဖိုင်**: နှစ်သက်ရာ စာသားတည်းဖြတ်ကိရိယာဖြင့် အမည်ပေးထားသော ဖိုင်အသစ်တစ်ခု ဖန်တီးပါ `.env`။ Command line ကို အသုံးပြုနေပါက `touch` (Unix အခြေပြုစနစ်များတွင်) သို့မဟုတ် `echo` (Windows တွင်):

   Unix အခြေပြုစနစ်များ-

   ```bash
   touch .env
   ```

   Windows-

   ```cmd
   echo . > .env
   ```

3. **ကို ပြင်ဆင်ပါ `.env` ဖိုင်**: ကို `.env` စာသားတည်းဖြတ်ကိရိယာဖြင့် ဖွင့်ပါ (ဥပမာ VS Code၊ Notepad++ သို့မဟုတ် အခြားမည်သည့်တည်းဖြတ်ကိရိယာမဆို)။ အောက်ပါစာကြောင်းများကို ဖိုင်ထဲသို့ ထည့်ပြီး နမူနာနေရာများကို သင့် Microsoft Foundry ပရောဂျက် endpoint နှင့် API key အစစ်များဖြင့် အစားထိုးပါ-

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ဖိုင်ကို သိမ်းဆည်းပါ**: ပြောင်းလဲမှုများကို သိမ်းဆည်းပြီး စာသားတည်းဖြတ်ကိရိယာကို ပိတ်ပါ။

5. **ထည့်သွင်းပါ `python-dotenv`**: မထည့်သွင်းရသေးပါက `python-dotenv` ပက်ကေ့ဂျ်ကို ထည့်သွင်းရန် လိုအပ်မည်ဖြစ်ပြီး ၎င်းသည် environment variable များကို `.env` ဖိုင်မှ သင့် Python အက်ပ်ထဲသို့ ထည့်သွင်းပေးသည်။ ၎င်းကို အသုံးပြုပြီး ထည့်သွင်းနိုင်သည် `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **သင့် Python Script တွင် Environment Variables များကို ဖတ်ယူပါ**: သင့် Python script တွင် `python-dotenv` ပက်ကေ့ဂျ်ကို အသုံးပြုပြီး `.env` ဖိုင်မှ environment variable များကို ဖတ်ယူပါ-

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

ဒါပါပဲ! သင်သည် အောင်မြင်စွာ ဖန်တီးပြီးပါပြီ `.env` ဖိုင်ကို ဖန်တီးခြင်း၊ Microsoft Foundry Models အထောက်အထားများ ထည့်သွင်းခြင်းနှင့် ၎င်းတို့ကို သင့် Python အက်ပ်ထဲသို့ ဖတ်ယူခြင်းတို့ ပြီးမြောက်ပါပြီ။

🔐 .env ကို commit မလုပ်ပါနှင့်—၎င်းကို .gitignore ထဲတွင် ထည့်သွင်းထားပြီးဖြစ်သည်။
Provider အပြည့်အစုံဆိုင်ရာ ညွှန်ကြားချက်များကို [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## ၄။ နောက်တစ်ဆင့် ဘာလုပ်မလဲ။

| ကျွန်ုပ် လုပ်လိုသည်မှာ…          | သွားရန်…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| သင်ခန်းစာ ၁ ကို စတင်ရန်      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM Provider ကို ပြင်ဆင်ရန် | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| အခြားသင်ယူသူများနှင့် တွေ့ဆုံရန် | [ကျွန်ုပ်တို့၏ Discord သို့ ဝင်ရောက်ရန်](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ၅။ ပြဿနာဖြေရှင်းခြင်း

| လက္ခဏာ                                   | ဖြေရှင်းနည်း                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python ကို PATH ထဲသို့ ထည့်ပါ သို့မဟုတ် ထည့်သွင်းပြီးနောက် terminal ကို ပြန်ဖွင့်ပါ            |
| `pip` wheels များ တည်ဆောက်၍မရပါ (Windows)       | `pip install --upgrade pip setuptools wheel` ထို့နောက် ထပ်ကြိုးစားပါ။        |
| `ModuleNotFoundError: dotenv`             | လုပ်ဆောင်ပါ `pip install -r requirements.txt` (env ကို ထည့်သွင်းမထားပါ).   |
| Docker build မအောင်မြင်ပါ *နေရာလွတ် မကျန်တော့ပါ*        | Docker Desktop ▸ *Settings* ▸ *Resources* → disk အရွယ်အစားကို တိုးပါ။ |
| VS Code က ပြန်ဖွင့်ရန် အမြဲတမ်း တောင်းဆိုနေသည်         | ရွေးချယ်စရာများကို နှစ်ခုစလုံး ဖွင့်ထားနိုင်သည်။ တစ်ခုကို ရွေးပါ (venv **သို့မဟုတ်** container)|
| OpenAI 401 / 429 အမှားများ                   | ကို စစ်ဆေးပါ `OPENAI_API_KEY` တန်ဖိုး / request rate limits များ။             |
| Conda က တောင်းဆိုထားသော Python ကို ရှာမတွေ့ပါ    | ရွေးချယ်ထားသော channel တွင် ရရှိနိုင်သည့် ဗားရှင်းများကို စစ်ဆေးပါ၊ သို့မဟုတ် Python.org ထုတ်ဝေမှုအတွက် ရွေးချယ်စရာ A ကို အသုံးပြုပါ။ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->