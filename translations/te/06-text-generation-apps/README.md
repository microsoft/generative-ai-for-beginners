# టెక్స్ట్ జనరేషన్ అప్లికేషన్‌లను నిర్మించడం

[![టెక్స్ట్ జనరేషన్ అప్లికేషన్‌లను నిర్మించడం](../../../translated_images/te/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(ఈ పాఠం వీడియోను చూడటానికి పై చిత్రాన్ని క్లిక్ చేయండి)_

ఈ పాఠ్యక్రమంలో ఇప్పటివరకు ప్రాంప్ట్‌ల వంటి ప్రధాన భావనలతో పాటు, "ప్రాంప్ట్ ఇంజినీరింగ్" అనే ఒక పూర్తి విభాగం కూడా ఉందని చూశారు. ChatGPT, Office 365, Microsoft Power Platform వంటి అనేక సాధనాలు పనులు సాధించడానికి ప్రాంప్ట్‌లను ఉపయోగించే సౌలభ్యాన్ని అందిస్తాయి.

అలాంటి అనుభవాన్ని యాప్‌కు జోడించాలంటే, ప్రాంప్ట్‌లు, కంప్లీషన్‌ల వంటి భావనలను అర్థం చేసుకుని, పని చేయడానికి ఒక లైబ్రరీని ఎంచుకోవాలి. ఈ అధ్యాయంలో మీరు నేర్చుకునేది సరిగ్గా అదే.

## పరిచయం

ఈ అధ్యాయంలో మీరు:

- openai లైబ్రరీ మరియు దాని ప్రధాన భావనల గురించి నేర్చుకుంటారు.
- openai ఉపయోగించి టెక్స్ట్ జనరేషన్ యాప్‌ను నిర్మిస్తారు.
- టెక్స్ట్ జనరేషన్ యాప్‌ను నిర్మించడానికి ప్రాంప్ట్, టెంపరేచర్, టోకెన్‌ల వంటి భావనలను ఎలా ఉపయోగించాలో అర్థం చేసుకుంటారు.

## అభ్యసన లక్ష్యాలు

ఈ పాఠం ముగిసే సమయానికి మీరు:

- టెక్స్ట్ జనరేషన్ యాప్ అంటే ఏమిటో వివరించగలరు.
- openai ఉపయోగించి టెక్స్ట్ జనరేషన్ యాప్‌ను నిర్మించగలరు.
- విభిన్న అవుట్‌పుట్ కోసం మీ యాప్ ఎక్కువ లేదా తక్కువ టోకెన్‌లను ఉపయోగించేలా కాన్ఫిగర్ చేయడంతో పాటు టెంపరేచర్‌ను కూడా మార్చగలరు.

## టెక్స్ట్ జనరేషన్ యాప్ అంటే ఏమిటి?

సాధారణంగా మీరు యాప్‌ను నిర్మించినప్పుడు, దానికి ఈ క్రింది వాటిలాంటి ఏదో ఒక ఇంటర్‌ఫేస్ ఉంటుంది:

- కమాండ్ ఆధారితం. కన్సోల్ యాప్‌లు సాధారణంగా మీరు కమాండ్‌ను టైప్ చేస్తే ఒక పనిని నిర్వహిస్తాయి. ఉదాహరణకు, `git` ఒక కమాండ్ ఆధారిత యాప్.
- యూజర్ ఇంటర్‌ఫేస్ (UI). కొన్ని యాప్‌లకు గ్రాఫికల్ యూజర్ ఇంటర్‌ఫేస్‌లు (GUIs) ఉంటాయి. వాటిలో మీరు బటన్‌లను క్లిక్ చేయవచ్చు, టెక్స్ట్‌ను నమోదు చేయవచ్చు, ఎంపికలను ఎంచుకోవచ్చు, ఇంకా మరెన్నో చేయవచ్చు.

### కన్సోల్ మరియు UI యాప్‌లకు పరిమితులు ఉన్నాయి

మీరు కమాండ్‌ను టైప్ చేసే కమాండ్ ఆధారిత యాప్‌తో దీన్ని పోల్చండి:

- **ఇది పరిమితమైనది**. మీరు ఏ కమాండ్‌నైనా టైప్ చేయలేరు; యాప్ మద్దతు ఇచ్చే వాటినే ఉపయోగించగలరు.
- **నిర్దిష్ట భాషకు పరిమితమైనది**. కొన్ని యాప్‌లు అనేక భాషలకు మద్దతు ఇస్తాయి. అయితే, మరిన్ని భాషలకు మద్దతు జోడించగలిగినప్పటికీ, డిఫాల్ట్‌గా యాప్ ఒక నిర్దిష్ట భాష కోసం నిర్మించబడుతుంది.

### టెక్స్ట్ జనరేషన్ యాప్‌ల ప్రయోజనాలు

అయితే టెక్స్ట్ జనరేషన్ యాప్ ఎలా భిన్నంగా ఉంటుంది?

టెక్స్ట్ జనరేషన్ యాప్‌లో మీకు మరింత సౌలభ్యం ఉంటుంది. మీరు కొన్ని నిర్దిష్ట కమాండ్‌లకు లేదా ఒక నిర్దిష్ట ఇన్‌పుట్ భాషకు పరిమితం కారు. బదులుగా, యాప్‌తో సంభాషించడానికి సహజ భాషను ఉపయోగించవచ్చు. మరొక ప్రయోజనం ఏమిటంటే, మీరు ఇప్పటికే విస్తారమైన సమాచార సమాహారంపై శిక్షణ పొందిన డేటా మూలంతో సంభాషిస్తున్నారు. సంప్రదాయ యాప్ మాత్రం డేటాబేస్‌లో ఉన్న సమాచారానికే పరిమితం కావచ్చు.

### టెక్స్ట్ జనరేషన్ యాప్‌తో నేను ఏమి నిర్మించగలను?

మీరు నిర్మించగలిగేవి చాలా ఉన్నాయి. ఉదాహరణకు:

- **చాట్‌బాట్**. మీ కంపెనీ మరియు దాని ఉత్పత్తుల వంటి అంశాలపై ప్రశ్నలకు సమాధానమిచ్చే చాట్‌బాట్ బాగా ఉపయోగపడవచ్చు.
- **సహాయక సాధనం**. టెక్స్ట్‌ను సంగ్రహించడం, దాని నుంచి అంతర్దృష్టులు పొందడం, రెజ్యూమేల వంటి టెక్స్ట్‌ను రూపొందించడం తదితర పనుల్లో LLMలు బాగా పనిచేస్తాయి.
- **కోడ్ సహాయకం**. మీరు ఉపయోగించే భాషా మోడల్‌ను బట్టి, కోడ్ రాయడంలో మీకు సహాయపడే కోడ్ సహాయకాన్ని నిర్మించవచ్చు. ఉదాహరణకు, కోడ్ రాయడానికి GitHub Copilot వంటి ఉత్పత్తితో పాటు ChatGPTని కూడా ఉపయోగించవచ్చు.

## నేను ఎలా ప్రారంభించాలి?

మీరు LLMతో అనుసంధానించడానికి ఒక మార్గాన్ని కనుగొనాలి. సాధారణంగా ఇందుకు ఈ రెండు విధానాలు ఉంటాయి:

- APIని ఉపయోగించడం. ఇక్కడ మీరు మీ ప్రాంప్ట్‌తో వెబ్ రిక్వెస్ట్‌లను రూపొందించి, ప్రతిగా జనరేట్ చేసిన టెక్స్ట్‌ను పొందుతారు.
- లైబ్రరీని ఉపయోగించడం. లైబ్రరీలు API కాల్‌లను అంతర్గతంగా నిర్వహించి, వాటిని ఉపయోగించడం సులభతరం చేస్తాయి.

Microsoft Foundry కోసం, డిప్లాయ్ చేయడానికి ముందు [ప్రొవైడర్ మరియు లైఫ్‌సైకిల్ సెటప్‌ను](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
అనుసరించండి. విడిగా పనిచేసే [Python రెసిపీ నమూనా](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
అనుమతించిన రిసోర్స్ కీకి లేదా [కీ లేని Microsoft Entra ID ఆథెంటికేషన్‌కు మద్దతు ఇస్తుంది](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
ఆ ఆథెంటికేషన్ మార్పు ఈ స్క్రిప్ట్‌కు మాత్రమే వర్తిస్తుంది; నోట్‌బుక్‌లు మరియు
TypeScript ఉదాహరణలు వాటి డాక్యుమెంటేషన్‌లో వివరించిన కీ ఆధారిత సెటప్‌నే ఉపయోగిస్తాయి.

## లైబ్రరీలు/SDKలు

LLMలతో పని చేయడానికి కొన్ని ప్రసిద్ధ లైబ్రరీలు ఉన్నాయి, ఉదాహరణకు:

- **openai**, ఈ లైబ్రరీ మీ మోడల్‌కు కనెక్ట్ అయి ప్రాంప్ట్‌లను పంపడాన్ని సులభతరం చేస్తుంది.

ఇంకా ఉన్నత స్థాయిలో పనిచేసే లైబ్రరీలు కూడా ఉన్నాయి, ఉదాహరణకు:

- **Langchain**. Langchain బాగా ప్రసిద్ధి చెందింది మరియు Pythonకు మద్దతు ఇస్తుంది.
- **Semantic Kernel**. Semantic Kernel అనేది Microsoft రూపొందించిన లైబ్రరీ. ఇది C#, Python మరియు Java భాషలకు మద్దతు ఇస్తుంది.

## openai ఉపయోగించి మొదటి యాప్

మన మొదటి యాప్‌ను ఎలా నిర్మించవచ్చో, ఏ లైబ్రరీలు అవసరమో, ఎంత పని అవసరమో తదితర విషయాలను చూద్దాం.

### openaiని ఇన్‌స్టాల్ చేయండి

OpenAI లేదా Azure OpenAIతో సంభాషించడానికి అనేక లైబ్రరీలు అందుబాటులో ఉన్నాయి. C#, Python, JavaScript, Java వంటి అనేక ప్రోగ్రామింగ్ భాషలను కూడా ఉపయోగించవచ్చు. మేము `openai` Python లైబ్రరీని ఎంచుకున్నాం, కాబట్టి దాన్ని ఇన్‌స్టాల్ చేయడానికి `pip` ఉపయోగిస్తాం.

```bash
pip install openai
```

### రిసోర్స్‌ను సృష్టించండి

మీరు ఈ క్రింది దశలను పూర్తి చేయాలి:

- Azureలో ఖాతాను సృష్టించండి [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAIకి యాక్సెస్ పొందండి. ఇక్కడికి వెళ్లి [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) యాక్సెస్ కోసం అభ్యర్థించండి.

  > [!NOTE]
  > ఇది రాసే సమయానికి, Azure OpenAI యాక్సెస్ కోసం మీరు దరఖాస్తు చేసుకోవాలి.

- Pythonను ఇన్‌స్టాల్ చేయండి <https://www.python.org/>
- Azure OpenAI Service రిసోర్స్‌ను సృష్టించి ఉండాలి. ఎలా సృష్టించాలో ఈ గైడ్‌లో చూడండి: [రిసోర్స్‌ను సృష్టించడం](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API కీ మరియు ఎండ్‌పాయింట్‌ను కనుగొనండి

ఈ దశలో మీ `openai` లైబ్రరీకి ఏ API కీని ఉపయోగించాలో తెలియజేయాలి. మీ API కీని కనుగొనడానికి, మీ Azure OpenAI రిసోర్స్‌లోని "Keys and Endpoint" విభాగానికి వెళ్లి, "Key 1" విలువను కాపీ చేయండి.

![Azure Portalలోని Keys and Endpoint రిసోర్స్ బ్లేడ్](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

ఇప్పుడు మీరు ఈ సమాచారాన్ని కాపీ చేశారు కాబట్టి, దాన్ని ఉపయోగించేలా లైబ్రరీలకు సూచిద్దాం.

> [!NOTE]
> మీ API కీని కోడ్‌కు వేరుగా ఉంచడం మంచిది. ఎన్విరాన్‌మెంట్ వేరియబుల్స్ ఉపయోగించి మీరు అలా చేయవచ్చు.
>
> - ఎన్విరాన్‌మెంట్ వేరియబుల్ `OPENAI_API_KEY` ను మీ API కీకి సెట్ చేయండి.
>   `export OPENAI_API_KEY='sk-...'`

### Azure కాన్ఫిగరేషన్‌ను సెటప్ చేయండి

మీరు Azure OpenAIని ఉపయోగిస్తుంటే (ఇప్పుడు Microsoft Foundryలో భాగం), కాన్ఫిగరేషన్‌ను ఇలా సెటప్ చేయండి. మేము ప్రామాణిక `OpenAI` క్లయింట్‌ను Azure OpenAI `/openai/v1/` ఎండ్‌పాయింట్‌కు నిర్దేశించి ఉపయోగిస్తాం. ఇది Responses APIతో పనిచేస్తుంది మరియు దీనికి అవసరం లేనిది `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

పైన మేము ఈ క్రింది వాటిని సెట్ చేస్తున్నాం:

- `api_key`, ఇది Azure Portal లేదా Microsoft Foundry పోర్టల్‌లో కనిపించే మీ API కీ.
- `base_url`, ఇది మీ Foundry రిసోర్స్ ఎండ్‌పాయింట్; దీనికి `/openai/v1/` జోడించబడింది. స్థిరమైన v1 ఎండ్‌పాయింట్ OpenAI మరియు Azure OpenAI రెండింటిలోనూ నిర్వహణ అవసరం లేకుండా పనిచేస్తుంది: `api_version` .

> [!NOTE] > `os.environ` ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను చదువుతుంది. దీన్ని ఉపయోగించి మీరు `AZURE_OPENAI_API_KEY` మరియు `AZURE_OPENAI_ENDPOINT`వంటి ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను చదవవచ్చు. ఈ ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను మీ టెర్మినల్‌లో లేదా ఇలాంటి లైబ్రరీని ఉపయోగించి సెట్ చేయండి: `dotenv`.

## టెక్స్ట్‌ను జనరేట్ చేయండి

టెక్స్ట్‌ను జనరేట్ చేయడానికి Responses APIని ఈ `responses.create` మెథడ్ ద్వారా ఉపయోగించాలి. ఇదిగో ఒక ఉదాహరణ:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

పై కోడ్‌లో, మేము ఒక రెస్పాన్స్‌ను సృష్టించి, ఉపయోగించాలనుకుంటున్న మోడల్‌ను మరియు ప్రాంప్ట్‌ను అందిస్తాం. ఆ తర్వాత జనరేట్ చేసిన టెక్స్ట్‌ను దీని ద్వారా ప్రింట్ చేస్తాం: `response.output_text`.

### బహుళ-టర్న్ సంభాషణలు

Responses API ఒకే టర్న్‌లో టెక్స్ట్ జనరేషన్‌కు, బహుళ-టర్న్ చాట్‌బాట్‌లకు బాగా అనుకూలంగా ఉంటుంది - సంభాషణను నిర్మించడానికి మీరు మెసేజ్‌ల జాబితాను `input` లో అందిస్తారు:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

ఈ కార్యాచరణ గురించి రాబోయే అధ్యాయంలో మరింత తెలుసుకుంటారు.

## అభ్యాసం - మీ మొదటి టెక్స్ట్ జనరేషన్ యాప్

ఇప్పుడు openaiని ఎలా సెటప్ చేసి కాన్ఫిగర్ చేయాలో నేర్చుకున్నాం కాబట్టి, మీ మొదటి టెక్స్ట్ జనరేషన్ యాప్‌ను నిర్మించే సమయం వచ్చింది. మీ యాప్‌ను నిర్మించడానికి ఈ దశలను అనుసరించండి:

1. వర్చువల్ ఎన్విరాన్‌మెంట్‌ను సృష్టించి openaiని ఇన్‌స్టాల్ చేయండి:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > మీరు Windows ఉపయోగిస్తుంటే `venv\Scripts\activate` కు బదులుగా దీన్ని టైప్ చేయండి: `source venv/bin/activate`.

   > [!NOTE]
   > ఇక్కడికి వెళ్లి మీ Azure OpenAI కీని కనుగొనండి: [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) అక్కడ దీని కోసం వెతకండి: `Open AI` తర్వాత దీన్ని ఎంచుకోండి: `Open AI resource` ఆ తర్వాత దీన్ని ఎంచుకోండి: `Keys and Endpoint` మరియు దీని `Key 1` విలువను కాపీ చేయండి.

1. ఒక _app.py_ ఫైల్‌ను సృష్టించి, దానికి ఈ క్రింది కోడ్‌ను జోడించండి:

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > మీరు సాధారణ OpenAIని ఉపయోగిస్తుంటే (Azure కాదు), దీన్ని ఉపయోగించండి: `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ఇది లేకుండా: `base_url`) మరియు డిప్లాయ్‌మెంట్ పేరుకు బదులుగా ఇలాంటి మోడల్ పేరును `gpt-6-luna` అందించండి. ఈ సమీక్షను చూడండి: [ప్రొవైడర్‌కు నిర్దిష్టమైన లైఫ్‌సైకిల్ సమీక్ష](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure మరియు నేరుగా ఉపయోగించే OpenAIకి వేర్వేరు షెడ్యూల్‌లు ఉంటాయి.

   మీకు ఈ క్రింది అవుట్‌పుట్ లాంటిది కనిపించాలి:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## వేర్వేరు పనుల కోసం వేర్వేరు రకాల ప్రాంప్ట్‌లు

ప్రాంప్ట్‌ను ఉపయోగించి టెక్స్ట్‌ను ఎలా జనరేట్ చేయాలో ఇప్పుడు చూశారు. వివిధ రకాల టెక్స్ట్‌ను జనరేట్ చేయడానికి సవరించగలిగే ఒక ప్రోగ్రామ్ కూడా ఇప్పుడు మీ వద్ద పనిచేస్తోంది.

ప్రాంప్ట్‌లను అన్ని రకాల పనులకు ఉపయోగించవచ్చు. ఉదాహరణకు:

- **ఒక రకమైన టెక్స్ట్‌ను జనరేట్ చేయడం**. ఉదాహరణకు, మీరు పద్యం, క్విజ్ కోసం ప్రశ్నలు మొదలైనవాటిని జనరేట్ చేయవచ్చు.
- **సమాచారాన్ని వెతకడం**. సమాచారాన్ని వెతకడానికి ప్రాంప్ట్‌లను ఉపయోగించవచ్చు. ఉదాహరణకు, 'వెబ్ డెవలప్‌మెంట్‌లో CORS అంటే ఏమిటి?' అని అడగవచ్చు.
- **కోడ్‌ను జనరేట్ చేయడం**. కోడ్‌ను జనరేట్ చేయడానికి ప్రాంప్ట్‌లను ఉపయోగించవచ్చు. ఉదాహరణకు, ఈమెయిల్‌లను ధ్రువీకరించే రెగ్యులర్ ఎక్స్‌ప్రెషన్‌ను లేదా వెబ్ యాప్ వంటి పూర్తి ప్రోగ్రామ్‌నే జనరేట్ చేయవచ్చు.

## మరింత ఆచరణాత్మక వినియోగం: రెసిపీ జనరేటర్

మీ ఇంట్లో కొన్ని పదార్థాలు ఉన్నాయని, వాటితో ఏదైనా వండాలనుకుంటున్నారని ఊహించండి. అందుకు మీకు ఒక వంటకం తయారీ విధానం అవసరం. దాన్ని కనుగొనడానికి సెర్చ్ ఇంజిన్‌ను లేదా LLMను ఉపయోగించవచ్చు.

మీరు ఇలా ఒక ప్రాంప్ట్ రాయవచ్చు:

> "ఈ పదార్థాలతో వండగల 5 వంటకాల తయారీ విధానాలను చూపించు: చికెన్, బంగాళాదుంపలు, క్యారెట్లు. ప్రతి వంటకంలో ఉపయోగించే అన్ని పదార్థాలను జాబితా చేయి"

పై ప్రాంప్ట్‌కు మీరు ఇలాంటి సమాధానాన్ని పొందవచ్చు:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

ఈ ఫలితం బాగుంది, ఏమి వండాలో నాకు తెలుసు. ఈ దశలో ఉపయోగపడే మెరుగుదలలు ఇవి:

- నాకు నచ్చని లేదా నాకు అలర్జీ కలిగించే పదార్థాలను తొలగించడం.
- ఇంట్లో అన్ని పదార్థాలు లేని సందర్భంలో కొనుగోలు జాబితాను రూపొందించడం.

పై అవసరాల కోసం, మరో ప్రాంప్ట్‌ను జోడిద్దాం:

> "నాకు వెల్లుల్లి అలర్జీ ఉంది కాబట్టి, దానితో కూడిన వంటకాలను తొలగించి, వాటి స్థానంలో వేరే వాటిని చేర్చండి. అలాగే, నా ఇంట్లో ఇప్పటికే చికెన్, బంగాళాదుంపలు, క్యారెట్లు ఉన్నాయని పరిగణనలోకి తీసుకుని, వంటకాలకు అవసరమైన కొనుగోలు జాబితాను రూపొందించండి."

ఇప్పుడు మీకు కొత్త ఫలితం లభిస్తుంది, అదేమిటంటే:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

అవి వెల్లుల్లి లేని మీ ఐదు వంటకాలు. ఇంట్లో ఇప్పటికే ఉన్న పదార్థాలను పరిగణనలోకి తీసుకున్న కొనుగోలు జాబితా కూడా మీ వద్ద ఉంది.

## అభ్యాసం - రెసిపీ జనరేటర్‌ను నిర్మించండి

ఇప్పుడు మనం ఒక సందర్భాన్ని పరిశీలించాం కాబట్టి, దానికి సరిపోయే కోడ్‌ను రాద్దాం. అందుకు ఈ దశలను అనుసరించండి:

1. ఇప్పటికే ఉన్న _app.py_ ఫైల్‌ను ప్రారంభ బిందువుగా ఉపయోగించండి
1. ఈ `prompt` వేరియబుల్‌ను కనుగొని, దాని కోడ్‌ను ఈ క్రింది విధంగా మార్చండి:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   ఇప్పుడు మీరు కోడ్‌ను అమలు చేస్తే, ఇలాంటి అవుట్‌పుట్ కనిపించాలి:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > గమనిక: మీ LLM ఫలితం ముందుగా నిర్ణయించబడదు, కాబట్టి మీరు ప్రోగ్రామ్‌ను అమలు చేసిన ప్రతిసారీ వేర్వేరు ఫలితాలను పొందవచ్చు.

   బాగుంది, దీన్ని ఎలా మెరుగుపరచవచ్చో చూద్దాం. పదార్థాలను, వంటకాల సంఖ్యను సవరించి మార్చగలిగేలా కోడ్‌ను అనువైనదిగా రూపొందించాలి.

1. కోడ్‌ను ఈ క్రింది విధంగా మారుద్దాం:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   కోడ్‌ను పరీక్ష కోసం అమలు చేస్తే ఇలా కనిపించవచ్చు:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### ఫిల్టర్ మరియు కొనుగోలు జాబితాను జోడించి మెరుగుపరచడం

ఇప్పుడు మన వద్ద వంటకాల తయారీ విధానాలను రూపొందించగల యాప్ ఉంది. ఇది వంటకాల సంఖ్య మరియు ఉపయోగించే పదార్థాల విషయంలో యూజర్ ఇన్‌పుట్‌లపై ఆధారపడుతుంది కాబట్టి అనువైనదిగా ఉంది.

దీన్ని మరింత మెరుగుపరచడానికి, ఈ క్రింది వాటిని జోడించాలనుకుంటున్నాం:

- **పదార్థాలను ఫిల్టర్ చేసి తొలగించడం**. మనకు నచ్చని లేదా అలర్జీ కలిగించే పదార్థాలను ఫిల్టర్ చేసి తొలగించగలగాలి. ఈ మార్పు కోసం, ఇప్పటికే ఉన్న ప్రాంప్ట్‌ను సవరించి, దాని చివరలో ఇలా ఫిల్టర్ షరతును జోడించవచ్చు:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  పైన, మేము `{filter}` ను ప్రాంప్ట్ చివరలో జోడించడంతో పాటు యూజర్ నుంచి ఫిల్టర్ విలువను కూడా స్వీకరిస్తాం.

  ప్రోగ్రామ్‌ను అమలు చేసేటప్పుడు ఇచ్చే ఉదాహరణ ఇన్‌పుట్ ఇప్పుడు ఇలా ఉండవచ్చు:

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  మీరు చూడగలిగినట్లుగా, పాలు ఉన్న వంటకాలన్నీ ఫిల్టర్ చేసి తొలగించబడ్డాయి. అయితే, మీకు లాక్టోస్ అసహనం ఉంటే, చీజ్ ఉన్న వంటకాలను కూడా తొలగించాలనుకోవచ్చు. కాబట్టి స్పష్టంగా పేర్కొనడం అవసరం.

- **కొనుగోలు జాబితాను రూపొందించడం**. ఇంట్లో ఇప్పటికే ఉన్న వాటిని పరిగణనలోకి తీసుకుని కొనుగోలు జాబితాను రూపొందించాలనుకుంటున్నాం.

  ఈ కార్యాచరణ కోసం, అన్నింటినీ ఒకే ప్రాంప్ట్‌లో పరిష్కరించడానికి ప్రయత్నించవచ్చు లేదా రెండు ప్రాంప్ట్‌లుగా విభజించవచ్చు. రెండవ విధానాన్ని ప్రయత్నిద్దాం. ఇక్కడ మరో ప్రాంప్ట్‌ను జోడించాలని సూచిస్తున్నాం. అయితే అది పనిచేయడానికి, మొదటి ప్రాంప్ట్ ఫలితాన్ని రెండవ ప్రాంప్ట్‌కు సందర్భంగా జోడించాలి.

  మొదటి ప్రాంప్ట్ ఫలితాన్ని ప్రింట్ చేసే కోడ్ భాగాన్ని కనుగొని, దాని కింద ఈ క్రింది కోడ్‌ను జోడించండి:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  ఈ క్రింది విషయాలను గమనించండి:

  1. మొదటి ప్రాంప్ట్‌ నుంచి వచ్చిన ఫలితాన్ని కొత్త ప్రాంప్ట్‌కు జోడించి, మనం కొత్త ప్రాంప్ట్‌ను రూపొందిస్తున్నాం:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. మనం కొత్త అభ్యర్థనను చేస్తాం, అయితే మొదటి ప్రాంప్ట్‌లో ఎన్ని టోకెన్లను కోరామో కూడా పరిగణనలోకి తీసుకుని, ఈసారి ఇలా చెబుతాం `max_output_tokens` 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     ఈ కోడ్‌ను ఒకసారి ప్రయత్నించాక, ఇప్పుడు మనకు ఈ క్రింది అవుట్‌పుట్ వస్తుంది:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## మీ సెటప్‌ను మెరుగుపరచండి

ఇప్పటివరకు మన దగ్గర పనిచేసే కోడ్ ఉంది, కానీ విషయాలను మరింత మెరుగుపరచడానికి కొన్ని మార్పులు చేయాలి. మనం చేయాల్సినవి:

- **రహస్యాలను కోడ్‌ నుంచి వేరుగా ఉంచండి**, API కీ వంటివి. రహస్యాలు కోడ్‌లో ఉండకూడదు; వాటిని సురక్షితమైన ప్రదేశంలో నిల్వ చేయాలి. రహస్యాలను కోడ్‌ నుంచి వేరుగా ఉంచడానికి, పర్యావరణ వేరియబుల్స్‌ను, వాటిని ఫైల్‌ నుంచి లోడ్ చేయడానికి ఉపయోగించే `python-dotenv` వంటి లైబ్రరీలను ఉపయోగించవచ్చు. కోడ్‌లో అది ఇలా కనిపిస్తుంది:

  1. కింది కంటెంట్‌తో ఒక `.env` ఫైల్‌ను సృష్టించండి:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > గమనిక: Microsoft Foundryలో Azure OpenAI కోసం, బదులుగా మీరు కింది పర్యావరణ వేరియబుల్స్‌ను సెట్ చేయాలి:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     కోడ్‌లో, పర్యావరణ వేరియబుల్స్‌ను ఇలా లోడ్ చేయవచ్చు:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **టోకెన్‌ పరిమాణం గురించి**. మనకు కావలసిన వచనాన్ని రూపొందించడానికి ఎన్ని టోకెన్లు అవసరమో పరిగణించాలి. టోకెన్లకు ఖర్చు ఉంటుంది కాబట్టి, సాధ్యమైనప్పుడు మనం ఉపయోగించే టోకెన్ల సంఖ్యను తగ్గించేందుకు ప్రయత్నించాలి. ఉదాహరణకు, తక్కువ టోకెన్లు ఉపయోగించేలా ప్రాంప్ట్‌ను రూపొందించగలమా?

  ఉపయోగించే టోకెన్ల సంఖ్యను మార్చడానికి, మీరు ఈ `max_output_tokens` పారామీటర్‌ను ఉపయోగించవచ్చు. ఉదాహరణకు, మీరు 100 టోకెన్లను ఉపయోగించాలనుకుంటే, ఇలా చేయాలి:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **టెంపరేచర్‌తో ప్రయోగాలు చేయడం**. ఇప్పటివరకు మనం ప్రస్తావించని, కానీ మన ప్రోగ్రామ్ ఎలా పనిచేస్తుందో అర్థం చేసుకోవడానికి ముఖ్యమైన అంశం టెంపరేచర్. టెంపరేచర్ విలువ ఎక్కువైతే అవుట్‌పుట్ మరింత యాదృచ్ఛికంగా ఉంటుంది. దీనికి విరుద్ధంగా, టెంపరేచర్ విలువ తక్కువైతే అవుట్‌పుట్ మరింత ఊహించదగినదిగా ఉంటుంది. మీ అవుట్‌పుట్‌లో వైవిధ్యం కావాలా వద్దా అనేది పరిశీలించండి.

  టెంపరేచర్‌ను మార్చడానికి, మీరు ఈ `temperature` పారామీటర్‌ను ఉపయోగించవచ్చు. ఉదాహరణకు, మీరు 0.5 టెంపరేచర్‌ను ఉపయోగించాలనుకుంటే, ఇలా చేయాలి:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > గమనిక: విలువ 1.0కి దగ్గరగా ఉంటే, అవుట్‌పుట్‌లో వైవిధ్యం అంత ఎక్కువగా ఉంటుంది.

- **శాంప్లింగ్ అనేది మోడల్‌, రీజనింగ్ సెట్టింగ్‌పై ఆధారపడి ఉంటుంది**. ఈ ఉదాహరణల్లో రీజనింగ్ నిలిపివేసిన `gpt-6-luna` ను ఉపయోగిస్తారు. ఈ `githubmodels-*` టెంపరేచర్ నోట్‌బుక్‌లు, JavaScript నమూనా Chat Completions‌ను ఉపయోగిస్తాయి, కాబట్టి అవి `reasoning_effort="none"` మరియు `max_completion_tokens` లను సెట్ చేస్తాయి. టెంపరేచర్‌లను పోల్చేటప్పుడు ఆ సెట్టింగ్‌ను అలాగే ఉంచండి. పాత `gpt-5-mini` నమూనాల్లో ఈ శాంప్లింగ్ నియంత్రణలకు మద్దతు లేదు; అలాగే మునుపు హోస్ట్ చేసిన Llama ఎంపిక మా సమీక్ష గడువు కంటే ముందే నిలిపివేయబడుతుంది. రీజనింగ్ ప్రారంభించిన మోడల్ కోసం, ఇలా ఉపయోగించండి:
  - **ప్రాంప్ట్ ఇంజినీరింగ్** - స్పష్టమైన సూచనలు, ఉదాహరణలు, నిర్మాణాత్మక అవుట్‌పుట్ (- పాఠం చూడండి [04 - ప్రాంప్ట్ ఇంజినీరింగ్](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) శాంప్లింగ్ సెట్టింగ్‌లు చేసే పనిని ఇవి చేస్తాయి.
  - **రీజనింగ్ నియంత్రణలు** - రీజనింగ్ ప్రయత్నం వంటి పారామీటర్లు/- రీజనింగ్ లోతు, జాప్యం, ఖర్చు మధ్య సమతుల్యతను నిర్దేశించే verbosity.

  మోడల్‌లను మార్చే ముందు [GPT-6 పారామీటర్ మార్గదర్శకం](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) మరియు [Azure రీజనింగ్ మద్దతు](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) ను పరిశీలించండి. రీజనింగ్ సామర్థ్యం ఉన్న మోడల్ శాంప్లింగ్ నియంత్రణలను తప్పనిసరిగా అంగీకరిస్తుందని కాదు. చిన్న టోకెన్ పరిమితిలో రీజనింగ్ టోకెన్లు కూడా ఉంటాయి; అందుకే కనిపించే అవుట్‌పుట్‌కు స్థలం మిగిలేలా ఈ చిన్న అభ్యాసాల్లో రీజనింగ్‌ను నిలిపివేస్తాం.

## అసైన్‌మెంట్

ఈ అసైన్‌మెంట్‌లో, మీరు ఏది నిర్మించాలో మీరే ఎంచుకోవచ్చు.

ఇక్కడ కొన్ని సూచనలు ఉన్నాయి:

- రెసిపీ జనరేటర్ యాప్‌ను మరింత మెరుగుపరచడానికి దానిలో మార్పులు చేయండి. టెంపరేచర్ విలువలు, ప్రాంప్ట్‌లతో ప్రయోగాలు చేసి, మీరు ఏమి సాధించగలరో చూడండి.
- “స్టడీ బడ్డీ”ని రూపొందించండి. ఈ యాప్ Python వంటి ఒక అంశం గురించి ప్రశ్నలకు సమాధానమివ్వగలగాలి. ఉదాహరణకు, “Pythonలో ఒక నిర్దిష్ట అంశం ఏమిటి?” వంటి ప్రాంప్ట్‌లు ఉండవచ్చు; లేదా ఒక నిర్దిష్ట అంశానికి సంబంధించిన కోడ్‌ను చూపించమని అడిగే ప్రాంప్ట్ ఉండవచ్చు.
- హిస్టరీ బాట్‌ను రూపొందించి, చరిత్రకు జీవం పోయండి. ఒక నిర్దిష్ట చారిత్రక పాత్రలా వ్యవహరించమని బాట్‌కు సూచించి, దాని జీవితం, కాలం గురించి ప్రశ్నలు అడగండి.

## పరిష్కారం

### స్టడీ బడ్డీ

క్రింద ప్రారంభ ప్రాంప్ట్ ఉంది. దాన్ని ఎలా ఉపయోగించాలో, మీకు నచ్చినట్లు ఎలా మార్చుకోవాలో చూడండి.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### హిస్టరీ బాట్

మీరు ఉపయోగించగల కొన్ని ప్రాంప్ట్‌లు ఇవి:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## జ్ఞాన పరీక్ష

టెంపరేచర్ భావన ఏమి చేస్తుంది?

1. అవుట్‌పుట్ ఎంత యాదృచ్ఛికంగా ఉండాలో ఇది నియంత్రిస్తుంది.
1. సమాధానం ఎంత పెద్దదిగా ఉండాలో ఇది నియంత్రిస్తుంది.
1. ఎన్ని టోకెన్లు ఉపయోగించాలో ఇది నియంత్రిస్తుంది.

## 🚀 సవాలు

అసైన్‌మెంట్‌పై పని చేస్తున్నప్పుడు, టెంపరేచర్‌ను మార్చి చూడండి; దాన్ని 0, 0.5, 1గా సెట్ చేసి ప్రయత్నించండి. 0లో వైవిధ్యం అత్యల్పం, 1లో అత్యధికం అని గుర్తుంచుకోండి. మీ యాప్‌కు ఏ విలువ బాగా పనిచేస్తుంది?

## చాలా బాగా చేశారు! మీ అభ్యాసాన్ని కొనసాగించండి

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, మీ జనరేటివ్ AI పరిజ్ఞానాన్ని మరింత పెంచుకోవడానికి మా [జనరేటివ్ AI అభ్యాసాల సేకరణను](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) చూడండి!!

తర్వాత, పాఠం 7కి వెళ్లి, చాట్ అప్లికేషన్‌లను ఎలా [నిర్మించాలో చూద్దాం!](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->