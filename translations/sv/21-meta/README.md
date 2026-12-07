# Bygga med Meta Family-modellerna 

## Introduktion 

Denna lektion kommer att täcka: 

- Utforska de två huvudsakliga modellerna i Metas familj – Llama 3.1 och Llama 3.2 – samt de för närvarande tillgängliga alternativen som används i kodexemplen (Llama 3.3 och Llama 4) 
- Förstå användningsområdena och scenarierna för varje modell 
- Kodexempel som visar de unika funktionerna hos varje modell 


## Meta Family av modeller 

I den här lektionen utforskar vi två modeller från Meta-familjen, eller ”Llama Herd” – Llama 3.1 och Llama 3.2. De körbara kodexemplen använder Llama 3.3 och Llama 4, som för närvarande finns tillgängliga som alternativ i Microsoft Foundry Models-katalogen.

Dessa modeller finns i olika varianter och är tillgängliga i [Microsoft Foundry Models-katalogen](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Obs:** GitHub Models avvecklades i slutet av juli 2026. Här finns mer information om hur du använder [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) för att skapa prototyper med AI-modeller.

> **Obs:** De specifika modellversioner som den här lektionen ursprungligen skrevs för (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) har sedan dess utgått ur katalogen Microsoft Foundry Models. Kodexemplen nedan använder `Llama-3.3-70B-Instruct` och `Llama-4-Scout-17B-16E-Instruct` som för närvarande tillgängliga alternativ i katalogen Microsoft Foundry Models, så de fungerar fortfarande idag.

Modellvarianter (så som de ursprungligen behandlades i den här lektionen): 
- Llama 3.1 - 70B Instruct (avvecklad) 
- Llama 3.1 - 405B Instruct (avvecklad) 
- Llama 3.2 - 11B Vision Instruct (avvecklad) 
- Llama 3.2 - 90B Vision Instruct (avvecklad) 

För närvarande tillgängliga alternativ som används i kodexemplen: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Obs: Llama 3-varianterna som diskuteras ovan finns kvar av historiska skäl och är inte längre tillgängliga i Microsoft Foundry Models.*

## Llama 3.1 

Med 405 miljarder parametrar passar Llama 3.1 in i kategorin open source LLM. 

Modellen är en uppgradering av den tidigare versionen Llama 3 genom att erbjuda: 

- Större kontextfönster - 128k tokens jämfört med 8k tokens 
- Större Max Output Tokens - 4096 jämfört med 2048 
- Bättre flerspråkigt stöd - tack vare ökat antal tränings-tokens 

Dessa möjliggör att Llama 3.1 kan hantera mer komplexa användningsfall vid byggande av GenAI-applikationer inklusive: 
- Inbyggda funktionsanrop - möjligheten att anropa externa verktyg och funktioner utanför LLM-flödet
- Bättre RAG-prestanda - tack vare det större kontextfönstret 
- Syntetisk datagenerering - möjligheten att skapa effektiv data för uppgifter som finjustering 

### Inbyggda funktionsanrop 

Llama 3.1 har finjusterats för att vara mer effektiv vid funktions- eller verktygsanrop. Den har också två inbyggda verktyg som modellen kan identifiera som behövande användas baserat på användarens prompt. Dessa verktyg är: 

- **Brave Search** - Kan användas för att få uppdaterad information som väder genom att göra en webbsökning 
- **Wolfram Alpha** - Kan användas för mer komplexa matematiska beräkningar så att du inte behöver skriva egna funktioner. 

Du kan också skapa egna anpassade verktyg som LLM kan anropa. 

I kodexemplet nedan: 

- Definierar vi tillgängliga verktyg (brave_search, wolfram_alpha) i systemprompten. 
- Skickar en användarprompt som frågar om vädret i en viss stad. 
- LLM svarar med ett verktygsanrop till Brave Search-verktyget som kommer att se ut så här `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Notera: Detta exempel gör endast verktygsanropet, om du vill få resultatet behöver du skapa ett gratis konto på Brave API-sidan och definiera funktionen själv.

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

Trots att det är en LLM, är en begränsning med Llama 3.1 dess brist på multimodalitet. Det vill säga, oförmågan att använda olika typer av indata som bilder som prompts och ge svar. Denna förmåga är en av huvudfunktionerna i Llama 3.2. Dessa funktioner inkluderar också: 

- Multimodalitet - har förmågan att utvärdera både text- och bildprompter 
- Mindre till medelstora storleksvarianter (11B och 90B) - detta ger flexibla distributionsalternativ, 
- Endast text-varianter (1B och 3B) - detta gör att modellen kan distribueras på edge / mobila enheter och ger låg latens 

Det multimodala stödet är ett stort steg framåt för öppna källkodsmodeller. Kodexemplet nedan använder både en bild och en textprompt för att få en analys av bilden. Eftersom Llama 3.2 90B Vision Instruct har tagits ur bruk använder exemplet `Llama-4-Scout-17B-16E-Instruct`, ett för närvarande tillgängligt inbyggt multimodalt alternativ. 


### Multimodalt stöd (Llama 3.2-koncept; exemplet använder `Llama-4-Scout-17B-16E-Instruct`)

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

## Lärandet slutar inte här, fortsätt resan

Efter att ha genomfört denna lektion, kolla in vår [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) för att fortsätta utveckla din kunskap om Generativ AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->