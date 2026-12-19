# စက်တွင်း စနစ်တပ်ဆင်ခြင်း 🖥️

**အရာအားလုံးကို ကိုယ့်လက်ပ်တော့ပေါ်မှာ ကိုယ်တိုင်လုပ်ဆောင်လိုပါက ဤလမ်းညွှန်ကို အသုံးပြုပါ.**   
သင်ရွေးချယ်နိုင်သော နည်းလမ်းနှစ်ခုရှိသည်- **(က) မူရင်း Python + virtual environment** သို့မဟုတ် **(ခ) Docker ပါဝင်သော VS Code Dev Container**.  
သင့်အတွက် ပိုလွယ်ကူမည်ဟု ထင်သည့်နည်းလမ်းကို ရွေးပါ—နှစ်မျိုးစလုံးက သင်ခန်းစာများဆီသို့ တူညီသောရလဒ်ကို ပို့ဆောင်ပေးသည်။

**စက်တွင်းကုဒ်နှင့် စက်တွင်း inference သည် မတူညီပါ.** အောက်ပါရွေးချယ်စရာများသည် သင်တန်း၏
ကိရိယာများကို သင့်စက်တွင် ထည့်သွင်းပေးသည်။ သို့သော် cloud ဥပမာများအတွက် သက်ဆိုင်ရာဝန်ဆောင်မှုပေးသူ လိုအပ်နေဆဲဖြစ်သည်။ စက်ပေါ်တွင်
inference လုပ်ရန် မူရင်းပတ်ဝန်းကျင်နှင့် [Foundry Local စစ်ဆေးမှု](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
ကို အသုံးပြုပါ။ Codespaces သည် သင့်လက်ပ်တော့၏ loopback လိပ်စာကို ချိတ်ဆက်၍မရသကဲ့သို့၊ ကွန်တိန်နာ၏
`localhost` ဆိုသည်မှာ host စက်ကိုမဟုတ်ဘဲ ထိုကွန်တိန်နာကို ရည်ညွှန်းခြင်းဖြစ်သည်။

## ၁။ ကြိုတင်လိုအပ်ချက်များ

| ကိရိယာ               | ဗားရှင်း / မှတ်ချက်များ                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) အကြံပြုထားသည်။ အနည်းဆုံး Python 3.12 လိုအပ်သည် |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) သင်ခန်းစာ ၆-၉ နှင့် ၁၁ ရှိ TypeScript နမူနာများအတွက် |
| **Git**            | နောက်ဆုံးထွက် (Xcode နှင့်အတူ ပါဝင်သည် / Windows အတွက် Git / Linux ပက်ကေ့ဂျ်မန်နေဂျာ)                   |
| **VS Code**        | မဖြစ်မနေမဟုတ်သော်လည်း အကြံပြုသည် <https://code.visualstudio.com>                             |
| **Docker Desktop** | *သီးသန့်* ရွေးချယ်စရာ ခ အတွက်သာ။ အခမဲ့ ထည့်သွင်းနိုင်သည်- <https://docs.docker.com/desktop/>                |

> 💡 **အကြံပြုချက်** – Terminal တွင် ကိရိယာများကို စစ်ဆေးပါ-  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript နမူနာများအတွက် `node --version` ကို မှီခိုမှုများ မထည့်သွင်းမီ စစ်ဆေးပါ။ နမူနာလမ်းညွှန်တစ်ခုစီတွင် `npm ci`, `npm run build`ကို လုပ်ဆောင်ပြီး `npm start`ကို လုပ်ဆောင်ပါ။ ပါဝင်ပြီးသား TypeScript 5 compiler ကိုသာ အသုံးပြုပါ။ နမူနာများတွင် `ts-node`ကို အသုံးပြုထားပြီး ၎င်းအတွက် TypeScript 7 တွင် မပေးထားသော compiler API လိုအပ်သည်။

