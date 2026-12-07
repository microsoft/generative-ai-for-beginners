# Meta Family మోడళ్లతో నిర్మించడం 

## పరిచయం 

ఈ పాఠంలో ఇవి ఉంటాయి: 

- Meta Familyలోని రెండు ప్రధాన మోడళ్లను అన్వేషించడం - Llama 3.1 మరియు Llama 3.2, అలాగే కోడ్ ఉదాహరణల్లో ఉపయోగించిన ప్రస్తుతం అందుబాటులో ఉన్న ప్రత్యామ్నాయాలు (Llama 3.3 మరియు Llama 4) 
- ప్రతి మోడల్‌కు సంబంధించిన వినియోగ సందర్భాలు, పరిస్థితులను అర్థం చేసుకోవడం 
- ప్రతి మోడల్ ప్రత్యేక లక్షణాలను చూపించే కోడ్ ఉదాహరణ 


## Meta Family మోడళ్లు 

ఈ పాఠంలో, Meta Family లేదా "Llama Herd" నుంచి 2 మోడళ్లను అన్వేషిస్తాము - Llama 3.1 మరియు Llama 3.2. అమలు చేయగల కోడ్ ఉదాహరణలు Llama 3.3 మరియు Llama 4ను ఉపయోగిస్తాయి; ఇవి Microsoft Foundry Models కేటలాగ్‌లో ప్రస్తుతం అందుబాటులో ఉన్న ప్రత్యామ్నాయాలు.

ఈ మోడళ్లకు విభిన్న వేరియంట్లు ఉన్నాయి; అవి [Microsoft Foundry Models కేటలాగ్](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)లో అందుబాటులో ఉన్నాయి.

> **గమనిక:** GitHub Models 2026 జూలై చివరలో నిలిపివేయబడింది. AI మోడళ్లతో ప్రోటోటైప్ చేయడానికి [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst)ను ఉపయోగించడం గురించి మరిన్ని వివరాలు ఇక్కడ ఉన్నాయి.

> **గమనిక:** ఈ పాఠం మొదట రాయబడిన నిర్దిష్ట మోడల్ వెర్షన్లు (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) అప్పటి నుంచి Microsoft Foundry Models కేటలాగ్ నుంచి తొలగించబడ్డాయి. దిగువ కోడ్ ఉదాహరణలు Microsoft Foundry Models కేటలాగ్‌లో ప్రస్తుతం అందుబాటులో ఉన్న ప్రత్యామ్నాయాలుగా `Llama-3.3-70B-Instruct` మరియు `Llama-4-Scout-17B-16E-Instruct`ను ఉపయోగిస్తాయి, కాబట్టి అవి ఇప్పటికీ అమలవుతాయి.

మోడల్ వేరియంట్లు (ఈ పాఠంలో మొదట చర్చించినవి): 
- Llama 3.1 - 70B Instruct (తొలగించబడింది) 
- Llama 3.1 - 405B Instruct (తొలగించబడింది) 
- Llama 3.2 - 11B Vision Instruct (తొలగించబడింది) 
- Llama 3.2 - 90B Vision Instruct (తొలగించబడింది) 

కోడ్ ఉదాహరణల్లో ఉపయోగించిన ప్రస్తుతం అందుబాటులో ఉన్న ప్రత్యామ్నాయాలు: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*గమనిక: పైన చర్చించిన Llama 3 వేరియంట్లు చారిత్రక సందర్భం కోసం ఉంచబడ్డాయి; Microsoft Foundry Modelsలో ఇకపై అందుబాటులో లేవు.*

## Llama 3.1 

405 బిలియన్ పారామీటర్లతో, Llama 3.1 ఓపెన్ సోర్స్ LLM వర్గంలోకి వస్తుంది. 

మునుపటి విడుదలైన Llama 3తో పోలిస్తే ఈ మోడల్‌లో చేసిన మెరుగుదలలు: 

- పెద్ద కాంటెక్స్ట్ విండో - 8k టోకెన్లకు బదులుగా 128k టోకెన్లు 
- పెద్ద గరిష్ఠ అవుట్‌పుట్ టోకెన్లు - 2048కు బదులుగా 4096 
- మెరుగైన బహుభాషా మద్దతు - శిక్షణ టోకెన్ల పెరుగుదల కారణంగా 

ఇవి GenAI అప్లికేషన్లను నిర్మించేటప్పుడు మరింత సంక్లిష్టమైన వినియోగ సందర్భాలను నిర్వహించడానికి Llama 3.1కు సహాయపడతాయి. వీటిలో: 
- స్థానిక ఫంక్షన్ కాలింగ్ - LLM వర్క్‌ఫ్లో వెలుపలి బాహ్య సాధనాలు, ఫంక్షన్లను పిలిచే సామర్థ్యం
- మెరుగైన RAG పనితీరు - అధిక కాంటెక్స్ట్ విండో కారణంగా 
- సింథటిక్ డేటా జనరేషన్ - ఫైన్-ట్యూనింగ్ వంటి పనుల కోసం ప్రభావవంతమైన డేటాను సృష్టించే సామర్థ్యం 

