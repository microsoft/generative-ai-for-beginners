# ఈ కోర్సును ప్రారంభించండి

మీరు ఈ కోర్సును ప్రారంభించి, జనరేటివ్ AIతో ఏమి రూపొందించడానికి ప్రేరణ పొందుతారో చూడటానికి మేము ఎంతో ఉత్సాహంగా ఉన్నాము!

మీరు విజయవంతంగా కోర్సును పూర్తి చేయడానికి, ఈ పేజీలో సెటప్ దశలు, సాంకేతిక అవసరాలు, అవసరమైతే సహాయం ఎక్కడ పొందాలో వివరించాం.

## సెటప్ దశలు

ఈ కోర్సును ప్రారంభించడానికి, మీరు ఈ క్రింది దశలను పూర్తి చేయాలి.

### 1. ఈ రిపోను Fork చేయండి

[ఈ మొత్తం రిపోను Fork చేయండి](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) మీ GitHub ఖాతాకు, కోడ్‌ను మార్చి ఛాలెంజ్‌లను పూర్తి చేయగలిగేలా. మీరు ఈ రిపోను, సంబంధిత రిపోలను సులభంగా కనుగొనడానికి [స్టార్ (🌟) ఈ రిపోకు](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) కూడా చేయవచ్చు.

### 2. Codespace సృష్టించండి

