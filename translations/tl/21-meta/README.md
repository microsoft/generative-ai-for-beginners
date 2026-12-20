# Pagbuo Gamit ang mga Modelo ng Pamilyang Meta 

## Panimula 

Saklaw ng araling ito: 

- Pag-usisa sa dalawang pangunahing modelo ng pamilyang Meta—Llama 3.1 at Llama 3.2—pati na rin sa mga kasalukuyang alternatibong ginagamit sa mga sample ng code (Llama 3.3 at Llama 4) 
- Pag-unawa sa mga gamit at sitwasyon para sa bawat modelo 
- Sample ng code na nagpapakita ng mga natatanging katangian ng bawat modelo 


## Ang Pamilya ng mga Modelo ng Meta 

Sa araling ito, susuriin natin ang 2 modelo mula sa pamilya ng Meta o “Kawan ng Llama”—Llama 3.1 at Llama 3.2. Ginagamit ng mga kasalukuyang halimbawa ng code ang mga naka-host na alok na Llama 3.3 at Llama 4, ngunit nananatiling naka-block ang mga ito sa loob ng anim na buwang panahon ng pag-aaral na inilalarawan sa ibaba.

May iba't ibang variant ang mga modelong ito at makukuha ang mga ito sa [katalogo ng Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Paalala:** Itinigil na ang GitHub Models sa katapusan ng Hulyo 2026. Narito ang higit pang detalye tungkol sa paggamit ng [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) para gumawa ng mga prototype gamit ang mga AI model.

