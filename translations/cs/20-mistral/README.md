# Vytváření aplikací s modely Mistral 

## Úvod 

V této lekci se budeme věnovat: 
- prozkoumání různých modelů Mistral 
- porozumění případům použití a scénářům pro jednotlivé modely 
- ukázkám kódu, které předvádějí jedinečné funkce jednotlivých modelů. 

## Modely Mistral 

V této lekci prozkoumáme tři různé modely Mistral: 
**Mistral Large**, **Mistral Small** a **Mistral Nemo**. 

Níže uvedená cvičení s hostovanými modely Mistral vyžadují aktualizaci životního cyklu, než je bude možné používat během šestiměsíčního období kontroly. Podle stavu ověřeného dne **11. prosince 2026**, `Mistral-Large-3` je ve fázi preview a nemá zveřejněné datum ukončení podpory a `mistral-small-2503` je již zastaralý a jeho podpora končí **15. února 2027**. Před nasazením si přečtěte [přehled životního cyklu poskytovatele](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) .

Volby modelu pro generování zůstávají beze změny, dokud nebude ověřena kompatibilní náhrada Mistral. Navrhovaná náhrada Small `mistralai-mistral-small-4-119b-2603`, využívá spravované výpočetní prostředky. Průvodce [spravovanými výpočetními prostředky](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) dokumentuje stejný `/openai/v1/` tvar požadavku, požadavky však musí používat **název nasazení**, namísto ID modelu v katalogu. Tento společný tvar API nepotvrzuje chování při vzorkování ani podporu tohoto konkrétního modelu do **11. června 2027**.

Aby bylo možné odblokovat cvičení s hostovaným modelem, správce potřebuje schválený model Mistral/a verzi, šablonu runtime, kvótu akcelerátorů pro spravované výpočetní prostředky, rozpočet na odvozování a podklady k životnímu cyklu pro tuto cestu hostování. Spravované výpočetní prostředky se účtují podle přidělených akcelerátorů a odpovědnost za filtrování obsahu je u nich odlišná od současné nabídky hostování; nezřizujte je jen proto, aby fungoval starý název modelu. `mistral-large-4-latest` je také ve fázi preview podle ověřeného harmonogramu, takže nejde o zdokumentovanou šestiměsíční alternativu. Místní NeMo/cvičení s tokenizérem Large jsou samostatná: ukončení hostované nabídky neznamená ukončení podpory stažených souborů tokenizéru.

