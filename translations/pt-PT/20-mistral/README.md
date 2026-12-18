# Desenvolver com modelos Mistral 

## Introdução 

Esta lição irá abordar: 
- Explorar os diferentes modelos Mistral 
- Compreender os casos de utilização e os cenários de cada modelo 
- Explorar exemplos de código que mostram as funcionalidades únicas de cada modelo. 

## Os modelos Mistral 

Nesta lição, vamos explorar 3 modelos Mistral diferentes: 
**Mistral Large**, **Mistral Small** e **Mistral Nemo**. 

Os exercícios alojados da Mistral abaixo precisam de uma atualização do ciclo de vida antes de poderem ser utilizados durante o período de revisão de seis meses. De acordo com a verificação efetuada em **11 de dezembro de 2026**, `Mistral-Large-3` está em pré-visualização, sem data de descontinuação publicada, e `mistral-small-2503` já está obsoleto e será descontinuado em **15 de fevereiro de 2027**. Consulte a [análise do ciclo de vida do fornecedor](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) antes de implementar.

As opções de modelos de geração mantêm-se inalteradas até ser verificada uma alternativa Mistral compatível. A alternativa Small sugerida, `mistralai-mistral-small-4-119b-2603`, utiliza computação gerida. O [guia de computação gerida](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) documenta o mesmo `/openai/v1/` formato de pedido, mas os pedidos têm de utilizar um **nome de implementação**, e não o ID do modelo do catálogo. Este formato de API partilhado não comprova o comportamento de amostragem nem a disponibilidade deste modelo específico até **11 de junho de 2027**.

Para desbloquear o exercício alojado, um responsável pela manutenção precisa de um modelo Mistral aprovado,/de uma versão e de um modelo de runtime, de quota de aceleradores para computação gerida, de um orçamento de inferência e de provas do ciclo de vida para esse caminho de alojamento. A computação gerida é faturada com base nos aceleradores atribuídos e tem responsabilidades de filtragem de conteúdos diferentes das da oferta alojada atual; não a aprovisione apenas para fazer funcionar o nome do modelo antigo. `mistral-large-4-latest` também está em pré-visualização no calendário verificado, pelo que não é uma alternativa documentada para seis meses. Os exercícios com o tokenizador NeMo local/Large são independentes: a descontinuação de uma oferta alojada não implica a descontinuação dos ficheiros de tokenizador transferidos.