> **Hadlang sa lifecycle (sinuri noong 11 Disyembre 2026):** Ang mga naka-host na `Llama-3.3-70B-Instruct` at `Llama-4-Scout-17B-16E-Instruct` alok na ginagamit sa ibaba ay magtatapos sa **3 Pebrero 2027**, bago ang **11 Hunyo 2027** takdang petsa. Hindi nagbabago ang mga pagpipilian sa pagbuo ng mga ito dahil walang napatunayang katugmang kapalit mula sa Meta na may kinakailangang tagal ng suporta. Tingnan ang [pagsusuri sa lifecycle ng provider](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Hindi nito itinitigil ang mga nada-download na Llama weight o nangangahulugang katumbas na kapalit para sa araling ito ng Meta ang ibang publisher.

Para maalis ang hadlang sa naka-host na lab, kailangang pumili ang isang maintainer ng paraan ng pagho-host mula sa parehong publisher na may dokumentadong lifecycle: isang aprubadong deployment sa pinamamahalaang compute o isang hiwalay na sinusuportahang lokal na runtime. Kumpirmahin ang lisensya ng Llama, mga kinakailangan sa accelerator o lokal na hardware, gastos, at mga gawi sa pagtawag ng tool at pag-input ng larawan na ginagamit sa ibaba bago baguhin ang code. Walang nakalistang kapalit para sa mga naka-host na alok na ito sa sinuring iskedyul; huwag lumipat sa ibang publisher o ipalagay na patunay na gumagana pa rin ang naka-host na lab ang pag-download ng mga weight.

Walang Meta/Llama entry na ibinalik ng katalogo ng Foundry Local na sinuri para sa
pagsusuring ito. Walang kapalit sa Foundry Local o gumaganang lokal na tool/at vision lab na inaangking mayroon.
Tingnan ang [talahanayan ng lokal na compatibility](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Mga Variant ng Modelo (gaya ng orihinal na tinalakay sa araling ito): 
- Llama 3.1 - 70B Instruct (itinigil na) 
- Llama 3.1 - 405B Instruct (itinigil na) 
- Llama 3.2 - 11B Vision Instruct (itinigil na) 
- Llama 3.2 - 90B Vision Instruct (itinigil na) 

Mga kasalukuyang alternatibong ginagamit sa mga halimbawa ng code: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Paalala: Pinananatili ang mga variant ng Llama 3 na tinalakay sa itaas para sa kontekstong pangkasaysayan at hindi na available ang mga ito sa Microsoft Foundry Models.*

## Llama 3.1 

Sa 405 bilyong parameter, kabilang ang Llama 3.1 sa kategorya ng mga open source na LLM. 

Pag-upgrade ang modelong ito mula sa naunang bersyong Llama 3, na nag-aalok ng: 

- Mas malaking window ng konteksto - 128k token kumpara sa 8k token 
- Mas maraming maximum na output token - 4096 kumpara sa 2048 
- Mas mahusay na suporta sa maraming wika - dahil sa pagdami ng mga token sa pagsasanay 

Dahil dito, mas kayang pangasiwaan ng Llama 3.1 ang mas masalimuot na gamit kapag bumubuo ng mga GenAI application, kabilang ang: 
- Native na pagtawag ng function - kakayahang tumawag ng mga panlabas na tool at function sa labas ng workflow ng LLM
- Mas mahusay na performance sa RAG - dahil sa mas malaking window ng konteksto 
- Pagbuo ng sintetikong datos - kakayahang gumawa ng kapaki-pakinabang na datos para sa mga gawain gaya ng fine-tuning 

### Native na Pagtawag ng Function 

Inayos sa pamamagitan ng fine-tuning ang Llama 3.1 upang maging mas mahusay sa pagtawag ng mga function o tool. Mayroon din itong dalawang nakapaloob na tool na matutukoy ng modelo bilang kailangang gamitin batay sa prompt ng user. Ang mga tool na ito ay: 

- **Brave Search** - Magagamit ito para kumuha ng napapanahong impormasyon gaya ng lagay ng panahon sa pamamagitan ng paghahanap sa web 
- **Wolfram Alpha** - Magagamit ito para sa mas masalimuot na kalkulasyong matematikal kaya hindi na kailangang magsulat ng sarili mong mga function. 

Maaari ka ring gumawa ng sarili mong mga custom na tool na matatawagan ng LLM. 

Sa halimbawa ng code sa ibaba: 

- Itinatakda natin ang mga available na tool (brave_search, wolfram_alpha) sa system prompt. 
- Nagpapadala ng prompt ng user na nagtatanong tungkol sa lagay ng panahon sa isang partikular na lungsod. 
- Tutugon ang LLM sa pamamagitan ng pagtawag sa tool na Brave Search na magiging ganito ang hitsura `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Paalala: Sa halimbawang ito, tinatawag lang ang tool. Kung gusto mong makuha ang mga resulta, kailangan mong gumawa ng libreng account sa pahina ng Brave API at ikaw mismo ang magtakda ng function.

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

Bagama't LLM ang Llama 3.1, isa sa mga limitasyon nito ang kawalan ng multimodality. Ibig sabihin, hindi ito makagamit ng iba't ibang uri ng input gaya ng mga larawan bilang prompt at makapagbigay ng mga tugon. Isa sa mga pangunahing katangian ng Llama 3.2 ang kakayahang ito. Kabilang din sa mga katangiang ito ang: 

- Multimodality - may kakayahang magsuri ng mga prompt na parehong teksto at larawan 
- Mga variant na maliit hanggang katamtaman ang laki (11B at 90B) - nagbibigay ito ng mga flexible na opsyon sa deployment, 
- Mga variant na teksto lamang (1B at 3B) - nagbibigay-daan ito sa pag-deploy ng modelo sa mga edge / na mobile device at nagbibigay ng mababang latency 

Malaking hakbang sa mundo ng mga open source na modelo ang suporta sa multimodality. Gumagamit ang halimbawa ng code sa ibaba ng parehong larawan at text prompt para makakuha ng pagsusuri sa larawan. Dahil itinigil na ang Llama 3.2 90B Vision Instruct, ginagamit sa halimbawa ang `Llama-4-Scout-17B-16E-Instruct`, isang kasalukuyang alternatibong likas na sumusuporta sa multimodality. 


### Suporta sa Multimodality (Konsepto ng Llama 3.2; ginagamit sa halimbawa ang `Llama-4-Scout-17B-16E-Instruct`)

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

## Hindi rito nagtatapos ang pag-aaral—ipagpatuloy ang paglalakbay

Pagkatapos makumpleto ang araling ito, tingnan ang aming [koleksiyon ng pag-aaral sa Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para patuloy pang palawakin ang iyong kaalaman sa Generative AI!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->