కోడ్‌ను అమలు చేస్తున్నప్పుడు డిపెండెన్సీ సమస్యలను నివారించడానికి, ఈ కోర్సును [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

లో మీ forkలో: **Code -> Codespaces -> New on main**

![Codespace సృష్టించడానికి బటన్లు చూపించే డైలాగ్](../../../translated_images/te/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI ఉదాహరణల కోసం రహస్యాన్ని జోడించండి

1. ⚙️ గేర్ చిహ్నం -> Command Pallete-> Codespaces : Manage user secret -> కొత్త రహస్యాన్ని జోడించండి.
2. పేరు OPENAI_API_KEY, మీ కీని అతికించి, Save నొక్కండి.

కోసం [పాఠం 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ఈ API కీ దశను దాటవేయండి. దీని Python మరియు .NET నమూనాలు Foundry ప్రాజెక్ట్‌తో Microsoft Entra ID సైన్-ఇన్‌ను ఉపయోగిస్తాయి. Python 3.12+ సహా, పాఠంలోని స్వంత డిపెండెన్సీ మరియు ఎన్విరాన్‌మెంట్ సెటప్‌ను అనుసరించండి (3.14.11 సిఫార్సు చేయబడింది) లేదా .NET 8 SDK లేదా తదుపరిది.

### 3. తర్వాత ఏమిటి?

| నాకు కావాల్సింది…          | వెళ్లాల్సిన చోటు…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| పాఠం 1 ప్రారంభించండి      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ఆఫ్‌లైన్‌లో పని చేయండి        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM ప్రొవైడర్‌ను సెటప్ చేయండి | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| ఇతర అభ్యాసకులను కలవండి | [మా Discordలో చేరండి](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## సమస్య పరిష్కారం


| లక్షణం                                   | పరిష్కారం                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| కంటైనర్ నిర్మాణం నిలిచిపోయింది > 10 నిమిషాలు            | **Codespaces ➜ “Rebuild Container””**                            |
| `python: command not found`               | టెర్మినల్ కనెక్ట్ కాలేదు; క్లిక్ చేయండి **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI నుండి            | తప్పు / గడువు ముగిసిన `OPENAI_API_KEY`                                |
| VS Codeలో “Dev container mounting…” చూపిస్తోంది   | బ్రౌజర్ ట్యాబ్‌ను రిఫ్రెష్ చేయండి—Codespaces కొన్నిసార్లు కనెక్షన్‌ను కోల్పోతుంది   |
| నోట్‌బుక్ కెర్నల్ కనిపించడం లేదు                   | నోట్‌బుక్ మెను ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-ఆధారిత సిస్టమ్‌లు:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **సవరించండి `.env` ఫైల్‌ను**: తెరవండి `.env` ఫైల్‌ను టెక్స్ట్ ఎడిటర్‌లో (ఉదా., VS Code, Notepad++ లేదా మరేదైనా ఎడిటర్)లో. ప్లేస్‌హోల్డర్‌ల స్థానంలో మీ Microsoft Foundry Models ఎండ్‌పాయింట్, కీని ఉంచి, ఈ క్రింది పంక్తులను ఫైల్‌కు జోడించండి (వీటిని ఎలా పొందాలో [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) చూడండి):

   > **గమనిక:** ఉపయోగించండి [Microsoft Foundry Modelsను](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) హోస్ట్ చేయబడిన మోడళ్ల కోసం. [పాఠం 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) మోడల్ API కీలకు బదులుగా Microsoft Entra IDని ఉపయోగిస్తుంది; ఆ పాఠానికి ప్రత్యేకమైన సెటప్‌ను అనుసరించండి.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ఫైల్‌ను సేవ్ చేయండి**: మార్పులను సేవ్ చేసి, టెక్స్ట్ ఎడిటర్‌ను మూసివేయండి.

5. **ఇన్‌స్టాల్ చేయండి `python-dotenv`**: మీరు ఇప్పటికే ఇన్‌స్టాల్ చేయకపోతే, ఎన్విరాన్‌మెంట్ వేరియబుల్‌లను `python-dotenv` ఫైల్‌ నుంచి మీ Python అప్లికేషన్‌లోకి లోడ్ చేయడానికి `.env` ప్యాకేజీని ఇన్‌స్టాల్ చేయాలి. దీన్ని ఈ విధంగా ఇన్‌స్టాల్ చేయవచ్చు `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **మీ Python స్క్రిప్ట్‌లో ఎన్విరాన్‌మెంట్ వేరియబుల్‌లను లోడ్ చేయండి**: మీ Python స్క్రిప్ట్‌లో, ఈ `python-dotenv` ఫైల్‌ నుంచి ఎన్విరాన్‌మెంట్ వేరియబుల్‌లను లోడ్ చేయడానికి ప్యాకేజీని `.env` ఉపయోగించండి:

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

అంతే! మీరు విజయవంతంగా `.env` ఫైల్‌ను సృష్టించి, మీ Microsoft Foundry Models ఆధారాలను జోడించి, వాటిని మీ Python అప్లికేషన్‌లోకి లోడ్ చేశారు.

## మీ కంప్యూటర్‌లో స్థానికంగా ఎలా అమలు చేయాలి

Python ఉదాహరణలను స్థానికంగా అమలు చేయడానికి, [Python 3.14.11ను ఇన్‌స్టాల్ చేసి](https://www.python.org/downloads/release/python-31411/) స్థానిక సెటప్ గైడ్‌ను [అనుసరించండి](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). కోర్సుకు కనీసం Python 3.12 అవసరం. పాఠం 17కు దాని స్వంత డిపెండెన్సీలు ఉన్నాయి; దాని .NET ప్రత్యామ్నాయానికి .NET 8 SDK లేదా తదుపరిది అవసరం.

ఆ తర్వాత రిపోను ఉపయోగించడానికి, దాన్ని క్లోన్ చేయాలి:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

అన్ని ఫైళ్లను చెక్‌అవుట్ చేసిన తర్వాత, మీరు ప్రారంభించవచ్చు!

## ఐచ్ఛిక దశలు

### Minicondaను ఇన్‌స్టాల్ చేయడం

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ఇన్‌స్టాల్ చేయడానికి తేలికపాటి ఇన్‌స్టాలర్ [Condaను](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythonతో పాటు కొన్ని ప్యాకేజీలను కూడా ఇన్‌స్టాల్ చేయడానికి ఉపయోగపడుతుంది.
Conda అనేది ప్యాకేజీ మేనేజర్. ఇది వేర్వేరు Python [**వర్చువల్ ఎన్విరాన్‌మెంట్‌ల**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) మధ్య సెటప్ చేయడం, మారడం సులభం చేస్తుంది. దీని ద్వారా అందుబాటులో లేని ప్యాకేజీలను కూడా ఇన్‌స్టాల్ చేయవచ్చు `pip`.

దీన్ని సెటప్ చేయడానికి, [MiniConda ఇన్‌స్టాలేషన్ గైడ్‌ను](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) అనుసరించవచ్చు.

Miniconda ఇన్‌స్టాల్ చేసిన తర్వాత, మీరు [రిపోను](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ఇప్పటికే క్లోన్ చేయకపోతే, క్లోన్ చేయాలి)

అందించిన `.devcontainer/environment.yml` ఫైల్‌ను ఉపయోగించండి. ఇది Conda యొక్క
ఛానెల్‌లో అందుబాటులో ఉన్న తాజా Python 3.14 ప్యాచ్‌ను `defaults` ఎంచుకుంటుంది:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda విడుదలలు Python.org విడుదలల కంటే ఆలస్యంగా అందుబాటులోకి రావచ్చు. ఖచ్చితమైన Python 3.14.11 విడుదలను ఉపయోగించడానికి,
స్థానిక సెటప్ గైడ్‌లోని స్థానిక Python ఎంపికను [అనుసరించండి](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
సొంత requirements ఫైల్ ఉన్న పాఠం కోసం, ప్రత్యేక ఎన్విరాన్‌మెంట్‌ను సృష్టించి,
SDK స్టాక్‌లను కలపకుండా ఆ requirementsను ఇన్‌స్టాల్ చేయండి.

అది పూర్తయిన తర్వాత, మీ కమాండ్ లైన్‌లో కింది ఆదేశాలను అమలు చేసి Conda ఎన్విరాన్‌మెంట్‌ను సృష్టించవచ్చు/టెర్మినల్‌లో

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

ఏవైనా సమస్యలు ఎదురైతే, [Conda ఎన్విరాన్‌మెంట్‌ల గైడ్‌ను](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) చూడండి.

### Python సపోర్ట్ ఎక్స్‌టెన్షన్‌తో Visual Studio Codeను ఉపయోగించడం

ఈ కోర్సు కోసం, [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) ఎడిటర్‌తో పాటు [Python సపోర్ట్ ఎక్స్‌టెన్షన్‌ను](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ఇన్‌స్టాల్ చేసుకోవాలని సిఫార్సు చేస్తున్నాం. అయితే, ఇది కేవలం సిఫార్సు మాత్రమే; తప్పనిసరి అవసరం కాదు

> **గమనిక**: కోర్సు రిపోను VS Codeలో తెరిస్తే, ప్రాజెక్ట్‌ను కంటైనర్‌లో సెటప్ చేసుకునే అవకాశం ఉంటుంది. దీనికి కారణం కోర్సు రిపోలో ఉన్న [ప్రత్యేక `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) డైరెక్టరీ. దీని గురించి తరువాత మరింత తెలుసుకుందాం.

> **గమనిక**: మీరు డైరెక్టరీని క్లోన్ చేసి VS Codeలో తెరిచిన తర్వాత, Python సపోర్ట్ ఎక్స్‌టెన్షన్‌ను ఇన్‌స్టాల్ చేయమని అది స్వయంచాలకంగా సూచిస్తుంది.

> **గమనిక**: రిపోను కంటైనర్‌లో మళ్లీ తెరవమని VS Code సూచిస్తే, స్థానికంగా ఇన్‌స్టాల్ చేసిన Python వెర్షన్‌ను ఉపయోగించడానికి ఆ అభ్యర్థనను తిరస్కరించండి.

### బ్రౌజర్‌లో Jupyterను ఉపయోగించడం

మీరు ఈ [Jupyter ఎన్విరాన్‌మెంట్‌ను](https://jupyter.org?WT.mc_id=academic-105485-koreyst) నేరుగా మీ బ్రౌజర్‌లో ఉపయోగించి కూడా ప్రాజెక్ట్‌పై పని చేయవచ్చు. క్లాసిక్ Jupyter, [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) ఆటో-కంప్లీషన్, కోడ్ హైలైటింగ్ వంటి ఫీచర్లతో చక్కని అభివృద్ధి వాతావరణాన్ని అందిస్తాయి.

Jupyterను స్థానికంగా ప్రారంభించడానికి, టెర్మినల్‌కి వెళ్లి/కమాండ్ లైన్‌లో కోర్సు డైరెక్టరీకి వెళ్లి, ఈ ఆదేశాన్ని అమలు చేయండి:

```bash
jupyter notebook
```

లేదా

```bash
jupyterhub
```

ఇది Jupyterను ప్రారంభిస్తుంది; దాన్ని యాక్సెస్ చేయడానికి URL కమాండ్ లైన్ విండోలో చూపబడుతుంది.

URLను యాక్సెస్ చేసిన తర్వాత, మీరు కోర్సు రూపురేఖలను చూడగలరు, ఏదైనా `*.ipynb` ఫైల్‌కు వెళ్లగలరు. ఉదాహరణకు, `08-building-search-applications/python/oai-solution.ipynb`.

### కంటైనర్‌లో అమలు చేయడం

మీ కంప్యూటర్‌లో లేదా Codespaceలో అన్నింటినీ సెటప్ చేయడానికి ప్రత్యామ్నాయంగా, [కంటైనర్‌ను](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)ఉపయోగించవచ్చు. కోర్సు రిపోలోని ప్రత్యేక `.devcontainer` ఫోల్డర్ వల్ల VS Code ప్రాజెక్ట్‌ను కంటైనర్‌లో సెటప్ చేయగలదు. Codespaces వెలుపల దీన్ని ఉపయోగించడానికి Dockerను ఇన్‌స్టాల్ చేయాలి. నిజం చెప్పాలంటే, దీనికి కొంత శ్రమ అవసరం కాబట్టి, కంటైనర్‌లతో పని చేసిన అనుభవం ఉన్నవారికే దీన్ని సిఫార్సు చేస్తున్నాం.

GitHub Codespacesను ఉపయోగిస్తున్నప్పుడు మీ API కీలను సురక్షితంగా ఉంచడానికి ఉత్తమమైన మార్గాల్లో ఒకటి Codespace Secretsను ఉపయోగించడం. మరింత తెలుసుకోవడానికి, [Codespaces సీక్రెట్‌ల నిర్వహణ](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) గైడ్‌ను అనుసరించండి.


## పాఠాలు మరియు సాంకేతిక అవసరాలు

ఈ కోర్సులో జనరేటివ్ AI భావనలను వివరించే “Learn” పాఠాలు, సాధ్యమైన చోట **Python** మరియు **TypeScript** భాషల్లో ప్రాక్టికల్ కోడ్ ఉదాహరణలతో కూడిన “Build” పాఠాలు ఉన్నాయి.

కోడింగ్ పాఠాల కోసం, Microsoft Foundryలో Azure OpenAIని ఉపయోగిస్తాం. మీకు Azure సబ్‌స్క్రిప్షన్, API కీ అవసరం. అప్లికేషన్ అవసరం లేకుండా యాక్సెస్ అందుబాటులో ఉంది—కాబట్టి మీరు [Microsoft Foundry రిసోర్స్‌ను సృష్టించి, మోడల్‌ను డిప్లాయ్ చేయవచ్చు](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) మీ ఎండ్‌పాయింట్, కీని పొందడానికి.

ప్రతి కోడింగ్ పాఠంలో `README.md` ఫైల్ కూడా ఉంటుంది. అందులో కోడ్, అవుట్‌పుట్‌లను ఏదీ అమలు చేయకుండానే చూడవచ్చు.

## Azure OpenAI సర్వీస్‌ను మొదటిసారి ఉపయోగించడం

మీరు Azure OpenAI సర్వీస్‌ను మొదటిసారి ఉపయోగిస్తుంటే, [Azure OpenAI సర్వీస్ రిసోర్స్‌ను ఎలా సృష్టించి డిప్లాయ్ చేయాలో తెలిపే ఈ గైడ్‌ను అనుసరించండి.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI APIని మొదటిసారి ఉపయోగించడం

మీరు OpenAI APIని మొదటిసారి ఉపయోగిస్తుంటే, [ఇంటర్‌ఫేస్‌ను ఎలా సృష్టించి ఉపయోగించాలో తెలిపే గైడ్‌ను అనుసరించండి.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## ఇతర అభ్యాసకులను కలవండి

మా అధికారిక [AI Community Discord సర్వర్‌లో](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) ఇతర అభ్యాసకులను కలుసుకోవడానికి ఛానెల్‌లను సృష్టించాం. జనరేటివ్ AIలో మరింత ముందుకు వెళ్లాలనుకునే, ఒకే ఆలోచనలు కలిగిన వ్యవస్థాపకులు, బిల్డర్లు, విద్యార్థులు, ఇతరులతో పరిచయాలు పెంచుకోవడానికి ఇది గొప్ప మార్గం.

[![Discord ఛానెల్‌లో చేరండి](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

అభ్యాసకులకు సహాయం చేయడానికి ప్రాజెక్ట్ బృందం కూడా ఈ Discord సర్వర్‌లో ఉంటుంది.

## సహకరించండి

ఈ కోర్సు ఓపెన్-సోర్స్ కార్యక్రమం. మెరుగుపరచాల్సిన అంశాలు లేదా సమస్యలు కనిపిస్తే, దయచేసి [Pull Requestను](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) సృష్టించండి లేదా [GitHub సమస్యను](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

నమోదు చేయండి. ప్రాజెక్ట్ బృందం అన్ని సహకారాలను పరిశీలిస్తుంది. జనరేటివ్ AIలో మీ కెరీర్‌ను నిర్మించుకోవడానికి ఓపెన్ సోర్స్‌కు సహకరించడం అద్భుతమైన మార్గం.

చాలా సహకారాల కోసం, Contributor License Agreementకు అంగీకరించాలి (CLA) అంటే, మీ సహకారాన్ని ఉపయోగించుకునే హక్కులు మాకు ఇవ్వగలరని, నిజంగానే ఆ హక్కులు ఇస్తున్నారని ప్రకటించే ఒప్పందం. వివరాల కోసం, [CLA, Contributor License Agreement వెబ్‌సైట్‌ను](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

ముఖ్యమైనది: ఈ రిపోలోని పాఠ్యాన్ని అనువదించేటప్పుడు, యంత్రానువాదాన్ని ఉపయోగించవద్దు. అనువాదాలను కమ్యూనిటీ ద్వారా ధృవీకరిస్తాం, కాబట్టి మీకు ప్రావీణ్యం ఉన్న భాషల్లో మాత్రమే అనువాదాలకు ముందుకు రండి.

మీరు Pull Request సమర్పించినప్పుడు, CLA అవసరమా కాదా అని CLA-bot స్వయంచాలకంగా నిర్ధారించి, PRకు తగిన గుర్తింపును జోడిస్తుంది (ఉదా., లేబుల్, వ్యాఖ్య). బాట్ అందించే సూచనలను అనుసరించండి. మా CLAను ఉపయోగించే అన్ని రిపోలలో ఇది ఒక్కసారి మాత్రమే చేయాలి.

ఈ ప్రాజెక్ట్ [Microsoft Open Source Code of Conductను](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)అనుసరిస్తోంది. మరింత సమాచారం కోసం Code of Conduct FAQ చదవండి లేదా [opencodeకు ఇమెయిల్ చేయండి](mailto:opencode@microsoft.com) ఏవైనా అదనపు ప్రశ్నలు లేదా వ్యాఖ్యలతో.

## ప్రారంభిద్దాం

ఈ కోర్సును పూర్తి చేయడానికి అవసరమైన దశలను మీరు పూర్తి చేశారు కాబట్టి, ఇప్పుడు [జనరేటివ్ AI, LLMల పరిచయంతో ప్రారంభిద్దాం.](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->