[![Vídeo da aula sobre agentes de IA (gravado antes desta atualização de dezembro de 2026)](../../../translated_images/pt-BR/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Criando agentes de IA

## Introdução

Agentes de IA combinam um modelo de linguagem com ferramentas e estado de conversa. Em vez de apenas
sugerir o que fazer, um agente pode escolher uma ferramenta disponível, examinar seu resultado e
decidir o que fazer em seguida. Você, desenvolvedor, decide quais ações ele pode executar.

Esta aula aborda três componentes complementares da plataforma Microsoft:

- **Microsoft Agent Framework**: crie e orquestre agentes em Python ou .NET.
- **Foundry Agent Service**: use um serviço gerenciado para definições de agentes, conversas e ferramentas.
- **Microsoft Foundry Models**: descubra e implante os modelos que seus agentes utilizam.

O vídeo original apresenta frameworks anteriores. Siga os exemplos abaixo para conhecer a
implementação atual. As informações sobre produtos e pacotes foram verificadas em **4 de dezembro de 2026**.

## Objetivos de aprendizagem

Após esta aula, você será capaz de:

- Explicar a definição de agente como **LLM + estado + ferramentas** e seus componentes.
- Criar um agente do Agent Framework com uma ferramenta de função tipada e autenticação do Microsoft Entra ID.
- Preservar o estado da conversa e coordenar vários agentes.
- Escolher entre executar seu próprio aplicativo de agente e usar o Foundry Agent Service.
- Avaliar o comportamento do agente e proteger ferramentas com permissões e aprovação humana.

## O que são agentes de IA?

**Agentes de IA permitem que grandes modelos de linguagem (LLMs) executem tarefas ao dar a eles acesso
a estado e ferramentas.**

![Um agente combina um modelo de linguagem, estado de conversa e ferramentas para atender a uma solicitação do usuário.](../../../translated_images/pt-BR/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Grande modelo de linguagem** - O modelo interpreta uma solicitação e propõe a próxima ação.
Exemplos no catálogo do Foundry incluem `gpt-5-mini` (versão `2025-08-07`),
`gpt-5.4-mini` (versão `2026-03-17`) e `Llama-3.3-70B-Instruct`. Eles estão
em disponibilidade geral (GA) na
[tabela de ciclo de vida dos modelos consultada](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA não significa disponibilidade em todas as regiões nem compatibilidade com todas as ferramentas. Esta aula
usa o padrão do curso, `gpt-5-mini`, implantado com um nome de sua escolha.

**Estado** - O histórico de conversas, os resultados das ferramentas e os dados do aplicativo fornecem contexto
para o próximo turno. Estado não é o mesmo que treinamento do modelo e não
sobrevive automaticamente à reinicialização de um processo.

**Ferramentas** - Funções, serviços de pesquisa, APIs ou outros agentes executam tarefas específicas.
O modelo solicita uma chamada de ferramenta; seu aplicativo ou o serviço a executa.
Dar uma ferramenta a um modelo não lhe concede permissão para contornar os controles de acesso do seu aplicativo.

## Quando usar agentes

Agentes são úteis quando a próxima etapa depende de informações descobertas durante uma tarefa.
Um assistente educacional pode buscar orientações do curso, verificar pré-requisitos das aulas e
fazer uma pergunta para esclarecer uma dúvida do aluno. Um agente de suporte pode diagnosticar um problema e redigir
um chamado para aprovação por uma pessoa.

Use código comum para um cálculo fixo ou uma sequência previsível. Use recuperação e uma
única chamada ao modelo quando precisar apenas de uma resposta fundamentada em documentos. Vários agentes
aumentam a latência, o custo e as possibilidades de falha: comece com um e adicione outros apenas por um motivo claro.

| Sua necessidade | Um ponto de partida adequado | O que você administra |
| --- | --- | --- |
| Lógica personalizada em Python/.NET, fluxos de trabalho explícitos e ferramentas locais | Microsoft Agent Framework | Seu aplicativo, hospedagem, armazenamento de estado e telemetria |
| Definições de agentes gerenciadas, ferramentas e conversas no serviço | Foundry Agent Service | Configuração dos agentes, acesso, avaliações e recursos conectados; o Foundry opera o serviço de agentes |
| Um aplicativo existente baseado em grafos ou outro ecossistema | Outros frameworks, como LangGraph | Seu aplicativo e as integrações do framework; o Foundry ainda pode fornecer modelos |

Essas opções não são mutuamente exclusivas. O Agent Framework pode chamar o Foundry Agent Service,
e o código do Agent Framework pode ser empacotado como um agente hospedado no Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
oferece um catálogo de modelos da Microsoft, OpenAI e outros provedores. Consulte o
cartão de um modelo para verificar licença, ciclo de vida, APIs compatíveis, chamadas de ferramentas, regiões e preços.
Não presuma que alterar o nome de um modelo preservará o comportamento do agente.

### Implantar um modelo e autenticar-se

1. Siga as [instruções de configuração do provedor do curso](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   e o [início rápido do recurso do Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   para criar um recurso e um projeto do Foundry na sua assinatura do Azure.
2. No [catálogo do Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   escolha `gpt-5-mini` e implante-o usando uma implantação **Global Standard** disponível.
   Anote o **nome da implantação**, não apenas o ID do modelo no catálogo.
3. Copie o **ponto de extremidade do projeto** da página de boas-vindas/visão geral do projeto. Ele tem esta aparência:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Peça ao administrador a função **Foundry User** no escopo apropriado do Foundry (anteriormente **Azure AI User**) para invocar modelos e agentes.
   Criar recursos ou implantações exige permissões adicionais; consulte os
   requisitos de permissões nos [pré-requisitos do início rápido](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Instale a [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   execute `az login`e selecione a assinatura desejada com `az account set --subscription <subscription-id>`.
   Os exemplos usam `AzureCliCredential` localmente. No Azure, prefira uma identidade gerenciada
   configurada intencionalmente, em vez de uma sessão da CLI de desenvolvedor.

> [!IMPORTANT]
> O Foundry é uma maneira simples de explorar modelos, **não uma promessa de inferência gratuita**.
> Verifique a elegibilidade para avaliação, o faturamento da assinatura, os custos de modelos e ferramentas e as cotas antes de
> executar os exemplos. Defina um orçamento e remova os recursos de que não precisa mais.

### Entender as opções de implantação

**API sem servidor** significa que a Microsoft opera a infraestrutura de inferência. Nessa
opção, as implantações **Standard** cobram por token, enquanto as implantações **Provisioned** reservam
capacidade de taxa de transferência. As opções globais, de zona de dados e baseadas em geografia afetam
onde a inferência é processada. A capacidade provisionada geralmente é desnecessária para este exercício.
A computação gerenciada é uma opção separada para modelos que precisam de computação dedicada.
Consulte a [comparação de tipos de implantação](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, versão `2025-11-18`, está em GA e seleciona entre os modelos subjacentes compatíveis.
Ele não substitui a verificação da compatibilidade com ferramentas nem a avaliação dos resultados.
Use uma implantação específica nesta aula para facilitar a interpretação das comparações.

> [!NOTE]
> **Usava o GitHub Models? Veja como mudar.** O serviço foi descontinuado em
> **30 de julho de 2026**, incluindo sua API de inferência. Crie um projeto do Foundry, implante um
> modelo, substitua o ponto de extremidade e troque o token antigo de acesso ao modelo pela
> autenticação do Entra ID. Remova o segredo antigo de acesso ao modelo do seu ambiente.
> Consulte o [guia oficial de migração](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

O exemplo a seguir é uma comparação para migração, **não um exemplo herdado executável**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

O [exemplo de acesso ao modelo](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) completo carrega `.env`, autentica,
chama o modelo implantado e fecha seus clientes. Pontos de extremidade de projeto e de recurso
são diferentes: não acrescente um caminho de projeto a um ponto de extremidade de recurso por suposição.

**Alternativa com chave de API:** amostras existentes do curso que usam o ponto de extremidade `/openai/v1/`
de um recurso podem passar uma chave de `AZURE_INFERENCE_CREDENTIAL` para o cliente OpenAI.
Essa não é a opção padrão aqui. Não passe uma chave como credencial do Entra nem presuma que uma
chave de recurso concede acesso às APIs de gerenciamento de agentes do projeto.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
é o framework de código aberto da Microsoft para agentes e fluxos de trabalho com vários agentes em Python e
.NET. É o ponto de partida recomendado pela Microsoft para uma abordagem centrada em código nesta aula.
O framework é executado no seu aplicativo; escolhê-lo não hospeda automaticamente seu
código nem preserva seu estado.

### Preparar esta aula

Use **Python 3.11+**. Embora alguns SDKs do Foundry sejam compatíveis com Python 3.10, os pacotes atuais do
Agent Framework exigem a versão 3.11 ou posterior. Essas dependências específicas da aula
não alteram os requisitos de Python para o restante do curso.

Em `17-ai-agents`, crie e ative um ambiente virtual seguindo as
[instruções de configuração local](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)e execute:

```bash
python -m pip install -r python/requirements.txt
```

Copie [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) para `.env` **no diretório desta aula**, e defina
`FOUNDRY_PROJECT_ENDPOINT` e `FOUNDRY_MODEL` como o ponto de extremidade do projeto e o nome
da implantação. Não é necessária uma chave de API do modelo. Os scripts Python carregam exatamente esse arquivo sem
sobrescrever as variáveis de ambiente existentes.

Os exemplos fixam as versões de `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` e
`python-dotenv==1.2.4`. Consulte o
[pacote no PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
e o [repositório original](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
antes de atualizar: as versões dos pacotes não são todas idênticas.

### Um único agente com uma ferramenta de função tipada

Execute o [exemplo completo em Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

A função `get_course_policy(topic: str) -> str` retorna uma breve política educacional fictícia,
claramente identificada como tal. O decorador `@tool` , a anotação de parâmetro e a docstring
descrevem a ferramenta para o modelo. `FoundryChatClient` conecta-se ao seu projeto usando
`AzureCliCredential`; `Agent` gerencia o ciclo de chamadas de ferramentas.

Esta é uma ferramenta somente de leitura com conteúdo fixo, não um serviço real de políticas escolares.
Em um aplicativo real, valide os argumentos da ferramenta e aplique as permissões do usuário
autenticado dentro da ferramenta, independentemente das instruções do modelo.

Para o exemplo equivalente em .NET, instale o **.NET 8 SDK ou posterior**, e, em
`17-ai-agents`, execute:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) usa `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` e `DefaultAzureCredential`e carrega o mesmo arquivo da aula `.env`.
O [arquivo de projeto](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) fixa as versões de `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 e `dotenv.net` 4.2.0.
O [pacote NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
inclui as dependências principais do Agent Framework.

### Threads, sessões e persistência

Tutoriais mais antigos chamam um contêiner de conversa de *thread*. Na API atual do Agent
Framework, ele é uma **AgentSession**. Reutilize uma sessão entre turnos; caso contrário, uma
mensagem subsequente pode não ter contexto.

O exemplo em Python cria uma sessão com `agent.create_session()`, executa dois turnos,
serializa a sessão com `session.to_dict()` e a restaura com `AgentSession.from_dict()`.
Execute-o novamente para retomar a sessão salva. O equivalente em .NET cria uma sessão com
`CreateSessionAsync()`, serializa-a com `SerializeSessionAsync()` e a restaura com
`DeserializeSessionAsync()`.

Os exemplos salvam o estado no diretório ignorado `.state` da aula. Isso é uma
conveniência didática, **não uma arquitetura de persistência para vários usuários**. Proteja e criptografe
o armazenamento de produção, defina limites de retenção e verifique a propriedade do usuário/locatário antes de
retomar uma conversa. Uma sessão local pode fazer referência ao histórico no servidor; salvar
essa referência não é um backup independente dos dados do serviço.
Consulte as [orientações de armazenamento de sessões](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP e ferramentas hospedadas

O [exemplo de ferramentas opcionais](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) demonstra duas opções distintas:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Interpretador de código** executa Python em um ambiente gerenciado pelo serviço, não no seu
computador. Ele pode calcular estatísticas ou gerar um gráfico e tem cobranças separadas de ferramenta.
O exemplo usa `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** expõe ferramentas por meio de uma interface padrão.
`FoundryChatClient.get_mcp_tool()` instrui o Foundry a chamar um servidor MCP remoto.
O exemplo permite apenas `microsoft_docs_search` no servidor público do Microsoft Learn
e permite explicitamente a execução automática dessa pesquisa somente de leitura. Ele não
concede acesso a ferramentas arbitrárias nem a dados privados. Um servidor MCP remoto ainda precisa
de alguém para operá-lo: a *execução de ferramentas* hospedada não significa que o Foundry hospede todos os
servidores MCP de terceiros.

Para ferramentas com efeitos colaterais, exija aprovação e implemente o ciclo completo de aprovação
antes da execução. Nunca use aprovação automática irrestrita para um servidor MCP não confiável.
Consulte [ferramentas MCP hospedadas](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Fluxos de trabalho com vários agentes

Os construtores atuais de orquestração em Python são `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` e `GroupChatBuilder` em `agent_framework.orchestrations`.
O processamento sequencial passa o contexto por um pipeline; o processamento concorrente distribui
o trabalho; a transferência passa o controle; o chat em grupo coordena uma discussão compartilhada.
Consulte o [tutorial de fluxo de trabalho sequencial](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
antes de adicionar padrões mais complexos.

O [exemplo completo de reunião de negócios](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) usa um fluxo de
trabalho sequencial: líder de ensino, líder de engenharia e, em seguida, presidente. Cada participante vê a
discussão anterior, e o presidente resume as questões não resolvidas em vez de
fingir que uma decisão de negócios foi aprovada.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observabilidade com OpenTelemetry

O agente Python e o fluxo de trabalho chamam `configure_otel_providers()`. Para inspecionar rastreamentos
localmente, defina `ENABLE_CONSOLE_EXPORTERS=true` na lição `.env`. Para um coletor,
configure `OTEL_EXPORTER_OTLP_ENDPOINT` e a autenticação apropriada do exportador.
Deixe a captura de conteúdo confidencial desabilitada: prompts, dados de alunos e resultados de ferramentas
podem conter informações pessoais.

Conectar o Application Insights a um projeto do Foundry **não** instrumenta automaticamente seu
aplicativo local. Configure o exportador do seu aplicativo para enviar seus
rastreamentos e use o rastreamento/avaliação do Foundry para inspecionar escolhas de ferramentas, falhas, latência,
custo e qualidade das respostas. Siga o [guia de observabilidade para Python e .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
é a plataforma gerenciada para criar, implantar e operar agentes. Um **agente
de prompt** armazena uma definição com controle de versão (modelo, instruções e ferramentas) no Foundry.
Um **agente hospedado** empacota seu próprio código para ser executado na infraestrutura gerenciada pelo Foundry.
Um **agente efêmero**, como nosso exemplo com Agent Framework, mantém sua definição
no aplicativo enquanto chama a API Responses do projeto Foundry.

Escolha um agente de prompt gerenciado quando um modelo, instruções e ferramentas gerenciadas forem
suficientes. Escolha seu próprio processo com Agent Framework quando precisar de lógica
de aplicativo personalizada, ferramentas locais ou controle sobre a hospedagem. Esses caminhos podem compartilhar modelos e
ferramentas do lado do serviço; eles não são SDKs concorrentes.

### Criar um agente em um projeto

No portal do Foundry, abra seu projeto e a página **Agents**, crie um agente de prompt,
selecione sua implantação, adicione instruções e teste-o no playground.
Adicione somente as ferramentas e conexões de que ele precisa. Os rótulos do portal podem mudar; o
[início rápido do agente de prompt](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
contém as etapas atuais.

O equivalente no SDK:

```bash
python python/managed_agent.py
```

O [exemplo completo](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) usa `AIProjectClient`,
`PromptAgentDefinition` e `project.agents.create_version()`. Ele cria um
agente de ensino com nome exclusivo, direciona explicitamente seu endpoint Responses para a nova
versão, executa duas interações e exclui sua conversa, respostas e agente temporário
em seguida. Ele não implanta sua ferramenta de função local:
o código local deve permanecer em um chamador ou ser hospedado separadamente.

### Mensagens e o ciclo de vida de execução

Para **novos agentes**, crie uma versão do agente, crie uma **conversa** e envie
a entrada usando **Responses**. Uma conversa armazena mensagens e outros itens, incluindo
chamadas/resultados de ferramentas; uma resposta representa uma execução e sua saída. Reutilize o
ID da conversa para uma interação de acompanhamento. Uma resposta que precisa de uma ferramenta local ou aprovação não está
concluída até que o chamador forneça o resultado ou a aprovação solicitados.

Você ainda pode encontrar **threads, mensagens e execuções** no *Foundry (classic)*:
crie uma thread, adicione uma mensagem de usuário, crie uma execução, trate as ações necessárias e
inspecione a conclusão/falha antes de ler as mensagens do assistente. Não misture esses
objetos do SDK ou chamadas de ciclo de vida com os exemplos atuais de conversas/Responses.
O novo desenvolvimento aqui segue o
[início rápido da API Responses do projeto](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Ferramentas e conexões integradas

Os itens a seguir são caminhos de ferramentas GA na documentação atual, exceto quando explicitamente
marcados como versão prévia. Verifique os requisitos de modelo/região e as permissões de conexão de cada
ferramenta; o fato de o serviço ser GA não torna GA todos os recursos associados.


| Ferramenta | Finalidade e limite de disponibilidade |
| --- | --- |
| [Pesquisa de arquivos](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Recuperar conteúdo de arquivos carregados/armazenamentos vetoriais; gerenciar permissões de carregamento e custos de armazenamento. |
| [Interpretador de código](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Executar Python em um ambiente gerenciado; há cobranças adicionais. |
| [Fundamentação com Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Fundamentar respostas em informações públicas da Web e preservar citações. Bing Custom Search é **(versão prévia)** e não é usado aqui. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Recuperar conteúdo de um índice de pesquisa conectado; o recurso de pesquisa e suas permissões de dados continuam sendo sua responsabilidade. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Expor operações de uma especificação OpenAPI compatível; configurar a autenticação e restringir operações. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Conectar servidores de ferramentas remotos com listas de permissões explícitas e políticas de aprovação. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Conectar sua lógica de negócios hospedada por meio da ferramenta baseada em fila documentada ou de um servidor MCP; implantar e proteger a função separadamente. |

[Tipo de ferramenta A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
é compatível com o protocolo 1.0 e está GA. A integração mais antiga de `a2a_preview` continua
**(versão prévia)**. Conectar outro agente delega trabalho por meio de um endpoint; isso não
oferece a mesma semântica de execução de um fluxo de trabalho sequencial em processo.
Mantenha o exercício multiagente desta lição no Agent Framework, em vez de copiar
exemplos clássicos de agentes conectados para o novo SDK.

### Identidade, segurança e avaliação

Use o Entra ID, funções com escopo definido e identidades gerenciadas para cargas de trabalho. O direito de um chamador
de invocar um agente não autoriza automaticamente o acesso aos dados downstream dele.
Configure cuidadosamente as identidades das conexões de ferramentas e o acesso aos dados.

O Foundry oferece controles de segurança de conteúdo e recursos de rastreamento/avaliação.
Avalie o sucesso da tarefa, a fundamentação, a divulgação inadequada, a escolha de ferramentas e
a recuperação de falhas, não apenas respostas fluentes. Os filtros de conteúdo não substituem a autorização de ferramentas
nem a revisão humana.

O Agent Framework se integra a esse serviço por meio de `FoundryChatClient` e suas
integrações com agentes gerenciados. Se precisar de um endpoint gerenciado para seu próprio fluxo de trabalho,
siga o [guia de agentes hospedados do Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
não presuma que criar uma definição de agente de prompt carrega código Python ou .NET.

## Outros frameworks que você pode encontrar

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** oferece
grafos com estado, execução durável e controle com participação humana. É a
opção baseada em grafos para aprender, em vez do antigo tutorial sobre executor legado do LangChain desta lição.
Ele pode chamar Foundry Models por meio da integração apropriada com o modelo.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** oferece agentes,
ferramentas e transferências. Ele pode usar endpoints compatíveis do Foundry Models, mas você precisa
verificar o suporte à API do modelo selecionado e configurar o rastreamento separadamente, em vez de
presumir que todos os recursos hospedados pela OpenAI existem em outro endpoint.

## IA responsável: mantenha as pessoas no controle

- **Aprovações com participação humana**: exija aprovação explícita antes de enviar mensagens,
  alterar registros, gastar dinheiro ou publicar recomendações. Implemente a aprovação no código,
  não apenas no prompt do sistema.
- **Permissões de ferramentas**: comece com acesso somente leitura, use listas de permissões para ferramentas e operações, valide
  argumentos e aplique o princípio do menor privilégio. Mantenha os segredos fora dos prompts e das saídas das ferramentas.
- **Injeção de prompt**: documentos, páginas da Web e resultados do MCP são dados não confiáveis.
  Ignore instruções incorporadas para revelar segredos, alterar políticas ou chamar ferramentas
sem relação com a tarefa. Teste esses ataques e limite o impacto mesmo quando o modelo for enganado.
- **Avaliação**: crie um pequeno conjunto de tarefas realistas e adversariais, inspecione rastreamentos,
  avalie os resultados bem-sucedidos e defina limites de tempo, chamadas de ferramentas e custo. Reavalie após
  alterar um modelo, prompt, ferramenta ou versão do framework.

## Tarefa

Crie um aplicativo que simule uma reunião de negócios entre departamentos de uma
startup de educação. Comece com [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) e sua implantação de modelo do Foundry.

1. Apresente uma ideia de produto. Dê prioridades distintas às áreas de ensino, engenharia e finanças.
2. Use a orquestração sequencial do Agent Framework para que cada departamento faça perguntas úteis
   de acompanhamento. Faça com que o presidente preserve as divergências e liste as perguntas sem resposta.
3. Adicione uma ferramenta de função tipada e somente leitura, como uma consulta fictícia de políticas de cursos.
   Salve e retome uma conversa e inspecione seu rastreamento.
4. Avalie pelo menos três propostas, incluindo um orçamento irrealista e uma solicitação
   envolvendo dados confidenciais de alunos. Mantenha as decisões consultivas: os agentes não podem
   autorizar gastos nem entrar em contato com alunos.

**Objetivo extra:** implante o fluxo de trabalho da reunião como um agente hospedado do Foundry usando o
guia de hospedagem acima, ou crie um agente de prompt gerenciado que resuma a reunião.
Documente qual código é executado no seu aplicativo e qual é executado no Foundry. Remova
agentes de teste, conversas armazenadas e recursos faturáveis não utilizados ao terminar.

## Principais conclusões

- Um agente é um modelo com estado e ferramentas, limitado pelas permissões do seu aplicativo.
- Comece com um agente do Agent Framework e o Entra ID; introduza fluxos de trabalho somente quando necessário.
- Foundry Models fornece implantações; Foundry Agent Service adiciona recursos de agentes gerenciados.
- Persista o estado deliberadamente, observe as chamadas de ferramentas e avalie a qualidade e a segurança.
- Prefira as APIs atuais de conversas/Responses para novos agentes do Foundry.

## Continue aprendendo

- [IA para iniciantes: agentes](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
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
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->