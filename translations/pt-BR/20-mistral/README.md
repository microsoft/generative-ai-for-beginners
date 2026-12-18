# Desenvolvimento com modelos Mistral 

## Introdução 

Esta lição abordará: 
- Exploração dos diferentes modelos Mistral 
- Compreensão dos casos de uso e cenários de cada modelo 
- Exploração de exemplos de código que mostram os recursos exclusivos de cada modelo. 

## Os modelos Mistral 

Nesta lição, exploraremos 3 modelos Mistral diferentes: 
**Mistral Large**, **Mistral Small** e **Mistral Nemo**. 

Os exercícios hospedados do Mistral abaixo precisam de uma atualização do ciclo de vida antes de poderem ser usados durante o período de revisão de seis meses. Conforme verificado em **11 de dezembro de 2026**, `Mistral-Large-3` está em versão prévia, sem data de descontinuação publicada, e `mistral-small-2503` já foi descontinuado e será retirado em **15 de fevereiro de 2027**. Consulte a [revisão do ciclo de vida do provedor](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) antes da implantação.

As opções de modelo de geração permanecem inalteradas até que uma substituição Mistral compatível seja verificada. A substituição Small sugerida, `mistralai-mistral-small-4-119b-2603`, usa computação gerenciada. O [guia de computação gerenciada](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) documenta o mesmo `/openai/v1/` formato de solicitação, mas as solicitações devem usar um **nome de implantação**, em vez do ID do modelo no catálogo. Esse formato de API compartilhado não comprova o comportamento de amostragem nem o suporte deste modelo específico até **11 de junho de 2027**.

Para viabilizar o exercício hospedado, um mantenedor precisa de uma versão de modelo Mistral aprovada/e de um modelo de runtime, cota de aceleradores para computação gerenciada, um orçamento de inferência e evidências do ciclo de vida para esse caminho de hospedagem. A computação gerenciada cobra pelos aceleradores alocados e tem responsabilidades de filtragem de conteúdo diferentes das da oferta hospedada atual; não a provisione apenas para fazer funcionar o nome de modelo antigo. `mistral-large-4-latest` também está em versão prévia no cronograma verificado, portanto não é uma alternativa documentada para seis meses. Os exercícios de tokenizador NeMo/Large são separados: a retirada de uma oferta hospedada não implica a retirada dos arquivos de tokenizador baixados.

