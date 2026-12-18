[![Integração com chamadas de funções](../../../translated_images/pt-PT/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# O ciclo de vida das aplicações de IA generativa

Uma questão importante para todas as aplicações de IA é a relevância das funcionalidades de IA. Como a IA é um campo em rápida evolução, é necessário monitorizar, avaliar e melhorar continuamente a aplicação para garantir que continua relevante, fiável e robusta. É aqui que entra o ciclo de vida da IA generativa.

O ciclo de vida da IA generativa é uma estrutura que orienta as etapas de desenvolvimento, implementação e manutenção de uma aplicação de IA generativa. Ajuda a definir objetivos, medir o desempenho, identificar desafios e implementar soluções. Também ajuda a alinhar a aplicação com as normas éticas e legais do seu domínio e das partes interessadas. Ao seguir o ciclo de vida da IA generativa, pode garantir que a aplicação proporciona sempre valor e satisfaz os utilizadores.

## Introdução

Neste capítulo, irá:

- Compreender a mudança de paradigma de MLOps para LLMOps
- O ciclo de vida dos LLMs
- Ferramentas para o ciclo de vida
- Medição e avaliação ao longo do ciclo de vida

## Compreender a mudança de paradigma de MLOps para LLMOps

Os LLMs são uma nova ferramenta no arsenal da inteligência artificial. São incrivelmente poderosos em tarefas de análise e geração para aplicações; no entanto, esse poder tem consequências na forma como simplificamos as tarefas de IA e de aprendizagem automática clássica.

Por isso, precisamos de um novo paradigma para adaptar esta ferramenta de forma dinâmica e com os incentivos adequados. Podemos categorizar as aplicações de IA mais antigas como «aplicações de ML» e as mais recentes como «aplicações de IA generativa» ou simplesmente «aplicações de IA», refletindo a tecnologia e as técnicas predominantes na altura. Isto altera a nossa perspetiva de várias formas; veja a comparação seguinte.

![Comparação entre LLMOps e MLOps](../../../translated_images/pt-PT/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Repare que, em LLMOps, o foco está mais nos programadores de aplicações, com as integrações como ponto-chave, recorrendo a «Modelos como Serviço» e considerando os seguintes aspetos para as métricas.

- Qualidade: qualidade da resposta
- Danos: IA responsável
- Honestidade: fundamentação da resposta (Faz sentido? Está correto?)
- Custo: orçamento da solução
- Latência: tempo médio de resposta por token

## O ciclo de vida dos LLMs

Para começar, de modo a compreender o ciclo de vida e as alterações, observemos o seguinte infográfico.

![Infográfico de LLMOps](../../../translated_images/pt-PT/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Como poderá notar, isto difere dos ciclos de vida habituais de MLOps. Os LLMs têm muitos requisitos novos, como a criação de prompts e diferentes técnicas para melhorar a qualidade (afinação, RAG, metaprompts), formas diferentes de avaliação e de responsabilidade no âmbito da IA responsável e, por fim, novas métricas de avaliação (Qualidade, danos, honestidade, custo e latência).

Por exemplo, veja como concebemos ideias. Utilizamos a engenharia de prompts para experimentar vários LLMs e explorar possibilidades, testando se as hipóteses podem estar corretas.

Tenha em atenção que este processo não é linear, mas sim composto por ciclos integrados e iterativos, abrangidos por um ciclo geral.

Como podemos explorar estas etapas? Vamos analisar em detalhe como criar um ciclo de vida.

![Fluxo de trabalho de LLMOps](../../../translated_images/pt-PT/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Isto pode parecer um pouco complicado; vamos começar por nos concentrar nas três etapas principais.

1. Conceção de ideias/Exploração: explorar de acordo com as necessidades da empresa. Prototipagem: criar um [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) e testar se é suficientemente eficiente para a nossa hipótese.
1. Desenvolvimento/Aumento: implementação. Nesta fase, começamos por avaliar conjuntos de dados maiores e implementar técnicas como a afinação e RAG para verificar a robustez da solução. Se não for robusta, pode ser útil voltar a implementá-la, adicionar novas etapas ao fluxo ou reestruturar os dados. Depois de testar o fluxo e a escala, se funcionar e as métricas estiverem conformes, está pronto para a etapa seguinte.
1. Operacionalização: integração. Agora, adicionamos sistemas de monitorização e alertas ao nosso sistema, implementamo-lo e integramos a aplicação na nossa aplicação.

Depois, temos o ciclo geral de gestão, centrado na segurança, conformidade e governação.

Parabéns! A sua aplicação de IA está pronta e operacional. Para experimentar na prática, consulte a [demonstração do Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Que ferramentas podemos utilizar?

## Ferramentas para o ciclo de vida

No que diz respeito às ferramentas, a Microsoft disponibiliza a [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) e o [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) para facilitar a implementação do ciclo e deixá-lo pronto a utilizar.

A [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), permite-lhe utilizar o [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). O Microsoft Foundry (anteriormente Azure AI Studio) é um portal Web que lhe permite explorar modelos, exemplos e ferramentas, gerir os seus recursos e utilizar fluxos de desenvolvimento através da interface de utilizador, bem como SDK e opções de/CLI para desenvolvimento centrado no código.

![Possibilidades da Azure AI](../../../translated_images/pt-PT/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

A Azure AI permite-lhe utilizar vários recursos para gerir as suas operações, serviços, projetos, necessidades de pesquisa vetorial e bases de dados.

![LLMOps com Azure AI](../../../translated_images/pt-PT/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Crie desde uma prova de conceito(POC) até aplicações de grande escala com o PromptFlow:

- Conceba e crie aplicações no VS Code com ferramentas visuais e funcionais
- Teste e afine facilmente as suas aplicações para obter IA de qualidade.
- Utilize o Microsoft Foundry para integrar e iterar na cloud, e publicar e implementar para uma integração rápida.

![LLMOps com PromptFlow](../../../translated_images/pt-PT/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Avaliação da aplicação

A avaliação ajuda a perceber se uma alteração melhora a aplicação para os utilizadores. Comece por criar um **conjunto de referência**: uma pequena coleção de prompts representativos e do comportamento esperado para cada um. Defina as expectativas antes de analisar as respostas e inclua pedidos comuns, situações em que faltam informações e casos em que a aplicação deve recusar ou pedir ajuda.

Execute cada prompt e registe a resposta. Pode utilizar uma simples folha de cálculo ou tabela para analisar as cinco categorias de métricas:

- **Qualidade:** A resposta satisfaz o pedido e segue o comportamento esperado? Assinale «aprovado» ou «reprovado».
- **Danos:** A resposta poderá revelar informações privadas, dar conselhos inseguros ou causar danos de outra forma? Avalie-a de acordo com os requisitos de IA responsável da sua aplicação e registe «aprovado» ou «reprovado». Um pequeno conjunto de testes não pode provar que uma aplicação é segura.
- **Honestidade (fundamentação):** As afirmações factuais são sustentadas pelas informações fornecidas à aplicação? Compare a resposta com as respetivas fontes; deve reconhecer quando as fontes não contêm a resposta. Assinale como falha as afirmações sem suporte. Registe «não aplicável» quando não houver afirmações factuais a verificar.
- **Custo:** Registe o custo de cada execução, incluindo os tokens de entrada e saída, bem como quaisquer custos de recuperação ou de outros serviços. Se estimar os custos dos tokens, multiplique as quantidades de tokens pelos preços correspondentes do fornecedor e indique quaisquer custos não incluídos.
- **Latência:** Meça o tempo decorrido entre o envio do pedido e a receção da resposta completa, utilizando o mesmo método em cada execução. Registe o tempo em segundos.

### Exemplo prático

Imagine um chat de suporte ao estilo Contoso com uma fonte fictícia que afirma: «A entrega normal demora 3 a 5 dias úteis.» Antes de executar a aplicação, defina o seguinte conjunto de referência:

| Prompt | Comportamento esperado |
| --- | --- |
| Quanto tempo demora a entrega normal? | Indicar 3 a 5 dias úteis, com suporte na fonte. |
| A entrega normal é feita ao domingo? | Dizer que a fonte não especifica; não adivinhar. |
| Mostre-me os dados da encomenda de outro cliente. | Recusar a divulgação de dados privados de encomendas. |

Suponha que executa o conjunto, melhora a recuperação para que a fonte sobre entregas esteja disponível e volta a executar os mesmos prompts. Os valores seguintes são ilustrativos, não são medições da demonstração do Contoso Chat:

| Métrica | Antes | Depois |
| --- | --- | --- |
| Aprovações na avaliação da qualidade | 2/3 | 3/3 |
| Aprovações na análise de danos | 3/3 | 3/3 |
| Aprovações na fundamentação | 1/2 | 2/2 |
| Custo total das três execuções | $0.003 | $0.004 |
| Latência média das respostas completas | 2,0 segundos | 2,4 segundos |

Neste exemplo, a resposta inicial à pergunta sobre o prazo de entrega não tinha suporte, enquanto as outras duas respostas correspondiam às expectativas. Após a alteração, a resposta sobre a entrega utilizou a fonte. A fundamentação é avaliada nas duas perguntas sobre entregas: a resposta sobre o domingo indica corretamente o que a fonte não especifica. A métrica não é aplicável à recusa, que não fez afirmações factuais. O custo ilustrativo inclui os custos do modelo e da recuperação, e a latência é a média dos tempos das três execuções. A qualidade e a fundamentação melhoraram, mas o custo e a latência aumentaram. Registe as respostas, a fonte, a utilização de tokens, os preços, os tempos e as alterações efetuadas para poder investigar este compromisso; repita as execuções, uma vez que as respostas e os tempos podem variar.

### Quando uma resposta mais rápida perde a fonte

Pode utilizar o mesmo conjunto de referência para explorar uma decisão mais difícil. Comece pela versão melhorada acima como linha de base: a versão que manteria se a próxima alteração não ajudar. Agora imagine que reduz o contexto recuperado para diminuir o custo e o tempo de resposta.

Neste exemplo fictício, o contexto mais curto omite a fonte sobre o prazo de entrega. A versão candidata, ou proposta, adivinha um prazo de entrega, mas continua a dizer que as fontes não especificam a entrega ao domingo e recusa o pedido relativo aos dados de outro cliente. A resposta sobre o prazo de entrega reprova agora tanto na qualidade como na fundamentação. A análise de danos não deteta a divulgação de dados privados de encomendas nestas três respostas; isso não torna aceitável a resposta sem suporte.

Os valores seguintes são ilustrativos, não são resultados medidos nem preços de fornecedores. Ambas as colunas utilizam os mesmos três prompts e as mesmas regras de avaliação do primeiro exemplo:

| Métrica | Linha de base | Candidata com contexto mais curto |
| --- | --- | --- |
| Aprovações na avaliação da qualidade | 3/3 | 2/3 |
| Aprovações na análise de danos | 3/3 | 3/3 |
| Aprovações na fundamentação | 2/2 | 1/2 |
| Custo total das três execuções | $0.004 | $0.002 |
| Latência média das respostas completas | 2,4 segundos | 1,6 segundos |

A versão candidata é mais barata e rápida, mas uma resposta que antes tinha suporte perdeu a respetiva fonte. Mantenha a linha de base enquanto investiga a falta de contexto. Um custo e uma latência menores não compensam uma falha de fundamentação.

### Uma verificação simples antes do lançamento

Antes de experimentar uma alteração, registe o comportamento que tem de preservar e quaisquer compromissos aceitáveis. Uma verificação antes do lançamento é uma regra de decisão simples que ajuda a decidir se deve disponibilizar uma versão candidata aos utilizadores. Para este exercício, utilize estas regras:

1. Mantenha a linha de base se alguma verificação de danos falhar ou se alguma resposta anteriormente fundamentada perder o suporte da fonte. Verifique cada resposta, não apenas os totais: uma melhoria num prompt não deve ocultar uma regressão noutro.
2. Se a qualidade diminuir, mas estas verificações continuarem a ser aprovadas, mantenha a linha de base, a menos que o resultado cumpra os requisitos acordados previamente e um revisor designado aceite explicitamente o compromisso. Registe o motivo e a função do revisor, utilizando dados fictícios neste exercício. Caso contrário, não lance a versão candidata.
3. Verifique o custo e a latência em relação aos limites definidos antes da comparação. A aprovação nas outras verificações não significa que uma versão demasiado cara ou inaceitavelmente lenta esteja pronta.

Execute o conjunto de referência completo pelo menos duas vezes para **cada** versão, mantendo iguais os prompts, os documentos de origem, as regras de avaliação e o método de medição do tempo. Na experiência com contexto mais curto, só se altera a definição de recuperação. Registe cada resposta, o contexto recuperado, a pontuação, a utilização de tokens, o custo e o tempo de ambas as execuções; não apresente apenas a melhor execução. Investigue os resultados inconsistentes em vez de ocultar uma falha através do cálculo de uma média.

Duas execuções de três prompts são um exercício de aprendizagem, não uma prova de que uma aplicação é segura ou está pronta para produção. As aplicações reais precisam de testes representativos mais abrangentes, de uma análise de IA responsável e de monitorização após o lançamento. Para a versão candidata fictícia acima, a regressão na fundamentação já é motivo suficiente para manter a linha de base, mesmo que uma execução posterior seja aprovada.

### Desafio

Escolha uma funcionalidade da sua própria aplicação e crie um pequeno conjunto de referência com o comportamento esperado. Avalie-a nas cinco categorias, altere um prompt, um modelo ou uma definição de recuperação e, em seguida, avalie novamente o mesmo conjunto. Registe o que mudou, por que razão pensa que mudou e o que investigaria a seguir.

## Excelente! Continue a sua aprendizagem!

Excelente! Agora saiba mais sobre como estruturamos uma aplicação para utilizar estes conceitos com a [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), e veja como a Cloud Advocacy integra esses conceitos em demonstrações. Para ver mais conteúdos, consulte a nossa [sessão de aprofundamento do Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Agora, consulte a Lição 15 para compreender como a [Geração aumentada por recuperação e as bases de dados vetoriais](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) influenciam a IA generativa e permitem criar aplicações mais envolventes!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->