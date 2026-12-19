# Meta குடும்ப மாடல்களுடன் உருவாக்குதல் 

## அறிமுகம் 

இந்தப் பாடத்தில் உள்ளடக்கப்படுபவை: 

- Meta குடும்பத்தின் இரண்டு முக்கிய மாடல்களான Llama 3.1 மற்றும் Llama 3.2 ஆகியவற்றையும், குறியீட்டு எடுத்துக்காட்டுகளில் தற்போது பயன்படுத்தப்படும் மாற்று மாடல்களையும் ஆராய்தல் (Llama 3.3 மற்றும் Llama 4) 
- ஒவ்வொரு மாடலுக்குமான பயன்பாடுகளையும் சூழல்களையும் புரிந்துகொள்ளுதல் 
- ஒவ்வொரு மாடலின் தனித்துவமான அம்சங்களைக் காட்டும் குறியீட்டு எடுத்துக்காட்டு 


## Meta மாடல் குடும்பம் 

இந்தப் பாடத்தில், Meta குடும்பத்தைச் சேர்ந்த அல்லது "Llama Herd" எனப்படும் குடும்பத்திலிருந்து Llama 3.1 மற்றும் Llama 3.2 ஆகிய இரண்டு மாடல்களை ஆராய்வோம். ஏற்கனவே உள்ள குறியீட்டு எடுத்துக்காட்டுகள், ஹோஸ்ட் செய்யப்பட்ட Llama 3.3 மற்றும் Llama 4 சலுகைகளைப் பயன்படுத்துகின்றன; ஆனால் கீழே விவரிக்கப்பட்டுள்ள ஆறு மாதக் கற்றல் காலத்திற்குள் அவை நிறுத்தப்படுகின்றன.