O catálogo do Foundry Local inclui `mistral-nemo-12b-instruct`. Em 11 de dezembro de 2026,
baixamos sua variante de CPU, `mistral-nemo-12b-instruct-generic-cpu:1` (com cerca de
7 GB), e a testamos com o Foundry Local CLI 0.14.0 e o pacote de runtime 2.4.1. Ele
respondeu a uma solicitação curta e traduziu uma frase para o espanhol. Uma solicitação que
oferecia ao modelo uma ferramenta de função falhou com um erro do servidor; portanto, não confie
na chamada de ferramentas local com esta variante nessa versão. Essas verificações breves não
validam a comparação entre Large/e Small nem o exercício completo de recuperação. A
[matriz de compatibilidade local](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
mantém separados esses limites de capacidade e ciclo de vida.

> **Observação:** O GitHub Models foi retirado no fim de julho de 2026, então esta lição usa o Microsoft Foundry Models. Veja mais detalhes sobre como usar [o Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) para prototipar com modelos de IA. 


## Mistral Large 3
Atualmente, o Mistral Large 3 é o modelo principal da Mistral e foi projetado para uso empresarial. No Microsoft Foundry, ele está disponível com o ID de modelo `Mistral-Large-3`.

> **Observação:** As versões anteriores desta lição usavam o Mistral Large 2 (`Mistral-large-2407`). Esse modelo e seu sucessor `Mistral-large-2411` foram retirados do Microsoft Foundry, então os exemplos agora usam o Mistral Large 3.

Em comparação com as versões anteriores do Mistral Large, o modelo oferece
-  Janela de contexto maior — até 256 mil tokens
-  Pesos abertos sob a licença Apache 2.0, usando uma arquitetura esparsa de mistura de especialistas (MoE) arquitetura
-  Forte desempenho multilíngue — os idiomas incluem: inglês, francês, alemão, espanhol, italiano, português, holandês, russo, chinês, japonês, coreano, árabe e hindi.

Com esses recursos, o Mistral Large se destaca em 
- *Geração aumentada por recuperação (RAG)* — graças à janela de contexto maior
- *Chamada de funções* — este modelo tem chamada de funções nativa, que permite a integração com ferramentas e APIs externas. Essas chamadas podem ser feitas em paralelo ou uma após a outra, em sequência. 
- *Geração de código* — este modelo se destaca na geração de código Python, Java, TypeScript e C++. 

### Exemplo de RAG com Mistral Large 3 

Neste exemplo, usamos o Mistral Large 3 para executar um padrão RAG em um documento de texto. A pergunta está escrita em coreano e questiona sobre as atividades do autor antes da faculdade. 

Ele usa a `text-embedding-3-small` (versão do Azure `1`) para criar embeddings tanto do documento quanto da pergunta. Um **embedding** é uma lista de números que representa o significado do texto; o FAISS pesquisa nessas listas passagens semelhantes. Isso substitui a `embed-v-4-0` oferta hospedada do Cohere, que será retirada em **1º de junho de 2027**, sem alterar o exercício de geração do Mistral.

Implante o modelo de embedding no mesmo recurso do Foundry e defina `AZURE_INFERENCE_EMBEDDINGS_MODEL` como seu nome de implantação. Execute novamente toda a célula de recuperação para regenerar **todos os** vetores do documento e da consulta e recriar o índice. Mesmo quando dois modelos produzem a mesma quantidade de valores, seus vetores não são intercambiáveis. Essa alteração de embedding não resolve o bloqueio do ciclo de vida da geração do Mistral.

Os exemplos chamam o Microsoft Foundry Models usando o `openai` pacote Python (`pip install openai`) por meio do endpoint compatível com OpenAI do recurso do Foundry `/openai/v1/` . 

O prompt enviado ao modelo Mistral inclui tanto as perguntas quanto os trechos recuperados que são semelhantes à pergunta. Em seguida, o modelo fornece uma resposta em linguagem natural. 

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
O Mistral Small é outro modelo da família Mistral, da categoria premium/empresarial. Como o nome sugere, este é um modelo de linguagem pequeno (SLM). As vantagens de usar o Mistral Small são: 
- Economia de custos em comparação com LLMs Mistral como Mistral Large e NeMo — redução de preço de 80%
- Baixa latência — respostas mais rápidas em comparação com os LLMs da Mistral
- Flexível — pode ser implantado em diferentes ambientes com menos restrições quanto aos recursos necessários. 


O Mistral Small é ideal para: 
- Tarefas baseadas em texto, como sumarização, análise de sentimento e tradução. 
- Aplicações com solicitações frequentes, graças à sua eficiência de custos 
- Tarefas de código com baixa latência, como revisão e sugestões de código 

> **Bloqueio do ciclo de vida:** `mistral-small-2503` foi descontinuado em **9 de outubro de 2026** e será retirado em **15 de fevereiro de 2027**. Não inicie uma nova implantação para este exercício. Consulte o [cronograma de retirada de modelos do Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); uma substituição precisa preservar o objetivo Mistral desta comparação e ter um contrato de API verificado.

## Comparação entre Mistral Small e Mistral Large 

Para mostrar as diferenças de latência entre Mistral Small e Large, execute as células abaixo. 

Você deverá notar uma diferença nos tempos de resposta de 3 a 5 segundos. Observe também o tamanho e o estilo das respostas para o mesmo prompt.  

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

O Mistral NeMo é um modelo aberto lançado sob a licença Apache 2.0. 

Ele é considerado uma atualização do LLM de código aberto anterior da Mistral, o Mistral 7B. 

Outros recursos do modelo NeMo incluem: 

- *Tokenização mais eficiente:* Este modelo usa o tokenizador Tekken em vez do tiktoken, mais usado. Isso proporciona melhor desempenho com mais idiomas e código. 

- *Ajuste fino:* O modelo base está disponível para ajuste fino. Isso proporciona mais flexibilidade para casos de uso que possam exigir ajuste fino. 

- *Chamada de funções:* A Mistral treinou o NeMo para chamada de funções, o que significa que o modelo pode solicitar que seu código execute uma ferramenta. Seu runtime também precisa oferecer suporte a chamadas de ferramentas. Nesta revisão, o Foundry Local rejeitou uma solicitação de ferramenta de função para a variante de CPU do NeMo; portanto, teste sua própria configuração primeiro.


### Comparação de tokenizadores 

Neste exemplo, veremos como o Mistral NeMo lida com a tokenização em comparação com o Mistral Large. 

Os dois exemplos usam o mesmo prompt. O Mistral NeMo introduziu o tokenizador Tekken, que precisa de menos tokens do que o antigo tokenizador SentencePiece usado pelas versões anteriores do Mistral Large. O Mistral Large 3 também usa o Tekken agora, então os dois exemplos devem retornar a mesma quantidade de tokens. 

> **Observação:** O Mistral NeMo não está mais disponível no catálogo de modelos do Microsoft Foundry. Os exemplos de tokenizador abaixo são executados localmente com o `mistral-common` pacote, que baixa o arquivo do tokenizador de cada modelo do Hugging Face, portanto não precisam de uma implantação de modelo nem de uma chave de API.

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

## O aprendizado não termina aqui; continue sua jornada

Depois de concluir esta lição, confira nossa [coleção de aprendizado de IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuar aprimorando seus conhecimentos sobre IA generativa!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->