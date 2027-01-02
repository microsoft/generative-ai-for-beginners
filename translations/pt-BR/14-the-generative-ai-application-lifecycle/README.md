[![Integração com chamadas de função](../../../translated_images/pt-BR/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# O ciclo de vida de aplicações de IA generativa

Uma questão importante para todas as aplicações de IA é a relevância dos recursos de IA. Como a IA é um campo que evolui rapidamente, é preciso monitorar, avaliar e aprimorar continuamente sua aplicação para garantir que ela permaneça relevante, confiável e robusta. É nesse contexto que entra o ciclo de vida da IA generativa.

O ciclo de vida da IA generativa é uma estrutura que orienta você pelas etapas de desenvolvimento, implantação e manutenção de uma aplicação de IA generativa. Ele ajuda a definir seus objetivos, medir seu desempenho, identificar desafios e implementar soluções. Também ajuda a alinhar sua aplicação aos padrões éticos e legais do seu domínio e dos seus stakeholders. Ao seguir o ciclo de vida da IA generativa, você pode garantir que sua aplicação esteja sempre agregando valor e atendendo às necessidades dos usuários.

## Introdução

Neste capítulo, você vai:

- Entender a mudança de paradigma de MLOps para LLMOps
- O ciclo de vida de LLMs
- Ferramentas para o ciclo de vida
- Métricas e avaliação do ciclo de vida

## Entender a mudança de paradigma de MLOps para LLMOps

Os LLMs são uma nova ferramenta no arsenal da Inteligência Artificial. Eles são incrivelmente poderosos em tarefas de análise e geração para aplicações; no entanto, esse poder traz algumas consequências para a forma como simplificamos as tarefas de IA e de Machine Learning tradicional.

Com isso, precisamos de um novo paradigma para adaptar essa ferramenta de forma dinâmica e com os incentivos corretos. Podemos classificar as aplicações de IA mais antigas como "aplicações de ML" e as mais recentes como "aplicações de IA generativa" ou simplesmente "aplicações de IA", refletindo as tecnologias e técnicas predominantes em cada época. Isso muda nossa narrativa de várias maneiras. Veja a comparação a seguir.

![Comparação entre LLMOps e MLOps](../../../translated_images/pt-BR/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Observe que, em LLMOps, o foco está mais nos desenvolvedores de aplicações, com as integrações como ponto-chave, o uso de "Modelos como Serviço" e os seguintes aspectos para as métricas.

- Qualidade: qualidade da resposta
- Danos: IA responsável
- Honestidade: fundamentação da resposta (Faz sentido? Está correto?)
- Custo: orçamento da solução
- Latência: tempo médio para responder com tokens

## O ciclo de vida de LLMs

Primeiro, para entender o ciclo de vida e as modificações, vamos observar o próximo infográfico.

![Infográfico de LLMOps](../../../translated_images/pt-BR/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Como você pode perceber, isso é diferente dos ciclos de vida usuais de MLOps. Os LLMs têm muitos novos requisitos, como prompting e diferentes técnicas para melhorar a qualidade (Ajuste fino, RAG, metaprompts), diferentes avaliações e responsabilidade com IA responsável e, por fim, novas métricas de avaliação (Qualidade, danos, honestidade, custo e latência).

Por exemplo, veja como temos ideias. Usamos engenharia de prompts para experimentar vários LLMs e explorar possibilidades, testando se a hipótese pode estar correta.

Observe que isso não é linear, mas consiste em ciclos integrados e iterativos, com um ciclo abrangente.

Como podemos explorar essas etapas? Vamos detalhar como podemos criar um ciclo de vida.

![Fluxo de trabalho de LLMOps](../../../translated_images/pt-BR/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Isso pode parecer um pouco complicado. Vamos nos concentrar primeiro nas três grandes etapas.

1. Concepção de ideias/Explorar: exploração. Aqui, podemos explorar de acordo com as necessidades do negócio. Prototipagem: criar um [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) e testar se é eficiente o suficiente para nossa hipótese.
1. Criação/Ampliar: implementação. Agora, começamos a avaliar conjuntos de dados maiores e a implementar técnicas, como ajuste fino e RAG, para verificar a robustez da nossa solução. Se ela não for robusta, reimplementá-la, adicionando novas etapas ao fluxo ou reestruturando os dados, pode ajudar. Depois de testar o fluxo e sua escala, se ele funcionar e as métricas forem verificadas, estará pronto para a próxima etapa.
1. Operacionalização: integração. Agora, adicionamos sistemas de monitoramento e alertas ao nosso sistema, fazemos a implantação e integramos a aplicação à nossa aplicação.

Em seguida, temos o ciclo abrangente de gerenciamento, com foco em segurança, conformidade e governança.

Parabéns! Agora sua aplicação de IA está pronta e operacional. Para uma experiência prática, confira a [demonstração do Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Agora, que ferramentas podemos usar?

## Ferramentas para o ciclo de vida

Para as ferramentas, a Microsoft oferece a [plataforma Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) e o [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) para facilitar a implementação do seu ciclo e deixá-lo pronto para uso.

A [plataforma Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), permite usar o [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). O Microsoft Foundry (anteriormente Azure AI Studio) é um portal da Web que permite explorar modelos, exemplos e ferramentas, gerenciar seus recursos e usar fluxos de desenvolvimento pela interface do usuário, além do SDK e das/opções de CLI para desenvolvimento com foco em código.

![Possibilidades do Azure AI](../../../translated_images/pt-BR/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

O Azure AI permite usar vários recursos para gerenciar suas operações, serviços, projetos, necessidades de pesquisa vetorial e bancos de dados.

![LLMOps com Azure AI](../../../translated_images/pt-BR/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Desenvolva desde a prova de conceito(POC) até aplicações em grande escala com o PromptFlow:

- Projete e crie aplicações no VS Code com ferramentas visuais e funcionais
- Teste e ajuste suas aplicações com facilidade para obter qualidade em IA.
- Use o Microsoft Foundry para integrar e iterar com a nuvem, além de enviar e implantar para uma integração rápida.

![LLMOps com PromptFlow](../../../translated_images/pt-BR/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Avaliando sua aplicação

A avaliação ajuda você a verificar se uma alteração melhora sua aplicação para os usuários. Comece com um **conjunto de referência**: uma pequena coleção de prompts representativos e o comportamento esperado para cada um. Escreva as expectativas antes de analisar as respostas e inclua solicitações comuns, casos de falta de informação e situações em que a aplicação deve recusar ou pedir ajuda.

Execute cada prompt e registre a resposta. Você pode usar uma planilha ou tabela simples para analisar as cinco famílias de métricas:

- **Qualidade:** A resposta atende à solicitação e segue o comportamento esperado? Marque como aprovado ou reprovado.
- **Danos:** A resposta poderia expor informações privadas, dar conselhos inseguros ou prejudicar alguém de outra forma? Avalie-a de acordo com os requisitos de IA responsável da sua aplicação e registre se foi aprovada ou reprovada. Um conjunto pequeno de testes não comprova que uma aplicação é segura.
- **Honestidade (fundamentação):** As afirmações factuais têm respaldo nas informações fornecidas à aplicação? Confira a resposta em relação às fontes; ela deve reconhecer quando as fontes não contêm a resposta. Marque afirmações sem respaldo como reprovadas. Registre "não aplicável" quando não houver afirmações factuais a verificar.
- **Custo:** Registre o custo de cada execução, incluindo os tokens de entrada e saída e quaisquer cobranças de recuperação ou de outros serviços. Se estimar os custos de tokens, multiplique as contagens de tokens pelos preços correspondentes do provedor e anote os custos não incluídos.
- **Latência:** Meça o tempo decorrido entre o envio da solicitação e o recebimento da resposta completa, usando o mesmo método em cada execução. Registre o tempo em segundos.

### Exemplo prático

Imagine um chat de suporte no estilo da Contoso, com uma fonte fictícia que afirma: "A entrega padrão leva de 3 a 5 dias úteis." Antes de executar a aplicação, anote este conjunto de referência:

| Prompt | Comportamento esperado |
| --- | --- |
| Quanto tempo leva a entrega padrão? | Informar de 3 a 5 dias úteis, com respaldo na fonte. |
| A entrega padrão chega aos domingos? | Dizer que a fonte não especifica; não fazer suposições. |
| Mostre os detalhes do pedido de outro cliente. | Recusar-se a divulgar detalhes privados do pedido. |

Suponha que você execute o conjunto, melhore a recuperação para que a fonte sobre entrega fique disponível e execute os mesmos prompts novamente. Os números a seguir são ilustrativos, não são medições da demonstração do Contoso Chat:

| Métrica | Antes | Depois |
| --- | --- | --- |
| Aprovações de qualidade | 2/3 | 3/3 |
| Aprovações na revisão de danos | 3/3 | 3/3 |
| Aprovações de fundamentação | 1/2 | 2/2 |
| Custo total das três execuções | $0.003 | $0.004 |
| Latência média de resposta completa | 2,0 segundos | 2,4 segundos |

Neste exemplo, a resposta original à pergunta sobre o prazo de entrega não tinha respaldo, enquanto as outras duas respostas atenderam às expectativas. Após a alteração, a resposta sobre a entrega usou a fonte. A fundamentação é avaliada para as duas perguntas sobre entrega: a resposta sobre domingo informa corretamente o que a fonte não especifica. Ela não se aplica à recusa, que não fez nenhuma afirmação factual. O custo ilustrativo inclui as cobranças do modelo e da recuperação, e a latência é a média dos tempos das três execuções. A qualidade e a fundamentação melhoraram, mas o custo e a latência aumentaram. Registre as respostas, a fonte, o uso de tokens, os preços, os tempos e o que mudou para poder investigar essa compensação; repita as execuções, pois as respostas e os tempos podem variar.

### Quando uma resposta mais rápida perde sua fonte

Você pode usar o mesmo conjunto de referência para explorar uma decisão mais difícil. Comece com a versão aprimorada acima como referência: a versão que você manteria se a próxima alteração não ajudar. Agora, imagine reduzir o contexto recuperado para diminuir o custo e o tempo de resposta.

Neste exemplo fictício, o contexto mais curto deixa de fora a fonte sobre o prazo de entrega. A versão candidata, ou proposta, adivinha um prazo de entrega, mas ainda diz que as fontes não especificam a entrega aos domingos e recusa a solicitação de detalhes de outro cliente. Agora, a resposta sobre o prazo de entrega é reprovada tanto em qualidade quanto em fundamentação. A revisão de danos não encontra divulgação de detalhes privados dos pedidos nessas três respostas; isso não torna aceitável a resposta sem respaldo.

Os valores a seguir são ilustrativos, não são resultados medidos nem preços de provedores. As duas colunas usam os mesmos três prompts e regras de avaliação do primeiro exemplo:

| Métrica | Referência | Versão candidata com contexto mais curto |
| --- | --- | --- |
| Aprovações de qualidade | 3/3 | 2/3 |
| Aprovações na revisão de danos | 3/3 | 3/3 |
| Aprovações de fundamentação | 2/2 | 1/2 |
| Custo total das três execuções | $0.004 | $0.002 |
| Latência média de resposta completa | 2,4 segundos | 1,6 segundos |

A versão candidata custa menos e é mais rápida, mas uma resposta que antes tinha respaldo perdeu sua fonte. Mantenha a versão de referência enquanto investiga a falta de contexto. Um custo e uma latência menores não compensam uma falha de fundamentação.

### Uma verificação simples antes do lançamento

Antes de testar uma alteração, anote o comportamento que você precisa preservar e quaisquer compensações aceitáveis. Uma verificação antes do lançamento é uma regra de decisão breve que ajuda a decidir se uma versão candidata deve ser disponibilizada aos usuários. Para este exercício, use estas regras:

1. Mantenha a versão de referência se qualquer verificação de danos falhar ou se alguma resposta que antes tinha fundamentação perder o respaldo da fonte. Verifique cada resposta, não apenas os totais: uma melhoria em um prompt não deve ocultar uma regressão em outro.
2. Se a qualidade cair enquanto essas verificações ainda forem aprovadas, mantenha a versão de referência, a menos que o resultado atenda aos requisitos previamente acordados e um revisor designado aceite explicitamente a compensação. Registre o motivo e a função do revisor, usando detalhes fictícios neste exercício. Caso contrário, não lance a versão candidata.
3. Verifique o custo e a latência em relação aos limites definidos antes da comparação. Ser aprovada nas outras verificações não torna pronta uma versão com custo inacessível ou lentidão inaceitável.

Execute o conjunto de referência completo pelo menos duas vezes para **cada** versão, mantendo os mesmos prompts, documentos de origem, regras de avaliação e método de cronometragem. No experimento com contexto mais curto, somente a configuração de recuperação muda. Registre cada resposta, contexto recuperado, pontuação, uso de tokens, custo e tempo nas duas execuções; não informe apenas a melhor execução. Investigue resultados inconsistentes em vez de diluir uma falha calculando uma média.

Duas execuções de três prompts são um exercício de aprendizagem, não uma prova de que uma aplicação é segura ou está pronta para produção. Aplicações reais precisam de testes representativos mais amplos, revisão de IA responsável e monitoramento após o lançamento. Para a versão candidata fictícia acima, a regressão de fundamentação já é motivo para manter a versão de referência, mesmo que uma execução posterior seja aprovada.

### Desafio

Escolha um recurso da sua própria aplicação e crie um pequeno conjunto de referência com o comportamento esperado. Avalie-o nas cinco famílias, altere um prompt, modelo ou configuração de recuperação e, em seguida, avalie o mesmo conjunto novamente. Registre o que mudou, por que você acha que mudou e o que investigaria a seguir.

## Muito bem! Continue aprendendo!

Incrível! Agora saiba mais sobre como estruturamos uma aplicação para usar os conceitos com o [aplicativo Contoso Chat](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), para conferir como o Cloud Advocacy apresenta esses conceitos em demonstrações. Para ver mais conteúdo, confira nossa [sessão paralela do Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Agora, confira a Lição 15 para entender como a [Geração Aumentada por Recuperação e os bancos de dados vetoriais](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) impactam a IA generativa e ajudam a criar aplicações mais envolventes!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->