# Construindo com Modelos Mistral

## Introdução

Esta lição abordará:
- Explorando os diferentes Modelos Mistral
- Entendendo os casos de uso e cenários para cada modelo
- Explorando exemplos de código que mostram as características únicas de cada modelo.

## Os Modelos Mistral

Nesta lição, exploraremos 3 modelos diferentes da Mistral:
**Mistral Large**, **Mistral Small** e **Mistral Nemo**.

Mistral Large e Mistral Small estão disponíveis em [Modelos do Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) e são cobrados conforme o uso na sua assinatura do Azure. Mistral NeMo não é mais oferecido no Foundry, então esta lição usa apenas seu tokenizador, que é executado localmente sem uma chamada de API.

> **Observação:** O GitHub Models foi descontinuado no final de julho de 2026, então esta lição usa o Microsoft Foundry Models. Saiba mais sobre como usar [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) para criar protótipos com modelos de IA. 


## Mistral Large 3
O Mistral Large 3 é atualmente o principal modelo da Mistral e foi projetado para uso empresarial. No Microsoft Foundry, ele está disponível com o ID do modelo `Mistral-Large-3`.

> **Observação:** As versões anteriores desta lição usavam o Mistral Large 2 (`Mistral-large-2407`). Esse modelo e seu sucessor `Mistral-large-2411` foram descontinuados no Microsoft Foundry, então os exemplos agora usam o Mistral Large 3.

Em comparação com versões anteriores do Mistral Large, o modelo oferece
-  Janela de contexto maior - até 256 mil tokens
-  Pesos abertos sob a Licença Apache 2.0, usando uma arquitetura esparsa de Mistura de Especialistas (MoE)
-  Alto desempenho multilíngue - os idiomas incluem: inglês, francês, alemão, espanhol, italiano, português, neerlandês, russo, chinês, japonês, coreano, árabe e hindi.

Com essas características, o Mistral Large se destaca em
- *Generação Aumentada por Recuperação (RAG)* - devido à janela de contexto maior
- *Chamada de Função* - este modelo possui chamada nativa de função, permitindo integração com ferramentas e APIs externas. Essas chamadas podem ser feitas em paralelo ou uma após a outra em ordem sequencial.
- *Geração de Código* - este modelo se destaca na geração de Python, Java, TypeScript e C++.

### Exemplo de RAG usando Mistral Large 3 

Neste exemplo, estamos usando Mistral Large 3 para executar um padrão RAG em um documento de texto. A pergunta está escrita em coreano e pergunta sobre as atividades do autor antes da faculdade. 

Ele usa o modelo Cohere Embed v4 (`embed-v-4-0`) para criar embeddings do documento de texto, bem como da pergunta. Para esta amostra, usa o pacote Python faiss como armazenamento vetorial. 

Os exemplos chamam os Microsoft Foundry Models com o pacote Python `openai` (`pip install openai`) por meio do endpoint `/openai/v1/` compatível com OpenAI do recurso Foundry. 

O prompt enviado ao modelo Mistral inclui tanto as perguntas quanto os trechos recuperados que são semelhantes à pergunta. O modelo então fornece uma resposta em linguagem natural.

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
Mistral Small é outro modelo da família Mistral dentro da categoria premier/enterprise. Como o nome sugere, este modelo é um Modelo de Linguagem Pequeno (SLM). As vantagens de usar Mistral Small são que ele é:
- Econômico em comparação com LLMs Mistral como Mistral Large e NeMo - redução de preço de 80%
- Baixa latência - resposta mais rápida comparada aos LLMs da Mistral
- Flexível - pode ser implantado em diferentes ambientes com menos restrições quanto aos recursos necessários.


Mistral Small é ótimo para:
- Tarefas baseadas em texto, como sumarização, análise de sentimento e tradução.
- Aplicações onde são feitas solicitações frequentes devido à sua relação custo-benefício
- Tarefas de código com baixa latência, como revisão e sugestões de código

> **Observação:** O modelo `Mistral-small` original foi descontinuado no Microsoft Foundry. Os exemplos usam `mistral-small-2503` (Mistral Small 3.1). Os modelos são descontinuados ao longo do tempo, então consulte o [cronograma de descontinuação dos modelos do Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) e use o Mistral Small mais recente disponível no seu catálogo do Foundry caso este tenha sido descontinuado.

## Comparando Mistral Small e Mistral Large

Para mostrar as diferenças de latência entre Mistral Small e Large, execute as células abaixo.

Você deverá ver uma diferença nos tempos de resposta entre 3-5 segundos. Observe também os comprimentos e estilos de resposta para o mesmo prompt.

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

Mistral NeMo é um modelo aberto lançado sob a Licença Apache 2.0. 

É visto como uma atualização do LLM open source anterior da Mistral, Mistral 7B.

Algumas outras características do modelo NeMo são:

- *Tokenização mais eficiente:* Este modelo usa o tokenizador Tekken em vez do mais comumente usado tiktoken. Isso permite melhor desempenho em mais idiomas e códigos.

- *Ajuste fino (Finetuning):* O modelo base está disponível para ajuste fino. Isso permite mais flexibilidade para casos de uso onde ajuste fino pode ser necessário.

- *Chamada Nativa de Função* - Assim como o Mistral Large, este modelo foi treinado para chamadas de função. Isso o torna único como um dos primeiros modelos open source a fazê-lo.


### Comparando Tokenizadores

Neste exemplo, veremos como o Mistral NeMo lida com a tokenização em comparação com o Mistral Large.

Ambas as amostras usam o mesmo prompt. O Mistral NeMo introduziu o tokenizador Tekken, que precisa de menos tokens do que o tokenizador SentencePiece mais antigo, usado nas versões anteriores do Mistral Large. O Mistral Large 3 agora também usa o Tekken, então você deve ver as duas amostras retornarem o mesmo número de tokens. 

> **Observação:** O Mistral NeMo não é mais oferecido no catálogo de modelos do Microsoft Foundry. Os exemplos de tokenizador abaixo são executados localmente com o pacote `mistral-common`, que baixa o arquivo de tokenizador de cada modelo do Hugging Face, então não precisam de uma implantação de modelo nem de uma chave de API.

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

## O aprendizado não para aqui, continue a jornada

Após completar esta lição, confira nossa [coleção de Aprendizado de IA Generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuar aprimorando seu conhecimento em IA Generativa!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->