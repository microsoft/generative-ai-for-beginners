# Geração Aumentada por Recuperação (RAG) e bases de dados vetoriais

[![Geração Aumentada por Recuperação (RAG) e bases de dados vetoriais](../../../translated_images/pt-PT/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Na lição sobre aplicações de pesquisa, aprendemos brevemente a integrar os seus próprios dados em Modelos de Linguagem de Grande Dimensão (LLMs). Nesta lição, vamos aprofundar os conceitos de fundamentar os dados na sua aplicação de LLM, os mecanismos do processo e os métodos de armazenamento de dados, incluindo embeddings e texto.

> **Vídeo em breve**

## Introdução

Nesta lição, abordaremos os seguintes tópicos:

- Uma introdução à RAG: o que é e por que motivo é utilizada em IA (inteligência artificial).

- Compreender o que são bases de dados vetoriais e criar uma para a nossa aplicação.

- Um exemplo prático de como integrar RAG numa aplicação.

## Objetivos de aprendizagem

Depois de concluir esta lição, será capaz de:

- Explicar a importância da RAG na recuperação e no processamento de dados.

- Configurar uma aplicação de RAG e fundamentar um LLM com os seus dados

- Integrar eficazmente a RAG e as bases de dados vetoriais em aplicações de LLM.

## O nosso cenário: melhorar os nossos LLM com os nossos próprios dados

Nesta lição, queremos adicionar as nossas próprias notas à startup de educação, permitindo que o chatbot obtenha mais informações sobre os diferentes temas. Com as notas que temos, os alunos poderão estudar melhor e compreender os vários tópicos, o que facilitará a preparação para os exames. Para criar o nosso cenário, vamos utilizar:

- `Azure OpenAI:` o LLM que utilizaremos para criar o nosso chatbot

- `AI for beginners' lesson on Neural Networks`: estes serão os dados que servirão de base ao nosso LLM

- `Azure AI Search` e `Azure Cosmos DB:` uma base de dados vetorial para armazenar os nossos dados e criar um índice de pesquisa

Os utilizadores poderão criar questionários de treino e cartões de revisão a partir das suas notas, bem como resumir essas notas em sínteses concisas. Para começar, vejamos o que é a RAG e como funciona:

## Geração Aumentada por Recuperação (RAG)

Um chatbot com tecnologia de LLM processa os pedidos dos utilizadores para gerar respostas. Foi concebido para ser interativo e interagir com os utilizadores sobre uma vasta gama de tópicos. No entanto, as suas respostas estão limitadas pelo contexto fornecido e pelos dados de treino de base. Por exemplo, o conhecimento do GPT-4 tem como data-limite setembro de 2021, o que significa que não inclui conhecimento sobre acontecimentos posteriores a essa data. Além disso, os dados utilizados para treinar LLM excluem informações confidenciais, como notas pessoais ou o manual de produtos de uma empresa.

### Como funcionam as (Geração Aumentada por Recuperação) RAG

![ilustração que mostra como funciona a RAG](../../../translated_images/pt-PT/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Imagine que pretende implementar um chatbot que cria questionários a partir das suas notas. Para tal, precisará de estabelecer uma ligação à base de conhecimento. É aqui que a RAG entra em ação. A RAG funciona da seguinte forma:

- **Base de conhecimento:** Antes da recuperação, estes documentos têm de ser ingeridos e pré-processados, o que normalmente implica dividir documentos grandes em segmentos mais pequenos, convertê-los em embeddings de texto e armazená-los numa base de dados.

- **Consulta do utilizador:** o utilizador faz uma pergunta

- **Recuperação:** Quando um utilizador faz uma pergunta, o modelo de embeddings recupera informações relevantes da nossa base de conhecimento para fornecer mais contexto, que será incorporado no pedido.

- **Geração aumentada:** o LLM melhora a sua resposta com base nos dados recuperados. Isto permite que a resposta gerada se baseie não só nos dados de pré-treino, mas também em informações relevantes do contexto adicionado. Os dados recuperados são utilizados para aumentar as respostas do LLM. Em seguida, o LLM responde à pergunta do utilizador.

![Diagrama que mostra a arquitetura RAG](../../../translated_images/pt-PT/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

A RAG combina um recuperador com um gerador: a consulta é convertida num vetor, comparada com o índice de documentos para encontrar segmentos de texto relevantes e esses segmentos são fornecidos como contexto a um LLM, que gera a resposta. O recuperador e o gerador podem utilizar modelos diferentes; a RAG não requer um transformador codificador-descodificador.

As duas abordagens propostas no artigo para implementar RAG são: [Geração Aumentada por Recuperação para tarefas de PNL intensivas em conhecimento (processamento de linguagem natural) Tarefas](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) são:

- **_RAG-Sequence_** utilizar documentos recuperados para prever a melhor resposta possível a uma consulta do utilizador

- **RAG-Token** utilizar documentos para gerar o token seguinte e, em seguida, recuperá-los para responder à consulta do utilizador

### Porquê utilizar RAG? 

- **Riqueza da informação:** garante que as respostas em texto estão atualizadas. Assim, melhora o desempenho em tarefas específicas de um domínio, acedendo à base de conhecimento interna.

- Reduz a fabricação de informações ao utilizar **dados verificáveis** na base de conhecimento para fornecer contexto às consultas dos utilizadores.

- É **económica** uma vez que é mais económica do que ajustar um LLM

## Criar uma base de conhecimento

A nossa aplicação baseia-se nos nossos dados pessoais, ou seja, na lição sobre redes neuronais do currículo AI for Beginners.

### Bases de dados vetoriais

Ao contrário das bases de dados tradicionais, uma base de dados vetorial é uma base de dados especializada, concebida para armazenar, gerir e pesquisar vetores de embeddings. Armazena representações numéricas de documentos. Converter os dados em embeddings numéricos facilita a compreensão e o processamento dos dados pelo nosso sistema de IA.

Como os LLM têm um limite para o número de tokens de entrada, dividimos os documentos em segmentos antes de criar os embeddings. Quando um utilizador faz uma pergunta, os embeddings mais semelhantes à consulta identificam os segmentos de texto relevantes, que são devolvidos juntamente com o pedido. A divisão em segmentos também reduz o número de tokens enviados ao LLM e, por conseguinte, pode reduzir os custos.

Algumas bases de dados vetoriais populares incluem Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant e DeepLake. Pode criar um modelo Azure Cosmos DB com a CLI do Azure utilizando o seguinte comando:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Do texto aos embeddings

Antes de armazenarmos os nossos dados na base de dados, temos de os converter em embeddings vetoriais. Se estiver a trabalhar com documentos grandes ou textos longos, pode dividi-los em segmentos com base nas consultas que prevê receber. A divisão pode ser feita ao nível da frase ou do parágrafo. Como a divisão em segmentos permite inferir significados a partir das palavras próximas, pode adicionar contexto adicional a um segmento, por exemplo, acrescentando o título do documento ou incluindo algum texto anterior ou posterior ao segmento. Pode dividir os dados da seguinte forma:

```python
def split_text(text, max_length, min_length):
    words = text.split()
    chunks = []
    current_chunk = []

    for word in words:
        current_chunk.append(word)
        if len(' '.join(current_chunk)) < max_length and len(' '.join(current_chunk)) > min_length:
            chunks.append(' '.join(current_chunk))
            current_chunk = []

    # If the last chunk didn't reach the minimum length, add it anyway
    if current_chunk:
        chunks.append(' '.join(current_chunk))

    return chunks
```

Depois de dividirmos o texto em segmentos, podemos criar embeddings utilizando diferentes modelos de embeddings. Alguns modelos que pode utilizar incluem word2vec, ada-002 da OpenAI, Azure Computer Vision e muitos outros. A escolha do modelo depende dos idiomas que utiliza, do tipo de conteúdo codificado (texto/imagens/áudio), do tamanho da entrada que pode codificar e do comprimento do vetor de embedding resultante.

Um exemplo de texto convertido em embedding com o modelo da `text-embedding-ada-002` OpenAI é:
![um embedding da palavra gato](../../../translated_images/pt-PT/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Recuperação e pesquisa vetorial

Quando um utilizador faz uma pergunta, o recuperador transforma-a num vetor utilizando o codificador de consultas e, em seguida, pesquisa vetores relevantes no índice de pesquisa dos nossos documentos, relacionados com a entrada. Depois, converte o vetor de entrada e os vetores dos documentos em texto e envia-os ao LLM.

### Recuperação

A recuperação ocorre quando o sistema tenta encontrar rapidamente, no índice, os documentos que satisfazem os critérios de pesquisa. O objetivo do recuperador é obter documentos que serão utilizados para fornecer contexto e fundamentar o LLM nos seus dados.

Existem várias formas de pesquisar na nossa base de dados, tais como:

- **Pesquisa por palavras-chave** - utilizada para pesquisas de texto

- **Pesquisa vetorial** - converte documentos de texto em representações vetoriais utilizando modelos de embeddings, permitindo uma **pesquisa semântica** com base no significado das palavras. A recuperação é efetuada através de uma consulta aos documentos cujas representações vetoriais estão mais próximas da pergunta do utilizador.

- **Híbrida** - uma combinação da pesquisa por palavras-chave com a pesquisa vetorial.

Um desafio da recuperação surge quando não existe na base de dados uma resposta semelhante à consulta. Nesse caso, o sistema devolve a melhor informação que consegue encontrar. No entanto, pode utilizar estratégias como definir a distância máxima de relevância ou recorrer à pesquisa híbrida, que combina a pesquisa por palavras-chave e a pesquisa vetorial. Nesta lição, utilizaremos a pesquisa híbrida, uma combinação da pesquisa vetorial com a pesquisa por palavras-chave. Armazenaremos os nossos dados num dataframe com colunas que contêm os segmentos e os respetivos embeddings.

### Semelhança vetorial

O recuperador pesquisa na base de conhecimento embeddings que estejam próximos uns dos outros — os vizinhos mais próximos —, pois representam textos semelhantes. Neste cenário, quando um utilizador envia uma consulta, esta é primeiro convertida num embedding e, em seguida, comparada com embeddings semelhantes. A medida mais comum para comparar a semelhança vetorial é a semelhança do cosseno, que se baseia no ângulo entre dois vetores.

Outras métricas que podemos utilizar para medir a semelhança incluem a distância euclidiana, que corresponde à linha reta entre as extremidades dos vetores, e o produto escalar, que mede a soma dos produtos dos elementos correspondentes de dois vetores.

### Índice de pesquisa

Ao efetuar a recuperação, teremos de criar um índice de pesquisa para a nossa base de conhecimento antes de pesquisar. Um índice armazena os nossos embeddings e permite recuperar rapidamente os segmentos mais semelhantes, mesmo numa base de dados grande. Podemos criar o índice localmente com:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Reordenação

Depois de consultar a base de dados, poderá ser necessário ordenar os resultados por relevância. Um LLM de reordenação utiliza aprendizagem automática para melhorar a relevância dos resultados da pesquisa, ordenando-os do mais para o menos relevante. Com o Azure AI Search, a reordenação é feita automaticamente através de um reordenador semântico. Segue-se um exemplo do funcionamento da reordenação com os vizinhos mais próximos:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Exercício opcional: rejeitar perguntas sem excertos que as sustentem

O índice acima utiliza a distância euclidiana predefinida: **distâncias menores são melhores**. `kneighbors` continua a devolver os excertos mais próximos, mesmo quando nenhum responde à pergunta. Experimente definir uma distância máxima antes de utilizar esses excertos:

1. Crie um conjunto de calibração rotulado com várias perguntas respondidas pelos dados da lição, como «Que tipo de classificação executa um perceptrão?» e «Que estruturas de redes neuronais são abordadas?», e várias perguntas deliberadamente sem resposta nos dados, como «Qual é a capital do Japão?» e «Como se faz pão de massa-mãe?». Verifique os excertos de origem para confirmar os rótulos.
2. Converta cada pergunta num embedding com `create_embeddings`, consulte `nbrs.kneighbors([query_vector])`e registe a distância mais próxima (`distances[0][0]`) juntamente com o respetivo rótulo. Compare as distâncias e escolha um valor máximo com base nestes exemplos rotulados; pode haver sobreposição, por isso considere tanto as perguntas respondíveis rejeitadas como as perguntas sem resposta aceites.
3. Teste o valor máximo escolhido com perguntas respondíveis e sem resposta diferentes, que não tenham sido utilizadas na calibração. Inspecione os excertos recuperados e compare as decisões com os rótulos. Se os resultados forem fracos, reveja o conjunto de calibração e volte a avaliar com perguntas novas, reservadas para teste.
4. Como extensão ao chatbot abaixo, associe cada distância devolvida ao respetivo índice e inclua apenas os segmentos cuja distância seja **inferior ou igual a** ao valor máximo definido. Se nenhum segmento cumprir este critério, devolva uma mensagem como «Os documentos fornecidos não contêm provas suficientes para responder a esta pergunta.» antes de chamar o modelo. Caso contrário, utilize apenas os segmentos que cumprem o critério como contexto.

A distância é uma heurística, não uma prova de que um excerto responde a uma pergunta. Volte a calibrar o valor máximo se o corpus ou os embeddings forem alterados; não reutilize um limiar de outra métrica de distância ou semelhança.

## Juntar tudo

O último passo consiste em integrar o nosso LLM para obter respostas fundamentadas nos nossos dados. Podemos implementá-lo da seguinte forma:

```python
user_input = "what is a perceptron?"

def chatbot(user_input):
    # Convert the question to a query vector
    query_vector = create_embeddings(user_input)

    # Find the most similar documents
    distances, indices = nbrs.kneighbors([query_vector])

    # add documents to query  to provide context
    history = []
    for index in indices[0]:
        history.append(flattened_df['chunks'].iloc[index])

    # combine the history and the user input
    history.append(user_input)

    # create a message object
    messages=[
        {"role": "system", "content": "You are an AI assistant that helps with AI questions."},
        {"role": "user", "content": "\n\n".join(history) }
    ]

    # use the Responses API to generate a response
    response = client.responses.create(
        model="gpt-6-luna",
        max_output_tokens=800,
        reasoning={"effort": "none"},
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## Avaliação da nossa aplicação

### Métricas de avaliação

- Qualidade das respostas fornecidas: garantir que soam naturais, fluentes e humanas

- Fundamentação nos dados: avaliar se a resposta se baseia nos documentos fornecidos

- Relevância: avaliar se a resposta corresponde à pergunta e está relacionada com ela

- Fluência: avaliar se a resposta faz sentido do ponto de vista gramatical

## Casos de utilização da RAG (Geração Aumentada por Recuperação) e bases de dados vetoriais

Existem muitos casos de utilização em que a RAG pode melhorar a sua aplicação, tais como:

- Perguntas e respostas: fundamentar um chat nos dados da sua empresa, para que os funcionários possam fazer perguntas.

- Sistemas de recomendação: criar um sistema que encontre os valores mais semelhantes, como filmes, restaurantes e muitos outros.

- Serviços de chatbot: pode armazenar o histórico do chat e personalizar a conversa com base nos dados do utilizador.

- Pesquisa de imagens baseada em embeddings vetoriais, útil no reconhecimento de imagens e na deteção de anomalias.

## Resumo

Nesta lição, abordámos os fundamentos da RAG, desde a adição de dados à aplicação até ao processamento de uma consulta e à geração de uma resposta. Estruturas como Semantic Kernel e LangChain podem ajudar a organizar os pipelines de recuperação. Se a sua aplicação precisar de um agente que decida quando recuperar informações ou chamar outras ferramentas, continue com [Lição 17: Criar agentes de IA](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), que utiliza o Microsoft Agent Framework e o Microsoft Foundry.

## Trabalho prático

Para continuar a aprender sobre Geração Aumentada por Recuperação (RAG) pode criar:

- Crie uma interface de front-end para a aplicação utilizando a estrutura à sua escolha

- Utilize uma estrutura, como LangChain ou Semantic Kernel, e recrie a sua aplicação.

Parabéns por ter concluído a lição 👏.

## A aprendizagem não fica por aqui; continue a jornada

Depois de concluir esta lição, consulte a nossa [coleção de aprendizagem sobre IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuar a aprofundar os seus conhecimentos sobre IA generativa!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->