# ఈ కోర్సుతో ప్రారంభించండి

మీరు ఈ కోర్సును ప్రారంభించి, జనరేటివ్ AIతో ఏమి నిర్మించడానికి ప్రేరణ పొందుతారో చూడటానికి మేము ఎంతో ఆసక్తిగా ఉన్నాము!

మీరు విజయవంతం కావడానికి, ఈ పేజీలో సెటప్ దశలు, సాంకేతిక అవసరాలు, అవసరమైతే సహాయం ఎక్కడ పొందాలో వివరించాం.

## సెటప్ దశలు

ఈ కోర్సును ప్రారంభించడానికి, మీరు ఈ క్రింది దశలను పూర్తి చేయాలి.

ముందుగా మీ **మోడల్** ఎక్కడ నడుస్తుందో ఎంచుకోండి. మీ ల్యాప్‌టాప్‌లో Python నడిపినంత మాత్రాన పాఠం
ఆఫ్‌లైన్‌లో ఉంటుందని కాదు: క్లౌడ్ నమూనాలు ఇప్పటికీ అభ్యర్థనలను
వాటి కాన్ఫిగర్ చేసిన ప్రొవైడర్‌కు పంపుతాయి. మోడల్‌ను ఎంచుకునే లేదా డిప్లాయ్‌మెంట్‌కు చెల్లించే ముందు [ప్రొవైడర్ మరియు లైఫ్‌సైకిల్ గైడ్‌ను](./03-providers.md?WT.mc_id=academic-105485-koreyst)
చూడండి.

| మీ లక్ష్యం | ప్రారంభించడానికి |
| --- | --- |
| Microsoft Foundry క్లౌడ్ మోడళ్లను ఉపయోగించడం | అనుసరించండి: [క్లౌడ్ ప్రొవైడర్ సెటప్](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). ప్రతి మోడల్‌కు డిప్లాయ్‌మెంట్, అనుమతించబడిన ప్రమాణీకరణ పద్ధతి, లైఫ్‌సైకిల్ తనిఖీ అవసరం. |
| API కీలు నిలిపివేసిన Foundry వనరును ఉపయోగించడం | ఉపయోగించండి: [కీ అవసరం లేని Lesson 06 Python నమూనా](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) లేదా Lesson 17 స్వంత సెటప్. ఇతర కీ-ఆధారిత నమూనాలను మార్చాలి; CLIలో సైన్ ఇన్ చేయడం మాత్రమే వాటి ప్రమాణీకరణను మార్చదు. |
| డౌన్‌లోడ్ చేసిన మోడల్‌ను మీ పరికరంలో పరిశీలించడం | అనుసరించండి: [Foundry Local టెక్స్ట్ డయాగ్నస్టిక్](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). ఇది ఐచ్ఛిక ప్రివ్యూ తనిఖీ మాత్రమే; ఆరు నెలల పాటు ఆమోదించబడిన క్లౌడ్ ల్యాబ్‌లకు ప్రత్యామ్నాయం కాదు. దీన్ని Codespaces వెలుపల, స్థానికంగా నడపండి. |

### 1. ఈ రిపోజిటరీని ఫోర్క్ చేయండి

[ఈ మొత్తం రిపోజిటరీని ఫోర్క్ చేసి](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) ఏ కోడ్‌నైనా మార్చి సవాళ్లను పూర్తి చేయగలిగేలా మీ GitHub ఖాతాకు జోడించండి. మీరు [స్టార్ (🌟) కూడా చేయవచ్చు](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) దీన్ని, సంబంధిత రిపోజిటరీలను సులభంగా కనుగొనడానికి.

### 2. Codespace సృష్టించండి

