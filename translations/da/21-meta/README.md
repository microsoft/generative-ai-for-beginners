# Byg med Meta-familiens modeller 

## Introduktion 

Denne lektion gennemgår: 

- En gennemgang af de to vigtigste modeller i Meta-familien – Llama 3.1 og Llama 3.2 – samt de aktuelt tilgængelige alternativer, der bruges i kodeeksemplerne (Llama 3.3 og Llama 4) 
- Forstå anvendelsesområder og scenarier for hver model 
- Kodeeksempler, der viser hver models særlige funktioner 


## Meta-modelfamilien 

I denne lektion ser vi på 2 modeller fra Meta-familien eller "Llama-flokken" – Llama 3.1 og Llama 3.2. De eksisterende kodeeksempler bruger de hostede tilbud Llama 3.3 og Llama 4, men er fortsat blokeret i den seks måneder lange læringsperiode, der er beskrevet nedenfor.

Disse modeller findes i forskellige varianter og er tilgængelige i [kataloget over Microsoft Foundry-modeller](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Bemærk:** GitHub Models blev udfaset i slutningen af juli 2026. Her er flere oplysninger om brugen af [Microsoft Foundry-modeller](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) til at lave prototyper med AI-modeller.

> **Blokering på grund af livscyklus (kontrolleret 11. december 2026):** De hostede `Llama-3.3-70B-Instruct` og `Llama-4-Scout-17B-16E-Instruct` tilbud, der bruges nedenfor, udgår **3. februar 2027**, før **11. juni 2027** skæringsdatoen. De valgte generationer forbliver uændrede, fordi der ikke er verificeret en kompatibel Meta-erstatning med den krævede tidshorisont. Se [gennemgangen af udbydernes livscyklus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Dette udfaser ikke Llama-vægte, der kan downloades, og betyder heller ikke, at en anden udgiver er en tilsvarende erstatning for denne Meta-lektion.

For at fjerne blokeringen af det hostede laboratorium skal en vedligeholder vælge en hostingløsning fra samme udgiver med en dokumenteret livscyklus: en godkendt administreret beregningsinstallation eller et separat understøttet lokalt kørselsmiljø. Kontrollér Llama-licensen, kravene til acceleratorer eller lokal hardware, omkostningerne samt den værktøjskalds- og billedinputadfærd, der bruges nedenfor, før koden ændres. Der er ikke angivet nogen erstatning for disse hostede tilbud i den kontrollerede tidsplan; skift ikke til en anden udgiver, og gå ikke ud fra, at download af vægte beviser, at det hostede laboratorium stadig fungerer.

Ingen Meta/Llama-post blev returneret af Foundry Local-kataloget, der blev kontrolleret i forbindelse med denne
gennemgang. Der hævdes ikke at findes nogen Foundry Local-erstatning eller et fungerende lokalt værktøjs-/og visionslaboratorium.
Se [matricen for lokal kompatibilitet](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Modelvarianter (som oprindeligt dækket i denne lektion): 
- Llama 3.1 - 70B Instruct (udfaset) 
- Llama 3.1 - 405B Instruct (udfaset) 
- Llama 3.2 - 11B Vision Instruct (udfaset) 
- Llama 3.2 - 90B Vision Instruct (udfaset) 

Aktuelt tilgængelige alternativer, der bruges i kodeeksemplerne: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Bemærk: Llama 3-varianterne, der er omtalt ovenfor, er medtaget af hensyn til den historiske kontekst og er ikke længere tilgængelige i Microsoft Foundry-modeller.*

## Llama 3.1 

Med 405 milliarder parametre hører Llama 3.1 til kategorien open source-LLM'er. 

Modellen er en opgradering af den tidligere udgivelse Llama 3 og tilbyder: 

- Større kontekstvindue – 128k tokens mod 8k tokens 
- Flere maksimale outputtokens – 4096 mod 2048 
- Bedre flersproget understøttelse – takket være flere træningstokens 

Disse forbedringer gør Llama 3.1 i stand til at håndtere mere komplekse anvendelsestilfælde ved udvikling af GenAI-applikationer, herunder: 
- Indbygget funktionskald – muligheden for at kalde eksterne værktøjer og funktioner uden for LLM-arbejdsgangen
- Bedre RAG-ydeevne – takket være det større kontekstvindue 
- Generering af syntetiske data – muligheden for at skabe effektive data til opgaver som finjustering 

### Indbygget funktionskald 

Llama 3.1 er blevet finjusteret til at være bedre til at foretage funktions- eller værktøjskald. Den har også to indbyggede værktøjer, som modellen kan identificere som relevante at bruge ud fra brugerens prompt. Disse værktøjer er: 

- **Brave Search** - Kan bruges til at hente opdaterede oplysninger, f.eks. om vejret, ved at søge på nettet 
- **Wolfram Alpha** - Kan bruges til mere komplekse matematiske beregninger, så det er ikke nødvendigt at skrive sine egne funktioner. 

Du kan også oprette dine egne brugerdefinerede værktøjer, som LLM'en kan kalde. 

I kodeeksemplet nedenfor: 

- Definerer vi de tilgængelige værktøjer (brave_search, wolfram_alpha) i systemprompten. 
- Sender vi en brugerprompt, der spørger til vejret i en bestemt by. 
- Vil LLM'en svare med et værktøjskald til Brave Search-værktøjet, som vil se sådan ud `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Bemærk: Dette eksempel foretager kun værktøjskaldet. Hvis du vil hente resultaterne, skal du oprette en gratis konto på Brave API-siden og selv definere funktionen.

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

Selvom Llama 3.1 er en LLM, er en af dens begrænsninger manglen på multimodalitet. Det vil sige, at den ikke kan bruge forskellige typer input, f.eks. billeder, som prompts og give svar. Denne funktion er en af de vigtigste nyheder i Llama 3.2. Funktionerne omfatter også: 

- Multimodalitet – kan analysere både tekst- og billedprompts 
- Varianter i små til mellemstore størrelser (11B og 90B) - dette giver fleksible implementeringsmuligheder, 
- Varianter med kun tekst (1B og 3B) - dette gør det muligt at implementere modellen på edge-enheder / og mobilenheder og giver lav latenstid 

Den multimodale understøttelse er et stort fremskridt inden for open source-modeller. Kodeeksemplet nedenfor bruger både et billede og en tekstprompt til at analysere billedet. Da Llama 3.2 90B Vision Instruct er udfaset, bruger eksemplet `Llama-4-Scout-17B-16E-Instruct`, et aktuelt tilgængeligt, indbygget multimodalt alternativ. 


### Multimodal understøttelse (Llama 3.2-koncept; eksemplet bruger `Llama-4-Scout-17B-16E-Instruct`)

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

## Læringen stopper ikke her – fortsæt rejsen

Når du har gennemført denne lektion, kan du se vores [samling af læringsressourcer om generativ AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for at fortsætte med at udvide din viden om generativ AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->