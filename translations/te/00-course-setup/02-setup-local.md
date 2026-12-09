# స్థానిక సెటప్ 🖥️

**మీ స్వంత ల్యాప్‌టాప్‌లో అన్నింటినీ నడపాలనుకుంటే ఈ మార్గదర్శిని ఉపయోగించండి.**   
మీకు రెండు మార్గాలు ఉన్నాయి: **(A) నేటివ్ Python + వర్చువల్ ఎన్విరాన్‌మెంట్** లేదా **(B) Dockerతో VS Code Dev Container**.  
మీకు సులభంగా అనిపించే మార్గాన్ని ఎంచుకోండి—రెండింటి ద్వారా ఒకే పాఠాలను నేర్చుకోవచ్చు.

## 1. ముందస్తు అవసరాలు

| సాధనం               | వెర్షన్ / గమనికలు                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (దీన్ని ఇక్కడ పొందండి <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) పాఠాలు 6–9 మరియు 11లోని TypeScript ఉదాహరణల కోసం |
| **Git**            | తాజాది (Xcodeతో వస్తుంది / Windows కోసం Git / Linux ప్యాకేజీ మేనేజర్)                   |
| **VS Code**        | ఐచ్ఛికం, కానీ సిఫార్సు చేయబడింది <https://code.visualstudio.com>                             |
| **Docker Desktop** | *కేవలం* ఎంపిక B కోసం. ఉచితంగా ఇన్‌స్టాల్ చేయండి: <https://docs.docker.com/desktop/>                |

> 💡 **చిట్కా** – టెర్మినల్‌లో సాధనాలను తనిఖీ చేయండి:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript ఉదాహరణల కోసం, ఇన్‌స్టాల్ చేయడానికి ముందు `node --version` తనిఖీ చేయండి. ప్రతి ఉదాహరణ డైరెక్టరీలో, ఈ ఆదేశాన్ని అమలు చేయండి `npm ci`, `npm run build`, అలాగే `npm start`. చేర్చిన TypeScript 5 కంపైలర్‌నే ఉంచండి: ఈ ఉదాహరణలు `ts-node`ను ఉపయోగిస్తాయి; TypeScript 7లో అందుబాటులో లేని కంపైలర్ API దీనికి అవసరం.

## 2. ఎంపిక A – నేటివ్ Python (అత్యంత వేగవంతమైనది)

### దశ 1 ఈ రిపోను క్లోన్ చేయండి

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### దశ 2 వర్చువల్ ఎన్విరాన్‌మెంట్‌ను సృష్టించి, యాక్టివేట్ చేయండి

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ ప్రాంప్ట్ ఇప్పుడు దీనితో ప్రారంభం కావాలి (.venv)—అంటే మీరు ఎన్విరాన్‌మెంట్‌లో ఉన్నారని అర్థం.

### దశ 3 డిపెండెన్సీలను ఇన్‌స్టాల్ చేయండి

```bash
pip install -r requirements.txt
```