Python 3.14 သည် Python ပရောဂျက်ထံမှ ချို့ယွင်းချက်ပြင်ဆင်မှုများနှင့် လုံခြုံရေးပြင်ဆင်မှုများကို ရရှိနေသည်။ Python
3.12 နှင့် 3.13 တို့သည် လုံခြုံရေးပြင်ဆင်မှုများအတွက် ဆက်လက်ပံ့ပိုးပေးထားသော်လည်း ပတ်ဝန်းကျင်အသစ်တစ်ခု စတင်ရန် အကြံပြုထားသည့်
ဗားရှင်းများ မဟုတ်ပါ။ interpreter ရွေးချယ်ရာတွင် [Python ဗားရှင်းအခြေအနေ](https://devguide.python.org/versions/)
ကို စစ်ဆေးပါ။

Python ဗားရှင်းအသစ်တစ်ခုတွင် သင်ခန်းစာတိုင်းအတွက် ပက်ကေ့ဂျ်များ ရှိမည်ဟု မယူဆဘဲ အကြံပြုထားသော ဗားရှင်းဖြင့် စတင်ပါ။
အထူးသဖြင့် သင်ခန်းစာ ၂၀ တွင် အသုံးပြုသော FAISS စာကြည့်တိုက်အတွက် သင့် Python ဗားရှင်းနှင့် လည်ပတ်မှုစနစ်နှင့် ကိုက်ညီသည့် build
လိုအပ်သည်။

## ၂။ ရွေးချယ်စရာ က – မူရင်း Python (အမြန်ဆုံး)

### အဆင့် ၁။ ဤ repo ကို Clone လုပ်ပါ

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### အဆင့် ၂။ virtual environment တစ်ခုဖန်တီးပြီး အသက်သွင်းပါ

ပထမဦးစွာ `python --version` ကို လုပ်ဆောင်၍ သင့် terminal က မည်သည့် interpreter ကို အသုံးပြုနေသည်ကို စစ်ဆေးပါ။
ရှိပြီးသားပတ်ဝန်းကျင်ကို အဆင့်မြှင့်တင်နေပါက ပတ်ဝန်းကျင်ဟောင်းကို ကူးယူမည့်အစား
Python ထည့်သွင်းမှုအသစ်ဖြင့် အသစ်တစ်ခု ဖန်တီးပါ။ virtual environment သည်
ဤသင်တန်း၏ ပက်ကေ့ဂျ်များကို အခြားပရောဂျက်များနှင့် သီးခြားထားပေးသည်။

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Prompt သည် ယခု (.venv)ဖြင့် စတင်သင့်သည်—ဆိုလိုသည်မှာ သင်သည် env အတွင်းသို့ ရောက်နေခြင်းဖြစ်သည်။

### အဆင့် ၃။ မှီခိုမှုများ ထည့်သွင်းပါ

```bash
python -m pip install -r requirements.txt
python -m pip check
```

သင်ခန်းစာတစ်ခုတွင် ကိုယ်ပိုင် `requirements.txt`ရှိပါက ထိုသင်ခန်းစာအတွက် သီးခြား virtual environment တစ်ခု ဖန်တီးပါ
ပြီး ထိုဖိုင်ကိုသာ အသုံးပြု၍ ထည့်သွင်းပါ။ ထိုသို့ပြုလုပ်ခြင်းဖြင့် ၎င်း၏ SDK ဗားရှင်းများကို တစ်စုတစ်စည်းတည်း ထားနိုင်သည်။
ဥပမာ၊ သင်ခန်းစာ ၁၇ တွင် သီးခြားသတ်မှတ်ထားသော Agent Framework stack ကို အသုံးပြုသည်။

API key များအကြောင်း [အပိုင်း ၃ သို့ ကျော်သွားပါ](#3-add-your-api-keys)

## ၂။ ရွေးချယ်စရာ ခ – VS Code Dev Container (Docker)

ဤ repository နှင့် သင်တန်းကို [development container](https://containers.dev?WT.mc_id=academic-105485-koreyst) ဖြင့် စီစဉ်ထားပြီး Universal image ၏ .NET၊ Node.js နှင့် Java ကိရိယာများကို ထိန်းသိမ်းကာ Python 3.14.11 ကို ရွေးချယ်အသုံးပြုစေသည်။ ဖွဲ့စည်းပုံကို `.devcontainer/devcontainer.json`တွင် တွေ့နိုင်သည်။ Notebook တစ်ခုကို ဖွင့်သောအခါ **Python (GenAI သင်တန်း)** kernel ကို ရွေးပါ။

>**ဤနည်းလမ်းကို ဘာကြောင့် ရွေးသင့်သနည်း?**
>Codespaces နှင့် တူညီသောပတ်ဝန်းကျင်ဖြစ်ပြီး မှီခိုမှုများ ကွဲပြားသွားခြင်း မရှိပါ။

### အဆင့် ၀။ ထပ်ဆောင်းအရာများကို ထည့်သွင်းပါ

Docker Desktop – ```docker --version``` အလုပ်လုပ်ကြောင်း အတည်ပြုပါ။
VS Code Remote – Containers extension (ID: ms-vscode-remote.remote-containers).

### အဆင့် ၁။ VS Code တွင် repo ကို ဖွင့်ပါ

File ▸ Open Folder… → generative-ai-for-beginners

VS Code သည် .devcontainer ကို သိရှိပြီး/ အသိပေးချက်တစ်ခု ပြသလာမည်။

### အဆင့် ၂။ ကွန်တိန်နာတွင် ပြန်ဖွင့်ပါ

“Reopen in Container” ကို နှိပ်ပါ။ Python နှင့် သင်တန်းပက်ကေ့ဂျ်များ ထည့်သွင်းနေစဉ် ပထမဆုံး build လုပ်ခြင်းသည် မိနစ်အနည်းငယ် ကြာနိုင်သည်။
Terminal prompt ပေါ်လာသောအခါ သင်သည် ကွန်တိန်နာအတွင်း ရောက်နေပြီဖြစ်သည်။

## ၂။ ရွေးချယ်စရာ ဂ – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) သည် [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)နှင့် Python အပြင် ပက်ကေ့ဂျ်အချို့ကိုပါ ထည့်သွင်းပေးသည့် ပေါ့ပါးသော installer တစ်ခုဖြစ်သည်။
Conda ကိုယ်တိုင်က ပက်ကေ့ဂျ်မန်နေဂျာတစ်ခုဖြစ်ပြီး မတူညီသော Python [**virtual environment**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) များနှင့် ပက်ကေ့ဂျ်များအကြား စနစ်ထည့်သွင်းခြင်းနှင့် ပြောင်းလဲအသုံးပြုခြင်းကို လွယ်ကူစေသည်။ ထို့အပြင် `pip`.

### အဆင့် ၀။ Miniconda ကို ထည့်သွင်းပါ

စနစ်ထည့်သွင်းရန် [MiniConda ထည့်သွင်းခြင်းလမ်းညွှန်](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ကို လိုက်နာပါ။

```bash
conda --version
```

### အဆင့် ၁။ virtual environment တစ်ခု ဖန်တီးပါ

ပေးထားသော `.devcontainer/environment.yml` ဖိုင်ကို repository ၏ root မှ အသုံးပြုပါ။

### အဆင့် ၂။ သင့် environment ဖိုင်ကို ဖြည့်စွက်ပါ

ဤဖိုင်သည် Conda ၏ `defaults`
channel တွင် ရရှိနိုင်သော နောက်ဆုံးထွက် Python 3.14 patch ဗားရှင်းကို ရွေးချယ်ပေးသည်။ Conda ပက်ကေ့ဂျ်များ ရောက်ရှိလာရန် Python.org ဖြန့်ချိမှုထက် နောက်ကျနိုင်သည်။
Python 3.14.11 interpreter ကို ချက်ချင်းလိုအပ်ပါက ရွေးချယ်စရာ က ကို အသုံးပြုပါ။

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### အဆင့် ၃။ Conda ပတ်ဝန်းကျင်ကို ဖန်တီးပါ

အောက်ပါ command များကို သင့် command line/terminal တွင် လုပ်ဆောင်ပါ

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

အခက်အခဲတစ်စုံတစ်ရာ ကြုံတွေ့ပါက [Conda ပတ်ဝန်းကျင်လမ်းညွှန်](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ကို ကိုးကားပါ။

## ၂။ ရွေးချယ်စရာ ဃ – Classic Jupyter / Jupyter Lab (သင့် browser တွင်)

> **ဤနည်းလမ်းသည် ဘယ်သူများအတွက်လဲ?**  
> Classic Jupyter interface ကို နှစ်သက်သူများ သို့မဟုတ် VS Code မသုံးဘဲ notebook များကို လုပ်ဆောင်လိုသူများအတွက် ဖြစ်သည်။  

### အဆင့် ၁။ Jupyter ထည့်သွင်းထားကြောင်း သေချာပါစေ

Jupyter ကို စက်တွင်းတွင် စတင်ရန် terminal/command line ကို ဖွင့်ပြီး သင်တန်းလမ်းညွှန်သို့ သွားကာ အောက်ပါတို့ကို လုပ်ဆောင်ပါ-

```bash
jupyter notebook
```

သို့မဟုတ်

```bash
jupyterhub
```

ဤနည်းဖြင့် Jupyter instance တစ်ခု စတင်မည်ဖြစ်ပြီး ၎င်းကို ဝင်ရောက်အသုံးပြုရန် URL ကို command line ဝင်းဒိုးတွင် ပြသပေးမည်။

URL ကို ဝင်ရောက်လိုက်သည်နှင့် သင်တန်း၏ အကြောင်းအရာစာရင်းကို မြင်ရပြီး မည်သည့် `*.ipynb` ဖိုင်ကိုမဆို သွားရောက်နိုင်မည်ဖြစ်သည်။ ဥပမာ၊ `08-building-search-applications/python/oai-solution.ipynb`.

## ၃။ API key များ ထည့်ပါ

မည်သည့်အမျိုးအစားမဆို အပလီကေးရှင်းတစ်ခု တည်ဆောက်ရာတွင် သင့် API key များကို လုံခြုံစွာ ထိန်းသိမ်းခြင်းသည် အရေးကြီးသည်။ API key များကို ကုဒ်ထဲတွင် တိုက်ရိုက်သိမ်းဆည်းခြင်းကို မပြုရန် အကြံပြုပါသည်။ ထိုအချက်အလက်များကို အများမြင် repository တစ်ခုသို့ commit လုပ်ခြင်းသည် လုံခြုံရေးပြဿနာများ ဖြစ်စေနိုင်သည့်အပြင် မသမာသူတစ်ဦးက အသုံးပြုပါက မလိုလားအပ်သော ကုန်ကျစရိတ်များလည်း ဖြစ်ပေါ်စေနိုင်သည်။
Python အတွက် `.env` ဖိုင်တစ်ခု ဖန်တီးပြီး Microsoft Foundry Models အထောက်အထားများ ထည့်သွင်းနည်း အဆင့်ဆင့်ကို အောက်တွင် ဖော်ပြထားသည်-

> **မှတ်ချက်:** ဤအပိုင်းတွင် key အသုံးပြုသော [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ဥပမာများကို စီစဉ်ထားသည်။ သင့် resource တွင် API key များကို ပိတ်ထားပါက သင်တန်းအတွက်သာ key များကို ဖွင့်မထားပါနှင့်။ အစား [key မလိုသော သင်ခန်းစာ ၀၆ စနစ်ထည့်သွင်းမှု](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) သို့မဟုတ် [သင်ခန်းစာ ၁၇](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)ကို အသုံးပြုပါ။ Foundry Local အတွက် cloud key မလိုအပ်သော်လည်း ပထမဆုံး model/runtime ကို ဒေါင်းလုဒ်လုပ်ရန် network ချိတ်ဆက်မှု လိုအပ်ပြီး ၎င်း၏ preview ပံ့ပိုးမှုကာလကို အတည်မပြုရသေးပါ။

1. **သင့်ပရောဂျက်လမ်းညွှန်သို့ သွားပါ**: Terminal သို့မဟုတ် command prompt ကို ဖွင့်ပြီး `.env` ဖိုင်ကို ဖန်တီးလိုသည့် သင့်ပရောဂျက်၏ root လမ်းညွှန်သို့ သွားပါ။

   ```bash
   cd path/to/your/project
   ```

2. **ဖန်တီးပါ `.env` ဖိုင်**: သင်နှစ်သက်ရာ စာသားတည်းဖြတ်ကိရိယာကို အသုံးပြုပြီး အမည် `.env`ဖြင့် ဖိုင်အသစ်တစ်ခု ဖန်တီးပါ။ Command line ကို အသုံးပြုနေပါက `touch` (Unix အခြေပြုစနစ်များတွင်) သို့မဟုတ် `echo` (Windows တွင်):

   ကို အသုံးပြုနိုင်သည်။ Unix အခြေပြုစနစ်များ-

   ```bash
   touch .env
   ```

   Windows-

   ```cmd
   echo . > .env
   ```

3. **ကို တည်းဖြတ်ပါ `.env` ဖိုင်**: ကို `.env` စာသားတည်းဖြတ်ကိရိယာတစ်ခုတွင် ဖွင့်ပါ (ဥပမာ VS Code၊ Notepad++ သို့မဟုတ် အခြားမည်သည့်တည်းဖြတ်ကိရိယာမဆို)။ အောက်ပါစာကြောင်းများကို ဖိုင်ထဲသို့ ထည့်ပြီး placeholder များကို သင့် Microsoft Foundry ပရောဂျက် endpoint နှင့် API key အစစ်များဖြင့် အစားထိုးပါ-

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ဖိုင်ကို သိမ်းဆည်းပါ**: ပြောင်းလဲမှုများကို သိမ်းဆည်းပြီး စာသားတည်းဖြတ်ကိရိယာကို ပိတ်ပါ။

5. **ထည့်သွင်းပါ `python-dotenv`**: မထည့်သွင်းရသေးပါက `python-dotenv` ပက်ကေ့ဂျ်ကို အသုံးပြု၍ ပတ်ဝန်းကျင် variable များကို `.env` ဖိုင်မှ သင့် Python အပလီကေးရှင်းထဲသို့ ထည့်သွင်းရန် လိုအပ်မည်ဖြစ်သည်။ ၎င်းကို အောက်ပါအတိုင်း ထည့်သွင်းနိုင်သည် `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **သင့် Python Script တွင် ပတ်ဝန်းကျင် Variable များကို ဖွင့်ပါ**: သင့် Python script တွင် `python-dotenv` ပက်ကေ့ဂျ်ကို အသုံးပြု၍ ပတ်ဝန်းကျင် variable များကို `.env` ဖိုင်မှ ဖွင့်ပါ-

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

ဒါပါပဲ! သင်သည် `.env` ဖိုင်တစ်ခုကို အောင်မြင်စွာ ဖန်တီးပြီး၊ Microsoft Foundry Models အထောက်အထားများကို ထည့်ကာ ၎င်းတို့ကို သင့် Python အပလီကေးရှင်းထဲသို့ ထည့်သွင်းပြီးပါပြီ။

🔐 .env ကို ဘယ်တော့မှ commit မလုပ်ပါနှင့်—၎င်းကို .gitignore ထဲတွင် ထည့်ထားပြီးဖြစ်သည်။
ဝန်ဆောင်မှုပေးသူတစ်ခုချင်းစီ၏ လမ်းညွှန်ချက်အပြည့်အစုံကို [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## ၄။ နောက်တစ်ဆင့် ဘာလုပ်မလဲ။

| ကျွန်ုပ် လုပ်ချင်သည်မှာ…          | သွားရန်…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| သင်ခန်းစာ ၁ ကို စတင်ရန်      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM ဝန်ဆောင်မှုပေးသူကို စနစ်ထည့်သွင်းရန် | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| အခြားသင်ယူသူများနှင့် တွေ့ဆုံရန် | [ကျွန်ုပ်တို့၏ Discord သို့ ဝင်ရန်](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ၅။ ပြဿနာဖြေရှင်းခြင်း

| လက္ခဏာ                                   | ဖြေရှင်းနည်း                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python ကို PATH ထဲသို့ ထည့်ပါ သို့မဟုတ် ထည့်သွင်းပြီးနောက် terminal ကို ပြန်ဖွင့်ပါ            |
| `pip` wheels များ build လုပ်၍မရပါ (Windows)       | `pip install --upgrade pip setuptools wheel` ပြီးနောက် ထပ်မံကြိုးစားပါ။        |
| `ModuleNotFoundError: dotenv`             | လုပ်ဆောင်ပါ `pip install -r requirements.txt` (env ကို ထည့်သွင်းမထားပါ).   |
| Docker build မအောင်မြင်ပါ *နေရာလွတ် မကျန်တော့ပါ*        | Docker Desktop ▸ *ဆက်တင်များ* ▸ *အရင်းအမြစ်များ* → disk အရွယ်အစားကို တိုးပါ။ |
| VS Code က ပြန်ဖွင့်ရန် ထပ်ခါတလဲလဲ တောင်းဆိုနေသည်         | ရွေးချယ်စရာနှစ်ခုလုံး ဖွင့်ထားနိုင်သည်။ တစ်ခုကို ရွေးပါ (venv **သို့မဟုတ်** container)|
| OpenAI 401 / 429 အမှားများ                   | စစ်ဆေးပါ `OPENAI_API_KEY` တန်ဖိုး / တောင်းဆိုမှုနှုန်း ကန့်သတ်ချက်များ။             |
| Conda သည် တောင်းဆိုထားသော Python ကို ရှာမတွေ့ပါ    | ရွေးချယ်ထားသော channel တွင် ရရှိနိုင်သည့် ဗားရှင်းများကို စစ်ဆေးပါ၊ သို့မဟုတ် Python.org ထုတ်ဝေမှုအတွက် ရွေးချယ်စရာ က ကို အသုံးပြုပါ။ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->