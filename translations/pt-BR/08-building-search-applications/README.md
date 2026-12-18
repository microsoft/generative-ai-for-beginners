# Construindo Aplicações de Busca

[![Introdução ao AI Generativo e Grandes Modelos de Linguagem](../../../translated_images/pt-BR/08-lesson-banner.8fff48c566dad08a.webp)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Clique na imagem acima para assistir ao vídeo desta aula_

Há mais em LLMs do que apenas chatbots e geração de texto. Também é possível construir aplicações de busca usando Embeddings. Embeddings são representações numéricas de dados, também conhecidas como vetores, e podem ser usadas para busca semântica de dados.

Nesta aula, você vai construir uma aplicação de busca para nossa startup de educação. Nossa startup é uma organização sem fins lucrativos que oferece educação gratuita para estudantes em países em desenvolvimento. Nossa startup possui um grande número de vídeos no YouTube que os estudantes podem usar para aprender sobre IA. Nossa startup quer construir uma aplicação de busca que permita aos estudantes buscar um vídeo do YouTube digitando uma pergunta.

Por exemplo, um estudante pode digitar 'O que são Jupyter Notebooks?' ou 'O que é Azure ML' e a aplicação de busca retornará uma lista de vídeos do YouTube que são relevantes para a pergunta, e melhor ainda, a aplicação de busca retornará um link para o lugar no vídeo onde a resposta à pergunta está localizada.

## Introdução

Nesta aula, cobriremos:

- Busca semântica vs busca por palavra-chave.
- O que são Text Embeddings.
- Criando um Índice de Text Embeddings.
- Buscando em um Índice de Text Embeddings.

## Objetivos de Aprendizagem

Após completar esta aula, você será capaz de:

- Diferenciar entre busca semântica e busca por palavra-chave.
- Explicar o que são Text Embeddings.
- Criar uma aplicação usando Embeddings para buscar dados.

## Por que construir uma aplicação de busca?

Construir uma aplicação de busca irá ajudar você a entender como usar Embeddings para buscar dados. Você também aprenderá como construir uma aplicação de busca que pode ser usada por estudantes para encontrar informações rapidamente.

A aula inclui um Índice de Embeddings das transcrições do YouTube do canal Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1). O AI Show é um canal do YouTube que ensina sobre IA e aprendizado de máquina. O Índice de Embeddings contém os Embeddings para cada uma das transcrições do YouTube até outubro de 2023. Você usará o Índice de Embeddings para construir uma aplicação de busca para nossa startup. A aplicação de busca retorna um link para o lugar no vídeo onde a resposta à pergunta está localizada. Esta é uma ótima maneira para que os estudantes encontrem rapidamente a informação que precisam.

O seguinte é um exemplo de uma consulta semântica para a pergunta 'você pode usar rstudio com azure ml?'. Confira a URL do YouTube, você verá que a URL contém um timestamp que te leva ao lugar no vídeo onde a resposta à pergunta está localizada.

![Consulta semântica para a pergunta "você pode usar rstudio com Azure ML"](../../../translated_images/pt-BR/query-results.bb0480ebf025fac6.webp)

## O que é busca semântica?

Agora você pode estar se perguntando, o que é busca semântica? Busca semântica é uma técnica de busca que utiliza a semântica, ou significado, das palavras em uma consulta para retornar resultados relevantes.

Aqui está um exemplo de uma busca semântica. Digamos que você esteja procurando comprar um carro, você pode buscar por 'meu carro dos sonhos', a busca semântica entende que você não está `sonhando` com um carro, mas sim procurando comprar seu carro `ideal`. A busca semântica entende sua intenção e retorna resultados relevantes. A alternativa é a `busca por palavra-chave` que buscaria literalmente por sonhos sobre carros e muitas vezes retorna resultados irrelevantes.

## O que são Text Embeddings?

