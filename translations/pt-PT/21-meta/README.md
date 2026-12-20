# Desenvolver com os modelos da família Meta 

## Introdução 

Esta lição abordará: 

- Explorar os dois principais modelos da família Meta — Llama 3.1 e Llama 3.2 —, bem como as alternativas atualmente disponíveis usadas nos exemplos de código (Llama 3.3 e Llama 4) 
- Compreender os casos de utilização e os cenários de cada modelo 
- Exemplo de código para mostrar as funcionalidades únicas de cada modelo 


## A família de modelos Meta 

Nesta lição, vamos explorar 2 modelos da família Meta, ou «Llama Herd» — Llama 3.1 e Llama 3.2. Os exemplos de código existentes usam as ofertas alojadas Llama 3.3 e Llama 4, mas continuam bloqueados durante o período de aprendizagem de seis meses descrito abaixo.

Estes modelos estão disponíveis em diferentes variantes e no catálogo [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Nota:** O GitHub Models foi descontinuado no final de julho de 2026. Saiba mais sobre como utilizar [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) para criar protótipos com modelos de IA.

> **Impedimento do ciclo de vida (verificado a 11 de dezembro de 2026):** As ofertas alojadas `Llama-3.3-70B-Instruct` e `Llama-4-Scout-17B-16E-Instruct` utilizadas abaixo serão descontinuadas a **3 de fevereiro de 2027**, antes do prazo de **11 de junho de 2027** . As opções de geração mantêm-se inalteradas, pois não foi verificada nenhuma substituição Meta compatível com o horizonte temporal exigido. Consulte a [análise do ciclo de vida do fornecedor](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Isto não descontinua os pesos Llama transferíveis nem significa que outro publicador seja um substituto equivalente para esta lição sobre a Meta.

Para desbloquear o laboratório alojado, um responsável pela manutenção tem de escolher uma opção de alojamento do mesmo publicador com um ciclo de vida documentado: uma implementação aprovada em computação gerida ou um ambiente de execução local com suporte independente. Confirme a licença Llama, os requisitos de aceleradores ou de hardware local, os custos e os comportamentos de chamada de ferramentas e de entrada de imagens usados abaixo antes de alterar o código. No calendário verificado, não está indicada nenhuma substituição para estas ofertas alojadas; não mude para outro publicador nem assuma que a transferência dos pesos comprova que o laboratório alojado continua a funcionar.

Nenhuma entrada Meta/Llama foi devolvida pelo catálogo Foundry Local verificado para esta
análise. Não se afirma existir um substituto Foundry Local nem um laboratório local funcional de ferramentas e/visão.
Consulte a [matriz de compatibilidade local](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Variantes dos modelos (tal como abordadas originalmente nesta lição): 
- Llama 3.1 - 70B Instruct (descontinuado) 
- Llama 3.1 - 405B Instruct (descontinuado) 
- Llama 3.2 - 11B Vision Instruct (descontinuado) 
- Llama 3.2 - 90B Vision Instruct (descontinuado) 

Alternativas atualmente disponíveis usadas nos exemplos de código: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Nota: As variantes Llama 3 acima referidas são mantidas por contexto histórico e já não estão disponíveis no Microsoft Foundry Models.*

## Llama 3.1 

Com 405 mil milhões de parâmetros, o Llama 3.1 enquadra-se na categoria dos LLM de código aberto. 

Este modelo é uma atualização da versão anterior, Llama 3, oferecendo: 

- Uma janela de contexto maior — 128 mil tokens, em vez de 8 mil 
- Um número máximo de tokens de saída superior — 4096, em vez de 2048 
- Melhor suporte multilingue — devido ao aumento do número de tokens de treino 

Estas funcionalidades permitem ao Llama 3.1 lidar com casos de utilização mais complexos na criação de aplicações de IA generativa, incluindo: 
- Chamada nativa de funções — capacidade de chamar ferramentas e funções externas ao fluxo de trabalho do LLM
- Melhor desempenho em RAG — graças à janela de contexto maior 
- Geração de dados sintéticos — capacidade de criar dados eficazes para tarefas como o ajuste fino 

### Chamada nativa de funções 

O Llama 3.1 foi ajustado para ser mais eficaz na chamada de funções ou ferramentas. Também tem duas ferramentas incorporadas que o modelo pode identificar como necessárias com base no pedido do utilizador. Estas ferramentas são: 

- **Brave Search** - Pode ser utilizado para obter informações atualizadas, como a meteorologia, através de uma pesquisa na Web 
- **Wolfram Alpha** - Pode ser utilizado para cálculos matemáticos mais complexos, sem ser necessário escrever as suas próprias funções. 

Também pode criar as suas próprias ferramentas personalizadas, que o LLM pode chamar. 

No exemplo de código abaixo: 

- Definimos as ferramentas disponíveis (brave_search, wolfram_alpha) no pedido de sistema. 
- Enviamos um pedido do utilizador que pergunta pela meteorologia numa determinada cidade. 
- O LLM responderá com uma chamada à ferramenta Brave Search, semelhante a esta `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Nota: Este exemplo limita-se a fazer a chamada à ferramenta. Para obter os resultados, terá de criar uma conta gratuita na página da API Brave e definir a própria função.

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

Apesar de ser um LLM, uma limitação do Llama 3.1 é a falta de multimodalidade, ou seja, a incapacidade de utilizar diferentes tipos de entrada, como imagens, como pedidos e de fornecer respostas. Esta capacidade é uma das principais funcionalidades do Llama 3.2. Estas funcionalidades incluem também: 

- Multimodalidade — capacidade de avaliar pedidos de texto e de imagem 
- Variantes de dimensões pequenas a médias (11B e 90B) — o que proporciona opções de implementação flexíveis, 
- Variantes apenas de texto (1B e 3B) — o que permite implementar o modelo na periferia / em dispositivos móveis e proporciona baixa latência 

O suporte multimodal representa um grande passo no mundo dos modelos de código aberto. O exemplo de código abaixo utiliza uma imagem e um pedido de texto para obter uma análise da imagem. Como o Llama 3.2 90B Vision Instruct foi descontinuado, o exemplo utiliza `Llama-4-Scout-17B-16E-Instruct`, uma alternativa multimodal nativa atualmente disponível. 


### Suporte multimodal (conceito do Llama 3.2; o exemplo utiliza `Llama-4-Scout-17B-16E-Instruct`)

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

## A aprendizagem não termina aqui; continue o percurso

Depois de concluir esta lição, explore a nossa [coleção de aprendizagem sobre IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuar a aprofundar os seus conhecimentos de IA generativa!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->