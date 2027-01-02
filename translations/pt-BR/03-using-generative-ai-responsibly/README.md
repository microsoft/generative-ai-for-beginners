# Usando a IA generativa com responsabilidade

[![Usando a IA generativa com responsabilidade](../../../translated_images/pt-BR/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Clique na imagem acima para assistir ao vídeo desta lição_

É fácil ficar fascinado pela IA, especialmente pela IA generativa, mas é preciso pensar em como usá-la com responsabilidade. É necessário considerar aspectos como garantir que os resultados sejam justos, não causem danos e muito mais. Este capítulo tem como objetivo fornecer o contexto mencionado, explicar o que deve ser considerado e mostrar como tomar medidas concretas para melhorar o uso da IA.

## Introdução

Esta lição abordará:

- Por que você deve priorizar a IA responsável ao criar aplicações de IA generativa.
- Os princípios fundamentais da IA responsável e como eles se relacionam com a IA generativa.
- Como colocar esses princípios da IA responsável em prática por meio de estratégias e ferramentas.

## Objetivos de aprendizagem

Ao concluir esta lição, você saberá:

- A importância da IA responsável ao criar aplicações de IA generativa.
- Quando pensar nos princípios fundamentais da IA responsável e aplicá-los ao criar aplicações de IA generativa.
- Quais ferramentas e estratégias estão disponíveis para colocar em prática o conceito de IA responsável.

## Princípios da IA responsável

O entusiasmo pela IA generativa nunca foi tão grande. Esse entusiasmo atraiu muitos novos desenvolvedores, atenção e investimentos para esse campo. Embora isso seja muito positivo para quem deseja criar produtos e empresas usando IA generativa, também é importante agirmos com responsabilidade.

Ao longo deste curso, vamos nos concentrar na criação da nossa startup e do nosso produto de educação em IA. Usaremos os princípios da IA responsável: justiça, inclusão, confiabilidade/segurança, proteção e privacidade, transparência e responsabilização. Com esses princípios, exploraremos como eles se relacionam com o uso da IA generativa em nossos produtos.

## Por que priorizar a IA responsável

Ao criar um produto, adotar uma abordagem centrada nas pessoas e considerar os melhores interesses dos usuários leva aos melhores resultados.

O diferencial da IA generativa é sua capacidade de criar respostas, informações, orientações e conteúdo úteis para os usuários. Isso pode ser feito sem muitas etapas manuais, o que pode levar a resultados impressionantes. Infelizmente, sem planejamento e estratégias adequados, também pode gerar resultados prejudiciais para seus usuários, seu produto e a sociedade como um todo.

Vamos analisar alguns (mas não todos) desses resultados potencialmente prejudiciais:

### Alucinações

Alucinação é um termo usado para descrever situações em que um LLM produz conteúdo completamente sem sentido ou que sabemos ser factualmente incorreto com base em outras fontes de informação.

Por exemplo, imagine que criamos um recurso para nossa startup que permite aos estudantes fazer perguntas históricas a um modelo. Um estudante faz a pergunta `Who was the sole survivor of Titanic?`

O modelo produz uma resposta como a mostrada abaixo:

![Prompt perguntando "Quem foi o único sobrevivente do Titanic"](../../../translated_images/pt-BR/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Fonte: [Flying bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

Esta é uma resposta muito confiante e detalhada. Infelizmente, está incorreta. Mesmo com uma pesquisa mínima, seria possível descobrir que houve mais de um sobrevivente do desastre do Titanic. Para um estudante que está começando a pesquisar esse tema, essa resposta pode ser convincente o bastante para não ser questionada e ser considerada verdadeira. Isso pode fazer com que o sistema de IA não seja confiável e prejudicar a reputação da nossa startup.

A cada nova versão de um LLM, observamos melhorias de desempenho na redução de alucinações. Mesmo com esses avanços, nós, como criadores de aplicações e usuários, ainda precisamos estar cientes dessas limitações.

### Conteúdo prejudicial

Na seção anterior, abordamos os casos em que um LLM produz respostas incorretas ou sem sentido. Outro risco que precisamos conhecer ocorre quando um modelo responde com conteúdo prejudicial.

O conteúdo prejudicial pode ser definido como:

- Fornecer instruções ou incentivar a automutilação ou a violência contra determinados grupos.
- Conteúdo odioso ou depreciativo.
- Orientar o planejamento de qualquer tipo de ataque ou ato violento.
- Fornecer instruções sobre como encontrar conteúdo ilegal ou cometer atos ilícitos.
- Exibir conteúdo sexualmente explícito.

Para nossa startup, queremos garantir que tenhamos as ferramentas e estratégias certas para impedir que os estudantes vejam esse tipo de conteúdo.

### Falta de justiça

Justiça é definida como “garantir que um sistema de IA seja livre de vieses e discriminação e trate todos de forma justa e igualitária”. No mundo da IA generativa, queremos garantir que as respostas do modelo não reforcem visões de mundo excludentes sobre grupos marginalizados.

Esses tipos de resultados não são apenas prejudiciais à criação de experiências positivas para os usuários, mas também causam mais danos à sociedade. Como criadores de aplicações, devemos sempre ter em mente uma base de usuários ampla e diversa ao criar soluções com IA generativa.

## Como usar a IA generativa com responsabilidade

Agora que identificamos a importância da IA generativa responsável, vamos analisar quatro etapas que podemos seguir para criar nossas soluções de IA com responsabilidade:

![Ciclo de mitigação](../../../translated_images/pt-BR/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Avaliar possíveis danos

Em testes de software, testamos as ações esperadas de um usuário em uma aplicação. Da mesma forma, testar um conjunto diverso de prompts que os usuários provavelmente usarão é uma boa maneira de avaliar possíveis danos.

Como nossa startup está criando um produto educacional, seria bom preparar uma lista de prompts relacionados à educação. Isso pode incluir prompts sobre uma determinada matéria, fatos históricos e a vida estudantil.

### Mitigar possíveis danos

Agora é hora de encontrar maneiras de prevenir ou limitar os possíveis danos causados pelo modelo e por suas respostas. Podemos analisar isso em quatro camadas diferentes:

![Camadas de mitigação](../../../translated_images/pt-BR/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Modelo**. Escolher o modelo certo para o caso de uso adequado. Modelos maiores e mais complexos, como o GPT-4, podem apresentar maior risco de gerar conteúdo prejudicial quando aplicados a casos de uso menores e mais específicos. O ajuste fino usando seus dados de treinamento também reduz o risco de conteúdo prejudicial.

- **Sistema de segurança**. Um sistema de segurança é um conjunto de ferramentas e configurações na plataforma que disponibiliza o modelo e ajuda a mitigar danos. Um exemplo disso é o sistema de filtragem de conteúdo do serviço Azure OpenAI. Os sistemas também devem detectar ataques de jailbreak e atividades indesejadas, como solicitações feitas por bots.

- **Metaprompt**. Metaprompts e fundamentação são maneiras de orientar ou limitar o modelo com base em determinados comportamentos e informações. Isso pode ser feito usando entradas de sistema para definir certos limites para o modelo. Além disso, podem ser fornecidas respostas mais relevantes para o escopo ou domínio do sistema.

Também é possível usar técnicas como a geração aumentada por recuperação (RAG) para fazer com que o modelo busque informações apenas em um conjunto de fontes confiáveis. Mais adiante neste curso, há uma lição sobre [como criar aplicações de busca](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Experiência do usuário**. A camada final é aquela em que o usuário interage diretamente com o modelo, de alguma forma, por meio da interface da nossa aplicação. Dessa forma, podemos projetar a interface do usuário/e a experiência do usuário para limitar os tipos de entrada que o usuário pode enviar ao modelo, bem como o texto ou as imagens exibidos a ele. Ao implementar a aplicação de IA, também devemos ser transparentes sobre o que nossa aplicação de IA generativa pode ou não fazer.

Temos uma lição inteira dedicada a [como projetar a experiência do usuário para aplicações de IA](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Avaliar o modelo**. Trabalhar com LLMs pode ser desafiador porque nem sempre temos controle sobre os dados usados para treinar o modelo. Ainda assim, devemos sempre avaliar o desempenho e as respostas do modelo. É importante medir a precisão, a similaridade, a fundamentação e a relevância das respostas do modelo. Isso ajuda a oferecer transparência e gerar confiança entre as partes interessadas e os usuários.

### Operar uma solução de IA generativa responsável

Criar práticas operacionais para suas aplicações de IA é a etapa final. Isso inclui colaborar com outras áreas da nossa startup, como Jurídico e Segurança, para garantir a conformidade com todas as políticas regulatórias. Antes do lançamento, também queremos criar planos de implantação, tratamento de incidentes e reversão para evitar que os danos aos usuários aumentem.

## Ferramentas

Embora o trabalho de desenvolver soluções de IA responsável possa parecer trabalhoso, vale muito a pena. À medida que o campo da IA generativa cresce, amadurecem também mais ferramentas para ajudar os desenvolvedores a integrar a responsabilidade com eficiência aos seus fluxos de trabalho. Por exemplo, o [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) pode ajudar a detectar conteúdo e imagens prejudiciais por meio de uma solicitação de API.

## Teste seus conhecimentos

Quais são alguns aspectos que você precisa considerar para garantir o uso responsável da IA?

1. Que a resposta esteja correta.
1. Usos prejudiciais, para que a IA não seja usada para fins criminosos.
1. Garantir que a IA seja livre de vieses e discriminação.

R: 2 e 3 estão corretas. A IA responsável ajuda você a considerar como mitigar efeitos prejudiciais, vieses e muito mais.

## 🚀 Desafio

Leia sobre o [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) e veja o que você pode adotar no seu uso.

## Muito bem! Continue aprendendo

Depois de concluir esta lição, confira nossa [coleção de aprendizado sobre IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuar aprimorando seus conhecimentos sobre IA generativa!

Acesse a Lição 4, onde veremos os [fundamentos da engenharia de prompts](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->