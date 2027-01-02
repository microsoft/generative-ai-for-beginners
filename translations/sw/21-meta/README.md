# Kujenga kwa Kutumia Miundo ya Familia ya Meta 

## Utangulizi 

Somo hili litashughulikia: 

- Kuchunguza miundo miwili mikuu ya familia ya Meta - Llama 3.1 na Llama 3.2, pamoja na njia mbadala zinazopatikana kwa sasa zinazotumiwa katika sampuli za msimbo (Llama 3.3 na Llama 4) 
- Kuelewa matumizi na hali zinazofaa kwa kila modeli 
- Sampuli ya msimbo inayoonyesha vipengele vya kipekee vya kila modeli 


## Familia ya Miundo ya Meta 

Katika somo hili, tutachunguza modeli 2 kutoka familia ya Meta, au "Kundi la Llama" - Llama 3.1 na Llama 3.2. Mifano iliyopo ya msimbo hutumia matoleo ya Llama 3.3 na Llama 4 yanayopangishwa, lakini bado yamezuiwa katika kipindi cha miezi sita cha kujifunza kilichoelezwa hapa chini.

Miundo hii inapatikana katika matoleo tofauti na inaweza kupatikana kwenye katalogi ya [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Kumbuka:** GitHub Models ilisitishwa mwishoni mwa Julai 2026. Haya hapa maelezo zaidi kuhusu kutumia [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) kuunda mifano ya majaribio kwa kutumia miundo ya AI.

> **Kizuizi cha mzunguko wa maisha (imekaguliwa tarehe 11 Desemba 2026):** Matoleo yanayopangishwa ya `Llama-3.3-70B-Instruct` na `Llama-4-Scout-17B-16E-Instruct` yanayotumika hapa chini yataacha kutumika tarehe **3 Februari 2027**, kabla ya tarehe ya mwisho ya **11 Juni 2027** Chaguo zake za uundaji hazijabadilika kwa sababu hakuna mbadala wa Meta unaooana na muda unaohitajika ambao umethibitishwa. Tazama [ukaguzi wa mzunguko wa maisha wa mtoa huduma](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Hii haimaanishi kuwa uzito wa Llama unaoweza kupakuliwa umesitishwa, wala kwamba mchapishaji mwingine ni mbadala sawa wa somo hili la Meta.

Ili kufungua tena maabara inayopangishwa, msimamizi anahitaji kuchagua njia ya upangishaji kutoka kwa mchapishaji huyo huyo yenye mzunguko wa maisha ulioandikwa: utumiaji wa kompyuta inayodhibitiwa ulioidhinishwa au mazingira ya ndani yanayoungwa mkono kando. Thibitisha leseni ya Llama, mahitaji ya kichapuzi au maunzi ya ndani, gharama, na tabia za kuita zana na kupokea picha zinazotumika hapa chini kabla ya kubadilisha msimbo. Hakuna mbadala ulioorodheshwa kwa matoleo haya yanayopangishwa katika ratiba iliyokaguliwa; usibadilishe kwenda kwa mchapishaji mwingine wala kudhani kuwa kupakua uzito kunathibitisha kuwa maabara inayopangishwa bado inafanya kazi.

Hakuna ingizo la Meta/Llama lililopatikana katika katalogi ya Foundry Local iliyokaguliwa kwa
ukaguzi huu. Hakuna mbadala wa Foundry Local wala maabara ya ndani inayofanya kazi ya kutumia zana na/maono inayodaiwa kuwepo.
Tazama [jedwali la uoanifu wa ndani](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Matoleo ya Modeli (kama yalivyoshughulikiwa awali katika somo hili): 
- Llama 3.1 - 70B Instruct (imesitishwa) 
- Llama 3.1 - 405B Instruct (imesitishwa) 
- Llama 3.2 - 11B Vision Instruct (imesitishwa) 
- Llama 3.2 - 90B Vision Instruct (imesitishwa) 

Njia mbadala zinazopatikana kwa sasa na zinazotumika katika mifano ya msimbo: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Kumbuka: Matoleo ya Llama 3 yaliyojadiliwa hapo juu yamehifadhiwa kwa ajili ya muktadha wa kihistoria na hayapatikani tena katika Microsoft Foundry Models.*

## Llama 3.1 

Ikiwa na vigezo bilioni 405, Llama 3.1 iko katika kundi la LLM za chanzo huria. 

Modeli hii ni toleo lililoboreshwa la Llama 3 la awali, likiwa na: 

- Dirisha kubwa zaidi la muktadha - tokeni 128k dhidi ya tokeni 8k 
- Idadi kubwa zaidi ya tokeni za matokeo - 4096 dhidi ya 2048 
- Usaidizi bora zaidi wa lugha nyingi - kutokana na ongezeko la tokeni za mafunzo 

Haya huiwezesha Llama 3.1 kushughulikia hali ngumu zaidi za matumizi wakati wa kuunda programu za GenAI, zikiwemo: 
- Uwezo asilia wa kuita vitendaji - uwezo wa kuita zana na vitendaji vya nje ya mtiririko wa kazi wa LLM
- Utendaji bora wa RAG - kutokana na dirisha kubwa zaidi la muktadha 
- Uzalishaji wa data sanisi - uwezo wa kuunda data bora kwa kazi kama vile urekebishaji wa modeli 

### Uwezo Asilia wa Kuita Vitendaji 

Llama 3.1 imeboreshwa kwa mafunzo maalum ili iwe na ufanisi zaidi katika kuita vitendaji au zana. Pia ina zana mbili zilizojengewa ndani ambazo modeli inaweza kutambua kuwa zinahitajika, kulingana na kidokezo kutoka kwa mtumiaji. Zana hizi ni: 

- **Brave Search** - Inaweza kutumiwa kupata taarifa za sasa, kama vile hali ya hewa, kwa kutafuta kwenye wavuti 
- **Wolfram Alpha** - Inaweza kutumiwa kufanya hesabu changamano zaidi za kihisabati, hivyo hakuna haja ya kuandika vitendaji vyako mwenyewe. 

Unaweza pia kuunda zana zako maalum ambazo LLM inaweza kuita. 

Katika mfano wa msimbo hapa chini: 

- Tunafafanua zana zinazopatikana (brave_search, wolfram_alpha) katika kidokezo cha mfumo. 
- Tuma kidokezo cha mtumiaji kinachouliza kuhusu hali ya hewa katika jiji fulani. 
- LLM itajibu kwa kuita zana ya Brave Search, na jibu hilo litafanana na hili `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Kumbuka: Mfano huu unaita zana pekee. Ikiwa ungependa kupata matokeo, utahitaji kufungua akaunti ya bila malipo kwenye ukurasa wa Brave API na kufafanua kitendaji chenyewe.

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

Ingawa ni LLM, kizuizi kimoja cha Llama 3.1 ni kutokuwa na uwezo wa kutumia aina nyingi za data. Yaani, haiwezi kutumia aina tofauti za ingizo, kama vile picha, kama vidokezo na kutoa majibu. Uwezo huu ni mojawapo ya vipengele vikuu vya Llama 3.2. Vipengele hivi pia vinajumuisha: 

- Uwezo wa kutumia aina nyingi za data - inaweza kuchanganua vidokezo vya maandishi na picha 
- Matoleo ya ukubwa mdogo hadi wa kati (11B na 90B) - hii hutoa chaguo rahisi za utumiaji, 
- Matoleo ya maandishi pekee (1B na 3B) - hii huruhusu modeli kutumiwa kwenye vifaa vya ukingo / na vifaa vya mkononi, na hutoa muda mfupi wa kusubiri 

Usaidizi wa aina nyingi za data ni hatua kubwa katika ulimwengu wa modeli za chanzo huria. Mfano wa msimbo hapa chini hutumia picha na kidokezo cha maandishi ili kupata uchanganuzi wa picha. Kwa kuwa Llama 3.2 90B Vision Instruct imesitishwa, mfano huu hutumia `Llama-4-Scout-17B-16E-Instruct`, mbadala inayopatikana kwa sasa yenye uwezo asilia wa kutumia aina nyingi za data. 


### Usaidizi wa Aina Nyingi za Data (Dhana ya Llama 3.2; mfano unatumia `Llama-4-Scout-17B-16E-Instruct`)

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

## Kujifunza hakuishii hapa; endelea na safari yako

Baada ya kukamilisha somo hili, tembelea [mkusanyiko wetu wa kujifunza kuhusu Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ili kuendelea kukuza maarifa yako ya Generative AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->