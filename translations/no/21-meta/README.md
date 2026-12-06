# Bygge med Meta-familie modellene 

## Innledning 

Denne leksjonen vil dekke: 

- Utforsking av de to hovedmodellene i Meta-familien – Llama 3.1 og Llama 3.2, samt de tilgjengelige alternativene som brukes i kodeeksemplene (Llama 3.3 og Llama 4) 
- Forstå bruksområdene og scenarioene for hver modell 
- Kodeeksempel som viser de unike funksjonene til hver modell 


## Meta-familien av modeller 

I denne leksjonen skal vi utforske to modeller fra Meta-familien, eller «Llama-flokken» – Llama 3.1 og Llama 3.2. De kjørbare kodeeksemplene bruker Llama 3.3 og Llama 4, som for øyeblikket er tilgjengelige alternativer i Microsoft Foundry Models-katalogen.

Disse modellene kommer i forskjellige varianter og er tilgjengelige i [Microsoft Foundry Models katalogen](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Merk:** GitHub Models ble avviklet ved utgangen av juli 2026. Her finner du mer informasjon om hvordan du bruker [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) til å lage prototyper med AI-modeller.

> **Merk:** De spesifikke modellversjonene som denne leksjonen opprinnelig ble skrevet for (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct), er siden blitt fjernet fra Microsoft Foundry Models-katalogen. Kodeeksemplene nedenfor bruker `Llama-3.3-70B-Instruct` og `Llama-4-Scout-17B-16E-Instruct` som tilgjengelige alternativer i Microsoft Foundry Models-katalogen, slik at de fortsatt kan kjøres i dag.

Modellvarianter (slik de opprinnelig ble dekket i denne leksjonen): 
- Llama 3.1 - 70B Instruct (utgått) 
- Llama 3.1 - 405B Instruct (utgått) 
- Llama 3.2 - 11B Vision Instruct (utgått) 
- Llama 3.2 - 90B Vision Instruct (utgått) 

For øyeblikket tilgjengelige alternativer brukt i kodeeksemplene: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Merk: Llama 3-variantene som er omtalt ovenfor, beholdes av historiske hensyn og er ikke lenger tilgjengelige i Microsoft Foundry Models.*

## Llama 3.1 

Med 405 milliarder parametere, faller Llama 3.1 inn i kategorien open source LLM. 

Modellen er en oppgradering av den tidligere utgivelsen Llama 3 ved å tilby: 

- Større kontekstvindu - 128k tokens vs 8k tokens 
- Større Maks Utgangs-Tokens - 4096 vs 2048 
- Bedre flerspråklig støtte - på grunn av økning i treningstokener 

Disse gjør at Llama 3.1 kan håndtere mer komplekse brukstilfeller når du bygger GenAI-applikasjoner, inkludert: 
- Native Funksjonskalling - muligheten til å kalle eksterne verktøy og funksjoner utenfor LLM-arbeidsflyten
- Bedre RAG-ytelse - takket være det høyere kontekstvinduet 
- Syntetisk datagenerering - muligheten til å lage effektiv data for oppgaver som finjustering 

### Native Funksjonskalling 

Llama 3.1 har blitt finjustert for å være mer effektiv til å gjøre funksjons- eller verktøykall. Den har også to innebygde verktøy som modellen kan identifisere som nødvendige å bruke basert på brukerens prompt. Disse verktøyene er: 

- **Brave Search** - Kan brukes for å få oppdatert informasjon som været ved å utføre et nettsøk 
- **Wolfram Alpha** - Kan brukes for mer komplekse matematiske beregninger, så det er ikke nødvendig å skrive dine egne funksjoner. 

Du kan også lage dine egne tilpassede verktøy som LLM-en kan kalle. 

I kodeeksempelet nedenfor: 

- Definerer vi tilgjengelige verktøy (brave_search, wolfram_alpha) i systemprompten. 
- Sender en brukerprompt som spør om været i en bestemt by. 
- LLM-en vil svare med et verktøykall til Brave Search-verktøyet som vil se slik ut `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Merk: Dette eksempelet gjør bare verktøykallet, dersom du vil ha resultatene må du opprette en gratis konto på Brave API-siden og definere funksjonen selv.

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

Til tross for å være en LLM, er en begrensning med Llama 3.1 dens mangel på multimodalitet. Det vil si manglende evne til å bruke forskjellige typer input som bilder som prompt og gi svar. Denne evnen er en av hovedfunksjonene til Llama 3.2. Disse funksjonene inkluderer også: 

- Multimodalitet - har evnen til å evaluere både tekst- og bilde-prompt 
- Varianter i liten til medium størrelse (11B og 90B) - dette gir fleksible distribusjonsmuligheter, 
- Tekst-only-varianter (1B og 3B) - dette gjør at modellen kan distribueres på edge / mobile enheter og gir lav ventetid 

Den multimodale støtten er et stort steg i verdenen av åpen kildekode-modeller. Kodeeksempelet nedenfor bruker både et bilde og en tekstprompt for å få en analyse av bildet. Siden Llama 3.2 90B Vision Instruct er avviklet, bruker eksempelet `Llama-4-Scout-17B-16E-Instruct`, et tilgjengelig, innebygd multimodalt alternativ. 


### Multimodal støtte (Llama 3.2-konsept; eksempelet bruker `Llama-4-Scout-17B-16E-Instruct`)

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

## Læringen stopper ikke her, fortsett reisen

Etter å ha fullført denne leksjonen, sjekk ut vår [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for å fortsette å øke din kunnskap om Generative AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->