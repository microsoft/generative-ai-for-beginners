[![Vídeo da aula sobre agentes de IA (gravado antes desta atualização de dezembro de 2026)](../../../translated_images/pt-BR/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Criando agentes de IA

## Introdução

Agentes de IA combinam um modelo de linguagem com ferramentas e estado da conversa. Em vez de apenas
sugerir o que fazer, um agente pode escolher uma ferramenta disponível, inspecionar o resultado e
decidir o que fazer em seguida. Você, desenvolvedor, decide quais ações ele pode realizar.

Esta aula aborda três componentes complementares na plataforma da Microsoft:

- **Microsoft Agent Framework**: escreva e orquestre agentes em Python ou .NET.
- **Foundry Agent Service**: use um serviço gerenciado para definições de agentes, conversas e ferramentas.
- **Microsoft Foundry Models**: descubra e implante os modelos que seus agentes chamam.

O vídeo original apresenta frameworks anteriores. Siga os exemplos abaixo para ver a
implementação atual. As informações sobre produtos e pacotes foram verificadas em **4 de dezembro de 2026**.

## Objetivos de aprendizagem

Ao concluir esta aula, você saberá:

- Explicar a **LLM + estado + ferramentas** definição de um agente.
- Criar um agente do Agent Framework com uma ferramenta de função tipada e autenticação do Microsoft Entra ID.
- Preservar o estado da conversa e coordenar vários agentes.
- Escolher entre executar seu próprio aplicativo de agente e usar o Foundry Agent Service.
- Avaliar o comportamento do agente e proteger ferramentas com permissões e aprovação humana.

## O que são agentes de IA?

**Os agentes de IA permitem que grandes modelos de linguagem (LLMs) realizem tarefas ao dar a eles acesso
ao estado e às ferramentas.**

![Um agente combina um modelo de linguagem, o estado da conversa e ferramentas para agir diante de uma solicitação do usuário.](../../../translated_images/pt-BR/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Modelo de linguagem grande** - O modelo interpreta uma solicitação e propõe a próxima ação.
Os exemplos no catálogo do Foundry incluem `gpt-5-mini` (versão `2025-08-07`),
`gpt-5.4-mini` (versão `2026-03-17`) e `Llama-3.3-70B-Instruct`. Esses modelos estão
disponíveis para uso geral (GA) na verificação da
[tabela do ciclo de vida dos modelos](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA não significa que esteja disponível em todas as regiões ou seja compatível com todas as ferramentas. Esta aula
usa o padrão do curso, `gpt-5-mini`, implantado com um nome escolhido por você.

**Estado** - O histórico da conversa, os resultados das ferramentas e os dados do aplicativo fornecem contexto
para a próxima interação. Estado não é o mesmo que treinamento do modelo e não
sobrevive automaticamente à reinicialização de um processo.

**Ferramentas** - Funções, serviços de pesquisa, APIs ou outros agentes realizam tarefas específicas.
O modelo solicita uma chamada de ferramenta; seu aplicativo ou o serviço a executa.
Disponibilizar uma ferramenta para um modelo não lhe dá permissão para ignorar os controles de acesso do seu aplicativo.

## Quando usar agentes

Agentes são úteis quando a próxima etapa depende de informações descobertas durante uma tarefa.
Um assistente educacional pode buscar orientações do curso, verificar os pré-requisitos da aula e
fazer uma pergunta de esclarecimento ao aluno. Um agente de suporte pode diagnosticar um problema e redigir
um tíquete para aprovação de uma pessoa.

Use código comum para um cálculo fixo ou uma sequência previsível. Use recuperação e uma
única chamada de modelo quando precisar apenas de uma resposta fundamentada em documentos. Vários agentes
aumentam a latência, o custo e os modos de falha: comece com um e só adicione outros por um motivo claro.

| Sua necessidade | Um bom ponto de partida | O que você opera |
| --- | --- | --- |
| Lógica personalizada em Python/e .NET, fluxos de trabalho explícitos e ferramentas locais | Microsoft Agent Framework | Seu aplicativo, hospedagem, armazenamento de estado e telemetria |
| Definições de agentes gerenciadas, ferramentas no serviço e conversas | Foundry Agent Service | Configuração do agente, acesso, avaliações e recursos conectados; o Foundry opera o serviço de agentes |
| Um aplicativo existente baseado em grafos ou outro ecossistema | Outros frameworks, como LangGraph | Seu aplicativo e as integrações do framework; o Foundry ainda pode fornecer modelos |

Essas opções não são mutuamente exclusivas. O Agent Framework pode chamar o Foundry Agent Service,
e o código do Agent Framework pode ser empacotado como um agente hospedado no Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
fornece um catálogo de modelos da Microsoft, da OpenAI e de outros provedores. Consulte o
cartão do modelo para ver a licença, o ciclo de vida, as APIs compatíveis, chamadas de ferramentas, regiões e preços.
Não presuma que trocar o nome de um modelo preserve o comportamento do agente.

### Implantar um modelo e autenticar

1. Siga a [configuração do provedor do curso](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   e o [início rápido do recurso do Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   para criar um recurso e um projeto do Foundry na sua assinatura do Azure.
2. No [catálogo do Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   escolha `gpt-5-mini` e implante-o usando uma implantação **Global Standard** disponível.
   Anote o **nome da implantação**, e não apenas o ID do modelo no catálogo.
3. Copie o **ponto de extremidade do projeto** da página de boas-vindas do projeto, na/visão geral. Ele se parece com
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Peça ao administrador a função **Foundry User** (Usuário do Foundry) (anteriormente **Azure AI User**) no escopo adequado do Foundry
   para invocar modelos e agentes. A criação de recursos ou implantações exige permissões adicionais;
   consulte os [pré-requisitos do início rápido](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Instale a [CLI do Azure](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   execute `az login`, e selecione a assinatura desejada com `az account set --subscription <subscription-id>`.
   Os exemplos usam `AzureCliCredential` localmente. No Azure, prefira uma identidade gerenciada
   configurada intencionalmente, em vez da sessão da CLI de um desenvolvedor.

> [!IMPORTANT]
> O Foundry é uma forma simples de explorar modelos, **não uma promessa de inferência gratuita**.
> Verifique a elegibilidade para avaliações, a cobrança da assinatura, as cobranças por modelos e ferramentas e as cotas antes de
> executar os exemplos. Defina um orçamento e remova os recursos que não precisar mais.

### Entender as opções de implantação

**API sem servidor** significa que a Microsoft opera a infraestrutura de inferência. Dentro dessa
opção, as implantações **Standard** cobram por token, enquanto as implantações **Provisioned** (provisionadas)
reservam capacidade de processamento. As opções Global, Data Zone e baseadas em geografia afetam
onde a inferência é processada. Em geral, não é necessário ter capacidade provisionada para este exercício.
A computação gerenciada é uma opção separada para modelos que precisam de computação dedicada.
Consulte a [comparação dos tipos de implantação](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**O Model router, na**, versão `2025-11-18`, está disponível para uso geral e seleciona entre os modelos subjacentes compatíveis.
Ele não substitui a verificação da compatibilidade com ferramentas nem a avaliação dos resultados.
Use uma implantação específica nesta aula para facilitar a interpretação das comparações.

> [!NOTE]
> **Usava o GitHub Models? Veja como migrar.** O serviço foi desativado em
> **30 de julho de 2026**, incluindo sua API de inferência. Crie um projeto do Foundry, implante um
> modelo, substitua o ponto de extremidade e troque o token antigo de acesso ao modelo pela autenticação do Entra ID.
> Remova o segredo antigo de acesso ao modelo do seu ambiente.
> Consulte o [guia oficial de migração](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

A seguir, uma comparação de migração, **não um exemplo legado executável**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

O exemplo completo de [acesso ao modelo](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) carrega `.env`, autentica,
chama o modelo implantado e fecha os clientes. Os pontos de extremidade de projeto e de recurso
são diferentes: não acrescente um caminho de projeto a um ponto de extremidade de recurso por suposição.

**Alternativa com chave de API:** Exemplos existentes do curso que usam o ponto de extremidade de um recurso `/openai/v1/`
podem passar uma chave de `AZURE_INFERENCE_CREDENTIAL` ao cliente OpenAI.
Essa não é a opção padrão aqui. Não passe uma chave como credencial do Entra nem suponha que uma
chave de recurso conceda acesso às APIs de gerenciamento de agentes do projeto.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
é o framework de código aberto da Microsoft para agentes e fluxos de trabalho multiagente em Python e
.NET. É o ponto de partida recomendado pela Microsoft, com abordagem de código, para esta aula.
O framework é executado no seu aplicativo; escolhê-lo não hospeda automaticamente seu
código nem persiste seu estado.

### Configurar esta aula

Use **Python 3.14.11** para um ambiente novo; **Python 3.12** é a versão mínima do curso.
Mantenha os pacotes fixados do Agent Framework desta aula em um ambiente
virtual separado, em vez de misturá-los às dependências da raiz do curso.

Em `17-ai-agents`, crie e ative um ambiente virtual seguindo as
[instruções de configuração local](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), depois execute:

```bash
python -m pip install -r python/requirements.txt
```

Copie [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) para `.env` **neste diretório da aula**, e defina
`FOUNDRY_PROJECT_ENDPOINT` e `FOUNDRY_MODEL` com o ponto de extremidade e o nome da implantação do seu projeto
. Não é necessária uma chave de API do modelo. Os scripts Python carregam este arquivo exato sem
substituir as variáveis de ambiente existentes.

Os exemplos fixam as versões `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` e
`python-dotenv==1.2.4`. Consulte o
[pacote no PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
e o [repositório upstream](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
antes de atualizar: as versões dos pacotes não são todas iguais.

### Um único agente com uma ferramenta de função tipada

Execute o exemplo completo em [Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

A `get_course_policy(topic: str) -> str` função retorna uma política educacional fictícia, pequena e claramente identificada como tal. O
decorador, a anotação do parâmetro e a docstring `@tool` descrevem a ferramenta para o modelo.
se conecta ao seu projeto usando `FoundryChatClient` gerencia o ciclo de chamadas de ferramentas.
`AzureCliCredential`; `Agent` Esta é uma ferramenta somente leitura com conteúdo fixo, não um serviço ativo de políticas escolares.

Em um aplicativo real, valide os argumentos da ferramenta e imponha as
permissões do usuário autenticado dentro dela, independentemente das instruções do modelo.
Para o exemplo equivalente em .NET, instale o

SDK do .NET 8 ou posterior **.e, em seguida, em**, , execute:
`17-ai-agents`Program.cs

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[usa](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) e `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` , e carrega a mesma aula `DefaultAzureCredential`O `.env`.
arquivo de projeto [fixa as versões](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) 1.21.0 e `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` O `dotenv.net` 4.2.0.
pacote NuGet [inclui as dependências básicas do Agent Framework.](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
Threads, sessões e persistência

### Tutoriais mais antigos chamam de

thread *(conversa) o contêiner de uma conversa. Na API atual do Agent*. Framework, ele é um
AgentSession **Reutilize uma sessão entre interações; caso contrário, uma**. pergunta de acompanhamento pode não ter contexto.
O exemplo em Python cria uma sessão com

, executa duas interações, `agent.create_session()`serializa-a com
e restaura-a com `session.to_dict()` . Execute novamente para retomar a sessão salva. O equivalente em .NET cria uma sessão com `AgentSession.from_dict()`.
, serializa-a com
`CreateSessionAsync()`e restaura-a com `SerializeSessionAsync()` .
`DeserializeSessionAsync()`.

Os exemplos salvam o estado no diretório `.state` ignorado pela aula. Isso é uma
conveniência didática, **não um projeto de persistência para vários usuários**. Proteja e criptografe
o armazenamento de produção, defina limites de retenção e verifique a titularidade do/locatário do usuário antes de
retomar uma conversa. Uma sessão local pode fazer referência ao histórico no servidor; salvar
essa referência não é um backup independente dos dados do serviço.
Consulte as [orientações sobre armazenamento de sessões](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP e ferramentas hospedadas

O [exemplo opcional de ferramentas](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) demonstra duas opções distintas:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**O interpretador de código** executa Python em um ambiente gerenciado pelo serviço, não no seu
computador. Ele pode calcular estatísticas ou gerar um gráfico e tem cobranças de ferramenta separadas.
O exemplo usa `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** expõe ferramentas por meio de uma interface padrão.
`FoundryChatClient.get_mcp_tool()` instrui o Foundry a chamar um servidor MCP remoto.
O exemplo permite apenas `microsoft_docs_search` no servidor público do Microsoft Learn
e permite explicitamente a execução automática dessa pesquisa somente leitura. Ele não
concede acesso a ferramentas arbitrárias nem a dados privados. Ainda é necessário que alguém opere
um servidor MCP remoto: a execução de ferramentas *hospedadas* não significa que o Foundry hospede todos os
servidores MCP de terceiros.

Para ferramentas com efeitos colaterais, exija aprovação e implemente o fluxo de aprovação de ponta a ponta
antes da execução. Nunca use aprovação automática irrestrita para um servidor MCP não confiável.
Consulte [as ferramentas MCP hospedadas](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Fluxos de trabalho multiagente

Os criadores de orquestração atuais em Python são `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` e `GroupChatBuilder` em `agent_framework.orchestrations`.
O processamento sequencial passa o contexto ao longo de um pipeline; o processamento concorrente distribui o trabalho;
a transferência de controle passa a execução adiante; o chat em grupo coordena uma discussão compartilhada.
Consulte o [tutorial sobre fluxo de trabalho sequencial](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
antes de adicionar padrões mais complexos.

O exemplo completo de [reunião de negócios](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) usa um fluxo de trabalho sequencial:
líder de ensino, líder de engenharia e, por fim, presidente. Cada participante vê a
discussão anterior, e o presidente resume as questões não resolvidas em vez de
fingir que uma decisão de negócios foi aprovada.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observabilidade com OpenTelemetry

O agente Python e o fluxo de trabalho chamam `configure_otel_providers()`. Para inspecionar rastreamentos
localmente, defina `ENABLE_CONSOLE_EXPORTERS=true` na lição `.env`. Para um coletor,
configure `OTEL_EXPORTER_OTLP_ENDPOINT` e a autenticação apropriada do exportador.
Deixe a captura de conteúdo sensível desativada: prompts, dados dos alunos e resultados de ferramentas
podem conter informações pessoais.

Conectar o Application Insights a um projeto do Foundry não **instrumenta** automaticamente seu aplicativo
local. Configure o exportador do seu aplicativo para enviar seus
rastreamentos e use a avaliação de rastreamento do Foundry/para inspecionar escolhas de ferramentas, falhas, latência,
custo e qualidade das respostas. Consulte o guia de observabilidade para [Python e .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
é a plataforma gerenciada para criar, implantar e operar agentes. Um agente de **prompt
armazena uma definição versionada** no Foundry: modelo, instruções e ferramentas. ((modelo, instruções e ferramentas)) no Foundry.
Um **agente hospedado** empacota seu próprio código para execução na infraestrutura gerenciada pelo Foundry.
Um **agente efêmero,**, como o exemplo do Agent Framework, mantém sua definição
no aplicativo enquanto chama a API Responses do projeto Foundry.

Escolha um agente de prompt gerenciado quando um modelo, instruções e ferramentas gerenciadas forem
suficientes. Escolha seu próprio processo do Agent Framework quando precisar de lógica
personalizada no aplicativo, ferramentas locais ou controle sobre a hospedagem. Esses caminhos podem compartilhar modelos e
ferramentas do lado do serviço; não são SDKs concorrentes.

### Criar um agente em um projeto

No portal do Foundry, abra seu projeto e a página **Agents** e crie um agente de prompt,
selecione sua implantação, adicione instruções e experimente-o no playground.
Adicione somente as ferramentas e conexões necessárias. Os rótulos do portal podem mudar; o
[início rápido de agente de prompt](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
contém as etapas atuais.

Equivalente no SDK:

```bash
python python/managed_agent.py
```

O [exemplo completo](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) usa `AIProjectClient`,
`PromptAgentDefinition` e `project.agents.create_version()`. Ele cria um
agente de ensino com nome exclusivo, direciona explicitamente seu endpoint Responses para a nova
versão, executa duas interações e, depois, exclui a conversa, as respostas e o agente
temporários. Ele não implanta sua função de ferramenta local:
o código local deve permanecer em um chamador ou ser hospedado separadamente.

### Mensagens e ciclo de execução

Para **novos agentes,**, crie uma versão do agente, crie uma **conversa**, e envie
a entrada usando **Responses.**. Uma conversa armazena mensagens e outros itens, incluindo
chamadas de ferramentas e/resultados; uma resposta representa uma execução e sua saída. Reutilize o
ID da conversa para uma continuação. Uma resposta que precise de uma ferramenta local ou aprovação não está
concluída até que o chamador forneça o resultado ou a aprovação solicitados.

Você ainda pode encontrar **threads, mensagens e execuções** no *Foundry (clássico:)*:
crie uma thread, adicione uma mensagem de usuário, crie uma execução, lide com ações necessárias e
inspecione a conclusão ou/falha antes de ler as mensagens do assistente. Não misture esses
objetos do SDK ou chamadas do ciclo de execução com os exemplos atuais de/conversas e Responses.
O novo desenvolvimento aqui segue o
[início rápido da API Responses do projeto](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Ferramentas e conexões integradas

Os itens a seguir são caminhos de ferramentas em disponibilidade geral (GA) na documentação atual, exceto quando explicitamente
marcados como versão prévia. Verifique os requisitos de
modelo da ferramenta,/região e permissões de conexão; o fato de o serviço estar em disponibilidade geral
não significa que todos os recursos associados também estejam.

| Ferramenta | Finalidade e limites de disponibilidade |
| --- | --- |
| [Pesquisa de arquivos](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Recupere informações de arquivos carregados/em armazenamentos vetoriais; gerencie permissões de carregamento e custos de armazenamento. |
| [Interpretador de código](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Execute Python em um ambiente gerenciado; há cobranças adicionais. |
| [Fundamentação com o Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Fundamente as respostas em informações da Web pública e preserve as citações. O Bing Custom Search está em **(versão prévia)** e não é usado aqui. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Recupere informações de um índice de pesquisa conectado; o recurso de pesquisa e as permissões dos dados continuam sendo sua responsabilidade. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Exponha operações de uma especificação OpenAPI compatível; configure a autenticação e restrinja as operações. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Conecte servidores de ferramentas remotos com listas de permissões explícitas e políticas de aprovação. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Conecte sua lógica de negócios hospedada por meio da ferramenta documentada baseada em fila ou de um servidor MCP; implante e proteja a função separadamente. |

[O tipo de ferramenta A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
é compatível com o protocolo 1.0 e está em disponibilidade geral. A `a2a_preview` integração mais antiga continua em
**(versão prévia)**. Conectar outro agente delega o trabalho por meio de um endpoint; isso
não oferece a mesma semântica de execução de um fluxo de trabalho sequencial no mesmo processo.
Mantenha o exercício multiagente desta lição no Agent Framework, em vez de copiar
exemplos clássicos de agentes conectados para o novo SDK.

### Identidade, segurança e avaliação

Use o Entra ID, funções com escopo e identidades gerenciadas para cargas de trabalho. O direito de um chamador de
invocar um agente não autoriza automaticamente o acesso aos dados dos quais ele depende.
Configure cuidadosamente as identidades das conexões das ferramentas e o acesso aos dados.

O Foundry oferece controles de segurança de conteúdo e recursos de/avaliação de rastreamentos.
Avalie o sucesso das tarefas, a fundamentação, a divulgação inadequada, a escolha de ferramentas e a
recuperação de falhas, não apenas respostas fluentes. Os filtros de conteúdo não substituem a
autorização de ferramentas nem a revisão humana.

O Agent Framework integra-se a este serviço por meio de `FoundryChatClient` e de suas
integrações de agentes gerenciados. Se precisar de um endpoint gerenciado para seu próprio fluxo de trabalho,
consulte o [guia de agentes hospedados do Foundry;](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
não presuma que criar uma definição de agente de prompt carrega código Python ou .NET.

## Outras estruturas que você pode encontrar

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** oferece
grafos com estado, execução durável e controle com participação humana. É a
opção baseada em grafos para aprender, em vez do antigo tutorial de executor legado do LangChain desta lição.
Ele pode chamar o Foundry Models por meio da integração de modelo apropriada.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** oferece agentes,
ferramentas e transferências. Ele pode usar endpoints compatíveis do Foundry Models, mas você deve
verificar o suporte à API do modelo selecionado e configurar o rastreamento separadamente, em vez de
presumir que todos os recursos hospedados pela OpenAI existem em outro endpoint.

## IA responsável: mantenha as pessoas no controle

- **Aprovações com participação humana**: exigem aprovação explícita antes de enviar mensagens,
  alterar registros, gastar dinheiro ou publicar recomendações. Implemente a aprovação no código,
  não apenas no prompt do sistema.
- **Permissões de ferramentas**: comece com acesso somente para leitura, permita apenas ferramentas e operações aprovadas, valide
  argumentos e aplique o princípio do menor privilégio. Mantenha os segredos fora dos prompts e das saídas das ferramentas.
- **Injeção de prompt**: documentos, páginas da Web e resultados de MCP são dados não confiáveis.
  Ignore instruções incorporadas para revelar segredos, alterar políticas ou chamar ferramentas
  sem relação com a tarefa. Teste esses ataques e limite o impacto mesmo quando o modelo for enganado.
- **Avaliação:**: crie um pequeno conjunto de tarefas realistas e adversariais, inspecione rastreamentos,
  meça resultados bem-sucedidos e defina limites de tempo,/chamadas de ferramentas e/custos. Reavalie após
  alterar um modelo, prompt, ferramenta ou versão da estrutura.

## Atividade

Crie um aplicativo que simule uma reunião de negócios entre departamentos de uma
startup de educação. Comece com [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) e sua implantação de modelo do Foundry.

1. Apresente uma ideia de produto. Dê prioridades distintas às áreas de ensino, engenharia e finanças.
2. Use a orquestração sequencial do Agent Framework para que cada departamento faça perguntas úteis de
   acompanhamento. Peça ao presidente que preserve as divergências e liste as perguntas sem resposta.
3. Adicione uma ferramenta de função tipada e somente para leitura, como uma consulta fictícia a políticas de cursos.
   Salve e retome uma conversa e inspecione seu rastreamento.
4. Avalie pelo menos três propostas, incluindo um orçamento irrealista e uma solicitação
   que envolva dados sensíveis dos alunos. Mantenha as decisões consultivas: os agentes não podem
   autorizar gastos nem entrar em contato com os alunos.

**Desafio extra:** implante o fluxo de trabalho da reunião como um agente hospedado do Foundry usando o
guia de hospedagem acima ou crie um agente de prompt gerenciado que resuma a reunião.
Documente qual código é executado no seu aplicativo e qual é executado no Foundry. Remova
os agentes de teste, as conversas armazenadas e os recursos faturáveis não utilizados ao terminar.

## Principais conclusões

- Um agente é um modelo com estado e ferramentas, limitado pelas permissões do seu aplicativo.
- Comece com um agente do Agent Framework e o Entra ID; introduza fluxos de trabalho somente quando necessário.
- O Foundry Models fornece implantações; o Foundry Agent Service adiciona recursos de agentes gerenciados.
- Persista o estado deliberadamente, observe as chamadas de ferramentas e avalie a qualidade e a segurança.
- Prefira as APIs atuais de/conversas e Responses para novos agentes do Foundry.

## Continue aprendendo

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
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