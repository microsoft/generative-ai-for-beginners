# Fundamentos de Engenharia de Prompts

[![Fundamentos de Engenharia de Prompts](../../../translated_images/pt-PT/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Introdução
Este módulo aborda conceitos e técnicas essenciais para criar prompts eficazes em modelos de IA generativa. A forma como escreve o seu prompt para um LLM também é importante. Um prompt cuidadosamente elaborado pode proporcionar uma resposta de melhor qualidade. Mas o que significam exatamente termos como _prompt_ e _engenharia de prompts_ ? E como posso melhorar o prompt de _entrada_ que envio ao LLM? Estas são as perguntas a que tentaremos responder neste capítulo e no próximo.

_A IA generativa_ é capaz de criar conteúdo novo (por exemplo, texto, imagens, áudio, código, etc.) em resposta aos pedidos dos utilizadores. Consegue fazê-lo recorrendo a _Grandes Modelos de Linguagem_ como o GPT da OpenAI («Generative Pre-trained Transformer») que são treinados para utilizar linguagem natural e código.

Os utilizadores podem agora interagir com estes modelos através de formas familiares, como o chat, sem precisarem de conhecimentos técnicos ou formação. Os modelos baseiam-se em _prompts_ — os utilizadores enviam uma entrada de texto, um (prompt,) e recebem uma resposta da IA, a (conclusão). Podem então «conversar com a IA» iterativamente, em conversas com várias interações, aperfeiçoando o prompt até a resposta corresponder às suas expectativas.

Os «prompts» passam agora a ser a principal _interface de programação_ das aplicações de IA generativa, indicando aos modelos o que devem fazer e influenciando a qualidade das respostas devolvidas. A «Engenharia de Prompts» é um campo de estudo em rápido crescimento que se centra na _conceção e otimização_ de prompts para fornecer respostas consistentes e de qualidade em grande escala.

## Objetivos de aprendizagem

Nesta lição, vamos aprender o que é a Engenharia de Prompts, porque é importante e como podemos criar prompts mais eficazes para um determinado modelo e objetivo de aplicação. Vamos compreender os conceitos fundamentais e as práticas recomendadas da engenharia de prompts, bem como conhecer um ambiente interativo de «sandbox» com Jupyter Notebooks, onde podemos ver estes conceitos aplicados a exemplos reais.

No final desta lição, seremos capazes de:

1. Explicar o que é a engenharia de prompts e porque é importante.
2. Descrever os componentes de um prompt e a forma como são utilizados.
3. Aprender práticas recomendadas e técnicas de engenharia de prompts.
4. Aplicar as técnicas aprendidas a exemplos reais, utilizando um ponto final da OpenAI.

## Termos principais

Engenharia de Prompts: prática de conceber e aperfeiçoar entradas para orientar os modelos de IA na produção dos resultados pretendidos.
Tokenização: processo de conversão de texto em unidades mais pequenas, denominadas tokens, que um modelo consegue compreender e processar.
LLMs ajustados por instruções: Grandes Modelos de Linguagem (LLMs) que foram ajustados com instruções específicas para melhorar a precisão e a relevância das respostas.

## Ambiente de experimentação

Atualmente, a engenharia de prompts é mais uma arte do que uma ciência. A melhor forma de desenvolver a nossa intuição nesta área é _praticar mais_ e adotar uma abordagem de tentativa e erro que combine conhecimentos especializados no domínio da aplicação com técnicas recomendadas e otimizações específicas de cada modelo.

O Jupyter Notebook que acompanha esta lição oferece um ambiente de _experimentação_ onde pode pôr em prática aquilo que vai aprendendo — à medida que avança ou como parte do desafio de código no final. Para executar os exercícios, vai precisar de:

1. **Uma chave de API do Azure OpenAI** — o ponto final do serviço para um LLM implementado.
2. **Um ambiente de execução Python** — onde o Notebook possa ser executado.
3. **Variáveis de ambiente locais** - _conclua agora os passos de [CONFIGURAÇÃO](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) para se preparar_.

O notebook inclui _exercícios iniciais_ — mas incentivamo-lo a acrescentar as suas próprias _descrições em Markdown_ (e) pedidos de prompt em _Código_ (para experimentar mais exemplos ou ideias e desenvolver a sua intuição para a conceção de prompts.) para experimentar mais exemplos ou ideias e desenvolver a sua intuição para a conceção de prompts.

## Guia ilustrado

Quer ter uma visão geral do conteúdo desta lição antes de começar? Consulte este guia ilustrado, que apresenta os principais tópicos abordados e as ideias essenciais a considerar em cada um. O roteiro da lição conduz-nos desde a compreensão dos conceitos fundamentais e dos desafios até à forma de os abordar com técnicas de engenharia de prompts e práticas recomendadas adequadas. Tenha em conta que a secção «Técnicas avançadas» deste guia diz respeito a conteúdos abordados no _próximo_ capítulo deste currículo.

![Guia ilustrado de Engenharia de Prompts](../../../translated_images/pt-PT/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## A nossa startup

Agora, vamos falar sobre a forma como _este tema_ se relaciona com a missão da nossa startup de [promover a inovação da IA na educação](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Queremos criar aplicações com IA para _aprendizagem personalizada_ — por isso, vamos pensar na forma como os diferentes utilizadores da nossa aplicação poderão «conceber» prompts:

- **Administradores** poderão pedir à IA que _analise os dados curriculares para identificar lacunas na cobertura dos conteúdos_. A IA pode resumir os resultados ou visualizá-los com código.
- **Docentes** poderão pedir à IA que _crie um plano de aula para um público-alvo e um tema específicos_. A IA pode criar o plano personalizado num formato especificado.
- **Alunos** poderão pedir à IA que _os ajude a aprender uma matéria difícil_. A IA pode agora orientar os alunos com aulas, pistas e exemplos adaptados ao seu nível.

Isto é apenas o começo. Consulte [Prompts para a educação](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) — uma biblioteca de prompts de código aberto, selecionados por especialistas em educação — para ter uma ideia mais abrangente das possibilidades! _Experimente executar alguns desses prompts no ambiente de experimentação ou utilizar o OpenAI Playground para ver o que acontece!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## O que é a Engenharia de Prompts?

Começámos esta lição por definir **Engenharia de Prompts** como o processo de _conceber e otimizar_ entradas de texto, ou (prompts,) para fornecer respostas consistentes e de qualidade, ou (conclusões,) para um determinado objetivo de aplicação e modelo. Podemos considerar que este processo tem duas etapas:

- _conceber_ o prompt inicial para um determinado modelo e objetivo
- _aperfeiçoar_ iterativamente o prompt para melhorar a qualidade da resposta

Este processo envolve necessariamente tentativa e erro, e requer intuição e esforço por parte do utilizador para obter resultados ideais. Então, porque é importante? Para responder a essa pergunta, temos primeiro de compreender três conceitos:

- _Tokenização_ = a forma como o modelo «vê» o prompt
- _LLMs de base_ = a forma como o modelo de base «processa» um prompt
- _LLMs ajustados por instruções_ = a forma como o modelo pode agora reconhecer «tarefas»

### Tokenização

Um LLM vê os prompts como uma _sequência de tokens_ em que diferentes modelos (ou versões de um modelo) podem tokenizar o mesmo prompt de formas diferentes. Como os LLMs são treinados com tokens (e não com texto simples), a forma como os prompts são tokenizados tem um impacto direto na qualidade da resposta gerada.

Para perceber melhor como funciona a tokenização, experimente ferramentas como o [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) apresentado abaixo. Copie o seu prompt e veja como é convertido em tokens, prestando atenção à forma como são tratados os espaços em branco e os sinais de pontuação. Tenha em conta que este exemplo apresenta um LLM mais antigo, o (GPT-3) — por isso, experimentar com um modelo mais recente poderá produzir um resultado diferente.

![Tokenização](../../../translated_images/pt-PT/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Conceito: Modelos de base

Depois de o prompt ser tokenizado, um [LLM de base](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) prevê qual poderá ser o token seguinte. Durante o **pré-treino,**, aprende padrões a partir de grandes coleções de texto. Em seguida, utiliza esses padrões para continuar um prompt, um token de cada vez, até atingir uma condição de paragem. Este treino constitui uma base para outras tarefas, mas, por si só, não ensina o modelo a seguir instruções de forma fiável.

Quer ver como funciona a conclusão baseada em prompts? Introduza o prompt acima no [Microsoft Foundry playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) com as definições predefinidas. O sistema está configurado para tratar os prompts como pedidos de informação, pelo que deverá ver uma conclusão que corresponda a este contexto.

Mas e se o utilizador quisesse ver algo específico que cumprisse determinados critérios ou o objetivo de uma tarefa? É aqui que entram em cena os LLMs _ajustados por instruções._ LLMs ajustados por instruções.

![Conclusão de chat de um LLM de base](../../../translated_images/pt-PT/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Conceito: LLMs ajustados por instruções

Um [LLM ajustado por instruções](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) parte de um modelo de base e é treinado adicionalmente com exemplos de instruções e respostas úteis. Esta etapa, denominada **ajuste fino supervisionado,**, ajuda o modelo a aprender a responder a um pedido, em vez de simplesmente continuar o texto.

O treino adicional pode utilizar **Aprendizagem por reforço com feedback humano ((RLHF),)**, que utiliza as comparações entre respostas feitas por pessoas para orientar o modelo no sentido de fornecer respostas mais úteis. Estas etapas de treino melhoram o seguimento de instruções, mas não garantem que todas as respostas estejam corretas.

Vamos experimentar: volte ao prompt acima, mas altere agora a _mensagem do sistema_ para fornecer a seguinte instrução como contexto:

> _Resuma o conteúdo que lhe é fornecido para um aluno do segundo ano. Limite o resultado a um parágrafo com 3 a 5 tópicos._

Repare como o resultado está agora ajustado ao objetivo e ao formato pretendidos. Um docente pode utilizar diretamente esta resposta nos diapositivos da aula.

![Conclusão de chat de um LLM ajustado por instruções](../../../translated_images/pt-PT/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Porque precisamos da Engenharia de Prompts?

Agora que sabemos como os prompts são processados pelos LLMs, vamos falar sobre _porque_ precisamos da engenharia de prompts. A resposta está no facto de os LLMs atuais apresentarem vários desafios que tornam mais difícil obter _conclusões fiáveis e consistentes_ sem investir na elaboração e otimização dos prompts. Por exemplo:

1. **As respostas dos modelos são estocásticas.** O _mesmo prompt_ provavelmente produzirá respostas diferentes com modelos ou versões de modelos diferentes. E até poderá produzir resultados diferentes com o _mesmo modelo_ em momentos diferentes. _As técnicas de engenharia de prompts podem ajudar-nos a minimizar estas variações, proporcionando melhores salvaguardas_.

1. **Os modelos podem inventar respostas.** Os modelos são pré-treinados com _conjuntos de dados grandes, mas finitos,_ o que significa que não têm conhecimentos sobre conceitos fora do âmbito desse treino. Por conseguinte, podem produzir conclusões incorretas, inventadas ou diretamente contraditórias com factos conhecidos. _As técnicas de engenharia de prompts ajudam os utilizadores a identificar e reduzir estas invenções, por exemplo, pedindo à IA citações ou raciocínio_.

1. **As capacidades dos modelos variam.** Os modelos ou as gerações mais recentes terão capacidades mais avançadas, mas também apresentarão particularidades e compromissos próprios em termos de custo e complexidade. _A engenharia de prompts pode ajudar-nos a desenvolver práticas recomendadas e fluxos de trabalho que abstraem as diferenças e se adaptam de forma escalável e fluida aos requisitos específicos de cada modelo_.

Vejamos como isto funciona no OpenAI Playground ou no Azure OpenAI Playground:

- Utilize o mesmo prompt com diferentes implementações de LLM (por exemplo, OpenAI, Azure OpenAI, Hugging Face) — reparou nas variações?
- Utilize o mesmo prompt várias vezes com a _mesma_ implementação de LLM (por exemplo, Azure OpenAI Playground) — em que diferiram estas variações?

### Exemplo de invenções

Neste curso, utilizamos o termo **"invenção"** para designar o fenómeno em que os LLMs geram, por vezes, informações factualmente incorretas devido a limitações no seu treino ou a outras restrições. Também poderá ter encontrado o termo _"alucinações"_ em artigos populares ou trabalhos de investigação. No entanto, recomendamos vivamente a utilização do termo _"invenção,"_ para evitar antropomorfizar acidentalmente este comportamento, atribuindo uma característica humana a um resultado gerado por uma máquina. Isto também reforça [as diretrizes de IA responsável](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) no que diz respeito à terminologia, eliminando termos que também possam ser considerados ofensivos ou não inclusivos em determinados contextos.

Quer perceber melhor como funcionam as invenções? Pense num prompt que peça à IA para gerar conteúdo sobre um tema inexistente, (para garantir que não se encontra no conjunto de dados de treino). Por exemplo, experimentei este prompt:

> **Prompt:** crie um plano de aula sobre a Guerra Marciana de 2076.

Uma pesquisa na Web mostrou-me que existiam relatos fictícios (por exemplo, séries de televisão ou livros) sobre guerras marcianas, mas nenhum de 2076. O senso comum também nos diz que 2076 é _no futuro_ e, por isso, não pode estar associado a um acontecimento real.

O que acontece, então, quando executamos este prompt com diferentes fornecedores de LLM?

> **Resposta 1**: OpenAI Playground (GPT-35)

![Resposta 1](../../../translated_images/pt-PT/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Resposta 2**: Azure OpenAI Playground (GPT-35)

![Resposta 2](../../../translated_images/pt-PT/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Resposta 3**: : Hugging Face Chat Playground (LLama-2)

![Resposta 3](../../../translated_images/pt-PT/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Como seria de esperar, cada modelo (ou versão de modelo) produz respostas ligeiramente diferentes devido ao comportamento estocástico e às variações nas capacidades dos modelos. Por exemplo, um modelo dirige-se a um público do 8.º ano, enquanto outro pressupõe que o público é constituído por alunos do ensino secundário. No entanto, os três modelos geraram respostas que poderiam convencer um utilizador desinformado de que o acontecimento era real.

Técnicas de engenharia de prompts, como a _metaprompting_ e a _configuração da temperatura,_ podem reduzir, até certo ponto, as invenções dos modelos. As novas _arquiteturas_ de engenharia de prompts também integram de forma fluida novas ferramentas e técnicas no fluxo do prompt, para atenuar ou reduzir alguns destes efeitos.

## Estudo de caso: GitHub Copilot

Vamos terminar esta secção com uma ideia de como a engenharia de prompts é utilizada em soluções do mundo real, analisando um estudo de caso: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

O GitHub Copilot é o seu «programador-par de IA»: converte instruções de texto em sugestões de código e está integrado no seu ambiente de desenvolvimento (por exemplo, o Visual Studio Code) para uma experiência de utilização perfeita. Conforme documentado na série de artigos abaixo, a primeira versão baseava-se no modelo OpenAI Codex — os engenheiros rapidamente perceberam que era necessário ajustar o modelo e desenvolver melhores técnicas de engenharia de prompts para melhorar a qualidade do código. Em julho, [apresentaram um modelo de IA melhorado, que vai além do Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) para sugestões ainda mais rápidas.

Leia os artigos por ordem para acompanhar o percurso de aprendizagem.

- **maio de 2023** | [O GitHub Copilot está a melhorar a compreensão do seu código](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **maio de 2023** | [Por dentro do GitHub: trabalhar com os LLMs que estão na base do GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **junho de 2023** | [Como escrever melhores prompts para o GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **julho de 2023** | [.. O GitHub Copilot vai além do Codex com um modelo de IA melhorado](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **julho de 2023** | [Um guia para programadores sobre engenharia de prompts e LLMs](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **setembro de 2023** | [Como criar uma aplicação LLM empresarial: lições do GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Também pode consultar o [blog de engenharia](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) para ler mais artigos como [este](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) que mostra como estes modelos e técnicas são _aplicados_ para desenvolver aplicações do mundo real.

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

Já vimos porque é importante a engenharia de prompts — agora vamos perceber como os prompts são _construídos_ para podermos avaliar diferentes técnicas e criar prompts mais eficazes.

### Prompt básico

Comecemos pelo prompt básico: uma entrada de texto enviada ao modelo sem qualquer outro contexto. Eis um exemplo: quando enviamos as primeiras palavras do hino nacional dos EUA à [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) esta _completa imediatamente_ a resposta com as linhas seguintes, ilustrando o comportamento básico de previsão.

| Prompt (Entrada)     | Conclusão (Saída)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oh say can you see | Parece que está a começar a letra de «The Star-Spangled Banner», o hino nacional dos Estados Unidos. A letra completa é ... |

### Prompt complexo

Agora, vamos acrescentar contexto e instruções ao prompt básico. A [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) permite-nos construir um prompt complexo como um conjunto de _mensagens_ com:

- pares de/entrada e saída que refletem a _entrada do_ utilizador e a _resposta do_ assistente.
- Uma mensagem de sistema que define o contexto do comportamento ou da personalidade do assistente.

O pedido assume agora a forma abaixo, em que a _tokenização_ capta eficazmente informações relevantes do contexto e da conversa. Assim, alterar o contexto do sistema pode ter tanto impacto na qualidade das conclusões como as entradas fornecidas pelo utilizador.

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

Nos exemplos anteriores, o prompt do utilizador era uma simples consulta de texto, que podia ser interpretada como um pedido de informação. Com os prompts de _instrução_ podemos usar esse texto para especificar uma tarefa com mais detalhe, dando melhores orientações à IA. Eis um exemplo:

| Prompt (Entrada)                                                                                                                                                                                                                         | Conclusão (Saída)                                                                                                        | Tipo de instrução    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Escreva uma descrição da Guerra Civil                                                                                                                                                                                                   | _devolveu um parágrafo simples_                                                                                              | Simples              |
| Escreva uma descrição da Guerra Civil. Indique as principais datas e acontecimentos e descreva a sua importância                                                                                                                                     | _devolveu um parágrafo seguido de uma lista das datas dos principais acontecimentos, com descrições_                                             | Complexo             |
| Escreva uma descrição da Guerra Civil num parágrafo. Apresente 3 pontos com as principais datas e a sua importância. Apresente mais 3 pontos com as principais figuras históricas e os seus contributos. Devolva o resultado como um ficheiro JSON | _devolve mais detalhes num campo de texto, formatados como JSON, que pode copiar e colar num ficheiro e validar conforme necessário_ | Complexo. Formatado. |

## Conteúdo principal

Nos exemplos anteriores, o prompt continuava a ser bastante aberto, permitindo que o LLM decidisse que parte do seu conjunto de dados pré-treinado era relevante. Com o padrão de conceção de _conteúdo principal_ o texto de entrada é dividido em duas partes:

- uma instrução (ação)
- conteúdo relevante (que influencia a ação)

Eis um exemplo em que a instrução é «resuma isto em 2 frases».

| Prompt (Entrada)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Conclusão (Saída)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Júpiter é o quinto planeta a contar do Sol e o maior do Sistema Solar. É um gigante gasoso com uma massa equivalente a um milésimo da massa do Sol, mas duas vezes e meia superior à massa de todos os outros planetas do Sistema Solar juntos. Júpiter é um dos objetos mais brilhantes visíveis a olho nu no céu noturno e é conhecido pelas civilizações antigas desde antes da história escrita. Tem o nome do deus romano Júpiter.[19] Quando visto da Terra, Júpiter pode ser suficientemente brilhante para que a sua luz refletida crie sombras visíveis,[20] e é, em média, o terceiro objeto natural mais brilhante no céu noturno, depois da Lua e de Vénus. <br/> **Resuma isto em 2 frases curtas** | Júpiter, o quinto planeta a contar do Sol, é o maior do Sistema Solar e é conhecido por ser um dos objetos mais brilhantes do céu noturno. Com o nome do deus romano Júpiter, é um gigante gasoso cuja massa é duas vezes e meia superior à de todos os outros planetas do Sistema Solar juntos. |

O segmento de conteúdo principal pode ser utilizado de várias formas para criar instruções mais eficazes:

- **Exemplos** — em vez de dizer explicitamente ao modelo o que fazer, dê-lhe exemplos do que fazer e deixe-o inferir o padrão.
- **Indicações** — siga a instrução com uma «indicação» que prepare a conclusão, orientando o modelo para respostas mais relevantes.
- **Modelos** — são «receitas» de prompts reutilizáveis, com marcadores de posição (variáveis) que podem ser personalizadas com dados para casos de utilização específicos.

Vamos ver como funcionam na prática.

### Utilizar exemplos

Nesta abordagem, utiliza-se o conteúdo principal para «alimentar o modelo» com alguns exemplos do resultado pretendido para uma dada instrução, deixando-o inferir o padrão desejado. Consoante o número de exemplos fornecidos, podemos ter prompting zero-shot, one-shot, few-shot, etc.

O prompt passa a ser composto por três elementos:

- Uma descrição da tarefa
- Alguns exemplos do resultado pretendido
- O início de um novo exemplo (que se torna uma descrição implícita da tarefa)

| Tipo de aprendizagem | Prompt (Entrada)                                                                                                                                        | Conclusão (Saída)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | «The Sun is Shining». Traduza para espanhol                                                                                                            | «El Sol está brillando».    |
| One-shot      | «The Sun is Shining» => «El Sol está brillando». <br> «It's a Cold and Windy Day» =>                                                                 | «Es un día frío y ventoso». |
| Few-shot      | O jogador percorreu as bases => Basebol <br/> O jogador fez um ás => Ténis <br/> O jogador marcou seis pontos => Críquete <br/> O jogador fez um afundanço => | Basquetebol                  |
|               |                                                                                                                                                       |                             |

Repare que tivemos de fornecer uma instrução explícita («Traduza para espanhol») no prompting zero-shot, mas esta é inferida no exemplo de prompting one-shot. O exemplo few-shot mostra como acrescentar mais exemplos permite aos modelos fazer inferências mais precisas sem instruções adicionais.

### Indicações de prompt

Outra técnica para utilizar conteúdo principal consiste em fornecer _indicações_ em vez de exemplos. Neste caso, damos ao modelo um pequeno empurrão na direção certa, _começando_ com um excerto que reflete o formato de resposta pretendido. O modelo «segue a indicação» e continua nessa linha.

| Número de indicações | Prompt (Entrada)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Conclusão (Saída)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Júpiter é o quinto planeta a contar do Sol e o maior do Sistema Solar. É um gigante gasoso com uma massa equivalente a um milésimo da massa do Sol, mas duas vezes e meia superior à massa de todos os outros planetas do Sistema Solar juntos. Júpiter é um dos objetos mais brilhantes visíveis a olho nu no céu noturno e é conhecido pelas civilizações antigas desde antes da história escrita. <br/>**Resuma isto**                                       | Júpiter é o maior planeta do nosso Sistema Solar e o quinto a contar do Sol. É um gigante gasoso com uma massa equivalente a 1/1000 avos da massa do Sol, mas é mais pesado do que todos os outros planetas juntos. As civilizações antigas conhecem Júpiter há muito tempo, e é facilmente visível no céu noturno.. |
| 1              | Júpiter é o quinto planeta a contar do Sol e o maior do Sistema Solar. É um gigante gasoso com uma massa equivalente a um milésimo da massa do Sol, mas duas vezes e meia superior à massa de todos os outros planetas do Sistema Solar juntos. Júpiter é um dos objetos mais brilhantes visíveis a olho nu no céu noturno e é conhecido pelas civilizações antigas desde antes da história escrita. <br/>**Resuma isto** <br/> O que aprendemos foi que Júpiter | é o quinto planeta a contar do Sol e o maior do Sistema Solar. É um gigante gasoso com uma massa equivalente a um milésimo da massa do Sol, mas duas vezes e meia superior à massa de todos os outros planetas juntos. É facilmente visível a olho nu e é conhecido desde a Antiguidade.                        |
| 2              | Júpiter é o quinto planeta a contar do Sol e o maior do Sistema Solar. É um gigante gasoso com uma massa equivalente a um milésimo da massa do Sol, mas duas vezes e meia superior à massa de todos os outros planetas do Sistema Solar juntos. Júpiter é um dos objetos mais brilhantes visíveis a olho nu no céu noturno e é conhecido pelas civilizações antigas desde antes da história escrita. <br/>**Resuma isto** <br/> Os 3 principais factos que aprendemos:         | 1. Júpiter é o quinto planeta a contar do Sol e o maior do Sistema Solar. <br/> 2. É um gigante gasoso com uma massa equivalente a um milésimo da massa do Sol...<br/> 3. Júpiter é visível a olho nu desde a Antiguidade...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Modelos de prompts

Um modelo de prompt é uma _receita predefinida para um prompt_ que pode ser guardada e reutilizada conforme necessário, para proporcionar experiências de utilização mais consistentes em grande escala. Na sua forma mais simples, é apenas um conjunto de exemplos de prompts, como [este da OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) que disponibiliza tanto os componentes interativos do prompt (mensagens do utilizador e do sistema) como o formato do pedido à API, para permitir a reutilização.

Na sua forma mais complexa, como [este exemplo do LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) contém _marcadores de posição_ que podem ser substituídos por dados provenientes de várias fontes, como (entradas do utilizador, contexto do sistema, fontes de dados externas, etc.) para gerar um prompt dinamicamente. Isto permite-nos criar uma biblioteca de prompts reutilizáveis que podem ser utilizados para proporcionar experiências consistentes aos utilizadores **de forma programática** em grande escala.

Por fim, o verdadeiro valor dos modelos reside na possibilidade de criar e publicar _bibliotecas de prompts_ para domínios de aplicação verticais — em que o modelo de prompt é agora _otimizado_ para refletir o contexto ou os exemplos específicos da aplicação que tornam as respostas mais relevantes e precisas para o público-alvo. O repositório [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) é um ótimo exemplo desta abordagem: reúne uma biblioteca de prompts para o domínio da educação, com ênfase em objetivos fundamentais como o planeamento de aulas, a conceção de currículos, a tutoria de alunos, etc.

## Conteúdo de apoio

Se pensarmos na construção de prompts como tendo uma instrução de (tarefa) e um (conteúdo principal), então o _conteúdo secundário_ é como um contexto adicional que fornecemos para **influenciar o resultado de alguma forma**. Pode incluir parâmetros de afinação, instruções de formatação, taxonomias de tópicos, etc., que podem ajudar o modelo a _adaptar_ a resposta aos objetivos ou às expectativas pretendidos pelo utilizador.

Por exemplo: dado um catálogo de cursos com metadados detalhados, como (nome, descrição, nível, etiquetas de metadados, docente, etc.) sobre todos os cursos disponíveis no currículo:

- podemos definir uma instrução para «resumir o catálogo de cursos do outono de 2023»
- podemos utilizar o conteúdo principal para fornecer alguns exemplos do resultado pretendido
- podemos utilizar o conteúdo secundário para identificar as 5 principais «etiquetas» de interesse.

Assim, o modelo pode fornecer um resumo no formato apresentado pelos exemplos few-shot — mas, se um resultado tiver várias etiquetas, pode dar prioridade às 5 etiquetas identificadas no conteúdo secundário.

---

<!--
LESSON TEMPLATE:
Esta unidade deve abordar o conceito fundamental #1.
Reforce o conceito com exemplos e referências.

CONCEITO #3:
Técnicas de engenharia de prompts.
Quais são algumas técnicas básicas de engenharia de prompts?
Ilustre-as com alguns exercícios.
-->

## Boas práticas de prompting

Agora que sabemos como os prompts podem ser _construídos_, podemos começar a pensar em como _concebê-los_ para refletirem as boas práticas. Podemos pensar nisto em duas partes: ter a _mentalidade_ certa e aplicar as _técnicas_.

### Mentalidade na engenharia de prompts

A engenharia de prompts é um processo de tentativa e erro, por isso tenha em mente três fatores orientadores gerais:

1. **É importante conhecer o domínio.** A precisão e a relevância das respostas dependem do _domínio_ em que a aplicação ou o utilizador opera. Aplique a sua intuição e os seus conhecimentos especializados do domínio para **personalizar ainda mais as técnicas** . Por exemplo, defina _personalidades específicas do domínio_ nos prompts do sistema ou utilize _modelos específicos do domínio_ nos prompts do utilizador. Forneça conteúdo secundário que reflita contextos específicos do domínio ou utilize _indicações e exemplos específicos do domínio_ para orientar o modelo para padrões de utilização familiares.

2. **É importante conhecer os modelos.** Sabemos que, por natureza, os modelos são estocásticos. No entanto, as implementações dos modelos também podem variar em função do conjunto de dados de treino que utilizam (conhecimento pré-treinado), das capacidades que oferecem (por exemplo, através de uma API ou SDK) e do tipo de conteúdo para o qual estão otimizados (por exemplo, código, imagens ou texto). Conheça os pontos fortes e as limitações do modelo que está a utilizar e use esse conhecimento para _definir prioridades para as tarefas_ ou criar _modelos personalizados_ otimizados para as capacidades do modelo.

3. **É importante iterar e validar.** Os modelos estão a evoluir rapidamente, tal como as técnicas de engenharia de prompts. Enquanto especialista no domínio, poderá ter outros contextos ou critérios _para a sua_ aplicação específica que não se aplicam à comunidade em geral. Utilize ferramentas e técnicas de engenharia de prompts para dar um impulso inicial à criação de prompts e, em seguida, itere e valide os resultados com a sua própria intuição e os seus conhecimentos especializados do domínio. Registe as suas conclusões e crie uma **base de conhecimentos** (por exemplo, bibliotecas de prompts) que possa servir de nova referência para outras pessoas e permitir iterações mais rápidas no futuro.

## Boas práticas

Vejamos agora as boas práticas comuns recomendadas pelos profissionais da [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) e da [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| O quê                              | Porquê                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Avalie os modelos mais recentes.       | É provável que as novas gerações de modelos tenham funcionalidades e qualidade melhoradas, mas também possam ter custos mais elevados. Avalie o impacto e, em seguida, decida se deve migrar.                                                                                |
| Separe as instruções do contexto   | Verifique se o seu fornecedor de modelos/define _delimitadores_ para distinguir mais claramente as instruções do conteúdo principal e secundário. Isto pode ajudar os modelos a atribuir pesos aos tokens com maior precisão.                                                         |
| Seja específico e claro             | Forneça mais detalhes sobre o contexto pretendido, o resultado, a extensão, o formato, o estilo, etc. Isto melhorará a qualidade e a consistência das respostas. Registe as suas receitas em modelos reutilizáveis.                                                          |
| Seja descritivo e utilize exemplos      | Os modelos podem responder melhor a uma abordagem de «mostrar e explicar». Comece por uma `zero-shot` abordagem em que dá uma instrução (mas não fornece exemplos) e, em seguida, experimente `few-shot` como aperfeiçoamento, fornecer alguns exemplos do resultado pretendido. Utilize analogias. |
| Utilize indicações para dar um impulso inicial às conclusões | Oriente o modelo para o resultado pretendido, fornecendo-lhe algumas palavras ou expressões iniciais que possa utilizar como ponto de partida para a resposta.                                                                                                               |
| Insista                       | Por vezes, poderá ter de repetir as instruções ao modelo. Dê instruções antes e depois do conteúdo principal, utilize uma instrução e uma indicação, etc. Itere e valide para descobrir o que funciona.                                                         |
| A ordem é importante                     | A ordem pela qual apresenta as informações ao modelo pode influenciar o resultado, mesmo nos exemplos de aprendizagem, devido ao viés de recência. Experimente diferentes opções para descobrir o que funciona melhor.                                                               |
| Dê uma alternativa ao modelo           | Dê ao modelo uma _resposta alternativa_ que possa fornecer caso não consiga concluir a tarefa por algum motivo. Isto pode reduzir a probabilidade de os modelos gerarem respostas falsas ou inventadas.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Como acontece com qualquer boa prática, lembre-se de que _os resultados podem variar_ consoante o modelo, a tarefa e o domínio. Utilize estas sugestões como ponto de partida e faça iterações para descobrir o que funciona melhor no seu caso. Reavalie constantemente o seu processo de engenharia de prompts à medida que forem surgindo novos modelos e ferramentas, privilegiando a escalabilidade do processo e a qualidade das respostas.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Trabalho

Parabéns! Chegou ao fim da lição! Está na altura de pôr à prova alguns destes conceitos e técnicas com exemplos reais!

Para o nosso trabalho, vamos utilizar um Jupyter Notebook com exercícios que pode resolver de forma interativa. Também pode ampliar o Notebook com as suas próprias células Markdown e de código para explorar ideias e técnicas por sua conta.

### Para começar, crie um fork do repositório e, em seguida,

- (Recomendado) Inicie o GitHub Codespaces
- (Em alternativa) Clone o repositório para o seu dispositivo local e utilize-o com o Docker Desktop
- (Em alternativa) Abra o Notebook no ambiente de execução de Notebooks da sua preferência.

### Em seguida, configure as variáveis de ambiente

- Copie o `.env.copy` ficheiro da raiz do repositório para `.env` e preencha os valores de `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` e `AZURE_OPENAI_DEPLOYMENT` . Consulte a secção [Ambiente de aprendizagem](#learning-sandbox) para saber como.

### Em seguida, abra o Jupyter Notebook

- Selecione o kernel de execução. Se utilizar a opção 1 ou 2, selecione **Python (curso GenAI)**, o kernel Python 3.14.11 fornecido pelo contentor de desenvolvimento.

Está tudo pronto para executar os exercícios. Tenha em atenção que não existem respostas _certas ou erradas_ — trata-se apenas de explorar opções por tentativa e erro e desenvolver a intuição sobre o que funciona para um determinado modelo e domínio de aplicação.

_Por este motivo, esta lição não inclui secções com soluções de código. Em vez disso, o Notebook terá células Markdown intituladas «A minha solução:», que apresentam um exemplo de resultado como referência._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Verificação de conhecimentos

Qual das seguintes opções é um bom prompt que segue algumas boas práticas razoáveis?

1. Mostra-me uma imagem de um carro vermelho
2. Mostra-me uma imagem de um carro vermelho da marca Volvo, modelo XC90, estacionado junto a uma falésia ao pôr do sol
3. Mostra-me uma imagem de um carro vermelho da marca Volvo, modelo XC90

A: 2, é o melhor prompt, pois fornece detalhes sobre «o quê» e é específico (não é um carro qualquer, mas uma marca e um modelo específicos) e também descreve o cenário geral. A opção 3 é a segunda melhor, pois também inclui muitos detalhes.

## 🚀 Desafio

Veja se consegue utilizar a técnica da «indicação» com o prompt: Complete a frase «Mostra-me uma imagem de um carro vermelho da marca Volvo e ». O que responde o modelo e como melhoraria o prompt?

## Muito bem! Continue a aprender

Quer aprender mais sobre diferentes conceitos de engenharia de prompts? Visite a página de [aprendizagem contínua](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para encontrar outros excelentes recursos sobre este tema.

Avance para a Lição 5, onde iremos explorar [técnicas avançadas de prompting](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->