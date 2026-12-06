# Construirea cu modelele din familia Meta 

## Introducere 

Această lecție va acoperi: 

- Explorarea celor două modele principale din familia Meta - Llama 3.1 și Llama 3.2, plus alternativele disponibile în prezent utilizate în exemplele de cod (Llama 3.3 și Llama 4) 
- Înțelegerea cazurilor de utilizare și scenariilor pentru fiecare model 
- Exemplu de cod pentru a arăta caracteristicile unice ale fiecărui model 


## Familia de modele Meta 

În această lecție, vom explora 2 modele din familia Meta sau "turma Llama" - Llama 3.1 și Llama 3.2. Exemplele de cod executabile folosesc Llama 3.3 și Llama 4, care sunt alternative disponibile în prezent în catalogul Microsoft Foundry Models.

Aceste modele vin în variante diferite și sunt disponibile în [catalogul Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Notă:** GitHub Models a fost retras la sfârșitul lunii iulie 2026. Mai multe detalii despre utilizarea [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) pentru prototiparea cu modele AI.

> **Notă:** Versiunile specifice ale modelului pentru care a fost scrisă inițial această lecție (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) au fost retrase din catalogul Microsoft Foundry Models. Exemplele de cod de mai jos utilizează `Llama-3.3-70B-Instruct` și `Llama-4-Scout-17B-16E-Instruct` ca alternative disponibile în prezent în catalogul Microsoft Foundry Models, deci rulează și astăzi.

Variantele modelului (așa cum au fost acoperite inițial în această lecție): 
- Llama 3.1 - 70B Instruct (retrase) 
- Llama 3.1 - 405B Instruct (retrase) 
- Llama 3.2 - 11B Vision Instruct (retrase) 
- Llama 3.2 - 90B Vision Instruct (retrase) 

Alternativele disponibile în prezent utilizate în exemplele de cod: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Notă: Variantele Llama 3 discutate mai sus sunt păstrate pentru context istoric și nu mai sunt disponibile în Microsoft Foundry Models.*

## Llama 3.1 

Cu 405 miliarde de parametri, Llama 3.1 se încadrează în categoria LLM open source. 

Modelul este un upgrade față de versiunea anterioară Llama 3, oferind: 

- Fereastră de context mai mare - 128k tokeni vs 8k tokeni 
- Număr maxim mai mare de tokeni ieșiți - 4096 vs 2048 
- Suport multilingv mai bun - datorită creșterii numărului de tokeni folosiți în antrenament 

Aceste caracteristici permit Llama 3.1 să gestioneze cazuri de utilizare mai complexe la construirea aplicațiilor GenAI, inclusiv: 
- Apelarea nativă a funcțiilor - capacitatea de a apela instrumente și funcții externe în afara fluxului de lucru LLM
- Performanță RAG mai bună - datorită ferestrei de context mai largi 
- Generarea de date sintetice - capacitatea de a crea date eficiente pentru sarcini cum ar fi ajustarea fină 

### Apelarea nativă a funcțiilor 

Llama 3.1 a fost ajustat pentru a fi mai eficient în efectuarea apelurilor de funcții sau instrumente. Are, de asemenea, două instrumente integrate pe care modelul le poate identifica ca fiind necesare în funcție de promptul utilizatorului. Aceste instrumente sunt: 

- **Brave Search** - Poate fi folosit pentru a obține informații actualizate, cum ar fi vremea, printr-o căutare web 
- **Wolfram Alpha** - Poate fi folosit pentru calcule matematice mai complexe, astfel încât să nu fie nevoie să vă scrieți propriile funcții. 

De asemenea, puteți crea propriile instrumente personalizate pe care LLM-ul le poate apela. 

În exemplul de cod de mai jos: 

- Definim instrumentele disponibile (brave_search, wolfram_alpha) în promptul sistemului. 
- Trimitem un prompt al utilizatorului care întreabă despre vremea într-un anumit oraș. 
- LLM-ul va răspunde cu un apel către instrumentul Brave Search care va arăta astfel `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Notă: Acest exemplu face doar apelul către instrument, dacă doriți să obțineți rezultatele, va trebui să creați un cont gratuit pe pagina API Brave și să definiți funcția în sine.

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

Deși este un LLM, o limitare a Llama 3.1 este lipsa multimodalității. Adică, incapacitatea de a folosi diferite tipuri de intrări precum imagini ca prompturi și de a oferi răspunsuri. Această abilitate este una dintre caracteristicile principale ale Llama 3.2. Aceste caracteristici includ și: 

- Multimodalitate - capacitatea de a evalua atât prompturi text cât și imagini 
- Variante de mărime mică până la medie (11B și 90B) - oferă opțiuni flexibile de implementare, 
- Variante doar text (1B și 3B) - permit implementarea modelului pe dispozitive edge / mobile și oferă latență scăzută 

Suportul multimodal reprezintă un pas important în lumea modelelor open source. Exemplul de cod de mai jos primește atât o imagine cât și un prompt text pentru a obține o analiză a imaginii. Deoarece Llama 3.2 90B Vision Instruct a fost retras, exemplul folosește `Llama-4-Scout-17B-16E-Instruct`, o alternativă nativ multimodală disponibilă în prezent. 


### Suport multimodal (concept Llama 3.2; exemplul folosește `Llama-4-Scout-17B-16E-Instruct`)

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

## Învățarea nu se oprește aici, continuați călătoria

După finalizarea acestei lecții, consultați colecția noastră [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a continua să vă dezvoltați cunoștințele despre Generative AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->