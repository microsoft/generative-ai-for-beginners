# Introdução aos pequenos modelos de linguagem para IA generativa para iniciantes
A IA generativa é um campo fascinante da inteligência artificial que se concentra na criação de sistemas capazes de gerar conteúdo novo. Esse conteúdo pode variar de textos e imagens a músicas e até ambientes virtuais completos. Uma das aplicações mais empolgantes da IA generativa está no campo dos modelos de linguagem.

## O que são pequenos modelos de linguagem?

Um pequeno modelo de linguagem (SLM) representa uma variante reduzida de um grande modelo de linguagem (LLM), aproveitando muitos dos princípios arquitetônicos e técnicas dos LLMs, mas apresentando uma demanda computacional significativamente menor. 

Os SLMs são um subconjunto dos modelos de linguagem projetados para gerar textos semelhantes aos escritos por humanos. Ao contrário de suas contrapartes maiores, como o GPT-4, os SLMs são mais compactos e eficientes, o que os torna ideais para aplicações em que os recursos computacionais são limitados. Apesar do tamanho menor, eles ainda conseguem realizar várias tarefas. Normalmente, os SLMs são construídos por meio da compressão ou destilação de LLMs, com o objetivo de preservar uma parte substancial da funcionalidade e das capacidades linguísticas do modelo original. Essa redução no tamanho do modelo diminui a complexidade geral, tornando os SLMs mais eficientes tanto no uso de memória quanto nos requisitos computacionais. Apesar dessas otimizações, os SLMs ainda conseguem realizar uma ampla variedade de tarefas de processamento de linguagem natural (PLN) tais como:

- Geração de texto: criação de frases ou parágrafos coerentes e relevantes para o contexto.
- Conclusão de texto: previsão e conclusão de frases com base em um prompt fornecido.
- Tradução: conversão de texto de um idioma para outro.
- Resumo: condensação de textos longos em resumos mais curtos e fáceis de assimilar.

Embora com algumas concessões em desempenho ou profundidade de compreensão em comparação com suas contrapartes maiores. 

## Como funcionam os pequenos modelos de linguagem?
Os SLMs são treinados com grandes quantidades de dados de texto. Durante o treinamento, eles aprendem os padrões e as estruturas da linguagem, o que lhes permite gerar textos gramaticalmente corretos e adequados ao contexto. O processo de treinamento envolve:

- Coleta de dados: reunir grandes conjuntos de dados de texto de várias fontes.
- Pré-processamento: limpar e organizar os dados para prepará-los para o treinamento.
- Treinamento: usar algoritmos de aprendizado de máquina para ensinar o modelo a entender e gerar textos.
- Ajuste fino: ajustar o modelo para melhorar seu desempenho em tarefas específicas.

O desenvolvimento de SLMs acompanha a crescente necessidade de modelos que possam ser implantados em ambientes com recursos limitados, como dispositivos móveis ou plataformas de computação de borda, nos quais LLMs em escala completa podem ser inviáveis devido à alta demanda por recursos. Ao priorizar a eficiência, os SLMs equilibram desempenho e acessibilidade, permitindo uma aplicação mais ampla em vários domínios.

