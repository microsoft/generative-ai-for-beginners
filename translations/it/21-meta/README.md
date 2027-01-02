# Costruire con i modelli della famiglia Meta 

## Introduzione 

Questa lezione tratterà: 

- Esplorare i due principali modelli della famiglia Meta: Llama 3.1 e Llama 3.2, oltre alle alternative attualmente disponibili utilizzate negli esempi di codice (Llama 3.3 e Llama 4) 
- Comprendere i casi d'uso e gli scenari per ciascun modello 
- Esempio di codice per mostrare le funzionalità esclusive di ciascun modello 


## La famiglia di modelli Meta 

In questa lezione esploreremo 2 modelli della famiglia Meta, o «Llama Herd»: Llama 3.1 e Llama 3.2. Gli esempi di codice esistenti utilizzano le offerte ospitate Llama 3.3 e Llama 4, ma rimangono bloccati durante la finestra di apprendimento di sei mesi descritta di seguito.

Questi modelli sono disponibili in diverse varianti e nel catalogo [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Nota:** GitHub Models è stato ritirato alla fine di luglio 2026. Ecco maggiori dettagli su come usare [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) per prototipare con i modelli di IA.

> **Blocco dovuto al ciclo di vita (verificato l'11 dicembre 2026):** Le offerte ospitate `Llama-3.3-70B-Instruct` e `Llama-4-Scout-17B-16E-Instruct` utilizzate di seguito scadono il **3 febbraio 2027**, prima della **11 giugno 2027** data limite. Le opzioni di generazione rimangono invariate perché non è stata verificata alcuna sostituzione Meta compatibile con l'orizzonte temporale richiesto. Consulta la [revisione del ciclo di vita del provider](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Questo non comporta il ritiro dei pesi Llama scaricabili e non significa che un altro editore sia un sostituto equivalente per questa lezione su Meta.

Per sbloccare il laboratorio ospitato, un responsabile deve scegliere un percorso di hosting dello stesso editore con un ciclo di vita documentato: una distribuzione approvata su risorse di calcolo gestite oppure un runtime locale supportato separatamente. Prima di modificare il codice, verifica la licenza Llama, i requisiti di accelerazione hardware o hardware locale, i costi e i comportamenti di chiamata degli strumenti e di input delle immagini utilizzati di seguito. Nel calendario verificato non è elencata alcuna sostituzione per queste offerte ospitate; non passare a un altro editore e non dare per scontato che il download dei pesi dimostri che il laboratorio ospitato funzioni ancora.

Nessuna voce Meta/Llama è stata restituita dal catalogo Foundry Local consultato per questa
verifica. Non si dichiara alcuna alternativa Foundry Local né un laboratorio locale funzionante per strumenti/e visione.
Consulta la [matrice di compatibilità locale](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Varianti del modello (come trattate originariamente in questa lezione): 
- Llama 3.1 - 70B Instruct (ritirato) 
- Llama 3.1 - 405B Instruct (ritirato) 
- Llama 3.2 - 11B Vision Instruct (ritirato) 
- Llama 3.2 - 90B Vision Instruct (ritirato) 

Alternative attualmente disponibili utilizzate negli esempi di codice: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Nota: le varianti Llama 3 discusse sopra sono mantenute per contestualizzazione storica e non sono più disponibili in Microsoft Foundry Models.*

## Llama 3.1 

Con 405 miliardi di parametri, Llama 3.1 rientra nella categoria degli LLM open source. 

Il modello è un aggiornamento rispetto alla versione precedente, Llama 3, e offre: 

- Finestra di contesto più ampia: 128k token invece di 8k 
- Numero massimo di token in output più elevato: 4096 invece di 2048 
- Migliore supporto multilingue, grazie all'aumento dei token di addestramento 

Queste caratteristiche consentono a Llama 3.1 di gestire casi d'uso più complessi nello sviluppo di applicazioni di IA generativa, tra cui: 
- Chiamata nativa di funzioni: la capacità di chiamare strumenti e funzioni esterni al flusso di lavoro dell'LLM
- Migliori prestazioni RAG, grazie alla finestra di contesto più ampia 
- Generazione di dati sintetici: la capacità di creare dati efficaci per attività come la messa a punto 

### Chiamata nativa di funzioni 

Llama 3.1 è stato ottimizzato per essere più efficace nell'effettuare chiamate a funzioni o strumenti. Dispone inoltre di due strumenti integrati che il modello può riconoscere come necessari in base al prompt dell'utente. Questi strumenti sono: 

- **Brave Search** - Può essere utilizzato per ottenere informazioni aggiornate, ad esempio sul meteo, effettuando una ricerca sul web 
- **Wolfram Alpha** - Può essere utilizzato per calcoli matematici più complessi, senza dover scrivere funzioni personalizzate. 

Puoi anche creare strumenti personalizzati che l'LLM può chiamare. 

Nell'esempio di codice qui sotto: 

- Definiamo gli strumenti disponibili (brave_search, wolfram_alpha) nel prompt di sistema. 
- Invia un prompt utente che chieda informazioni sul meteo in una determinata città. 
- L'LLM risponderà con una chiamata allo strumento Brave Search, simile a questa `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Nota: questo esempio effettua solo la chiamata allo strumento. Per ottenere i risultati, dovrai creare un account gratuito nella pagina dell'API Brave e definire la funzione stessa.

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

Nonostante sia un LLM, un limite di Llama 3.1 è la mancanza di multimodalità, cioè l'incapacità di utilizzare diversi tipi di input, come immagini, nei prompt e di fornire risposte. Questa capacità è una delle caratteristiche principali di Llama 3.2. Tra le altre caratteristiche figurano: 

- Multimodalità: capacità di valutare prompt sia testuali sia basati su immagini 
- Varianti di dimensioni da piccole a medie (11B e 90B) - che offrono opzioni di distribuzione flessibili, 
- Varianti esclusivamente testuali (1B e 3B) - che consentono di distribuire il modello all'edge / su dispositivi mobili e offrono una bassa latenza 

Il supporto multimodale rappresenta un grande passo avanti nel mondo dei modelli open source. L'esempio di codice qui sotto utilizza un'immagine e un prompt testuale per ottenere un'analisi dell'immagine. Poiché Llama 3.2 90B Vision Instruct è stato ritirato, l'esempio utilizza `Llama-4-Scout-17B-16E-Instruct`, un'alternativa multimodale nativa attualmente disponibile. 


### Supporto multimodale (concetto di Llama 3.2; l'esempio utilizza `Llama-4-Scout-17B-16E-Instruct`)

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

## Il percorso di apprendimento non si ferma qui: continua il tuo viaggio

Dopo aver completato questa lezione, dai un'occhiata alla nostra [raccolta di contenuti per l'apprendimento dell'IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) per continuare ad ampliare le tue conoscenze sull'IA generativa!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->