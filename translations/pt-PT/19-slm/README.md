# Introdução aos Pequenos Modelos de Linguagem para IA Generativa para Principiantes
A IA generativa é um campo fascinante da inteligência artificial que se centra na criação de sistemas capazes de gerar conteúdo novo. Esse conteúdo pode ir desde texto e imagens a música e até ambientes virtuais completos. Uma das aplicações mais entusiasmantes da IA generativa é no domínio dos modelos de linguagem.

## O que são pequenos modelos de linguagem?

Um pequeno modelo de linguagem (SLM) representa uma variante reduzida de um grande modelo de linguagem (LLM), aproveitando muitos dos princípios arquitetónicos e técnicas dos LLM, embora apresente uma pegada computacional significativamente menor. 

Os SLM são um subconjunto de modelos de linguagem concebidos para gerar texto semelhante ao humano. Ao contrário dos seus congéneres de maior dimensão, como o GPT-4, os SLM são mais compactos e eficientes, o que os torna ideais para aplicações em que os recursos computacionais são limitados. Apesar do seu tamanho mais reduzido, conseguem realizar diversas tarefas. Normalmente, os SLM são criados através da compressão ou destilação de LLM, com o objetivo de conservar uma parte substancial da funcionalidade e das capacidades linguísticas do modelo original. Esta redução do tamanho do modelo diminui a complexidade global, tornando os SLM mais eficientes tanto em termos de utilização de memória como de requisitos computacionais. Apesar destas otimizações, os SLM continuam a conseguir realizar uma vasta gama de tarefas de processamento de linguagem natural (PLN):

- Geração de texto: Criar frases ou parágrafos coerentes e contextualmente relevantes.
- Conclusão de texto: Prever e completar frases com base num prompt fornecido.
- Tradução: Converter texto de um idioma para outro.
- Resumo: Condensar textos longos em resumos mais curtos e fáceis de assimilar.

Ainda que com algumas cedências ao nível do desempenho ou da profundidade de compreensão, em comparação com os seus congéneres de maior dimensão. 

## Como funcionam os pequenos modelos de linguagem?
Os SLM são treinados com enormes quantidades de dados de texto. Durante o treino, aprendem os padrões e as estruturas da linguagem, o que lhes permite gerar texto gramaticalmente correto e contextualmente adequado. O processo de treino envolve:

- Recolha de dados: Reunir grandes conjuntos de dados de texto provenientes de várias fontes.
- Pré-processamento: Limpar e organizar os dados para os tornar adequados ao treino.
- Treino: Utilizar algoritmos de aprendizagem automática para ensinar o modelo a compreender e gerar texto.
- Ajuste fino: Ajustar o modelo para melhorar o seu desempenho em tarefas específicas.

O desenvolvimento dos SLM está alinhado com a crescente necessidade de modelos que possam ser implementados em ambientes com recursos limitados, como dispositivos móveis ou plataformas de computação periférica, onde os LLM de escala completa podem ser impraticáveis devido às suas elevadas exigências de recursos. Ao dar prioridade à eficiência, os SLM equilibram o desempenho com a acessibilidade, permitindo uma aplicação mais ampla em vários domínios.

