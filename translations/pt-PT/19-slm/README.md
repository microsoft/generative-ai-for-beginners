# Introdução aos pequenos modelos de linguagem para IA generativa para principiantes
A IA generativa é um campo fascinante da inteligência artificial que se centra na criação de sistemas capazes de gerar novos conteúdos. Estes conteúdos podem ir de texto e imagens a música e até ambientes virtuais completos. Uma das aplicações mais interessantes da IA generativa encontra-se no domínio dos modelos de linguagem.

## O que são pequenos modelos de linguagem?

Um pequeno modelo de linguagem (SLM) representa uma variante reduzida de um grande modelo de linguagem (LLM), que tira partido de muitos dos princípios arquitetónicos e técnicas dos LLM, mas apresenta uma pegada computacional significativamente menor. 

Os SLM são um subconjunto dos modelos de linguagem concebidos para gerar texto semelhante ao escrito por humanos. Ao contrário dos seus homólogos de maior dimensão, como o GPT-4, os SLM são mais compactos e eficientes, o que os torna ideais para aplicações em que os recursos computacionais são limitados. Apesar da sua dimensão mais reduzida, conseguem executar uma variedade de tarefas. Normalmente, os SLM são criados através da compressão ou destilação de LLM, com o objetivo de conservar uma parte substancial da funcionalidade e das capacidades linguísticas do modelo original. Esta redução da dimensão do modelo diminui a complexidade geral, tornando os SLM mais eficientes tanto em termos de utilização de memória como de requisitos computacionais. Apesar destas otimizações, os SLM conseguem ainda executar uma vasta gama de tarefas de processamento de linguagem natural (PLN) tais como:

- Geração de texto: criação de frases ou parágrafos coerentes e relevantes para o contexto.
- Conclusão de texto: previsão e conclusão de frases com base num pedido fornecido.
- Tradução: conversão de texto de um idioma para outro.
- Resumo: condensação de textos longos em resumos mais curtos e fáceis de assimilar.

Embora com algumas cedências em termos de desempenho ou profundidade de compreensão, quando comparados com os seus homólogos de maior dimensão. 

## Como funcionam os pequenos modelos de linguagem?
Os SLM são treinados com grandes quantidades de dados de texto. Durante o treino, aprendem os padrões e as estruturas da linguagem, o que lhes permite gerar texto gramaticalmente correto e adequado ao contexto. O processo de treino inclui:

- Recolha de dados: recolha de grandes conjuntos de dados de texto de várias fontes.
- Pré-processamento: limpeza e organização dos dados para os tornar adequados ao treino.
- Treino: utilização de algoritmos de aprendizagem automática para ensinar o modelo a compreender e gerar texto.
- Ajuste fino: ajuste do modelo para melhorar o seu desempenho em tarefas específicas.

O desenvolvimento dos SLM responde à necessidade crescente de modelos que possam ser implementados em ambientes com recursos limitados, como dispositivos móveis ou plataformas de computação periférica, onde os LLM de escala completa podem ser impraticáveis devido às elevadas exigências de recursos. Ao privilegiarem a eficiência, os SLM equilibram o desempenho e a acessibilidade, permitindo uma aplicação mais ampla em vários domínios.