[Text embeddings](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) são uma técnica de representação de texto usada em [processamento de linguagem natural](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Text embeddings são representações numéricas semânticas do texto. Embeddings são usados para representar dados de uma forma que é fácil para uma máquina entender. Existem muitos modelos para construir text embeddings, nesta aula, focaremos em gerar embeddings usando o Modelo de Embeddings da OpenAI.

Aqui está um exemplo, imagine que o seguinte texto está em uma transcrição de um dos episódios do canal AI Show no YouTube:

```text
Today we are going to learn about Azure Machine Learning.
```

Passaríamos o texto para a API de Embeddings da OpenAI e ela retornaria o seguinte embedding consistindo em 1536 números também conhecido como vetor. Cada número no vetor representa um aspecto diferente do texto. Para brevidade, aqui estão os primeiros 10 números do vetor.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Como é criado o índice de Embeddings?

O índice de Embeddings para esta aula foi criado com uma série de scripts Python. Você encontrará os scripts junto com instruções no [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) na pasta 'scripts' desta aula. Você não precisa executar estes scripts para completar esta aula pois o Índice de Embeddings é fornecido para você.

Os scripts executam as seguintes operações:

1. A transcrição de cada vídeo do YouTube na playlist [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) é baixada.
2. Usando [Funções OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), é feita uma tentativa de extrair o nome do palestrante dos primeiros 3 minutos da transcrição do YouTube. O nome do palestrante para cada vídeo é armazenado no Índice de Embeddings chamado `embedding_index_3m.json`.
3. O texto da transcrição é então dividido em **segmentos de texto de 3 minutos**. O segmento inclui cerca de 20 palavras sobrepostas do próximo segmento para garantir que o Embedding do segmento não seja cortado e para proporcionar melhor contexto de busca.
4. Cada segmento de texto é então passado para a API OpenAI Chat para resumir o texto em 60 palavras. O resumo também é armazenado no Índice de Embeddings `embedding_index_3m.json`.
5. Finalmente, o texto do segmento é passado para a API OpenAI Embedding. A API de Embeddings retorna um vetor de 1536 números que representam o significado semântico do segmento. O segmento junto com o vetor de Embeddings da OpenAI é armazenado em um Índice de Embeddings `embedding_index_3m.json`.

### Bancos de Dados Vetoriais

Para simplicidade da aula, o Índice de Embeddings é armazenado em um arquivo JSON chamado `embedding_index_3m.json` e carregado em um DataFrame Pandas. No entanto, em produção, o Índice de Embeddings seria armazenado em um banco de dados vetorial como [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), para citar alguns.

## Entendendo similaridade do cosseno

Aprendemos sobre text embeddings, o próximo passo é aprender como usar text embeddings para buscar dados e em particular encontrar os embeddings mais similares a uma consulta dada usando similaridade do cosseno.

### O que é similaridade do cosseno?

Similaridade do cosseno é uma medida de similaridade entre dois vetores, você também ouvirá isso referido como `busca pelo vizinho mais próximo`. Para realizar uma busca por similaridade do cosseno você precisa _vetorizar_ o texto de _consulta_ usando a API de Embeddings da OpenAI. Em seguida, calcular a _similaridade do cosseno_ entre o vetor da consulta e cada vetor do Índice de Embeddings. Lembre-se, o Índice de Embeddings tem um vetor para cada segmento de texto da transcrição do YouTube. Finalmente, ordene os resultados pela similaridade do cosseno e os segmentos de texto com maior similaridade do cosseno são os mais similares à consulta.

De uma perspectiva matemática, similaridade do cosseno mede o cosseno do ângulo entre dois vetores projetados em um espaço multidimensional. Essa medição é útil, porque se dois documentos estiverem distantes pela distância Euclidiana por causa do tamanho, ainda podem ter um ângulo menor entre eles e portanto maior similaridade do cosseno. Para mais informações sobre as equações da similaridade do cosseno, veja [Similaridade do cosseno](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Construindo sua primeira aplicação de busca

A seguir, vamos aprender como construir uma aplicação de busca usando Embeddings. A aplicação de busca permitirá que estudantes busquem por um vídeo digitando uma pergunta. A aplicação de busca retornará uma lista de vídeos que são relevantes para a pergunta. A aplicação de busca também retornará um link para o lugar no vídeo onde a resposta à pergunta está localizada.

Use Python 3.12 ou posterior para esta solução; Python 3.14.11 é recomendado para um ambiente novo. Siga o [guia de configuração local](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) no Windows, macOS ou Linux e instale os requisitos desta lição em um ambiente separado.

## Tarefa - construindo uma aplicação de busca, para capacitar estudantes

Apresentamos nossa startup no início desta aula. Agora é hora de capacitar os estudantes a construir uma aplicação de busca para suas avaliações.

Nesta tarefa, você vai criar os Serviços Azure OpenAI que serão usados para construir a aplicação de busca. Você criará os seguintes Serviços Azure OpenAI. Você vai precisar de uma assinatura Azure para completar esta tarefa.

### Inicie o Azure Cloud Shell

1. Faça login no [portal do Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Selecione o ícone Cloud Shell no canto superior direito do portal do Azure.
3. Selecione **Bash** para o tipo de ambiente.

#### Crie um grupo de recursos

> Para estas instruções, estamos usando o grupo de recursos chamado "semantic-video-search" no East US.
> Você pode mudar o nome do grupo de recursos, mas ao alterar a localização dos recursos,
> verifique a [tabela de disponibilidade de modelos](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Crie um recurso do Azure OpenAI Service

No Azure Cloud Shell, execute o seguinte comando para criar um recurso do Azure OpenAI Service.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Obtenha o endpoint e as chaves para uso nesta aplicação

No Azure Cloud Shell, execute os seguintes comandos para obter o endpoint e as chaves do recurso do Azure OpenAI Service.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Implemente o modelo OpenAI Embedding

No Azure Cloud Shell, execute o seguinte comando para implementar o modelo OpenAI Embedding.

```shell
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --sku-capacity 100 --sku-name "Standard"
```

## Solução

Abra o [caderno de solução](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) no GitHub Codespaces e siga as instruções no Jupyter Notebook.

Quando você executar o notebook, será solicitado que você insira uma consulta. A caixa de entrada será assim:

![Caixa de entrada para o usuário inserir uma consulta](../../../translated_images/pt-BR/notebook-search.1e320b9c7fcbb0bc.webp)

## Ótimo trabalho! Continue seu aprendizado

Após completar esta aula, confira nossa [coleção de aprendizado de AI Generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuar aprimorando seus conhecimentos em AI Generativa!

Vá para a Aula 9 onde veremos como [construir aplicações de geração de imagens](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->