O catálogo do Foundry Local inclui `mistral-nemo-12b-instruct`. Em 11 de dezembro de 2026,
transferimos a variante para CPU, `mistral-nemo-12b-instruct-generic-cpu:1` (com cerca de
7 GB), e testámo-la com o Foundry Local CLI 0.14.0 e o pacote de runtime 2.4.1. Respondeu a um pedido curto e traduziu uma frase para espanhol. Um pedido que
disponibilizava ao modelo uma ferramenta de função falhou com um erro do servidor, por isso não confie na chamada de ferramentas local com esta variante nessa versão. Estas verificações breves não
validam a comparação entre Large e
Small nem o exercício completo de recuperação. A
matriz de compatibilidade local/mantém separadas estas limitações de capacidades e do ciclo de vida.
[Nota](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
O GitHub Models foi descontinuado no final de julho de 2026, pelo que esta lição utiliza o Microsoft Foundry Models. Saiba mais sobre como utilizar

> **Microsoft Foundry Models:** para criar protótipos com modelos de IA. [Mistral Large 3](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) O Mistral Large 3 é atualmente o modelo de referência da Mistral e foi concebido para utilização empresarial. No Microsoft Foundry, está disponível com o ID de modelo 


## Nota
As versões anteriores desta lição utilizavam o Mistral Large 2 `Mistral-Large-3`.

> **. Esse modelo e o seu sucessor:** foram retirados do Microsoft Foundry, pelo que os exemplos utilizam agora o Mistral Large 3. (`Mistral-large-2407`)Em comparação com as versões anteriores do Mistral Large, o modelo oferece `Mistral-large-2411` Uma janela de contexto maior — até 256 mil tokens

Pesos abertos ao abrigo da Licença Apache 2.0, com uma Mistura de Especialistas esparsa
-  MoE
-  arquitetura (Elevado desempenho multilingue — os idiomas incluem: inglês, francês, alemão, espanhol, italiano, português, neerlandês, russo, chinês, japonês, coreano, árabe e hindi.) Com estas funcionalidades, o Mistral Large é excelente em
-  Geração Aumentada por Recuperação

RAG 
- *— graças à janela de contexto maior (Chamada de funções)* — este modelo tem chamadas de funções nativas, que permitem a integração com ferramentas e APIs externas. Estas chamadas podem ser feitas em paralelo ou sequencialmente, uma após a outra.
- *Geração de código* — este modelo é excelente na geração de Python, Java, TypeScript e C++. 
- *Exemplo de RAG com o Mistral Large 3* Neste exemplo, utilizamos o Mistral Large 3 para executar um padrão RAG sobre um documento de texto. A pergunta está escrita em coreano e pergunta sobre as atividades do autor antes da universidade. 

### Utiliza a versão 

do Azure 

para criar representações vetoriais do documento e da pergunta. Uma `text-embedding-3-small` (representação vetorial `1`) é uma lista de números que representa o significado do texto; o FAISS pesquisa nestas listas passagens semelhantes. Isto substitui a **oferta alojada do Cohere** , que será descontinuada em `embed-v-4-0` 1 de junho de 2027 **sem alterar o exercício de geração Mistral.**, Implemente o modelo de representação vetorial no mesmo recurso do Foundry e defina

com o nome da respetiva implementação. Volte a executar toda a célula de recuperação para gerar novamente `AZURE_INFERENCE_EMBEDDINGS_MODEL` todos os **vetores do documento e da consulta e recriar o índice. Mesmo quando dois modelos produzem o mesmo número de valores, os respetivos vetores não são intercambiáveis. Esta alteração da representação vetorial não resolve o bloqueio do ciclo de vida da geração Mistral.** Os exemplos chamam o Microsoft Foundry Models através do pacote

Python `openai` e do ponto final (`pip install openai`) compatível com OpenAI do recurso Foundry. `/openai/v1/` O pedido enviado ao modelo Mistral inclui as perguntas e os fragmentos recuperados que são semelhantes à pergunta. Em seguida, o modelo fornece uma resposta em linguagem natural. 

Mistral Small 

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

## O Mistral Small é outro modelo da família Mistral, na categoria empresarial 
premium. Como o nome indica, é um modelo de linguagem pequeno/SLM (. As vantagens de utilizar o Mistral Small são:)Poupança de custos em comparação com LLMs Mistral como o Mistral Large e o NeMo — redução de preço de 80% 
- Baixa latência — resposta mais rápida em comparação com os LLMs da Mistral
- Flexível — pode ser implementado em diferentes ambientes com menos restrições quanto aos recursos necessários.
- O Mistral Small é ideal para: 


Tarefas de texto, como resumo, análise de sentimentos e tradução. 
- Aplicações com pedidos frequentes, graças à sua eficiência de custos 
- Tarefas de código com baixa latência, como revisão e sugestões de código 
- Bloqueio do ciclo de vida 

> **foi descontinuado em:** `mistral-small-2503` 9 de outubro de 2026 **e será retirado em** 15 de fevereiro de 2027 **Não inicie uma nova implementação para este exercício. Consulte o**. calendário de descontinuação de modelos do Foundry [; uma alternativa tem de preservar o objetivo Mistral desta comparação e dispor de um contrato de API verificado.](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)Comparação entre o Mistral Small e o Mistral Large

## Para mostrar as diferenças de latência entre o Mistral Small e o Large, execute as células abaixo. 

Deverá observar uma diferença nos tempos de resposta de 3 a 5 segundos. Tenha também em atenção os comprimentos e o estilo das respostas ao mesmo pedido. 

Mistral NeMo  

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

## O Mistral NeMo é um modelo aberto lançado ao abrigo da Licença Apache 2.0.

É considerado uma atualização do anterior LLM de código aberto da Mistral, o Mistral 7B. 

Outras funcionalidades do modelo NeMo incluem: 

Tokenização mais eficiente 

- *Este modelo utiliza o tokenizador Tekken em vez do tiktoken, mais utilizado. Isto permite um melhor desempenho em mais idiomas e código.:* Ajuste fino 

- *O modelo base está disponível para ajuste fino. Isto proporciona mais flexibilidade nos casos de utilização que possam necessitar de ajuste fino.:* Chamada de funções 

- *A Mistral treinou o NeMo para chamadas de funções, o que significa que o modelo pode pedir ao seu código para executar uma ferramenta. O seu runtime também tem de suportar chamadas de ferramentas. Nesta revisão, o Foundry Local rejeitou um pedido de ferramenta de função para a variante NeMo para CPU, por isso teste primeiro a sua própria configuração.:* Comparação de tokenizadores


### Neste exemplo, vamos analisar o tratamento da tokenização pelo Mistral NeMo em comparação com o Mistral Large. 

Os dois exemplos utilizam o mesmo pedido. O Mistral NeMo introduziu o tokenizador Tekken, que necessita de menos tokens do que o tokenizador SentencePiece mais antigo, utilizado nas versões anteriores do Mistral Large. O Mistral Large 3 também utiliza agora o Tekken, pelo que deverá ver o mesmo número de tokens nos dois exemplos. 

Nota 

> **O Mistral NeMo já não está disponível no catálogo de modelos do Microsoft Foundry. Os exemplos de tokenizador abaixo são executados localmente com o pacote:** , que transfere o ficheiro de tokenizador de cada modelo a partir do Hugging Face, pelo que não necessitam de uma implementação de modelo nem de uma chave de API. `mistral-common` A aprendizagem não termina aqui; continue a sua jornada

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

## Depois de concluir esta lição, consulte a nossa

coleção de aprendizagem sobre IA generativa [para continuar a aprofundar os seus conhecimentos sobre IA generativa!](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) !!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->