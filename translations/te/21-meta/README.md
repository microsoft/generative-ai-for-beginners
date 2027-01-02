# Meta కుటుంబ మోడళ్లతో నిర్మాణం 

## పరిచయం 

ఈ పాఠంలో చర్చించేవి: 

- రెండు ప్రధాన Meta కుటుంబ మోడళ్లు — Llama 3.1 మరియు Llama 3.2 — అలాగే కోడ్ ఉదాహరణల్లో ఉపయోగించిన ప్రస్తుతం అందుబాటులో ఉన్న ప్రత్యామ్నాయాలను పరిశీలించడం (Llama 3.3 మరియు Llama 4) 
- ప్రతి మోడల్‌కు సంబంధించిన వినియోగ సందర్భాలు, పరిస్థితులను అర్థం చేసుకోవడం 
- ప్రతి మోడల్‌కు ప్రత్యేకమైన ఫీచర్లను చూపించే కోడ్ ఉదాహరణ 


## Meta మోడళ్ల కుటుంబం 

ఈ పాఠంలో, Meta కుటుంబం లేదా “Llama Herd” నుంచి 2 మోడళ్లను — Llama 3.1 మరియు Llama 3.2 — పరిశీలిస్తాము. ప్రస్తుత కోడ్ ఉదాహరణల్లో హోస్ట్ చేయబడిన Llama 3.3, Llama 4 ఆఫర్‌లు ఉపయోగించబడ్డాయి; అయితే దిగువ వివరించిన ఆరు నెలల అభ్యాస వ్యవధి కారణంగా అవి ఇప్పటికీ అందుబాటులో లేవు.

