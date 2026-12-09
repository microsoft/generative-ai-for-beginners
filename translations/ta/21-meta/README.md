# மெட்டா குடும்ப மாதிரிகளுடன் கட்டமைத்தல் 

## அறிமுகம் 

இந்த பாடம் கீழ்காணும் விஷயங்களைப் பதிவு செய்யும்: 

- இரண்டு முக்கிய மெட்டா குடும்ப மாதிரிகள் - Llama 3.1 மற்றும் Llama 3.2-ஐ ஆராய்தல், மற்றும் தற்போது இடுகைகள் பயன்பாட்டில் உள்ள மாற்றுப்பிகளான (Llama 3.3 மற்றும் Llama 4) குறியீடு எடுத்துக்காட்டுக்களில் பயன்படுத்தப்படும் மாற்றுகள் 
- ஒவ்வொரு மாதிரிக்கும் பயன்படுத்தப்படும் பயன்பாடுகள் மற்றும் சூழ்நிலைகளை புரிந்து கொள்வது 
- ஒவ்வொரு மாதிரியின் தனித்துவ அம்சங்களை காட்ட குறியீடு எடுத்துக்காட்டு 


## மெட்டா குடும்ப மாதிரிகள் 

இந்த பாடத்தில், நாம் மெட்டா குடும்பத்திலிருந்து 2 மாதிரிகள் அல்லது "Llama Herd" - Llama 3.1 மற்றும் Llama 3.2-ஐ ஆராயப்போகிறோம். இயங்கக்கூடிய குறியீடு எடுத்துக்காட்டுகள் தற்போதைய Microsoft Foundry Models பட்டியலில் உள்ள Llama 3.3 மற்றும் Llama 4 ஆகிய மாற்றுப்பிகளைக் கையாளுகின்றன.

இந்த மாதிரிகள் பல்வேறு வகைகளில் கிடைக்கின்றன மற்றும் [Microsoft Foundry Models பட்டியலில்](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) உள்ளன.

> **குறிப்பு:** GitHub Models ஜூலை 2026-இல் முடிவடைந்துவிட்டது. AI மாதிரிகளுடன் முன்மாதிரியாக பயன்படுத்த [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) பற்றிய மேலும் விவரங்கள் இங்கே உள்ளன.

> **குறிப்பு:** இந்த பாடம் ஆரம்பத்தில் எழுதப்பட்ட குறிப்பிட்ட மாதிரி பதிப்புகள் (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) Microsoft Foundry Models பட்டியலிலிருந்து விலகியுள்ளன. கீழுள்ள குறியீடு எடுத்துக்காட்டுகள் தற்போது Microsoft Foundry Models பட்டியலில் உள்ள `Llama-3.3-70B-Instruct` மற்றும் `Llama-4-Scout-17B-16E-Instruct` மாற்றுப்பிகளை பயன்படுத்துகின்றன, எனவே இவை இன்றும் இயங்குகின்றன.

மாதிரி வகைகள் (இந்த பாடத்தில் ஆரம்பத்தில் வந்தவாறு): 
- Llama 3.1 - 70B Instruct (முடிவடைந்தது) 
- Llama 3.1 - 405B Instruct (முடிவடைந்தது) 
- Llama 3.2 - 11B Vision Instruct (முடிவடைந்தது) 
- Llama 3.2 - 90B Vision Instruct (முடிவடைந்தது) 

தற்போது குறியீடு எடுத்துக்காட்டுகளில் பயன்படுத்தப்படும் மாற்றுப் பதிப்புகள்: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*குறிப்பு: மேலே விவாதிக்கப்பட்ட Llama 3 வகைகள் வரலாற்று சின்னமாகக் கொடுக்கப்பட்டுள்ளன மற்றும் Microsoft Foundry Models இல் இனிமேல் இல்லை.*

## Llama 3.1 

405 பில்லியன் அளவுடைய Llama 3.1 திறந்த மூல LLM வகையில் அடக்கம் பெறுகிறது. 

இந்த மாதிரி பழைய Llama 3 வெளியீட்டின் மேம்படுத்தப்பட்டது, கீழ்காணும் அம்சங்களுடன்: 

- பெரிதான பொற்கண் வாசகம் - 128k சொற்கள் مقابل 8k சொற்கள் 
- உயர்ந்த அதிகபட்ச வெளியீட்டுச் சொற்கள் - 4096 مقابل 2048 
- மேம்பட்ட பன்மொழி ஆதரவு - பயிற்சி சொற்களின் எண்ணிக்கை அதிகரித்ததால் 