இந்த மாடல்கள் வெவ்வேறு வகைகளில் கிடைக்கின்றன; மேலும் இவற்றை [Microsoft Foundry Models பட்டியலில்](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **குறிப்பு:** GitHub Models 2026 ஜூலை இறுதியில் நிறுத்தப்பட்டது. இதைப் பயன்படுத்துவது குறித்த கூடுதல் விவரங்கள் [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) இல் AI மாடல்களைக் கொண்டு முன்மாதிரி உருவாக்குதல்.

> **வாழ்க்கைச் சுழற்சி தடையாளர் (2026 டிசம்பர் 11 அன்று சரிபார்க்கப்பட்டது):** கீழே பயன்படுத்தப்படும் ஹோஸ்ட் செய்யப்பட்ட `Llama-3.3-70B-Instruct` மற்றும் `Llama-4-Scout-17B-16E-Instruct` சலுகைகள் நிறுத்தப்படும் நாள் **2027 பிப்ரவரி 3**, இதற்கு முன் **2027 ஜூன் 11** என்ற காலக்கெடு வருகிறது. தேவையான காலவரம்புக்குள் பொருந்தக்கூடிய Meta மாற்று எதுவும் சரிபார்க்கப்படாததால், அவற்றின் உருவாக்கத் தேர்வுகள் மாற்றமின்றி உள்ளன. பார்க்கவும்: [வழங்குநரின் வாழ்க்கைச் சுழற்சி மதிப்பாய்வு](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). இதனால் பதிவிறக்கக்கூடிய Llama எடைகள் நிறுத்தப்படுவதில்லை; அல்லது வேறொரு வெளியீட்டாளர் இந்த Meta பாடத்திற்குச் சமமான மாற்று என்று பொருள்படுவதுமில்லை.

ஹோஸ்ட் செய்யப்பட்ட ஆய்வகத்தைத் தடையின்றி இயக்க, ஆவணப்படுத்தப்பட்ட வாழ்க்கைச் சுழற்சியைக் கொண்ட அதே வெளியீட்டாளரின் ஹோஸ்டிங் வழியைப் பராமரிப்பாளர் தேர்ந்தெடுக்க வேண்டும்: அங்கீகரிக்கப்பட்ட நிர்வகிக்கப்படும் கணினி வளப் பயன்பாடு அல்லது தனியாக ஆதரிக்கப்படும் உள்ளூர் இயக்கச் சூழல். குறியீட்டை மாற்றுவதற்கு முன், Llama உரிமம், முடுக்கி அல்லது உள்ளூர் வன்பொருள் தேவைகள், செலவு, மேலும் கீழே பயன்படுத்தப்படும் கருவி அழைப்பு மற்றும் பட உள்ளீட்டு நடத்தைகள் ஆகியவற்றை உறுதிப்படுத்தவும். சரிபார்க்கப்பட்ட அட்டவணையில் இந்த ஹோஸ்ட் செய்யப்பட்ட சலுகைகளுக்கு மாற்று எதுவும் பட்டியலிடப்படவில்லை; வேறொரு வெளியீட்டாளருக்கு மாறவோ, எடைகளைப் பதிவிறக்குவது ஹோஸ்ட் செய்யப்பட்ட ஆய்வகம் இன்னும் செயல்படுகிறது என்பதை நிரூபிக்கிறது என்று கருதவோ வேண்டாம்.

Meta-வின்/Llama பதிவு எதுவும், இந்த மதிப்பாய்வுக்காகச் சரிபார்க்கப்பட்ட Foundry Local பட்டியலில் கிடைக்கவில்லை.
Foundry Local மாற்று எதுவும் அல்லது செயல்படும் உள்ளூர் கருவி/பார்வை ஆய்வகம் இருப்பதாகக் கூறப்படவில்லை.
பார்க்கவும்: [உள்ளூர் பொருந்துதன்மை அட்டவணை](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

மாடல் வகைகள் (இந்தப் பாடத்தில் முதலில் உள்ளடக்கப்பட்டபடி): 
- Llama 3.1 - 70B Instruct (நிறுத்தப்பட்டது) 
- Llama 3.1 - 405B Instruct (நிறுத்தப்பட்டது) 
- Llama 3.2 - 11B Vision Instruct (நிறுத்தப்பட்டது) 
- Llama 3.2 - 90B Vision Instruct (நிறுத்தப்பட்டது) 

குறியீட்டு எடுத்துக்காட்டுகளில் பயன்படுத்தப்படும் தற்போது கிடைக்கக்கூடிய மாற்றுகள்: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*குறிப்பு: மேலே விவாதிக்கப்பட்ட Llama 3 வகைகள் வரலாற்றுச் சூழலுக்காக இங்கே தக்கவைக்கப்பட்டுள்ளன; Microsoft Foundry Models இல் இனி கிடைக்காது.*

## Llama 3.1 

405 பில்லியன் அளவுருக்களைக் கொண்ட Llama 3.1, திறந்த மூல LLM வகைக்குள் வருகிறது. 

முந்தைய Llama 3 வெளியீட்டிலிருந்து மேம்பட்டு, இந்த மாடல் பின்வருவனவற்றை வழங்குகிறது: 

- பெரிய சூழல் சாளரம் - 8k டோக்கன்களுடன் ஒப்பிடும்போது 128k டோக்கன்கள் 
- அதிகபட்ச வெளியீட்டு டோக்கன்கள் அதிகம் - 2048 உடன் ஒப்பிடும்போது 4096 
- சிறந்த பல்மொழி ஆதரவு - பயிற்சிக்குப் பயன்படுத்தப்பட்ட டோக்கன்களின் எண்ணிக்கை அதிகரித்ததால் 

இவை Llama 3.1, GenAI பயன்பாடுகளை உருவாக்கும்போது பின்வருவன உள்ளிட்ட மேலும் சிக்கலான பயன்பாடுகளைக் கையாள உதவுகின்றன: 
- இயல்பான செயல்பாட்டு அழைப்பு - LLM பணிச்சூழலுக்கு வெளியே உள்ள வெளிப்புறக் கருவிகளையும் செயல்பாடுகளையும் அழைக்கும் திறன்
- சிறந்த RAG செயல்திறன் - அதிக சூழல் சாளரம் இருப்பதால் 
- செயற்கைத் தரவு உருவாக்கம் - நுணுக்கப் பயிற்சி போன்ற பணிகளுக்குப் பயனுள்ள தரவை உருவாக்கும் திறன் 

### இயல்பான செயல்பாட்டு அழைப்பு 

செயல்பாடுகள் அல்லது கருவிகளை அழைப்பதில் மேலும் திறம்படச் செயல்படும்படி Llama 3.1 நுணுக்கப் பயிற்சி செய்யப்பட்டுள்ளது. பயனரின் அறிவுறுத்தலின் அடிப்படையில் பயன்படுத்தப்பட வேண்டும் என மாடல் அடையாளம் காணக்கூடிய இரண்டு உள்ளமைக்கப்பட்ட கருவிகளும் இதில் உள்ளன. அந்தக் கருவிகள்: 

- **Brave Search** இணையத் தேடலைச் செய்து வானிலை போன்ற புதுப்பித்த தகவல்களைப் பெற இதைப் பயன்படுத்தலாம் 
- **Wolfram Alpha** சிக்கலான கணிதக் கணக்கீடுகளுக்குப் பயன்படுத்தலாம்; எனவே உங்கள் சொந்த செயல்பாடுகளை எழுத வேண்டியதில்லை. 

LLM அழைக்கக்கூடிய உங்கள் சொந்தத் தனிப்பயன் கருவிகளையும் உருவாக்கலாம். 

கீழே உள்ள குறியீட்டு எடுத்துக்காட்டில்: 

- கிடைக்கக்கூடிய கருவிகளை வரையறுக்கிறோம் (brave_search, wolfram_alpha) கணினி அறிவுறுத்தலில். 
- குறிப்பிட்ட நகரத்தின் வானிலை பற்றிக் கேட்கும் பயனர் அறிவுறுத்தலை அனுப்பவும். 
- LLM, Brave Search கருவிக்கு ஒரு கருவி அழைப்புடன் பதிலளிக்கும்; அது இவ்வாறு இருக்கும் `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*குறிப்பு: இந்த எடுத்துக்காட்டு கருவி அழைப்பை மட்டுமே செய்கிறது. முடிவுகளைப் பெற விரும்பினால், Brave API பக்கத்தில் இலவசக் கணக்கை உருவாக்கி, செயல்பாட்டையும் வரையறுக்க வேண்டும்.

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

LLM ஆக இருந்தாலும், Llama 3.1-ன் ஒரு வரம்பு பல்வகை உள்ளீடுகளைக் கையாளும் திறன் இல்லாதது. அதாவது, படங்கள் போன்ற வெவ்வேறு வகையான உள்ளீடுகளை அறிவுறுத்தல்களாகப் பயன்படுத்தி பதில்களை வழங்க முடியாது. இந்தத் திறன் Llama 3.2-வின் முக்கிய அம்சங்களில் ஒன்றாகும். இதன் பிற அம்சங்கள்: 

- பலவகை உள்ளீடுகள் - உரை மற்றும் பட அறிவுறுத்தல்கள் இரண்டையும் மதிப்பிடும் திறன் 
- சிறியது முதல் நடுத்தர அளவு வரையிலான வகைகள் (11B மற்றும் 90B) - இது நெகிழ்வான பயன்பாட்டு விருப்பங்களை வழங்குகிறது, 
- உரை மட்டும் கொண்ட வகைகள் (1B மற்றும் 3B) - இதனால் மாடலை விளிம்பு சாதனங்களில் பயன்படுத்தலாம் / மொபைல் சாதனங்களில்; மேலும் தாமதம் குறைவாக இருக்கும் 

பலவகை உள்ளீடுகளுக்கான ஆதரவு, திறந்த மூல மாடல்களின் உலகில் ஒரு பெரிய முன்னேற்றமாகும். கீழே உள்ள குறியீட்டு எடுத்துக்காட்டு, ஒரு படத்தையும் உரை அறிவுறுத்தலையும் பயன்படுத்தி அந்தப் படத்தைப் பகுப்பாய்வு செய்கிறது. Llama 3.2 90B Vision Instruct நிறுத்தப்பட்டுள்ளதால், எடுத்துக்காட்டில் பயன்படுத்தப்படுவது `Llama-4-Scout-17B-16E-Instruct`, தற்போது கிடைக்கக்கூடிய, இயல்பாகவே பலவகை உள்ளீடுகளை ஆதரிக்கும் மாற்று மாடல். 


### பலவகை உள்ளீடுகளுக்கான ஆதரவு (Llama 3.2 கருத்து; எடுத்துக்காட்டில் பயன்படுத்தப்படுவது `Llama-4-Scout-17B-16E-Instruct`)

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

## கற்றல் இத்துடன் நிற்காது; உங்கள் பயணத்தைத் தொடருங்கள்

இந்தப் பாடத்தை முடித்த பிறகு, எங்கள் [ஜெனரேட்டிவ் AI கற்றல் தொகுப்பைப்](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) பார்த்து, ஜெனரேட்டிவ் AI பற்றிய உங்கள் அறிவை மேலும் மேம்படுத்துங்கள்!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->