![slm](../../../translated_images/pt-PT/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Objetivos de aprendizagem

Nesta lição, esperamos apresentar os conhecimentos sobre SLM e combiná-los com o Microsoft Phi-3 para explorar diferentes cenários de texto, visão e MoE.

No final desta lição, deverá conseguir responder às seguintes perguntas:

- O que é um SLM?
- Qual é a diferença entre um SLM e um LLM?
- O que é a família Microsoft Phi-3/3.5?
- Como executar a inferência com a família Microsoft Phi-3/3.5?

Preparado? Vamos começar. As comparações do Phi-3/3.5 abaixo continuam a ser os objetivos de aprendizagem da lição.
O [diagnóstico de texto do Foundry Local](#foundry-local-text-diagnostic)
verifica um modelo Phi em cache separado; não conclui os exercícios de visão nem os de
mistura de especialistas.

## As diferenças entre grandes modelos de linguagem (LLM) e pequenos modelos de linguagem (SLM)

Tanto os LLM como os SLM assentam em princípios fundamentais da aprendizagem automática probabilística, seguindo abordagens semelhantes na conceção da arquitetura, nas metodologias de treino, nos processos de geração de dados e nas técnicas de avaliação dos modelos. No entanto, vários fatores importantes distinguem estes dois tipos de modelos.

## Aplicações dos pequenos modelos de linguagem

Os SLM têm uma vasta gama de aplicações, incluindo:

- Chatbots: prestação de apoio ao cliente e interação conversacional com os utilizadores.
- Criação de conteúdos: assistência a escritores através da geração de ideias ou até da elaboração de artigos completos.
- Educação: apoio aos alunos na realização de trabalhos escritos ou na aprendizagem de novos idiomas.
- Acessibilidade: criação de ferramentas para pessoas com deficiência, como sistemas de conversão de texto em voz.

**Dimensão**
  
Uma das principais diferenças entre LLM e SLM reside na escala dos modelos. Os LLM, como o ChatGPT (GPT-4), podem incluir cerca de 1,76 biliões de parâmetros, enquanto os SLM de código aberto, como o Mistral 7B, são concebidos com muito menos parâmetros — aproximadamente 7 mil milhões. Esta disparidade deve-se sobretudo às diferenças na arquitetura dos modelos e nos processos de treino. Por exemplo, o ChatGPT utiliza um mecanismo de autoatenção numa arquitetura codificador-descodificador, enquanto o Mistral 7B usa atenção com janela deslizante, o que permite um treino mais eficiente num modelo apenas com descodificador. Esta diferença arquitetónica tem implicações profundas na complexidade e no desempenho destes modelos.

**Compreensão**

Os SLM são normalmente otimizados para o desempenho em domínios específicos, o que os torna altamente especializados, mas potencialmente limitados na capacidade de proporcionar uma compreensão contextual abrangente em várias áreas do conhecimento. Em contrapartida, os LLM procuram simular a inteligência humana de forma mais abrangente. Treinados com conjuntos de dados vastos e diversificados, os LLM são concebidos para apresentar bons resultados em vários domínios, oferecendo maior versatilidade e adaptabilidade. Consequentemente, os LLM são mais adequados a uma gama mais ampla de tarefas subsequentes, como o processamento de linguagem natural e a programação.

**Computação**

O treino e a implementação de LLM são processos que consomem muitos recursos e exigem frequentemente uma infraestrutura computacional significativa, incluindo grandes clusters de GPU. Por exemplo, treinar um modelo como o ChatGPT de raiz pode exigir milhares de GPU durante períodos prolongados. Em contrapartida, os SLM, com os seus menores números de parâmetros, são mais acessíveis em termos de recursos computacionais. Modelos como o Mistral 7B podem ser treinados e executados em computadores locais com capacidades de GPU moderadas, embora o treino continue a exigir várias horas e várias GPU.

**Enviesamento**

O enviesamento é um problema conhecido nos LLM, sobretudo devido à natureza dos dados de treino. Estes modelos recorrem frequentemente a dados brutos e disponíveis publicamente na Internet, que podem representar insuficientemente ou de forma incorreta certos grupos, introduzir rotulagem errada ou refletir enviesamentos linguísticos influenciados por dialetos, variações geográficas e regras gramaticais. Além disso, a complexidade das arquiteturas dos LLM pode agravar inadvertidamente o enviesamento, que pode passar despercebido sem um ajuste fino cuidadoso. Por outro lado, como são treinados com conjuntos de dados mais restritos e específicos de um domínio, os SLM são inerentemente menos suscetíveis a esses enviesamentos, embora não sejam imunes a eles.

**Inferência**

A dimensão reduzida dos SLM proporciona-lhes uma vantagem significativa em termos de velocidade de inferência, permitindo-lhes gerar resultados de forma eficiente em hardware local sem necessidade de processamento paralelo extensivo. Em contrapartida, devido à sua dimensão e complexidade, os LLM exigem frequentemente recursos computacionais paralelos consideráveis para alcançar tempos de inferência aceitáveis. A presença de vários utilizadores em simultâneo abranda ainda mais os tempos de resposta dos LLM, sobretudo quando são implementados em grande escala.

Em suma, embora os LLM e os SLM partilhem os mesmos fundamentos de aprendizagem automática, diferem significativamente quanto à dimensão dos modelos, aos requisitos de recursos, à compreensão contextual, à suscetibilidade ao enviesamento e à velocidade de inferência. Estas diferenças refletem a adequação de cada tipo a diferentes casos de utilização: os LLM são mais versáteis, mas consomem muitos recursos, enquanto os SLM oferecem eficiência mais específica do domínio e exigem menos recursos computacionais.

***Nota: nesta lição, apresentaremos os SLM usando o Microsoft Phi-3 / 3.5 como exemplo.***

## Apresentação do Phi-3 / Família Phi-3.5

A família Phi-3 / 3.5 destina-se sobretudo a cenários de aplicação de texto, visão e agentes (MoE) :

### Phi-3 / 3.5 Instruct

Destina-se sobretudo à geração de texto, conclusão de conversas, extração de informações de conteúdos, etc.

**Phi-3-mini**

O modelo de linguagem de 3,8B foi disponibilizado no Microsoft Foundry e distribuído através do Hugging Face e do Ollama. A oferta alojada pela Microsoft foi entretanto descontinuada; a disponibilidade de pesos transferíveis e ambientes de execução locais tem de ser verificada separadamente. Os modelos Phi-3 superam significativamente modelos de linguagem de dimensão igual ou superior em benchmarks importantes (consulte abaixo os valores dos benchmarks; valores mais elevados são melhores). O Phi-3-mini supera modelos com o dobro da sua dimensão, enquanto o Phi-3-small e o Phi-3-medium superam modelos maiores, incluindo o GPT-3.5.

**Phi-3-small e medium**

Com apenas 7B parâmetros, o Phi-3-small supera o GPT-3.5T em vários benchmarks de linguagem, raciocínio, programação e matemática.

O Phi-3-medium, com 14B parâmetros, mantém esta tendência e supera o Gemini 1.0 Pro.

**Phi-3.5-mini**

Podemos considerá-lo uma atualização do Phi-3-mini. Embora o número de parâmetros se mantenha inalterado, melhora a capacidade de suportar vários idiomas (suporta mais de 20 idiomas: árabe, chinês, checo, dinamarquês, neerlandês, inglês, finlandês, francês, alemão, hebraico, húngaro, italiano, japonês, coreano, norueguês, polaco, português, russo, espanhol, sueco, tailandês, turco e ucraniano) ​​e acrescenta um suporte mais robusto para contextos longos.

O Phi-3.5-mini, com 3,8B parâmetros, supera modelos de linguagem da mesma dimensão e iguala o desempenho de modelos com o dobro da sua dimensão.

### Phi-3 / 3.5 Vision

Podemos considerar o modelo Instruct do Phi-3/3.5 como a capacidade de compreensão do Phi; o Vision é o que dá ao Phi olhos para compreender o mundo.


**Phi-3-Vision**

O Phi-3-vision, com apenas 4,2B parâmetros, mantém esta tendência e supera modelos maiores, como o Claude-3 Haiku e o Gemini 1.0 Pro V, em tarefas gerais de raciocínio visual, OCR e compreensão de tabelas e diagramas.


**Phi-3.5-Vision**

O Phi-3.5-Vision também é uma atualização do Phi-3-Vision, acrescentando suporte para várias imagens. Pode pensar-se nele como uma melhoria da visão: permite não só ver imagens, mas também vídeos.

O Phi-3.5-vision supera modelos maiores, como o Claude-3.5 Sonnet e o Gemini 1.5 Flash, em tarefas de OCR e compreensão de tabelas e gráficos, e iguala-os em tarefas gerais de raciocínio sobre conhecimentos visuais. Suporta a entrada de vários fotogramas, ou seja, permite raciocinar sobre várias imagens de entrada


### Phi-3.5-MoE

***Mistura de especialistas(MoE)*** permite pré-treinar modelos com muito menos recursos computacionais, o que significa que é possível aumentar significativamente a dimensão do modelo ou do conjunto de dados com o mesmo orçamento computacional de um modelo denso. Em particular, um modelo MoE deverá alcançar a mesma qualidade que o seu equivalente denso muito mais rapidamente durante o pré-treino.

O Phi-3.5-MoE é composto por 16 módulos de especialistas de 3,8B. Com apenas 6,6B parâmetros ativos, o Phi-3.5-MoE alcança um nível de raciocínio, compreensão da linguagem e matemática semelhante ao de modelos muito maiores

Podemos utilizar modelos da família Phi-3/3.5 em diferentes cenários. Ao contrário de um LLM, pode implementar o Phi-3/3.5-mini ou o Phi-3/3.5-Vision em dispositivos periféricos.


## Como utilizar modelos da família Phi-3/3.5

Esperamos utilizar o Phi-3/3.5 em diferentes cenários. Em seguida, utilizaremos o Phi-3/3.5 em diferentes cenários.

![phi3](../../../translated_images/pt-PT/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferência através de APIs na cloud

**Modelos do Microsoft Foundry**

> **Nota:** O GitHub Models foi descontinuado no final de julho de 2026. [Modelos do Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) é o substituto direto.

> **Impedimento de ciclo de vida (verificado a 11 de dezembro de 2026):** As ofertas alojadas do Phi-3/3.5 foram retiradas do Microsoft Foundry. As ofertas alojadas dos sucessores Phi-4 são retiradas a **17 de janeiro de 2027**, pelo que não cumprem a data-limite de revisão do curso, **11 de junho de 2027** . Não as aprovisione como substitutos para seis meses. Consulte a [análise do ciclo de vida dos fornecedores](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

As comparações abaixo apresentam os cenários didáticos originais, não uma recomendação de
implementação atual. Os pesos transferíveis, os ambientes de execução locais e o alojamento
de terceiros têm licenças e políticas de suporte próprias; nenhum deles está certificado pela
data de descontinuação de uma oferta alojada pela Microsoft.

- Demonstração: comparação dos efeitos do Phi-3-mini e do Phi-3.5-mini em cenários em chinês

![phi3](../../../translated_images/pt-PT/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/pt-PT/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Os exercícios na cloud sobre texto, visão e MoE continuam bloqueados até ser verificado um método de alojamento Phi
suportado para o período de aprendizagem exigido. Um modelo apenas de texto
não pode substituir um modelo de visão, e a inferência de um modelo denso não demonstra
MoE. O [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
fornece informações de base sobre a implementação, mas os exemplos também exigem as verificações de ciclo de vida
e de capacidades acima.


**NVIDIA NIM**

Além do catálogo de modelos do Microsoft Foundry baseado na cloud, também pode utilizar [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) para efetuar chamadas relacionadas. Pode visitar o NVIDIA NIM para efetuar chamadas à API da família Phi-3/3.5. O NVIDIA NIM (NVIDIA Inference Microservices) é um conjunto de microsserviços de inferência acelerada concebidos para ajudar os programadores a implementar modelos de IA de forma eficiente em vários ambientes, incluindo clouds, centros de dados e estações de trabalho.

Eis algumas das principais funcionalidades do NVIDIA NIM:

- **Facilidade de implementação:** O NIM permite implementar modelos de IA com um único comando, facilitando a sua integração em fluxos de trabalho existentes.
- **Desempenho otimizado:** Utiliza os motores de inferência pré-otimizados da NVIDIA, como o TensorRT e o TensorRT-LLM, para garantir baixa latência e elevado débito.
- **Escalabilidade:** O NIM suporta o dimensionamento automático no Kubernetes, permitindo-lhe lidar eficazmente com cargas de trabalho variáveis.
- **Segurança e controlo:** As organizações podem manter o controlo sobre os seus dados e aplicações ao alojar os microsserviços NIM na sua própria infraestrutura gerida.
- **APIs normalizadas:** O NIM disponibiliza APIs normalizadas da indústria, facilitando a criação e integração de aplicações de IA, como chatbots, assistentes de IA e outras.

O NIM faz parte do NVIDIA AI Enterprise, que visa simplificar a implementação e a operacionalização de modelos de IA, garantindo a sua execução eficiente em GPUs NVIDIA.

- Demonstração: utilizar o NVIDIA NIM para chamar a Phi-3.5-Vision-API  [[Clique nesta ligação](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Executar o Phi-3/3.5 localmente
A inferência no contexto do Phi-3, ou de qualquer modelo de linguagem como o GPT-3, refere-se ao processo de gerar respostas ou previsões com base na entrada recebida. Quando fornece uma instrução ou uma pergunta ao Phi-3, este utiliza a sua rede neuronal treinada para inferir a resposta mais provável e relevante, analisando padrões e relações nos dados em que foi treinado.

**Hugging Face Transformer**
O Hugging Face Transformers é uma biblioteca avançada concebida para processamento de linguagem natural (NLP) e outras tarefas de aprendizagem automática. Eis alguns dos seus principais aspetos:

1. **Modelos pré-treinados**: Disponibiliza milhares de modelos pré-treinados que podem ser utilizados para várias tarefas, como classificação de texto, reconhecimento de entidades nomeadas, resposta a perguntas, sumarização, tradução e geração de texto.

2. **Interoperabilidade entre frameworks**: A biblioteca suporta várias frameworks de aprendizagem profunda, incluindo PyTorch, TensorFlow e JAX. Isto permite treinar um modelo numa framework e utilizá-lo noutra.

3. **Capacidades multimodais**: Além de NLP, o Hugging Face Transformers também suporta tarefas de visão computacional (por exemplo, classificação de imagens e deteção de objetos) e processamento de áudio (por exemplo, reconhecimento de fala e classificação de áudio).

4. **Facilidade de utilização**: A biblioteca disponibiliza APIs e ferramentas para descarregar e ajustar modelos facilmente, tornando-a acessível tanto a principiantes como a especialistas.

5. **Comunidade e recursos**: O Hugging Face tem uma comunidade ativa e vasta documentação, tutoriais e guias para ajudar os utilizadores a começar e a tirar o máximo partido da biblioteca.
[documentação oficial](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) ou o respetivo [repositório GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Este é o método mais utilizado, mas também requer aceleração por GPU. Afinal, cenários como Vision e MoE exigem muitos cálculos, que serão muito lentos numa CPU se os modelos não forem quantizados.


- Demonstração: utilizar o Transformer para chamar o Phi-3.5-Instruct [Clique nesta ligação](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demonstração: utilizar o Transformer para chamar o Phi-3.5-Vision [Clique nesta ligação](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demonstração: utilizar o Transformer para chamar o Phi-3.5-MoE [Clique nesta ligação](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) é uma plataforma concebida para facilitar a execução de modelos de linguagem de grande dimensão (LLMs) localmente no seu computador. Suporta vários modelos, como Llama 3.1, Phi 3, Mistral e Gemma 2, entre outros. A plataforma simplifica o processo ao reunir os pesos, a configuração e os dados do modelo num único pacote, facilitando a personalização e a criação de modelos próprios pelos utilizadores. O Ollama está disponível para macOS, Linux e Windows. É uma excelente ferramenta para experimentar ou implementar LLMs sem depender de serviços na nuvem. O Ollama é a forma mais direta: basta executar o seguinte comando.


```bash

ollama run phi3.5

```

### Diagnóstico de texto do Foundry Local

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) executa
inferência no seu próprio hardware, sem uma subscrição na nuvem ou uma chave de API de modelo.
A instalação inicial, as transferências de modelos e as transferências de fornecedores de execução requerem
uma ligação à rede e espaço em disco suficiente. Um **fornecedor de execução** é o
componente de execução que executa o modelo numa CPU, GPU ou NPU.

Este diagnóstico opcional foi verificado com a CLI **0.14.0** e a variante para CPU em cache
designada **`Phi-4-mini-instruct-generic-cpu:5`**. Tanto os pedidos pela CLI como os pedidos pelo OpenAI SDK
devolveram texto. A [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
e a [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
estão em pré-visualização: a respetiva documentação admite alterações incompatíveis sem aviso prévio.
**Não está verificado um horizonte de suporte de seis meses.** Considere este um diagnóstico de texto atual,
não a conclusão desta lição nem um substituto dos laboratórios na nuvem.

Instale o ambiente de execução seguindo o [guia de configuração do Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Execute os comandos seguintes na sua própria máquina, não no Codespaces nem num
contentor de desenvolvimento. Na CLI 0.14.0, inspecione o servidor existente e o modelo selecionado:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Se não houver nenhum servidor em execução, inicie-o com `foundry server start`. Se o
modelo selecionado não estiver em cache, reveja primeiro a sua licença, o tamanho da transferência e o
hardware suportado. A transferência é uma operação separada e explícita:

```shell
foundry model download phi-4-mini
```

Quando o modelo estiver em cache, experimente um pedido curto. Isto verifica a geração, não a
precisão do modelo nem o prazo de suporte:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Em seguida, utilize o ambiente Python do curso com o `openai` pacote instalado.
A partir da raiz do repositório, execute o [diagnóstico Python](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

O script lê o endereço de loopback atual do servidor e o ID real do modelo
selecionado pela CLI. Não transfere um modelo, não inicia um servidor nem utiliza
credenciais da nuvem. A porta pode mudar entre execuções, pelo que não deve copiar um endereço antigo.
Se o modelo selecionado não estiver em cache ou o servidor não estiver pronto, o script termina com uma
explicação.

O Foundry Local utiliza `/v1/chat/completions` aqui, e não a rota da nuvem
`/openai/v1/responses` . A chave de substituição é exigida apenas pela interface do cliente
OpenAI; não é um segredo do Azure. A simples substituição de um endpoint
não permite adaptar o histórico de Responses, os embeddings, as imagens, os agentes alojados ou os
exercícios de ajuste fino do curso. Não foi validado nenhum exercício local de visão, MoE ou execução de ferramentas
neste diagnóstico.

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) é um acelerador multiplataforma de aprendizagem automática para inferência e treino. O ONNX Runtime for Generative AI (GENAI) é uma ferramenta avançada que ajuda a executar modelos de IA generativa de forma eficiente em várias plataformas. 

## O que é o ONNX Runtime?
O ONNX Runtime é um projeto de código aberto que permite a inferência de alto desempenho de modelos de aprendizagem automática. Suporta modelos no formato Open Neural Network Exchange (ONNX) , uma norma para representar modelos de aprendizagem automática. A inferência com o ONNX Runtime pode proporcionar experiências mais rápidas aos clientes e reduzir custos, suportando modelos de frameworks de aprendizagem profunda como PyTorch e TensorFlow/Keras, bem como de bibliotecas de aprendizagem automática clássica como scikit-learn, LightGBM, XGBoost, entre outras. O ONNX Runtime é compatível com diferentes tipos de hardware, controladores e sistemas operativos, e proporciona um desempenho otimizado através da utilização de aceleradores de hardware, quando aplicável, juntamente com otimizações e transformações de grafos.

## O que é a IA generativa?
A IA generativa refere-se a sistemas de IA capazes de gerar novos conteúdos, como texto, imagens ou música, com base nos dados em que foram treinados. Os exemplos incluem modelos de linguagem como o GPT-3 e modelos de geração de imagens como o Stable Diffusion. A biblioteca ONNX Runtime for GenAI disponibiliza o ciclo de IA generativa para modelos ONNX, incluindo inferência com o ONNX Runtime, processamento de logits, pesquisa e amostragem, e gestão da cache KV.

## ONNX Runtime for GENAI
O ONNX Runtime for GENAI alarga as capacidades do ONNX Runtime para suportar modelos de IA generativa. Eis algumas das suas principais funcionalidades:

- **Amplo suporte de plataformas:** Funciona em várias plataformas, incluindo Windows, Linux, macOS, Android e iOS.
- **Suporte de modelos:** Suporta muitos modelos populares de IA generativa, como LLaMA, GPT-Neo, BLOOM e outros.
- **Otimização do desempenho:** Inclui otimizações para diferentes aceleradores de hardware, como GPUs NVIDIA, GPUs AMD e outros2.
- **Facilidade de utilização:** Disponibiliza APIs para facilitar a integração em aplicações, permitindo gerar texto, imagens e outros conteúdos com um mínimo de código
- Os utilizadores podem chamar o método de alto nível generate() ou executar cada iteração do modelo num ciclo, gerando um token de cada vez e, opcionalmente, atualizando os parâmetros de geração dentro do ciclo.
- O ONNX Runtime também suporta pesquisa gulosa/beam search e amostragem TopP e TopK para gerar sequências de tokens, bem como processamento de logits integrado, como penalizações por repetição. Também é possível adicionar facilmente pontuações personalizadas.

## Primeiros passos
Para começar a utilizar o ONNX Runtime for GENAI, pode seguir estes passos:

### Instalar o ONNX Runtime:
```Python
pip install onnxruntime
```
### Instalar as extensões de IA generativa:
```Python
pip install onnxruntime-genai
```

### Executar um modelo: eis um exemplo simples em Python:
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
### Demonstração: utilizar o ONNX Runtime GenAI para chamar o Phi-3.5-Vision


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

Além dos métodos de referência com ONNX Runtime, Ollama e Foundry Local, também podemos efetuar a inferência de modelos quantizados com base nos métodos disponibilizados por diferentes fabricantes. Por exemplo, a framework Apple MLX com Apple Metal, Qualcomm QNN com NPU, Intel OpenVINO com CPU/GPU, etc. Também pode encontrar mais conteúdo no [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Mais informações

Aprendemos os fundamentos da família Phi-3/3.5, mas precisamos de mais conhecimentos para aprofundar os SLM. Pode encontrar as respostas no Phi-3 Cookbook. Se quiser saber mais, consulte o [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->