# Kujenga kwa kutumia Modeli za Familia ya Meta 

## Utangulizi 

Somo hili litashughulikia: 

- Kuchunguza modeli kuu mbili za familia ya Meta - Llama 3.1 na Llama 3.2, pamoja na mbadala zinazopatikana sasa zinazotumika katika mifano ya msimbo (Llama 3.3 na Llama 4) 
- Kuelewa matumizi na hali za kila modeli 
- Mfano wa msimbo unaoonyesha vipengele vya kipekee vya kila modeli 


## Familia ya Modeli za Meta 

Katika somo hili, tutachunguza modeli 2 kutoka familia ya Meta au "Kundi la Llama" - Llama 3.1 na Llama 3.2. Mifano ya msimbo inayoweza kutekelezwa hutumia Llama 3.3 na Llama 4, ambazo ni mbadala zinazopatikana kwa sasa katika katalogi ya Microsoft Foundry Models.

Modeli hizi zina matoleo tofauti na zinapatikana katika [katalogi ya Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Kumbuka:** GitHub Models ilistaafishwa mwishoni mwa Julai 2026. Haya hapa maelezo zaidi kuhusu kutumia [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) kutengeneza mifano kwa kutumia modeli za AI.

> **Kumbuka:** Matoleo mahususi ya modeli ambazo somo hili liliandikwa awali zikizingatiwa (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) yameondolewa tangu wakati huo kwenye katalogi ya Microsoft Foundry Models. Mifano ya msimbo iliyo hapa chini hutumia `Llama-3.3-70B-Instruct` na `Llama-4-Scout-17B-16E-Instruct` kama mbadala zinazopatikana sasa katika katalogi ya Microsoft Foundry Models, kwa hiyo bado zinafanya kazi leo.

Matoleo ya Modeli (kama yalivyoshughulikiwa awali katika somo hili): 
- Llama 3.1 - 70B Instruct (imeondolewa) 
- Llama 3.1 - 405B Instruct (imeondolewa) 
- Llama 3.2 - 11B Vision Instruct (imeondolewa) 
- Llama 3.2 - 90B Vision Instruct (imeondolewa) 

Mbadala zinazopatikana sasa zinazotumika katika mifano ya msimbo: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Kumbuka: Matoleo ya Llama 3 yaliyojadiliwa hapo juu yamehifadhiwa kwa ajili ya muktadha wa kihistoria na hayapatikani tena katika Microsoft Foundry Models.*

## Llama 3.1 

Ikiwa na vigezo Bilioni 405, Llama 3.1 iko katika kundi la modeli kubwa za lugha (LLM) za chanzo huria. 

Modeli hii ni toleo lililoboreshwa la Llama 3 ya awali kwa kutoa: 

- Dirisha kubwa zaidi la muktadha - tokeni 128k dhidi ya tokeni 8k 
- Tokeni za juu zaidi za matokeo - 4096 dhidi ya 2048 
- Usaidizi bora zaidi wa lugha nyingi - kutokana na ongezeko la tokeni za mafunzo 

Haya huwezesha Llama 3.1 kushughulikia hali changamano zaidi za matumizi wakati wa kuunda programu za GenAI, zikiwemo: 
- Utekelezaji wa Vitendaji Asilia - uwezo wa kuita zana na vitendaji vya nje ya mtiririko wa kazi wa LLM
- Utendaji Bora wa RAG - kutokana na dirisha kubwa zaidi la muktadha 
- Uzalishaji wa Data Sanisi - uwezo wa kuunda data bora kwa kazi kama vile urekebishaji mzuri 

### Utekelezaji wa Vitendaji Asilia 

Llama 3.1 imerekebishwa vizuri ili iwe na ufanisi zaidi katika kutekeleza miito ya vitendaji au zana. Pia ina zana mbili zilizojengewa ndani ambazo modeli inaweza kutambua kuwa zinahitajika kutumiwa kulingana na kidokezo cha mtumiaji. Zana hizi ni: 

- **Brave Search** - Inaweza kutumiwa kupata maelezo ya kisasa kama vile hali ya hewa kwa kutafuta kwenye wavuti 
- **Wolfram Alpha** - Inaweza kutumiwa kufanya hesabu changamano zaidi za kihisabati ili usihitaji kuandika vitendaji vyako mwenyewe. 

Unaweza pia kuunda zana zako maalum ambazo LLM inaweza kuita. 

Katika mfano wa msimbo ulio hapa chini: 

- Tunafafanua zana zinazopatikana (brave_search, wolfram_alpha) katika kidokezo cha mfumo. 
- Tuma kidokezo cha mtumiaji kinachouliza kuhusu hali ya hewa katika jiji fulani. 
- LLM itajibu kwa kuita zana ya Brave Search, na jibu litaonekana hivi `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Kumbuka: Mfano huu unaita zana pekee; ikiwa ungependa kupata matokeo, utahitaji kuunda akaunti ya bila malipo kwenye ukurasa wa Brave API na kufafanua kitendaji chenyewe.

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

Licha ya kuwa LLM, kizuizi kimoja cha Llama 3.1 ni kutokuwa na uwezo wa kutumia aina nyingi za data. Yaani, kutoweza kutumia aina tofauti za ingizo kama vile picha kama vidokezo na kutoa majibu. Uwezo huu ni mojawapo ya vipengele vikuu vya Llama 3.2. Vipengele hivi pia vinajumuisha: 

- Uwezo wa kutumia aina nyingi za data - inaweza kutathmini vidokezo vya maandishi na picha 
- Tofauti za ukubwa mdogo hadi wa kati (11B na 90B) - hii hutoa chaguo za unyonyaji zinazoweza kubadilika, 
- Tofauti za maandishi pekee (1B na 3B) - hii huruhusu modeli kupelekwa kwenye vifaa vya pembeni / vya mkononi na hutoa ucheleweshaji mdogo 

Usaidizi wa kutumia aina nyingi za data ni hatua kubwa katika ulimwengu wa modeli za chanzo huria. Mfano wa msimbo ulio hapa chini hutumia picha na kidokezo cha maandishi ili kupata uchanganuzi wa picha. Kwa kuwa Llama 3.2 90B Vision Instruct imeondolewa, mfano huu unatumia `Llama-4-Scout-17B-16E-Instruct`, mbadala inayopatikana kwa sasa yenye uwezo asilia wa kutumia aina nyingi za data. 


### Usaidizi wa kutumia aina nyingi za data (dhana ya Llama 3.2; mfano huu unatumia `Llama-4-Scout-17B-16E-Instruct`)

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

Kujifunza hakuishii hapa, endelea na safari yako

Baada ya kukamilisha somo hili, tembelea [mkusanyiko wetu wa Mafunzo ya AI zalishi](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ili kuendelea kuimarisha maarifa yako kuhusu AI zalishi!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->