இவை Llama 3.1-க்கு GenAI பயன்பாடுகளை கட்டமைப்பதில் மேலும் சிக்கலான பயன்பாடுகளை கையாள அனுமதிக்கின்றன, இவற்றில்: 
- உள்ளூர் செயல்பாட்டு அழைப்பு - LLM வேலைநிலையைத் தாண்டி வெளிப்புற கருவிகள் மற்றும் செயல்பாடுகளை அழைக்கும் திறன்
- மேம்பட்ட RAG செயல்திறன் - உயர் பொற்கண் வாசகத்தால் 
- செயற்கை தரவு உருவாக்கம் - சிறப்பிக்கப் பயிற்சி போன்ற பணிகளுக்கான பயனுள்ள தரவை உருவாக்கும் திறன் 

### உள்ளூர் செயல்பாட்டு அழைப்பு 

Llama 3.1 செயல்பாடுகளும் கருவி அழைப்புகளும் செய்ய மிகவும் திறனாக பரிசோதிக்கப்பட்டது. மேலும், இது பயனர் முன்மொழிவின் அடிப்படையில் தேவையானதில் கருதப்படும் இரண்டு கட்டமைக்கப்பட்ட கருவிகள் உள்ளன. இந்த கருவிகள்: 

- **Brave Search** - வலை தேடலில் காலத்தைப் போன்ற உள்நிலைத் தகவல்களை பெற பயன்படுத்தக்கூடியது 
- **Wolfram Alpha** - தனிப்பயன் செயல்பாடுகள் தேவையின்றி சிக்கலான கணித கணக்கீடுகளுக்கு பயன்படுத்தக்கூடியது. 

நீங்கள் தனிப்பயன் கருவிகளையும் உருவாக்கலாம், அவை LLM அழைக்க முடியும். 

கீழ்காணும் குறியீடு எடுத்துக்காட்டில்: 

- திட்ட_prompt இல் उपलब्ध கருவிகள் (brave_search, wolfram_alpha) வரையறுக்கப்பட்டுள்ளன. 
- ஒரு நகரத்தின் வானிலை பற்றி கேட்கும் பயனர் முன்மொழிவு அனுப்பப்பட்டுள்ளது. 
- LLM Brave Search கருவி அழைப்புடன் பதில் அளிக்கும், இது பின்வரும் போல இருக்கும் `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*குறிப்பு: இந்த எடுத்துக்காட்டு கருவி அழைப்பை மட்டுமே செய்கிறது, விளைவுகள்欲ன்பது என்றால், நீங்கள் Brave API பக்கத்தில் இலவச கணக்கை உருவாக்கி பயன்பாட்டை வரையறுக்க வேண்டும்.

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

LLM ஆனாலும், Llama 3.1 இல் ஒரு குறைவாக பன்மொழி செயல்பாடு இல்லாதது. அதாவது, படங்களை முன்மொழிவாக பயன்படுத்த முடியாமல் இருப்பது மற்றும் பதிலளிக்க முடியாமை. இந்த திறன் Llama 3.2 இன் முதன்மை அம்சங்களில் ஒன்று. மேலும் உள்ள அம்சங்கள்: 

- பன்மொழி திறன் - உரை மற்றும் பட முன்மொழிவுகளைக் கூட மதிப்பீடு செய்யும் திறன் 
- சிறிய மற்றும் நடுத்தர அளவிலான விதிவிதானங்கள் (11B மற்றும் 90B) - இது தகுந்த அமர்வு விருப்பங்களை வழங்கும், 
- உரை மட்டும் விதிவிதானங்கள் (1B மற்றும் 3B) - இது எல்லை அல்லது மொபைல் சாதனங்களில் மாதிரியை இயக்க அனுமதித்து குறைந்த தாமதம் வழங்கும் 

பன்மொழி ஆதரவு திறந்த மூல மாதிரிகளின் உலகில் பெரிய படியாக்கதை குறிக்கிறது. கீழுள்ள குறியீடு எடுத்துக்காட்டு ஒரு படம் மற்றும் உரை முன்மொழிவை எடுத்து படத்தின் பகுப்பாய்வைக் கொண்டுவரும். Llama 3.2 90B Vision Instruct முடிவடைந்துள்ளதால், எடுத்துக்காட்டு தற்போதைய பழக்கவழக்க விசேடமான `Llama-4-Scout-17B-16E-Instruct` பயன்படுத்துகிறது. 


### பன்மொழி ஆதரவு (Llama 3.2 கருத்து; எடுத்துக்காட்டு `Llama-4-Scout-17B-16E-Instruct` பயன்படுத்துகிறது)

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

## கற்கை இங்கே தங்காது, பயணம் தொடருங்கள்

இந்த பாடத்தை முடித்த பின்னர், எங்கள் [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) பாருங்கள் மற்றும் உங்கள் Generative AI அறிவை மேம்படுத்துங்கள்!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->