Katalog služby Foundry Local obsahuje `mistral-nemo-12b-instruct`. Dne 11. prosince 2026 jsme
stáhli její variantu pro CPU, `mistral-nemo-12b-instruct-generic-cpu:1` (o velikosti přibližně
7 GB), a otestovali ji s Foundry Local CLI 0.14.0 a balíčkem runtime 2.4.1. Odpověděla na krátký prompt a přeložila frázi do španělštiny. Požadavek, který
modelu nabídl nástroj funkce, skončil chybou serveru, takže v této verzi nespoléhejte
na místní volání nástrojů s touto variantou. Tyto krátké kontroly
neověřují srovnání Large
a Small/ani celé cvičení s vyhledáváním informací. V
[matici kompatibility místních modelů](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
jsou tato omezení funkcí a životního cyklu uvedena samostatně.

> **Poznámka:** Služba GitHub Models byla na konci července 2026 ukončena, proto tato lekce používá Microsoft Foundry Models. Další podrobnosti o prototypování s modely AI pomocí [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) najdete zde. 


## Mistral Large 3
Mistral Large 3 je v současnosti vlajkovým modelem společnosti Mistral a je určen pro podnikové použití. Ve službě Microsoft Foundry je k dispozici pod ID modelu `Mistral-Large-3`.

> **Poznámka:** Starší verze této lekce používaly Mistral Large 2 (`Mistral-large-2407`). Tento model i jeho nástupce `Mistral-large-2411` byly ze služby Microsoft Foundry vyřazeny, takže ukázky nyní používají Mistral Large 3.

Ve srovnání se staršími verzemi Mistral Large nabízí tento model
-  větší kontextové okno – až 256 tisíc tokenů
-  otevřené váhy pod licencí Apache 2.0 s využitím řídké architektury Mixture-of-Experts (MoE) architektury
-  silné vícejazyčné schopnosti – podporované jazyky zahrnují angličtinu, francouzštinu, němčinu, španělštinu, italštinu, portugalštinu, nizozemštinu, ruštinu, čínštinu, japonštinu, korejštinu, arabštinu a hindštinu.

Díky těmto funkcím se Mistral Large skvěle hodí pro 
- *generování rozšířené o vyhledávání (RAG)* – díky většímu kontextovému oknu
- *volání funkcí* – tento model podporuje nativní volání funkcí, což umožňuje integraci s externími nástroji a rozhraními API. Tato volání lze provádět souběžně i postupně, jedno po druhém. 
- *generování kódu* – tento model vyniká při generování kódu v jazycích Python, Java, TypeScript a C++. 

### Příklad RAG s modelem Mistral Large 3 

V tomto příkladu pomocí modelu Mistral Large 3 použijeme nad textovým dokumentem vzor RAG. Otázka je napsána korejsky a ptá se na činnosti autora před nástupem na vysokou školu. 

Používá `text-embedding-3-small` (verzi Azure `1`) k vytváření vektorových reprezentací dokumentu i otázky. Vektorová reprezentace **embedding** je seznam čísel, který vyjadřuje význam textu; FAISS v těchto seznamech vyhledává podobné pasáže. Tím se nahrazuje hostovaná nabídka Cohere `embed-v-4-0` , jejíž podpora končí **1. června 2027**, aniž by se měnilo cvičení s generováním pomocí Mistral.

Nasaďte model pro vektorové reprezentace ve stejném prostředku Foundry a nastavte `AZURE_INFERENCE_EMBEDDINGS_MODEL` na název jeho nasazení. Znovu spusťte celou buňku pro vyhledávání, abyste znovu vytvořili **všechny** vektory dokumentů a dotazů a znovu sestavili index. I když dva modely vytvoří stejný počet hodnot, jejich vektory nejsou vzájemně zaměnitelné. Tato změna modelu pro vektorové reprezentace neřeší blokaci životního cyklu generování pomocí Mistral.

Ukázky volají Microsoft Foundry Models pomocí `openai` balíčku Python (`pip install openai`) prostřednictvím koncového bodu kompatibilního s OpenAI v prostředku Foundry `/openai/v1/` . 

Prompt odeslaný modelu Mistral obsahuje otázky i části textu získané vyhledáváním, které jsou otázce podobné. Model pak vytvoří odpověď v přirozeném jazyce. 

```python 
pip install faiss-cpu
```

```python 
import requests
import numpy as np
import faiss
import os

from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# The openai SDK uses the Foundry resource's OpenAI-compatible /openai/v1/ route.
# This works whether your endpoint is the resource URL, ends in /models, or is a project endpoint.
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
from urllib.parse import urlsplit

parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = requests.get('https://raw.githubusercontent.com/run-llama/llama_index/main/docs/examples/data/paul_graham/paul_graham_essay.txt')
text = response.text

chunk_size = 2048
chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
len(chunks)

# Deploy text-embedding-3-small version 1; use it for both documents and queries.
embed_model_name = os.environ.get("AZURE_INFERENCE_EMBEDDINGS_MODEL", "text-embedding-3-small")

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings, dtype=np.float32)


d = text_embeddings.shape[1]
# Rebuild from these new document vectors; do not reuse an index from another model.
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding, dtype=np.float32)


D, I = index.search(question_embeddings.reshape(1, -1), k=2) # distance, index
retrieved_chunks = [chunks[i] for i in I.tolist()[0]]

prompt = f"""
Context information is below.
---------------------
{retrieved_chunks}
---------------------
Given the context information and not prior knowledge, answer the query.
Query: {question}
Answer:
"""


chat_response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(chat_response.choices[0].message.content)
```

## Mistral Small 
Mistral Small je dalším modelem z rodiny Mistral v prémiové kategorii/pro podniky. Jak název napovídá, jde o malý jazykový model (SLM). Mezi výhody používání modelu Mistral Small patří: 
- úspora nákladů ve srovnání s velkými jazykovými modely Mistral, jako jsou Mistral Large a NeMo – cena je nižší o 80 %
- nízká latence – odpovědi jsou rychlejší než u velkých jazykových modelů Mistral
- flexibilita – lze jej nasadit v různých prostředích s menšími nároky na dostupné prostředky. 


Mistral Small se skvěle hodí pro: 
- textové úlohy, například shrnování, analýzu sentimentu a překlad 
- aplikace s častými požadavky, a to díky nízkým nákladům 
- úlohy s kódem vyžadující nízkou latenci, například kontrolu a návrhy kódu 

> **Blokace životního cyklu:** `mistral-small-2503` byl označen jako zastaralý dne **9. října 2026** a jeho podpora končí **15. února 2027**. Pro toto cvičení nezahajujte nové nasazení. Podívejte se na [harmonogram ukončování podpory modelů Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); náhrada musí zachovat účel tohoto srovnání modelů Mistral a mít ověřenou smlouvu API.

## Srovnání modelů Mistral Small a Mistral Large 

Chcete-li ukázat rozdíly v latenci mezi modely Mistral Small a Large, spusťte níže uvedené buňky. 

Měli byste zaznamenat rozdíl v době odezvy 3–5 sekund. Všimněte si také délky a stylu odpovědí při použití stejného promptu.  

```python 

import os 
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "mistral-small-2503"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

```python 

import os
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

## Mistral NeMo

Mistral NeMo je otevřený model vydaný pod licencí Apache 2.0. 

Je považován za vylepšení dřívějšího open source velkého jazykového modelu společnosti Mistral, Mistral 7B. 

Mezi další vlastnosti modelu NeMo patří: 

- *efektivnější tokenizace:* Tento model používá tokenizér Tekken namísto běžněji používaného tiktoken. Díky tomu dosahuje lepších výsledků ve více jazycích i při práci s kódem. 

- *doladění:* Základní model je k dispozici k doladění. To poskytuje větší flexibilitu pro případy použití, které doladění vyžadují. 

- *volání funkcí:* Společnost Mistral model NeMo trénovala pro volání funkcí, což znamená, že model může požádat váš kód o spuštění nástroje. Volání nástrojů musí podporovat také vaše runtime prostředí. Při této kontrole Foundry Local odmítl požadavek na nástroj funkce pro variantu NeMo určenou pro CPU, proto si nejprve otestujte vlastní konfiguraci.


### Srovnání tokenizérů 

V této ukázce se podíváme, jak Mistral NeMo zpracovává tokenizaci ve srovnání s modelem Mistral Large. 

Obě ukázky používají stejný prompt. Mistral NeMo představil tokenizér Tekken, který potřebuje méně tokenů než starší tokenizér SentencePiece používaný v dřívějších verzích Mistral Large. Mistral Large 3 nyní také používá Tekken, takže byste měli v obou ukázkách získat stejný počet tokenů. 

> **Poznámka:** Mistral NeMo již není v katalogu modelů Microsoft Foundry nabízen. Níže uvedené ukázky tokenizéru se spouštějí místně pomocí `mistral-common` balíčku, který stahuje soubor tokenizéru každého modelu ze služby Hugging Face, takže nevyžadují nasazení modelu ani klíč API.

```bash
pip install "mistral-common[hf-hub]"
```

```python 
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Nemo-Instruct-2407"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

```python
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Large-3-675B-Instruct-2512"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

## Vaše cesta za poznáním zde nekončí, pokračujte dál

Po dokončení této lekce se podívejte na naši [kolekci výukových materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále rozvíjejte své znalosti generativní AI!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->