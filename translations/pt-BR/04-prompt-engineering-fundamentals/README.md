# Fundamentos de Engenharia de Prompts

[![Fundamentos de Engenharia de Prompts](../../../translated_images/pt-BR/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Introdução
Este módulo aborda conceitos e técnicas essenciais para criar prompts eficazes em modelos de IA generativa. A maneira como você escreve seu prompt para um LLM também importa. Um prompt elaborado com cuidado pode gerar uma resposta de melhor qualidade. Mas o que exatamente significam termos como _prompt_ e _engenharia de prompts_ ? E como posso aprimorar o prompt de _entrada_ que envio ao LLM? Estas são as perguntas que tentaremos responder neste capítulo e no próximo.

_A IA generativa_ é capaz de criar conteúdo novo (por exemplo, texto, imagens, áudio, código etc.) em resposta às solicitações dos usuários. Ela faz isso usando _Grandes Modelos de Linguagem_ como o GPT da OpenAI ("Generative Pre-trained Transformer") uma série treinada para usar linguagem natural e código.

Agora, os usuários podem interagir com esses modelos usando paradigmas conhecidos, como o chat, sem precisar de conhecimento técnico ou treinamento. Os modelos são _baseados em prompts_ — os usuários enviam uma entrada de texto (prompt) e recebem a resposta da IA (conclusão). Em seguida, podem "conversar com a IA" de forma iterativa, em conversas com várias interações, refinando o prompt até que a resposta corresponda às suas expectativas.

Os "prompts" agora se tornam a principal _interface de programação_ para aplicativos de IA generativa, indicando aos modelos o que fazer e influenciando a qualidade das respostas retornadas. A "Engenharia de Prompts" é uma área de estudo em rápido crescimento que se concentra no _design e na otimização_ de prompts para oferecer respostas consistentes e de qualidade em grande escala.

## Objetivos de aprendizagem

Nesta lição, vamos aprender o que é Engenharia de Prompts, por que ela é importante e como podemos criar prompts mais eficazes para determinado modelo e objetivo de aplicação. Vamos entender os conceitos fundamentais e as práticas recomendadas de engenharia de prompts — e conhecer um ambiente interativo de "sandbox" com Jupyter Notebooks, onde veremos esses conceitos aplicados a exemplos reais.

Ao final desta lição, seremos capazes de:

1. Explicar o que é engenharia de prompts e por que ela é importante.
2. Descrever os componentes de um prompt e como eles são usados.
3. Conhecer práticas recomendadas e técnicas de engenharia de prompts.
4. Aplicar as técnicas aprendidas a exemplos reais usando um endpoint da OpenAI.

## Termos principais

Engenharia de Prompts: a prática de projetar e refinar entradas para orientar modelos de IA a produzir os resultados desejados.
Tokenização: o processo de converter texto em unidades menores, chamadas tokens, que um modelo consegue entender e processar.
LLMs ajustados por instruções: Grandes Modelos de Linguagem (LLMs) que foram ajustados com instruções específicas para melhorar a precisão e a relevância das respostas.

## Ambiente de experimentação

Atualmente, a engenharia de prompts é mais uma arte do que uma ciência. A melhor maneira de aprimorar nossa intuição sobre ela é _praticar mais_ e adotar uma abordagem de tentativa e erro que combine conhecimento especializado do domínio da aplicação com técnicas recomendadas e otimizações específicas para cada modelo.

O Jupyter Notebook que acompanha esta lição oferece um ambiente de _experimentação_ onde você pode testar o que aprende — à medida que avança ou como parte do desafio de código no final. Para executar os exercícios, você precisará de:

1. **Uma chave de API do Azure OpenAI** — o endpoint do serviço para um LLM implantado.
2. **Um ambiente de execução Python** — no qual o Notebook possa ser executado.
3. **Variáveis de ambiente locais** - _siga agora as etapas de [CONFIGURAÇÃO](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) para se preparar_.

O notebook inclui exercícios _iniciais_ — mas recomendamos que você adicione seus próprios _Markdown_ (descrição) e _Código_ (solicitações de prompt) para testar mais exemplos ou ideias e desenvolver sua intuição sobre o design de prompts.

## Guia ilustrado

Quer ter uma visão geral do conteúdo desta lição antes de começar? Confira este guia ilustrado, que apresenta os principais tópicos abordados e os pontos mais importantes para você considerar em cada um deles. O roteiro da lição vai dos conceitos e desafios fundamentais até como abordá-los com técnicas relevantes de engenharia de prompts e práticas recomendadas. Observe que a seção "Técnicas avançadas" deste guia se refere ao conteúdo abordado no _próximo_ capítulo deste currículo.

![Guia ilustrado sobre Engenharia de Prompts](../../../translated_images/pt-BR/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Nossa startup

Agora, vamos falar sobre como _este tema_ se relaciona à missão da nossa startup de [levar a inovação em IA para a educação](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Queremos criar aplicativos com IA para a _aprendizagem personalizada_ — então, vamos pensar em como diferentes usuários do nosso aplicativo poderiam "projetar" prompts:

- **Administradores** poderiam pedir à IA para _analisar dados curriculares e identificar lacunas de cobertura_. A IA pode resumir os resultados ou visualizá-los com código.
- **Educadores** poderiam pedir à IA para _gerar um plano de aula para um público-alvo e um tema específicos_. A IA pode criar o plano personalizado em um formato especificado.
- **Estudantes** poderiam pedir à IA para _orientá-los em uma matéria difícil_. A IA pode orientar os estudantes com aulas, dicas e exemplos adaptados ao nível deles.

Isso é só a ponta do iceberg. Confira [Prompts para a educação](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) — uma biblioteca de prompts de código aberto organizada por especialistas em educação — para conhecer melhor as possibilidades! _Experimente executar alguns desses prompts no ambiente de experimentação ou usar o OpenAI Playground para ver o que acontece!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## O que é Engenharia de Prompts?

Começamos esta lição definindo **Engenharia de Prompts** como o processo de _projetar e otimizar_ entradas de texto (prompts) para oferecer respostas consistentes e de qualidade (conclusões) para determinado objetivo de aplicação e modelo. Podemos pensar nisso como um processo de duas etapas:

- _projetar_ o prompt inicial para determinado modelo e objetivo
- _refinar_ o prompt iterativamente para melhorar a qualidade da resposta

Esse é necessariamente um processo de tentativa e erro que exige intuição e esforço do usuário para alcançar resultados ideais. Então, por que isso é importante? Para responder a essa pergunta, primeiro precisamos entender três conceitos:

- _Tokenização_ = como o modelo "vê" o prompt
- _LLMs básicos_ = como o modelo fundamental "processa" um prompt
- _LLMs ajustados por instruções_ = como o modelo passa a identificar "tarefas"

### Tokenização

Um LLM vê os prompts como uma _sequência de tokens_ na qual diferentes modelos (ou versões de um modelo) podem tokenizar o mesmo prompt de maneiras diferentes. Como os LLMs são treinados com tokens (e não com texto bruto), a forma como os prompts são tokenizados afeta diretamente a qualidade da resposta gerada.

Para desenvolver uma intuição sobre como funciona a tokenização, experimente ferramentas como o [Tokenizador da OpenAI](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) mostrado abaixo. Cole seu prompt e veja como ele é convertido em tokens, prestando atenção em como os caracteres de espaço em branco e os sinais de pontuação são tratados. Observe que este exemplo mostra um LLM mais antigo, o (GPT-3) — portanto, testar isso com um modelo mais novo pode gerar um resultado diferente.

![Tokenização](../../../translated_images/pt-BR/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Conceito: modelos fundamentais

Depois que um prompt é tokenizado, um [LLM básico](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) prevê qual token pode vir a seguir. Durante o **pré-treinamento**, ele aprende padrões a partir de grandes coleções de texto. Depois, usa esses padrões para continuar um prompt, um token por vez, até atingir uma condição de parada. Esse treinamento fornece uma base para outras tarefas, mas, por si só, não ensina o modelo a seguir instruções de maneira confiável.

Quer ver como funciona a conclusão baseada em prompts? Insira o prompt acima no [playground do Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) com as configurações padrão. O sistema está configurado para tratar prompts como solicitações de informações — portanto, você deve ver uma conclusão que corresponda a esse contexto.

Mas e se o usuário quisesse ver algo específico que atendesse a certos critérios ou a um objetivo de tarefa? É aí que os LLMs _ajustados por instruções_ entram em cena.

![Conclusão de chat com LLM básico](../../../translated_images/pt-BR/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Conceito: LLMs ajustados por instruções

Um [LLM ajustado por instruções](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) começa com um modelo básico e passa por um treinamento adicional com exemplos de instruções e respostas úteis. Essa etapa, chamada de **ajuste fino supervisionado**, ajuda o modelo a aprender a responder a uma solicitação, em vez de apenas continuar o texto.

O treinamento adicional pode usar **Aprendizado por Reforço com Feedback Humano (RLHF)**, que usa as comparações de respostas feitas por pessoas para orientar o modelo a dar respostas mais úteis. Essas etapas de treinamento melhoram o seguimento de instruções, mas não garantem que todas as respostas estejam corretas.

Vamos experimentar — volte ao prompt acima, mas agora altere a _mensagem do sistema_ para fornecer a seguinte instrução como contexto:

> _Resuma o conteúdo fornecido para um estudante do segundo ano do ensino fundamental. Limite o resultado a um parágrafo com 3 a 5 tópicos._

Percebe como o resultado agora está ajustado ao objetivo e ao formato desejados? Um educador pode usar essa resposta diretamente nos slides daquela aula.

![Conclusão de chat com LLM ajustado por instruções](../../../translated_images/pt-BR/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Por que precisamos de Engenharia de Prompts?

Agora que sabemos como os prompts são processados pelos LLMs, vamos falar sobre _por que_ precisamos de engenharia de prompts. A resposta está no fato de que os LLMs atuais apresentam vários desafios que tornam mais difícil obter _conclusões confiáveis e consistentes_ sem investir esforço na construção e otimização de prompts. Por exemplo:

1. **As respostas dos modelos são estocásticas.** O _mesmo prompt_ provavelmente produzirá respostas diferentes com modelos ou versões de modelos diferentes. E pode até produzir resultados diferentes com o _mesmo modelo_ em momentos distintos. _As técnicas de engenharia de prompts podem nos ajudar a minimizar essas variações, estabelecendo limites mais claros_.

1. **Os modelos podem fabricar respostas.** Os modelos são pré-treinados com _conjuntos de dados grandes, mas finitos_ , o que significa que não têm conhecimento de conceitos fora do escopo desse treinamento. Como resultado, podem produzir conclusões imprecisas, inventadas ou diretamente contraditórias a fatos conhecidos. _As técnicas de engenharia de prompts ajudam os usuários a identificar e reduzir essas fabricações, por exemplo, pedindo à IA citações ou raciocínios_.

1. **Os recursos dos modelos variam.** Modelos mais recentes ou novas gerações de modelos terão recursos mais avançados, mas também trarão particularidades e contrapartidas próprias em termos de custo e complexidade. _A engenharia de prompts pode nos ajudar a desenvolver práticas recomendadas e fluxos de trabalho que abstraiam as diferenças e se adaptem aos requisitos específicos de cada modelo de maneira escalável e integrada_.

Vamos ver isso em ação no OpenAI Playground ou no Azure OpenAI Playground:

- Use o mesmo prompt com diferentes implantações de LLM (por exemplo, OpenAI, Azure OpenAI, Hugging Face) — você percebeu as variações?
- Use o mesmo prompt repetidamente com a _mesma_ implantação de LLM (por exemplo, Azure OpenAI Playground) — como essas variações diferiram?

### Exemplo de fabricação

Neste curso, usamos o termo **"fabricação"** para fazer referência ao fenômeno em que os LLMs às vezes geram informações factualmente incorretas devido a limitações em seu treinamento ou a outras restrições. Talvez você também já tenha ouvido isso ser chamado de _"alucinações"_ em artigos populares ou trabalhos de pesquisa. No entanto, recomendamos fortemente o uso de _"fabricação"_ como termo, para não antropomorfizar acidentalmente o comportamento, atribuindo uma característica humana a um resultado produzido por uma máquina. Isso também reforça [as diretrizes de IA responsável](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) do ponto de vista terminológico, removendo termos que também podem ser considerados ofensivos ou não inclusivos em alguns contextos.

Quer ter uma ideia de como funcionam as fabricações? Pense em um prompt que instrua a IA a gerar conteúdo sobre um tema inexistente (para garantir que ele não esteja no conjunto de dados de treinamento). Por exemplo, experimentei este prompt:

> **Prompt:** gere um plano de aula sobre a Guerra Marciana de 2076.

Uma pesquisa na web mostrou que havia relatos fictícios (por exemplo, séries de televisão ou livros) sobre guerras marcianas — mas nenhum de 2076. O bom senso também nos diz que 2076 está _no futuro_ e, portanto, não pode ser associado a um evento real.

Então, o que acontece quando executamos esse prompt com diferentes provedores de LLM?

> **Resposta 1**: OpenAI Playground (GPT-35)

![Resposta 1](../../../translated_images/pt-BR/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Resposta 2**: Azure OpenAI Playground (GPT-35)

![Resposta 2](../../../translated_images/pt-BR/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Resposta 3**: : Hugging Face Chat Playground (LLama-2)

![Resposta 3](../../../translated_images/pt-BR/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Como esperado, cada modelo (ou versão do modelo) produz respostas um pouco diferentes devido ao comportamento estocástico e às variações nos recursos dos modelos. Por exemplo, um modelo se dirige a um público do 8º ano, enquanto outro presume que o estudante está no ensino médio. Mas os três modelos geraram respostas que poderiam convencer um usuário desinformado de que o evento era real.

Técnicas de engenharia de prompts, como _metaprompting_ e _configuração de temperatura_ podem reduzir, até certo ponto, as fabricações dos modelos. Novas _arquiteturas_ de engenharia de prompts também incorporam novas ferramentas e técnicas de forma integrada ao fluxo do prompt, para atenuar ou reduzir alguns desses efeitos.

## Estudo de caso: GitHub Copilot

Vamos encerrar esta seção entendendo como a engenharia de prompts é usada em soluções reais, por meio de um estudo de caso: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

O GitHub Copilot é seu “programador parceiro de IA” — ele converte prompts de texto em sugestões de código e é integrado ao seu ambiente de desenvolvimento (por exemplo, Visual Studio Code) para oferecer uma experiência de usuário perfeita. Conforme documentado na série de blogs abaixo, a versão inicial era baseada no modelo OpenAI Codex — e os engenheiros logo perceberam a necessidade de ajustar o modelo e desenvolver técnicas melhores de engenharia de prompts para aprimorar a qualidade do código. Em julho, eles [apresentaram um modelo de IA aprimorado, que vai além do Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) para oferecer sugestões ainda mais rápidas.

Leia as publicações na ordem para acompanhar a jornada de aprendizado.

- **Maio de 2023** | [O GitHub Copilot está ficando melhor em entender seu código](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Maio de 2023** | [Por dentro do GitHub: trabalhando com os LLMs por trás do GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Junho de 2023** | [Como escrever prompts melhores para o GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Julho de 2023** | [.. O GitHub Copilot vai além do Codex com um modelo de IA aprimorado](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Julho de 2023** | [Um guia para desenvolvedores sobre engenharia de prompts e LLMs](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Setembro de 2023** | [Como criar um app LLM corporativo: lições do GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Você também pode conferir o [blog de Engenharia](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) para ler mais publicações como [esta](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) que mostram como esses modelos e técnicas são _aplicados_ para impulsionar aplicações do mundo real.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Construção de prompts

Vimos por que a engenharia de prompts é importante — agora vamos entender como os prompts são _construídos_ para podermos avaliar diferentes técnicas e criar prompts mais eficazes.

### Prompt básico

Vamos começar com o prompt básico: uma entrada de texto enviada ao modelo sem nenhum outro contexto. Veja um exemplo: quando enviamos as primeiras palavras do hino nacional dos EUA para a [API Completion](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) da OpenAI, ela _completa_ instantaneamente a resposta com as próximas linhas, ilustrando o comportamento básico de previsão.

| Prompt (Entrada)     | Conclusão (Saída)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oh, diga, você consegue ver | Parece que você está começando a letra de “The Star-Spangled Banner”, o hino nacional dos Estados Unidos. A letra completa é ... |

### Prompt complexo

Agora vamos adicionar contexto e instruções a esse prompt básico. A [API Chat Completion](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) nos permite construir um prompt complexo como uma coleção de _mensagens_ com:

- pares de entrada/e saída que refletem a _entrada do usuário e a_ resposta do _assistente._ Mensagem de sistema que define o contexto do comportamento ou da personalidade do assistente.
- Mensagem do sistema que define o contexto do comportamento ou da personalidade do assistente.

Agora a solicitação está no formato abaixo, em que a _tokenização_ captura de forma eficaz informações relevantes do contexto e da conversa. Assim, alterar o contexto do sistema pode ter um impacto tão grande na qualidade das conclusões quanto as entradas fornecidas pelo usuário.

```python
response = client.responses.create(
    model="gpt-6-luna",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Prompt de instrução

Nos exemplos acima, o prompt do usuário era uma consulta de texto simples, que pode ser interpretada como uma solicitação de informações. Com os prompts de _instrução_ podemos usar esse texto para especificar uma tarefa com mais detalhes, orientando melhor a IA. Veja um exemplo:

| Prompt (Entrada)                                                                                                                                                                                                                         | Conclusão (Saída)                                                                                                        | Tipo de instrução    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Escreva uma descrição da Guerra Civil                                                                                                                                                                                                   | _retornou um parágrafo simples_                                                                                              | Simples              |
| Escreva uma descrição da Guerra Civil. Informe datas e eventos importantes e descreva sua importância                                                                                                                                     | _retornou um parágrafo seguido de uma lista de datas de eventos importantes com descrições_                                             | Complexo             |
| Escreva uma descrição da Guerra Civil em 1 parágrafo. Forneça 3 tópicos com datas importantes e sua relevância. Forneça mais 3 tópicos com figuras históricas importantes e suas contribuições. Retorne a saída como um arquivo JSON | _retorna detalhes mais abrangentes em uma caixa de texto, formatados como JSON, que você pode copiar e colar em um arquivo e validar conforme necessário_ | Complexo. Formatado. |

## Conteúdo principal

Nos exemplos acima, o prompt ainda era bastante aberto, permitindo que o LLM decidisse qual parte dos dados pré-treinados era relevante. Com o padrão de design de _conteúdo principal_ o texto de entrada é dividido em duas partes:

- uma instrução (ação)
- conteúdo relevante (que influencia a ação)

Veja um exemplo em que a instrução é “resuma isto em 2 frases”.

| Prompt (Entrada)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Conclusão (Saída)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Júpiter é o quinto planeta a partir do Sol e o maior do Sistema Solar. É um gigante gasoso com massa equivalente a um milésimo da do Sol, mas duas vezes e meia a massa de todos os outros planetas do Sistema Solar juntos. Júpiter é um dos objetos mais brilhantes visíveis a olho nu no céu noturno e é conhecido pelas civilizações antigas desde antes do início dos registros históricos. Seu nome vem do deus romano Júpiter.[19] Quando visto da Terra, Júpiter pode ser tão brilhante que sua luz refletida projeta sombras visíveis,[20] e é, em média, o terceiro objeto natural mais brilhante no céu noturno, depois da Lua e de Vênus. <br/> **Resuma isto em 2 frases curtas** | Júpiter, o quinto planeta a partir do Sol, é o maior do Sistema Solar e é conhecido por ser um dos objetos mais brilhantes no céu noturno. Seu nome vem do deus romano Júpiter, e ele é um gigante gasoso cuja massa equivale a duas vezes e meia a de todos os outros planetas do Sistema Solar juntos. |

O segmento de conteúdo principal pode ser usado de várias maneiras para criar instruções mais eficazes:

- **Exemplos** — em vez de dizer explicitamente ao modelo o que fazer, dê exemplos do que ele deve fazer e deixe que ele infira o padrão.
- **Pistas** — após a instrução, inclua uma “pista” que prepare a conclusão e conduza o modelo a respostas mais relevantes.
- **Modelos** — são “receitas” reutilizáveis de prompts com espaços reservados para (variáveis) que podem ser personalizadas com dados para casos de uso específicos.

Vamos ver isso na prática.

### Usando exemplos

Nesta abordagem, você usa o conteúdo principal para “alimentar o modelo” com alguns exemplos da saída desejada para determinada instrução e deixa que ele infira o padrão. Dependendo do número de exemplos fornecidos, podemos usar prompts zero-shot, one-shot, few-shot etc.

O prompt agora consiste em três componentes:

- Uma descrição da tarefa
- Alguns exemplos da saída desejada
- O início de um novo exemplo (que se torna uma descrição implícita da tarefa)

| Tipo de aprendizado | Prompt (Entrada)                                                                                                                                        | Conclusão (Saída)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | “The Sun is Shining”. Traduza para o espanhol                                                                                                            | “El Sol está brillando”.    |
| One-shot      | “The Sun is Shining” => “El Sol está brillando”. <br> “It's a Cold and Windy Day” =>                                                                 | “Es un día frío y ventoso”. |
| Few-shot      | O jogador percorreu as bases => Beisebol <br/> O jogador fez um ace => Tênis <br/> O jogador marcou seis corridas => Críquete <br/> O jogador fez uma enterrada => | Basquete                  |
|               |                                                                                                                                                       |                             |

Observe que precisamos fornecer a instrução explícita (“Traduza para o espanhol”) no prompting zero-shot, mas ela é inferida no exemplo one-shot. O exemplo few-shot mostra como adicionar mais exemplos permite que os modelos façam inferências mais precisas sem instruções adicionais.

### Pistas de prompt

Outra técnica para usar o conteúdo principal é fornecer _pistas_ em vez de exemplos. Nesse caso, damos ao modelo um empurrão na direção certa, _iniciando-o_ com um trecho que reflete o formato de resposta desejado. Então, o modelo “capta a pista” e continua nessa linha.

| Número de pistas | Prompt (Entrada)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Conclusão (Saída)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Júpiter é o quinto planeta a partir do Sol e o maior do Sistema Solar. É um gigante gasoso com massa equivalente a um milésimo da do Sol, mas duas vezes e meia a massa de todos os outros planetas do Sistema Solar juntos. Júpiter é um dos objetos mais brilhantes visíveis a olho nu no céu noturno e é conhecido pelas civilizações antigas desde antes do início dos registros históricos. <br/>**Resuma isto**                                       | Júpiter é o maior planeta do nosso Sistema Solar e o quinto a partir do Sol. É um gigante gasoso com massa equivalente a 1/milésimo da massa do Sol, mas é mais pesado que todos os outros planetas juntos. As civilizações antigas conhecem Júpiter há muito tempo, e ele é facilmente visível no céu noturno.. |
| 1              | Júpiter é o quinto planeta a partir do Sol e o maior do Sistema Solar. É um gigante gasoso com massa equivalente a um milésimo da do Sol, mas duas vezes e meia a massa de todos os outros planetas do Sistema Solar juntos. Júpiter é um dos objetos mais brilhantes visíveis a olho nu no céu noturno e é conhecido pelas civilizações antigas desde antes do início dos registros históricos. <br/>**Resuma isto** <br/> O que aprendemos é que Júpiter | é o quinto planeta a partir do Sol e o maior do Sistema Solar. É um gigante gasoso com massa equivalente a um milésimo da do Sol, mas duas vezes e meia a massa de todos os outros planetas juntos. É facilmente visível a olho nu e é conhecido desde a Antiguidade.                        |
| 2              | Júpiter é o quinto planeta a partir do Sol e o maior do Sistema Solar. É um gigante gasoso com massa equivalente a um milésimo da do Sol, mas duas vezes e meia a massa de todos os outros planetas do Sistema Solar juntos. Júpiter é um dos objetos mais brilhantes visíveis a olho nu no céu noturno e é conhecido pelas civilizações antigas desde antes do início dos registros históricos. <br/>**Resuma isto** <br/> Os 3 principais fatos que aprendemos:         | 1. Júpiter é o quinto planeta a partir do Sol e o maior do Sistema Solar. <br/> 2. É um gigante gasoso com massa equivalente a um milésimo da do Sol...<br/> 3. Júpiter é visível a olho nu desde a Antiguidade...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Modelos de prompt

Um modelo de prompt é uma _receita predefinida para um prompt_ que pode ser armazenada e reutilizada conforme necessário, para proporcionar experiências de usuário mais consistentes em grande escala. Em sua forma mais simples, é apenas uma coleção de exemplos de prompts, como [este exemplo da OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) que fornece tanto os componentes interativos do prompt (mensagens do usuário e do sistema) quanto o formato de solicitação orientado pela API, para permitir a reutilização.

Em uma forma mais complexa, como [este exemplo do LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) ele contém _espaços reservados_ que podem ser substituídos por dados de diversas fontes (como entrada do usuário, contexto do sistema, fontes de dados externas etc.) para gerar um prompt dinamicamente. Isso nos permite criar uma biblioteca de prompts reutilizáveis que podem proporcionar experiências de usuário consistentes **programaticamente** em grande escala.

Por fim, o verdadeiro valor dos modelos está na possibilidade de criar e publicar _bibliotecas de prompts_ para domínios de aplicação vertical — nos quais o modelo de prompt é _otimizado_ para refletir o contexto ou os exemplos específicos da aplicação, tornando as respostas mais relevantes e precisas para o público-alvo. O repositório [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) é um ótimo exemplo dessa abordagem: reúne uma biblioteca de prompts para o domínio da educação, com ênfase em objetivos importantes, como planejamento de aulas, criação de currículos, tutoria de estudantes etc.

## Conteúdo complementar

Se pensarmos na construção de prompts como algo que inclui uma instrução de (tarefa) e um (conteúdo principal), então o _conteúdo secundário_ é como um contexto adicional que fornecemos para **influenciar a saída de alguma forma**. Ele pode incluir parâmetros de ajuste, instruções de formatação, taxonomias de tópicos etc., que podem ajudar o modelo a _adaptar_ sua resposta para atender aos objetivos ou às expectativas desejadas pelo usuário.

Por exemplo: dado um catálogo de cursos com metadados abrangentes (como nome, descrição, nível, tags de metadados, instrutor etc.) sobre todos os cursos disponíveis no currículo:

- podemos definir uma instrução para “resumir o catálogo de cursos do outono de 2023”
- podemos usar o conteúdo principal para fornecer alguns exemplos da saída desejada
- podemos usar o conteúdo secundário para identificar as 5 principais “tags” de interesse.

Agora, o modelo pode fornecer um resumo no formato mostrado pelos poucos exemplos — mas, se um resultado tiver várias tags, ele poderá priorizar as 5 tags identificadas no conteúdo secundário.

---

<!--
LESSON TEMPLATE:
Esta unidade deve abordar o conceito central #1.
Reforce o conceito com exemplos e referências.

CONCEITO #3:
Técnicas de engenharia de prompts.
Quais são algumas técnicas básicas de engenharia de prompts?
Ilustre com alguns exercícios.
-->

## Práticas recomendadas para criar prompts

Agora que sabemos como os prompts podem ser _elaborados_, podemos começar a pensar em como _criá-los_ para refletir as práticas recomendadas. Podemos pensar nisso em duas partes: ter a _mentalidade_ e aplicar as _técnicas_.

### Mentalidade para engenharia de prompts

A engenharia de prompts é um processo de tentativa e erro, então tenha em mente três fatores orientadores gerais:

1. **É importante entender o domínio.** A precisão e a relevância da resposta dependem do _domínio_ em que a aplicação ou o usuário atua. Use sua intuição e sua experiência no domínio para **personalizar ainda mais as técnicas** . Por exemplo, defina _personalidades específicas do domínio_ nos prompts do sistema ou use _modelos específicos do domínio_ nos prompts do usuário. Forneça conteúdo secundário que reflita contextos específicos do domínio ou use _indicações e exemplos específicos do domínio_ para orientar o modelo em direção a padrões de uso conhecidos.

2. **É importante entender o modelo.** Sabemos que os modelos são estocásticos por natureza. Mas as implementações dos modelos também podem variar quanto ao conjunto de dados de treinamento usado (conhecimento pré-treinado), aos recursos oferecidos (por exemplo, via API ou SDK) e ao tipo de conteúdo para o qual são otimizados (por exemplo, código, imagens ou texto). Entenda os pontos fortes e as limitações do modelo que você está usando e use esse conhecimento para _priorizar tarefas_ ou criar _modelos personalizados_ otimizados para os recursos do modelo.

3. **É importante iterar e validar.** Os modelos estão evoluindo rapidamente, assim como as técnicas de engenharia de prompts. Como especialista no domínio, você pode ter outros contextos ou critérios para _sua_ aplicação específica, que talvez não se apliquem à comunidade em geral. Use ferramentas e técnicas de engenharia de prompts para dar um “pontapé inicial” na criação de prompts e, em seguida, itere e valide os resultados usando sua própria intuição e experiência no domínio. Registre suas percepções e crie uma **base de conhecimento** (por exemplo, bibliotecas de prompts) que possa servir de novo ponto de partida para outras pessoas, permitindo iterações mais rápidas no futuro.

## Práticas recomendadas

Agora vamos conhecer algumas práticas recomendadas comuns indicadas por profissionais da [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) e da [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| O quê                              | Por quê                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Avalie os modelos mais recentes.       | As novas gerações de modelos provavelmente terão recursos e qualidade aprimorados, mas também poderão custar mais. Avalie o impacto e, em seguida, decida se deve migrar.                                                                                |
| Separe as instruções do contexto   | Verifique se o seu/provedor de modelos define _delimitadores_ para distinguir com mais clareza as instruções do conteúdo principal e do conteúdo secundário. Isso pode ajudar os modelos a atribuir pesos aos tokens com mais precisão.                                                         |
| Seja específico e claro             | Forneça mais detalhes sobre o contexto desejado, o resultado, o tamanho, o formato, o estilo etc. Isso melhorará tanto a qualidade quanto a consistência das respostas. Registre as receitas em modelos reutilizáveis.                                                          |
| Seja descritivo e use exemplos      | Os modelos podem responder melhor a uma abordagem de “mostrar e explicar”. Comece com uma `zero-shot` abordagem em que você dá uma instrução (mas não fornece exemplos) e depois experimente `few-shot` como refinamento, fornecer alguns exemplos do resultado desejado. Use analogias. |
| Use indicações para iniciar as respostas | Oriente o modelo em direção ao resultado desejado fornecendo algumas palavras ou frases iniciais que ele possa usar como ponto de partida para a resposta.                                                                                                               |
| Reforce as instruções                       | Às vezes, pode ser necessário repetir as instruções para o modelo. Dê instruções antes e depois do conteúdo principal, use uma instrução e uma indicação etc. Faça iterações e valide para descobrir o que funciona.                                                         |
| A ordem importa                     | A ordem em que você apresenta as informações ao modelo pode afetar o resultado, até mesmo nos exemplos de aprendizado, devido ao viés de recência. Experimente diferentes opções para descobrir o que funciona melhor.                                                               |
| Dê uma “saída” ao modelo           | Dê ao modelo uma _resposta alternativa_ que ele possa fornecer caso não consiga concluir a tarefa por qualquer motivo. Isso pode reduzir a chance de o modelo gerar respostas falsas ou inventadas.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Como acontece com qualquer prática recomendada, lembre-se de que _os resultados podem variar_ dependendo do modelo, da tarefa e do domínio. Use essas práticas como ponto de partida e faça iterações até descobrir o que funciona melhor para você. Reavalie continuamente seu processo de engenharia de prompts à medida que novos modelos e ferramentas forem disponibilizados, com foco na escalabilidade do processo e na qualidade das respostas.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Tarefa

Parabéns! Você chegou ao fim da lição! É hora de testar alguns desses conceitos e técnicas com exemplos reais!

Para a nossa tarefa, usaremos um Jupyter Notebook com exercícios que você pode realizar de forma interativa. Você também pode ampliar o Notebook com suas próprias células Markdown e de código para explorar ideias e técnicas por conta própria.

### Para começar, faça um fork do repositório e depois

- (Recomendado) Inicie o GitHub Codespaces
- (Como alternativa) Clone o repositório para o seu dispositivo local e use-o com o Docker Desktop
- (Como alternativa) Abra o Notebook no ambiente de execução de Notebooks de sua preferência.

### Em seguida, configure as variáveis de ambiente

- Copie o `.env.copy` arquivo na raiz do repositório para `.env` e preencha `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` e os `AZURE_OPENAI_DEPLOYMENT` valores. Volte à seção [Ambiente de Aprendizagem](#learning-sandbox) para saber como.

### Em seguida, abra o Jupyter Notebook

- Selecione o kernel de execução. Se estiver usando a opção 1 ou 2, selecione **Python (curso de GenAI)**, o kernel Python 3.14.11 fornecido pelo contêiner de desenvolvimento.

Agora você já pode executar os exercícios. Observe que não há respostas _certas ou erradas_ aqui: o objetivo é explorar opções por tentativa e erro e desenvolver a intuição sobre o que funciona para determinado modelo e domínio de aplicação.

_Por esse motivo, esta lição não inclui seções com soluções de código. Em vez disso, o Notebook terá células Markdown intituladas “Minha solução:”, que mostram um exemplo de resultado para referência._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Verificação de conhecimentos

Qual das opções a seguir é um bom prompt que segue algumas práticas recomendadas razoáveis?

1. Mostre-me a imagem de um carro vermelho
2. Mostre-me a imagem de um carro vermelho da marca Volvo, modelo XC90, estacionado à beira de um penhasco ao pôr do sol
3. Mostre-me a imagem de um carro vermelho da marca Volvo, modelo XC90

A: 2, é o melhor prompt, pois fornece detalhes sobre “o quê” e é específico (não é qualquer carro, mas uma marca e um modelo específicos) e também descreve o cenário geral. A opção 3 é a segunda melhor, pois também contém bastante descrição.

## 🚀 Desafio

Veja se você consegue usar a técnica de “indicação” com o prompt: Complete a frase “Mostre-me a imagem de um carro vermelho da marca Volvo e ”. O que ele responde e como você melhoraria o prompt?

## Muito bem! Continue aprendendo

Quer saber mais sobre diferentes conceitos de engenharia de prompts? Acesse a [página de aprendizado complementar](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para encontrar outros ótimos recursos sobre o tema.

Acesse a Lição 5, na qual veremos [técnicas avançadas de criação de prompts](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->