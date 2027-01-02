# Bygging med Meta-familiemodellene 

## Introduksjon 

Denne leksjonen tar for seg: 

- Utforsking av de to viktigste modellene i Meta-familien – Llama 3.1 og Llama 3.2 – samt alternativene som for øyeblikket er tilgjengelige og brukes i kodeeksemplene (Llama 3.3 og Llama 4) 
- Forstå bruksområdene og scenarioene for hver modell 
- Kodeeksempler som viser de unike egenskapene til hver modell 


## Meta-familiens modeller 

I denne leksjonen utforsker vi to modeller fra Meta-familien, eller «Llama-flokken»: Llama 3.1 og Llama 3.2. De eksisterende kodeeksemplene bruker de vertsbaserte tilbudene Llama 3.3 og Llama 4, men er fortsatt blokkert i den seks måneder lange læringsperioden som beskrives nedenfor.

Disse modellene finnes i ulike varianter og er tilgjengelige i [katalogen over Microsoft Foundry-modeller](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Merk:** GitHub Models ble avviklet i slutten av juli 2026. Her finner du mer informasjon om hvordan du bruker [Microsoft Foundry-modeller](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) til å lage prototyper med AI-modeller.

> **Livssyklushinder (kontrollert 11. desember 2026):** De vertsbaserte `Llama-3.3-70B-Instruct` og `Llama-4-Scout-17B-16E-Instruct` tilbudene som brukes nedenfor, avvikles **3. februar 2027**, før **11. juni 2027** frist. Modellvalgene forblir uendret fordi det ikke er bekreftet at en kompatibel Meta-erstatning med den nødvendige tidshorisonten finnes. Se [gjennomgangen av leverandørenes livssyklus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Dette innebærer ikke at nedlastbare Llama-vekter avvikles, og heller ikke at en annen utgiver er en tilsvarende erstatning for denne Meta-leksjonen.

For å fjerne blokkeringen for det vertsbaserte laboratoriet må en vedlikeholder velge en vertsbasert løsning fra samme utgiver med en dokumentert livssyklus: en godkjent administrert databehandlingsdistribusjon eller et separat støttet lokalt kjøremiljø. Bekreft Llama-lisensen, kravene til akseleratorer eller lokal maskinvare, kostnadene og virkemåten for verktøykall og bildefunksjoner som brukes nedenfor, før du endrer koden. Ingen erstatning for disse vertsbaserte tilbudene er oppført i den kontrollerte tidsplanen. Ikke bytt til en annen utgiver, og ikke anta at nedlasting av vekter beviser at det vertsbaserte laboratoriet fortsatt fungerer.

Ingen Meta/Llama-oppføring ble returnert fra Foundry Local-katalogen som ble kontrollert for denne
gjennomgangen. Det hevdes ikke at det finnes noen Foundry Local-erstatning eller et fungerende lokalt verktøy-/og synslaboratorium.
Se [den lokale kompatibilitetsmatrisen](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Modellvarianter (slik leksjonen opprinnelig omhandlet dem): 
- Llama 3.1 – 70B Instruct (avviklet) 
- Llama 3.1 – 405B Instruct (avviklet) 
- Llama 3.2 – 11B Vision Instruct (avviklet) 
- Llama 3.2 – 90B Vision Instruct (avviklet) 

Alternativer som for øyeblikket er tilgjengelige og brukes i kodeeksemplene: 
- Llama 3.3 – 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout – 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Merk: Llama 3-variantene som er omtalt ovenfor, er beholdt som historisk kontekst og er ikke lenger tilgjengelige i Microsoft Foundry Models.*

## Llama 3.1 

Med 405 milliarder parametere hører Llama 3.1 til kategorien for store språkmodeller med åpen kildekode. 

Modellen er en oppgradering av den tidligere Llama 3-utgivelsen, med følgende forbedringer: 

- Større kontekstvindu – 128k token mot 8k token 
- Flere maksimale utdata-tokener – 4096 mot 2048 
- Bedre støtte for flere språk – takket være flere treningstokener 

Dette gjør at Llama 3.1 kan håndtere mer komplekse bruksområder i utviklingen av generative AI-applikasjoner, blant annet: 
- Innebygd funksjonskall – muligheten til å kalle eksterne verktøy og funksjoner utenfor arbeidsflyten til den store språkmodellen
- Bedre RAG-ytelse – takket være det større kontekstvinduet 
- Syntetisk datagenerering – muligheten til å lage effektive data for oppgaver som finjustering 

### Innebygd funksjonskall 

Llama 3.1 er finjustert for å bli bedre til å foreta funksjons- eller verktøykall. Den har også to innebygde verktøy som modellen kan identifisere som nødvendige å bruke basert på ledeteksten fra brukeren. Disse verktøyene er: 

- **Brave Search** – Kan brukes til å finne oppdatert informasjon, for eksempel værmeldinger, ved å søke på nettet 
- **Wolfram Alpha** – Kan brukes til mer avanserte matematiske beregninger, slik at du slipper å skrive egne funksjoner. 

Du kan også opprette egne verktøy som den store språkmodellen kan kalle. 

I kodeeksempelet nedenfor: 

- Definerer vi de tilgjengelige verktøyene (brave_search, wolfram_alpha) i systemledeteksten. 
- Sender vi en ledetekst fra en bruker som spør om været i en bestemt by. 
- Vil den store språkmodellen svare med et verktøykall til Brave Search-verktøyet, som vil se slik ut `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Merk: Dette eksempelet foretar bare verktøykallet. Hvis du vil hente resultatene, må du opprette en gratis konto på Brave API-siden og definere selve funksjonen.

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

Selv om Llama 3.1 er en stor språkmodell, er en av begrensningene at den ikke er multimodal. Det vil si at den ikke kan bruke ulike typer inndata, for eksempel bilder, som ledetekster og gi svar. Denne egenskapen er en av hovedfunksjonene i Llama 3.2. Andre funksjoner omfatter: 

- Multimodalitet – muligheten til å behandle både tekst- og bildeforledetekster 
- Varianter i liten til middels størrelse (11B og 90B) – dette gir fleksible distribusjonsalternativer, 
- Kun tekst-varianter (1B og 3B) – dette gjør at modellen kan distribueres på kantenheter / og mobile enheter, og gir lav ventetid 

Støtte for multimodalitet er et stort fremskritt for modeller med åpen kildekode. Kodeeksempelet nedenfor bruker både et bilde og en tekstledetekst for å analysere bildet. Siden Llama 3.2 90B Vision Instruct er avviklet, bruker eksempelet `Llama-4-Scout-17B-16E-Instruct`, et multimodalt alternativ som for øyeblikket er tilgjengelig som en innebygd modell. 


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

## Læringen stopper ikke her – fortsett reisen

Når du har fullført denne leksjonen, kan du utforske [læringssamlingen om generativ AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for å videreutvikle kunnskapen din om generativ AI!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->