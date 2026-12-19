# Izrada s modelima iz obitelji Meta 

## Uvod 

U ovoj lekciji obradit ćemo: 

- Istraživanje dvaju glavnih modela iz obitelji Meta — Llama 3.1 i Llama 3.2 — te trenutačno dostupnih alternativa koje se koriste u primjerima koda (Llama 3.3 i Llama 4) 
- Razumijevanje slučajeva upotrebe i scenarija za svaki model 
- Primjer koda koji prikazuje jedinstvene značajke svakog modela 


## Obitelj modela Meta 

U ovoj ćemo lekciji istražiti 2 modela iz obitelji Meta ili „stada Llama” — Llama 3.1 i Llama 3.2. Postojeći primjeri koda koriste ponude hostiranih modela Llama 3.3 i Llama 4, ali su i dalje blokirani tijekom šestomjesečnog razdoblja učenja opisanog u nastavku.

Ti modeli dolaze u različitim varijantama i dostupni su u katalogu [modela Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Napomena:** GitHub Models povučen je iz upotrebe krajem srpnja 2026. Više pojedinosti o izradi prototipova s pomoću modela umjetne inteligencije potražite u odjeljku [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) .

> **Blokada zbog životnog ciklusa (provjereno 11. prosinca 2026.):** Hostirane `Llama-3.3-70B-Instruct` i `Llama-4-Scout-17B-16E-Instruct` ponude koje se koriste u nastavku povlače se iz upotrebe **3. veljače 2027.**, prije roka **11. lipnja 2027.** . Odabir generacije ostaje nepromijenjen jer nije potvrđena kompatibilna zamjena iz obitelji Meta s traženim razdobljem podrške. Pogledajte [pregled životnog ciklusa pružatelja usluge](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). To ne znači da se povlače Llama težine koje se mogu preuzeti niti da je neki drugi izdavač odgovarajuća zamjena za ovu lekciju o modelima Meta.

Da bi se omogućio laboratorij s hostiranim modelima, osoba zadužena za održavanje mora odabrati put hostinga istog izdavača s dokumentiranim životnim ciklusom: odobrenu implementaciju na upravljanom računalstvu ili zasebno podržano lokalno okruženje. Prije izmjene koda provjerite licencu za Llamu, zahtjeve za akcelerator ili lokalni hardver, troškove te ponašanje pri pozivanju alata i unosu slika koje se koristi u nastavku. U provjerenom rasporedu za ove hostirane ponude nije navedena zamjena; nemojte prelaziti na drugog izdavača niti pretpostavljati da preuzimanje težina dokazuje da hostirani laboratorij i dalje radi.

Nijedan unos za Meta/Llama nije pronađen u katalogu Foundry Local provjerenom za ovaj
pregled. Ne tvrdi se da postoji zamjena u Foundry Localu ni da radi lokalni laboratorij za alate i/viziju.
Pogledajte [matricu lokalne kompatibilnosti](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Varijante modela (kako su izvorno obrađene u ovoj lekciji): 
- Llama 3.1 - 70B Instruct (povučen iz upotrebe) 
- Llama 3.1 - 405B Instruct (povučen iz upotrebe) 
- Llama 3.2 - 11B Vision Instruct (povučen iz upotrebe) 
- Llama 3.2 - 90B Vision Instruct (povučen iz upotrebe) 

Trenutačno dostupne alternative koje se koriste u primjerima koda: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Napomena: Varijante modela Llama 3 o kojima je prethodno bilo riječi zadržane su radi povijesnog konteksta i više nisu dostupne u Microsoft Foundry Models.*

## Llama 3.1 

S 405 milijardi parametara, Llama 3.1 pripada kategoriji LLM-ova otvorenog koda. 

Model je nadogradnja ranijeg izdanja Llama 3 koja donosi: 

- Veći kontekstni prozor — 128 tisuća tokena umjesto 8 tisuća tokena 
- Veći broj izlaznih tokena — 4096 umjesto 2048 
- Bolju višejezičnu podršku zahvaljujući većem broju tokena za treniranje 

Zahvaljujući tome, Llama 3.1 može obrađivati složenije slučajeve upotrebe pri izradi aplikacija generativne umjetne inteligencije, uključujući: 
- Izvorno pozivanje funkcija — mogućnost pozivanja vanjskih alata i funkcija izvan tijeka rada LLM-a
- Bolje performanse RAG-a — zahvaljujući većem kontekstnom prozoru 
- Generiranje sintetičkih podataka — mogućnost stvaranja kvalitetnih podataka za zadatke kao što je fino ugađanje 

### Izvorno pozivanje funkcija 

Llama 3.1 dodatno je podešen kako bi učinkovitije pozivao funkcije ili alate. Ima i dva ugrađena alata za koje model na temelju korisničkog upita može utvrditi da ih treba upotrijebiti. To su: 

- **Brave Search** — može se upotrijebiti za dohvaćanje ažurnih informacija, primjerice o vremenu, pretraživanjem weba 
- **Wolfram Alpha** — može se upotrijebiti za složenije matematičke izračune, pa nije potrebno pisati vlastite funkcije. 

Možete izraditi i vlastite prilagođene alate koje LLM može pozivati. 

U primjeru koda u nastavku: 

- Definiramo dostupne alate (brave_search, wolfram_alpha) u sistemskom upitu. 
- Šaljemo korisnički upit s pitanjem o vremenu u određenom gradu. 
- LLM će odgovoriti pozivom alata Brave Search, koji će izgledati ovako `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Napomena: Ovaj primjer samo poziva alat. Da biste dobili rezultate, morat ćete izraditi besplatan račun na stranici Brave API-ja i sami definirati funkciju.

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

Iako je LLM, jedno je od ograničenja modela Llama 3.1 nedostatak multimodalnosti. To znači da ne može upotrebljavati različite vrste ulaza, primjerice slike kao upite, i davati odgovore na njih. Ta je mogućnost jedna od glavnih značajki modela Llama 3.2. Ostale značajke uključuju: 

- Multimodalnost — mogućnost obrade tekstualnih upita i upita sa slikama 
- Varijante male do srednje veličine (11B i 90B) — što omogućuje fleksibilne mogućnosti implementacije, 
- Varijante koje obrađuju samo tekst (1B i 3B) — što omogućuje implementaciju modela na rubnim uređajima / i mobilnim uređajima te osigurava malu latenciju 

Podrška za multimodalnost velik je korak u svijetu modela otvorenog koda. Primjer koda u nastavku koristi sliku i tekstualni upit za analizu slike. Budući da je Llama 3.2 90B Vision Instruct povučen iz upotrebe, u primjeru se koristi `Llama-4-Scout-17B-16E-Instruct`, trenutačno dostupna izvorno multimodalna alternativa. 


### Podrška za multimodalnost (koncept modela Llama 3.2; u primjeru se koristi `Llama-4-Scout-17B-16E-Instruct`)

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

## Učenje se ovdje ne zaustavlja — nastavite dalje

Nakon što završite ovu lekciju, pogledajte našu zbirku [materijala za učenje generativne umjetne inteligencije](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) i nastavite širiti svoje znanje o generativnoj umjetnoj inteligenciji!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->