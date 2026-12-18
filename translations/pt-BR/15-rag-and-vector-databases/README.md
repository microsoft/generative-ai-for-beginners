# Geração Aumentada por Recuperação (RAG) e bancos de dados vetoriais

[![Geração Aumentada por Recuperação (RAG) e bancos de dados vetoriais](../../../translated_images/pt-BR/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Na aula sobre aplicações de busca, aprendemos brevemente a integrar seus próprios dados a grandes modelos de linguagem (LLMs). Nesta aula, vamos nos aprofundar nos conceitos de fundamentar sua aplicação de LLM nos seus dados, na mecânica desse processo e nos métodos de armazenamento de dados, incluindo embeddings e texto.

> **Vídeo em breve**

## Introdução

Nesta aula, abordaremos o seguinte:

- Uma introdução ao RAG, o que é e por que é usado em inteligência artificial (inteligência artificial).

- Entender o que são bancos de dados vetoriais e criar um para nossa aplicação.

- Um exemplo prático de como integrar o RAG a uma aplicação.

## Objetivos de aprendizagem

Ao concluir esta aula, você será capaz de:

- Explicar a importância do RAG na recuperação e no processamento de dados.

- Configurar uma aplicação RAG e fundamentar um LLM com seus dados

- Integrar efetivamente o RAG e bancos de dados vetoriais a aplicações de LLM.

## Nosso cenário: aprimorando nossos LLMs com nossos próprios dados

Nesta aula, queremos adicionar nossas próprias anotações à startup educacional, permitindo que o chatbot obtenha mais informações sobre diferentes disciplinas. Com as anotações que temos, os alunos poderão estudar melhor e entender os diferentes tópicos, facilitando a revisão para as provas. Para criar nosso cenário, usaremos:

- `Azure OpenAI:` o LLM que usaremos para criar nosso chatbot

- `AI for beginners' lesson on Neural Networks`: esses serão os dados que servirão de base para nosso LLM

- `Azure AI Search` e `Azure Cosmos DB:` banco de dados vetorial para armazenar nossos dados e criar um índice de busca

Os usuários poderão criar quizzes de prática e cartões de revisão com base em suas anotações, além de resumir essas anotações em visões gerais concisas. Para começar, vamos ver o que é RAG e como funciona:

## Geração Aumentada por Recuperação (RAG)

Um chatbot baseado em LLM processa solicitações dos usuários para gerar respostas. Ele foi projetado para ser interativo e conversar com usuários sobre uma ampla variedade de assuntos. No entanto, suas respostas são limitadas pelo contexto fornecido e pelos dados usados em seu treinamento original. Por exemplo, o conhecimento do GPT-4 vai até setembro de 2021, o que significa que ele não conhece os acontecimentos posteriores a esse período. Além disso, os dados usados para treinar LLMs não incluem informações confidenciais, como anotações pessoais ou o manual de produtos de uma empresa.

### Como funcionam os RAGs (Geração Aumentada por Recuperação) ?

![ilustração mostrando como os RAGs funcionam](../../../translated_images/pt-BR/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Suponha que você queira implantar um chatbot que crie quizzes a partir das suas anotações. Para isso, será necessário conectá-lo à base de conhecimento. É aí que o RAG entra em ação. Os RAGs funcionam da seguinte forma:

- **Base de conhecimento:** Antes da recuperação, esses documentos precisam ser ingeridos e pré-processados. Geralmente, documentos grandes são divididos em blocos menores, transformados em embeddings de texto e armazenados em um banco de dados.

- **Consulta do usuário:** o usuário faz uma pergunta

- **Recuperação:** Quando um usuário faz uma pergunta, o modelo de embeddings recupera informações relevantes da nossa base de conhecimento para fornecer mais contexto, que será incorporado à solicitação.

- **Geração aumentada:** o LLM aprimora sua resposta com base nos dados recuperados. Isso permite que a resposta gerada se baseie não apenas nos dados de pré-treinamento, mas também em informações relevantes do contexto adicionado. Os dados recuperados são usados para enriquecer as respostas do LLM. Em seguida, o LLM responde à pergunta do usuário.

![Diagrama mostrando a arquitetura RAG](../../../translated_images/pt-BR/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

O RAG combina um recuperador com um gerador: a consulta é convertida em um vetor e comparada com o índice de documentos para encontrar blocos de texto relevantes. Esses blocos são fornecidos como contexto a um LLM, que gera a resposta. O recuperador e o gerador podem usar modelos diferentes; o RAG não exige um transformer codificador-decodificador.

Duas abordagens para implementar o RAG, de acordo com o artigo proposto: [Geração Aumentada por Recuperação para tarefas de NLP com uso intensivo de conhecimento (processamento de linguagem natural) Tarefas](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) são:

- **_RAG-Sequence_** usar documentos recuperados para prever a melhor resposta possível à consulta de um usuário

- **RAG-Token** usar documentos para gerar o próximo token e, em seguida, recuperá-los para responder à consulta do usuário

### Por que usar RAGs? 

- **Riqueza de informações:** garante que as respostas em texto estejam atualizadas. Assim, melhora o desempenho em tarefas específicas de um domínio ao acessar a base de conhecimento interna.

- Reduz respostas inventadas ao usar **dados verificáveis** na base de conhecimento para fornecer contexto às consultas dos usuários.

- É **econômico** pois custa menos do que ajustar um LLM.

## Criação de uma base de conhecimento

Nossa aplicação se baseia em nossos dados pessoais, ou seja, na aula sobre redes neurais do currículo IA para Iniciantes.

### Bancos de dados vetoriais

Ao contrário dos bancos de dados tradicionais, um banco de dados vetorial é um banco especializado, projetado para armazenar, gerenciar e pesquisar vetores de embeddings. Ele armazena representações numéricas de documentos. Converter dados em embeddings numéricos facilita a compreensão e o processamento dos dados pelo nosso sistema de IA.

Como os LLMs têm um limite de tokens de entrada, dividimos os documentos em blocos antes de gerar os embeddings. Quando um usuário faz uma pergunta, os embeddings mais semelhantes à consulta identificam os blocos de texto relevantes, que são retornados com a solicitação. A divisão em blocos também reduz o número de tokens enviados ao LLM e, portanto, pode diminuir os custos.

Entre os bancos de dados vetoriais populares estão Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant e DeepLake. Você pode criar um modelo do Azure Cosmos DB usando a CLI do Azure com o seguinte comando:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Do texto aos embeddings

Antes de armazenar nossos dados, precisamos convertê-los em embeddings vetoriais. Se você estiver trabalhando com documentos grandes ou textos longos, poderá dividi-los em blocos com base nas consultas esperadas. A divisão pode ser feita no nível da frase ou do parágrafo. Como os blocos obtêm significado das palavras ao redor, você pode acrescentar contexto, por exemplo, incluindo o título do documento ou algum texto anterior ou posterior ao bloco. Você pode dividir os dados da seguinte forma:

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

Depois de dividir o texto em blocos, podemos gerar embeddings usando diferentes modelos. Alguns modelos que você pode usar são word2vec, ada-002 da OpenAI, Azure Computer Vision e muitos outros. A escolha do modelo depende dos idiomas usados, do tipo de conteúdo codificado (texto/imagens/áudio), do tamanho da entrada que ele pode codificar e do comprimento da saída do embedding.

Um exemplo de texto convertido em embedding usando o modelo da OpenAI `text-embedding-ada-002` é:
![um embedding da palavra gato](../../../translated_images/pt-BR/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Recuperação e busca vetorial

Quando um usuário faz uma pergunta, o recuperador a transforma em um vetor usando o codificador de consultas e, em seguida, pesquisa no índice de busca de documentos vetores relevantes relacionados à entrada. Depois, converte o vetor de entrada e os vetores dos documentos em texto e os envia ao LLM.

### Recuperação

A recuperação ocorre quando o sistema tenta encontrar rapidamente, no índice, os documentos que atendem aos critérios de busca. O objetivo do recuperador é obter documentos que serão usados para fornecer contexto e fundamentar o LLM nos seus dados.

Há várias maneiras de fazer buscas em nosso banco de dados, como:

- **Busca por palavras-chave** - usada para pesquisas de texto

- **Busca vetorial** - converte documentos de texto em representações vetoriais usando modelos de embeddings, permitindo uma **busca semântica** com base no significado das palavras. A recuperação é feita consultando os documentos cujas representações vetoriais estão mais próximas da pergunta do usuário.

- **Híbrida** - combinação de busca por palavras-chave e busca vetorial.

Um desafio da recuperação surge quando não há uma resposta semelhante à consulta no banco de dados. Nesse caso, o sistema retorna as melhores informações que consegue encontrar. No entanto, você pode usar estratégias como definir uma distância máxima de relevância ou usar a busca híbrida, que combina busca por palavras-chave e busca vetorial. Nesta aula, usaremos a busca híbrida, uma combinação de busca vetorial e por palavras-chave. Armazenaremos nossos dados em um dataframe com colunas que contêm os blocos e seus embeddings.

### Similaridade vetorial

O recuperador pesquisará na base de conhecimento embeddings próximos uns dos outros — os vizinhos mais próximos —, pois eles representam textos semelhantes. Neste cenário, quando um usuário envia uma consulta, ela é primeiro convertida em embedding e, em seguida, comparada a embeddings semelhantes. A medida mais comum para comparar a similaridade vetorial é a similaridade de cosseno, baseada no ângulo entre dois vetores.

Outras métricas que podemos usar para medir a similaridade incluem a distância euclidiana, que corresponde à linha reta entre as extremidades dos vetores, e o produto escalar, que mede a soma dos produtos dos elementos correspondentes em dois vetores.

### Índice de busca

Para fazer a recuperação, precisamos criar um índice de busca para nossa base de conhecimento antes de pesquisar. Um índice armazena nossos embeddings e pode recuperar rapidamente os blocos mais semelhantes, mesmo em um banco de dados grande. Podemos criar nosso índice localmente usando:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Reclassificação

Depois de consultar o banco de dados, talvez seja necessário ordenar os resultados do mais relevante ao menos relevante. Um LLM de reclassificação usa aprendizado de máquina para melhorar a relevância dos resultados da busca, ordenando-os por relevância. No Azure AI Search, a reclassificação é feita automaticamente por um reclassificador semântico. Veja um exemplo de como funciona a reclassificação usando vizinhos mais próximos:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Exercício opcional: rejeitar perguntas sem trechos de apoio

O índice acima usa a distância euclidiana padrão: **distâncias menores são melhores**. `kneighbors` ainda retorna os trechos mais próximos, mesmo quando nenhum deles responde à pergunta. Experimente definir uma distância máxima antes de usar esses trechos:

1. Crie um conjunto de calibração rotulado com várias perguntas respondidas pelos dados da aula, como "Que tipo de classificação um perceptron realiza?" e "Quais frameworks de redes neurais são discutidos?", além de várias perguntas deliberadamente sem apoio, como "Qual é a capital do Japão?" e "Como faço pão de fermentação natural?". Confira os trechos de origem para confirmar os rótulos.
2. Gere embeddings para cada pergunta com `create_embeddings`, consulte `nbrs.kneighbors([query_vector])`e registre a distância mais próxima (`distances[0][0]`) junto com o rótulo. Compare as distâncias e escolha um valor máximo com base nesses exemplos rotulados. Pode haver sobreposição; por isso, considere tanto as perguntas com apoio que foram rejeitadas quanto as perguntas sem apoio que foram aceitas.
3. Teste o valor máximo escolhido em perguntas com e sem apoio diferentes das usadas na calibração. Inspecione os trechos recuperados e compare as decisões com os rótulos. Se os resultados forem ruins, revise o conjunto de calibração e avalie novamente usando novas perguntas reservadas para teste.
4. Como extensão ao chatbot abaixo, associe cada distância retornada ao seu índice e inclua apenas os blocos cuja distância seja **menor ou igual a** seu valor máximo. Se nenhum bloco atender a esse critério, retorne uma mensagem como "As evidências nos documentos fornecidos são insuficientes para responder a esta pergunta." antes de chamar o modelo. Caso contrário, use somente os blocos aprovados como contexto.

A distância é uma heurística, não uma prova de que um trecho responde a uma pergunta. Recalibre o valor máximo se o corpus ou os embeddings mudarem; não reutilize um limite de outra métrica de distância ou similaridade.

## Juntando tudo

A última etapa é adicionar nosso LLM à combinação para obter respostas fundamentadas em nossos dados. Podemos implementá-la da seguinte forma:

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

## Avaliando nossa aplicação

### Métricas de avaliação

- Qualidade das respostas fornecidas, verificando se soam naturais, fluentes e humanas

- Fundamentação nos dados: avaliar se a resposta veio dos documentos fornecidos

- Relevância: avaliar se a resposta corresponde à pergunta feita e está relacionada a ela

- Fluência: verificar se a resposta faz sentido gramaticalmente

## Casos de uso do RAG (Geração Aumentada por Recuperação) e bancos de dados vetoriais

Há muitos casos de uso diferentes em que o RAG pode aprimorar sua aplicação, como:

- Perguntas e respostas: fundamentar um chat nos dados da empresa para que os funcionários possam fazer perguntas.

- Sistemas de recomendação: criar um sistema que encontre os valores mais semelhantes, como filmes, restaurantes e muito mais.

- Serviços de chatbot: armazenar o histórico do chat e personalizar a conversa com base nos dados do usuário.

- Busca de imagens baseada em embeddings vetoriais, útil para reconhecimento de imagens e detecção de anomalias.

## Resumo

Esta aula abordou os fundamentos do RAG, desde a adição de dados à aplicação até o processamento de uma consulta e a geração de uma resposta. Frameworks como Semantic Kernel e LangChain podem ajudar a organizar pipelines de recuperação. Se sua aplicação precisar de um agente que escolha quando recuperar informações ou chamar outras ferramentas, continue com [Aula 17: Criando agentes de IA](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), que usa o Microsoft Agent Framework e o Microsoft Foundry.

## Tarefa

Para continuar aprendendo sobre Geração Aumentada por Recuperação (RAG) você pode criar:

- Crie uma interface de front-end para a aplicação usando o framework de sua preferência

- Use um framework, LangChain ou Semantic Kernel, e recrie sua aplicação.

Parabéns por concluir a aula 👏.

## O aprendizado não termina aqui; continue sua jornada

Depois de concluir esta aula, confira nossa [coleção de aprendizado sobre IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuar aprofundando seus conhecimentos sobre IA generativa!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->