లోని విభాగం 3కి వెళ్లండి [API కీలు](#3-add-your-api-keys)

## 2. ఎంపిక B – VS Code Dev Container (Docker)

మేము ఈ రిపోజిటరీని, కోర్సును ఒక [డెవలప్‌మెంట్ కంటైనర్‌తో](https://containers.dev?WT.mc_id=academic-105485-koreyst) సిద్ధం చేశాము. ఈ కంటైనర్‌లో Python3, .NET, Node.js మరియు Java డెవలప్‌మెంట్‌కు మద్దతిచ్చే Universal రన్‌టైమ్ ఉంది. దీనికి సంబంధించిన కాన్ఫిగరేషన్ ఈ `devcontainer.json` ఫైల్‌లో నిర్వచించబడింది. ఈ ఫైల్ `.devcontainer/` ఫోల్డర్‌లో, ఈ రిపోజిటరీ రూట్‌లో ఉంది.

>**దీన్ని ఎందుకు ఎంచుకోవాలి?**
>Codespaces మాదిరిగానే ఉండే వాతావరణం; డిపెండెన్సీలలో తేడాలు ఉండవు.

### దశ 0 అదనపు సాధనాలను ఇన్‌స్టాల్ చేయండి

Docker Desktop – ఇది ```docker --version``` పనిచేస్తుందని నిర్ధారించండి.
VS Code Remote – Containers ఎక్స్‌టెన్షన్ (ID: ms-vscode-remote.remote-containers).

### దశ 1 రిపోను VS Codeలో తెరవండి

File ▸ Open Folder… → generative-ai-for-beginners

VS Code .devcontainerను గుర్తించి/ ఒక ప్రాంప్ట్‌ను చూపిస్తుంది.

### దశ 2 కంటైనర్‌లో మళ్లీ తెరవండి

“Reopen in Container”పై క్లిక్ చేయండి. Docker ఇమేజ్‌ను బిల్డ్ చేస్తుంది (మొదటిసారి సుమారు 3 నిమిషాలు).
టెర్మినల్ ప్రాంప్ట్ కనిపించినప్పుడు, మీరు కంటైనర్‌లో ఉన్నట్టే.

## 2. ఎంపిక C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ఇన్‌స్టాల్ చేయడానికి ఉపయోగించే తేలికపాటి ఇన్‌స్టాలర్ [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythonతో పాటు కొన్ని ప్యాకేజీలను కూడా ఇన్‌స్టాల్ చేయడానికి ఉపయోగపడుతుంది.
Conda అనేది ప్యాకేజీ మేనేజర్. ఇది వివిధ Python [**వర్చువల్ ఎన్విరాన్‌మెంట్‌ల**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) మరియు ప్యాకేజీల మధ్య సెటప్ చేసుకోవడం, మారడం సులభం చేస్తుంది. దీని ద్వారా అందుబాటులో లేని ప్యాకేజీలను ఇన్‌స్టాల్ చేయడం కూడా సులభం `pip`.

### దశ 0 Minicondaను ఇన్‌స్టాల్ చేయండి

దీనిలోని సూచనలను అనుసరించండి [MiniConda ఇన్‌స్టాలేషన్ గైడ్](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) సెటప్ చేయడానికి.

```bash
conda --version
```

### దశ 1 వర్చువల్ ఎన్విరాన్‌మెంట్‌ను సృష్టించండి

కొత్త ఎన్విరాన్‌మెంట్ ఫైల్‌ను సృష్టించండి (*environment.yml*). మీరు Codespaces ఉపయోగిస్తూ ఈ సూచనలను అనుసరిస్తుంటే, దీన్ని ఈ `.devcontainer` డైరెక్టరీలో సృష్టించండి, అంటే `.devcontainer/environment.yml`.

### దశ 2 మీ ఎన్విరాన్‌మెంట్ ఫైల్‌ను నింపండి

కింది కోడ్ భాగాన్ని మీ  `environment.yml`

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

### దశ 3 మీ Conda ఎన్విరాన్‌మెంట్‌ను సృష్టించండి

కింది ఆదేశాలను మీ/టెర్మినల్

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

లో అమలు చేయండి. ఏవైనా సమస్యలు ఎదురైతే, [Conda ఎన్విరాన్‌మెంట్‌ల గైడ్‌ను](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) చూడండి.

## 2. ఎంపిక D – క్లాసిక్ Jupyter / Jupyter Lab (మీ బ్రౌజర్‌లో)

> **ఇది ఎవరికి?**  
> క్లాసిక్ Jupyter ఇంటర్‌ఫేస్‌ను ఇష్టపడేవారికి లేదా VS Code లేకుండా నోట్‌బుక్‌లను నడపాలనుకునేవారికి.  

### దశ 1 Jupyter ఇన్‌స్టాల్ అయిందని నిర్ధారించుకోండి

Jupyterను స్థానికంగా ప్రారంభించడానికి, టెర్మినల్‌ను తెరిచి/కమాండ్ లైన్‌లో కోర్సు డైరెక్టరీకి వెళ్లి, ఈ ఆదేశాన్ని అమలు చేయండి:

```bash
jupyter notebook
```

లేదా

```bash
jupyterhub
```

దీంతో Jupyter ఇన్‌స్టాన్స్ ప్రారంభమవుతుంది; దాన్ని యాక్సెస్ చేయడానికి కావలసిన URL కమాండ్ లైన్ విండోలో కనిపిస్తుంది.

URLను తెరిచిన తర్వాత, మీరు కోర్సు అవుట్‌లైన్‌ను చూడగలరు, అలాగే ఏ `*.ipynb` ఫైల్‌కైనా వెళ్లగలరు. ఉదాహరణకు, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. మీ API కీలను జోడించండి

ఏ రకమైన అప్లికేషన్‌ను రూపొందించినప్పుడైనా మీ API కీలను సురక్షితంగా ఉంచడం ముఖ్యం. API కీలను నేరుగా మీ కోడ్‌లో నిల్వ చేయవద్దని మేము సిఫార్సు చేస్తున్నాం. ఆ వివరాలను పబ్లిక్ రిపోజిటరీకి కమిట్ చేయడం వల్ల భద్రతా సమస్యలు తలెత్తవచ్చు; దుర్వినియోగం జరిగితే అనవసర ఖర్చులు కూడా రావచ్చు.
ఇక్కడ, ఎలా సృష్టించాలో దశలవారీ మార్గదర్శిని ఉంది `.env` Python కోసం ఫైల్‌ను, అలాగే మీ Microsoft Foundry Models ఆధారాలను ఎలా జోడించాలో:

> **గమనిక:** ఈ మార్గదర్శినిలో ఉపయోగించేది [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [పాఠం 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) కు Python 3.11+ అవసరం; మోడల్ API కీలకు బదులుగా Microsoft Entra ID ప్రామాణీకరణను ఉపయోగిస్తుంది. ఆ పాఠానికి సంబంధించిన స్థానిక సెటప్‌ను అనుసరించండి. పూర్తిగా ఆఫ్‌లైన్‌లో పని చేయాలనుకుంటున్నారా? చూడండి [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **మీ ప్రాజెక్ట్ డైరెక్టరీకి వెళ్లండి**: టెర్మినల్ లేదా కమాండ్ ప్రాంప్ట్ తెరిచి, మీరు `.env` ఫైల్‌ను సృష్టించాలనుకుంటున్న మీ ప్రాజెక్ట్ రూట్ డైరెక్టరీకి వెళ్లండి.

   ```bash
   cd path/to/your/project
   ```

2. **సృష్టించండి `.env` ఫైల్**: మీకు నచ్చిన టెక్స్ట్ ఎడిటర్‌ను ఉపయోగించి కొత్త ఫైల్‌ను ఈ పేరుతో సృష్టించండి `.env`. కమాండ్ లైన్ ఉపయోగిస్తుంటే, ఈ ఆదేశాన్ని ఉపయోగించవచ్చు `touch` (Unix-ఆధారిత సిస్టమ్‌లలో) లేదా `echo` (Windowsలో):

   Unix-ఆధారిత సిస్టమ్‌లు:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **సవరించండి `.env` ఫైల్‌ను**: తెరవండి `.env` ఫైల్‌ను టెక్స్ట్ ఎడిటర్‌లో ((ఉదా., VS Code, Notepad++ లేదా మరేదైనా ఎడిటర్‌లో)). ప్లేస్‌హోల్డర్‌ల స్థానంలో మీ Microsoft Foundry ప్రాజెక్ట్ ఎండ్‌పాయింట్, API కీని ఉంచి కింది పంక్తులను ఫైల్‌కు జోడించండి:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ఫైల్‌ను సేవ్ చేయండి**: మార్పులను సేవ్ చేసి, టెక్స్ట్ ఎడిటర్‌ను మూసివేయండి.

5. **ఇన్‌స్టాల్ చేయండి `python-dotenv`**: ఇప్పటికే ఇన్‌స్టాల్ చేయకపోతే, మీరు `python-dotenv` ప్యాకేజీని ఇన్‌స్టాల్ చేయాలి. ఇది ఎన్విరాన్‌మెంట్ వేరియబుల్‌లను `.env` ఫైల్ నుంచి మీ Python అప్లికేషన్‌లోకి లోడ్ చేస్తుంది. దీన్ని ఈ ఆదేశంతో ఇన్‌స్టాల్ చేయవచ్చు `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **మీ Python స్క్రిప్ట్‌లో ఎన్విరాన్‌మెంట్ వేరియబుల్‌లను లోడ్ చేయండి**: మీ Python స్క్రిప్ట్‌లో `python-dotenv` ప్యాకేజీని ఉపయోగించి, ఎన్విరాన్‌మెంట్ వేరియబుల్‌లను `.env` ఫైల్ నుంచి లోడ్ చేయండి:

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

అంతే! మీరు విజయవంతంగా `.env` ఫైల్‌ను సృష్టించి, Microsoft Foundry Models ఆధారాలను జోడించి, వాటిని మీ Python అప్లికేషన్‌లోకి లోడ్ చేశారు.

🔐 .envను ఎప్పుడూ కమిట్ చేయవద్దు—ఇది ఇప్పటికే .gitignoreలో ఉంది.
పూర్తి ప్రొవైడర్ సూచనలు ఇక్కడ ఉన్నాయి [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. తర్వాత ఏమిటి?

| నేను చేయాలనుకుంటున్నది…          | వెళ్లాల్సిన చోటు…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| పాఠం 1 ప్రారంభించండి      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM ప్రొవైడర్‌ను సెటప్ చేయండి | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| ఇతర అభ్యాసకులను కలవండి | [మా Discordలో చేరండి](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. సమస్య పరిష్కారం

| లక్షణం                                   | పరిష్కారం                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Pythonను PATHకు జోడించండి లేదా ఇన్‌స్టాల్ చేసిన తర్వాత టెర్మినల్‌ను మళ్లీ తెరవండి            |
| `pip` wheels బిల్డ్ చేయలేకపోతోంది (Windows)       | `pip install --upgrade pip setuptools wheel` ఆ తర్వాత మళ్లీ ప్రయత్నించండి.        |
| `ModuleNotFoundError: dotenv`             | అమలు చేయండి `pip install -r requirements.txt` (env ఇన్‌స్టాల్ కాలేదు).   |
| Docker బిల్డ్ విఫలమవుతోంది *డిస్క్‌లో ఖాళీ స్థలం లేదు*        | Docker Desktop ▸ *సెట్టింగ్‌లు* ▸ *వనరులు* → డిస్క్ పరిమాణాన్ని పెంచండి. |
| VS Code మళ్లీ తెరవమని పదేపదే అడుగుతోంది         | మీరు రెండు ఎంపికలనూ యాక్టివ్ చేసి ఉండవచ్చు; ఒకదాన్ని ఎంచుకోండి (venv **లేదా** కంటైనర్)|
| OpenAI 401 / 429 ఎర్రర్‌లు                   | తనిఖీ చేయండి `OPENAI_API_KEY` విలువను / అభ్యర్థన రేట్ పరిమితులను.             |
| Conda ఉపయోగిస్తున్నప్పుడు ఎర్రర్‌లు                        | Microsoft AI లైబ్రరీలను ఇన్‌స్టాల్ చేయండి `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->