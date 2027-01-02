# Construirea cu modelele din familia Meta 

## Introducere 

În această lecție vom aborda: 

- Explorarea celor două modele principale din familia Meta — Llama 3.1 și Llama 3.2 — precum și a alternativelor disponibile în prezent, folosite în exemplele de cod (Llama 3.3 și Llama 4) 
- Înțelegerea cazurilor de utilizare și a scenariilor potrivite pentru fiecare model 
- Exemplu de cod care prezintă funcțiile unice ale fiecărui model 


## Familia de modele Meta 

În această lecție, vom explora 2 modele din familia Meta, numită și „turma Llama” — Llama 3.1 și Llama 3.2. Exemplele de cod existente folosesc ofertele găzduite Llama 3.3 și Llama 4, dar acestea rămân indisponibile pe durata perioadei de învățare de șase luni descrise mai jos.

Aceste modele sunt disponibile în variante diferite și pot fi găsite în [catalogul de modele Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Notă:** GitHub Models a fost retras la sfârșitul lunii iulie 2026. Aici găsiți mai multe detalii despre utilizarea [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) pentru prototiparea cu modele de IA.

> **Blocaj privind ciclul de viață (verificat la 11 decembrie 2026):** Ofertele găzduite de `Llama-3.3-70B-Instruct` și `Llama-4-Scout-17B-16E-Instruct` se retrag la **3 februarie 2027**, înainte de data-limită de **11 iunie 2027** Opțiunile de generare rămân neschimbate, deoarece nu a fost verificată nicio alternativă Meta compatibilă, cu orizontul necesar. Consultați [analiza ciclului de viață al furnizorului](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Acest lucru nu retrage ponderile Llama care pot fi descărcate și nici nu înseamnă că un alt editor este un înlocuitor echivalent pentru această lecție despre Meta.

Pentru a debloca laboratorul găzduit, un responsabil de mentenanță trebuie să aleagă o opțiune de găzduire de la același editor, cu un ciclu de viață documentat: o implementare aprobată pe infrastructură de calcul gestionată sau un mediu de execuție local, cu suport separat. Înainte de a modifica codul, confirmați licența Llama, cerințele privind acceleratoarele sau hardware-ul local, costurile și comportamentul de apelare a instrumentelor și de introducere a imaginilor descrise mai jos. În programul verificat nu este menționată nicio alternativă pentru aceste oferte găzduite; nu treceți la un alt editor și nu presupuneți că descărcarea ponderilor demonstrează că laboratorul găzduit încă funcționează.

Nicio intrare Meta/Llama nu a fost returnată de catalogul Foundry Local verificat pentru această
analiză. Nu se pretinde că există un înlocuitor în Foundry Local sau un laborator local funcțional de utilizare a instrumentelor și a/viziunii.
Consultați [matricea de compatibilitate locală](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Variantele modelului (așa cum au fost prezentate inițial în această lecție): 
- Llama 3.1 - 70B Instruct (retras) 
- Llama 3.1 - 405B Instruct (retras) 
- Llama 3.2 - 11B Vision Instruct (retras) 
- Llama 3.2 - 90B Vision Instruct (retras) 

Alternative disponibile în prezent, folosite în exemplele de cod: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Notă: Variantele Llama 3 discutate mai sus sunt păstrate pentru context istoric și nu mai sunt disponibile în Microsoft Foundry Models.*

## Llama 3.1 

Cu 405 de miliarde de parametri, Llama 3.1 se încadrează în categoria modelelor LLM cu sursă deschisă. 

Modelul reprezintă o îmbunătățire față de versiunea anterioară, Llama 3, prin: 

- O fereastră de context mai mare — 128k de tokenuri față de 8k 
- Un număr maxim mai mare de tokenuri de ieșire — 4096 față de 2048 
- Un suport multilingv mai bun — datorită creșterii numărului de tokenuri folosite la antrenare 

Aceste îmbunătățiri îi permit lui Llama 3.1 să gestioneze cazuri de utilizare mai complexe la crearea aplicațiilor GenAI, inclusiv: 
- Apelarea nativă a funcțiilor — posibilitatea de a apela instrumente și funcții externe, în afara fluxului de lucru al LLM-ului
- Performanță RAG mai bună — datorită ferestrei de context mai mari 
- Generarea de date sintetice — posibilitatea de a crea date utile pentru sarcini precum ajustarea fină 

### Apelarea nativă a funcțiilor 

Llama 3.1 a fost ajustat fin pentru a apela mai eficient funcții sau instrumente. De asemenea, are două instrumente încorporate, pe care modelul le poate identifica drept necesare pe baza solicitării utilizatorului. Aceste instrumente sunt: 

- **Brave Search** - Poate fi folosit pentru a obține informații actualizate, precum vremea, efectuând o căutare pe web 
- **Wolfram Alpha** - Poate fi folosit pentru calcule matematice mai complexe, astfel încât nu este necesar să vă scrieți propriile funcții. 

De asemenea, puteți crea propriile instrumente personalizate pe care LLM-ul le poate apela. 

În exemplul de cod de mai jos: 

- Definim instrumentele disponibile (brave_search, wolfram_alpha) în promptul de sistem. 
- Trimitem un prompt de la utilizator care întreabă despre vremea dintr-un anumit oraș. 
- LLM-ul va răspunde cu un apel către instrumentul Brave Search, care va arăta astfel `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Notă: Acest exemplu doar efectuează apelul către instrument. Pentru a obține rezultatele, va trebui să creați un cont gratuit pe pagina API-ului Brave și să definiți funcția propriu-zisă.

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

Deși este un LLM, Llama 3.1 are o limitare: nu este multimodal. Cu alte cuvinte, nu poate folosi diferite tipuri de intrări, precum imaginile, ca prompturi și nu poate genera răspunsuri pe baza lor. Această capacitate este una dintre principalele caracteristici ale Llama 3.2. Printre acestea se numără și: 

- Multimodalitate — poate procesa atât prompturi text, cât și prompturi cu imagini 
- Variante de dimensiuni mici și medii (11B și 90B) - oferă opțiuni flexibile de implementare, 
- Variante doar text (1B și 3B) - permit implementarea modelului la marginea rețelei pe / dispozitive mobile și oferă latență redusă 

Suportul multimodal reprezintă un pas important în lumea modelelor cu sursă deschisă. Exemplul de cod de mai jos folosește atât o imagine, cât și un prompt text pentru a obține o analiză a imaginii. Deoarece Llama 3.2 90B Vision Instruct a fost retras, exemplul folosește `Llama-4-Scout-17B-16E-Instruct`, o alternativă nativ multimodală disponibilă în prezent. 


### Suport multimodal (conceptul Llama 3.2; exemplul folosește `Llama-4-Scout-17B-16E-Instruct`)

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

## Învățarea nu se oprește aici; continuați parcursul

După ce terminați această lecție, consultați colecția noastră [de materiale de învățare despre IA generativă](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a vă aprofunda în continuare cunoștințele despre IA generativă!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->