ఈ మోడళ్లు వివిధ వేరియంట్లలో లభిస్తాయి; వాటిని ఈ కేటలాగ్‌లో చూడవచ్చు: [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **గమనిక:** GitHub Models 2026 జూలై చివర్లో నిలిపివేయబడింది. వీటిని ఉపయోగించడం గురించి మరిన్ని వివరాలు ఇక్కడ ఉన్నాయి: [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) AI మోడళ్లతో ప్రోటోటైప్ చేయడానికి.

> **జీవితచక్ర అవరోధం (2026 డిసెంబర్ 11న తనిఖీ చేయబడింది):** హోస్ట్ చేయబడిన `Llama-3.3-70B-Instruct` మరియు `Llama-4-Scout-17B-16E-Instruct` దిగువ ఉపయోగించిన ఆఫర్‌లు పదవీ విరమణ పొందేది **2027 ఫిబ్రవరి 3న**, దీనికి ముందే **2027 జూన్ 11** గడువు. అవసరమైన కాలపరిమితికి సరిపోయే Meta ప్రత్యామ్నాయం ఏదీ నిర్ధారించబడనందున, వాటి జనరేషన్ ఎంపికలు మారలేదు. చూడండి: [ప్రొవైడర్ జీవితచక్ర సమీక్ష](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). దీనివల్ల డౌన్‌లోడ్ చేసుకోగల Llama వెయిట్‌లు నిలిపివేయబడవు; అలాగే మరొక ప్రచురణకర్తది ఈ Meta పాఠానికి సమానమైన ప్రత్యామ్నాయం అని కూడా దీని అర్థం కాదు.

హోస్ట్ చేయబడిన ల్యాబ్‌ను మళ్లీ అందుబాటులోకి తేవడానికి, డాక్యుమెంట్ చేయబడిన జీవితచక్రం ఉన్న అదే ప్రచురణకర్త హోస్టింగ్ మార్గాన్ని నిర్వహణాధికారి ఎంచుకోవాలి: ఆమోదించబడిన నిర్వహిత-కంప్యూట్ డిప్లాయ్‌మెంట్ లేదా విడిగా మద్దతు ఇచ్చే స్థానిక రన్‌టైమ్. కోడ్‌ను మార్చే ముందు Llama లైసెన్స్, యాక్సిలరేటర్ లేదా స్థానిక హార్డ్‌వేర్ అవసరాలు, ఖర్చు, అలాగే దిగువ ఉపయోగించిన టూల్-కాలింగ్ మరియు ఇమేజ్-ఇన్‌పుట్ ప్రవర్తనలను నిర్ధారించండి. తనిఖీ చేసిన షెడ్యూల్‌లో ఈ హోస్ట్ చేయబడిన ఆఫర్‌లకు ప్రత్యామ్నాయం ఏదీ పేర్కొనలేదు; మరొక ప్రచురణకర్తకు మారవద్దు లేదా వెయిట్‌లను డౌన్‌లోడ్ చేయడం వల్ల హోస్ట్ చేయబడిన ల్యాబ్ ఇప్పటికీ పనిచేస్తుందని భావించవద్దు.

Meta/Llama ఎంట్రీ ఏదీ ఈ సమీక్ష కోసం తనిఖీ చేసిన Foundry Local కేటలాగ్‌లో కనిపించలేదు.
ఈ సమీక్షలో Foundry Local ప్రత్యామ్నాయం లేదా పనిచేసే స్థానిక టూల్/విజన్ ల్యాబ్ ఉందని చెప్పడం లేదు.
చూడండి: [స్థానిక అనుకూలత మ్యాట్రిక్స్](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

మోడల్ వేరియంట్లు (ఈ పాఠంలో తొలుత చర్చించినట్లుగా): 
- Llama 3.1 - 70B Instruct (నిలిపివేయబడింది) 
- Llama 3.1 - 405B Instruct (నిలిపివేయబడింది) 
- Llama 3.2 - 11B Vision Instruct (నిలిపివేయబడింది) 
- Llama 3.2 - 90B Vision Instruct (నిలిపివేయబడింది) 

కోడ్ ఉదాహరణల్లో ఉపయోగించిన ప్రస్తుతం అందుబాటులో ఉన్న ప్రత్యామ్నాయాలు: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*గమనిక: పైన చర్చించిన Llama 3 వేరియంట్లు చారిత్రక సందర్భం కోసం ఉంచబడ్డాయి; అవి ఇకపై Microsoft Foundry Models‌లో అందుబాటులో లేవు.*

## Llama 3.1 

405 బిలియన్ పారామీటర్లతో, Llama 3.1 ఓపెన్ సోర్స్ LLM విభాగంలోకి వస్తుంది. 

మునుపటి Llama 3 విడుదలతో పోలిస్తే ఈ మోడల్‌లో అందించిన మెరుగుదలలు: 

- పెద్ద కాంటెక్స్ట్ విండో — 8k టోకెన్‌లకు బదులుగా 128k టోకెన్‌లు 
- గరిష్ఠ అవుట్‌పుట్ టోకెన్‌ల సంఖ్య ఎక్కువ — 2048కు బదులుగా 4096 
- శిక్షణ టోకెన్‌ల సంఖ్య పెరగడం వల్ల మెరుగైన బహుభాషా మద్దతు 

ఈ మెరుగుదలలతో GenAI అప్లికేషన్‌లను రూపొందించేటప్పుడు Llama 3.1 మరింత క్లిష్టమైన వినియోగ సందర్భాలను నిర్వహించగలదు. వీటిలో ఇవి ఉన్నాయి: 
- నేటివ్ ఫంక్షన్ కాలింగ్ — LLM వర్క్‌ఫ్లో వెలుపల ఉన్న బాహ్య టూల్‌లు, ఫంక్షన్‌లను పిలిచే సామర్థ్యం
- పెద్ద కాంటెక్స్ట్ విండో కారణంగా మెరుగైన RAG పనితీరు 
- సింథటిక్ డేటా జనరేషన్ — ఫైన్-ట్యూనింగ్ వంటి పనుల కోసం సమర్థవంతమైన డేటాను సృష్టించే సామర్థ్యం 

### నేటివ్ ఫంక్షన్ కాలింగ్ 

ఫంక్షన్ లేదా టూల్ కాల్‌లను మరింత సమర్థవంతంగా చేయడానికి Llama 3.1ను ఫైన్-ట్యూన్ చేశారు. వినియోగదారు ప్రాంప్ట్ ఆధారంగా ఉపయోగించాల్సిన అవసరాన్ని మోడల్ గుర్తించగల రెండు అంతర్నిర్మిత టూల్‌లు కూడా ఇందులో ఉన్నాయి. అవి: 

- **Brave Search** వెబ్ సెర్చ్ ద్వారా వాతావరణం వంటి తాజా సమాచారాన్ని పొందడానికి ఉపయోగించవచ్చు 
- **Wolfram Alpha** మీ స్వంత ఫంక్షన్‌లు రాయాల్సిన అవసరం లేకుండా మరింత క్లిష్టమైన గణిత గణనల కోసం ఉపయోగించవచ్చు. 

LLM పిలవగలిగే మీ స్వంత కస్టమ్ టూల్‌లను కూడా సృష్టించవచ్చు. 

దిగువ కోడ్ ఉదాహరణలో: 

- అందుబాటులో ఉన్న టూల్‌లను నిర్వచిస్తాము (brave_search, wolfram_alpha) సిస్టమ్ ప్రాంప్ట్‌లో. 
- ఒక నిర్దిష్ట నగరంలోని వాతావరణం గురించి అడిగే వినియోగదారు ప్రాంప్ట్‌ను పంపండి. 
- LLM, Brave Search టూల్‌కు టూల్ కాల్‌తో ప్రతిస్పందిస్తుంది; అది ఇలా ఉంటుంది `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*గమనిక: ఈ ఉదాహరణ టూల్ కాల్ మాత్రమే చేస్తుంది. ఫలితాలను పొందాలనుకుంటే, Brave API పేజీలో ఉచిత ఖాతాను సృష్టించి, ఫంక్షన్‌ను స్వయంగా నిర్వచించాలి.

```python 
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Meta-Llama-3.1-405B-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-3.3-70B-Instruct, a currently available alternative, instead
model_name = "Llama-3.3-70B-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)


tool_prompt=f"""
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

Environment: ipython
Tools: brave_search, wolfram_alpha
Cutting Knowledge Date: December 2023
Today Date: 23 July 2024

You are a helpful assistant<|eot_id|>
"""

messages = [
    {"role": "system", "content": tool_prompt},
    {"role": "user", "content": "What is the weather in Stockholm?"},

]

response = client.chat.completions.create(messages=messages, model=model_name)

print(response.choices[0].message.content)
```

## Llama 3.2 

LLM అయినప్పటికీ, Llama 3.1కు ఉన్న ఒక పరిమితి దాని బహుమాధ్యమ సామర్థ్యం లేకపోవడం. అంటే, ఇమేజ్‌ల వంటి విభిన్న ఇన్‌పుట్ రకాలను ప్రాంప్ట్‌లుగా ఉపయోగించి ప్రతిస్పందనలు అందించలేకపోవడం. ఈ సామర్థ్యం Llama 3.2లోని ప్రధాన ఫీచర్లలో ఒకటి. ఇందులోని ఇతర ఫీచర్లు: 

- బహుమాధ్యమ సామర్థ్యం — టెక్స్ట్, ఇమేజ్ ప్రాంప్ట్‌లు రెండింటినీ విశ్లేషించగలదు 
- చిన్న నుంచి మధ్యస్థ పరిమాణాల వేరియంట్లు (11B మరియు 90B) — ఇది సౌకర్యవంతమైన డిప్లాయ్‌మెంట్ ఎంపికలను అందిస్తుంది, 
- టెక్స్ట్-మాత్రమే వేరియంట్లు (1B మరియు 3B) — ఇది మోడల్‌ను ఎడ్జ్ పరికరాల్లో డిప్లాయ్ చేయడానికి వీలు కల్పిస్తుంది / మొబైల్ పరికరాలు, అలాగే తక్కువ లేటెన్సీని అందిస్తుంది 

బహుమాధ్యమ మద్దతు ఓపెన్ సోర్స్ మోడళ్ల ప్రపంచంలో ఒక పెద్ద ముందడుగు. దిగువ కోడ్ ఉదాహరణ, ఇమేజ్‌ను విశ్లేషించడానికి ఇమేజ్ మరియు టెక్స్ట్ ప్రాంప్ట్ రెండింటినీ ఉపయోగిస్తుంది. Llama 3.2 90B Vision Instruct నిలిపివేయబడినందున, ఈ ఉదాహరణ ప్రస్తుతం అందుబాటులో ఉన్న, స్థానికంగా బహుమాధ్యమ సామర్థ్యం కలిగిన ప్రత్యామ్నాయాన్ని ఉపయోగిస్తుంది `Llama-4-Scout-17B-16E-Instruct`, ఇది ప్రస్తుతం అందుబాటులో ఉన్న స్థానిక బహుమాధ్యమ ప్రత్యామ్నాయం. 


### బహుమాధ్యమ మద్దతు (Llama 3.2 భావన; ఉదాహరణలో ఉపయోగించేది `Llama-4-Scout-17B-16E-Instruct`)

```python 
import base64
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Llama-3.2-90B-Vision-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-4-Scout-17B-16E-Instruct, a currently available natively multimodal alternative, instead
model_name = "Llama-4-Scout-17B-16E-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)

# Images are sent as a base64-encoded data URL inside the user message
with open("sample.jpg", "rb") as image_file:
    image_data = base64.b64encode(image_file.read()).decode("utf-8")

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that describes images in detail.",
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}",
                        "detail": "low",
                    },
                },
            ],
        },
    ],
    model=model_name,
)

print(response.choices[0].message.content)
```

## నేర్చుకోవడం ఇక్కడితో ఆగదు; మీ ప్రయాణాన్ని కొనసాగించండి

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, మా [జనరేటివ్ AI అభ్యాస సేకరణను](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) చూడండి, తద్వారా మీ జనరేటివ్ AI పరిజ్ఞానాన్ని మరింత పెంచుకోవచ్చు!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->