కోడ్‌ను నడుపుతున్నప్పుడు డిపెండెన్సీ సమస్యలను నివారించడానికి, ఈ కోర్సును [GitHub Codespacesలో](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

మీ ఫోర్క్‌లో: **Code -> Codespaces -> New on main**

![Codespace సృష్టించడానికి బటన్లు చూపించే డైలాగ్](../../../translated_images/te/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI ఉదాహరణల కోసం సీక్రెట్ జోడించండి

1. ⚙️ గేర్ చిహ్నం -> Command Pallete-> Codespaces : Manage user secret -> కొత్త సీక్రెట్ జోడించండి.
2. పేరు OPENAI_API_KEY, మీ కీని అతికించి, Save నొక్కండి.

దీనికి [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ఈ API కీ దశను దాటవేయండి. దీని Python, .NET నమూనాలు Foundry ప్రాజెక్ట్‌తో Microsoft Entra ID సైన్-ఇన్‌ను ఉపయోగిస్తాయి. Python 3.12+తో సహా, పాఠంలోని డిపెండెన్సీ మరియు ఎన్విరాన్‌మెంట్ సెటప్‌ను అనుసరించండి (3.14.11 సిఫార్సు చేయబడింది) లేదా .NET 8 SDK లేదా తదుపరి వెర్షన్‌ను ఉపయోగించండి.

### 3. తర్వాత ఏమిటి?

| నేను…          | ఇక్కడికి వెళ్లాలనుకుంటున్నాను…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Lesson 1 ప్రారంభించండి      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ఆఫ్‌లైన్‌లో పని చేయండి        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM ప్రొవైడర్‌ను సెటప్ చేయండి | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| ఇతర అభ్యాసకులను కలవండి | [మా Discordలో చేరండి](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## సమస్యల పరిష్కారం


| సమస్య లక్షణం                                   | పరిష్కారం                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| కంటైనర్ బిల్డ్ నిలిచిపోయింది > 10 నిమిషాలు            | **Codespaces ➜ “Rebuild Container”**                            |
| `python: command not found`               | Terminal కనెక్ట్ కాలేదా? క్లిక్ చేయండి **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI నుండి            | తప్పు / గడువు ముగిసింది `OPENAI_API_KEY`                                |
| VS Codeలో “Dev container mounting…” కనిపిస్తోంది   | బ్రౌజర్ ట్యాబ్‌ను రిఫ్రెష్ చేయండి—కొన్నిసార్లు Codespaces కనెక్షన్‌ను కోల్పోతుంది   |
| Notebook కెర్నల్ కనిపించడం లేదు                   | Notebook మెను ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-ఆధారిత సిస్టమ్‌లు:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **సవరించండి `.env` ఫైల్**: తెరవండి `.env` టెక్స్ట్ ఎడిటర్‌లో ఫైల్‌ను (ఉదా., VS Code, Notepad++ లేదా మరే ఇతర ఎడిటర్‌లో). ఫైల్‌లో ఈ క్రింది పంక్తులను జోడించి, ప్లేస్‌హోల్డర్ల స్థానంలో మీ Microsoft Foundry Models ఎండ్‌పాయింట్, కీని ఉంచండి (వీటిని ఎలా పొందాలో [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) చూడండి:):

   > **గమనిక:** ఉపయోగించండి [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) హోస్ట్ చేసిన మోడళ్ల కోసం. [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) మోడల్ API కీలకు బదులుగా Microsoft Entra IDని ఉపయోగిస్తుంది; ఆ పాఠానికి సంబంధించిన సెటప్‌ను అనుసరించండి.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ఫైల్‌ను సేవ్ చేయండి**: మార్పులను సేవ్ చేసి టెక్స్ట్ ఎడిటర్‌ను మూసివేయండి.

5. **ఇన్‌స్టాల్ చేయండి `python-dotenv`**: మీరు ఇప్పటికే ఇన్‌స్టాల్ చేయకపోతే, ఈ `python-dotenv` ప్యాకేజీని ఇన్‌స్టాల్ చేయాలి. ఇది ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను `.env` ఫైల్ నుంచి మీ Python అప్లికేషన్‌లోకి లోడ్ చేస్తుంది. దీన్ని ఈ విధంగా ఇన్‌స్టాల్ చేయవచ్చు `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **మీ Python స్క్రిప్ట్‌లో ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను లోడ్ చేయండి**: మీ Python స్క్రిప్ట్‌లో, ఈ `python-dotenv` ప్యాకేజీని ఉపయోగించి ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను `.env` ఫైల్ నుంచి లోడ్ చేయండి:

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

అంతే! మీరు విజయవంతంగా సృష్టించారు `.env` ఫైల్‌ను, మీ Microsoft Foundry Models ఆధారాలను జోడించి, వాటిని మీ Python అప్లికేషన్‌లోకి లోడ్ చేశారు.

## మీ కంప్యూటర్‌లో స్థానికంగా ఎలా నడపాలి

Python ఉదాహరణలను స్థానికంగా నడపడానికి, [Python 3.14.11ను ఇన్‌స్టాల్ చేసి](https://www.python.org/downloads/release/python-31411/) ఈ [స్థానిక సెటప్ గైడ్‌ను](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)అనుసరించండి. కోర్సుకు కనీసం Python 3.12 అవసరం. Lesson 17కు స్వంత డిపెండెన్సీలు ఉన్నాయి; దాని .NET ప్రత్యామ్నాయానికి .NET 8 SDK లేదా తదుపరి వెర్షన్ అవసరం.

తర్వాత రిపోజిటరీని ఉపయోగించడానికి, దాన్ని క్లోన్ చేయాలి:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

అన్నీ చెక్‌అవుట్ అయిన తర్వాత, మీరు ప్రారంభించవచ్చు!

## ఐచ్ఛిక దశలు

### Minicondaను ఇన్‌స్టాల్ చేయడం

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ఇన్‌స్టాల్ చేయడానికి ఉపయోగించే తేలికపాటి ఇన్‌స్టాలర్ [Condaను](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythonను, అలాగే కొన్ని ప్యాకేజీలను.
Conda అనేది ప్యాకేజీ మేనేజర్. ఇది వేర్వేరు Python [**వర్చువల్ ఎన్విరాన్‌మెంట్‌ల**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) మరియు ప్యాకేజీల మధ్య సెటప్ చేసుకోవడం, మారడం సులభం చేస్తుంది. దీని ద్వారా అందుబాటులో లేని ప్యాకేజీలను ఇన్‌స్టాల్ చేయడానికీ ఉపయోగపడుతుంది `pip`.

దీన్ని సెటప్ చేయడానికి, మీరు [MiniConda ఇన్‌స్టాలేషన్ గైడ్‌ను](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) అనుసరించవచ్చు.

Miniconda ఇన్‌స్టాల్ చేసిన తర్వాత, మీరు క్లోన్ చేయాలి [రిపోజిటరీని](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ఇప్పటికే చేయకపోతే)

అందించిన `.devcontainer/environment.yml` ఫైల్‌ను ఉపయోగించండి. ఇది అందుబాటులో ఉన్న తాజా Python
3.14 ప్యాచ్ వెర్షన్‌ను Conda యొక్క `defaults` ఛానెల్‌లో ఎంచుకుంటుంది:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda విడుదలలు Python.org కంటే ఆలస్యంగా రావచ్చు. ఖచ్చితమైన Python 3.14.11 విడుదలను ఉపయోగించడానికి,
స్థానిక Python ఎంపికను [స్థానిక సెటప్ గైడ్‌లో](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
అనుసరించండి. స్వంత requirements ఫైల్ ఉన్న పాఠం కోసం, ప్రత్యేక ఎన్విరాన్‌మెంట్‌ను సృష్టించి,
SDK స్టాక్‌లను కలపకుండా ఆ requirementsను ఇన్‌స్టాల్ చేయండి.

ఇది పూర్తయిన తర్వాత, కమాండ్ లైన్/టెర్మినల్‌లో

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

ఏవైనా సమస్యలు ఎదురైతే, [Conda ఎన్విరాన్‌మెంట్‌ల గైడ్‌ను](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) సూచనగా చూడండి.

### Python సపోర్ట్ ఎక్స్‌టెన్షన్‌తో Visual Studio Codeను ఉపయోగించడం

ఈ కోర్సు కోసం, [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) ఎడిటర్‌తో పాటు, [Python సపోర్ట్ ఎక్స్‌టెన్షన్‌ను](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ఇన్‌స్టాల్ చేసుకోవాలని మేము సిఫార్సు చేస్తున్నాము. అయితే, ఇది కేవలం సిఫార్సు మాత్రమే; తప్పనిసరి అవసరం కాదు.

> **గమనిక**: కోర్సు రిపోజిటరీని VS Codeలో తెరిస్తే, ప్రాజెక్ట్‌ను కంటైనర్‌లో సెటప్ చేసుకునే అవకాశం ఉంటుంది. ఎందుకంటే కోర్సు రిపోజిటరీలో [ప్రత్యేకమైన `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) డైరెక్టరీ ఉంది. దీని గురించి తర్వాత మరింత తెలుసుకుందాం.

> **గమనిక**: మీరు రిపోజిటరీని క్లోన్ చేసి VS Codeలో తెరిచిన తర్వాత, Python సపోర్ట్ ఎక్స్‌టెన్షన్‌ను ఇన్‌స్టాల్ చేయమని అది స్వయంచాలకంగా సూచిస్తుంది.

> **గమనిక**: రిపోజిటరీని కంటైనర్‌లో మళ్లీ తెరవమని VS Code సూచిస్తే, స్థానికంగా ఇన్‌స్టాల్ చేసిన Python వెర్షన్‌ను ఉపయోగించడానికి ఆ అభ్యర్థనను తిరస్కరించండి.

### బ్రౌజర్‌లో Jupyterను ఉపయోగించడం

మీరు ప్రాజెక్ట్‌పై [Jupyter ఎన్విరాన్‌మెంట్‌ను](https://jupyter.org?WT.mc_id=academic-105485-koreyst) నేరుగా మీ బ్రౌజర్‌లో ఉపయోగించి కూడా పని చేయవచ్చు. క్లాసిక్ Jupyterతో పాటు [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) ఆటో-కంప్లీషన్, కోడ్ హైలైటింగ్ వంటి ఫీచర్లతో చాలా సౌకర్యవంతమైన డెవలప్‌మెంట్ ఎన్విరాన్‌మెంట్‌ను అందిస్తాయి.

స్థానికంగా Jupyterను ప్రారంభించడానికి, టెర్మినల్/కమాండ్ లైన్‌ను తెరిచి, కోర్సు డైరెక్టరీకి వెళ్లి, ఈ ఆదేశాన్ని అమలు చేయండి:

```bash
jupyter notebook
```

లేదా

```bash
jupyterhub
```

ఇది Jupyter ఇన్‌స్టాన్స్‌ను ప్రారంభిస్తుంది; దాన్ని యాక్సెస్ చేయడానికి URL కమాండ్ లైన్ విండోలో కనిపిస్తుంది.

URLను యాక్సెస్ చేసిన తర్వాత, మీరు కోర్సు అవుట్‌లైన్‌ను చూడగలరు, ఏ `*.ipynb` ఫైల్‌కైనా వెళ్లగలరు. ఉదాహరణకు, `08-building-search-applications/python/oai-solution.ipynb`.

### కంటైనర్‌లో నడపడం

మీ కంప్యూటర్‌లో లేదా Codespaceలో అన్నింటినీ సెటప్ చేయడానికి బదులుగా, [కంటైనర్‌ను](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)ఉపయోగించవచ్చు. కోర్సు రిపోజిటరీలోని ప్రత్యేక `.devcontainer` ఫోల్డర్ ద్వారా VS Code ప్రాజెక్ట్‌ను కంటైనర్‌లో సెటప్ చేయగలదు. Codespaces వెలుపల దీన్ని ఉపయోగించడానికి Dockerను ఇన్‌స్టాల్ చేయాలి; నిజం చెప్పాలంటే దీనికి కొంత శ్రమ అవసరం. కాబట్టి కంటైనర్‌లతో పని చేసిన అనుభవం ఉన్నవారికే దీన్ని సిఫార్సు చేస్తున్నాము.

GitHub Codespacesను ఉపయోగిస్తున్నప్పుడు మీ API కీలను సురక్షితంగా ఉంచడానికి ఉత్తమ మార్గాల్లో ఒకటి Codespace Secretsను ఉపయోగించడం. మరింత తెలుసుకోవడానికి [Codespaces సీక్రెట్‌ల నిర్వహణ](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) గైడ్‌ను అనుసరించండి.


## పాఠాలు మరియు సాంకేతిక అవసరాలు

ఈ కోర్సులో జనరేటివ్ AI భావనలను వివరించే “Learn” పాఠాలు, ప్రాయోగిక కోడ్ ఉదాహరణలతో కూడిన “Build” పాఠాలు ఉన్నాయి. వీటిలో సాధ్యమైన చోట్ల **Python** మరియు **TypeScript** ఉపయోగిస్తారు.

చాలా కోడింగ్ పాఠాలు Microsoft Foundryలో Azure OpenAIని ఉపయోగిస్తాయి. మీకు Azure
సబ్‌స్క్రిప్షన్, అర్హత కలిగిన మోడల్ డిప్లాయ్‌మెంట్, ఆ నమూనా మద్దతిచ్చే ప్రమాణీకరణ పద్ధతి అవసరం.
మోడల్ యాక్సెస్, ప్రాంతం, కోటా, లైఫ్‌సైకిల్ మారుతూ ఉంటాయి. ఈ
[ప్రొవైడర్ సెటప్‌ను](./03-providers.md?WT.mc_id=academic-105485-koreyst) అనుసరించండి;
ప్రతి వనరు API కీలను అనుమతిస్తుందని లేదా కేటలాగ్‌లోని ప్రతి మోడల్‌ను డిప్లాయ్ చేయవచ్చని భావించవద్దు.

ప్రతి కోడింగ్ పాఠంలో ఒక `README.md` ఫైల్ కూడా ఉంటుంది. దానిలో కోడ్, అవుట్‌పుట్‌లను ఏదీ నడపకుండానే చూడవచ్చు.

## Azure OpenAI Serviceను మొదటిసారి ఉపయోగించడం

మీరు Azure OpenAI Serviceతో మొదటిసారి పని చేస్తుంటే, ఎలా [Azure OpenAI Service వనరును సృష్టించి డిప్లాయ్ చేయాలో ఈ గైడ్‌ను అనుసరించండి.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI APIని మొదటిసారి ఉపయోగించడం

మీరు OpenAI APIతో మొదటిసారి పని చేస్తుంటే, ఎలా [ఇంటర్‌ఫేస్‌ను సృష్టించి ఉపయోగించాలో ఈ గైడ్‌ను అనుసరించండి.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## ఇతర అభ్యాసకులను కలవండి

ఇతర అభ్యాసకులను కలవడానికి, మా అధికారిక [AI Community Discord సర్వర్‌లో](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) ఛానెల్‌లను సృష్టించాము. జనరేటివ్ AIలో తమ నైపుణ్యాలను పెంచుకోవాలనుకునే సారూప్య ఆలోచనలు కలిగిన వ్యాపారవేత్తలు, బిల్డర్లు, విద్యార్థులు, ఇతరులతో పరిచయాలు పెంచుకోవడానికి ఇది గొప్ప మార్గం.

[![Discord ఛానెల్‌లో చేరండి](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

అభ్యాసకులకు సహాయం చేయడానికి ప్రాజెక్ట్ బృందం కూడా ఈ Discord సర్వర్‌లో ఉంటుంది.

## సహకరించండి

ఈ కోర్సు ఓపెన్-సోర్స్ కార్యక్రమం. మెరుగుపరచాల్సిన అంశాలు లేదా సమస్యలు కనిపిస్తే, దయచేసి [Pull Requestను](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) సృష్టించండి లేదా [GitHub సమస్యను](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

నమోదు చేయండి. ప్రాజెక్ట్ బృందం అన్ని సహకారాలను పరిశీలిస్తుంది. ఓపెన్ సోర్స్‌కు సహకరించడం జనరేటివ్ AIలో మీ కెరీర్‌ను నిర్మించుకోవడానికి అద్భుతమైన మార్గం.

చాలా సహకారాల కోసం, మీరు Contributor License Agreementకు అంగీకరించాలి (CLA) మీ సహకారాన్ని ఉపయోగించుకునే హక్కులు మాకు మంజూరు చేసే అధికారం మీకు ఉందని, మీరు నిజంగా ఆ హక్కులను మాకు మంజూరు చేస్తున్నారని ప్రకటిస్తుంది. వివరాల కోసం సందర్శించండి [CLA, Contributor License Agreement వెబ్‌సైట్‌ను.](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

ముఖ్యమైనది: ఈ రిపోజిటరీలోని వచనాన్ని అనువదించేటప్పుడు, యంత్ర అనువాదాన్ని ఉపయోగించవద్దు. కమ్యూనిటీ ద్వారా అనువాదాలను ధృవీకరిస్తాము; కాబట్టి మీకు ప్రావీణ్యం ఉన్న భాషల్లో మాత్రమే అనువాదాలకు స్వచ్ఛందంగా ముందుకు రండి.

మీరు Pull Request సమర్పించినప్పుడు, మీకు CLA అందించాల్సిన అవసరం ఉందో లేదో CLA-bot స్వయంచాలకంగా నిర్ణయించి, PRను తగిన విధంగా గుర్తిస్తుంది (ఉదా., లేబుల్, వ్యాఖ్య). బాట్ అందించే సూచనలను అనుసరించండి. మా CLAను ఉపయోగించే అన్ని రిపోజిటరీలలో ఇది ఒక్కసారి మాత్రమే చేయాలి.

ఈ ప్రాజెక్ట్ స్వీకరించినది [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). మరింత సమాచారం కోసం Code of Conduct FAQని చదవండి లేదా సంప్రదించండి [Email opencode](mailto:opencode@microsoft.com) అదనపు ప్రశ్నలు లేదా వ్యాఖ్యలు ఉంటే.

## ప్రారంభిద్దాం

ఇప్పుడు ఈ కోర్సును పూర్తి చేయడానికి అవసరమైన దశలను పూర్తి చేసినందున, ప్రారంభిద్దాం [జనరేటివ్ AI మరియు LLMల పరిచయంతో](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->