### స్థానిక ఫంక్షన్ కాలింగ్ 

ఫంక్షన్ లేదా సాధన కాల్స్ చేయడంలో మరింత సమర్థవంతంగా ఉండేలా Llama 3.1కు ఫైన్-ట్యూనింగ్ చేశారు. వినియోగదారు ఇచ్చిన ప్రాంప్ట్ ఆధారంగా ఉపయోగించాల్సినవిగా మోడల్ గుర్తించగలిగే రెండు అంతర్నిర్మిత సాధనాలు కూడా ఇందులో ఉన్నాయి. ఆ సాధనాలు: 

- **Brave Search** - వెబ్ శోధన చేసి వాతావరణం వంటి తాజా సమాచారాన్ని పొందడానికి ఉపయోగించవచ్చు 
- **Wolfram Alpha** - మీ స్వంత ఫంక్షన్లు రాయాల్సిన అవసరం లేకుండా మరింత సంక్లిష్టమైన గణిత లెక్కల కోసం ఉపయోగించవచ్చు. 

LLM పిలవగలిగే మీ స్వంత అనుకూల సాధనాలను కూడా సృష్టించవచ్చు. 

దిగువ కోడ్ ఉదాహరణలో: 

- అందుబాటులో ఉన్న సాధనాలను (brave_search, wolfram_alpha) సిస్టమ్ ప్రాంప్ట్‌లో నిర్వచిస్తాము. 
- ఒక నిర్దిష్ట నగరంలోని వాతావరణం గురించి అడిగే వినియోగదారు ప్రాంప్ట్‌ను పంపిస్తాము. 
- LLM Brave Search సాధనానికి టూల్ కాల్‌తో స్పందిస్తుంది; అది ఇలా ఉంటుంది `<|python_tag|>brave_search.call(query="Stockholm weather")` 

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

LLM అయినప్పటికీ, Llama 3.1కు ఉన్న ఒక పరిమితి దాని మల్టీమోడల్ సామర్థ్యం లేకపోవడం. అంటే, ప్రాంప్ట్‌లుగా చిత్రాల వంటి విభిన్న రకాల ఇన్‌పుట్‌లను ఉపయోగించి ప్రతిస్పందనలు అందించే సామర్థ్యం లేకపోవడం. ఈ సామర్థ్యం Llama 3.2 ప్రధాన లక్షణాల్లో ఒకటి. ఈ లక్షణాల్లో ఇవి కూడా ఉన్నాయి: 

- మల్టీమోడల్ సామర్థ్యం - టెక్స్ట్, ఇమేజ్ ప్రాంప్ట్‌లు రెండింటినీ విశ్లేషించగలదు 
- చిన్న నుంచి మధ్యస్థ పరిమాణం గల వేరియంట్లు (11B మరియు 90B) - ఇవి అనువైన డిప్లాయ్‌మెంట్ ఎంపికలను అందిస్తాయి, 
- టెక్స్ట్-మాత్రమే వేరియంట్లు (1B మరియు 3B) - ఇవి మోడల్‌ను ఎడ్జ్ / మొబైల్ పరికరాల్లో డిప్లాయ్ చేయడానికి వీలు కల్పించి, తక్కువ లేటెన్సీని అందిస్తాయి 

మల్టీమోడల్ మద్దతు ఓపెన్ సోర్స్ మోడళ్ల ప్రపంచంలో ఒక పెద్ద ముందడుగు. దిగువ కోడ్ ఉదాహరణ చిత్రాన్ని విశ్లేషించడానికి చిత్రం మరియు టెక్స్ట్ ప్రాంప్ట్ రెండింటినీ తీసుకుంటుంది. Llama 3.2 90B Vision Instruct నిలిపివేయబడినందున, ఈ ఉదాహరణ ప్రస్తుతం అందుబాటులో ఉన్న, సహజంగానే మల్టీమోడల్ అయిన ప్రత్యామ్నాయం `Llama-4-Scout-17B-16E-Instruct`ను ఉపయోగిస్తుంది. 


### మల్టీమోడల్ మద్దతు (Llama 3.2 భావన; ఉదాహరణలో `Llama-4-Scout-17B-16E-Instruct` ఉపయోగించబడింది)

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

## నేర్చుకోవడం ఇక్కడితో ఆగదు, మీ ప్రయాణాన్ని కొనసాగించండి

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, మీ జనరేటివ్ AI పరిజ్ఞానాన్ని మరింత పెంచుకోవడానికి మా [జనరేటివ్ AI అభ్యాస సేకరణ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)ను చూడండి!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->