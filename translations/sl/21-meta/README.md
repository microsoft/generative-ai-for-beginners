# Razvoj z modeli iz družine Meta 

## Uvod 

V tej lekciji bomo obravnavali: 

- Raziskali bomo dva glavna modela iz družine Meta – Llama 3.1 in Llama 3.2 ter trenutno razpoložljive alternative, uporabljene v vzorcih kode (Llama 3.3 in Llama 4) 
- Razumeli bomo primere uporabe in scenarije za vsak model 
- Vzorec kode, ki prikazuje edinstvene funkcije vsakega modela 


## Družina modelov Meta 

V tej lekciji bomo raziskali 2 modela iz družine Meta ali »črede Llama« – Llama 3.1 in Llama 3.2. Izvedljivi primeri kode uporabljajo Llama 3.3 in Llama 4, ki sta trenutno razpoložljivi alternativi v katalogu Microsoft Foundry Models.

Ti modeli so na voljo v različnih različicah v [katalogu Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Opomba:** GitHub Models je bil ukinjen konec julija 2026. Več podrobnosti o uporabi [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) za izdelavo prototipov z modeli umetne inteligence najdete tukaj.

> **Opomba:** Določene različice modelov, na katere se je ta lekcija prvotno nanašala (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct), so bile medtem odstranjene iz kataloga Microsoft Foundry Models. Spodnji primeri kode uporabljajo `Llama-3.3-70B-Instruct` in `Llama-4-Scout-17B-16E-Instruct` kot trenutno razpoložljivi alternativi v katalogu Microsoft Foundry Models, zato jih je še vedno mogoče zagnati.

Različice modelov (kot so bile prvotno predstavljene v tej lekciji): 
- Llama 3.1 - 70B Instruct (umaknjen) 
- Llama 3.1 - 405B Instruct (umaknjen) 
- Llama 3.2 - 11B Vision Instruct (umaknjen) 
- Llama 3.2 - 90B Vision Instruct (umaknjen) 

Trenutno razpoložljivi alternativi, uporabljeni v primerih kode: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Opomba: Zgoraj obravnavane različice Llama 3 so navedene zaradi zgodovinskega konteksta in niso več na voljo v Microsoft Foundry Models.*

## Llama 3.1 

S 405 milijardami parametrov Llama 3.1 spada v kategorijo odprtokodnih velikih jezikovnih modelov (LLM). 

Model je nadgradnja prejšnje izdaje Llama 3, saj ponuja: 

- Večje kontekstno okno – 128 tisoč žetonov namesto 8 tisoč 
- Večje največje število izhodnih žetonov – 4096 namesto 2048 
- Boljšo večjezično podporo – zaradi povečanja števila žetonov za učenje 

Te izboljšave modelu Llama 3.1 omogočajo obravnavo zahtevnejših primerov uporabe pri razvoju aplikacij generativne umetne inteligence, vključno z: 
- Izvornim klicanjem funkcij – možnostjo klicanja zunanjih orodij in funkcij zunaj poteka dela LLM
- Boljšim delovanjem RAG – zaradi večjega kontekstnega okna 
- Ustvarjanjem sintetičnih podatkov – možnostjo ustvarjanja učinkovitih podatkov za naloge, kot je natančna nastavitev 

### Izvorno klicanje funkcij 

Llama 3.1 je bil natančno prilagojen, da učinkoviteje kliče funkcije ali orodja. Ima tudi dve vgrajeni orodji, ki ju model lahko prepozna kot potrebni glede na uporabnikov poziv. Ti orodji sta: 

- **Brave Search** – Uporabimo ga lahko za pridobivanje ažurnih informacij, na primer o vremenu, z iskanjem po spletu 
- **Wolfram Alpha** – Uporabimo ga lahko za zahtevnejše matematične izračune, zato pisanje lastnih funkcij ni potrebno. 

Ustvarite lahko tudi svoja orodja po meri, ki jih lahko pokliče LLM. 

V spodnjem primeru kode: 

- V sistemskem pozivu določimo razpoložljiva orodja (brave_search, wolfram_alpha). 
- Pošljemo uporabniški poziv z vprašanjem o vremenu v določenem mestu. 
- LLM bo odgovoril s klicem orodja Brave Search, ki bo videti takole `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Opomba: Ta primer izvede samo klic orodja. Če želite pridobiti rezultate, boste morali ustvariti brezplačen račun na strani Brave API in sami določiti funkcijo.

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

Kljub temu, da je LLM, ima Llama 3.1 eno omejitev: nima večmodalnosti. To pomeni, da ne more uporabljati različnih vrst vhodov, kot so slike v pozivih, in nanje podajati odgovorov. Ta zmožnost je ena glavnih funkcij modela Llama 3.2. Med te funkcije spadajo tudi: 

- Večmodalnost – zmožnost obravnave besedilnih in slikovnih pozivov 
- Različice od majhne do srednje velikosti (11B in 90B) – zagotavljajo prilagodljive možnosti uvajanja, 
- Različice, ki obravnavajo samo besedilo (1B in 3B) – omogočajo uvedbo modela na robnih napravah oziroma mobilnih napravah ter zagotavljajo majhno zakasnitev 

Podpora za večmodalnost pomeni velik korak v svetu odprtokodnih modelov. Spodnji primer kode kot vhod uporabi sliko in besedilni poziv, da pridobi analizo slike. Ker je bil Llama 3.2 90B Vision Instruct umaknjen, primer uporablja `Llama-4-Scout-17B-16E-Instruct`, trenutno razpoložljivo izvorno večmodalno alternativo. 


### Podpora za večmodalnost (koncept modela Llama 3.2; primer uporablja `Llama-4-Scout-17B-16E-Instruct`)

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

## Učenje se tu ne konča, nadaljujte svojo pot

Ko končate to lekcijo, si oglejte našo [zbirko učnih vsebin o generativni umetni inteligenci](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še naprej nadgrajujte svoje znanje o generativni umetni inteligenci!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->