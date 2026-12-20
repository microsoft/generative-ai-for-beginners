# Tvorba s modelmi Mistral 

## Úvod 

Táto lekcia sa bude venovať: 
- Skúmaniu rôznych modelov Mistral 
- Pochopeniu prípadov použitia a scenárov pre jednotlivé modely 
- Skúmaniu ukážok kódu, ktoré zobrazujú jedinečné funkcie každého modelu. 

## Modely Mistral 

V tejto lekcii preskúmame 3 rôzne modely Mistral: 
**Mistral Large**, **Mistral Small** a **Mistral Nemo**. 

Nižšie uvedené cvičenia s hostovanými modelmi Mistral vyžadujú aktualizáciu vzhľadom na životný cyklus, aby sa dali používať počas celého šesťmesačného obdobia posudzovania. Podľa stavu overeného dňa **11. decembra 2026**, `Mistral-Large-3` je vo verzii Preview bez zverejneného dátumu ukončenia a `mistral-small-2503` je už zastaraný a jeho poskytovanie sa skončí **15. februára 2027**. Pred nasadením si pozrite [prehľad životného cyklu poskytovateľa](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) .

Výber generačných modelov zostáva nezmenený, kým sa neoverí kompatibilná náhrada modelu Mistral. Navrhovaná náhrada modelu Small, `mistralai-mistral-small-4-119b-2603`, používa spravované výpočtové prostriedky. V [príručke k spravovaným výpočtovým prostriedkom](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) je zdokumentovaná rovnaká štruktúra požiadavky `/openai/v1/` , požiadavky však musia používať **názov nasadenia**, a nie ID modelu z katalógu. Táto spoločná štruktúra API sama osebe nepotvrdzuje správanie tohto konkrétneho modelu pri vzorkovaní ani jeho podporu do **11. júna 2027**.

Na odstránenie prekážky v hostovanom cvičení potrebuje správca schválený model Mistral/verziu a šablónu runtime, kvótu akcelerátorov pre spravované výpočtové prostriedky, rozpočet na inferenciu a doklady o životnom cykle pre tento spôsob hostovania. Pri spravovaných výpočtových prostriedkoch sa účtujú pridelené akcelerátory a zodpovednosti za filtrovanie obsahu sa líšia od súčasnej hostovanej ponuky; nezriaďujte ich len preto, aby fungoval starý názov modelu. `mistral-large-4-latest` je podľa overeného harmonogramu tiež vo verzii Preview, preto nie je zdokumentovanou alternatívou na šesť mesiacov. Lokálne cvičenia s tokenizérmi NeMo/Large sú samostatné: ukončenie hostovanej ponuky neznamená ukončenie platnosti stiahnutých súborov tokenizéra.

