# Pagbuo Gamit ang mga Modelo ng Pamilya ng Meta 

## Panimula 

Tatalakayin sa araling ito ang: 

- Pagsusuri sa dalawang pangunahing modelo ng pamilya ng Meta - Llama 3.1 at Llama 3.2, pati na rin ang mga alternatibong kasalukuyang available na ginamit sa mga sample ng code (Llama 3.3 at Llama 4) 
- Pag-unawa sa mga gamit at sitwasyon para sa bawat modelo 
- Mga sample ng code na nagpapakita ng mga natatanging feature ng bawat modelo 


## Pamilya ng mga Modelo ng Meta 

Sa araling ito, susuriin natin ang 2 modelo mula sa pamilya ng Meta o "Llama Herd" - Llama 3.1 at Llama 3.2. Gumagamit ang mga napapatakbong halimbawa ng code ng Llama 3.3 at Llama 4, na mga alternatibong kasalukuyang available sa katalogo ng Microsoft Foundry Models.

May iba't ibang variant ang mga modelong ito at available ang mga ito sa [katalogo ng Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Paalala:** Itinigil ang GitHub Models sa katapusan ng Hulyo 2026. Narito ang higit pang detalye tungkol sa paggamit ng [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) para mag-prototype gamit ang mga AI model.

> **Paalala:** Mula noon ay inalis na sa katalogo ng Microsoft Foundry Models ang mga partikular na bersyon ng modelong pinagbatayan noong unang isinulat ang araling ito (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct). Ginagamit ng mga halimbawa ng code sa ibaba ang `Llama-3.3-70B-Instruct` at `Llama-4-Scout-17B-16E-Instruct` bilang mga alternatibong kasalukuyang available sa katalogo ng Microsoft Foundry Models, kaya gumagana pa rin ang mga ito ngayon.

Mga Variant ng Modelo (gaya ng orihinal na tinalakay sa araling ito): 
- Llama 3.1 - 70B Instruct (itinigil na) 
- Llama 3.1 - 405B Instruct (itinigil na) 
- Llama 3.2 - 11B Vision Instruct (itinigil na) 
- Llama 3.2 - 90B Vision Instruct (itinigil na) 

Mga alternatibong kasalukuyang available na ginamit sa mga halimbawa ng code: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Paalala: Pinananatili ang mga variant ng Llama 3 na tinalakay sa itaas para sa makasaysayang konteksto at hindi na available sa Microsoft Foundry Models.*

## Llama 3.1 

Sa 405 bilyong parameter, kabilang ang Llama 3.1 sa kategorya ng mga open source na LLM. 

Pag-upgrade ang modelong ito sa naunang inilabas na Llama 3 at nag-aalok ito ng: 

- Mas malaking context window - 128k token kumpara sa 8k token 
- Mas maraming Max Output Token - 4096 kumpara sa 2048 
- Mas mahusay na suporta sa maraming wika - dahil sa pagdami ng mga token sa pagsasanay 

Dahil dito, kayang pangasiwaan ng Llama 3.1 ang mas komplikadong mga gamit sa pagbuo ng mga GenAI application, kabilang ang: 
- Native Function Calling - ang kakayahang tumawag ng mga panlabas na tool at function sa labas ng workflow ng LLM
- Mas mahusay na performance ng RAG - dahil sa mas malaking context window 
- Pagbuo ng sintetikong data - ang kakayahang gumawa ng mabisang data para sa mga gawain gaya ng fine-tuning 

### Native Function Calling 

Na-fine-tune ang Llama 3.1 para maging mas mahusay sa pagtawag ng mga function o tool. Mayroon din itong dalawang built-in na tool na matutukoy ng modelo na kailangang gamitin batay sa prompt ng user. Ang mga tool na ito ay: 

- **Brave Search** - Magagamit ito para kumuha ng napapanahong impormasyon gaya ng lagay ng panahon sa pamamagitan ng paghahanap sa web 
- **Wolfram Alpha** - Magagamit ito para sa mas komplikadong mga kalkulasyong matematikal, kaya hindi na kailangang magsulat ng sarili mong mga function. 

Maaari ka ring gumawa ng sarili mong mga custom na tool na matatawag ng LLM. 

Sa halimbawa ng code sa ibaba: 

- Tinutukoy natin ang mga available na tool (brave_search, wolfram_alpha) sa system prompt. 
- Nagpapadala tayo ng prompt ng user na nagtatanong tungkol sa lagay ng panahon sa isang partikular na lungsod. 
- Tutugon ang LLM sa pamamagitan ng pagtawag sa tool na Brave Search, na magiging ganito ang hitsura `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Paalala: Tawag lang sa tool ang ginagawa ng halimbawang ito. Kung gusto mong makuha ang mga resulta, kakailanganin mong gumawa ng libreng account sa pahina ng Brave API at tukuyin ang mismong function.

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

Sa kabila ng pagiging LLM, isa sa mga limitasyon ng Llama 3.1 ang kawalan nito ng multimodality. Ibig sabihin, hindi ito makagamit ng iba't ibang uri ng input gaya ng mga larawan bilang prompt at makapagbigay ng mga tugon. Isa ang kakayahang ito sa mga pangunahing feature ng Llama 3.2. Kabilang din sa mga feature na ito ang: 

- Multimodality - may kakayahan itong magsuri ng mga prompt na teksto at larawan 
- Mga variant na maliit hanggang katamtaman ang laki (11B at 90B) - nagbibigay ito ng mga flexible na opsyon sa deployment, 
- Mga variant na teksto lang (1B at 3B) - nagbibigay-daan ito na mai-deploy ang modelo sa mga edge / mobile device at nagbibigay ito ng mababang latency 

Malaking hakbang ang suporta sa multimodal sa mundo ng mga open source na modelo. Kumukuha ang halimbawa ng code sa ibaba ng prompt na may larawan at teksto para makakuha ng pagsusuri sa larawan. Dahil itinigil na ang Llama 3.2 90B Vision Instruct, ginagamit ng halimbawa ang `Llama-4-Scout-17B-16E-Instruct`, isang alternatibong native na multimodal na kasalukuyang available. 


### Suporta sa Multimodal (konsepto ng Llama 3.2; ginagamit ng halimbawa ang `Llama-4-Scout-17B-16E-Instruct`)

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

## Hindi dito nagtatapos ang pagkatuto, ipagpatuloy ang paglalakbay

Pagkatapos makumpleto ang araling ito, bisitahin ang aming [koleksiyon ng pagkatuto tungkol sa Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para patuloy na mapalawak ang iyong kaalaman tungkol sa Generative AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->