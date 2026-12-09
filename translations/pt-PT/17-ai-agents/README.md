[![Vídeo da lição sobre agentes de IA (gravado antes desta atualização de dezembro de 2026)](../../../translated_images/pt-PT/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Criar agentes de IA

## Introdução

Os agentes de IA combinam um modelo de linguagem com ferramentas e o estado da conversa. Em vez de apenas
sugerir o que fazer, um agente pode escolher uma ferramenta disponível, inspecionar o seu resultado e
decidir o que fazer a seguir. É o programador que decide que ações o agente pode executar.

Esta lição aborda três componentes complementares da plataforma da Microsoft:

- **Microsoft Agent Framework**: escrever e orquestrar agentes em Python ou .NET.
- **Foundry Agent Service**: utilizar um serviço gerido para definições de agentes, conversas e ferramentas.
- **Microsoft Foundry Models**: descobrir e implementar os modelos utilizados pelos agentes.

O vídeo original apresenta frameworks anteriores. Siga os exemplos abaixo para conhecer a
implementação atual. As informações sobre produtos e pacotes foram verificadas em **4 de dezembro de 2026**.

## Objetivos de aprendizagem

Depois de concluir esta lição, será capaz de:

- Explicar a definição de agente como **LLM + estado + ferramentas** .
- Criar um agente do Agent Framework com uma ferramenta de função tipada e autenticação por Microsoft Entra ID.
- Preservar o estado da conversa e coordenar vários agentes.
- Escolher entre executar a sua própria aplicação de agentes e utilizar o Foundry Agent Service.
- Avaliar o comportamento dos agentes e proteger as ferramentas com permissões e aprovação humana.

## O que são agentes de IA?

**Os agentes de IA permitem que os grandes modelos de linguagem (LLM) executem tarefas, dando-lhes acesso
a estado e ferramentas.**

![Um agente combina um modelo de linguagem, o estado da conversa e ferramentas para agir em resposta a um pedido de um utilizador.](../../../translated_images/pt-PT/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Modelo de linguagem de grande dimensão** - O modelo interpreta um pedido e propõe a ação seguinte.
Os exemplos no catálogo do Foundry incluem `gpt-5-mini` (versão `2025-08-07`),
`gpt-5.4-mini` (versão `2026-03-17`) e `Llama-3.3-70B-Instruct`. Estes estão
em disponibilidade geral (GA) na
[tabela do ciclo de vida dos modelos](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
A disponibilidade geral não significa que estejam disponíveis em todas as regiões ou que sejam compatíveis com todas as ferramentas. Esta lição
utiliza a opção predefinida do curso, `gpt-5-mini`, implementada com um nome à sua escolha.

**Estado** - O histórico da conversa, os resultados das ferramentas e os dados da aplicação fornecem contexto
para o turno seguinte. O estado não é o mesmo que o treino do modelo e não
sobrevive automaticamente ao reinício de um processo.

**Ferramentas** - Funções, serviços de pesquisa, API ou outros agentes executam tarefas específicas.
O modelo solicita uma chamada de ferramenta; a aplicação ou o serviço executa-a.
Dar uma ferramenta a um modelo não lhe dá permissão para contornar os controlos de acesso da aplicação.

## Quando utilizar agentes

Os agentes são úteis quando o passo seguinte depende de informações descobertas durante uma tarefa.
Um assistente educativo pode obter orientações sobre um curso, verificar os pré-requisitos de uma lição e
fazer uma pergunta de esclarecimento a um formando. Um agente de suporte pode diagnosticar um problema e redigir
um pedido de suporte para aprovação por uma pessoa.

Utilize código convencional para um cálculo fixo ou uma sequência previsível. Utilize recuperação de informação e uma
única chamada ao modelo quando precisar apenas de uma resposta fundamentada em documentos. Vários agentes
aumentam a latência, os custos e os modos de falha: comece com um e acrescente outros apenas quando houver uma razão clara.

| A sua necessidade | Um ponto de partida adequado | O que gere |
| --- | --- | --- |
| Lógica Python/.NET personalizada, fluxos de trabalho explícitos e ferramentas locais | Microsoft Agent Framework | A sua aplicação, alojamento, armazenamento de estado e telemetria |
| Definições de agentes geridas, ferramentas no serviço e conversas | Foundry Agent Service | Configuração dos agentes, acesso, avaliações e recursos ligados; o Foundry gere o serviço de agentes |
| Uma aplicação existente baseada em grafos ou outro ecossistema | Outras frameworks, como LangGraph | A sua aplicação e as integrações da framework; o Foundry pode continuar a fornecer modelos |

Estas opções não são mutuamente exclusivas. O Agent Framework pode chamar o Foundry Agent Service,
e o código do Agent Framework pode ser empacotado como um agente alojado no Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
disponibiliza um catálogo de modelos da Microsoft, da OpenAI e de outros fornecedores. Consulte o
cartão de um modelo para conhecer a respetiva licença, ciclo de vida, API suportadas, chamadas de ferramentas, regiões e preços.
Não parta do princípio de que alterar o nome de um modelo preserva o comportamento do agente.

### Implementar um modelo e autenticar-se

1. Siga as instruções de [configuração do fornecedor do curso](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   e o [guia de início rápido de recursos do Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   para criar um recurso e um projeto do Foundry na sua subscrição do Azure.
2. No [catálogo do Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   escolha `gpt-5-mini` e implemente-o utilizando uma implementação **Global Standard** disponível.
   Registe o **nome da implementação**, e não apenas o ID do modelo no catálogo.
3. Copie o **endpoint do projeto** da página de boas-vindas/descrição geral do projeto. Tem um aspeto semelhante a
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Peça ao administrador a função **Foundry User** no âmbito adequado do Foundry (anteriormente **Azure AI User**) para invocar modelos e agentes. A criação de recursos ou implementações exige
   permissões adicionais; consulte os
   pré-requisitos do [guia de início rápido](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Instale a [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   execute `az login`e selecione a subscrição pretendida com `az account set --subscription <subscription-id>`.
   Os exemplos utilizam `AzureCliCredential` localmente. No Azure, prefira uma identidade gerida
   configurada para o efeito, em vez de uma sessão CLI de um programador.

> [!IMPORTANT]
> O Foundry é uma forma simples de explorar modelos, **não uma promessa de inferência gratuita**.
> Verifique a elegibilidade para a avaliação, a faturação da subscrição, os custos dos modelos e das ferramentas e as quotas antes de
> executar os exemplos. Defina um orçamento e remova os recursos de que já não precisa.

### Compreender as opções de implementação

**Serverless API** significa que a Microsoft gere a infraestrutura de inferência. Dentro dessa
opção, as implementações **Standard** são cobradas por token, enquanto as implementações **Provisioned** reservam
capacidade de débito. As opções Global, Data Zone e baseadas em regiões geográficas afetam
o local onde a inferência é processada. A capacidade aprovisionada é normalmente desnecessária para este exercício.
A computação gerida é uma opção separada para modelos que precisam de computação dedicada.
Consulte a [comparação dos tipos de implementação](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, versão `2025-11-18`, está em disponibilidade geral e seleciona entre os modelos subjacentes suportados
. Não dispensa a verificação da compatibilidade das ferramentas nem a avaliação dos resultados.
Utilize uma implementação específica para esta lição, para facilitar a interpretação das comparações.

> [!NOTE]
> **Já utilizou GitHub Models? Saiba como fazer a transição.** O serviço foi descontinuado em
> **30 de julho de 2026**, incluindo a respetiva API de inferência. Crie um projeto do Foundry, implemente um
> modelo, substitua o endpoint e o antigo token de acesso ao modelo pela autenticação
> por Entra ID. Remova o antigo segredo de acesso ao modelo do seu ambiente.
> Consulte o [guia oficial de migração](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Segue-se uma comparação para migração, **não um exemplo antigo executável**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

O [exemplo de acesso ao modelo](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) completo carrega `.env`, autentica-se,
chama o modelo implementado e fecha os respetivos clientes. Os endpoints de projeto e os endpoints
de recurso são diferentes: não acrescente um caminho de projeto a um endpoint de recurso por suposição.

**Alternativa com chave de API:** os exemplos existentes do curso que utilizam o endpoint `/openai/v1/`
de um recurso podem passar ao cliente OpenAI uma chave de `AZURE_INFERENCE_CREDENTIAL` .
Esta não é a opção predefinida aqui. Não passe uma chave como credencial do Entra nem parta do princípio de que uma
chave de recurso concede acesso às API de gestão de agentes do projeto.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
é a framework de código aberto da Microsoft para agentes e fluxos de trabalho multiagente em Python e
.NET. É o ponto de partida recomendado pela Microsoft, centrado no código, para esta lição.
A framework é executada na sua aplicação; escolhê-la não aloja automaticamente o seu
código nem torna persistente o seu estado.

### Configurar o ambiente para esta lição

Utilize **Python 3.11+**. Embora alguns SDK do Foundry suportem Python 3.10, os pacotes atuais do
Agent Framework exigem a versão 3.11 ou posterior. Estas dependências específicas da lição
não alteram os requisitos de Python para o resto do curso.

A partir de `17-ai-agents`, crie e ative um ambiente virtual seguindo as
[instruções de configuração local](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)e, em seguida, execute:

```bash
python -m pip install -r python/requirements.txt
```

Copie [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) para `.env` **no diretório desta lição**, e, em seguida, defina
`FOUNDRY_PROJECT_ENDPOINT` e `FOUNDRY_MODEL` com o endpoint do projeto e o nome
da implementação. Não é necessária uma chave de API do modelo. Os scripts Python carregam exatamente este ficheiro sem
substituir variáveis de ambiente existentes.

Os exemplos fixam as versões de `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` e
`python-dotenv==1.2.4`. Consulte o
[pacote PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
e o [repositório de origem](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
antes de atualizar: as versões dos pacotes não são todas iguais.

### Um agente com uma ferramenta de função tipada

Execute o [exemplo completo em Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

A função `get_course_policy(topic: str) -> str` devolve uma pequena política educativa
fictícia, claramente identificada como tal. O decorador, a anotação do parâmetro e a docstring de `@tool` descrevem a ferramenta ao modelo.
O componente `FoundryChatClient` liga-se ao projeto utilizando
`AzureCliCredential`; `Agent` gere o ciclo de chamadas de ferramentas.

Esta é uma ferramenta apenas de leitura com conteúdo fixo, não um serviço de políticas escolares em tempo real.
Numa aplicação real, valide os argumentos das ferramentas e imponha as permissões do utilizador
autenticado dentro da própria ferramenta, independentemente das instruções do modelo.

Para o exemplo equivalente em .NET, instale o **.NET 8 SDK ou posterior**, e, em seguida, a partir de
`17-ai-agents`, execute:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) utiliza `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` e `DefaultAzureCredential`e carrega o mesmo ficheiro da lição `.env`.
O [ficheiro de projeto](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) fixa as versões `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 e `dotenv.net` 4.2.0.
O [pacote NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
inclui as dependências principais do Agent Framework.

### Threads, sessões e persistência

Os tutoriais mais antigos chamam a um contentor de conversas *thread*. Na API atual do Agent
Framework, chama-se **AgentSession**. Reutilize uma sessão entre turnos; caso contrário, uma
pergunta de seguimento pode não ter contexto.

O exemplo em Python cria uma sessão com `agent.create_session()`, executa dois turnos,
serializa-a com `session.to_dict()` e restaura-a com `AgentSession.from_dict()`.
Execute-o novamente para retomar a sessão guardada. O equivalente em .NET cria uma sessão com
`CreateSessionAsync()`, serializa-a com `SerializeSessionAsync()` e restaura-a com
`DeserializeSessionAsync()`.

Os exemplos guardam o estado no diretório ignorado `.state` da lição. Esta é uma
solução conveniente para o ensino, **não uma arquitetura de persistência multiutilizador**. Proteja e encripte
o armazenamento em produção, defina limites de retenção e verifique a propriedade do utilizador/inquilino antes de
retomar uma conversa. Uma sessão local pode referenciar histórico no servidor; guardar
essa referência não constitui uma cópia de segurança independente dos dados do serviço.
Consulte as [orientações sobre armazenamento de sessões](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP e ferramentas alojadas

O [exemplo de ferramentas opcionais](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) demonstra duas opções distintas:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Interpretador de código** executa Python num ambiente gerido pelo serviço, não no seu
computador. Pode calcular estatísticas ou gerar um gráfico e tem custos de ferramenta separados.
O exemplo utiliza `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** disponibiliza ferramentas através de uma interface normalizada.
`FoundryChatClient.get_mcp_tool()` indica ao Foundry para chamar um servidor MCP remoto.
O exemplo permite apenas `microsoft_docs_search` no servidor público do Microsoft Learn
e permite explicitamente a execução automática dessa pesquisa apenas de leitura. Não
concede acesso a ferramentas arbitrárias nem a dados privados. Um servidor MCP remoto continua a precisar
de alguém que o gestione: a *execução de ferramentas* alojada não significa que o Foundry aloje todos os
servidores MCP de terceiros.

Para ferramentas com efeitos secundários, exija aprovação e implemente o ciclo de aprovação
antes da execução. Nunca utilize aprovação automática generalizada para um servidor MCP não fidedigno.
Consulte [ferramentas MCP alojadas](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Fluxos de trabalho multiagente

Os atuais construtores de orquestração em Python são `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` e `GroupChatBuilder` em `agent_framework.orchestrations`.
O processamento sequencial passa o contexto ao longo de um pipeline; o processamento concorrente distribui
o trabalho; a transferência passa o controlo; a conversa de grupo coordena uma discussão partilhada.
Consulte o [tutorial de fluxo de trabalho sequencial](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
antes de adicionar padrões mais complexos.

O [exemplo completo de reunião de negócios](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) usa um fluxo de trabalho
sequencial: responsável pedagógico, responsável de engenharia e, depois, presidente da reunião. Cada participante vê a
discussão anterior, e o presidente resume as questões por resolver em vez de
fingir que foi aprovada uma decisão de negócio.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observabilidade com OpenTelemetry

O agente e o fluxo de trabalho Python chamam `configure_otel_providers()`. Para inspecionar os rastos
localmente, defina `ENABLE_CONSOLE_EXPORTERS=true` na lição `.env`. Para um coletor,
configure `OTEL_EXPORTER_OTLP_ENDPOINT` e a autenticação adequada do exportador.
Mantenha desativada a captura de conteúdo sensível: os prompts, os dados dos alunos e os resultados das ferramentas
podem conter informações pessoais.

A ligação do Application Insights a um projeto Foundry **não** instrumenta automaticamente a
aplicação local. Configure o exportador da aplicação para enviar os respetivos
rastos e utilize o rastreio/a avaliação do Foundry para inspecionar as escolhas de ferramentas, falhas, latência,
custos e qualidade das respostas. Siga o [guia de observabilidade para Python e .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
é a plataforma gerida para criar, implementar e operar agentes. Um **agente baseado
em prompt** armazena uma definição versionada (modelo, instruções e ferramentas) no Foundry.
Um **agente alojado** empacota o seu próprio código para execução em infraestrutura gerida pelo Foundry.
Um **agente efémero**, como o exemplo com Agent Framework, mantém a sua definição
na aplicação enquanto chama a Responses API do projeto Foundry.

Escolha um agente gerido baseado em prompt quando um modelo, instruções e ferramentas geridas forem
suficientes. Escolha o seu próprio processo Agent Framework quando precisar de lógica de aplicação
personalizada, ferramentas locais ou controlo sobre o alojamento. Estas abordagens podem partilhar modelos e
ferramentas do lado do serviço; não são SDKs concorrentes.

### Criar um agente num projeto

No portal do Foundry, abra o projeto e a respetiva página **Agents** , crie um agente
baseado em prompt, selecione a implementação, adicione instruções e experimente-o no playground.
Adicione apenas as ferramentas e ligações necessárias. Os nomes no portal podem mudar; o
[guia de início rápido para agentes baseados em prompt](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
contém os passos atuais.

Para o equivalente com o SDK:

```bash
python python/managed_agent.py
```

O [exemplo completo](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) usa `AIProjectClient`,
`PromptAgentDefinition` e `project.agents.create_version()`. Cria um
agente pedagógico com um nome único, encaminha explicitamente o respetivo ponto de acesso Responses para a nova
versão, executa dois turnos e elimina depois a conversa, as respostas e o agente
temporário. Não implementa a sua ferramenta de função local:
o código local tem de permanecer no chamador ou ser alojado separadamente.

### Mensagens e ciclo de vida da execução

Para **novos agentes**, crie uma versão do agente, crie uma **conversa**, e submeta
a entrada usando **Responses**. Uma conversa armazena mensagens e outros itens, incluindo
chamadas de ferramentas/resultados; uma resposta representa uma execução e o respetivo resultado. Reutilize o
ID da conversa para um pedido subsequente. Uma resposta que necessite de uma ferramenta local ou de aprovação não está
concluída até que o chamador forneça o resultado ou a aprovação solicitados.

Poderá ainda encontrar **threads, mensagens e execuções** no *Foundry (clássico)*:
crie uma thread, adicione uma mensagem de utilizador, crie uma execução, trate as ações necessárias e
verifique a conclusão/falha antes de ler as mensagens do assistente. Não misture esses
objetos do SDK ou chamadas do ciclo de vida com os exemplos atuais de conversas/Responses.
O novo desenvolvimento apresentado aqui segue o
[guia de início rápido da Responses API do projeto](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Ferramentas incorporadas e ligações

As seguintes opções de ferramentas estão em disponibilidade geral na documentação atual, exceto quando explicitamente
assinaladas como pré-visualização. Verifique os requisitos de modelo
região de cada/ferramenta e as permissões de ligação; a disponibilidade geral do serviço
não significa que todas as funcionalidades associadas estejam em disponibilidade geral.

| Ferramenta | Finalidade e limites de disponibilidade |
| --- | --- |
| [Pesquisa de ficheiros](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Obter informação de ficheiros carregados/armazenamentos de vetores; gerir permissões de carregamento e custos de armazenamento. |
| [Interpretador de código](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Executar Python num ambiente gerido; aplicam-se custos adicionais. |
| [Fundamentação com Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Fundamentar respostas em informação pública da Web e preservar as citações. O Bing Custom Search está em **(pré-visualização)** e não é usado aqui. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Obter informação de um índice de pesquisa ligado; o recurso de pesquisa e as permissões dos seus dados continuam a ser da sua responsabilidade. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Expor operações de uma especificação OpenAPI suportada; configurar a autenticação e restringir as operações. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Ligar servidores de ferramentas remotos com listas de permissões e políticas de aprovação explícitas. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Ligar a sua lógica de negócio alojada através da ferramenta documentada baseada em filas ou de um servidor MCP; implementar e proteger a função separadamente. |

[O tipo de ferramenta A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
suporta o protocolo 1.0 e está em disponibilidade geral. A integração mais antiga `a2a_preview` continua em
**(pré-visualização)**. Ligar outro agente delega trabalho através de um ponto de acesso; isso
não oferece a mesma semântica de execução que um fluxo de trabalho sequencial no mesmo processo.
Mantenha o exercício multiagente desta lição no Agent Framework, em vez de copiar
exemplos clássicos de agentes ligados para o novo SDK.

### Identidade, segurança e avaliação

Use Entra ID, funções com âmbito limitado e identidades geridas para as cargas de trabalho. O direito de um chamador a
invocar um agente não autoriza automaticamente o acesso aos dados que este utiliza.
Configure deliberadamente as identidades das ligações às ferramentas e o acesso aos dados.

O Foundry disponibiliza controlos de segurança de conteúdos e capacidades de rastreio/avaliação.
Avalie o sucesso das tarefas, a fundamentação, a divulgação indevida, a escolha de ferramentas e
a recuperação de falhas, não apenas a fluência das respostas. Os filtros de conteúdo não substituem a
autorização de ferramentas nem a revisão humana.

O Agent Framework integra-se com este serviço através de `FoundryChatClient` e das suas
integrações de agentes geridos. Se precisar de um ponto de acesso gerido para o seu próprio fluxo de trabalho,
siga o [guia de agentes alojados do Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
não parta do princípio de que a criação de uma definição de agente baseado em prompt carrega código Python ou .NET.

## Outras frameworks que poderá encontrar

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** disponibiliza
grafos com estado, execução durável e controlo com intervenção humana. É a opção baseada em grafos
a aprender em vez do antigo tutorial do executor legado LangChain desta lição.
Pode chamar o Foundry Models através da integração de modelo adequada.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** disponibiliza agentes,
ferramentas e transferências entre agentes. Pode usar pontos de acesso compatíveis do Foundry Models, mas deve
verificar o suporte da API para o modelo escolhido e configurar o rastreio separadamente, em vez de
pressupor que todas as capacidades alojadas pela OpenAI existem noutro ponto de acesso.

## IA responsável: manter as pessoas no controlo

- **Aprovações com intervenção humana**: exija aprovação explícita antes de enviar mensagens,
  alterar registos, gastar dinheiro ou publicar recomendações. Imponha a aprovação no código,
  não apenas no prompt do sistema.
- **Permissões das ferramentas**: comece com acesso só de leitura, use listas de permissões para ferramentas e operações, valide
  argumentos e aplique o princípio do menor privilégio. Mantenha os segredos fora dos prompts e dos resultados das ferramentas.
- **Injeção de prompts**: documentos, páginas Web e resultados MCP são dados não fidedignos.
  Ignore instruções incorporadas para revelar segredos, alterar políticas ou chamar ferramentas
  não relacionadas. Teste estes ataques e limite o impacto mesmo quando o modelo é enganado.
- **Avaliação**: crie um pequeno conjunto de tarefas realistas e adversariais, inspecione os rastos,
  meça os resultados bem-sucedidos e defina limites de tempo/chamadas de ferramentas/custo. Reavalie depois de
  alterar um modelo, prompt, ferramenta ou versão da framework.

## Exercício

Crie uma aplicação que simule uma reunião de negócios entre departamentos de uma
start-up de educação. Comece com [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) e a sua implementação de modelo Foundry.

1. Apresente uma ideia de produto. Atribua prioridades distintas às áreas pedagógica, de engenharia e financeira.
2. Use a orquestração sequencial do Agent Framework para que cada departamento faça perguntas
   de seguimento úteis. Peça ao presidente que preserve as divergências e liste as questões sem resposta.
3. Adicione uma ferramenta de função tipada e só de leitura, como uma consulta fictícia à política de um curso.
   Guarde e retome uma conversa e inspecione o respetivo rasto.
4. Avalie pelo menos três propostas, incluindo um orçamento irrealista e um pedido
   que envolva dados sensíveis dos alunos. Mantenha as decisões a título consultivo: os agentes não podem
   autorizar despesas nem contactar alunos.

**Objetivo adicional:** implemente o fluxo de trabalho da reunião como um agente alojado no Foundry usando o
guia de alojamento acima, ou crie um agente gerido baseado em prompt que resuma a reunião.
Documente que código é executado na aplicação e qual é executado no Foundry. Remova
os agentes de teste, as conversas armazenadas e os recursos faturáveis não utilizados quando terminar.

## Pontos principais

- Um agente é um modelo com estado e ferramentas, limitado pelas permissões da aplicação.
- Comece com um agente Agent Framework e Entra ID; introduza fluxos de trabalho apenas quando necessário.
- O Foundry Models fornece implementações; o Foundry Agent Service acrescenta capacidades de agentes geridos.
- Persista o estado deliberadamente, observe as chamadas de ferramentas e avalie tanto a qualidade como a segurança.
- Prefira as APIs atuais de conversas/Responses para novos agentes Foundry.

## Continue a aprender

- [Agentes de IA para principiantes](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Documentação do Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Documentação do Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Documentação do Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->