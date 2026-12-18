[![Vídeo da aula sobre agentes de IA (gravado antes desta atualização de dezembro de 2026)](../../../translated_images/pt-BR/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Construindo agentes de IA

## Introdução

Agentes de IA combinam um modelo de linguagem com ferramentas e o estado da conversa. Em vez de apenas
sugerir o que fazer, um agente pode escolher uma ferramenta disponível, inspecionar o resultado e
decidir o que fazer em seguida. Você, como desenvolvedor, decide quais ações ele pode realizar.

Esta aula aborda três blocos de construção complementares na plataforma da Microsoft:

- **Microsoft Agent Framework**: escreva e orquestre agentes em Python ou .NET.
- **Foundry Agent Service**: use um serviço gerenciado para definições de agentes, conversas e ferramentas.
- **Microsoft Foundry Models**: descubra e implante os modelos que seus agentes chamam.

O vídeo original apresenta frameworks anteriores. Siga os exemplos abaixo para a
implementação atual. As informações sobre produtos e pacotes foram verificadas em **4 de dezembro de 2026**.

## Objetivos de aprendizagem

Depois de concluir esta aula, você será capaz de:

- Explicar a **definição LLM + estado + ferramentas** de um agente.
- Criar um agente do Agent Framework com uma ferramenta de função tipada e autenticação do Microsoft Entra ID.
- Preservar o estado da conversa e coordenar vários agentes.
- Escolher entre executar seu próprio aplicativo de agente e usar o Foundry Agent Service.
- Avaliar o comportamento do agente e proteger ferramentas com permissões e aprovação humana.

## O que são agentes de IA?

**Agentes de IA permitem que grandes modelos de linguagem (LLMs) realizem tarefas ao dar a eles acesso
ao estado e às ferramentas.**

![Um agente combina um modelo de linguagem, o estado da conversa e ferramentas para agir conforme a solicitação do usuário.](../../../translated_images/pt-BR/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Modelo de linguagem grande** - O modelo interpreta uma solicitação e propõe a próxima ação.
O padrão de texto do curso é `gpt-6-luna` (versão do Azure `2026-09-22`), implantada com
um nome escolhido por você. A aposentadoria anunciada está prevista para **11 de março de 2028**. Um rótulo GA não
garante disponibilidade em todas as regiões, compatibilidade com ferramentas nem um prazo de seis meses.
Consulte a [análise do ciclo de vida do provedor](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
e valide as ferramentas de agente e o estado da conversa desta aula na sua implantação.
Use Responses para raciocinar com ferramentas; chamadas de função do Chat Completions exigem
`reasoning_effort="none"` para este modelo.

**Estado** - O histórico da conversa, os resultados das ferramentas e os dados do aplicativo fornecem contexto
para o próximo turno. Estado não é o mesmo que treinamento do modelo, e ele não
sobrevive automaticamente à reinicialização de um processo.

**Ferramentas** - Funções, serviços de pesquisa, APIs ou outros agentes realizam tarefas específicas.
O modelo solicita uma chamada de ferramenta; seu aplicativo ou o serviço a executa.
Dar uma ferramenta a um modelo não lhe dá permissão para contornar os controles de acesso do seu aplicativo.

## Quando usar agentes

Agentes são úteis quando a próxima etapa depende de informações descobertas durante uma tarefa.
Um assistente educacional pode buscar orientações de cursos, verificar pré-requisitos de aulas e
fazer uma pergunta de esclarecimento ao aluno. Um agente de suporte pode diagnosticar um problema e redigir
um chamado para aprovação de uma pessoa.

Use código comum para um cálculo fixo ou uma sequência previsível. Use recuperação de informações e uma
única chamada de modelo quando precisar apenas de uma resposta fundamentada em documentos. Vários agentes
aumentam a latência, o custo e os modos de falha: comece com um e só adicione outros se houver um motivo claro.

| Sua necessidade | Um ponto de partida adequado | O que você opera |
| --- | --- | --- |
| Lógica personalizada em Python/.NET, fluxos de trabalho explícitos e ferramentas locais | Microsoft Agent Framework | Seu aplicativo, hospedagem, armazenamento de estado e telemetria |
| Definições de agentes gerenciadas, ferramentas do lado do serviço e conversas | Foundry Agent Service | Configuração de agentes, acesso, avaliações e recursos conectados; o Foundry opera o serviço de agentes |
| Um aplicativo existente baseado em grafos ou outro ecossistema | Outros frameworks, como LangGraph | Seu aplicativo e as integrações do framework; o Foundry ainda pode fornecer modelos |

Essas opções não são mutuamente exclusivas. O Agent Framework pode chamar o Foundry Agent Service,
e o código do Agent Framework pode ser empacotado como um agente hospedado pelo Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
oferece um catálogo de modelos da Microsoft, da OpenAI e de outros provedores. Consulte o cartão do
modelo para verificar a licença, o ciclo de vida, as APIs compatíveis, as chamadas de ferramentas, as regiões e os preços.
Não presuma que trocar o nome de um modelo preservará o comportamento do agente.

### Implantar um modelo e autenticar-se

1. Siga a [configuração do provedor do curso](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   e o [início rápido do recurso do Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   para criar um recurso e um projeto do Foundry na sua assinatura do Azure.
2. No [catálogo do Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   escolha a `gpt-6-luna` versão `2026-09-22` e implante-a usando uma implantação **Global Standard** disponível.
   Anote o **nome da implantação**, e não apenas o ID do modelo no catálogo.
3. Copie o **endpoint do projeto** da página de boas-vindas do seu/projeto. Ele tem um formato semelhante a
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Peça ao administrador a função **Foundry User** no escopo apropriado do Foundry (anteriormente chamada de **Azure AI User**) para invocar modelos e agentes
   A criação de recursos ou implantações exige permissões adicionais; consulte os
   pré-requisitos do [início rápido](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Instale a [CLI do Azure](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   execute `az login`e selecione a assinatura desejada com `az account set --subscription <subscription-id>`.
   Os exemplos usam `AzureCliCredential` localmente. No Azure, prefira uma identidade gerenciada configurada
   intencionalmente, em vez de uma sessão da CLI de um desenvolvedor.

> [!IMPORTANT]
> O Foundry é uma maneira fácil de explorar modelos, **não uma promessa de inferência gratuita**.
> Verifique a elegibilidade para avaliações, a cobrança da assinatura, as cobranças de modelos e ferramentas e as cotas antes de
> executar os exemplos. Defina um orçamento e remova os recursos de que não precisa mais.

### Entender as opções de implantação

**API sem servidor** significa que a Microsoft opera a infraestrutura de inferência. Nessa
opção, as implantações **Standard** cobram por token, enquanto as implantações **Provisioned** reservam
capacidade de throughput. As opções Global, Data Zone e baseadas em geografia afetam
onde a inferência é processada. Em geral, a capacidade Provisioned é desnecessária para este exercício.
A computação gerenciada é uma opção separada para modelos que precisam de computação dedicada.
Consulte a [comparação dos tipos de implantação](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**A versão do**, Model router `2025-11-18`é GA e seleciona entre os modelos subjacentes compatíveis.
Ele não substitui a verificação da compatibilidade com ferramentas nem a avaliação dos resultados.
Use uma implantação específica nesta aula para facilitar a interpretação das comparações.

> [!NOTE]
> **Usava o GitHub Models? Veja como migrar.** O serviço foi desativado em
> **30 de julho de 2026**, incluindo sua API de inferência. Crie um projeto do Foundry, implante um
> modelo, substitua o endpoint e troque o token antigo de acesso ao modelo pela autenticação do Entra ID.
> Remova o segredo antigo de acesso ao modelo do seu ambiente.
> Consulte o [guia oficial de migração](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

O que segue é uma comparação de migração, **não um exemplo legado executável**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

O exemplo completo de [acesso ao modelo](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) carrega `.env`, autentica,
chama o modelo implantado e fecha os clientes. Endpoints de projeto e endpoints de recurso
são diferentes: não acrescente um caminho de projeto a um endpoint de recurso por suposição.

**Alternativa com chave de API:** As amostras existentes do curso que usam o endpoint de um recurso `/openai/v1/`
podem passar uma chave de `AZURE_INFERENCE_CREDENTIAL` para o cliente OpenAI.
Essa não é a opção padrão aqui. Não passe uma chave como credencial do Entra nem presuma que uma
chave de recurso concede acesso às APIs de gerenciamento de agentes do projeto.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
é o framework de código aberto da Microsoft para agentes e fluxos de trabalho multiagente em Python e
.NET. É o ponto de partida recomendado pela Microsoft para esta aula, com abordagem centrada em código.
O framework é executado no seu aplicativo; escolhê-lo não hospeda automaticamente seu
código nem persiste seu estado.

### Configurar esta aula

Use **Python 3.14.11** para um novo ambiente; **Python 3.12** é a versão mínima para o curso.
Mantenha os pacotes do Agent Framework fixados para esta aula em um ambiente virtual
separado, em vez de misturá-los com as dependências da raiz do curso.

A partir de `17-ai-agents`, crie e ative um ambiente virtual seguindo as
[instruções de configuração local](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)e execute:

```bash
python -m pip install -r python/requirements.txt
```

Copie [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) para `.env` **este diretório da aula**, e defina
`FOUNDRY_PROJECT_ENDPOINT` e `FOUNDRY_MODEL` como o endpoint do seu projeto e o nome da implantação
. Os scripts Python carregam exatamente este arquivo sem
substituir as variáveis de ambiente existentes.

Os exemplos fixam as versões `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` e
`python-dotenv==1.2.4`. Consulte o
[pacote no PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
e o [repositório upstream](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
antes de atualizar: as versões dos pacotes não são todas idênticas.

### Um único agente com uma ferramenta de função tipada

Execute o exemplo completo em [Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

A `get_course_policy(topic: str) -> str` função retorna uma política educacional fictícia, pequena e claramente identificada. O
decorador, a anotação de parâmetro e a docstring `@tool` descrevem a ferramenta para o modelo.
conecta-se ao seu projeto usando `FoundryChatClient` gerencia o ciclo de chamadas de ferramentas.
`AzureCliCredential`; `Agent` Esta é uma ferramenta somente de leitura com conteúdo fixo, não um serviço ativo de políticas escolares.

Em um aplicativo real, valide os argumentos das ferramentas e aplique as permissões do usuário autenticado
dentro da ferramenta, independentemente das instruções do modelo.
Para o exemplo equivalente em .NET, instale o

SDK do .NET 8 ou posterior **.e, a partir de**, , execute:
`17-ai-agents`Program.cs

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[usa](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) e `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` , e carrega a mesma aula `DefaultAzureCredential`O `.env`.
arquivo de projeto [fixa as versões](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) 1.21.0 e `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` O `dotenv.net` 4.2.0.
pacote NuGet [inclui as dependências principais do Agent Framework.](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
Threads, sessões e persistência

### Tutoriais mais antigos chamam um contêiner de conversa de

thread *Na API atual do Agent*. Framework, ele é um
AgentSession **Reutilize uma sessão entre turnos; caso contrário, uma**. pergunta de acompanhamento pode não ter contexto.
O exemplo em Python cria uma sessão com

, executa dois turnos, `agent.create_session()`serializa-a com
e a restaura com `session.to_dict()` Execute-o novamente para retomar a sessão salva. O equivalente em .NET cria uma sessão com `AgentSession.from_dict()`.
, serializa-a com
`CreateSessionAsync()`e a restaura com `SerializeSessionAsync()` Os exemplos salvam o estado no diretório da aula, ignorado pelo
`DeserializeSessionAsync()`.

. Essa é uma `.state` conveniência didática,
não uma solução de persistência para vários usuários **Proteja e criptografe**. o armazenamento de produção, defina limites de retenção e verifique a titularidade do
locatário do usuário antes de/retomar uma conversa. Uma sessão local pode fazer referência ao histórico no servidor; salvar
essa referência não é um backup independente dos dados do serviço.
Consulte as
orientações sobre armazenamento de sessões [MCP e ferramentas hospedadas](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### O

exemplo opcional de ferramentas [demonstra duas opções distintas:](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) Interpretador de código

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**executa Python em um ambiente gerenciado pelo serviço, não no seu** computador. Ele pode calcular estatísticas ou produzir um gráfico e tem cobranças de ferramenta separadas.
O exemplo usa
Model Context Protocol `FoundryChatClient.get_code_interpreter_tool()`.

**MCP (expõe ferramentas por meio de uma interface padrão.)** instrui o Foundry a chamar um servidor MCP remoto.
`FoundryChatClient.get_mcp_tool()` O exemplo permite apenas
no servidor público do Microsoft Learn `microsoft_docs_search` e autoriza explicitamente a execução automática dessa pesquisa somente de leitura. Ele não
concede acesso a ferramentas arbitrárias ou dados privados. Um servidor MCP remoto ainda precisa que
alguém o opere: a execução de
ferramentas *hospedada* não significa que o Foundry hospede todos os servidores MCP de
terceiros.

Para ferramentas com efeitos colaterais, exija aprovação e implemente o fluxo de aprovação de ida e volta
antes da execução. Nunca use aprovação automática irrestrita para um servidor MCP não confiável.
Consulte as [ferramentas MCP hospedadas](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Fluxos de trabalho multiagente

Os construtores atuais de orquestração em Python são `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` e `GroupChatBuilder` em `agent_framework.orchestrations`.
O processamento sequencial passa o contexto ao longo de um pipeline; o processamento concorrente distribui o trabalho
encerra o trabalho; a transferência de controle passa o controle adiante; o chat em grupo coordena uma discussão compartilhada.
Confira o [tutorial de fluxo de trabalho sequencial](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
antes de adicionar padrões mais complexos.

O exemplo completo de [reunião de negócios](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) usa um
fluxo de trabalho sequencial: líder de ensino, líder de engenharia e, depois, presidente. Cada participante vê a
discussão anterior, e o presidente resume as questões não resolvidas em vez de
fingir que uma decisão de negócios foi aprovada.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observabilidade com OpenTelemetry

O agente Python e o fluxo de trabalho chamam `configure_otel_providers()`. Para inspecionar rastreamentos
localmente, defina `ENABLE_CONSOLE_EXPORTERS=true` na lição `.env`. Para um coletor,
configure `OTEL_EXPORTER_OTLP_ENDPOINT` e a autenticação apropriada do exportador.
Mantenha desativada a captura de conteúdo confidencial: prompts, dados de alunos e resultados de ferramentas
podem conter informações pessoais.

Conectar o Application Insights a um projeto do Foundry **não** instrumenta automaticamente seu aplicativo
local. Configure o exportador do seu aplicativo para enviar seus
rastreamentos e use a avaliação de rastreamento do Foundry/para inspecionar escolhas de ferramentas, falhas, latência,
custo e qualidade das respostas. Siga o guia de observabilidade para [Python e .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
é a plataforma gerenciada para criar, implantar e operar agentes. Um agente de **prompt
armazena uma definição com controle de versão** com o modelo, as instruções e as ferramentas (no Foundry.) Um
agente hospedado **empacota seu próprio código para execução na infraestrutura gerenciada pelo Foundry.** Um
agente efêmero **como o exemplo do Agent Framework, mantém sua definição**, no aplicativo enquanto chama a API Responses do projeto Foundry.
Escolha um agente de prompt gerenciado quando um modelo, instruções e ferramentas gerenciadas forem

suficientes. Escolha seu próprio processo do Agent Framework quando precisar de lógica
de aplicativo personalizada, ferramentas locais ou controle sobre a hospedagem. Esses caminhos podem compartilhar modelos e
ferramentas do lado do serviço; eles não são SDKs concorrentes.
Escolha um agente em um projeto

### No portal do Foundry, abra seu projeto e a página

Agents **, crie um agente de** prompt, selecione sua implantação, adicione instruções e teste-o no playground.
Adicione apenas as ferramentas e conexões necessárias. Os nomes no portal podem mudar; o
início rápido do agente de prompt
[contém as etapas atuais.](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
Para a versão equivalente com o SDK:

O

```bash
python python/managed_agent.py
```

exemplo completo [usa](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) e `AIProjectClient`,
`PromptAgentDefinition` . Ele cria um agente de ensino `project.agents.create_version()`com nome exclusivo, direciona explicitamente o endpoint Responses para a nova
versão, executa duas interações e exclui a conversa, as respostas e o agente temporário
em seguida. Ele não implanta sua ferramenta de função local:
o código local deve permanecer em um chamador ou ser hospedado separadamente.
Mensagens e o ciclo de execução

### Para

novos agentes **, crie uma versão do agente, crie uma**, conversa **e envie**, uma entrada usando
Responses **. Uma conversa armazena mensagens e outros itens, incluindo**. chamadas de ferramentas
e resultados; uma resposta representa uma execução e sua saída. Reutilize o/ID da conversa para uma interação subsequente. Uma resposta que exige uma ferramenta local ou aprovação não está
concluída até que o chamador forneça o resultado solicitado ou a aprovação.
Você ainda pode encontrar

threads, mensagens e execuções **no** Foundry *clássico: (crie uma thread, adicione uma mensagem do usuário, crie uma execução, trate as ações necessárias e)*:
inspecione a conclusão
ou a falha antes de ler as mensagens do assistente. Não misture esses/objetos do SDK nem chamadas do ciclo de vida com os exemplos atuais de conversas e
Responses./O desenvolvimento novo aqui segue o
início rápido da API Responses do projeto
[Ferramentas e conexões integradas](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Os itens a seguir são caminhos de ferramentas GA na documentação atual, exceto quando explicitamente

marcados como prévia. Verifique os requisitos de modelo e região de cada
ferramenta
e as permissões de conexão; o fato de o serviço ser GA/não significa que todos os recursos associados sejam GA.
Ferramenta

| Finalidade e limite de disponibilidade | Pesquisa de arquivos |
| --- | --- |
| [Recupera informações de arquivos carregados](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | em armazenamentos de vetores; gerencie as permissões de carregamento e os custos de armazenamento./Interpretador de código |
| [Executa Python em um ambiente gerenciado; há cobranças adicionais.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Fundamentação com o Bing Search |
| [Fundamenta respostas em informações da Web pública e preserva as citações. O Bing Custom Search está em](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | prévia **(e não é usado aqui.)** Azure AI Search |
| [Foundry IQ / Recupera informações de um índice de pesquisa conectado; o recurso de pesquisa e as permissões de acesso aos dados continuam sendo sua responsabilidade.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | OpenAPI |
| [Expõe operações de uma especificação OpenAPI compatível; configure a autenticação e restrinja as operações.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | MCP |
| [Conecta servidores remotos de ferramentas com listas de permissões explícitas e políticas de aprovação.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Azure Functions |
| [Conecta sua lógica de negócios hospedada por meio da ferramenta documentada baseada em fila ou de um servidor MCP; implante e proteja a função separadamente.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Tipo de ferramenta A2A |

[é compatível com o protocolo 1.0 e está em GA. A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
integração mais antiga continua em `a2a_preview` prévia
**(. Conectar outro agente delega o trabalho por um endpoint; isso)**. não oferece a mesma semântica de execução de um fluxo de trabalho sequencial em processo.
Mantenha o exercício multiagente desta lição no Agent Framework, em vez de copiar
exemplos clássicos de agentes conectados para o novo SDK.
Identidade, segurança e avaliação

### Use o Entra ID, funções com escopo definido e identidades gerenciadas para cargas de trabalho. O direito de um chamador de

invocar um agente não autoriza automaticamente o acesso aos dados subsequentes dele.
Configure deliberadamente as identidades das conexões de ferramentas e o acesso aos dados.
O Foundry oferece controles de segurança de conteúdo e recursos de avaliação

de rastreamento./Avalie o sucesso da tarefa, a fundamentação, a divulgação inadequada, a escolha de ferramentas e a
recuperação de falhas, não apenas a fluência das respostas. Os filtros de conteúdo não substituem a autorização de
ferramentas nem a revisão humana.
O Agent Framework integra-se a este serviço por meio de

e de suas `FoundryChatClient` integrações de agentes gerenciados. Se precisar de um endpoint gerenciado para seu próprio fluxo de trabalho,
siga o
guia de agentes hospedados do Foundry [e não presuma que criar uma definição de agente de prompt carrega código Python ou .NET.](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
Outros frameworks que você pode encontrar

## O

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** oferece
grafos com estado, execução durável e controle com participação humana. É a opção baseada em grafos
para aprender, em vez do antigo tutorial sobre o executor legado do LangChain desta lição.
Ele pode chamar o Foundry Models por meio da integração de modelo apropriada.

**[O](https://openai.github.io/openai-agents-python/)** OpenAI Agents SDK
oferece agentes, ferramentas e transferências de controle. Ele pode usar endpoints compatíveis do Foundry Models, mas você precisa
verificar o suporte à API do modelo selecionado e configurar o rastreamento separadamente, em vez de
presumir que todos os recursos hospedados pela OpenAI estejam disponíveis em outro endpoint.

## IA responsável: mantenha as pessoas no controle

- **As aprovações com participação humana**: exigem aprovação explícita antes de enviar mensagens,
  alterar registros, gastar dinheiro ou publicar recomendações. Implemente a aprovação no código,
  não apenas no prompt do sistema.
- **Permissões de ferramentas**: comece com acesso somente de leitura, permita apenas ferramentas e operações aprovadas, valide
  os argumentos e aplique o princípio do menor privilégio. Mantenha os segredos fora dos prompts e das saídas das ferramentas.
- **Injeção de prompt**: documentos, páginas da Web e resultados de MCP são dados não confiáveis.
  Ignore instruções incorporadas para revelar segredos, alterar políticas ou chamar ferramentas
  sem relação com a tarefa. Teste esses ataques e limite o impacto mesmo quando o modelo for enganado.
- **Avaliação**: crie um pequeno conjunto de tarefas realistas e adversariais, inspecione os rastreamentos,
  meça resultados bem-sucedidos e defina limites de tempo,/chamadas de ferramentas e/custo. Reavalie após
  alterar um modelo, prompt, ferramenta ou versão do framework.

## Atividade

Crie um aplicativo que simule uma reunião de negócios entre departamentos de uma
startup de educação. Comece com [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) e sua implantação de modelo do Foundry.

1. Apresente uma ideia de produto. Dê prioridades distintas às equipes de ensino, engenharia e finanças.
2. Use a orquestração sequencial do Agent Framework para que cada departamento faça perguntas úteis de
   acompanhamento. Peça ao presidente que preserve as divergências e liste as perguntas sem resposta.
3. Adicione uma ferramenta de função tipada e somente leitura, como uma consulta fictícia sobre políticas de cursos.
   Salve e retome uma conversa e inspecione seu rastreamento.
4. Avalie pelo menos três propostas, incluindo um orçamento irrealista e uma solicitação
   que envolva dados confidenciais de alunos. Mantenha as decisões consultivas: os agentes não podem
   autorizar gastos nem entrar em contato com alunos.

**Desafio extra:** implante o fluxo de trabalho da reunião como um agente hospedado no Foundry usando o
guia de hospedagem acima, ou crie um agente de prompt gerenciado que resuma a reunião.
Documente qual código é executado no seu aplicativo e qual é executado no Foundry. Remova
os agentes de teste, as conversas armazenadas e os recursos faturáveis não utilizados ao terminar.

## Principais conclusões

- Um agente é um modelo com estado e ferramentas, limitado pelas permissões do seu aplicativo.
- Comece com um agente do Agent Framework e o Entra ID; introduza fluxos de trabalho apenas quando necessário.
- O Foundry Models fornece implantações; o Foundry Agent Service acrescenta recursos de agentes gerenciados.
- Persista o estado deliberadamente, observe as chamadas de ferramentas e avalie tanto a qualidade quanto a segurança.
- Prefira as APIs atuais de conversas e/Responses para novos agentes do Foundry.

## Continue aprendendo

- [IA para iniciantes](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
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