# Construindo com os Modelos da Família Meta

## Introdução

Esta lição irá cobrir:

- Explorando os dois principais modelos da família Meta - Llama 3.1 e Llama 3.2, além das alternativas atualmente disponíveis usadas nos exemplos de código (Llama 3.3 e Llama 4) 
- Compreendendo os casos de uso e cenários de cada modelo 
- Exemplo de código para mostrar os recursos exclusivos de cada modelo 


## A Família de Modelos Meta

Nesta lição, exploraremos 2 modelos da família Meta, ou “Rebanho Llama” — Llama 3.1 e Llama 3.2. Os exemplos de código executáveis usam Llama 3.3 e Llama 4, que atualmente estão disponíveis como alternativas no catálogo Microsoft Foundry Models.

Esses modelos vêm em diferentes variantes e estão disponíveis no [catálogo de Modelos Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Observação:** GitHub Models foi descontinuado no final de julho de 2026. Saiba mais sobre como usar [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) para criar protótipos com modelos de IA.

> **Observação:** As versões específicas dos modelos para as quais esta lição foi originalmente escrita (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) foram removidas desde então do catálogo do Microsoft Foundry Models. Os exemplos de código abaixo usam `Llama-3.3-70B-Instruct` e `Llama-4-Scout-17B-16E-Instruct` como alternativas atualmente disponíveis no catálogo do Microsoft Foundry Models, então eles ainda funcionam hoje.

Variantes do Modelo (conforme abordado originalmente nesta lição): 
- Llama 3.1 - 70B Instruct (descontinuado) 
- Llama 3.1 - 405B Instruct (descontinuado) 
- Llama 3.2 - 11B Vision Instruct (descontinuado) 
- Llama 3.2 - 90B Vision Instruct (descontinuado) 

Alternativas atualmente disponíveis usadas nos exemplos de código: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Observação: As variantes do Llama 3 discutidas acima são mantidas para fins de contexto histórico e não estão mais disponíveis no Microsoft Foundry Models.*

## Llama 3.1

Com 405 bilhões de parâmetros, Llama 3.1 se encaixa na categoria de LLM de código aberto.

O modelo é uma atualização do lançamento anterior Llama 3, oferecendo:

- Janela de contexto maior - 128k tokens vs 8k tokens
- Máximo de tokens de saída maior - 4096 vs 2048
- Melhor suporte multilíngue - devido ao aumento de tokens de treino

Estes permitem que o Llama 3.1 lide com casos de uso mais complexos ao construir aplicações GenAI, incluindo:
- Chamada Nativa de Funções - a capacidade de chamar ferramentas e funções externas fora do fluxo de trabalho do LLM
- Melhor desempenho RAG - devido à maior janela de contexto
- Geração de Dados Sintéticos - a capacidade de criar dados eficazes para tarefas como ajuste fino

### Chamada Nativa de Funções

O Llama 3.1 foi ajustado para ser mais eficaz em chamadas de funções ou ferramentas. Ele também possui duas ferramentas integradas que o modelo pode identificar como necessárias a serem usadas com base no prompt do usuário. Essas ferramentas são:

- **Brave Search** - Pode ser usada para obter informações atualizadas, como o tempo, realizando uma busca na web
- **Wolfram Alpha** - Pode ser usado para cálculos matemáticos mais complexos, então não é necessário escrever suas próprias funções.

Você também pode criar suas próprias ferramentas personalizadas que o LLM pode chamar.

No exemplo de código abaixo:

- Definimos as ferramentas disponíveis (brave_search, wolfram_alpha) no prompt do sistema.
- Enviamos um prompt do usuário que pergunta sobre o tempo em uma certa cidade.
- O LLM responderá com uma chamada da ferramenta Brave Search que terá esta aparência `<|python_tag|>brave_search.call(query="Stockholm weather")`

*Nota: Este exemplo apenas faz a chamada da ferramenta, se você quiser obter os resultados, será necessário criar uma conta gratuita na página da API Brave e definir a função em si.*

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

Apesar de ser um LLM, uma limitação do Llama 3.1 é sua falta de multimodalidade. Ou seja, a incapacidade de usar diferentes tipos de entrada, como imagens, como prompts e fornecer respostas. Essa capacidade é uma das principais características do Llama 3.2. Essas características também incluem:

- Multimodalidade - tem a capacidade de avaliar prompts de texto e imagem
- Variações de tamanho pequeno a médio (11B e 90B) - isso proporciona opções flexíveis de implantação,
- Variações só de texto (1B e 3B) - isso permite que o modelo seja implantado em dispositivos de borda / móveis e oferece baixa latência

O suporte multimodal representa um grande avanço no mundo dos modelos de código aberto. O exemplo de código abaixo usa uma imagem e um prompt de texto para obter uma análise da imagem. Como o Llama 3.2 90B Vision Instruct foi descontinuado, o exemplo usa `Llama-4-Scout-17B-16E-Instruct`, uma alternativa multimodal nativa disponível atualmente. 


### Suporte multimodal (conceito do Llama 3.2; o exemplo usa `Llama-4-Scout-17B-16E-Instruct`)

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

## O aprendizado não para aqui, continue a jornada

Após completar esta lição, confira nossa [coleção de Aprendizado em IA Generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuar elevando seu conhecimento em IA Generativa!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->