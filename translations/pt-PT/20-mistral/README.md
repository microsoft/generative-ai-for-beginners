# Construir com os Modelos Mistral 

## Introdução 

Esta lição irá cobrir: 
- Explorar os diferentes Modelos Mistral 
- Compreender os casos de uso e cenários para cada modelo 
- Explorar exemplos de código que mostram as características únicas de cada modelo. 

## Os Modelos Mistral 

Nesta lição, vamos explorar 3 modelos diferentes da Mistral: 
**Mistral Large**, **Mistral Small** e **Mistral Nemo**. 

O Mistral Large e o Mistral Small estão disponíveis em [Modelos do Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) e são cobrados de acordo com a utilização na sua subscrição do Azure. O Mistral NeMo já não é disponibilizado no Foundry, pelo que esta lição utiliza apenas o seu tokenizador, que é executado localmente sem uma chamada à API.

> **Nota:** GitHub Models foi descontinuado no final de julho de 2026, por isso esta lição utiliza Microsoft Foundry Models. Saiba mais sobre como utilizar [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) para criar protótipos com modelos de IA. 


## Mistral Large 3
O Mistral Large 3 é atualmente o modelo de topo da Mistral e foi concebido para utilização empresarial. No Microsoft Foundry, está disponível com o ID de modelo `Mistral-Large-3`.

> **Nota:** As versões anteriores desta lição utilizavam o Mistral Large 2 (`Mistral-large-2407`). Esse modelo e o seu sucessor `Mistral-large-2411` foram retirados do Microsoft Foundry, pelo que os exemplos utilizam agora o Mistral Large 3.

Em comparação com versões anteriores do Mistral Large, o modelo oferece
-  Janela de contexto maior - até 256k tokens
-  Pesos abertos ao abrigo da Licença Apache 2.0, utilizando uma arquitetura esparsa de Mixture-of-Experts (MoE)
-  Desempenho multilingue sólido - idiomas incluídos: inglês, francês, alemão, espanhol, italiano, português, neerlandês, russo, chinês, japonês, coreano, árabe e hindi.

Com estas características, o Mistral Large destaca-se em 
- *Geração Aumentada por Recuperação (RAG)* - devido à maior janela de contexto
- *Chamada de Função* - este modelo tem chamada de função nativa que permite integração com ferramentas externas e APIs. Estas chamadas podem ser feitas em paralelo ou sequencialmente uma após outra. 
- *Geração de Código* - este modelo é excelente na geração em Python, Java, TypeScript e C++. 

### Exemplo de RAG utilizando Mistral Large 3 

Neste exemplo, estamos a utilizar o Mistral Large 3 para executar um padrão RAG sobre um documento de texto. A pergunta está escrita em coreano e pergunta sobre as atividades do autor antes de entrar na universidade. 

Utiliza o modelo Cohere Embed v4 (`embed-v-4-0`) para criar embeddings do documento de texto, bem como da pergunta. Neste exemplo, utiliza o pacote Python faiss como armazenamento vetorial. 

Os exemplos chamam Microsoft Foundry Models com o `openai` pacote Python (`pip install openai`) através do recurso Foundry compatível com `/openai/v1/` ponto de acesso. 

O prompt enviado ao modelo Mistral inclui tanto as perguntas como os fragmentos recuperados que são semelhantes à pergunta. O modelo fornece então uma resposta em linguagem natural. 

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

embed_model_name = "embed-v-4-0" # Cohere Embed v4

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings)


d = text_embeddings.shape[1]
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding)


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
O Mistral Small é outro modelo da família Mistral na categoria premier/empresarial. Como o nome indica, este modelo é um Modelo de Linguagem Pequeno (SLM). As vantagens de usar o Mistral Small são que ele é: 
- De redução de custos comparado com LLMs Mistral como Mistral Large e NeMo - redução de preço de 80%
- Baixa latência - resposta mais rápida comparado com os LLMs da Mistral
- Flexível - pode ser implementado em diferentes ambientes com menos restrições nos recursos necessários. 


O Mistral Small é excelente para: 
- Tarefas baseadas em texto como sumarização, análise de sentimento e tradução. 
- Aplicações onde pedidos frequentes são feitos devido à sua eficácia em custo 
- Tarefas de código de baixa latência como revisão e sugestões de código 

> **Nota:** O modelo original `Mistral-small` foi descontinuado no Microsoft Foundry. Os exemplos utilizam `mistral-small-2503` (Mistral Small 3.1). Os modelos são descontinuados ao longo do tempo, por isso consulte o [calendário de descontinuação de modelos do Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) e utilize o Mistral Small mais recente disponível no seu catálogo do Foundry, caso este já tenha sido descontinuado.

## Comparando Mistral Small e Mistral Large 

Para mostrar as diferenças de latência entre o Mistral Small e o Large, execute as células abaixo. 

Deve ver uma diferença nos tempos de resposta entre 3-5 segundos. Note também os comprimentos e estilo das respostas com o mesmo prompt.  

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

O Mistral NeMo é um modelo aberto disponibilizado ao abrigo da Licença Apache 2.0. 

É visto como uma atualização do anterior LLM open source da Mistral, o Mistral 7B. 

Algumas outras características do modelo NeMo são: 

- *Tokenização mais eficiente:* Este modelo usa o tokenizer Tekken em vez do mais comum tiktoken. Isto permite melhor desempenho em mais línguas e código. 

- *Ajuste Fino:* O modelo base está disponível para ajuste fino. Isto permite maior flexibilidade para casos de uso onde o ajuste fino pode ser necessário. 

- *Chamada Nativa de Função* - Como o Mistral Large, este modelo foi treinado para chamada de função. Isto torna-o único como um dos primeiros modelos open source a fazê-lo. 


### Comparando Tokenizadores 

Neste exemplo, vamos ver como o Mistral NeMo trata a tokenização comparado com o Mistral Large. 

Ambos os exemplos utilizam o mesmo prompt. O Mistral NeMo introduziu o tokenizador Tekken, que necessita de menos tokens do que o tokenizador SentencePiece mais antigo utilizado pelas versões anteriores do Mistral Large. O Mistral Large 3 também utiliza agora o Tekken, pelo que deverá ver ambos os exemplos devolverem o mesmo número de tokens. 

> **Nota:** O Mistral NeMo já não está disponível no catálogo de modelos do Microsoft Foundry. Os exemplos do tokenizador abaixo são executados localmente com o pacote `mistral-common`, que transfere o ficheiro do tokenizador de cada modelo a partir do Hugging Face, pelo que não precisam de uma implementação de modelo nem de uma chave de API.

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

## A aprendizagem não termina aqui, continue a jornada

Depois de completar esta lição, veja a nossa [coleção de Aprendizagem de IA Generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuar a aprimorar os seus conhecimentos sobre IA Generativa!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->