# Fundamentos de Engenharia de Prompts

[![Fundamentos de Engenharia de Prompts](../../../translated_images/pt-BR/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Introdução
Este módulo aborda conceitos e técnicas essenciais para criar prompts eficazes para modelos de IA generativa. A maneira como você escreve seu prompt para um LLM também importa. Um prompt elaborado com cuidado pode gerar uma resposta de melhor qualidade. Mas o que exatamente significam termos como _prompt_ e _engenharia de prompts_ ? E como posso melhorar a _entrada_ que envio ao LLM? Essas são as perguntas que tentaremos responder neste capítulo e no próximo.

_A IA generativa_ é capaz de criar conteúdo novo (por exemplo, texto, imagens, áudio, código etc.) em resposta às solicitações dos usuários. Ela faz isso usando _Grandes Modelos de Linguagem_ como o GPT da OpenAI ("Generative Pre-trained Transformer") séries, treinadas para usar linguagem natural e código.

Agora, os usuários podem interagir com esses modelos usando paradigmas familiares, como o chat, sem precisar de conhecimentos técnicos ou treinamento. Os modelos são _baseados em prompts_ - os usuários enviam uma entrada de texto (prompt) e recebem uma resposta da IA (conclusão). Em seguida, podem "conversar com a IA" de forma iterativa, em conversas com várias interações, refinando o prompt até que a resposta corresponda às suas expectativas.

Os "prompts" agora se tornam a principal _interface de programação_ para aplicativos de IA generativa, dizendo aos modelos o que fazer e influenciando a qualidade das respostas fornecidas. A "Engenharia de Prompts" é um campo de estudo em rápido crescimento que se concentra no _design e na otimização_ de prompts para fornecer respostas consistentes e de qualidade em grande escala.

## Objetivos de aprendizagem

Nesta lição, vamos aprender o que é Engenharia de Prompts, por que ela é importante e como criar prompts mais eficazes para determinado modelo e objetivo de aplicação. Vamos entender os conceitos fundamentais e as práticas recomendadas de engenharia de prompts — e conhecer um ambiente interativo de "sandbox" do Jupyter Notebooks, onde veremos esses conceitos aplicados a exemplos reais.

Ao final desta lição, seremos capazes de:

1. Explicar o que é engenharia de prompts e por que ela é importante.
2. Descrever os componentes de um prompt e como eles são usados.
3. Aprender práticas recomendadas e técnicas de engenharia de prompts.
4. Aplicar as técnicas aprendidas a exemplos reais usando um endpoint da OpenAI.

## Termos-chave

Engenharia de Prompts: prática de criar e refinar entradas para orientar os modelos de IA a produzir os resultados desejados.
Tokenização: processo de converter texto em unidades menores, chamadas tokens, que um modelo consegue entender e processar.
LLMs ajustados por instruções: Grandes Modelos de Linguagem (LLMs) que foram ajustados com instruções específicas para melhorar a precisão e a relevância das respostas.

## Sandbox de aprendizagem

Atualmente, a engenharia de prompts é mais uma arte do que uma ciência. A melhor maneira de desenvolver nossa intuição sobre ela é _praticar mais_ e adotar uma abordagem de tentativa e erro que combine conhecimento especializado do domínio da aplicação com técnicas recomendadas e otimizações específicas para cada modelo.

O Jupyter Notebook que acompanha esta lição oferece um ambiente de _sandbox_ no qual você pode experimentar o que aprende — à medida que avança ou como parte do desafio de código no final. Para executar os exercícios, você precisará de:

1. **Uma chave de API do Azure OpenAI** - o endpoint de serviço de um LLM implantado.
2. **Um ambiente de execução do Python** - no qual o Notebook possa ser executado.
3. **Variáveis de ambiente locais** - _conclua agora as etapas de [CONFIGURAÇÃO](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) para se preparar_.

O notebook inclui _exercícios iniciais_ — mas recomendamos que você adicione suas próprias _descrições em Markdown_ (descrição) e _solicitações de prompt em código_ (solicitações de prompt) para experimentar mais exemplos ou ideias e desenvolver sua intuição para criar prompts.

## Guia ilustrado

Quer ter uma visão geral do conteúdo desta lição antes de começar? Confira este guia ilustrado, que apresenta os principais tópicos abordados e os pontos essenciais para você considerar em cada um deles. O roteiro da lição leva você da compreensão dos conceitos fundamentais e dos desafios até como enfrentá-los com técnicas relevantes e práticas recomendadas de engenharia de prompts. Observe que a seção "Técnicas avançadas" deste guia se refere ao conteúdo abordado no _próximo_ capítulo deste currículo.

![Guia ilustrado de engenharia de prompts](../../../translated_images/pt-BR/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Nossa startup

Agora, vamos falar sobre como _este tópico_ se relaciona à missão da nossa startup de [levar a inovação em IA para a educação](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Queremos criar aplicativos com IA para _aprendizagem personalizada_ — então vamos pensar em como diferentes usuários do nosso aplicativo poderiam "criar" prompts:

- **Administradores** poderiam pedir à IA para _analisar os dados do currículo para identificar lacunas na cobertura_. A IA pode resumir os resultados ou visualizá-los com código.
- **Educadores** poderiam pedir à IA para _gerar um plano de aula para um público-alvo e um tema específicos_. A IA pode criar o plano personalizado em um formato especificado.
- **Estudantes** poderiam pedir à IA para _dar aulas sobre uma matéria difícil_. A IA pode orientar os estudantes com aulas, dicas e exemplos adaptados ao nível deles.

Isso é apenas a ponta do iceberg. Confira [Prompts para a educação](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) — uma biblioteca de prompts de código aberto organizada por especialistas em educação — para ter uma ideia mais ampla das possibilidades! _Experimente executar alguns desses prompts na sandbox ou usar o OpenAI Playground para ver o que acontece!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## O que é engenharia de prompts?

Começamos esta lição definindo **Engenharia de Prompts** como o processo de _criar e otimizar_ entradas de texto (prompts) para fornecer respostas consistentes e de qualidade (conclusões) para determinado objetivo de aplicação e modelo. Podemos pensar nisso como um processo de duas etapas:

- _criar_ o prompt inicial para determinado modelo e objetivo
- _refinar_ o prompt iterativamente para melhorar a qualidade da resposta

Esse processo exige necessariamente tentativa e erro, além de intuição e esforço por parte do usuário para obter os melhores resultados. Então, por que isso é importante? Para responder a essa pergunta, primeiro precisamos entender três conceitos:

- _Tokenização_ = como o modelo "vê" o prompt
- _LLMs básicos_ = como o modelo fundamental "processa" um prompt
- _LLMs ajustados por instruções_ = como o modelo passa a reconhecer "tarefas"

### Tokenização

Um LLM vê os prompts como uma _sequência de tokens_ em que diferentes modelos (ou versões de um modelo) podem tokenizar o mesmo prompt de maneiras diferentes. Como os LLMs são treinados com tokens (e não com texto bruto), a maneira como os prompts são tokenizados afeta diretamente a qualidade da resposta gerada.

Para desenvolver uma intuição sobre como funciona a tokenização, experimente ferramentas como o [Tokenizador da OpenAI](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) mostrado abaixo. Cole seu prompt e veja como ele é convertido em tokens, prestando atenção ao tratamento de espaços em branco e sinais de pontuação. Observe que este exemplo mostra um LLM mais antigo (GPT-3) — portanto, testá-lo com um modelo mais recente pode gerar um resultado diferente.

![Tokenização](../../../translated_images/pt-BR/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Conceito: modelos fundamentais

Depois que um prompt é tokenizado, a função principal do ["LLM básico"](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (ou modelo fundamental) é prever o próximo token da sequência. Como os LLMs são treinados com enormes conjuntos de dados de texto, eles têm uma boa noção das relações estatísticas entre os tokens e conseguem fazer essa previsão com certa confiança. Observe que eles não entendem o _significado_ das palavras do prompt ou do token; eles apenas identificam um padrão que podem "completar" com sua próxima previsão. Podem continuar prevendo a sequência até que o usuário intervenha ou que uma condição preestabelecida seja atendida.

Quer ver como funciona a conclusão baseada em prompts? Insira o prompt acima no [playground do Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) com as configurações padrão. O sistema está configurado para tratar prompts como solicitações de informação — então você deverá ver uma conclusão que atenda a esse contexto.

Mas e se o usuário quisesse ver algo específico que atendesse a determinados critérios ou a um objetivo de tarefa? É aí que entram os LLMs _ajustados por instruções_ .

![Conclusão de chat de um LLM básico](../../../translated_images/pt-BR/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Conceito: LLMs ajustados por instruções

Um [LLM ajustado por instruções](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) começa com o modelo fundamental e o ajusta com exemplos ou pares de entrada/e saída (por exemplo, "mensagens" com várias interações) que podem conter instruções claras — e a resposta da IA tenta seguir essas instruções.

Isso usa técnicas como Aprendizado por Reforço com Feedback Humano (RLHF) que podem treinar o modelo para _seguir instruções_ e _aprender com o feedback_ para que ele produza respostas mais adequadas a aplicações práticas e mais relevantes para os objetivos dos usuários.

Vamos experimentar — volte ao prompt acima, mas agora altere a _mensagem do sistema_ para fornecer a seguinte instrução como contexto:

> _Resuma o conteúdo fornecido para um estudante do segundo ano do ensino fundamental. Limite o resultado a um parágrafo com 3 a 5 tópicos._

Veja como o resultado agora está ajustado ao objetivo e ao formato desejados? Um educador pode usar essa resposta diretamente nos slides daquela turma.

![Conclusão de chat de um LLM ajustado por instruções](../../../translated_images/pt-BR/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Por que precisamos de engenharia de prompts?

Agora que sabemos como os prompts são processados pelos LLMs, vamos falar sobre _por que_ precisamos de engenharia de prompts. A resposta está no fato de que os LLMs atuais apresentam vários desafios que dificultam a obtenção de _conclusões confiáveis e consistentes_ sem dedicar esforço à criação e à otimização de prompts. Por exemplo:

1. **As respostas dos modelos são estocásticas.** O _mesmo prompt_ provavelmente produzirá respostas diferentes em modelos ou versões de modelos distintos. E pode até produzir resultados diferentes com o _mesmo modelo_ em momentos diferentes. _As técnicas de engenharia de prompts podem nos ajudar a minimizar essas variações, oferecendo melhores salvaguardas_.

1. **Os modelos podem inventar respostas.** Os modelos são pré-treinados com _conjuntos de dados grandes, mas finitos_ , o que significa que não têm conhecimento sobre conceitos fora do escopo do treinamento. Como resultado, podem gerar conclusões imprecisas, inventadas ou diretamente contraditórias a fatos conhecidos. _As técnicas de engenharia de prompts ajudam os usuários a identificar e reduzir essas invenções, por exemplo, pedindo à IA citações ou justificativas_.

1. **Os recursos dos modelos variam.** Modelos mais recentes ou novas gerações de modelos terão recursos mais avançados, mas também apresentarão peculiaridades e compensações próprias em termos de custo e complexidade. _A engenharia de prompts pode nos ajudar a desenvolver práticas recomendadas e fluxos de trabalho que abstraiam as diferenças e se adaptem aos requisitos específicos de cada modelo de maneira escalável e fluida_.

Vamos ver isso na prática no OpenAI Playground ou no Azure OpenAI Playground:

- Use o mesmo prompt com diferentes implantações de LLM (por exemplo, OpenAI, Azure OpenAI, Hugging Face) — você percebeu as variações?
- Use o mesmo prompt repetidamente com a _mesma_ implantação de LLM (por exemplo, Azure OpenAI Playground) — como essas variações diferiram?

### Exemplo de invenções

Neste curso, usamos o termo **"invenção"** para nos referirmos ao fenômeno em que os LLMs às vezes geram informações factualmente incorretas devido a limitações no treinamento ou a outras restrições. Talvez você também já tenha ouvido isso ser chamado de _"alucinações"_ em artigos populares ou trabalhos de pesquisa. No entanto, recomendamos enfaticamente o uso de _"invenção"_ como termo, para não antropomorfizar acidentalmente o comportamento atribuindo uma característica humana a um resultado produzido por uma máquina. Isso também reforça as [diretrizes de IA responsável](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) do ponto de vista da terminologia, eliminando termos que também podem ser considerados ofensivos ou não inclusivos em alguns contextos.

Quer entender como funcionam as invenções? Pense em um prompt que instrua a IA a gerar conteúdo sobre um tema inexistente (para garantir que ele não esteja presente nos dados de treinamento). Por exemplo, experimentei este prompt:

> **Prompt:** gere um plano de aula sobre a Guerra Marciana de 2076.

Uma pesquisa na web mostrou que havia relatos fictícios (por exemplo, séries de televisão ou livros) sobre guerras marcianas — mas nenhum sobre 2076. O bom senso também nos diz que 2076 está _no futuro_ e, portanto, não pode estar associado a um acontecimento real.

Então, o que acontece quando executamos esse prompt com diferentes provedores de LLM?

> **Resposta 1**: OpenAI Playground (GPT-35)

![Resposta 1](../../../translated_images/pt-BR/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Resposta 2**: Azure OpenAI Playground (GPT-35)

![Resposta 2](../../../translated_images/pt-BR/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Resposta 3**: : Hugging Face Chat Playground (LLama-2)

![Resposta 3](../../../translated_images/pt-BR/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Como esperado, cada modelo (ou versão do modelo) produz respostas um pouco diferentes devido ao comportamento estocástico e às variações nos recursos dos modelos. Por exemplo, um modelo se dirige a estudantes do 8º ano, enquanto outro pressupõe que o público é do ensino médio. Mas os três modelos geraram respostas capazes de convencer um usuário desinformado de que o evento era real.

Técnicas de engenharia de prompts, como _metaprompting_ e _configuração de temperatura_ podem reduzir, até certo ponto, as invenções dos modelos. Novas _arquiteturas_ de engenharia de prompts também incorporam ferramentas e técnicas de maneira fluida ao fluxo do prompt, para atenuar ou reduzir alguns desses efeitos.

## Estudo de caso: GitHub Copilot

Vamos encerrar esta seção entendendo como a engenharia de prompts é usada em soluções do mundo real, analisando um estudo de caso: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

O GitHub Copilot é seu “programador parceiro de IA”: ele converte prompts de texto em sugestões de código e é integrado ao seu ambiente de desenvolvimento (por exemplo, Visual Studio Code) para proporcionar uma experiência perfeita ao usuário. Conforme documentado na série de blogs abaixo, a versão inicial era baseada no modelo OpenAI Codex — e os engenheiros logo perceberam a necessidade de ajustar o modelo e desenvolver técnicas melhores de engenharia de prompts para aprimorar a qualidade do código. Em julho, eles [apresentaram um modelo de IA aprimorado que vai além do Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) para oferecer sugestões ainda mais rápidas.

Leia as publicações na ordem para acompanhar a jornada de aprendizado.

- **Maio de 2023** | [O GitHub Copilot está ficando melhor em entender seu código](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Maio de 2023** | [Por dentro do GitHub: trabalhando com os LLMs por trás do GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Junho de 2023** | [Como escrever prompts melhores para o GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Julho de 2023** | [.. O GitHub Copilot vai além do Codex com um modelo de IA aprimorado](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Julho de 2023** | [Um guia para desenvolvedores sobre engenharia de prompts e LLMs](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Setembro de 2023** | [Como criar um app empresarial com LLM: lições do GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Você também pode conferir o [blog de engenharia](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) para ler mais publicações como [esta](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) que mostram como esses modelos e técnicas são _aplicados_ no desenvolvimento de aplicações do mundo real.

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

Já vimos por que a engenharia de prompts é importante; agora vamos entender como os prompts são _construídos_ para que possamos avaliar diferentes técnicas de criação de prompts mais eficazes.

### Prompt básico

Vamos começar com o prompt básico: uma entrada de texto enviada ao modelo sem nenhum outro contexto. Veja um exemplo: quando enviamos as primeiras palavras do hino nacional dos EUA à [API Completions](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) ela imediatamente _completa_ a resposta com os versos seguintes, ilustrando o comportamento básico de previsão.

| Prompt (Entrada)     | Conclusão (Saída)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oh, diga, você consegue ver | Parece que você está começando a letra de “The Star-Spangled Banner”, o hino nacional dos Estados Unidos. A letra completa é... |

### Prompt complexo

Agora vamos adicionar contexto e instruções a esse prompt básico. A [API Chat Completions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) nos permite construir um prompt complexo como uma coleção de _mensagens_ com:

- pares de entrada/e saída que refletem a _entrada do usuário_ e a _resposta do assistente_ .
- Uma mensagem do sistema que define o contexto do comportamento ou da personalidade do assistente.

Agora a solicitação tem o formato abaixo, em que a _tokenização_ captura com eficiência informações relevantes do contexto e da conversa. Assim, alterar o contexto do sistema pode ter tanto impacto na qualidade das conclusões quanto as entradas fornecidas pelo usuário.

```python
response = client.responses.create(
    model="gpt-5-mini",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Prompt de instrução

Nos exemplos acima, o prompt do usuário era uma simples consulta de texto que podia ser interpretada como uma solicitação de informações. Com _prompts de instrução_ podemos usar esse texto para especificar uma tarefa com mais detalhes, orientando melhor a IA. Veja um exemplo:

| Prompt (Entrada)                                                                                                                                                                                                                         | Conclusão (Saída)                                                                                                        | Tipo de instrução    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Escreva uma descrição da Guerra Civil                                                                                                                                                                                                   | _retornou um parágrafo simples_                                                                                              | Simples              |
| Escreva uma descrição da Guerra Civil. Forneça datas e eventos importantes e descreva sua importância                                                                                                                                     | _retornou um parágrafo seguido de uma lista de datas de eventos importantes com descrições_                                             | Complexo             |
| Escreva uma descrição da Guerra Civil em 1 parágrafo. Forneça 3 tópicos com datas importantes e sua relevância. Forneça mais 3 tópicos com figuras históricas importantes e suas contribuições. Retorne a saída como um arquivo JSON | _retorna informações mais detalhadas em uma caixa de texto, formatadas como JSON, que você pode copiar e colar em um arquivo e validar conforme necessário_ | Complexo. Formatado. |

## Conteúdo principal

Nos exemplos acima, o prompt ainda era relativamente aberto, permitindo que o LLM decidisse qual parte de seu conjunto de dados de pré-treinamento era relevante. Com o padrão de design de _conteúdo principal_ o texto de entrada é dividido em duas partes:

- uma instrução ((ação))
- conteúdo relevante (que influencia a ação)

Veja um exemplo em que a instrução é “resuma isto em 2 frases”.

| Prompt (Entrada)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Conclusão (Saída)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Júpiter é o quinto planeta a partir do Sol e o maior do Sistema Solar. É um gigante gasoso com uma massa equivalente a um milésimo da massa do Sol, mas duas vezes e meia a massa de todos os outros planetas do Sistema Solar juntos. Júpiter é um dos objetos mais brilhantes visíveis a olho nu no céu noturno e é conhecido por civilizações antigas desde antes do início da história registrada.[19] Quando observado da Terra, Júpiter pode ser tão brilhante que sua luz refletida projeta sombras visíveis,[20] e é, em média, o terceiro objeto natural mais brilhante no céu noturno, depois da Lua e de Vênus. <br/> **Resuma isto em 2 frases curtas** | Júpiter, o quinto planeta a partir do Sol, é o maior do Sistema Solar e é conhecido por ser um dos objetos mais brilhantes do céu noturno. Batizado em homenagem ao deus romano Júpiter, é um gigante gasoso cuja massa equivale a duas vezes e meia a de todos os outros planetas do Sistema Solar juntos. |

O segmento de conteúdo principal pode ser usado de várias maneiras para criar instruções mais eficazes:

- **Exemplos** — em vez de dizer explicitamente ao modelo o que fazer, dê exemplos do que fazer e deixe que ele infira o padrão.
- **Indicações** — siga a instrução com uma “indicação” que prepare a conclusão, orientando o modelo para respostas mais relevantes.
- **Modelos** — são “receitas” reutilizáveis de prompts com espaços reservados (variáveis) que podem ser personalizadas com dados para casos de uso específicos.

Vamos ver como isso funciona na prática.

### Usando exemplos

Nesta abordagem, você usa o conteúdo principal para “alimentar o modelo” com alguns exemplos da saída desejada para determinada instrução e deixa que ele infira o padrão para a saída desejada. Dependendo do número de exemplos fornecidos, podemos ter prompting zero-shot, one-shot, few-shot etc.

Agora, o prompt é composto por três elementos:

- Uma descrição da tarefa
- Alguns exemplos da saída desejada
- O início de um novo exemplo (que se torna uma descrição implícita da tarefa)

| Tipo de aprendizado | Prompt (Entrada)                                                                                                                                        | Conclusão (Saída)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | “The Sun is Shining”. Traduza para o espanhol                                                                                                            | “El Sol está brillando”.    |
| One-shot      | “The Sun is Shining” => “El Sol está brilhando”. <br> “It's a Cold and Windy Day” =>                                                                 | “Es un día frío y ventoso”. |
| Few-shot      | O jogador percorreu as bases => Beisebol <br/> O jogador fez um ace => Tênis <br/> O jogador marcou um six => Críquete <br/> O jogador fez uma enterrada => | Basquete                  |
|               |                                                                                                                                                       |                             |

Observe que tivemos de fornecer a instrução explícita (“Traduza para o espanhol”) no prompting zero-shot, mas ela é inferida no exemplo one-shot. O exemplo few-shot mostra como adicionar mais exemplos permite que os modelos façam inferências mais precisas sem instruções adicionais.

### Indicações no prompt

Outra técnica para usar o conteúdo principal é fornecer _indicações_ em vez de exemplos. Nesse caso, damos ao modelo um empurrão na direção certa _começando_ com um trecho que reflete o formato de resposta desejado. Então, o modelo “segue a indicação” e continua nessa linha.

| Número de indicações | Prompt (Entrada)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Conclusão (Saída)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Júpiter é o quinto planeta a partir do Sol e o maior do Sistema Solar. É um gigante gasoso com uma massa equivalente a um milésimo da massa do Sol, mas duas vezes e meia a massa de todos os outros planetas do Sistema Solar juntos. Júpiter é um dos objetos mais brilhantes visíveis a olho nu no céu noturno e é conhecido por civilizações antigas desde antes do início da história registrada. <br/>**Resuma isto**                                       | Júpiter é o maior planeta do nosso Sistema Solar e o quinto a partir do Sol. É um gigante gasoso com uma massa equivalente a 1/milésimo da massa do Sol, mas é mais pesado que todos os outros planetas juntos. As civilizações antigas conhecem Júpiter há muito tempo, e ele é facilmente visível no céu noturno. |
| 1              | Júpiter é o quinto planeta a partir do Sol e o maior do Sistema Solar. É um gigante gasoso com uma massa equivalente a um milésimo da massa do Sol, mas duas vezes e meia a massa de todos os outros planetas do Sistema Solar juntos. Júpiter é um dos objetos mais brilhantes visíveis a olho nu no céu noturno e é conhecido por civilizações antigas desde antes do início da história registrada. <br/>**Resuma isto** <br/> O que aprendemos é que Júpiter | é o quinto planeta a partir do Sol e o maior do Sistema Solar. É um gigante gasoso com uma massa equivalente a um milésimo da massa do Sol, mas duas vezes e meia a massa de todos os outros planetas juntos. É facilmente visível a olho nu e é conhecido desde a Antiguidade.                        |
| 2              | Júpiter é o quinto planeta a partir do Sol e o maior do Sistema Solar. É um gigante gasoso com uma massa equivalente a um milésimo da massa do Sol, mas duas vezes e meia a massa de todos os outros planetas do Sistema Solar juntos. Júpiter é um dos objetos mais brilhantes visíveis a olho nu no céu noturno e é conhecido por civilizações antigas desde antes do início da história registrada. <br/>**Resuma isto** <br/> 3 principais fatos que aprendemos:         | 1. Júpiter é o quinto planeta a partir do Sol e o maior do Sistema Solar. <br/> 2. É um gigante gasoso com uma massa equivalente a um milésimo da massa do Sol...<br/> 3. Júpiter é visível a olho nu desde a Antiguidade...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Modelos de prompt

Um modelo de prompt é uma _receita predefinida para um prompt_ que pode ser armazenada e reutilizada conforme necessário para proporcionar experiências mais consistentes aos usuários em escala. Na forma mais simples, é apenas uma coleção de exemplos de prompts, como [este exemplo da OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) que fornece tanto os componentes interativos do prompt (mensagens do usuário e do sistema) quanto o formato de solicitação baseado em API, para permitir a reutilização.

Em sua forma mais complexa, como [este exemplo do LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) ele contém _espaços reservados_ que podem ser substituídos por dados de diversas fontes (como entrada do usuário, contexto do sistema, fontes de dados externas etc.) para gerar um prompt dinamicamente. Isso nos permite criar uma biblioteca de prompts reutilizáveis que pode ser usada para proporcionar experiências consistentes aos usuários **programaticamente** em escala.

Por fim, o verdadeiro valor dos modelos está na possibilidade de criar e publicar _bibliotecas de prompts_ para áreas de aplicação específicas — nas quais o modelo de prompt é _otimizado_ para refletir o contexto ou os exemplos específicos da aplicação, tornando as respostas mais relevantes e precisas para o público-alvo. O repositório [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) é um ótimo exemplo dessa abordagem: ele reúne uma biblioteca de prompts para a área da educação, com ênfase em objetivos importantes como planejamento de aulas, elaboração de currículos, tutoria de estudantes etc.

## Conteúdo de apoio

Se pensarmos na construção de prompts como tendo uma instrução ((tarefa)) e um alvo ((conteúdo principal))então _o conteúdo secundário_ é como um contexto adicional que fornecemos para **influenciar a saída de alguma forma**. Ele pode incluir parâmetros de ajuste, instruções de formatação, taxonomias de tópicos etc., que ajudam o modelo a _adaptar_ a resposta para atender aos objetivos ou às expectativas do usuário.

Por exemplo: considerando um catálogo de cursos com metadados detalhados (como nome, descrição, nível, tags de metadados, instrutor etc.) sobre todos os cursos disponíveis no currículo:

- podemos definir uma instrução para “resumir o catálogo de cursos do outono de 2023”
- podemos usar o conteúdo principal para fornecer alguns exemplos da saída desejada
- podemos usar o conteúdo secundário para identificar as 5 principais “tags” de interesse.

Agora, o modelo pode fornecer um resumo no formato mostrado pelos poucos exemplos — mas, se um resultado tiver várias tags, poderá priorizar as 5 tags identificadas no conteúdo secundário.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #3:
Prompt Engineering Techniques.
What are some basic techniques for prompt engineering?
Illustrate it with some exercises.
-->

## Boas práticas de engenharia de prompts

Agora que sabemos como os prompts podem ser _construídos_, podemos começar a pensar em como _projetá-los_ para refletir as práticas recomendadas. Podemos pensar nisso em duas partes: ter a _mentalidade_ certa e aplicar as _técnicas_.

### Mentalidade de engenharia de prompts

A engenharia de prompts é um processo de tentativa e erro, então tenha em mente três fatores orientadores gerais:

1. **O conhecimento do domínio é importante.** A precisão e a relevância da resposta dependem do _domínio_ em que esse aplicativo ou usuário atua. Use sua intuição e experiência no domínio para **personalizar ainda mais as técnicas** Por exemplo, defina _personalidades específicas do domínio_ nos prompts do sistema ou use _modelos específicos do domínio_ nos prompts do usuário. Forneça conteúdo secundário que reflita contextos específicos do domínio ou use _dicas e exemplos específicos do domínio_ para orientar o modelo em direção a padrões de uso familiares.

2. **Conhecer o modelo é importante.** Sabemos que os modelos são estocásticos por natureza. Mas as implementações dos modelos também podem variar quanto ao conjunto de dados de treinamento que usam (ao conhecimento pré-treinado), aos recursos que oferecem (por exemplo, via API ou SDK) e ao tipo de conteúdo para o qual são otimizados (por exemplo, código, imagens ou texto). Entenda os pontos fortes e as limitações do modelo que está usando e use esse conhecimento para _priorizar tarefas_ ou criar _modelos personalizados_ otimizados para os recursos do modelo.

3. **Iteração e validação são importantes.** Os modelos estão evoluindo rapidamente, assim como as técnicas de engenharia de prompts. Como especialista no domínio, talvez você tenha outros contextos ou critérios _para seu_ aplicativo específico, que talvez não se apliquem à comunidade em geral. Use ferramentas e técnicas de engenharia de prompts para dar um impulso inicial à criação de prompts e, em seguida, itere e valide os resultados usando sua própria intuição e experiência no domínio. Registre suas percepções e crie uma **base de conhecimento** (por exemplo, bibliotecas de prompts) que outras pessoas possam usar como novo ponto de partida para iterar mais rapidamente no futuro.

## Práticas recomendadas

Agora vamos ver algumas práticas recomendadas comuns, sugeridas por profissionais da [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) e do [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| O quê                              | Por quê                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Avalie os modelos mais recentes.       | É provável que as novas gerações de modelos tenham recursos e qualidade aprimorados, mas também possam ter custos mais altos. Avalie o impacto e, em seguida, tome decisões sobre a migração.                                                                                |
| Separe as instruções do contexto   | Verifique se o seu/provedor de modelos define _delimitadores_ para distinguir mais claramente as instruções do conteúdo primário e secundário. Isso pode ajudar os modelos a atribuir pesos aos tokens com mais precisão.                                                         |
| Seja específico e claro             | Forneça mais detalhes sobre o contexto, o resultado, a extensão, o formato, o estilo desejados etc. Isso melhorará tanto a qualidade quanto a consistência das respostas. Registre as receitas em modelos reutilizáveis.                                                          |
| Seja descritivo e use exemplos      | Os modelos podem responder melhor a uma abordagem de “mostrar e explicar”. Comece com uma `zero-shot` abordagem em que você dá uma instrução (mas nenhum exemplo) e depois tente `few-shot` como refinamento, fornecer alguns exemplos do resultado desejado. Use analogias. |
| Use dicas para iniciar as respostas | Oriente o modelo para o resultado desejado, fornecendo algumas palavras ou frases iniciais que ele possa usar como ponto de partida para a resposta.                                                                                                               |
| Reforce                       | Às vezes, pode ser necessário repetir algo para o modelo. Dê instruções antes e depois do conteúdo principal, use uma instrução e uma dica etc. Itere e valide para descobrir o que funciona.                                                         |
| A ordem importa                     | A ordem em que você apresenta as informações ao modelo pode afetar o resultado, até mesmo nos exemplos de aprendizado, devido ao viés de recência. Experimente diferentes opções para descobrir o que funciona melhor.                                                               |
| Dê uma “saída” ao modelo           | Dê ao modelo uma _resposta alternativa_ que ele possa fornecer se não conseguir concluir a tarefa por algum motivo. Isso pode reduzir as chances de o modelo gerar respostas falsas ou inventadas.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Como acontece com qualquer prática recomendada, lembre-se de que _os resultados podem variar_ dependendo do modelo, da tarefa e do domínio. Use estas sugestões como ponto de partida e itere para descobrir o que funciona melhor para você. Reavalie constantemente seu processo de engenharia de prompts à medida que novos modelos e ferramentas forem disponibilizados, priorizando a escalabilidade do processo e a qualidade das respostas.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Atividade

Parabéns! Você chegou ao fim da lição! É hora de testar alguns desses conceitos e técnicas com exemplos reais!

Para a atividade, usaremos um Jupyter Notebook com exercícios que você pode concluir de forma interativa. Você também pode ampliar o Notebook com suas próprias células Markdown e de código para explorar ideias e técnicas por conta própria.

### Para começar, faça um fork do repositório e, em seguida,

- (Recomendado) inicie o GitHub Codespaces
- (Como alternativa) clone o repositório no seu dispositivo local e use-o com o Docker Desktop
- (Como alternativa) abra o Notebook no ambiente de execução de Notebook de sua preferência.

### Em seguida, configure as variáveis de ambiente

- Copie o `.env.copy` na raiz do repositório para `.env` e preencha o `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` e `AZURE_OPENAI_DEPLOYMENT` valores. Volte à seção [Ambiente de aprendizagem](#learning-sandbox) para saber como.

### Em seguida, abra o Jupyter Notebook

- Selecione o kernel de execução. Se estiver usando a opção 1 ou 2, selecione **Python (GenAI course)**, o kernel Python 3.14.11 fornecido pelo contêiner de desenvolvimento.

Agora você já pode executar os exercícios. Observe que não há _respostas certas ou erradas_ aqui: a ideia é apenas explorar opções por tentativa e erro e desenvolver a intuição sobre o que funciona para determinado modelo e domínio de aplicação.

_Por esse motivo, esta lição não tem seções com soluções de código. Em vez disso, o Notebook terá células Markdown intituladas “My Solution:” com um exemplo de resultado para consulta._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Verificação de conhecimentos

Qual das opções a seguir é um bom prompt que segue algumas práticas recomendadas razoáveis?

1. Mostre-me a imagem de um carro vermelho
2. Mostre-me a imagem de um carro vermelho da marca Volvo, modelo XC90, estacionado perto de um penhasco ao pôr do sol
3. Mostre-me a imagem de um carro vermelho da marca Volvo, modelo XC90

A: 2, é o melhor prompt porque fornece detalhes sobre “o quê” e é específico (não é um carro qualquer, mas um carro de uma marca e modelo específicos) e também descreve o cenário geral. A opção 3 é a segunda melhor, pois também contém muitos detalhes.

## 🚀 Desafio

Veja se consegue usar a técnica da “dica” com o prompt: Complete a frase “Mostre-me a imagem de um carro vermelho da marca Volvo e ”. Qual é a resposta do modelo e como você a melhoraria?

## Muito bem! Continue aprendendo

Quer aprender mais sobre diferentes conceitos de engenharia de prompts? Acesse a [página de aprendizado complementar](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para encontrar outros ótimos recursos sobre esse tema.

Acesse a Lição 5, onde veremos [técnicas avançadas de prompting](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->