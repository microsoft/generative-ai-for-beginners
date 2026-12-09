# Introdução aos Pequenos Modelos de Linguagem para IA Generativa para Iniciantes
A IA generativa é um campo fascinante da inteligência artificial que se concentra na criação de sistemas capazes de gerar novos conteúdos. Esses conteúdos podem variar de textos e imagens a músicas e até ambientes virtuais inteiros. Uma das aplicações mais empolgantes da IA generativa está no campo dos modelos de linguagem.

## O que são Pequenos Modelos de Linguagem?

Um Pequeno Modelo de Linguagem (SLM) representa uma variante reduzida de um grande modelo de linguagem (LLM), aproveitando muitos dos princípios e técnicas arquiteturais dos LLMs, ao mesmo tempo que apresenta uma pegada computacional significativamente menor.

Os SLMs são um subconjunto de modelos de linguagem projetados para gerar textos semelhantes aos escritos por humanos. Ao contrário de seus equivalentes maiores, como o GPT-4, os SLMs são mais compactos e eficientes, o que os torna ideais para aplicações em que os recursos computacionais são limitados. Apesar do tamanho menor, eles ainda podem realizar uma variedade de tarefas. Normalmente, os SLMs são construídos comprimindo ou destilando LLMs, com o objetivo de manter uma parte substancial da funcionalidade e das capacidades linguísticas do modelo original. Essa redução no tamanho do modelo diminui a complexidade geral, tornando os SLMs mais eficientes tanto em termos de uso de memória quanto de requisitos computacionais. Apesar dessas otimizações, os SLMs ainda podem realizar uma ampla variedade de tarefas de processamento de linguagem natural (PLN):

- Geração de texto: Criação de frases ou parágrafos coerentes e contextualmente relevantes.
- Conclusão de texto: Previsão e conclusão de frases com base em um prompt fornecido.
- Tradução: Conversão de texto de um idioma para outro.
- Resumo: Condensação de longos trechos de texto em resumos mais curtos e fáceis de assimilar.

Embora com algumas concessões em desempenho ou profundidade de compreensão em comparação com seus equivalentes maiores.

## Como funcionam os Pequenos Modelos de Linguagem?
Os SLMs são treinados com grandes quantidades de dados de texto. Durante o treinamento, eles aprendem os padrões e as estruturas da linguagem, o que lhes permite gerar textos gramaticalmente corretos e contextualmente apropriados. O processo de treinamento envolve:

- Coleta de dados: Reunião de grandes conjuntos de dados de texto de várias fontes.
- Pré-processamento: Limpeza e organização dos dados para torná-los adequados ao treinamento.
- Treinamento: Uso de algoritmos de aprendizado de máquina para ensinar o modelo a entender e gerar textos.
- Ajuste fino: Ajuste do modelo para melhorar seu desempenho em tarefas específicas.

O desenvolvimento de SLMs está alinhado à crescente necessidade de modelos que possam ser implantados em ambientes com recursos limitados, como dispositivos móveis ou plataformas de computação de borda, onde LLMs em escala completa podem ser impraticáveis devido às suas altas demandas de recursos. Ao priorizar a eficiência, os SLMs equilibram desempenho e acessibilidade, permitindo uma aplicação mais ampla em vários domínios.

