# Bygg med modellerna i Meta-familjen 

## Introduktion 

I den här lektionen går vi igenom: 

- De två huvudsakliga modellerna i Meta-familjen – Llama 3.1 och Llama 3.2 – samt de alternativ som för närvarande används i kodexemplen (Llama 3.3 och Llama 4) 
- Användningsområden och scenarier för varje modell 
- Kodexempel som visar de unika funktionerna hos varje modell 


## Modellerna i Meta-familjen 

I den här lektionen går vi igenom två modeller från Meta-familjen, eller ”Llama-flocken” – Llama 3.1 och Llama 3.2. De befintliga kodexemplen använder de hostade erbjudandena Llama 3.3 och Llama 4, men de är fortfarande blockerade under den sex månader långa inlärningsperiod som beskrivs nedan.

Modellerna finns i olika varianter och är tillgängliga i [Microsoft Foundry Models-katalogen](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Obs:** GitHub Models avvecklades i slutet av juli 2026. Här finns mer information om hur du använder [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) för att prototypa med AI-modeller.

> **Livscykelblockering (kontrollerat 11 december 2026):** De hostade `Llama-3.3-70B-Instruct` och `Llama-4-Scout-17B-16E-Instruct` erbjudandena som används nedan upphör **3 februari 2027**, före **11 juni 2027** brytdatumet. Valen av generering förblir oförändrade eftersom ingen kompatibel Meta-ersättare med den nödvändiga tidsramen har verifierats. Se [granskningen av leverantörernas livscykler](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Detta innebär inte att nedladdningsbara Llama-vikter avvecklas eller att en annan utgivare är en likvärdig ersättare för den här Meta-lektionen.

För att avblockera den hostade labbmiljön behöver en ansvarig välja en värdväg från samma utgivare med en dokumenterad livscykel: antingen en godkänd distribution med hanterad beräkningskapacitet eller en separat lösning för lokal körning med support. Bekräfta Llama-licensen, kraven på acceleratorer eller lokal maskinvara, kostnaden samt beteendet för verktygsanrop och bildinmatning som används nedan innan du ändrar koden. Inget ersättningsalternativ för de här hostade erbjudandena finns med i det kontrollerade schemat; byt inte till en annan utgivare och utgå inte från att nedladdning av vikter visar att den hostade labbmiljön fortfarande fungerar.

Ingen Meta-/Llama-post returnerades av Foundry Local-katalogen som kontrollerades för den här
granskningen. Ingen Foundry Local-ersättare eller fungerande lokal labbmiljö för verktyg och/vision utlovas.
Se [matrisen över lokal kompatibilitet](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Modellvarianter (som de ursprungligen behandlades i den här lektionen): 
- Llama 3.1 – 70B Instruct (avvecklad) 
- Llama 3.1 – 405B Instruct (avvecklad) 
- Llama 3.2 – 11B Vision Instruct (avvecklad) 
- Llama 3.2 – 90B Vision Instruct (avvecklad) 

Alternativ som för närvarande används i kodexemplen: 
- Llama 3.3 – 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout – 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Obs: Llama 3-varianterna som diskuteras ovan finns kvar som historisk referens och är inte längre tillgängliga i Microsoft Foundry Models.*

## Llama 3.1 

Med 405 miljarder parametrar tillhör Llama 3.1 kategorin LLM-modeller med öppen källkod. 

Modellen är en uppgradering av den tidigare versionen Llama 3 och erbjuder: 

- Större kontextfönster – 128k token jämfört med 8k token 
- Fler maximala utdatatecken – 4096 jämfört med 2048 
- Bättre flerspråksstöd – tack vare fler träningstoken 

Detta gör att Llama 3.1 kan hantera mer komplexa användningsområden vid utveckling av GenAI-program, bland annat: 
- Inbyggda funktionsanrop – möjligheten att anropa externa verktyg och funktioner utanför LLM-arbetsflödet
- Bättre RAG-prestanda – tack vare det större kontextfönstret 
- Syntetisk datagenerering – möjligheten att skapa användbara data för uppgifter som finjustering 

### Inbyggda funktionsanrop 

Llama 3.1 har finjusterats för att bli bättre på att anropa funktioner eller verktyg. Den har också två inbyggda verktyg som modellen kan identifiera som nödvändiga att använda utifrån användarens prompt. Dessa verktyg är: 

- **Brave Search** – Kan användas för att hämta aktuell information, till exempel väder, genom en webbsökning 
- **Wolfram Alpha** – Kan användas till mer avancerade matematiska beräkningar, så du behöver inte skriva egna funktioner. 

Du kan också skapa egna anpassade verktyg som LLM-modellen kan anropa. 

I kodexemplet nedan: 

- Definierar vi de tillgängliga verktygen (brave_search, wolfram_alpha) i systemprompten. 
- Skickar du en användarprompt som frågar om vädret i en viss stad. 
- Svarar LLM-modellen med ett verktygsanrop till Brave Search-verktyget, som ser ut så här `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Obs: Det här exemplet gör endast verktygsanropet. Om du vill få resultaten behöver du skapa ett kostnadsfritt konto på Brave API-sidan och själv definiera funktionen.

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

Trots att Llama 3.1 är en LLM är en begränsning att den saknar multimodalitet. Det innebär att den inte kan använda olika typer av indata, till exempel bilder som promptar, och ge svar utifrån dem. Denna förmåga är en av de viktigaste funktionerna i Llama 3.2. Funktionerna omfattar också: 

- Multimodalitet – kan utvärdera både text- och bildpromptar 
- Varianter i storlekar från små till medelstora (11B och 90B) – ger flexibla distributionsalternativ, 
- Varianter som endast hanterar text (1B och 3B) – gör att modellen kan distribueras på kantenheter / och mobila enheter och ger låg latens 

Det multimodala stödet är ett stort steg framåt för modeller med öppen källkod. Kodexemplet nedan använder både en bild och en textprompt för att analysera bilden. Eftersom Llama 3.2 90B Vision Instruct har avvecklats använder exemplet `Llama-4-Scout-17B-16E-Instruct`, ett för närvarande tillgängligt, inbyggt multimodalt alternativ. 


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

## Lärandet slutar inte här – fortsätt resan

När du har slutfört den här lektionen kan du ta en titt på vår [samling med utbildningsmaterial om generativ AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) för att fortsätta utveckla dina kunskaper om generativ AI!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->