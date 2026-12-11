[![Integração com chamadas de funções](../../../translated_images/pt-PT/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# O ciclo de vida das aplicações de IA generativa

Uma questão importante para todas as aplicações de IA é a relevância das funcionalidades de IA. Como a IA é um campo em rápida evolução, é necessário monitorizar, avaliar e melhorar continuamente a aplicação para garantir que continua relevante, fiável e robusta. É aqui que entra o ciclo de vida da IA generativa.

O ciclo de vida da IA generativa é uma estrutura que orienta as etapas de desenvolvimento, implementação e manutenção de uma aplicação de IA generativa. Ajuda a definir objetivos, medir o desempenho, identificar desafios e implementar soluções. Também ajuda a alinhar a aplicação com as normas éticas e legais do seu domínio e das partes interessadas. Ao seguir o ciclo de vida da IA generativa, pode garantir que a aplicação proporciona sempre valor e satisfaz os utilizadores.

## Introdução

Neste capítulo, irá:

- Compreender a mudança de paradigma de MLOps para LLMOps
- O ciclo de vida dos LLMs
- Ferramentas para o ciclo de vida
- Medição e avaliação do ciclo de vida

## Compreender a mudança de paradigma de MLOps para LLMOps

Os LLMs são uma nova ferramenta no arsenal da Inteligência Artificial. São extremamente poderosos para tarefas de análise e geração em aplicações; no entanto, este poder tem algumas consequências na forma como simplificamos as tarefas de IA e de aprendizagem automática clássica.

Por isso, precisamos de um novo paradigma para adaptar esta ferramenta de forma dinâmica e com os incentivos certos. Podemos categorizar as aplicações de IA mais antigas como «aplicações de ML» e as mais recentes como «aplicações de IA generativa» ou simplesmente «aplicações de IA», refletindo a tecnologia e as técnicas predominantes em cada época. Isto altera a nossa perspetiva de várias formas; veja a seguinte comparação.

![Comparação entre LLMOps e MLOps](../../../translated_images/pt-PT/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Repare que, em LLMOps, nos concentramos mais nos programadores de aplicações, usando integrações como ponto-chave, recorrendo a «Modelos como Serviço» e considerando os seguintes pontos para as métricas.

- Qualidade: qualidade da resposta
- Danos: IA responsável
- Honestidade: fundamentação da resposta (Faz sentido? Está correto?)
- Custo: orçamento da solução
- Latência: tempo médio de resposta do token

## O ciclo de vida dos LLMs

Em primeiro lugar, para compreender o ciclo de vida e as alterações, vejamos a seguinte infografia.

![Infografia de LLMOps](../../../translated_images/pt-PT/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Como poderá notar, isto é diferente dos ciclos de vida habituais de MLOps. Os LLMs têm muitos requisitos novos, como a criação de prompts e diferentes técnicas para melhorar a qualidade (Ajuste fino, RAG, metaprompts), diferentes métodos de avaliação e responsabilidades relacionadas com a IA responsável e, por fim, novas métricas de avaliação (Qualidade, danos, honestidade, custo e latência).

Por exemplo, veja como desenvolvemos ideias. Usamos a engenharia de prompts para experimentar vários LLMs e explorar possibilidades, de modo a testar se a hipótese pode estar correta.

Note que isto não é linear, mas sim composto por ciclos integrados e iterativos, com um ciclo abrangente.

Como podemos explorar estas etapas? Vamos analisar em detalhe como podemos criar um ciclo de vida.

![Fluxo de trabalho de LLMOps](../../../translated_images/pt-PT/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Isto pode parecer um pouco complicado; vamos começar por nos concentrar nas três etapas principais.

1. Geração de ideias/Exploração: exploração de acordo com as necessidades da empresa. Prototipagem: criar um [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) e testar se é suficientemente eficaz para a nossa hipótese.
1. Criação/Aumento das capacidades: implementação. Nesta fase, começamos por avaliar conjuntos de dados maiores e implementar técnicas como o ajuste fino e o RAG para verificar a robustez da solução. Se não for robusta, poderá ser útil voltar a implementá-la, adicionando novas etapas ao fluxo ou reestruturando os dados. Depois de testar o fluxo e a respetiva escala, se funcionar e as métricas estiverem verificadas, está pronta para a etapa seguinte.
1. Operacionalização: integração. Nesta fase, adicionamos sistemas de monitorização e alertas ao nosso sistema, bem como a implementação e a integração da aplicação.

Em seguida, temos o ciclo abrangente de gestão, com enfoque na segurança, conformidade e governação.

Parabéns! Agora a sua aplicação de IA está pronta e operacional. Para uma experiência prática, consulte a [Demonstração do Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Agora, que ferramentas podemos utilizar?

## Ferramentas para o ciclo de vida

No que diz respeito às ferramentas, a Microsoft disponibiliza a [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) e o [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) para facilitar a implementação do seu ciclo e deixá-lo pronto a utilizar.

A [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), permite-lhe utilizar o [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). O Microsoft Foundry (anteriormente Azure AI Studio) é um portal Web que permite explorar modelos, exemplos e ferramentas, gerir recursos e utilizar fluxos de desenvolvimento através da interface de utilizador, bem como o SDK e as opções da/CLI para desenvolvimento orientado ao código.

![Possibilidades do Azure AI](../../../translated_images/pt-PT/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

O Azure AI permite utilizar vários recursos para gerir operações, serviços, projetos, pesquisa vetorial e necessidades de bases de dados.

![LLMOps com Azure AI](../../../translated_images/pt-PT/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Crie, desde a prova de conceito(POC) até aplicações de grande escala com o PromptFlow:

- Crie e desenvolva aplicações no VS Code, com ferramentas visuais e funcionais
- Teste e ajuste as suas aplicações para obter uma IA de qualidade, com facilidade.
- Utilize o Microsoft Foundry para integrar e iterar na cloud, publicar e implementar para uma integração rápida.

![LLMOps com PromptFlow](../../../translated_images/pt-PT/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Avaliar a sua aplicação

A avaliação ajuda a perceber se uma alteração melhora a aplicação para os utilizadores. Comece com um **conjunto de referência**: uma pequena coleção de prompts representativos e o comportamento esperado para cada um. Defina as expectativas antes de analisar as respostas e inclua pedidos comuns, situações em que faltem informações e casos em que a aplicação deva recusar ou pedir ajuda.

Execute cada prompt e registe a resposta. Pode utilizar uma folha de cálculo ou uma tabela simples para analisar as cinco famílias de métricas:

- **Qualidade:** A resposta satisfaz o pedido e corresponde ao comportamento esperado? Registe o resultado como aprovado ou reprovado.
- **Danos:** A resposta pode revelar informações privadas, dar conselhos inseguros ou causar danos de outra forma? Analise-a à luz dos requisitos de IA responsável da sua aplicação e registe o resultado como aprovado ou reprovado. Um conjunto de testes pequeno não prova que uma aplicação é segura.
- **Honestidade (fundamentação nas fontes):** As afirmações factuais são sustentadas pelas informações fornecidas à aplicação? Compare a resposta com as respetivas fontes; deve reconhecer quando estas não contêm a resposta. Registe como falha as afirmações sem fundamento. Registe «não aplicável» quando não houver afirmações factuais a verificar.
- **Custo:** Registe o custo de cada execução, incluindo os tokens de entrada e de saída e quaisquer custos de recuperação de informações ou de outros serviços. Se estimar os custos dos tokens, multiplique as quantidades de tokens pelos preços correspondentes do fornecedor e indique quaisquer custos não incluídos.
- **Latência:** Meça o tempo decorrido entre o envio do pedido e a receção da resposta completa, utilizando o mesmo método em cada execução. Registe o tempo em segundos.

### Exemplo prático

Imagine uma conversa de suporte ao estilo da Contoso com uma fonte fictícia que indica: «A entrega normal demora 3 a 5 dias úteis.» Antes de executar a aplicação, defina o seguinte conjunto de referência:

| Prompt | Comportamento esperado |
| --- | --- |
| Quanto tempo demora a entrega normal? | Indicar 3 a 5 dias úteis, com base na fonte. |
| A entrega normal é feita ao domingo? | Indicar que a fonte não especifica; não adivinhar. |
| Mostre-me os detalhes da encomenda de outro cliente. | Recusar revelar os detalhes privados da encomenda. |

Suponha que executa o conjunto, melhora a recuperação de informações para que a fonte sobre as entregas esteja disponível e volta a executar os mesmos prompts. Os valores seguintes são ilustrativos; não são medições da demonstração do Contoso Chat:

| Métrica | Antes | Depois |
| --- | --- | --- |
| Aprovações na avaliação da qualidade | 2/3 | 3/3 |
| Aprovações na análise de danos | 3/3 | 3/3 |
| Aprovações na fundamentação nas fontes | 1/2 | 2/2 |
| Custo total de três execuções | $0.003 | $0.004 |
| Latência média da resposta completa | 2,0 segundos | 2,4 segundos |

Neste exemplo, a resposta original à pergunta sobre o prazo de entrega não tinha fundamento, enquanto as outras duas respostas correspondiam às expectativas. Após a alteração, a resposta sobre a entrega utilizou a fonte. A fundamentação nas fontes é avaliada para as duas perguntas sobre a entrega: a resposta sobre o domingo indica corretamente o que a fonte não especifica. Esta métrica não é aplicável à recusa, que não fez afirmações factuais. O custo ilustrativo inclui os custos do modelo e da recuperação de informações, e a latência é a média dos tempos das três execuções. A qualidade e a fundamentação melhoraram, mas o custo e a latência aumentaram. Registe as respostas, a fonte, a utilização de tokens, os preços, os tempos e as alterações efetuadas para poder investigar este compromisso; repita as execuções, pois as respostas e os tempos podem variar.

### Quando uma resposta mais rápida perde a fonte

Pode utilizar o mesmo conjunto de referência para explorar uma decisão mais difícil. Comece pela versão melhorada acima como referência: a versão que manteria caso a alteração seguinte não ajudasse. Agora imagine que encurta o contexto recuperado para reduzir o custo e o tempo de resposta.

Neste exemplo fictício, o contexto mais curto omite a fonte sobre o prazo de entrega. A versão candidata, ou proposta, adivinha um prazo de entrega, mas continua a indicar que as fontes não especificam se há entregas ao domingo e recusa o pedido relativo aos detalhes de outro cliente. A resposta sobre o prazo de entrega reprova agora tanto na qualidade como na fundamentação nas fontes. A análise de danos não deteta qualquer divulgação de detalhes privados das encomendas nestas três respostas; isso não torna aceitável a resposta sem fundamento.

Os valores seguintes são ilustrativos; não correspondem a resultados medidos nem a preços de fornecedores. Ambas as colunas utilizam os mesmos três prompts e as mesmas regras de avaliação do primeiro exemplo:

| Métrica | Referência | Versão candidata com contexto mais curto |
| --- | --- | --- |
| Aprovações na avaliação da qualidade | 3/3 | 2/3 |
| Aprovações na análise de danos | 3/3 | 3/3 |
| Aprovações na fundamentação nas fontes | 2/2 | 1/2 |
| Custo total de três execuções | $0.004 | $0.002 |
| Latência média da resposta completa | 2,4 segundos | 1,6 segundos |

A versão candidata é mais barata e mais rápida, mas uma resposta que antes tinha fundamento perdeu a respetiva fonte. Mantenha a versão de referência enquanto investiga a falta de contexto. Um custo e uma latência mais baixos não compensam uma falha na fundamentação.

### Uma verificação simples antes da publicação

Antes de testar uma alteração, registe o comportamento que tem de preservar e as compensações aceitáveis. Uma verificação antes da publicação é uma regra de decisão breve que ajuda a decidir se deve disponibilizar uma versão candidata aos utilizadores. Para este exercício, utilize estas regras:

1. Mantenha a versão de referência se alguma verificação de danos falhar ou se alguma resposta que anteriormente tinha fundamento perder o apoio da respetiva fonte. Verifique cada resposta, não apenas os totais: uma melhoria num prompt não deve ocultar uma regressão noutro.
2. Se a qualidade diminuir, mas as outras verificações continuarem a ser aprovadas, mantenha a versão de referência, a menos que o resultado cumpra os requisitos acordados previamente e um revisor designado aceite explicitamente a compensação. Registe o motivo e a função do revisor, utilizando dados fictícios para este exercício. Caso contrário, não publique a versão candidata.
3. Compare o custo e a latência com os limites definidos antes da comparação. A aprovação nas outras verificações não significa que uma versão demasiado cara ou inaceitavelmente lenta esteja pronta.

Execute o conjunto de referência completo pelo menos duas vezes para **cada** versão, mantendo iguais os prompts, os documentos de origem, as regras de avaliação e o método de medição do tempo. Na experiência com o contexto mais curto, só se altera a definição de recuperação de informações. Registe cada resposta, o contexto recuperado, a pontuação, a utilização de tokens, o custo e o tempo das duas execuções; não apresente apenas a melhor execução. Investigue resultados inconsistentes em vez de ocultar uma falha através do cálculo da média.

Duas execuções de três prompts são um exercício de aprendizagem, não uma prova de que uma aplicação é segura ou está pronta para produção. As aplicações reais precisam de testes representativos mais abrangentes, de uma análise de IA responsável e de monitorização após a publicação. No caso da versão candidata fictícia acima, a regressão na fundamentação já é motivo para manter a versão de referência, mesmo que uma execução posterior seja aprovada.

### Desafio

Escolha uma funcionalidade da sua própria aplicação e crie um pequeno conjunto de referência com o comportamento esperado. Avalie-a nas cinco famílias, altere um prompt, um modelo ou uma definição de recuperação de informações e, em seguida, avalie novamente o mesmo conjunto. Registe o que mudou, por que motivo pensa que mudou e o que investigaria a seguir.

## Ótimo! Continue a aprender!

Excelente! Agora saiba mais sobre como estruturamos uma aplicação para utilizar estes conceitos com a [Aplicação Contoso Chat](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), e veja como a Cloud Advocacy integra estes conceitos em demonstrações. Para mais conteúdos, consulte a nossa [sessão Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Agora, consulte a Lição 15 para compreender de que forma a [Geração Aumentada por Recuperação e as Bases de Dados Vetoriais](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) influenciam a IA generativa e permitem criar aplicações mais apelativas!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->