![slm](../../../translated_images/pt-BR/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Objetivos de aprendizagem

Nesta lição, esperamos apresentar os conhecimentos sobre SLMs e combiná-los com o Microsoft Phi-3 para explorar diferentes cenários de conteúdo textual, visão e MoE.

Ao final desta lição, você deverá conseguir responder às seguintes perguntas:

- O que é SLM?
- Qual é a diferença entre SLM e LLM?
- O que é a família Microsoft Phi-3/3.5?
- Como executar inferência com a família Microsoft Phi-3/3.5?

Pronto? Vamos começar. As comparações do Phi-3/3.5 abaixo continuam sendo os
objetivos de aprendizagem da lição. O [diagnóstico de texto do Foundry Local](#foundry-local-text-diagnostic)
verifica um modelo Phi em cache separado; ele não conclui os exercícios de visão nem os de
mistura de especialistas.

## As diferenças entre grandes modelos de linguagem (LLMs) e pequenos modelos de linguagem (SLMs)

Tanto os LLMs quanto os SLMs se baseiam nos princípios fundamentais do aprendizado de máquina probabilístico e seguem abordagens semelhantes no projeto de arquitetura, nas metodologias de treinamento, nos processos de geração de dados e nas técnicas de avaliação de modelos. No entanto, diversos fatores importantes diferenciam esses dois tipos de modelo.

## Aplicações de pequenos modelos de linguagem

Os SLMs têm uma ampla variedade de aplicações, incluindo:

- Chatbots: oferecem suporte ao cliente e interagem com usuários de maneira conversacional.
- Criação de conteúdo: ajudam escritores gerando ideias ou até mesmo elaborando artigos completos.
- Educação: ajudam estudantes com trabalhos de redação ou no aprendizado de novos idiomas.
- Acessibilidade: criam ferramentas para pessoas com deficiência, como sistemas de conversão de texto em fala.

**Tamanho**
  
Uma diferença fundamental entre LLMs e SLMs está na escala dos modelos. LLMs, como o ChatGPT (GPT-4), podem conter aproximadamente 1,76 trilhão de parâmetros, enquanto SLMs de código aberto, como o Mistral 7B, são projetados com muito menos parâmetros — aproximadamente 7 bilhões. Essa disparidade se deve principalmente às diferenças na arquitetura dos modelos e nos processos de treinamento. Por exemplo, o ChatGPT emprega um mecanismo de autoatenção em uma estrutura de codificador-decodificador, enquanto o Mistral 7B usa atenção de janela deslizante, o que permite um treinamento mais eficiente em um modelo somente decodificador. Essa variação arquitetônica tem implicações profundas na complexidade e no desempenho desses modelos.

**Compreensão**

Em geral, os SLMs são otimizados para ter bom desempenho em domínios específicos, o que os torna altamente especializados, mas potencialmente limita sua capacidade de oferecer uma compreensão contextual ampla em vários campos do conhecimento. Em contrapartida, os LLMs buscam simular a inteligência humana em um nível mais abrangente. Treinados com conjuntos de dados vastos e diversificados, os LLMs são projetados para ter bom desempenho em vários domínios, oferecendo maior versatilidade e adaptabilidade. Consequentemente, os LLMs são mais adequados a uma variedade maior de tarefas posteriores, como processamento de linguagem natural e programação.

**Computação**

O treinamento e a implantação de LLMs são processos que consomem muitos recursos e geralmente exigem uma infraestrutura computacional significativa, incluindo grandes clusters de GPUs. Por exemplo, treinar do zero um modelo como o ChatGPT pode exigir milhares de GPUs por períodos prolongados. Em contrapartida, os SLMs, com suas quantidades menores de parâmetros, são mais acessíveis em termos de recursos computacionais. Modelos como o Mistral 7B podem ser treinados e executados em máquinas locais equipadas com GPUs de capacidade moderada, embora o treinamento ainda exija várias horas em diversas GPUs.

**Viés**

O viés é um problema conhecido nos LLMs, principalmente devido à natureza dos dados de treinamento. Esses modelos costumam depender de dados brutos disponíveis publicamente na internet, que podem representar certos grupos de forma insuficiente ou incorreta, introduzir rotulagem errônea ou refletir vieses linguísticos influenciados por dialetos, variações geográficas e regras gramaticais. Além disso, a complexidade das arquiteturas dos LLMs pode agravar o viés inadvertidamente, que talvez passe despercebido sem um ajuste fino cuidadoso. Por outro lado, como são treinados com conjuntos de dados mais restritos e específicos de cada domínio, os SLMs são inerentemente menos suscetíveis a esses vieses, embora não estejam imunes a eles.

**Inferência**

O tamanho reduzido dos SLMs lhes confere uma vantagem significativa em termos de velocidade de inferência, permitindo que gerem resultados com eficiência em hardware local, sem a necessidade de processamento paralelo extensivo. Em contrapartida, devido ao tamanho e à complexidade, os LLMs geralmente exigem recursos computacionais paralelos substanciais para alcançar tempos de inferência aceitáveis. A presença de vários usuários simultâneos também torna as respostas dos LLMs mais lentas, especialmente quando implantados em escala.

Em resumo, embora LLMs e SLMs compartilhem uma base fundamental de aprendizado de máquina, eles diferem significativamente em tamanho do modelo, requisitos de recursos, compreensão contextual, suscetibilidade a vieses e velocidade de inferência. Essas diferenças refletem sua adequação a diferentes casos de uso: os LLMs são mais versáteis, mas consomem mais recursos, enquanto os SLMs oferecem eficiência mais específica por domínio, com menor demanda computacional.

***Observação: nesta lição, apresentaremos SLMs usando o Microsoft Phi-3 / 3.5 como exemplo.***

## Apresentação do Phi-3 / Família Phi-3.5

A família Phi-3 / 3.5 tem como foco principal cenários de aplicação de texto, visão e agentes (MoE) :

### Phi-3 / 3.5 Instruct

Principalmente para geração de texto, conclusão de conversas, extração de informações de conteúdo etc.

**Phi-3-mini**

O modelo de linguagem de 3,8B foi oferecido no Microsoft Foundry e distribuído pelo Hugging Face e pelo Ollama. A oferta hospedada pela Microsoft foi descontinuada; os pesos para download e os ambientes de execução locais precisam ser verificados separadamente. Os modelos Phi-3 superam significativamente modelos de linguagem de tamanho igual ou maior em benchmarks importantes (consulte abaixo os resultados dos benchmarks; números maiores são melhores). O Phi-3-mini supera modelos com o dobro do seu tamanho, enquanto o Phi-3-small e o Phi-3-medium superam modelos maiores, incluindo o GPT-3.5.

**Phi-3-small e medium**

Com apenas 7B parâmetros, o Phi-3-small supera o GPT-3.5T em diversos benchmarks de linguagem, raciocínio, programação e matemática.

O Phi-3-medium, com 14B parâmetros, segue essa tendência e supera o Gemini 1.0 Pro.

**Phi-3.5-mini**

Podemos considerá-lo uma atualização do Phi-3-mini. Embora a quantidade de parâmetros permaneça igual, ele aprimora a capacidade de oferecer suporte a vários idiomas (oferece suporte a mais de 20 idiomas: árabe, chinês, tcheco, dinamarquês, neerlandês, inglês, finlandês, francês, alemão, hebraico, húngaro, italiano, japonês, coreano, norueguês, polonês, português, russo, espanhol, sueco, tailandês, turco e ucraniano) ​​e acrescenta suporte aprimorado a contextos longos.

O Phi-3.5-mini, com 3,8B parâmetros, supera modelos de linguagem do mesmo tamanho e se equipara a modelos com o dobro do seu tamanho.

### Phi-3 / 3.5 Vision

Podemos pensar no modelo Instruct do Phi-3/3.5 como a capacidade de compreensão do Phi, enquanto o Vision é o que dá olhos ao Phi para entender o mundo.


**Phi-3-Vision**

O Phi-3-vision, com apenas 4,2B parâmetros, segue essa tendência e supera modelos maiores, como Claude-3 Haiku e Gemini 1.0 Pro V, em tarefas gerais de raciocínio visual, OCR e compreensão de tabelas e diagramas.


**Phi-3.5-Vision**

O Phi-3.5-Vision também é uma atualização do Phi-3-Vision, com suporte adicionado para várias imagens. Você pode pensar nele como um aprimoramento de visão: além de ver imagens, ele também consegue ver vídeos.

O Phi-3.5-vision supera modelos maiores, como Claude-3.5 Sonnet e Gemini 1.5 Flash, em tarefas de OCR e compreensão de tabelas e gráficos, e se equipara a eles em tarefas gerais de raciocínio sobre conhecimento visual. Oferece suporte a entradas com vários quadros, ou seja, realiza raciocínio com base em várias imagens de entrada


### Phi-3.5-MoE

***Mistura de especialistas(MoE)*** permite que os modelos sejam pré-treinados com muito menos computação, o que significa que você pode aumentar drasticamente o tamanho do modelo ou do conjunto de dados com o mesmo orçamento computacional de um modelo denso. Em particular, um modelo MoE deve alcançar a mesma qualidade que sua contraparte densa muito mais rapidamente durante o pré-treinamento.

O Phi-3.5-MoE é composto por módulos especialistas 16x3.8B. Com apenas 6,6B parâmetros ativos, o Phi-3.5-MoE alcança níveis semelhantes de raciocínio, compreensão de linguagem e matemática aos de modelos muito maiores

Podemos usar o modelo da família Phi-3/3.5 com base em diferentes cenários. Ao contrário dos LLMs, você pode implantar o Phi-3/3.5-mini ou o Phi-3/3.5-Vision em dispositivos de borda.


## Como usar os modelos da família/Phi-3.5

Esperamos usar o Phi-3/3.5 em diferentes cenários. A seguir, usaremos o Phi-3/3.5 em diferentes cenários.

![phi3](../../../translated_images/pt-BR/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferência por meio de APIs na nuvem

**Modelos do Microsoft Foundry**

> **Observação:** O GitHub Models foi descontinuado no final de julho de 2026. [Os modelos do Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) são a substituição direta.

> **Impedimento de ciclo de vida (verificado em 11 de dezembro de 2026):** As ofertas hospedadas do Phi-3/3.5 foram descontinuadas no Microsoft Foundry. As ofertas hospedadas do Phi-4, seus sucessores, serão descontinuadas em **17 de janeiro de 2027**, e, portanto, não atendem à data limite de revisão do curso, em **11 de junho de 2027** . Não as provisione como substitutas por seis meses. Consulte a [análise do ciclo de vida do provedor](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

As comparações abaixo mostram os cenários didáticos originais, não uma recomendação de implantação
atual. Os pesos para download, os ambientes de execução locais e a hospedagem de terceiros
têm licenças e políticas de suporte distintas; nenhum deles é certificado pela
data de descontinuação de uma oferta hospedada pela Microsoft.

- Demonstração: comparação dos efeitos do Phi-3-mini e do Phi-3.5-mini em cenários em chinês

![phi3](../../../translated_images/pt-BR/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/pt-BR/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Os exercícios de texto, visão e MoE na nuvem continuam bloqueados até que um método de hospedagem do Phi com suporte
seja verificado para o período de aprendizagem necessário. Um modelo somente de texto
não pode substituir um modelo de visão, e a inferência com um modelo denso não demonstra
MoE. O [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
oferece contexto sobre a implementação, mas seus exemplos também precisam das verificações de ciclo de vida
e de recursos mencionadas acima.


**NVIDIA NIM**

Além do catálogo de modelos do Microsoft Foundry baseado na nuvem, você também pode usar [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) para realizar chamadas relacionadas. Você pode acessar o NVIDIA NIM para fazer as chamadas de API da família Phi-3/3.5. O NVIDIA NIM (NVIDIA Inference Microservices) é um conjunto de microsserviços de inferência acelerada, projetados para ajudar desenvolvedores a implantar modelos de IA com eficiência em vários ambientes, incluindo nuvens, data centers e estações de trabalho.

Aqui estão alguns dos principais recursos do NVIDIA NIM:

- **Facilidade de implantação:** O NIM permite implantar modelos de IA com um único comando, facilitando sua integração aos fluxos de trabalho existentes.
- **Desempenho otimizado:** Ele aproveita mecanismos de inferência pré-otimizados da NVIDIA, como TensorRT e TensorRT-LLM, para garantir baixa latência e alto throughput.
- **Escalabilidade:** O NIM oferece suporte ao escalonamento automático no Kubernetes, permitindo lidar com eficiência com cargas de trabalho variáveis.
- **Segurança e controle:** As organizações podem manter o controle sobre seus dados e aplicações hospedando os microsserviços do NIM em sua própria infraestrutura gerenciada.
- **APIs padrão:** O NIM oferece APIs padrão do setor, facilitando a criação e a integração de aplicações de IA, como chatbots, assistentes de IA e muito mais.

O NIM faz parte do NVIDIA AI Enterprise, que visa simplificar a implantação e a operacionalização de modelos de IA, garantindo que eles sejam executados com eficiência em GPUs NVIDIA.

- Demonstração: usando o NVIDIA NIM para chamar o Phi-3.5-Vision-API  [[Clique neste link](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Executando o Phi-3/3.5 localmente
Inferência, em relação ao Phi-3 ou a qualquer modelo de linguagem como o GPT-3, refere-se ao processo de gerar respostas ou previsões com base nas entradas recebidas. Quando você fornece um prompt ou uma pergunta ao Phi-3, ele usa sua rede neural treinada para inferir a resposta mais provável e relevante, analisando padrões e relações nos dados usados em seu treinamento.

**Hugging Face Transformers**
Hugging Face Transformers é uma biblioteca poderosa desenvolvida para processamento de linguagem natural (PLN) e outras tarefas de aprendizado de máquina. Confira alguns pontos importantes sobre ela:

1. **Modelos pré-treinados**: A biblioteca oferece milhares de modelos pré-treinados que podem ser usados em diversas tarefas, como classificação de texto, reconhecimento de entidades nomeadas, resposta a perguntas, sumarização, tradução e geração de texto.

2. **Interoperabilidade entre frameworks**: A biblioteca oferece suporte a vários frameworks de deep learning, incluindo PyTorch, TensorFlow e JAX. Isso permite treinar um modelo em um framework e usá-lo em outro.

3. **Recursos multimodais**: Além de PLN, o Hugging Face Transformers também oferece suporte a tarefas de visão computacional (por exemplo, classificação de imagens e detecção de objetos) e processamento de áudio (por exemplo, reconhecimento de fala e classificação de áudio).

4. **Facilidade de uso**: A biblioteca oferece APIs e ferramentas para baixar e ajustar modelos com facilidade, tornando-a acessível tanto para iniciantes quanto para especialistas.

5. **Comunidade e recursos**: O Hugging Face tem uma comunidade ativa e documentação, tutoriais e guias abrangentes para ajudar os usuários a começar e aproveitar ao máximo a biblioteca.
[documentação oficial](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) ou o [repositório do GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Este é o método mais usado, mas também exige aceleração por GPU. Afinal, cenários como Visão e MoE exigem muitos cálculos, que serão muito lentos na CPU se não forem quantizados.


- Demonstração: usando o Transformer para chamar o Phi-3.5-Instruct [Clique neste link](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demonstração: usando o Transformer para chamar o Phi-3.5-Vision [Clique neste link](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demonstração: usando o Transformer para chamar o Phi-3.5-MoE [Clique neste link](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) é uma plataforma desenvolvida para facilitar a execução de grandes modelos de linguagem (LLMs) localmente em sua máquina. Ela oferece suporte a vários modelos, como Llama 3.1, Phi 3, Mistral e Gemma 2, entre outros. A plataforma simplifica o processo agrupando os pesos do modelo, a configuração e os dados em um único pacote, tornando mais fácil para os usuários personalizar e criar seus próprios modelos. O Ollama está disponível para macOS, Linux e Windows. É uma ótima ferramenta para quem quer experimentar ou implantar LLMs sem depender de serviços em nuvem. O Ollama é a maneira mais direta: basta executar o seguinte comando.


```bash

ollama run phi3.5

```

### Diagnóstico de texto do Foundry Local

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) executa
inferência no seu próprio hardware, sem assinatura de nuvem nem chave de API de modelo.
A instalação inicial, os downloads de modelos e os downloads de provedores de execução exigem
uma conexão de rede e espaço em disco suficiente. Um **provedor de execução** é o
componente de runtime que executa o modelo em uma CPU, GPU ou NPU.

Este diagnóstico opcional foi verificado com a CLI **0.14.0** e a variante de CPU
em cache **`Phi-4-mini-instruct-generic-cpu:5`**. As solicitações da CLI e do SDK OpenAI
retornaram texto. A [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
e a [API REST](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
estão em prévia: a documentação permite alterações incompatíveis sem aviso prévio.
**O período de suporte de seis meses não foi verificado.** Considere isto um diagnóstico de texto atual
e não a conclusão desta lição nem um substituto para os laboratórios em nuvem.

Instale o runtime usando o [guia de configuração do Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Execute o seguinte na sua máquina nativa, não dentro do Codespaces nem de um contêiner
de desenvolvimento. Na CLI 0.14.0, inspecione o servidor existente e o modelo selecionado:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Se nenhum servidor estiver em execução, inicie-o com `foundry server start`. Se o modelo selecionado
não estiver em cache, primeiro verifique a licença, o tamanho do download e o hardware
compatível. O download é uma operação separada e explícita:

```shell
foundry model download phi-4-mini
```

Depois que o modelo estiver em cache, experimente uma solicitação curta. Isso verifica a geração, não a
precisão do modelo nem seu período de suporte:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Em seguida, use o ambiente Python do curso com o pacote `openai` instalado.
Na raiz do repositório, execute o [diagnóstico em Python](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

O script lê o endereço de loopback atual do servidor e o ID real do modelo
selecionado pela CLI. Ele não baixa um modelo, não inicia um servidor nem usa credenciais de nuvem.
A porta pode mudar entre as execuções, então não copie um endereço antigo.
Se o modelo selecionado não estiver em cache ou o servidor não estiver pronto, o script será interrompido com uma
explicação.

O Foundry Local usa `/v1/chat/completions` aqui, não a rota de nuvem
`/openai/v1/responses` . A chave de preenchimento é necessária apenas para a interface do cliente OpenAI; ela não é um segredo do Azure. Apenas substituir o endpoint
não permite adaptar o histórico de Responses do curso, embeddings, imagens, agentes hospedados ou exercícios de
ajuste fino. Nenhum exercício local de visão, MoE ou execução de ferramentas foi
validado neste diagnóstico.
neste diagnóstico.

**ONNX Runtime para GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) é um acelerador multiplataforma de aprendizado de máquina para inferência e treinamento. O ONNX Runtime para IA generativa (GENAI) é uma ferramenta poderosa que ajuda a executar modelos de IA generativa com eficiência em várias plataformas. 

## O que é o ONNX Runtime?
O ONNX Runtime é um projeto de código aberto que permite inferência de alto desempenho de modelos de aprendizado de máquina. Ele oferece suporte a modelos no formato Open Neural Network Exchange (ONNX) , que é um padrão para representar modelos de aprendizado de máquina. A inferência com ONNX Runtime pode proporcionar experiências mais rápidas para os clientes e reduzir custos, oferecendo suporte a modelos de frameworks de deep learning, como PyTorch e TensorFlow,/Keras, além de bibliotecas clássicas de aprendizado de máquina, como scikit-learn, LightGBM, XGBoost etc. O ONNX Runtime é compatível com diferentes hardwares, drivers e sistemas operacionais e oferece desempenho ideal ao aproveitar aceleradores de hardware quando aplicável, além de otimizações e transformações de grafos.

## O que é IA generativa?
IA generativa refere-se a sistemas de IA capazes de gerar novos conteúdos, como textos, imagens ou músicas, com base nos dados usados em seu treinamento. Alguns exemplos são modelos de linguagem como GPT-3 e modelos de geração de imagens como Stable Diffusion. A biblioteca ONNX Runtime para GenAI fornece o ciclo de IA generativa para modelos ONNX, incluindo inferência com ONNX Runtime, processamento de logits, busca e amostragem, além do gerenciamento do cache KV.

## ONNX Runtime para GENAI
O ONNX Runtime para GENAI amplia os recursos do ONNX Runtime para oferecer suporte a modelos de IA generativa. Confira alguns recursos importantes:

- **Amplo suporte a plataformas:** Ele funciona em várias plataformas, incluindo Windows, Linux, macOS, Android e iOS.
- **Suporte a modelos:** Ele oferece suporte a muitos modelos populares de IA generativa, como LLaMA, GPT-Neo, BLOOM e outros.
- **Otimização de desempenho:** Ele inclui otimizações para diferentes aceleradores de hardware, como GPUs NVIDIA, GPUs AMD e outros2.
- **Facilidade de uso:** Ele oferece APIs para facilitar a integração a aplicações, permitindo gerar textos, imagens e outros conteúdos com o mínimo de código.
- Os usuários podem chamar generate em alto nível() como método, ou executar cada iteração do modelo em um loop, gerando um token por vez e, opcionalmente, atualizando os parâmetros de geração dentro do loop.
- O ONNX Runtime também oferece suporte a busca gulosa/e busca em feixe, além de amostragem TopP e TopK para gerar sequências de tokens e processamento de logits integrado, como penalidades por repetição. Também é fácil adicionar pontuações personalizadas.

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

### Execute um modelo: veja um exemplo simples em Python:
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
### Demonstração: usando o ONNX Runtime GenAI para chamar o Phi-3.5-Vision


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

Além dos métodos de referência ONNX Runtime, Ollama e Foundry Local, também podemos concluir a referência de modelos quantizados com base nos métodos de referência de modelos fornecidos por diferentes fabricantes, como o framework Apple MLX com Apple Metal, Qualcomm QNN com NPU e Intel OpenVINO com CPU/e GPU, entre outros. Você também pode encontrar mais conteúdo no [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Mais

Aprendemos os conceitos básicos da família Phi-3/3.5, mas, para aprender mais sobre SLMs, precisamos de mais conhecimento. Você pode encontrar as respostas no Phi-3 Cookbook. Para saber mais, acesse o [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->