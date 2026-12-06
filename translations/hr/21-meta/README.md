# Izrada s modelima iz obitelji Meta 

## Uvod 

Ova lekcija obuhvaća: 

- Istraživanje dvaju glavnih modela iz obitelji Meta - Llama 3.1 i Llama 3.2, kao i trenutačno dostupnih alternativa korištenih u primjerima koda (Llama 3.3 i Llama 4) 
- Razumijevanje slučajeva upotrebe i scenarija za svaki model 
- Primjer koda koji prikazuje jedinstvene značajke svakog modela 


## Obitelj modela Meta 

U ovoj ćemo lekciji istražiti 2 modela iz obitelji Meta ili „stada Llama” – Llama 3.1 i Llama 3.2. Primjeri koda koji se mogu pokrenuti koriste Llama 3.3 i Llama 4, trenutačno dostupne alternative u katalogu Microsoft Foundry Models.

Ti su modeli dostupni u različitim varijantama u [katalogu Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Napomena:** GitHub Models povučen je iz upotrebe krajem srpnja 2026. Ovdje možete pronaći više pojedinosti o upotrebi [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) za izradu prototipova s modelima umjetne inteligencije.

> **Napomena:** Konkretne verzije modela na temelju kojih je ova lekcija izvorno napisana (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) u međuvremenu su povučene iz kataloga Microsoft Foundry Models. U primjerima koda u nastavku koriste se `Llama-3.3-70B-Instruct` i `Llama-4-Scout-17B-16E-Instruct` kao trenutačno dostupne alternative u katalogu Microsoft Foundry Models, pa ih i danas možete pokrenuti.

Varijante modela (kako su izvorno obrađene u ovoj lekciji): 
- Llama 3.1 - 70B Instruct (povučen iz upotrebe) 
- Llama 3.1 - 405B Instruct (povučen iz upotrebe) 
- Llama 3.2 - 11B Vision Instruct (povučen iz upotrebe) 
- Llama 3.2 - 90B Vision Instruct (povučen iz upotrebe) 

Trenutačno dostupne alternative korištene u primjerima koda: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Napomena: Varijante Llama 3 spomenute iznad zadržane su radi povijesnog konteksta i više nisu dostupne u Microsoft Foundry Models.*

## Llama 3.1 

S 405 milijardi parametara, Llama 3.1 pripada kategoriji LLM-ova otvorenog koda. 

Model je nadogradnja prethodnog izdanja Llama 3 koja donosi: 

- Veći kontekstni prozor - 128 tisuća tokena naspram 8 tisuća tokena 
- Veći maksimalni broj izlaznih tokena - 4096 naspram 2048 
- Bolju višejezičnu podršku - zahvaljujući povećanom broju tokena za treniranje 

To omogućuje modelu Llama 3.1 da obrađuje složenije slučajeve upotrebe pri izradi aplikacija generativne umjetne inteligencije, uključujući: 
- Izvorno pozivanje funkcija - mogućnost pozivanja vanjskih alata i funkcija izvan tijeka rada LLM-a
- Bolje performanse RAG-a - zahvaljujući većem kontekstnom prozoru 
- Generiranje sintetičkih podataka - mogućnost stvaranja učinkovitih podataka za zadatke poput dodatnog treniranja 

### Izvorno pozivanje funkcija 

Llama 3.1 dodatno je treniran kako bi učinkovitije pozivao funkcije ili alate. Ima i dva ugrađena alata koje model može prepoznati kao potrebne na temelju korisničkog upita. Ti su alati: 

- **Brave Search** - Može se koristiti za dohvaćanje ažurnih informacija, primjerice o vremenskim prilikama, pretraživanjem weba 
- **Wolfram Alpha** - Može se koristiti za složenije matematičke izračune, pa nije potrebno pisati vlastite funkcije. 

Možete izraditi i vlastite prilagođene alate koje LLM može pozivati. 

U primjeru koda u nastavku: 

- U sistemskom upitu definiramo dostupne alate (brave_search, wolfram_alpha). 
- Šaljemo korisnički upit o vremenu u određenom gradu. 
- LLM će odgovoriti pozivom alata Brave Search, koji će izgledati ovako `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Napomena: Ovaj primjer samo poziva alat. Ako želite dobiti rezultate, morat ćete izraditi besplatan račun na stranici Brave API i definirati samu funkciju.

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

Unatoč tome što je LLM, jedno je ograničenje modela Llama 3.1 nedostatak multimodalnosti. To znači da ne može koristiti različite vrste ulaza, primjerice slike, kao upite i generirati odgovore. Ta je mogućnost jedna od glavnih značajki modela Llama 3.2. Ostale značajke uključuju: 

- Multimodalnost - mogućnost procjene tekstualnih i slikovnih upita 
- Varijante male do srednje veličine (11B i 90B) - omogućuju fleksibilne mogućnosti implementacije, 
- Varijante koje obrađuju samo tekst (1B i 3B) - omogućuju implementaciju modela na rubnim / mobilnim uređajima i pružaju malu latenciju 

Podrška za multimodalnost predstavlja velik korak u svijetu modela otvorenog koda. Primjer koda u nastavku koristi slikovni i tekstualni upit za analizu slike. Budući da je Llama 3.2 90B Vision Instruct povučen iz upotrebe, u primjeru se koristi `Llama-4-Scout-17B-16E-Instruct`, trenutačno dostupna izvorno multimodalna alternativa. 


### Multimodalna podrška (koncept modela Llama 3.2; primjer koristi `Llama-4-Scout-17B-16E-Instruct`)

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

## Učenje ne staje ovdje – nastavite svoje putovanje

Nakon što dovršite ovu lekciju, posjetite našu [zbirku sadržaja za učenje o generativnoj umjetnoj inteligenciji](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) i nastavite širiti svoje znanje o generativnoj umjetnoj inteligenciji!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->