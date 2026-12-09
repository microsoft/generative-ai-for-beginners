# စက်တွင်းတွင် ပြင်ဆင်ခြင်း 🖥️

**အရာအားလုံးကို သင့်လက်ပ်တော့ပေါ်တွင်ပဲ လုပ်ဆောင်လိုပါက ဤလမ်းညွှန်ကို အသုံးပြုပါ.**   
နည်းလမ်းနှစ်ခု ရှိပါသည်။ **(A) စက်တွင်း Python + virtual-env** သို့မဟုတ် **(B) Docker ပါသော VS Code Dev Container**.  
သင့်အတွက် ပိုလွယ်မည့်နည်းလမ်းကို ရွေးပါ။ နှစ်ခုစလုံးသည် တူညီသော သင်ခန်းစာများသို့ ရောက်ရှိစေပါသည်။

## ၁။ ကြိုတင်လိုအပ်ချက်များ

| ကိရိယာ               | ဗားရှင်း / မှတ်ချက်များ                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (ဤနေရာမှ ရယူပါ <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) သင်ခန်းစာ ၆ မှ ၉ နှင့် ၁၁ ရှိ TypeScript နမူနာများအတွက် |
| **Git**            | နောက်ဆုံးထွက် (Xcode နှင့်အတူ ပါဝင်သည် / Git for Windows / Linux package manager)                   |
| **VS Code**        | မဖြစ်မနေ မလိုအပ်သော်လည်း အသုံးပြုရန် အကြံပြုပါသည် <https://code.visualstudio.com>                             |
| **Docker Desktop** | *ရွေးချယ်စရာ B* အတွက်သာ။ အခမဲ့ ထည့်သွင်းရန် - <https://docs.docker.com/desktop/>                |

> 💡 **အကြံပြုချက်** – ကိရိယာများကို terminal တွင် စစ်ဆေးပါ -  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript နမူနာများအတွက် dependency များ မထည့်သွင်းမီ `node --version` ကို စစ်ဆေးပါ။ နမူနာ directory တစ်ခုစီတွင် `npm ci`, `npm run build`၊ ထို့နောက် `npm start`ကို လုပ်ဆောင်ပါ။ ပါဝင်လာသော TypeScript 5 compiler ကို ဆက်ထားပါ။ နမူနာများသည် `ts-node`ကို အသုံးပြုပြီး ၎င်းအတွက် TypeScript 7 တွင် မပါဝင်သော compiler API လိုအပ်ပါသည်။

## ၂။ ရွေးချယ်စရာ A – စက်တွင်း Python (အမြန်ဆုံး)

### အဆင့် ၁ ဤ repo ကို clone လုပ်ပါ

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### အဆင့် ၂ virtual environment တစ်ခု ဖန်တီးပြီး အသက်သွင်းပါ

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ ယခု prompt သည် (.venv)ဖြင့် စတင်သင့်သည်။ ၎င်းသည် သင် environment အတွင်း ရောက်ရှိနေပြီဟု ဆိုလိုသည်။

### အဆင့် ၃ dependency များကို ထည့်သွင်းပါ

```bash
pip install -r requirements.txt
```