![slm](../../../translated_images/pt-PT/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Objetivos de aprendizagem

Nesta lição, esperamos apresentar os conhecimentos sobre SLM e combiná-los com o Microsoft Phi-3 para explorar diferentes cenários relacionados com conteúdo textual, visão e MoE.

No final desta lição, deverá conseguir responder às seguintes perguntas:

- O que é um SLM?
- Qual é a diferença entre SLM e LLM?
- O que é a família Microsoft Phi-3/3.5?
- Como executar inferências com a família Microsoft Phi-3/3.5?

Preparado? Vamos começar.

## As diferenças entre grandes modelos de linguagem (LLM) e pequenos modelos de linguagem (SLM)

Tanto os LLM como os SLM assentam em princípios fundamentais da aprendizagem automática probabilística, seguindo abordagens semelhantes na conceção arquitetónica, nas metodologias de treino, nos processos de geração de dados e nas técnicas de avaliação de modelos. No entanto, vários fatores essenciais distinguem estes dois tipos de modelos.

## Aplicações dos pequenos modelos de linguagem

Os SLM têm uma vasta gama de aplicações, incluindo:

- Chatbots: Prestar apoio ao cliente e interagir com os utilizadores de forma conversacional.
- Criação de conteúdo: Ajudar os escritores a gerar ideias ou até a redigir artigos completos.
- Educação: Ajudar os alunos em trabalhos de escrita ou na aprendizagem de novos idiomas.
- Acessibilidade: Criar ferramentas para pessoas com deficiência, como sistemas de conversão de texto em voz.

**Tamanho**
  
Uma diferença fundamental entre os LLM e os SLM reside na escala dos modelos. Os LLM, como o ChatGPT (GPT-4), podem incluir cerca de 1,76 biliões de parâmetros, enquanto os SLM de código aberto, como o Mistral 7B, são concebidos com significativamente menos parâmetros — cerca de 7 mil milhões. Esta disparidade deve-se sobretudo às diferenças na arquitetura dos modelos e nos processos de treino. Por exemplo, o ChatGPT utiliza um mecanismo de autoatenção numa estrutura codificador-descodificador, enquanto o Mistral 7B usa atenção de janela deslizante, o que permite um treino mais eficiente num modelo apenas com descodificador. Esta diferença arquitetónica tem implicações profundas na complexidade e no desempenho destes modelos.

**Compreensão**

Os SLM são normalmente otimizados para obterem um bom desempenho em domínios específicos, o que os torna altamente especializados, mas potencialmente limitados na sua capacidade de proporcionar uma compreensão contextual abrangente em vários campos do conhecimento. Em contrapartida, os LLM procuram simular a inteligência humana de forma mais abrangente. Treinados com conjuntos de dados vastos e diversificados, os LLM são concebidos para terem um bom desempenho em vários domínios, oferecendo maior versatilidade e adaptabilidade. Consequentemente, os LLM são mais adequados a uma gama mais vasta de tarefas subsequentes, como o processamento de linguagem natural e a programação.

**Computação**

O treino e a implementação de LLM são processos que consomem muitos recursos e exigem frequentemente uma infraestrutura computacional significativa, incluindo grandes clusters de GPU. Por exemplo, treinar um modelo como o ChatGPT de raiz pode exigir milhares de GPU durante longos períodos. Em contrapartida, os SLM, devido ao menor número de parâmetros, são mais acessíveis em termos de recursos computacionais. Modelos como o Mistral 7B podem ser treinados e executados em computadores locais com capacidades de GPU moderadas, embora o treino continue a exigir várias horas e múltiplas GPU.

**Enviesamento**

O enviesamento é um problema conhecido nos LLM, sobretudo devido à natureza dos dados de treino. Estes modelos recorrem frequentemente a dados brutos e disponíveis publicamente na Internet, que podem representar insuficientemente ou deturpar determinados grupos, introduzir rotulagem incorreta ou refletir enviesamentos linguísticos influenciados por dialetos, variações geográficas e regras gramaticais. Além disso, a complexidade das arquiteturas dos LLM pode, inadvertidamente, agravar o enviesamento, que poderá passar despercebido sem um ajuste fino cuidadoso. Por outro lado, como são treinados com conjuntos de dados mais restritos e específicos de cada domínio, os SLM são inerentemente menos suscetíveis a estes enviesamentos, embora não sejam imunes a eles.

**Inferência**

O tamanho reduzido dos SLM confere-lhes uma vantagem significativa em termos de velocidade de inferência, permitindo-lhes gerar resultados de forma eficiente em hardware local, sem necessidade de processamento paralelo extensivo. Em contrapartida, devido ao seu tamanho e complexidade, os LLM exigem frequentemente recursos computacionais paralelos substanciais para alcançar tempos de inferência aceitáveis. A presença de vários utilizadores em simultâneo abranda ainda mais os tempos de resposta dos LLM, especialmente quando são implementados em grande escala.

Em suma, embora tanto os LLM como os SLM partilhem uma base comum na aprendizagem automática, diferem significativamente no tamanho do modelo, nos requisitos de recursos, na compreensão contextual, na suscetibilidade ao enviesamento e na velocidade de inferência. Estas diferenças refletem a adequação de cada tipo de modelo a diferentes casos de utilização: os LLM são mais versáteis, mas exigem muitos recursos, enquanto os SLM oferecem maior eficiência em domínios específicos e menores exigências computacionais.

***Nota: Nesta lição, apresentaremos os SLM utilizando o Microsoft Phi-3 / 3.5 como exemplo.***

## Apresentação da família Phi-3 / Phi-3.5

A família Phi-3 / 3.5 destina-se principalmente a cenários de aplicação de texto, visão e agentes (MoE):

### Phi-3 / 3.5 Instruct

Principalmente para geração de texto, conclusão de conversas e extração de informações de conteúdo, entre outras tarefas.

**Phi-3-mini**

O modelo de linguagem de 3.8B está disponível no Microsoft Foundry, no Hugging Face e no Ollama. Os modelos Phi-3 superam significativamente modelos de linguagem de igual dimensão e de maior dimensão em benchmarks importantes (consulte os valores dos benchmarks abaixo; valores mais elevados são melhores). O Phi-3-mini supera modelos com o dobro do seu tamanho, enquanto o Phi-3-small e o Phi-3-medium superam modelos de maior dimensão, incluindo o GPT-3.5.

**Phi-3-small e medium**

Com apenas 7B parâmetros, o Phi-3-small supera o GPT-3.5T em vários benchmarks de linguagem, raciocínio, programação e matemática.

O Phi-3-medium, com 14B parâmetros, mantém esta tendência e supera o Gemini 1.0 Pro.

**Phi-3.5-mini**

Podemos considerá-lo uma versão melhorada do Phi-3-mini. Embora o número de parâmetros se mantenha inalterado, melhora o suporte a vários idiomas (suporta mais de 20 idiomas: árabe, chinês, checo, dinamarquês, neerlandês, inglês, finlandês, francês, alemão, hebraico, húngaro, italiano, japonês, coreano, norueguês, polaco, português, russo, espanhol, sueco, tailandês, turco e ucraniano) ​​e acrescenta um suporte mais robusto a contextos longos.

O Phi-3.5-mini, com 3.8B parâmetros, supera modelos de linguagem do mesmo tamanho e tem um desempenho comparável ao de modelos com o dobro do seu tamanho.

### Phi-3 / 3.5 Vision

Podemos considerar o modelo Instruct do Phi-3/3.5 como a capacidade de compreensão do Phi, e o Vision como aquilo que dá olhos ao Phi para compreender o mundo.


**Phi-3-Vision**

O Phi-3-vision, com apenas 4.2B parâmetros, mantém esta tendência e supera modelos de maior dimensão, como o Claude-3 Haiku e o Gemini 1.0 Pro V, em tarefas gerais de raciocínio visual, OCR e compreensão de tabelas e diagramas.


**Phi-3.5-Vision**

O Phi-3.5-Vision também é uma versão melhorada do Phi-3-Vision, acrescentando suporte para várias imagens. Pode considerá-lo uma melhoria da visão: não só consegue ver imagens, como também vídeos.

O Phi-3.5-vision supera modelos de maior dimensão, como o Claude-3.5 Sonnet e o Gemini 1.5 Flash, em tarefas de OCR e de compreensão de tabelas e gráficos, e tem um desempenho comparável em tarefas gerais de raciocínio sobre conhecimento visual. Suporta entradas de vários fotogramas, isto é, permite realizar raciocínios com várias imagens de entrada


### Phi-3.5-MoE

***A mistura de especialistas (MoE)*** permite pré-treinar modelos com muito menos recursos computacionais, o que significa que pode aumentar significativamente a escala do modelo ou do conjunto de dados com o mesmo orçamento computacional de um modelo denso. Em particular, um modelo MoE deverá alcançar a mesma qualidade que o seu equivalente denso muito mais rapidamente durante o pré-treino.

O Phi-3.5-MoE é composto por 16 módulos especialistas de 3.8B. Com apenas 6.6B parâmetros ativos, o Phi-3.5-MoE alcança um nível semelhante de raciocínio, compreensão da linguagem e matemática ao de modelos muito maiores

Podemos utilizar modelos da família Phi-3/3.5 em diferentes cenários. Ao contrário dos LLM, é possível implementar o Phi-3/3.5-mini ou o Phi-3/3.5-Vision em dispositivos periféricos.


## Como utilizar os modelos da família Phi-3/3.5

Esperamos utilizar o Phi-3/3.5 em diferentes cenários. A seguir, utilizaremos o Phi-3/3.5 com base em diferentes cenários.

![phi3](../../../translated_images/pt-PT/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferência através de APIs na nuvem

**Modelos do Microsoft Foundry**

> **Nota:** O GitHub Models foi descontinuado no final de julho de 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) é a substituição direta.

> **Nota:** Toda a família Phi-3/3.5 (variantes Instruct, Vision e MoE) foi retirada do catálogo do Microsoft Foundry Models em 2025-08-30. Utilize `Phi-4` (Instruct) ou `Phi-4-mini-instruct` em alternativa — os exemplos Phi-3/3.5 abaixo continuam a funcionar através do Hugging Face, Ollama, ONNX Runtime e NVIDIA NIM.

O Microsoft Foundry Models disponibiliza agora os sucessores Phi-4. Utilize `Phi-4` ou `Phi-4-mini-instruct` em vez dos modelos Phi-3/3.5 descontinuados ao seguir os exemplos de API na nuvem.

- Demonstração: Comparação dos resultados do Phi-3-mini e do Phi-3.5-mini em cenários em chinês

![phi3](../../../translated_images/pt-PT/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/pt-PT/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Se pretender utilizar modelos de visão (multimodais) na nuvem, utilize o `Phi-4-multimodal-instruct` atualmente disponível através do Microsoft Foundry, em vez dos modelos Phi-3/3.5 Vision descontinuados; para tarefas de texto, utilize `Phi-4` ou `Phi-4-mini-instruct`. O modelo Phi-3.5 MoE foi descontinuado no Microsoft Foundry, por isso utilize as outras opções descritas nesta lição (por exemplo, Hugging Face) se quiser experimentá-lo. Se estiver interessado, pode ler o Phi Cookbook para saber como chamar modelos Phi através do Microsoft Foundry [Clique nesta ligação](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Além do catálogo de modelos do Microsoft Foundry Models baseado na nuvem, também pode utilizar [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) para efetuar chamadas relacionadas. Pode visitar o NVIDIA NIM para efetuar chamadas à API da família Phi-3/3.5. O NVIDIA NIM (NVIDIA Inference Microservices) é um conjunto de microsserviços de inferência acelerada concebido para ajudar os programadores a implementar modelos de IA de forma eficiente em vários ambientes, incluindo nuvens, centros de dados e estações de trabalho.

Eis algumas das principais funcionalidades do NVIDIA NIM:

- **Facilidade de implementação:** O NIM permite implementar modelos de IA com um único comando, tornando simples a sua integração nos fluxos de trabalho existentes.
- **Desempenho otimizado:** Aproveita motores de inferência pré-otimizados da NVIDIA, como o TensorRT e o TensorRT-LLM, para garantir baixa latência e elevado débito.
- **Escalabilidade:** O NIM suporta escalabilidade automática no Kubernetes, permitindo-lhe gerir eficazmente cargas de trabalho variáveis.
- **Segurança e controlo:** As organizações podem manter o controlo sobre os seus dados e aplicações alojando os microsserviços NIM na sua própria infraestrutura gerida.
- **APIs padrão:** O NIM disponibiliza APIs padrão da indústria, facilitando a criação e integração de aplicações de IA, como chatbots, assistentes de IA e muito mais.

O NIM faz parte do NVIDIA AI Enterprise, que visa simplificar a implementação e operacionalização de modelos de IA, garantindo que são executados de forma eficiente em GPUs NVIDIA.

- Demonstração: Utilizar o NVIDIA NIM para chamar a Phi-3.5-Vision-API  [[Clique nesta ligação](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Executar Phi-3/3.5 localmente
A inferência no contexto do Phi-3, ou de qualquer modelo de linguagem como o GPT-3, refere-se ao processo de gerar respostas ou previsões com base na entrada que recebe. Quando fornece uma instrução ou pergunta ao Phi-3, este utiliza a sua rede neuronal treinada para inferir a resposta mais provável e relevante, analisando padrões e relações nos dados com que foi treinado.

**Hugging Face Transformer**
O Hugging Face Transformers é uma poderosa biblioteca concebida para o processamento de linguagem natural (PLN) e outras tarefas de aprendizagem automática. Eis alguns pontos essenciais sobre esta biblioteca:

1. **Modelos pré-treinados**: Disponibiliza milhares de modelos pré-treinados que podem ser utilizados em várias tarefas, como classificação de texto, reconhecimento de entidades nomeadas, resposta a perguntas, sumarização, tradução e geração de texto.

2. **Interoperabilidade de frameworks**: A biblioteca suporta várias frameworks de aprendizagem profunda, incluindo PyTorch, TensorFlow e JAX. Isto permite-lhe treinar um modelo numa framework e utilizá-lo noutra.

3. **Capacidades multimodais**: Além do PLN, o Hugging Face Transformers também suporta tarefas de visão por computador (por exemplo, classificação de imagens e deteção de objetos) e processamento de áudio (por exemplo, reconhecimento de voz e classificação de áudio).

4. **Facilidade de utilização**: A biblioteca disponibiliza APIs e ferramentas para transferir e ajustar modelos com facilidade, tornando-a acessível tanto a principiantes como a especialistas.

5. **Comunidade e recursos**: O Hugging Face tem uma comunidade ativa e documentação, tutoriais e guias abrangentes para ajudar os utilizadores a começar e a tirar o máximo partido da biblioteca.
[documentação oficial](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) ou o respetivo [repositório GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Este é o método mais utilizado, mas também requer aceleração por GPU. Afinal, cenários como Vision e MoE exigem muitos cálculos, que serão muito lentos numa CPU se os modelos não forem quantizados.


- Demonstração: Utilizar o Transformer para chamar o Phi-3.5-Instruct [Clique nesta ligação](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demonstração: Utilizar o Transformer para chamar o Phi-3.5-Vision [Clique nesta ligação](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demonstração: Utilizar o Transformer para chamar o Phi-3.5-MoE [Clique nesta ligação](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) é uma plataforma concebida para facilitar a execução local de modelos de linguagem de grande dimensão (LLMs) no seu computador. Suporta vários modelos, como Llama 3.1, Phi 3, Mistral e Gemma 2, entre outros. A plataforma simplifica o processo ao agrupar os pesos dos modelos, a configuração e os dados num único pacote, tornando mais fácil para os utilizadores personalizarem e criarem os seus próprios modelos. O Ollama está disponível para macOS, Linux e Windows. É uma excelente ferramenta se pretende experimentar ou implementar LLMs sem depender de serviços na nuvem. O Ollama é a forma mais direta: basta executar o seguinte comando.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) é o runtime offline e no dispositivo da Microsoft para executar modelos como o Phi inteiramente no seu próprio hardware — sem subscrição do Azure, chave de API ou ligação à rede. Seleciona automaticamente o melhor fornecedor de execução disponível (NPU, GPU ou CPU) e expõe um ponto final compatível com OpenAI, pelo que o código existente do `openai`/Azure AI Inference SDK pode apontar para ele com alterações mínimas. Consulte a [documentação do Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) para começar.

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Ou utilize diretamente o SDK em Python:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) é um acelerador multiplataforma de inferência e treino de aprendizagem automática. O ONNX Runtime for Generative AI (GENAI) é uma ferramenta poderosa que ajuda a executar modelos de IA generativa de forma eficiente em várias plataformas.

## O que é o ONNX Runtime?
O ONNX Runtime é um projeto de código aberto que permite a inferência de modelos de aprendizagem automática com elevado desempenho. Suporta modelos no formato Open Neural Network Exchange (ONNX), que é um padrão para representar modelos de aprendizagem automática. A inferência com o ONNX Runtime pode proporcionar experiências mais rápidas aos clientes e custos mais baixos, suportando modelos de frameworks de aprendizagem profunda como PyTorch e TensorFlow/Keras, bem como de bibliotecas clássicas de aprendizagem automática como scikit-learn, LightGBM, XGBoost, etc. O ONNX Runtime é compatível com diferentes tipos de hardware, controladores e sistemas operativos, e proporciona um desempenho ideal ao tirar partido dos aceleradores de hardware, quando aplicável, bem como de otimizações e transformações de grafos.

## O que é a IA generativa?
A IA generativa refere-se a sistemas de IA capazes de gerar novos conteúdos, como texto, imagens ou música, com base nos dados com que foram treinados. Alguns exemplos são modelos de linguagem como o GPT-3 e modelos de geração de imagens como o Stable Diffusion. A biblioteca ONNX Runtime for GenAI disponibiliza o ciclo de IA generativa para modelos ONNX, incluindo inferência com o ONNX Runtime, processamento de logits, pesquisa e amostragem, e gestão da cache KV.

## ONNX Runtime for GENAI
O ONNX Runtime for GENAI expande as capacidades do ONNX Runtime para suportar modelos de IA generativa. Eis algumas das suas principais funcionalidades:

- **Amplo suporte de plataformas:** Funciona em várias plataformas, incluindo Windows, Linux, macOS, Android e iOS.
- **Suporte de modelos:** Suporta muitos modelos populares de IA generativa, como LLaMA, GPT-Neo, BLOOM e outros.
- **Otimização do desempenho:** Inclui otimizações para diferentes aceleradores de hardware, como GPUs NVIDIA, GPUs AMD e mais2.
- **Facilidade de utilização:** Disponibiliza APIs para facilitar a integração em aplicações, permitindo gerar texto, imagens e outros conteúdos com o mínimo de código
- Os utilizadores podem chamar um método generate() de alto nível ou executar cada iteração do modelo num ciclo, gerando um token de cada vez e, opcionalmente, atualizando os parâmetros de geração durante o ciclo.
- O ONNX Runtime também suporta pesquisa gulosa e por feixe, bem como amostragem TopP e TopK para gerar sequências de tokens, e processamento de logits integrado, como penalizações por repetição. Também é possível adicionar facilmente pontuações personalizadas.

## Começar
Para começar a utilizar o ONNX Runtime for GENAI, pode seguir estes passos:

### Instalar o ONNX Runtime:
```Python
pip install onnxruntime
```
### Instalar as extensões de IA generativa:
```Python
pip install onnxruntime-genai
```

### Executar um modelo: Eis um exemplo simples em Python:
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
### Demonstração: Utilizar o ONNX Runtime GenAI para chamar o Phi-3.5-Vision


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

Para além dos métodos de referência do ONNX Runtime, Ollama e Foundry Local, também podemos concluir a referência de modelos quantizados com base nos métodos de referência de modelos disponibilizados por diferentes fabricantes. Por exemplo, a framework Apple MLX com Apple Metal, o Qualcomm QNN com NPU, o Intel OpenVINO com CPU/GPU, etc. Também pode encontrar mais conteúdos no [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Mais

Aprendemos os conceitos básicos da família Phi-3/3.5, mas, para aprender mais sobre SLMs, precisamos de mais conhecimentos. Pode encontrar as respostas no Phi-3 Cookbook. Se quiser saber mais, visite o [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->