Katalóg Foundry Local obsahuje `mistral-nemo-12b-instruct`. Dňa 11. decembra 2026
sme stiahli jeho CPU variant, `mistral-nemo-12b-instruct-generic-cpu:1` (približne
7 GB), a otestovali ho pomocou Foundry Local CLI 0.14.0 a balíka runtime 2.4.1. Model
odpovedal na krátky prompt a preložil frázu do španielčiny. Požiadavka, ktorá
modelu ponúkla nástroj v podobe funkcie, zlyhala s chybou servera, preto sa v danom vydaní
pri tomto variante nespoliehajte na lokálne volanie nástrojov. Tieto krátke kontroly
neoverujú porovnanie Large/Small ani celé cvičenie s vyhľadávaním. Matica
[lokálnej kompatibility](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
uvádza tieto obmedzenia schopností a životného cyklu oddelene.

> **Poznámka:** GitHub Models bol ukončený koncom júla 2026, preto táto lekcia používa Microsoft Foundry Models. Viac informácií o používaní [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) na tvorbu prototypov s modelmi AI. 


## Mistral Large 3
Mistral Large 3 je v súčasnosti vlajkovým modelom spoločnosti Mistral a je určený na podnikové použitie. V Microsoft Foundry je dostupný pod ID modelu `Mistral-Large-3`.

> **Poznámka:** Staršie verzie tejto lekcie používali Mistral Large 2 (`Mistral-large-2407`). Tento model aj jeho nástupca `Mistral-large-2411` boli v Microsoft Foundry ukončené, preto teraz ukážky používajú Mistral Large 3.

V porovnaní so staršími verziami Mistral Large model ponúka
-  Väčšie kontextové okno – až 256 tisíc tokenov
-  Otvorené váhy pod licenciou Apache 2.0 a riedku architektúru Mixture-of-Experts (MoE) .
-  Silný výkon vo viacerých jazykoch – medzi podporované jazyky patria angličtina, francúzština, nemčina, španielčina, taliančina, portugalčina, holandčina, ruština, čínština, japončina, kórejčina, arabčina a hindčina.

Vďaka týmto vlastnostiam Mistral Large vyniká v oblastiach 
- *Generovanie rozšírené o vyhľadávanie (RAG)* – vďaka väčšiemu kontextovému oknu
- *Volanie funkcií* – tento model natívne podporuje volanie funkcií, čo umožňuje integráciu s externými nástrojmi a API. Tieto volania možno vykonávať paralelne aj postupne za sebou. 
- *Generovanie kódu* – tento model vyniká v generovaní kódu v jazykoch Python, Java, TypeScript a C++. 

### Príklad RAG s použitím Mistral Large 3 

V tomto príklade používame Mistral Large 3 na vykonanie postupu RAG nad textovým dokumentom. Otázka je napísaná v kórejčine a pýta sa na činnosti autora pred nástupom na vysokú školu. 

Používa `text-embedding-3-small` (verzia Azure `1`) na vytvorenie embeddingov dokumentu aj otázky. **Embedding** je zoznam čísel vyjadrujúci význam textu; FAISS v týchto zoznamoch vyhľadáva podobné pasáže. Toto nahrádza hostovanú ponuku Cohere `embed-v-4-0` , ktorej poskytovanie sa skončí **1. júna 2027**, , bez zmeny cvičenia na generovanie s modelom Mistral.

Nasaďte model na tvorbu embeddingov v tom istom prostriedku Foundry a nastavte `AZURE_INFERENCE_EMBEDDINGS_MODEL` na názov jeho nasadenia. Znova spustite celú bunku vyhľadávania, aby sa znovu vygenerovali **všetky** vektory dokumentu a dotazu a znovu vytvoril index. Aj keď dva modely vytvárajú rovnaký počet hodnôt, ich vektory nie sú zameniteľné. Táto zmena embeddingov nerieši prekážku v životnom cykle generačného modelu Mistral.

Ukážky volajú Microsoft Foundry Models pomocou `openai` balíka pre Python (`pip install openai`) prostredníctvom koncového bodu prostriedku Foundry kompatibilného s OpenAI `/openai/v1/` . 

Prompt odoslaný modelu Mistral obsahuje otázky aj vyhľadané úryvky podobné otázke. Model potom poskytne odpoveď v prirodzenom jazyku. 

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
Mistral Small je ďalší model z rodiny Mistral v kategórii prémiových/podnikových modelov. Ako naznačuje názov, tento model je malý jazykový model (SLM). Výhody používania Mistral Small sú: 
- Úspora nákladov v porovnaní s LLM modelmi Mistral, ako sú Mistral Large a NeMo – o 80 % nižšia cena
- Nízka latencia – rýchlejšia odpoveď v porovnaní s LLM modelmi Mistral
- Flexibilita – možno ho nasadiť v rôznych prostrediach s menšími obmedzeniami na požadované zdroje. 


Mistral Small je vhodný na: 
- Textové úlohy, ako sú sumarizácia, analýza sentimentu a preklad. 
- Aplikácie s častými požiadavkami vďaka jeho nákladovej efektívnosti 
- Úlohy súvisiace s kódom, ktoré vyžadujú nízku latenciu, ako sú kontrola a návrhy kódu 

> **Prekážka súvisiaca so životným cyklom:** `mistral-small-2503` bol označený ako zastaraný dňa **9. októbra 2026** a jeho poskytovanie sa skončí **15. februára 2027**. Pre toto cvičenie nezačínajte nové nasadenie. Pozrite si [harmonogram ukončovania modelov Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); náhrada musí zachovať cieľ tohto porovnania zameraný na Mistral a mať overený kontrakt API.

## Porovnanie Mistral Small a Mistral Large 

Na zobrazenie rozdielov v latencii medzi Mistral Small a Large spustite nasledujúce bunky. 

Mali by ste vidieť rozdiel v časoch odpovede 3 až 5 sekúnd. Všimnite si aj dĺžku a štýl odpovedí na rovnaký prompt.  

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

Mistral NeMo je otvorený model vydaný pod licenciou Apache 2.0. 

Považuje sa za vylepšenie staršieho open-source LLM od spoločnosti Mistral, modelu Mistral 7B. 

Medzi ďalšie vlastnosti modelu NeMo patria: 

- *Efektívnejšia tokenizácia:* Tento model používa tokenizér Tekken namiesto častejšie používaného tiktoken. To umožňuje lepší výkon pri viacerých jazykoch a kóde. 

- *Doladenie:* Základný model je dostupný na doladenie. To umožňuje väčšiu flexibilitu v prípadoch použitia, kde môže byť doladenie potrebné. 

- *Volanie funkcií:* Mistral natrénoval NeMo na volanie funkcií, čo znamená, že model môže požiadať váš kód o spustenie nástroja. Vaše runtime prostredie musí tiež podporovať volanie nástrojov. Pri tomto overovaní Foundry Local zamietol požiadavku na nástroj v podobe funkcie pre CPU variant NeMo, preto najprv otestujte vlastné nastavenie.


### Porovnanie tokenizérov 

V tejto ukážke sa pozrieme na to, ako Mistral NeMo spracúva tokenizáciu v porovnaní s Mistral Large. 

Obe ukážky používajú rovnaký prompt. Mistral NeMo priniesol tokenizér Tekken, ktorý potrebuje menej tokenov než starší tokenizér SentencePiece používaný v skorších verziách Mistral Large. Mistral Large 3 teraz tiež používa Tekken, takže by obe ukážky mali vrátiť rovnaký počet tokenov. 

> **Poznámka:** Mistral NeMo sa už v katalógu modelov Microsoft Foundry neponúka. Nižšie uvedené ukážky tokenizérov sa spúšťajú lokálne s balíkom `mistral-common` , ktorý stiahne súbor tokenizéra každého modelu z Hugging Face, takže nepotrebujú nasadenie modelu ani kľúč API.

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

## Učenie sa tu nekončí, pokračujte ďalej

Po dokončení tejto lekcie si pozrite našu [vzdelávaciu kolekciu Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a pokračujte v rozvíjaní svojich znalostí o generatívnej AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->