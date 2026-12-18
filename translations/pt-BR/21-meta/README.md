# Criando com os modelos da família Meta 

## Introdução 

Esta lição abordará: 

- Explorar os dois principais modelos da família Meta — Llama 3.1 e Llama 3.2 — além das alternativas atualmente disponíveis usadas nos exemplos de código (Llama 3.3 e Llama 4) 
- Entender os casos de uso e cenários de cada modelo 
- Exemplo de código que mostra os recursos exclusivos de cada modelo 


## A família de modelos Meta 

Nesta lição, exploraremos dois modelos da família Meta, ou “rebanho Llama” — Llama 3.1 e Llama 3.2. Os exemplos de código existentes usam as ofertas hospedadas do Llama 3.3 e do Llama 4, mas elas permanecem bloqueadas durante o período de aprendizado de seis meses descrito abaixo.

Esses modelos estão disponíveis em diferentes variantes e podem ser encontrados no [catálogo de modelos do Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Observação:** O GitHub Models foi descontinuado no fim de julho de 2026. Veja mais detalhes sobre como usar o [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) para prototipar com modelos de IA.

> **Impedimento de ciclo de vida (verificado em 11 de dezembro de 2026):** As ofertas hospedadas `Llama-3.3-70B-Instruct` e `Llama-4-Scout-17B-16E-Instruct` usadas abaixo serão descontinuadas em **3 de fevereiro de 2027**, antes do prazo de **11 de junho de 2027** . As opções de geração permanecem inalteradas porque não foi verificada nenhuma substituição Meta compatível com o horizonte exigido. Consulte a [análise do ciclo de vida do provedor](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Isso não descontinua os pesos do Llama disponíveis para download nem significa que outro publicador seja uma substituição equivalente para esta lição sobre Meta.

Para desbloquear o laboratório hospedado, um responsável pela manutenção precisa escolher uma opção de hospedagem do mesmo publicador com ciclo de vida documentado: uma implantação aprovada em computação gerenciada ou um ambiente de execução local com suporte separado. Antes de alterar o código, confirme a licença do Llama, os requisitos de acelerador ou hardware local, os custos e os comportamentos de chamada de ferramentas e entrada de imagens usados abaixo. Não há substituição listada para essas ofertas hospedadas no cronograma verificado; não mude para outro publicador nem presuma que baixar os pesos comprova que o laboratório hospedado ainda funciona.

Nenhuma entrada do/Meta Llama foi retornada pelo catálogo do Foundry Local verificado para esta
análise. Não há substituto no Foundry Local nem laboratório local funcional de ferramentas e/visão declarado.
Consulte a [matriz de compatibilidade local](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Variantes do modelo (conforme abordadas originalmente nesta lição): 
- Llama 3.1 — 70B Instruct (descontinuado) 
- Llama 3.1 — 405B Instruct (descontinuado) 
- Llama 3.2 — 11B Vision Instruct (descontinuado) 
- Llama 3.2 — 90B Vision Instruct (descontinuado) 

Alternativas atualmente disponíveis usadas nos exemplos de código: 
- Llama 3.3 — 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout — 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Observação: as variantes do Llama 3 discutidas acima são mantidas como referência histórica e não estão mais disponíveis no Microsoft Foundry Models.*

## Llama 3.1 

Com 405 bilhões de parâmetros, o Llama 3.1 se enquadra na categoria de LLMs de código aberto. 

O modelo é uma atualização da versão anterior, Llama 3, oferecendo: 

- Janela de contexto maior — 128 mil tokens contra 8 mil tokens 
- Mais tokens de saída máximos — 4096 contra 2048 
- Melhor suporte multilíngue — devido ao aumento dos tokens de treinamento 

Isso permite que o Llama 3.1 lide com casos de uso mais complexos na criação de aplicativos de IA generativa, incluindo: 
- Chamada nativa de funções — capacidade de chamar ferramentas e funções externas ao fluxo de trabalho do LLM
- Melhor desempenho em RAG — graças à janela de contexto maior 
- Geração de dados sintéticos — capacidade de criar dados eficazes para tarefas como ajuste fino 

### Chamada nativa de funções 

O Llama 3.1 foi ajustado para ser mais eficaz na realização de chamadas de funções ou ferramentas. Ele também conta com duas ferramentas integradas que o modelo pode identificar como necessárias com base no prompt do usuário. Essas ferramentas são: 

- **Brave Search** - Pode ser usado para obter informações atualizadas, como a previsão do tempo, por meio de uma pesquisa na Web 
- **Wolfram Alpha** - Pode ser usado para cálculos matemáticos mais complexos, sem a necessidade de escrever suas próprias funções. 

Você também pode criar suas próprias ferramentas personalizadas que o LLM pode chamar. 

No exemplo de código abaixo: 

- Definimos as ferramentas disponíveis (brave_search, wolfram_alpha) no prompt do sistema. 
- Enviamos um prompt do usuário que pergunta sobre o clima em uma determinada cidade. 
- O LLM responderá com uma chamada de ferramenta para a ferramenta Brave Search, semelhante a esta `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Observação: este exemplo apenas faz a chamada da ferramenta. Para obter os resultados, você precisará criar uma conta gratuita na página da API do Brave e definir a própria função.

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

Apesar de ser um LLM, uma limitação do Llama 3.1 é a falta de multimodalidade. Ou seja, a incapacidade de usar diferentes tipos de entrada, como imagens, nos prompts e fornecer respostas. Esse recurso é uma das principais novidades do Llama 3.2. Entre seus recursos também estão: 

- Multimodalidade — capacidade de avaliar prompts de texto e de imagem 
- Variantes de tamanho pequeno a médio (11B e 90B) - isso oferece opções flexíveis de implantação, 
- Variantes somente de texto (1B e 3B) - isso permite implantar o modelo na borda / em dispositivos móveis e oferece baixa latência 

O suporte multimodal representa um grande avanço no mundo dos modelos de código aberto. O exemplo de código abaixo usa uma imagem e um prompt de texto para analisar a imagem. Como o Llama 3.2 90B Vision Instruct foi descontinuado, o exemplo usa `Llama-4-Scout-17B-16E-Instruct`, uma alternativa atualmente disponível e nativamente multimodal. 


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

## O aprendizado não termina aqui; continue a jornada

Depois de concluir esta lição, confira nossa [coleção de aprendizado sobre IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuar aprimorando seus conhecimentos sobre IA generativa!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->