အပိုင်း ၃ ရှိ [API key များ](#3-add-your-api-keys)

## ၂။ ရွေးချယ်စရာ B – VS Code Dev Container (Docker)

ဤ repository နှင့် သင်တန်းကို Python3၊ .NET၊ Node.js နှင့် Java ဖွံ့ဖြိုးရေးတို့ကို ပံ့ပိုးနိုင်သော Universal runtime ပါသည့် [development container](https://containers.dev?WT.mc_id=academic-105485-koreyst) ဖြင့် ပြင်ဆင်ထားပါသည်။ သက်ဆိုင်ရာ configuration ကို ဤ repository ၏ root ရှိ `devcontainer.json` ဖိုင်တွင် သတ်မှတ်ထားပြီး ၎င်းသည် `.devcontainer/` ဖိုလ်ဒါအတွင်း ရှိပါသည်။

>**ဤနည်းလမ်းကို ဘာကြောင့် ရွေးသင့်သလဲ?**
>Codespaces နှင့် environment တူညီသောကြောင့် dependency များ ကွဲလွဲမှု မရှိပါ။

### အဆင့် ၀ အပိုလိုအပ်ချက်များကို ထည့်သွင်းပါ

Docker Desktop – ```docker --version``` အလုပ်လုပ်ကြောင်း စစ်ဆေးပါ။
VS Code Remote – Containers extension (ID: ms-vscode-remote.remote-containers).

### အဆင့် ၁ repo ကို VS Code တွင် ဖွင့်ပါ

File ▸ Open Folder… → generative-ai-for-beginners

VS Code က .devcontainer ကို တွေ့ရှိပြီး/ prompt တစ်ခု ပြသပါမည်။

### အဆင့် ၂ container တွင် ပြန်ဖွင့်ပါ

“Reopen in Container” ကို နှိပ်ပါ။ Docker က image ကို build လုပ်ပါမည် (ပထမအကြိမ်တွင် ၃ မိနစ်ခန့် ကြာမည်).
terminal prompt ပေါ်လာသောအခါ သင်သည် container အတွင်း ရောက်ရှိနေပြီဖြစ်သည်။

## ၂။ ရွေးချယ်စရာ C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) သည် [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)၊ Python နှင့် package အချို့ကို ထည့်သွင်းရန် ပေါ့ပါးသော installer တစ်ခု ဖြစ်သည်။
Conda ကိုယ်တိုင်က package manager တစ်ခုဖြစ်ပြီး မတူညီသော Python [**virtual environment များ**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) နှင့် package များကို ပြင်ဆင်ရန်နှင့် ၎င်းတို့အကြား ပြောင်းလဲရန် လွယ်ကူစေသည်။ ထို့အပြင် ဤနည်းလမ်းမှတစ်ဆင့် မရနိုင်သော package များကို ထည့်သွင်းရာတွင်လည်း အသုံးဝင်သည် - `pip`.

### အဆင့် ၀ Miniconda ကို ထည့်သွင်းပါ

ပြင်ဆင်ရန် [MiniConda ထည့်သွင်းနည်း လမ်းညွှန်](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ကို လိုက်နာပါ။

```bash
conda --version
```

### အဆင့် ၁ virtual environment တစ်ခု ဖန်တီးပါ

environment ဖိုင်အသစ်တစ်ခု ဖန်တီးပါ (*environment.yml*)။ Codespaces ကို အသုံးပြုပြီး လိုက်လုပ်နေပါက ၎င်းကို `.devcontainer` directory အတွင်း ဖန်တီးပါ။ ထို့ကြောင့် `.devcontainer/environment.yml`.

### အဆင့် ၂ environment ဖိုင်တွင် အချက်အလက် ဖြည့်ပါ

အောက်ပါ snippet ကို သင့်ဖိုင်တွင် ထည့်ပါ -  `environment.yml`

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

### အဆင့် ၃ သင်၏ Conda environment ကို ဖန်တီးပါ

အောက်ပါ command များကို command line/terminal တွင် လုပ်ဆောင်ပါ

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

ပြဿနာတစ်စုံတစ်ရာ ကြုံတွေ့ပါက [Conda environment များဆိုင်ရာ လမ်းညွှန်](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ကို ကိုးကားပါ။

## ၂။ ရွေးချယ်စရာ D – Classic Jupyter / Jupyter Lab (သင့် browser တွင်)

> **ဤနည်းလမ်းသည် မည်သူ့အတွက်လဲ?**  
> Classic Jupyter interface ကို နှစ်သက်သူ သို့မဟုတ် VS Code မပါဘဲ notebook များကို လုပ်ဆောင်လိုသူတိုင်းအတွက် ဖြစ်သည်။  

### အဆင့် ၁ Jupyter ထည့်သွင်းထားကြောင်း သေချာစေပါ

Jupyter ကို စက်တွင်းတွင် စတင်ရန် terminal/command line သို့ သွားပြီး သင်တန်း directory သို့ ရွှေ့ကာ အောက်ပါတို့ကို လုပ်ဆောင်ပါ -

```bash
jupyter notebook
```

သို့မဟုတ်

```bash
jupyterhub
```

၎င်းသည် Jupyter instance တစ်ခုကို စတင်မည်ဖြစ်ပြီး ၎င်းကို ဝင်ရောက်ရန် URL ကို command line window တွင် ပြသပါမည်။

URL သို့ ဝင်ရောက်ပြီးသည်နှင့် သင်တန်းအကြောင်းအရာ အကျဉ်းချုပ်ကို တွေ့ရပြီး မည်သည့် `*.ipynb` ဖိုင်သို့မဆို သွားနိုင်ပါမည်။ ဥပမာ - `08-building-search-applications/python/oai-solution.ipynb`.

## ၃။ သင်၏ API key များကို ထည့်ပါ

မည်သည့် application အမျိုးအစားကိုမဆို တည်ဆောက်ရာတွင် API key များကို လုံခြုံစွာ ထိန်းသိမ်းထားရန် အရေးကြီးသည်။ API key များကို သင့် code ထဲတွင် တိုက်ရိုက် မသိမ်းဆည်းရန် အကြံပြုပါသည်။ ထိုအချက်အလက်များကို အများသုံး repository တစ်ခုသို့ commit လုပ်ခြင်းသည် လုံခြုံရေးပြဿနာများ ဖြစ်စေနိုင်ပြီး မသမာသူတစ်ဦးက အသုံးပြုပါက မလိုလားအပ်သော ကုန်ကျစရိတ်များပင် ဖြစ်ပေါ်နိုင်သည်။
အောက်တွင် Python အတွက် `.env` ဖိုင်တစ်ခု ဖန်တီးပြီး သင်၏ Microsoft Foundry Models အထောက်အထားများကို ထည့်သွင်းနည်း အဆင့်ဆင့် လမ်းညွှန်ထားပါသည် -

> **မှတ်ချက်:** ဤလမ်းညွှန်သည် [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [သင်ခန်းစာ ၁၇](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) တွင် Python 3.11+ လိုအပ်ပြီး model API key များအစား Microsoft Entra ID authentication ကို အသုံးပြုပါသည်။ ၎င်းသင်ခန်းစာအတွင်းရှိ ပြင်ဆင်နည်းကို လိုက်နာပါ။ အင်တာနက်မလိုဘဲ အပြည့်အဝ လုပ်ဆောင်လိုပါသလား။ ဤနေရာတွင် ကြည့်ပါ - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **သင့် project directory သို့ သွားပါ**: terminal သို့မဟုတ် command prompt ကို ဖွင့်ပြီး `.env` ဖိုင် ဖန်တီးလိုသည့် သင့် project ၏ root directory သို့ သွားပါ။

   ```bash
   cd path/to/your/project
   ```

2. **ဖိုင်ကို `.env` ဖန်တီးပါ**: သင်နှစ်သက်ရာ text editor ကို အသုံးပြုပြီး ဤအမည်ဖြင့် ဖိုင်အသစ်တစ်ခု ဖန်တီးပါ - `.env`။ command line ကို အသုံးပြုနေပါက `touch` (Unix အခြေခံ စနစ်များတွင်) သို့မဟုတ် `echo` (Windows တွင်):

   Unix အခြေခံ စနစ်များ -

   ```bash
   touch .env
   ```

   Windows -

   ```cmd
   echo . > .env
   ```

3. **ဖိုင်ကို `.env` တည်းဖြတ်ပါ**: ဤ `.env` ဖိုင်ကို text editor ဖြင့် ဖွင့်ပါ (ဥပမာ VS Code၊ Notepad++ သို့မဟုတ် အခြား editor တစ်ခုခု)။ အောက်ပါစာကြောင်းများကို ဖိုင်တွင် ထည့်ပြီး နေရာပြစာသားများကို သင်၏ အမှန်တကယ် Microsoft Foundry project endpoint နှင့် API key တို့ဖြင့် အစားထိုးပါ -

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ဖိုင်ကို သိမ်းဆည်းပါ**: ပြောင်းလဲမှုများကို သိမ်းဆည်းပြီး text editor ကို ပိတ်ပါ။

5. **ဤ package ကို ထည့်သွင်းပါ - `python-dotenv`**: မထည့်သွင်းရသေးပါက environment variable များကို `python-dotenv` ဖိုင်မှ သင့် Python application ထဲသို့ ဖတ်ယူရန် `.env` package ကို ထည့်သွင်းရပါမည်။ ၎င်းကို ဤနည်းဖြင့် ထည့်သွင်းနိုင်ပါသည် - `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **သင့် Python script တွင် environment variable များကို ဖတ်ယူပါ**: သင့် Python script တွင် `python-dotenv` package ကို အသုံးပြုပြီး `.env` ဖိုင်မှ environment variable များကို ဖတ်ယူပါ -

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

ပြီးပါပြီ! သင်သည် `.env` ဖိုင်ကို အောင်မြင်စွာ ဖန်တီးပြီး Microsoft Foundry Models အထောက်အထားများကို ထည့်သွင်းကာ ၎င်းတို့ကို သင့် Python application ထဲသို့ ဖတ်ယူပြီးဖြစ်ပါသည်။

🔐 .env ကို မည်သည့်အခါမျှ commit မလုပ်ပါနှင့်။ ၎င်းကို .gitignore တွင် ထည့်ထားပြီးဖြစ်သည်။
provider အတွက် လမ်းညွှန်ချက်အပြည့်အစုံကို ဤနေရာတွင် ရှာနိုင်ပါသည် - [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## ၄။ နောက်တစ်ဆင့် ဘာလုပ်မလဲ။

| ကျွန်ုပ် လုပ်လိုသည်မှာ…          | ဤနေရာသို့ သွားပါ…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| သင်ခန်းစာ ၁ ကို စတင်ရန်      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM Provider တစ်ခု ပြင်ဆင်ရန် | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| အခြား သင်ယူသူများနှင့် တွေ့ဆုံရန် | [ကျွန်ုပ်တို့၏ Discord သို့ ဝင်ပါ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ၅။ ပြဿနာဖြေရှင်းခြင်း

| လက္ခဏာ                                   | ဖြေရှင်းနည်း                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python ကို PATH တွင် ထည့်ပါ သို့မဟုတ် ထည့်သွင်းပြီးနောက် terminal ကို ပြန်ဖွင့်ပါ            |
| `pip` wheel များကို build မလုပ်နိုင်ပါ (Windows)       | `pip install --upgrade pip setuptools wheel` ကို လုပ်ဆောင်ပြီး ထပ်ကြိုးစားပါ။        |
| `ModuleNotFoundError: dotenv`             | ဤ command ကို လုပ်ဆောင်ပါ - `pip install -r requirements.txt` (environment ကို မထည့်သွင်းရသေးပါ).   |
| Docker build မအောင်မြင်ပါ *နေရာလွတ် မကျန်တော့ပါ*        | Docker Desktop ▸ *Settings* ▸ *Resources* သို့ သွားပြီး disk အရွယ်အစားကို တိုးပါ။ |
| VS Code က ပြန်ဖွင့်ရန် ထပ်ခါတလဲလဲ တောင်းဆိုနေသည်         | ရွေးချယ်စရာနှစ်ခုလုံး အသက်ဝင်နေနိုင်သည်။ တစ်ခုတည်းကို ရွေးပါ (venv **သို့မဟုတ်** container)|
| OpenAI 401 / 429 အမှားများ                   | ဤအရာ၏ `OPENAI_API_KEY` တန်ဖိုးကို စစ်ဆေးပါ / request နှုန်း ကန့်သတ်ချက်များကို စစ်ဆေးပါ။             |
| Conda အသုံးပြုရာတွင် အမှားများ                        | Microsoft AI library များကို ဤနည်းဖြင့် ထည့်သွင်းပါ - `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->