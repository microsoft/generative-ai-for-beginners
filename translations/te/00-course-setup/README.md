# ఈ కోర్సుతో ప్రారంభం

మీరు ఈ కోర్సును ప్రారంభించి, జనరేటివ్ AIతో ఏమి రూపొందించడానికి ప్రేరణ పొందుతారో చూడాలని మేము ఎంతో ఉత్సాహంగా ఉన్నాము!

మీరు విజయవంతం కావడానికి, ఈ పేజీలో సెటప్ దశలు, సాంకేతిక అవసరాలు, అవసరమైతే సహాయం ఎక్కడ పొందాలో వివరించాం.

## సెటప్ దశలు

ఈ కోర్సును ప్రారంభించడానికి, మీరు ఈ క్రింది దశలను పూర్తి చేయాలి.

### 1. ఈ Repoను ఫోర్క్ చేయండి

[ఈ మొత్తం repoను ఫోర్క్ చేయండి](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) మీ స్వంత GitHub ఖాతాకు, తద్వారా మీరు ఏ కోడ్‌నైనా మార్చి సవాళ్లను పూర్తి చేయవచ్చు. మీరు ఈ repoను మరియు సంబంధిత repoలను సులభంగా కనుగొనడానికి [స్టార్ (🌟) ఈ repoకు కూడా](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) చేయవచ్చు.

### 2. Codespace సృష్టించండి

