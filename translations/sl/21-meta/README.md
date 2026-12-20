# Gradnja z modeli družine Meta 

## Uvod 

V tej lekciji bomo obravnavali: 

- Raziskovanje dveh glavnih modelov družine Meta – Llama 3.1 in Llama 3.2 – ter trenutno razpoložljivih alternativ, uporabljenih v vzorcih kode (Llama 3.3 in Llama 4) 
- Razumevanje primerov uporabe in scenarijev za posamezne modele 
- Vzorec kode, ki prikazuje edinstvene funkcije posameznega modela 


## Družina modelov Meta 

V tej lekciji bomo raziskali 2 modela iz družine Meta oziroma »črede Llama« – Llama 3.1 in Llama 3.2. Obstoječi primeri kode uporabljajo gostovani ponudbi Llama 3.3 in Llama 4, vendar sta do konca spodaj opisanega šestmesečnega obdobja za učenje še vedno blokirani.

Ti modeli so na voljo v različnih različicah in so na voljo v [katalogu modelov Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Opomba:** GitHub Models je bil ukinjen konec julija 2026. Več podrobnosti o uporabi najdete v razdelku [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) za izdelavo prototipov z modeli umetne inteligence.

> **Omejitev življenjskega cikla (preverjeno 11. decembra 2026):** Gostovani `Llama-3.3-70B-Instruct` in `Llama-4-Scout-17B-16E-Instruct` ponudbi, uporabljeni spodaj, se umakneta **3. februarja 2027**, pred **11. junijem 2027** rokom. Njune možnosti generiranja ostajajo nespremenjene, saj ni bil preverjen noben združljiv nadomestni model Meta z zahtevanim obdobjem razpoložljivosti. Oglejte si [pregled življenjskega cikla ponudnika](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). To ne pomeni ukinitve prenosljivih uteži Llama in tudi ne, da je drug založnik enakovredna zamenjava za to lekcijo o Meta.

Za odblokiranje gostovanega laboratorija mora vzdrževalec izbrati pot gostovanja istega založnika z dokumentiranim življenjskim ciklom: odobreno uvedbo na upravljani računalniški infrastrukturi ali ločeno podprto lokalno izvajalno okolje. Pred spremembo kode preverite licenco Llama, zahteve glede pospeševalnika ali lokalne strojne opreme, stroške ter spodaj uporabljena načina klicanja orodij in sprejemanja slikovnih vhodov. V preverjenem časovnem načrtu za te gostovane ponudbe ni navedena nobena zamenjava; ne preklopite na drugega založnika in ne predpostavljajte, da prenos uteži dokazuje, da gostovani laboratorij še vedno deluje.

V katalogu Foundry Local, preverjenem za ta pregled, ni bilo vrnjenega nobenega vnosa Meta/Llama
. Ne trdimo, da obstaja nadomestek Foundry Local ali delujoč lokalni laboratorij za/vision in orodja.
Oglejte si [matriko lokalne združljivosti](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Različice modelov (kot so bile prvotno obravnavane v tej lekciji): 
- Llama 3.1 – 70B Instruct (ukinjeno) 
- Llama 3.1 – 405B Instruct (ukinjeno) 
- Llama 3.2 – 11B Vision Instruct (ukinjeno) 
- Llama 3.2 – 90B Vision Instruct (ukinjeno) 

Trenutno razpoložljive alternative, uporabljene v primerih kode: 
- Llama 3.3 – 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout – 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Opomba: Različice Llama 3, obravnavane zgoraj, so navedene zaradi zgodovinskega konteksta in niso več na voljo v Microsoft Foundry Models.*

## Llama 3.1 

Llama 3.1 s 405 milijardami parametrov spada v kategorijo odprtokodnih LLM. 

Model je nadgradnja prejšnje izdaje Llama 3, saj ponuja: 

- Večje kontekstno okno – 128k žetonov namesto 8k žetonov 
- Večje največje število izhodnih žetonov – 4096 namesto 2048 
- Boljšo večjezično podporo zaradi večjega števila učnih žetonov 

Te izboljšave omogočajo modelu Llama 3.1 obravnavo zahtevnejših primerov uporabe pri izdelavi aplikacij generativne umetne inteligence, med drugim: 
- Izvorno klicanje funkcij – možnost klicanja zunanjih orodij in funkcij zunaj poteka dela LLM
- Boljše delovanje RAG zaradi večjega kontekstnega okna 
- Ustvarjanje sintetičnih podatkov – možnost ustvarjanja uporabnih podatkov za naloge, kot je fino prilagajanje 

### Izvorno klicanje funkcij 

Llama 3.1 je bil dodatno izpopolnjen, da učinkoviteje kliče funkcije oziroma orodja. Vključuje tudi dve vgrajeni orodji, za kateri lahko model na podlagi uporabnikovega poziva prepozna, da ju mora uporabiti. Ti orodji sta: 

- **Brave Search** – Z njim lahko z iskanjem po spletu pridobite aktualne informacije, na primer vremensko napoved 
- **Wolfram Alpha** – Uporabite ga lahko za zahtevnejše matematične izračune, zato vam ni treba pisati lastnih funkcij. 

Ustvarite lahko tudi lastna orodja po meri, ki jih lahko pokliče LLM. 

V spodnjem primeru kode: 

- Določimo razpoložljiva orodja (brave_search, wolfram_alpha) v sistemskem pozivu. 
- Pošljemo uporabniški poziv z vprašanjem o vremenu v določenem mestu. 
- LLM se bo odzval s klicem orodja Brave Search, ki bo videti takole `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Opomba: Ta primer izvede samo klic orodja. Če želite pridobiti rezultate, morate ustvariti brezplačen račun na strani API-ja Brave in določiti samo funkcijo.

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

Čeprav je Llama 3.1 LLM, je ena od njegovih omejitev pomanjkanje večmodalnosti. To pomeni, da ne more uporabljati različnih vrst vhodov, kot so slike, kot pozive in nato ustvarjati odgovorov. Ta zmožnost je ena glavnih funkcij modela Llama 3.2. Med njegove funkcije spadajo tudi: 

- Večmodalnost – omogoča obdelavo besedilnih pozivov in pozivov s slikami 
- Različice majhne do srednje velikosti (11B in 90B) – to omogoča prilagodljive možnosti uvedbe, 
- Različice samo z besedilom (1B in 3B) – to omogoča uvedbo modela na robnih napravah / in mobilnih napravah ter zagotavlja nizko zakasnitev 

Podpora za večmodalnost pomeni velik korak v svetu odprtokodnih modelov. Spodnji primer kode za analizo slike uporabi tako sliko kot besedilni poziv. Ker je bil Llama 3.2 90B Vision Instruct ukinjen, primer uporablja `Llama-4-Scout-17B-16E-Instruct`, trenutno razpoložljivo izvorno večmodalno alternativo. 


### Podpora za večmodalnost (koncept Llama 3.2; primer uporablja `Llama-4-Scout-17B-16E-Instruct`)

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

## Učenje se tu ne konča – nadaljujte svojo pot

Ko končate to lekcijo, si oglejte našo zbirko [učnih gradiv o generativni umetni inteligenci](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še poglobite svoje znanje o generativni umetni inteligenci!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->