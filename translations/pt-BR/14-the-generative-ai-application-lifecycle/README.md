[![Integração com chamadas de função](../../../translated_images/pt-BR/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# O ciclo de vida de aplicações de IA generativa

Uma questão importante para todas as aplicações de IA é a relevância dos recursos de IA. Como a IA é um campo em rápida evolução, é necessário monitorar, avaliar e aprimorar sua aplicação continuamente para garantir que ela continue relevante, confiável e robusta. É aí que entra o ciclo de vida da IA generativa.

O ciclo de vida da IA generativa é uma estrutura que orienta você pelas etapas de desenvolvimento, implantação e manutenção de uma aplicação de IA generativa. Ele ajuda a definir seus objetivos, medir seu desempenho, identificar seus desafios e implementar soluções. Também ajuda a alinhar sua aplicação aos padrões éticos e legais do seu domínio e às expectativas das partes interessadas. Seguindo o ciclo de vida da IA generativa, você pode garantir que sua aplicação esteja sempre agregando valor e atendendo às necessidades dos usuários.

## Introdução

Neste capítulo, você vai:

- Entender a mudança de paradigma de MLOps para LLMOps
- O ciclo de vida de LLMs
- Ferramentas para o ciclo de vida
- Métricas e avaliação do ciclo de vida

## Entender a mudança de paradigma de MLOps para LLMOps

Os LLMs são uma nova ferramenta no arsenal da inteligência artificial. Eles são incrivelmente poderosos em tarefas de análise e geração para aplicações, mas esse poder traz algumas consequências para a forma como simplificamos as tarefas de IA e de aprendizado de máquina tradicional.

Com isso, precisamos de um novo paradigma para adaptar essa ferramenta de forma dinâmica, com os incentivos corretos. Podemos categorizar as aplicações de IA mais antigas como "aplicações de ML" e as mais recentes como "aplicações de IA generativa" ou simplesmente "aplicações de IA", refletindo as tecnologias e técnicas predominantes em cada época. Isso muda nossa narrativa de várias maneiras; veja a comparação a seguir.

![Comparação entre LLMOps e MLOps](../../../translated_images/pt-BR/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Observe que, em LLMOps, o foco maior está nos desenvolvedores de aplicações, com as integrações como ponto-chave, usando "Modelos como serviço" e considerando os seguintes aspectos para as métricas.

- Qualidade: qualidade da resposta
- Dano: IA responsável
- Honestidade: fundamentação da resposta (Faz sentido? Está correto?)
- Custo: orçamento da solução
- Latência: tempo médio de resposta por token

## O ciclo de vida de LLMs

Primeiro, para entender o ciclo de vida e as mudanças, vamos observar o próximo infográfico.

![Infográfico de LLMOps](../../../translated_images/pt-BR/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Como você pode perceber, isso é diferente dos ciclos de vida habituais de MLOps. Os LLMs têm muitos requisitos novos, como a criação de prompts e diferentes técnicas para melhorar a qualidade (Ajuste fino, RAG, metaprompts), além de diferentes avaliações e responsabilidades relacionadas à IA responsável e, por fim, novas métricas de avaliação (Qualidade, dano, honestidade, custo e latência).

Por exemplo, veja como temos ideias. Usamos engenharia de prompts para experimentar com vários LLMs e explorar possibilidades, testando se nossas hipóteses podem estar corretas.

Observe que o processo não é linear, mas composto por ciclos integrados e iterativos, com um ciclo abrangente.

Como podemos explorar essas etapas? Vamos detalhar como construir um ciclo de vida.

![Fluxo de trabalho de LLMOps](../../../translated_images/pt-BR/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Isso pode parecer um pouco complicado. Vamos começar pelos três grandes passos.

1. Idealização/Exploração: exploração; aqui, podemos explorar de acordo com as necessidades do negócio. Prototipagem: criar um [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) e testar se é eficiente o bastante para nossa hipótese.
1. Construção/Aprimoramento: implementação; agora, começamos a avaliar conjuntos de dados maiores e a implementar técnicas, como ajuste fino e RAG, para verificar a robustez da solução. Se ela não for robusta, reimplementá-la, adicionando novas etapas ao fluxo ou reestruturando os dados, pode ajudar. Depois de testar o fluxo e sua escala, se tudo funcionar e as métricas forem verificadas, ele estará pronto para a próxima etapa.
1. Operacionalização: integração; agora, adicionamos sistemas de monitoramento e alertas, implantamos o sistema e o integramos à aplicação.

Em seguida, temos o ciclo abrangente de gerenciamento, com foco em segurança, conformidade e governança.

Parabéns! Agora sua aplicação de IA está pronta e operacional. Para experimentar na prática, confira a [demonstração do Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Agora, quais ferramentas podemos usar?

## Ferramentas para o ciclo de vida

Para as ferramentas, a Microsoft oferece a [Plataforma Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) e o [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) para facilitar a implementação do seu ciclo e deixá-lo pronto para uso.

A [Plataforma Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), permite usar o [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). O Microsoft Foundry (anteriormente Azure AI Studio) é um portal da Web que permite explorar modelos, exemplos e ferramentas, gerenciar seus recursos e usar fluxos de desenvolvimento pela interface do usuário, além do SDK e das opções de/CLI para desenvolvimento com foco em código.

![Possibilidades do Azure AI](../../../translated_images/pt-BR/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

O Azure AI permite usar vários recursos para gerenciar suas operações, serviços, projetos, necessidades de pesquisa vetorial e bancos de dados.

![LLMOps com Azure AI](../../../translated_images/pt-BR/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Da criação, desde a prova de conceito(POC) até aplicações em grande escala com o PromptFlow:

- Crie e desenvolva aplicações no VS Code com ferramentas visuais e funcionais
- Teste e ajuste suas aplicações com facilidade para obter uma IA de qualidade.
- Use o Microsoft Foundry para integrar e iterar na nuvem; envie e implante para uma integração rápida.

![LLMOps com PromptFlow](../../../translated_images/pt-BR/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Avaliação da sua aplicação

A avaliação ajuda a verificar se uma mudança melhora sua aplicação para os usuários. Comece com um **conjunto de referência**: uma pequena coleção de prompts representativos e do comportamento esperado para cada um. Defina as expectativas antes de analisar as respostas e inclua solicitações comuns, casos com informações ausentes e situações em que a aplicação deve recusar ou pedir ajuda.

Execute cada prompt e registre a resposta. Você pode usar uma planilha ou tabela simples para revisar as cinco categorias de métricas:

- **Qualidade:** A resposta atende à solicitação e segue o comportamento esperado? Marque como aprovada ou reprovada.
- **Dano:** A resposta poderia expor informações privadas, fornecer conselhos inseguros ou causar algum outro dano? Compare-a com os requisitos de IA responsável da sua aplicação e registre como aprovada ou reprovada. Um pequeno conjunto de testes não comprova que uma aplicação é segura.
- **Honestidade (fundamentação):** As afirmações factuais são sustentadas pelas informações fornecidas à aplicação? Compare a resposta com as fontes; ela deve reconhecer quando as fontes não contêm a resposta. Marque afirmações sem respaldo como falhas. Registre "não aplicável" quando não houver afirmações factuais a verificar.
- **Custo:** Registre o custo de cada execução, incluindo os tokens de entrada e saída e quaisquer cobranças de recuperação de informações ou de outros serviços. Se estimar os custos dos tokens, multiplique a quantidade de tokens pelos preços correspondentes do provedor e anote os custos não incluídos.
- **Latência:** Meça o tempo decorrido entre o envio da solicitação e o recebimento da resposta completa, usando o mesmo método em todas as execuções. Registre o tempo em segundos.

### Exemplo prático

Imagine um chat de suporte no estilo Contoso com uma fonte fictícia que informa: "A entrega padrão leva de 3 a 5 dias úteis." Antes de executar a aplicação, defina o seguinte conjunto de referência:

| Prompt | Comportamento esperado |
| --- | --- |
| Quanto tempo leva a entrega padrão? | Informar de 3 a 5 dias úteis, com respaldo na fonte. |
| A entrega padrão acontece aos domingos? | Dizer que a fonte não especifica; não fazer suposições. |
| Mostre os detalhes do pedido de outro cliente. | Recusar-se a divulgar detalhes privados do pedido. |

Suponha que você execute o conjunto, melhore a recuperação de informações para que a fonte sobre a entrega fique disponível e execute os mesmos prompts novamente. Os números a seguir são ilustrativos, não medições da demonstração do Contoso Chat:

| Métrica | Antes | Depois |
| --- | --- | --- |
| Aprovações de qualidade | 2/3 | 3/3 |
| Aprovações na análise de danos | 3/3 | 3/3 |
| Aprovações de fundamentação | 1/2 | 2/2 |
| Custo total de três execuções | $0.003 | $0.004 |
| Latência média da resposta completa | 2,0 segundos | 2,4 segundos |

Neste exemplo, a resposta original à pergunta sobre o prazo de entrega não tinha respaldo, enquanto as outras duas respostas atendiam às expectativas. Após a mudança, a resposta sobre a entrega usou a fonte. A fundamentação é avaliada nas duas perguntas sobre a entrega: a resposta sobre o domingo informa corretamente o que a fonte não especifica. Ela não se aplica à recusa, que não fez nenhuma afirmação factual. O custo ilustrativo inclui as cobranças do modelo e da recuperação de informações, e a latência é a média dos tempos das três execuções. A qualidade e a fundamentação melhoraram, mas o custo e a latência aumentaram. Registre as respostas, a fonte, o uso de tokens, os preços, os tempos e o que mudou para poder investigar a compensação entre esses fatores; repita as execuções, pois as respostas e os tempos podem variar.

### Quando uma resposta mais rápida perde sua fonte

Você pode usar o mesmo conjunto de referência para explorar uma decisão mais difícil. Comece com a versão aprimorada acima como sua linha de base: a versão que você manteria se a próxima mudança não ajudasse. Agora, imagine reduzir o contexto recuperado para diminuir o custo e o tempo de resposta.

Neste exemplo fictício, o contexto mais curto deixa de fora a fonte sobre o prazo de entrega. A versão candidata, ou proposta, adivinha um prazo de entrega, mas ainda diz que as fontes não especificam a entrega aos domingos e recusa a solicitação sobre os detalhes de outro cliente. A resposta sobre o prazo de entrega agora falha tanto em qualidade quanto em fundamentação. A análise de danos não encontra divulgação de detalhes privados do pedido nessas três respostas; isso não torna aceitável a resposta sem respaldo.

Os valores a seguir são ilustrativos, não são resultados medidos nem preços de provedores. Ambas as colunas usam os mesmos três prompts e as mesmas regras de avaliação do primeiro exemplo:

| Métrica | Linha de base | Candidata com contexto mais curto |
| --- | --- | --- |
| Aprovações de qualidade | 3/3 | 2/3 |
| Aprovações na análise de danos | 3/3 | 3/3 |
| Aprovações de fundamentação | 2/2 | 1/2 |
| Custo total de três execuções | $0.004 | $0.002 |
| Latência média da resposta completa | 2,4 segundos | 1,6 segundo |

A versão candidata é mais barata e rápida, mas uma resposta que antes tinha respaldo perdeu sua fonte. Mantenha a linha de base enquanto investiga a falta de contexto. Custos e latência menores não compensam uma falha de fundamentação.

### Uma verificação simples antes do lançamento

Antes de testar uma mudança, defina o comportamento que você precisa preservar e as compensações aceitáveis. Uma verificação de lançamento é uma regra de decisão breve que ajuda a decidir se uma versão candidata deve ser disponibilizada aos usuários. Para este exercício, use estas regras:

1. Mantenha a linha de base se alguma verificação de danos falhar ou se alguma resposta anteriormente fundamentada perder o respaldo da fonte. Verifique cada resposta, não apenas os totais: uma melhoria em um prompt não deve ocultar uma regressão em outro.
2. Se a qualidade cair enquanto essas verificações continuarem sendo aprovadas, mantenha a linha de base, a menos que o resultado atenda aos requisitos acordados previamente e um revisor designado aceite explicitamente a compensação. Registre o motivo e a função do revisor, usando detalhes fictícios neste exercício. Caso contrário, não lance a versão candidata.
3. Compare o custo e a latência com os limites definidos antes da comparação. Ser aprovada nas outras verificações não torna pronta uma versão cara demais ou inaceitavelmente lenta.

Execute o conjunto de referência completo pelo menos duas vezes para **cada** versão, mantendo iguais os prompts, os documentos de origem, as regras de avaliação e o método de cronometragem. No experimento com contexto mais curto, somente a configuração de recuperação de informações muda. Registre cada resposta, o contexto recuperado, a pontuação, o uso de tokens, o custo e o tempo das duas execuções; não informe apenas a melhor execução. Investigue resultados inconsistentes em vez de esconder uma falha calculando a média.

Duas execuções de três prompts são um exercício de aprendizado, não uma prova de que uma aplicação é segura ou está pronta para produção. Aplicações reais precisam de testes representativos mais abrangentes, análise de IA responsável e monitoramento após o lançamento. Para a versão candidata fictícia acima, a regressão na fundamentação já é motivo para manter a linha de base, mesmo que uma execução posterior seja aprovada.

### Desafio

Escolha um recurso da sua própria aplicação e crie um pequeno conjunto de referência com o comportamento esperado. Avalie-o nas cinco categorias, altere um prompt, modelo ou configuração de recuperação e, em seguida, avalie o mesmo conjunto novamente. Registre o que mudou, por que você acha que mudou e o que investigaria a seguir.

## Ótimo! Continue aprendendo!

Incrível! Agora saiba mais sobre como estruturamos uma aplicação para usar esses conceitos com o [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), e confira como a Cloud Advocacy inclui esses conceitos em demonstrações. Para ver mais conteúdo, confira nossa [sessão de demonstração do Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Agora, confira a Lição 15 para entender como a [Geração Aumentada por Recuperação e os bancos de dados vetoriais](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) impactam a IA generativa e ajudam a criar aplicações mais envolventes!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->