![slm](../../../translated_images/pt-BR/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Objetivos de aprendizagem

Nesta lição, esperamos apresentar os conhecimentos sobre SLMs e combiná-los com o Microsoft Phi-3 para aprender sobre diferentes cenários de conteúdo textual, visão e MoE.

Ao final desta lição, você deverá ser capaz de responder às seguintes perguntas:

- O que é um SLM?
- Qual é a diferença entre SLM e LLM?
- O que é a família Microsoft Phi-3/3.5?
- Como executar inferência com a família Microsoft Phi-3/3.5?

Pronto? Vamos começar.

## As diferenças entre Grandes Modelos de Linguagem (LLMs) e Pequenos Modelos de Linguagem (SLMs)

Tanto os LLMs quanto os SLMs se baseiam em princípios fundamentais do aprendizado de máquina probabilístico, seguindo abordagens semelhantes no projeto de suas arquiteturas, metodologias de treinamento, processos de geração de dados e técnicas de avaliação de modelos. No entanto, vários fatores importantes diferenciam esses dois tipos de modelos.

## Aplicações dos Pequenos Modelos de Linguagem

Os SLMs têm uma ampla variedade de aplicações, incluindo:

- Chatbots: Oferecer suporte ao cliente e interagir com os usuários de maneira conversacional.
- Criação de conteúdo: Ajudar escritores gerando ideias ou até mesmo redigindo artigos inteiros.
- Educação: Ajudar estudantes com tarefas de escrita ou no aprendizado de novos idiomas.
- Acessibilidade: Criar ferramentas para pessoas com deficiência, como sistemas de conversão de texto em fala.

**Tamanho**
  
Uma diferença fundamental entre LLMs e SLMs está na escala dos modelos. LLMs, como o ChatGPT (GPT-4), podem conter cerca de 1,76 trilhão de parâmetros, enquanto SLMs de código aberto, como o Mistral 7B, são projetados com um número significativamente menor de parâmetros — aproximadamente 7 bilhões. Essa disparidade se deve principalmente às diferenças na arquitetura dos modelos e nos processos de treinamento. Por exemplo, o ChatGPT emprega um mecanismo de autoatenção em uma estrutura codificador-decodificador, enquanto o Mistral 7B usa atenção de janela deslizante, que permite um treinamento mais eficiente em um modelo somente decodificador. Essa variação arquitetural tem implicações profundas na complexidade e no desempenho desses modelos.

**Compreensão**

Os SLMs costumam ser otimizados para ter bom desempenho em domínios específicos, o que os torna altamente especializados, mas potencialmente limita sua capacidade de oferecer uma compreensão contextual ampla em vários campos do conhecimento. Em contrapartida, os LLMs buscam simular a inteligência humana em um nível mais abrangente. Treinados com conjuntos de dados vastos e diversificados, os LLMs são projetados para ter bom desempenho em vários domínios, oferecendo maior versatilidade e adaptabilidade. Consequentemente, os LLMs são mais adequados a uma gama mais ampla de tarefas subsequentes, como processamento de linguagem natural e programação.

**Computação**

O treinamento e a implantação de LLMs são processos que consomem muitos recursos e frequentemente exigem uma infraestrutura computacional significativa, incluindo grandes clusters de GPUs. Por exemplo, treinar do zero um modelo como o ChatGPT pode exigir milhares de GPUs por períodos prolongados. Em contrapartida, os SLMs, com seu menor número de parâmetros, são mais acessíveis em termos de recursos computacionais. Modelos como o Mistral 7B podem ser treinados e executados em máquinas locais equipadas com GPUs de capacidade moderada, embora o treinamento ainda exija várias horas em várias GPUs.

**Viés**

O viés é um problema conhecido nos LLMs, principalmente devido à natureza dos dados de treinamento. Esses modelos costumam depender de dados brutos e disponíveis publicamente na internet, que podem representar certos grupos de forma insuficiente ou incorreta, introduzir rotulagem equivocada ou refletir vieses linguísticos influenciados por dialetos, variações geográficas e regras gramaticais. Além disso, a complexidade das arquiteturas dos LLMs pode agravar inadvertidamente o viés, que pode passar despercebido sem um ajuste fino cuidadoso. Por outro lado, como os SLMs são treinados com conjuntos de dados mais restritos e específicos de cada domínio, eles são inerentemente menos suscetíveis a esses vieses, embora não sejam imunes a eles.

**Inferência**

O tamanho reduzido dos SLMs lhes confere uma vantagem significativa em termos de velocidade de inferência, permitindo que gerem resultados com eficiência em hardware local, sem a necessidade de processamento paralelo extensivo. Em contrapartida, os LLMs, devido ao tamanho e à complexidade, geralmente exigem recursos computacionais paralelos substanciais para alcançar tempos de inferência aceitáveis. A presença de vários usuários simultâneos também torna as respostas dos LLMs mais lentas, especialmente quando implantados em grande escala.

Em resumo, embora LLMs e SLMs compartilhem uma base fundamental em aprendizado de máquina, eles diferem significativamente em termos de tamanho do modelo, requisitos de recursos, compreensão contextual, suscetibilidade a vieses e velocidade de inferência. Essas diferenças refletem a adequação de cada um a diferentes casos de uso: os LLMs são mais versáteis, mas consomem mais recursos, enquanto os SLMs oferecem eficiência mais específica por domínio, com menores demandas computacionais.

***Observação: Nesta lição, apresentaremos os SLMs usando o Microsoft Phi-3 / 3.5 como exemplo.***

## Apresentação da família Phi-3 / Phi-3.5

A família Phi-3 / 3.5 tem como principais alvos os cenários de aplicação de texto, visão e agentes (MoE):

### Phi-3 / 3.5 Instruct

Principalmente para geração de texto, conclusão de conversas e extração de informações de conteúdo, entre outros.

**Phi-3-mini**

O modelo de linguagem 3.8B está disponível no Microsoft Foundry, no Hugging Face e no Ollama. Os modelos Phi-3 superam significativamente modelos de linguagem de tamanho igual ou maior em benchmarks importantes (veja abaixo os resultados dos benchmarks; quanto maiores os números, melhor). O Phi-3-mini supera modelos com o dobro do seu tamanho, enquanto o Phi-3-small e o Phi-3-medium superam modelos maiores, incluindo o GPT-3.5.

**Phi-3-small e medium**

Com apenas 7B de parâmetros, o Phi-3-small supera o GPT-3.5T em vários benchmarks de linguagem, raciocínio, programação e matemática.

O Phi-3-medium, com 14B de parâmetros, dá continuidade a essa tendência e supera o Gemini 1.0 Pro.

**Phi-3.5-mini**

Podemos considerá-lo uma atualização do Phi-3-mini. Embora o número de parâmetros permaneça inalterado, ele aprimora o suporte a vários idiomas (compatibilidade com mais de 20 idiomas: árabe, chinês, tcheco, dinamarquês, holandês, inglês, finlandês, francês, alemão, hebraico, húngaro, italiano, japonês, coreano, norueguês, polonês, português, russo, espanhol, sueco, tailandês, turco e ucraniano) ​​e adiciona um suporte mais robusto a contextos longos.

O Phi-3.5-mini, com 3.8B de parâmetros, supera modelos de linguagem do mesmo tamanho e se equipara a modelos com o dobro do seu tamanho.

### Phi-3 / 3.5 Vision

Podemos considerar o modelo Instruct do Phi-3/3.5 como a capacidade de compreensão do Phi, e o Vision é o que dá olhos ao Phi para entender o mundo.


**Phi-3-Vision**

O Phi-3-vision, com apenas 4.2B de parâmetros, dá continuidade a essa tendência e supera modelos maiores, como Claude-3 Haiku e Gemini 1.0 Pro V, em tarefas gerais de raciocínio visual, OCR e compreensão de tabelas e diagramas.


**Phi-3.5-Vision**

O Phi-3.5-Vision também é uma atualização do Phi-3-Vision, com suporte a várias imagens. Você pode considerá-lo um aprimoramento da visão: ele não apenas consegue ver imagens, mas também vídeos.

O Phi-3.5-vision supera modelos maiores, como Claude-3.5 Sonnet e Gemini 1.5 Flash, em tarefas de OCR e compreensão de tabelas e gráficos, além de se equiparar a eles em tarefas gerais de raciocínio sobre conhecimento visual. Oferece suporte à entrada de vários quadros, ou seja, realiza raciocínio com base em várias imagens de entrada


### Phi-3.5-MoE

***A mistura de especialistas (MoE)*** permite que os modelos sejam pré-treinados com muito menos computação, o que significa que é possível aumentar significativamente a escala do modelo ou do conjunto de dados com o mesmo orçamento computacional de um modelo denso. Em particular, espera-se que um modelo MoE alcance a mesma qualidade de seu equivalente denso muito mais rapidamente durante o pré-treinamento.

O Phi-3.5-MoE é composto por 16 módulos especialistas de 3.8B. Com apenas 6.6B de parâmetros ativos, o Phi-3.5-MoE alcança um nível semelhante de raciocínio, compreensão de linguagem e matemática ao de modelos muito maiores

Podemos usar modelos da família Phi-3/3.5 de acordo com diferentes cenários. Ao contrário dos LLMs, você pode implantar o Phi-3/3.5-mini ou o Phi-3/3.5-Vision em dispositivos de borda.


## Como usar modelos da família Phi-3/3.5

Esperamos usar o Phi-3/3.5 em diferentes cenários. A seguir, usaremos o Phi-3/3.5 de acordo com esses diferentes cenários.

![phi3](../../../translated_images/pt-BR/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferência por meio de APIs de nuvem

**Modelos do Microsoft Foundry**

> **Observação:** O GitHub Models foi descontinuado no final de julho de 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) é o substituto direto.

> **Observação:** Toda a família Phi-3/3.5 (variantes Instruct, Vision e MoE) foi retirada do catálogo do Microsoft Foundry Models em 2025-08-30. Use `Phi-4` (Instruct) ou `Phi-4-mini-instruct` no lugar — os exemplos de Phi-3/3.5 abaixo ainda funcionam via Hugging Face, Ollama, ONNX Runtime e NVIDIA NIM.

O Microsoft Foundry Models agora oferece os sucessores Phi-4. Use `Phi-4` ou `Phi-4-mini-instruct` em vez dos modelos Phi-3/3.5 descontinuados ao seguir os exemplos de APIs de nuvem.

- Demonstração: Comparação dos resultados do Phi-3-mini e do Phi-3.5-mini em cenários de língua chinesa

![phi3](../../../translated_images/pt-BR/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/pt-BR/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Se você quiser usar modelos de visão (multimodais) na nuvem, use o `Phi-4-multimodal-instruct`, atualmente disponível por meio do Microsoft Foundry, em vez dos modelos Phi-3/3.5 Vision descontinuados; para tarefas de texto, use `Phi-4` ou `Phi-4-mini-instruct`. O modelo Phi-3.5 MoE foi descontinuado no Microsoft Foundry, então use as outras opções descritas nesta lição (por exemplo, Hugging Face) se quiser experimentá-lo. Se tiver interesse, você pode ler o Phi Cookbook para aprender a chamar modelos Phi por meio do Microsoft Foundry [Clique neste link](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Além do catálogo de modelos do Microsoft Foundry Models baseado na nuvem, você também pode usar o [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) para fazer chamadas relacionadas. Você pode acessar o NVIDIA NIM para realizar chamadas de API da família Phi-3/3.5. O NVIDIA NIM (NVIDIA Inference Microservices) é um conjunto de microsserviços de inferência acelerada, projetado para ajudar desenvolvedores a implantar modelos de IA com eficiência em vários ambientes, incluindo nuvens, centros de dados e estações de trabalho.

Veja alguns dos principais recursos do NVIDIA NIM:

- **Facilidade de implantação:** o NIM permite implantar modelos de IA com um único comando, facilitando a integração aos fluxos de trabalho existentes.
- **Desempenho otimizado:** ele aproveita os mecanismos de inferência pré-otimizados da NVIDIA, como TensorRT e TensorRT-LLM, para garantir baixa latência e alta taxa de transferência.
- **Escalabilidade:** o NIM oferece suporte ao escalonamento automático no Kubernetes, permitindo lidar com cargas de trabalho variadas de forma eficaz.
- **Segurança e controle:** as organizações podem manter o controle sobre seus dados e aplicativos ao hospedar os microsserviços do NIM em sua própria infraestrutura gerenciada.
- **APIs padrão:** o NIM fornece APIs padrão do setor, facilitando a criação e a integração de aplicativos de IA, como chatbots, assistentes de IA e muito mais.

O NIM faz parte do NVIDIA AI Enterprise, que visa simplificar a implantação e a operacionalização de modelos de IA, garantindo que eles sejam executados com eficiência em GPUs NVIDIA.

- Demonstração: usando o NVIDIA NIM para chamar a Phi-3.5-Vision-API  [[Clique neste link](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Executando o Phi-3/3.5 localmente
A inferência em relação ao Phi-3, ou a qualquer modelo de linguagem como o GPT-3, refere-se ao processo de gerar respostas ou previsões com base na entrada que ele recebe. Quando você fornece um prompt ou uma pergunta ao Phi-3, ele usa sua rede neural treinada para inferir a resposta mais provável e relevante, analisando padrões e relações nos dados com os quais foi treinado.

**Hugging Face Transformer**
O Hugging Face Transformers é uma poderosa biblioteca projetada para processamento de linguagem natural (NLP) e outras tarefas de aprendizado de máquina. Veja alguns pontos importantes sobre ela:

1. **Modelos pré-treinados**: fornece milhares de modelos pré-treinados que podem ser usados para várias tarefas, como classificação de texto, reconhecimento de entidades nomeadas, resposta a perguntas, sumarização, tradução e geração de texto.

2. **Interoperabilidade entre frameworks**: a biblioteca oferece suporte a vários frameworks de aprendizado profundo, incluindo PyTorch, TensorFlow e JAX. Isso permite treinar um modelo em um framework e usá-lo em outro.

3. **Recursos multimodais**: além de NLP, o Hugging Face Transformers também oferece suporte a tarefas de visão computacional (por exemplo, classificação de imagens, detecção de objetos) e processamento de áudio (por exemplo, reconhecimento de fala, classificação de áudio).

4. **Facilidade de uso**: a biblioteca oferece APIs e ferramentas para baixar e ajustar modelos com facilidade, tornando-a acessível tanto para iniciantes quanto para especialistas.

5. **Comunidade e recursos**: o Hugging Face tem uma comunidade ativa e uma ampla documentação, tutoriais e guias para ajudar os usuários a começar e aproveitar ao máximo a biblioteca.
[documentação oficial](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) ou o [repositório no GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Esse é o método mais usado, mas também exige aceleração por GPU. Afinal, cenários como Vision e MoE exigem muitos cálculos, que serão muito lentos na CPU se os modelos não forem quantizados.


- Demonstração: usando Transformer para chamar o Phi-3.5-Instruct [Clique neste link](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demonstração: usando Transformer para chamar o Phi-3.5-Vision [Clique neste link](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demonstração: usando Transformer para chamar o Phi-3.5-MoE [Clique neste link](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) é uma plataforma projetada para facilitar a execução local de grandes modelos de linguagem (LLMs) em sua máquina. Ela oferece suporte a vários modelos, como Llama 3.1, Phi 3, Mistral e Gemma 2, entre outros. A plataforma simplifica o processo ao reunir pesos do modelo, configuração e dados em um único pacote, tornando mais fácil para os usuários personalizarem e criarem seus próprios modelos. O Ollama está disponível para macOS, Linux e Windows. É uma ótima ferramenta se você quiser experimentar ou implantar LLMs sem depender de serviços de nuvem. O Ollama é a maneira mais direta: basta executar o seguinte comando.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) é o runtime offline e local da Microsoft para executar modelos como o Phi inteiramente no seu próprio hardware — sem necessidade de assinatura do Azure, chave de API ou conexão de rede. Ele seleciona automaticamente o melhor provedor de execução disponível (NPU, GPU ou CPU) e expõe um endpoint compatível com OpenAI, para que o código existente do `openai`/Azure AI Inference SDK possa apontar para ele com alterações mínimas. Consulte a [documentação do Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) para começar.

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Ou use o SDK diretamente em Python:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime para GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) é um acelerador multiplataforma de inferência e treinamento de aprendizado de máquina. O ONNX Runtime para IA generativa (GENAI) é uma ferramenta poderosa que ajuda você a executar modelos de IA generativa com eficiência em várias plataformas.

## O que é ONNX Runtime?
O ONNX Runtime é um projeto de código aberto que permite a inferência de alto desempenho de modelos de aprendizado de máquina. Ele oferece suporte a modelos no formato Open Neural Network Exchange (ONNX), que é um padrão para representar modelos de aprendizado de máquina. A inferência com o ONNX Runtime pode proporcionar experiências mais rápidas aos clientes e custos mais baixos, oferecendo suporte a modelos de frameworks de aprendizado profundo, como PyTorch e TensorFlow/Keras, bem como de bibliotecas clássicas de aprendizado de máquina, como scikit-learn, LightGBM, XGBoost etc. O ONNX Runtime é compatível com diferentes hardwares, drivers e sistemas operacionais, e oferece desempenho ideal aproveitando aceleradores de hardware quando aplicável, além de otimizações e transformações de grafos.

## O que é IA generativa?
IA generativa refere-se a sistemas de IA capazes de gerar conteúdo novo, como texto, imagens ou música, com base nos dados com os quais foram treinados. Entre os exemplos estão modelos de linguagem como GPT-3 e modelos de geração de imagens como Stable Diffusion. A biblioteca ONNX Runtime para GenAI fornece o loop de IA generativa para modelos ONNX, incluindo inferência com ONNX Runtime, processamento de logits, busca e amostragem, e gerenciamento de cache KV.

## ONNX Runtime para GENAI
O ONNX Runtime para GENAI amplia os recursos do ONNX Runtime para oferecer suporte a modelos de IA generativa. Veja alguns dos principais recursos:

- **Amplo suporte a plataformas:** funciona em várias plataformas, incluindo Windows, Linux, macOS, Android e iOS.
- **Suporte a modelos:** oferece suporte a muitos modelos populares de IA generativa, como LLaMA, GPT-Neo, BLOOM e outros.
- **Otimização de desempenho:** inclui otimizações para diferentes aceleradores de hardware, como GPUs NVIDIA, GPUs AMD e mais2.
- **Facilidade de uso:** fornece APIs para facilitar a integração em aplicativos, permitindo gerar texto, imagens e outros conteúdos com o mínimo de código
- Os usuários podem chamar um método generate() de alto nível ou executar cada iteração do modelo em um loop, gerando um token por vez e, opcionalmente, atualizando os parâmetros de geração dentro do loop.
- O ONNX Runtime também oferece suporte a busca gulosa/por feixe e amostragem TopP, TopK para gerar sequências de tokens, além de processamento de logits integrado, como penalidades por repetição. Você também pode adicionar facilmente pontuação personalizada.

## Primeiros passos
Para começar a usar o ONNX Runtime para GENAI, siga estas etapas:

### Instale o ONNX Runtime:
```Python
pip install onnxruntime
```
### Instale as extensões de IA generativa:
```Python
pip install onnxruntime-genai
```

### Execute um modelo: aqui está um exemplo simples em Python:
```Python
import onnxruntime_genai as og

model = og.Model('path_to_your_model.onnx')

tokenizer = og.Tokenizer(model)

input_text = "Hello, how are you?"

input_tokens = tokenizer.encode(input_text)

output_tokens = model.generate(input_tokens)

output_text = tokenizer.decode(output_tokens)

print(output_text) 
```
### Demonstração: usando ONNX Runtime GenAI para chamar o Phi-3.5-Vision


```python

import onnxruntime_genai as og

model_path = './Your Phi-3.5-vision-instruct ONNX Path'

img_path = './Your Image Path'

model = og.Model(model_path)

processor = model.create_multimodal_processor()

tokenizer_stream = processor.create_stream()

text = "Your Prompt"

prompt = "<|user|>\n"

prompt += "<|image_1|>\n"

prompt += f"{text}<|end|>\n"

prompt += "<|assistant|>\n"

image = og.Images.open(img_path)

inputs = processor(prompt, images=image)

params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=3072)

generator = og.Generator(model, params)

while not generator.is_done():

    generator.compute_logits()
    
    generator.generate_next_token()

    new_token = generator.get_next_tokens()[0]
    
    output = tokenizer_stream.decode(new_token)
    
    print(tokenizer_stream.decode(new_token), end='', flush=True)

```


**Outros**

Além dos métodos de referência do ONNX Runtime, Ollama e Foundry Local, também podemos concluir a referência de modelos quantizados com base nos métodos de referência de modelos fornecidos por diferentes fabricantes. Por exemplo, o framework Apple MLX com Apple Metal, Qualcomm QNN com NPU, Intel OpenVINO com CPU/GPU etc. Você também pode encontrar mais conteúdo no [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Mais

Aprendemos o básico da família Phi-3/3.5, mas, para saber mais sobre SLM, precisamos de mais conhecimento. Você pode encontrar as respostas no Phi-3 Cookbook. Se quiser saber mais, acesse o [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->