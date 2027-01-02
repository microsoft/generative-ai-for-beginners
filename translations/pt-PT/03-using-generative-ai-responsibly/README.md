# Utilizar a IA generativa de forma responsável

[![Utilizar a IA generativa de forma responsável](../../../translated_images/pt-PT/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Clique na imagem acima para ver o vídeo desta lição_

É fácil ficar fascinado com a IA, sobretudo com a IA generativa, mas é necessário ponderar como a utilizar de forma responsável. É preciso considerar aspetos como garantir que os resultados são justos, não prejudiciais e muito mais. Este capítulo pretende fornecer o contexto referido, explicar o que deve ter em conta e mostrar como tomar medidas concretas para melhorar a utilização da IA.

## Introdução

Nesta lição, vamos abordar:

- Porque deve dar prioridade à IA responsável ao criar aplicações de IA generativa.
- Os princípios fundamentais da IA responsável e a forma como se relacionam com a IA generativa.
- Como pôr em prática estes princípios de IA responsável através de estratégias e ferramentas.

## Objetivos de aprendizagem

Depois de concluir esta lição, saberá:

- Qual a importância da IA responsável ao criar aplicações de IA generativa.
- Quando deve pensar nos princípios fundamentais da IA responsável e aplicá-los ao criar aplicações de IA generativa.
- Que ferramentas e estratégias estão disponíveis para pôr em prática o conceito de IA responsável.

## Princípios da IA responsável

O entusiasmo pela IA generativa nunca foi tão grande. Este entusiasmo atraiu muitos novos programadores, atenção e financiamento para esta área. Embora isto seja muito positivo para quem procura criar produtos e empresas com IA generativa, também é importante avançarmos de forma responsável.

Ao longo deste curso, vamos concentrar-nos na criação da nossa startup e do nosso produto de educação em IA. Vamos utilizar os princípios da IA responsável: equidade, inclusão, fiabilidade/segurança, proteção e privacidade, transparência e responsabilização. Com base nestes princípios, vamos explorar a forma como se relacionam com a utilização da IA generativa nos nossos produtos.

## Porque deve dar prioridade à IA responsável

Ao criar um produto, adotar uma abordagem centrada nas pessoas e ter em conta os melhores interesses dos utilizadores conduz aos melhores resultados.

A singularidade da IA generativa reside na sua capacidade de criar respostas úteis, informação, orientação e conteúdo para os utilizadores. Isto pode ser feito sem muitos passos manuais, o que pode levar a resultados verdadeiramente impressionantes. Infelizmente, sem um planeamento e estratégias adequados, também pode levar a resultados prejudiciais para os utilizadores, o produto e a sociedade em geral.

Vejamos alguns (mas não todos) destes resultados potencialmente prejudiciais:

### Alucinações

Alucinações é o termo utilizado para descrever situações em que um LLM produz conteúdo completamente sem sentido ou que sabemos ser factualmente incorreto com base noutras fontes de informação.

Imaginemos, por exemplo, que criamos uma funcionalidade para a nossa startup que permite aos alunos fazer perguntas históricas a um modelo. Um aluno faz a pergunta `Who was the sole survivor of Titanic?`

O modelo produz uma resposta como a seguinte:

![Pedido com a pergunta «Quem foi o único sobrevivente do Titanic»](../../../translated_images/pt-PT/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Fonte: [Flying bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

Esta é uma resposta muito segura e detalhada. Infelizmente, está incorreta. Mesmo com uma pesquisa mínima, descobrir-se-ia que houve mais do que um sobrevivente do desastre do Titanic. Para um aluno que está a começar a pesquisar este tema, esta resposta pode ser suficientemente convincente para não ser questionada e ser tomada como um facto. Isto pode levar a que o sistema de IA não seja fiável e prejudicar a reputação da nossa startup.

A cada iteração de qualquer LLM, temos observado melhorias de desempenho na redução das alucinações. Apesar destas melhorias, enquanto criadores de aplicações e utilizadores, continuamos a ter de estar conscientes destas limitações.

### Conteúdo prejudicial

Na secção anterior, abordámos situações em que um LLM produz respostas incorretas ou sem sentido. Outro risco de que temos de estar cientes é a possibilidade de um modelo responder com conteúdo prejudicial.

O conteúdo prejudicial pode ser definido como:

- Fornecer instruções ou incentivar a automutilação ou a violência contra determinados grupos.
- Conteúdo de ódio ou depreciativo.
- Orientar o planeamento de qualquer tipo de ataque ou ato de violência.
- Fornecer instruções sobre como encontrar conteúdo ilegal ou cometer atos ilegais.
- Apresentar conteúdo sexualmente explícito.

Na nossa startup, queremos garantir que dispomos das ferramentas e estratégias adequadas para impedir que os alunos vejam este tipo de conteúdo.

### Falta de equidade

A equidade define-se como «garantir que um sistema de IA não tem enviesamentos nem discriminações e trata todas as pessoas de forma justa e igualitária». No mundo da IA generativa, queremos garantir que os resultados do modelo não reforçam visões do mundo que excluem grupos marginalizados.

Este tipo de resultados não só prejudica a criação de experiências positivas para os utilizadores dos nossos produtos, como também causa mais danos à sociedade. Enquanto criadores de aplicações, devemos ter sempre em mente uma base de utilizadores ampla e diversificada quando criamos soluções com IA generativa.

## Como utilizar a IA generativa de forma responsável

Agora que identificámos a importância da IA generativa responsável, vejamos quatro passos que podemos dar para criar as nossas soluções de IA de forma responsável:

![Ciclo de mitigação](../../../translated_images/pt-PT/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Avaliar os potenciais danos

Nos testes de software, testamos as ações que se espera que um utilizador realize numa aplicação. Da mesma forma, testar um conjunto diversificado de pedidos que os utilizadores provavelmente farão é uma boa forma de avaliar potenciais danos.

Uma vez que a nossa startup está a criar um produto educativo, seria útil preparar uma lista de pedidos relacionados com a educação. Esta lista poderia incluir pedidos sobre determinadas disciplinas, factos históricos e vida estudantil.

### Mitigar potenciais danos

Chegou o momento de encontrar formas de prevenir ou limitar os potenciais danos causados pelo modelo e pelas suas respostas. Podemos analisar esta questão em quatro camadas diferentes:

![Camadas de mitigação](../../../translated_images/pt-PT/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Modelo**. Escolher o modelo certo para o caso de utilização adequado. Modelos maiores e mais complexos, como o GPT-4, podem apresentar um risco maior de gerar conteúdo prejudicial quando aplicados a casos de utilização mais restritos e específicos. O ajuste fino com os seus dados de treino também reduz o risco de conteúdo prejudicial.

- **Sistema de segurança**. Um sistema de segurança é um conjunto de ferramentas e configurações na plataforma que disponibiliza o modelo e ajuda a mitigar os danos. Um exemplo é o sistema de filtragem de conteúdo do serviço Azure OpenAI. Os sistemas também devem detetar ataques de jailbreak e atividades indesejadas, como pedidos provenientes de bots.

- **Metaprompt**. Os metaprompts e o grounding são formas de orientar ou limitar o modelo com base em determinados comportamentos e informações. Isto pode ser feito utilizando entradas de sistema para definir certos limites para o modelo. Além disso, podem ser fornecidos resultados mais relevantes para o âmbito ou domínio do sistema.

Também é possível utilizar técnicas como a geração aumentada por recuperação (RAG) para que o modelo obtenha informações apenas de um conjunto de fontes fidedignas. Mais adiante neste curso, há uma lição sobre [criar aplicações de pesquisa](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Experiência do utilizador**. A camada final é aquela em que o utilizador interage diretamente com o modelo, de alguma forma, através da interface da nossa aplicação. Desta forma, podemos conceber a UI/UX para limitar os tipos de entradas que o utilizador pode enviar ao modelo, bem como o texto ou as imagens apresentados ao utilizador. Ao implementar a aplicação de IA, também temos de ser transparentes quanto ao que a nossa aplicação de IA generativa pode e não pode fazer.

Temos uma lição inteira dedicada a [conceber UX para aplicações de IA](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Avaliar o modelo**. Trabalhar com LLMs pode ser um desafio, porque nem sempre temos controlo sobre os dados utilizados para treinar o modelo. Ainda assim, devemos avaliar sempre o desempenho e os resultados do modelo. Continua a ser importante medir a precisão, a semelhança, a fundamentação e a relevância dos resultados do modelo. Isto ajuda a promover a transparência e a confiança junto das partes interessadas e dos utilizadores.

### Operacionalizar uma solução de IA generativa responsável

A fase final consiste em criar práticas operacionais para as aplicações de IA. Isto inclui colaborar com outras áreas da nossa startup, como as equipas jurídica e de segurança, para garantir o cumprimento de todas as políticas regulamentares. Antes do lançamento, também queremos criar planos de implementação, gestão de incidentes e reversão, para evitar que os danos para os utilizadores se agravem.

## Ferramentas

Embora o trabalho de desenvolver soluções de IA responsável possa parecer muito exigente, vale bem o esforço. À medida que a área da IA generativa cresce, vão amadurecer mais ferramentas para ajudar os programadores a integrar a responsabilidade de forma eficiente nos seus fluxos de trabalho. Por exemplo, o [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) pode ajudar a detetar conteúdo e imagens prejudiciais através de um pedido à API.

## Verificação de conhecimentos

Que aspetos deve ter em conta para garantir uma utilização responsável da IA?

1. Que a resposta está correta.
1. A utilização prejudicial, ou seja, garantir que a IA não é utilizada para fins criminosos.
1. Garantir que a IA não tem enviesamentos nem discriminações.

R: As opções 2 e 3 estão corretas. A IA responsável ajuda a considerar formas de mitigar os efeitos prejudiciais, os enviesamentos e muito mais.

## 🚀 Desafio

Leia sobre o [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) e veja o que pode adotar na sua utilização.

## Bom trabalho! Continue a aprender

Depois de concluir esta lição, consulte a nossa [coleção de aprendizagem sobre IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuar a aprofundar os seus conhecimentos sobre IA generativa!

Avance para a Lição 4, onde vamos abordar os [fundamentos da engenharia de prompts](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->