కోడ్‌ను అమలు చేస్తున్నప్పుడు డిపెండెన్సీ సమస్యలు రాకుండా ఉండేందుకు, ఈ కోర్సును [GitHub Codespacesలో](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

మీ ఫోర్క్‌లో: **Code -> Codespaces -> New on main**

![Codespace సృష్టించే బటన్‌లను చూపించే డైలాగ్](../../../translated_images/te/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI ఉదాహరణల కోసం సీక్రెట్ జోడించండి

1. ⚙️ గేర్ చిహ్నం -> Command Pallete-> Codespaces : Manage user secret -> కొత్త సీక్రెట్ జోడించండి.
2. పేరు OPENAI_API_KEY, మీ కీని పేస్ట్ చేసి, Save నొక్కండి.

కోసం [పాఠం 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ఈ API కీ దశను దాటవేయండి. ఇందులోని Python, .NET నమూనాలు Foundry ప్రాజెక్ట్‌తో Microsoft Entra ID సైన్-ఇన్‌ను ఉపయోగిస్తాయి. Python 3.11+ లేదా .NET 8 SDK లేదా తదుపరి వెర్షన్‌తో సహా, ఆ పాఠంలోని డిపెండెన్సీ మరియు ఎన్విరాన్‌మెంట్ సెటప్ సూచనలను అనుసరించండి.

### 3. తర్వాత ఏమి చేయాలి?

| నేను…          | దీనికి వెళ్లాలనుకుంటున్నాను…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| పాఠం 1 ప్రారంభించండి      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ఆఫ్‌లైన్‌లో పని చేయండి        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM ప్రొవైడర్‌ను సెటప్ చేయండి | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| ఇతర అభ్యాసకులను కలవండి | [మా Discordలో చేరండి](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## సమస్య పరిష్కారం


| లక్షణం                                   | పరిష్కారం                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| కంటైనర్ బిల్డ్ నిలిచిపోయింది > 10 నిమిషాలు            | **Codespaces ➜ “Rebuild Container””**                            |
| `python: command not found`               | Terminal కనెక్ట్ కాలేదా? క్లిక్ చేయండి **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI నుంచి            | తప్పు / గడువు ముగిసింది `OPENAI_API_KEY`                                |
| VS Codeలో “Dev container mounting…” కనిపిస్తోంది   | బ్రౌజర్ ట్యాబ్‌ను రిఫ్రెష్ చేయండి—కొన్నిసార్లు Codespaces కనెక్షన్‌ను కోల్పోతుంది   |
| Notebook kernel కనిపించడం లేదు                   | Notebook మెను ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-ఆధారిత సిస్టమ్‌లు:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **సవరించండి `.env` ఫైల్**: తెరవండి `.env` ఫైల్‌ను టెక్స్ట్ ఎడిటర్‌లో ((ఉదా., VS Code, Notepad++ లేదా మరేదైనా ఎడిటర్)). మీ Microsoft Foundry Models ఎండ్‌పాయింట్, కీతో ప్లేస్‌హోల్డర్‌లను భర్తీ చేసి, ఈ క్రింది పంక్తులను ఫైల్‌కు జోడించండి (చూడండి [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) వాటిని ఎలా పొందాలో):

   > **గమనిక:** ఉపయోగించండి [Microsoft Foundry Modelsను](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) హోస్ట్ చేసిన మోడళ్ల కోసం. [పాఠం 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) మోడల్ API కీలకు బదులుగా Microsoft Entra IDను ఉపయోగిస్తుంది; ఆ పాఠంలో ఇచ్చిన సెటప్ సూచనలను అనుసరించండి.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ఫైల్‌ను సేవ్ చేయండి**: మార్పులను సేవ్ చేసి, టెక్స్ట్ ఎడిటర్‌ను మూసివేయండి.

5. **ఇన్‌స్టాల్ చేయండి `python-dotenv`**: మీరు ఇప్పటికే ఇన్‌స్టాల్ చేయకపోతే, మీ `python-dotenv` ఫైల్‌లోని ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను మీ Python అప్లికేషన్‌లోకి లోడ్ చేయడానికి `.env` ప్యాకేజీని ఇన్‌స్టాల్ చేయాలి. దీన్ని ఈ విధంగా ఇన్‌స్టాల్ చేయవచ్చు `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **మీ Python స్క్రిప్ట్‌లో ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను లోడ్ చేయండి**: మీ Python స్క్రిప్ట్‌లో, `python-dotenv` ఫైల్‌లోని ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను లోడ్ చేయడానికి `.env` ప్యాకేజీని ఉపయోగించండి:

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

అంతే! మీరు విజయవంతంగా సృష్టించారు `.env` ఫైల్‌ను, మీ Microsoft Foundry Models ఆధారాలను అందులో జోడించి, వాటిని మీ Python అప్లికేషన్‌లోకి లోడ్ చేశారు.

## మీ కంప్యూటర్‌లో స్థానికంగా ఎలా అమలు చేయాలి

Python ఉదాహరణలను స్థానికంగా అమలు చేయడానికి, [Pythonను ఇన్‌స్టాల్ చేసి](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) మీ పాఠానికి సంబంధించిన అవసరాలను పరిశీలించండి. పాఠం 17కు Python 3.11+ మరియు దానికి సంబంధించిన డిపెండెన్సీలు అవసరం; .NET ప్రత్యామ్నాయానికి .NET 8 SDK లేదా తదుపరి వెర్షన్ అవసరం.

ఆ తర్వాత రిపాజిటరీని ఉపయోగించడానికి, దాన్ని క్లోన్ చేయాలి:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

అవసరమైనవన్నీ చెక్‌అవుట్ చేసిన తర్వాత, మీరు ప్రారంభించవచ్చు!

## ఐచ్ఛిక దశలు

### Minicondaను ఇన్‌స్టాల్ చేయడం

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ఇన్‌స్టాల్ చేయడానికి ఉపయోగించే తేలికపాటి ఇన్‌స్టాలర్ [Condaను](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythonను, అలాగే కొన్ని ప్యాకేజీలను ఇన్‌స్టాల్ చేయడానికి ఉపయోగించే తేలికపాటి ఇన్‌స్టాలర్.
Conda అనేది ప్యాకేజీ మేనేజర్. ఇది వేర్వేరు Python [**వర్చువల్ ఎన్విరాన్‌మెంట్‌లు**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) మరియు ప్యాకేజీల మధ్య సెటప్ చేసి మారడాన్ని సులభతరం చేస్తుంది. దీని ద్వారా అందుబాటులో లేని ప్యాకేజీలను ఇన్‌స్టాల్ చేయడానికీ ఇది ఉపయోగపడుతుంది `pip`.

మీరు అనుసరించవచ్చు [MiniConda ఇన్‌స్టాలేషన్ గైడ్‌ను](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) దాన్ని సెటప్ చేయడానికి.

Minicondaను ఇన్‌స్టాల్ చేసిన తర్వాత, మీరు క్లోన్ చేయాలి [రిపాజిటరీని](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ఇంతకు ముందు క్లోన్ చేయకపోతే)

తర్వాత, మీరు వర్చువల్ ఎన్విరాన్‌మెంట్‌ను సృష్టించాలి. Condaతో దీన్ని చేయడానికి, కొత్త ఎన్విరాన్‌మెంట్ ఫైల్‌ను సృష్టించండి (_environment.yml_). మీరు Codespacesను ఉపయోగిస్తూ ఉంటే, దీన్ని ఈ `.devcontainer` డైరెక్టరీలో సృష్టించండి, అంటే `.devcontainer/environment.yml`.

క్రింది స్నిపెట్‌తో మీ ఎన్విరాన్‌మెంట్ ఫైల్‌ను నింపండి:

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

condaను ఉపయోగిస్తున్నప్పుడు లోపాలు వస్తే, టెర్మినల్‌లో ఈ క్రింది ఆదేశాన్ని ఉపయోగించి Microsoft AI Librariesను మాన్యువల్‌గా ఇన్‌స్టాల్ చేయవచ్చు.

```
conda install -c microsoft azure-ai-ml
```

మనకు అవసరమైన డిపెండెన్సీలను ఎన్విరాన్‌మెంట్ ఫైల్ పేర్కొంటుంది. `<environment-name>` మీ Conda ఎన్విరాన్‌మెంట్‌కు పెట్టాలనుకునే పేరును సూచిస్తుంది, అలాగే `<python-version>` మీరు ఉపయోగించాలనుకునే Python వెర్షన్‌ను సూచిస్తుంది. పాఠం 17 కోసం ఎంచుకోండి `3.11` లేదా తదుపరి వెర్షన్‌ను, అలాగే ఈ సాధారణ ఎన్విరాన్‌మెంట్‌పై మాత్రమే ఆధారపడకుండా ఆ పాఠానికి సంబంధించిన అవసరాలను ఇన్‌స్టాల్ చేయండి.

ఇది పూర్తయిన తర్వాత, మీ కమాండ్ లైన్‌లో క్రింది ఆదేశాలను అమలు చేసి Conda ఎన్విరాన్‌మెంట్‌ను సృష్టించవచ్చు/టెర్మినల్‌లో

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

ఏవైనా సమస్యలు ఎదురైతే, చూడండి [Conda ఎన్విరాన్‌మెంట్‌ల గైడ్‌ను](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Python సపోర్ట్ ఎక్స్‌టెన్షన్‌తో Visual Studio Codeను ఉపయోగించడం

ఈ కోర్సు కోసం, ఇన్‌స్టాల్ చేసిన [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) ఎడిటర్‌ను, [Python సపోర్ట్ ఎక్స్‌టెన్షన్‌తో](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ఉపయోగించాలని మేము సిఫార్సు చేస్తున్నాము. అయితే, ఇది కేవలం సిఫార్సు మాత్రమే; తప్పనిసరి అవసరం కాదు

> **గమనిక**: కోర్సు రిపాజిటరీని VS Codeలో తెరిస్తే, ప్రాజెక్ట్‌ను కంటైనర్‌లో సెటప్ చేసుకునే అవకాశం ఉంటుంది. దీనికి కారణం కోర్సు రిపాజిటరీలో ఉన్న [ప్రత్యేకమైన `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) డైరెక్టరీ. దీని గురించి తర్వాత మరింత తెలుసుకుందాం.

> **గమనిక**: మీరు డైరెక్టరీని క్లోన్ చేసి VS Codeలో తెరిచిన తర్వాత, Python సపోర్ట్ ఎక్స్‌టెన్షన్‌ను ఇన్‌స్టాల్ చేయాలని అది ఆటోమేటిక్‌గా సూచిస్తుంది.

> **గమనిక**: రిపాజిటరీని కంటైనర్‌లో మళ్లీ తెరవాలని VS Code సూచిస్తే, మీ కంప్యూటర్‌లో ఇన్‌స్టాల్ చేసిన Python వెర్షన్‌ను ఉపయోగించడానికి ఆ అభ్యర్థనను తిరస్కరించండి.

### బ్రౌజర్‌లో Jupyterను ఉపయోగించడం

మీరు ప్రాజెక్ట్‌పై పని చేయడానికి [Jupyter ఎన్విరాన్‌మెంట్‌ను](https://jupyter.org?WT.mc_id=academic-105485-koreyst) నేరుగా మీ బ్రౌజర్‌లో కూడా ఉపయోగించవచ్చు. క్లాసిక్ Jupyter, [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) ఆటో-కంప్లీషన్, కోడ్ హైలైటింగ్ వంటి ఫీచర్లతో చక్కని డెవలప్‌మెంట్ ఎన్విరాన్‌మెంట్‌ను అందిస్తాయి.

Jupyterను స్థానికంగా ప్రారంభించడానికి, టెర్మినల్‌ను తెరవండి/కమాండ్ లైన్‌లో కోర్సు డైరెక్టరీకి వెళ్లి, ఈ ఆదేశాన్ని అమలు చేయండి:

```bash
jupyter notebook
```

లేదా

```bash
jupyterhub
```

ఇది Jupyter ఇన్‌స్టాన్స్‌ను ప్రారంభిస్తుంది; దాన్ని యాక్సెస్ చేయడానికి URL కమాండ్ లైన్ విండోలో కనిపిస్తుంది.

URLను యాక్సెస్ చేసిన తర్వాత, మీరు కోర్సు అవుట్‌లైన్‌ను చూడగలరు, ఏ `*.ipynb` ఫైల్‌కైనా వెళ్లగలరు. ఉదాహరణకు, `08-building-search-applications/python/oai-solution.ipynb`.

### కంటైనర్‌లో అమలు చేయడం

మీ కంప్యూటర్‌లో లేదా Codespaceలో అన్నింటినీ సెటప్ చేయడానికి ప్రత్యామ్నాయంగా, మీరు [కంటైనర్‌ను](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)ఉపయోగించవచ్చు. ప్రత్యేకమైన `.devcontainer` ఫోల్డర్ వల్ల VS Code ప్రాజెక్ట్‌ను కంటైనర్‌లో సెటప్ చేయగలదు. Codespaces వెలుపల దీన్ని ఉపయోగించడానికి Dockerను ఇన్‌స్టాల్ చేయాలి. నిజం చెప్పాలంటే, ఇందులో కొంత శ్రమ ఉంటుంది కాబట్టి, కంటైనర్‌లతో పని చేసిన అనుభవం ఉన్నవారికే దీన్ని సిఫార్సు చేస్తున్నాము.

GitHub Codespacesను ఉపయోగిస్తున్నప్పుడు మీ API కీలను సురక్షితంగా ఉంచుకోవడానికి ఉత్తమ మార్గాల్లో ఒకటి Codespace Secretsను ఉపయోగించడం. మరింత తెలుసుకోవడానికి ఈ గైడ్‌ను అనుసరించండి [Codespaces సీక్రెట్‌ల నిర్వహణ](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) గైడ్‌ను.


## పాఠాలు మరియు సాంకేతిక అవసరాలు

ఈ కోర్సులో జనరేటివ్ AI భావనలను వివరించే “Learn” పాఠాలు, అలాగే చేతితో కోడ్ రాసే ఉదాహరణలతో కూడిన “Build” పాఠాలు ఉన్నాయి. వీటిలో సాధ్యమైన చోట **Python** మరియు **TypeScript** ఉపయోగిస్తారు.

కోడింగ్ పాఠాల కోసం, మేము Microsoft Foundryలో Azure OpenAIని ఉపయోగిస్తాము. మీకు Azure సబ్‌స్క్రిప్షన్, API కీ అవసరం. యాక్సెస్ అందరికీ అందుబాటులో ఉంది—దరఖాస్తు అవసరం లేదు—కాబట్టి మీరు [Microsoft Foundry రిసోర్స్‌ను సృష్టించి, మోడల్‌ను డిప్లాయ్ చేయవచ్చు](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) మీ ఎండ్‌పాయింట్, కీని పొందడానికి.

ప్రతి కోడింగ్ పాఠంలో ఒక `README.md` ఫైల్ కూడా ఉంటుంది; అందులో ఏదీ అమలు చేయకుండానే కోడ్, అవుట్‌పుట్‌లను చూడవచ్చు.

## Azure OpenAI Serviceను మొదటిసారి ఉపయోగించడం

మీరు Azure OpenAI serviceతో మొదటిసారి పని చేస్తుంటే, ఎలా చేయాలో తెలిపే ఈ గైడ్‌ను అనుసరించండి [Azure OpenAI Service రిసోర్స్‌ను సృష్టించి, డిప్లాయ్ చేయడానికి.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI APIను మొదటిసారి ఉపయోగించడం

మీరు OpenAI APIతో మొదటిసారి పని చేస్తుంటే, ఎలా చేయాలో తెలిపే గైడ్‌ను అనుసరించండి [ఇంటర్‌ఫేస్‌ను సృష్టించి, ఉపయోగించడానికి.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## ఇతర అభ్యాసకులను కలవండి

మా అధికారిక [AI Community Discord సర్వర్‌లో](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) ఇతర అభ్యాసకులను కలవడానికి ఛానెల్‌లను సృష్టించాం. జనరేటివ్ AIలో తమ నైపుణ్యాలను పెంచుకోవాలనుకునే ఇతర పారిశ్రామికవేత్తలు, బిల్డర్లు, విద్యార్థులు, ఆసక్తిగల వారితో పరిచయాలు పెంచుకోవడానికి ఇది గొప్ప మార్గం.

[![Discord ఛానెల్‌లో చేరండి](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

అభ్యాసకులకు సహాయం చేయడానికి ప్రాజెక్ట్ బృందం కూడా ఈ Discord సర్వర్‌లో ఉంటుంది.

## సహకరించండి

ఈ కోర్సు ఓపెన్-సోర్స్ కార్యక్రమం. మెరుగుపరచాల్సిన అంశాలు లేదా సమస్యలు కనిపిస్తే, దయచేసి [Pull Requestను](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) సృష్టించండి లేదా [GitHub issueను](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

నమోదు చేయండి. ప్రాజెక్ట్ బృందం అన్ని సహకారాలను పర్యవేక్షిస్తుంది. ఓపెన్ సోర్స్‌కు సహకరించడం జనరేటివ్ AIలో మీ కెరీర్‌ను అభివృద్ధి చేసుకోవడానికి అద్భుతమైన మార్గం.

చాలా సహకారాలకు, మీరు కాంట్రిబ్యూటర్ లైసెన్స్ ఒప్పందానికి అంగీకరించాలి (CLA) దీనిలో మీ సహకారాన్ని ఉపయోగించుకునే హక్కులు మాకు ఇవ్వగల హక్కు మీకు ఉందని, నిజంగానే ఆ హక్కులను మాకు ఇస్తున్నారని ప్రకటిస్తారు. వివరాల కోసం, సందర్శించండి [CLA, కాంట్రిబ్యూటర్ లైసెన్స్ ఒప్పంద వెబ్‌సైట్‌ను](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

ముఖ్యం: ఈ రిపోలోని పాఠ్యాన్ని అనువదించేటప్పుడు, యంత్ర అనువాదాన్ని ఉపయోగించవద్దు. కమ్యూనిటీ ద్వారా అనువాదాలను ధృవీకరిస్తాము కాబట్టి, మీకు బాగా ప్రావీణ్యం ఉన్న భాషల్లో మాత్రమే అనువాదానికి స్వచ్ఛందంగా ముందుకు రండి.

మీరు Pull Request సమర్పించినప్పుడు, మీకు CLA అందించాల్సి ఉందో లేదో CLA-bot ఆటోమేటిక్‌గా నిర్ణయించి, PRకు తగిన వివరాలను జోడిస్తుంది (ఉదా., లేబుల్, వ్యాఖ్య). బాట్ అందించే సూచనలను అనుసరించండి. మా CLAను ఉపయోగించే అన్ని రిపాజిటరీల్లోనూ మీరు దీన్ని ఒక్కసారి మాత్రమే చేయాలి.

ఈ ప్రాజెక్ట్ స్వీకరించింది [Microsoft Open Source Code of Conductను](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). మరింత సమాచారం కోసం Code of Conduct FAQను చదవండి లేదా సంప్రదించండి [Email opencodeను](mailto:opencode@microsoft.com) అదనపు ప్రశ్నలు లేదా వ్యాఖ్యలు ఉంటే.

## ప్రారంభిద్దాం

ఈ కోర్సును పూర్తి చేయడానికి అవసరమైన దశలను ఇప్పుడు పూర్తి చేశారు కాబట్టి, మనం [జనరేటివ్ AI, LLMల పరిచయంతో ప్రారంభిద్దాం](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->