[![Vídeo da aula sobre agentes de IA (gravado antes desta atualização de dezembro de 2026)](../../../translated_images/pt-PT/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Criar agentes de IA

## Introdução

Os agentes de IA combinam um modelo de linguagem com ferramentas e o estado da conversa. Em vez de apenas
sugerir o que fazer, um agente pode escolher uma ferramenta disponível, analisar o respetivo resultado e
decidir o que fazer a seguir. É o programador que decide que ações pode realizar.

Esta aula aborda três componentes complementares da plataforma da Microsoft:

- **Microsoft Agent Framework**: escreva e orquestre agentes em Python ou .NET.
- **Foundry Agent Service**: utilize um serviço gerido para definições de agentes, conversas e ferramentas.
- **Microsoft Foundry Models**: descubra e implemente os modelos chamados pelos seus agentes.

O vídeo original apresenta estruturas de trabalho anteriores. Siga os exemplos abaixo para a
implementação atual. As informações sobre produtos e pacotes foram verificadas em **4 de dezembro de 2026**.

## Objetivos de aprendizagem

Depois de concluir esta aula, poderá:

- Explicar a **LLM + estado + ferramentas** definição de um agente.
- Criar um agente do Agent Framework com uma ferramenta de função tipada e autenticação do Microsoft Entra ID.
- Manter o estado da conversa e coordenar vários agentes.
- Escolher entre executar a sua própria aplicação de agente e utilizar o Foundry Agent Service.
- Avaliar o comportamento dos agentes e proteger as ferramentas com permissões e aprovação humana.

## O que são agentes de IA?

**Os agentes de IA permitem que os grandes modelos de linguagem (LLM) realizem tarefas ao dar-lhes acesso
ao estado e às ferramentas.**

![Um agente combina um modelo de linguagem, o estado da conversa e ferramentas para agir em resposta a um pedido do utilizador.](../../../translated_images/pt-PT/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Grande modelo de linguagem** - O modelo interpreta um pedido e propõe a ação seguinte.
O valor predefinido no texto do curso é `gpt-6-luna` (versão do Azure `2026-09-22`), implementado com
um nome à sua escolha. A data de descontinuação anunciada é **11 de março de 2028**. Uma indicação de disponibilidade geral não
garante acesso em todas as regiões, compatibilidade com ferramentas ou uma garantia de seis meses.
Consulte a [revisão do ciclo de vida do fornecedor](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
e, em seguida, valide as ferramentas de agente e o estado da conversa desta aula na sua implementação.
Utilize Responses para raciocinar com ferramentas; as chamadas de funções do Chat Completions requerem
`reasoning_effort="none"` para este modelo.

**Estado** - O histórico da conversa, os resultados das ferramentas e os dados da aplicação dão contexto
para a interação seguinte. O estado não é o mesmo que o treino do modelo e não
persiste automaticamente após o reinício de um processo.

**Ferramentas** - Funções, serviços de pesquisa, APIs ou outros agentes realizam tarefas específicas.
O modelo solicita uma chamada de ferramenta; a aplicação ou o serviço executa-a.
Dar uma ferramenta a um modelo não lhe concede permissão para contornar os controlos de acesso da sua aplicação.

## Quando utilizar agentes

Os agentes são úteis quando a etapa seguinte depende de informações descobertas durante uma tarefa.
Um assistente educativo pode obter orientações sobre cursos, verificar os pré-requisitos de uma aula e
fazer uma pergunta de esclarecimento a um aluno. Um agente de suporte pode diagnosticar um problema e redigir
um pedido de suporte para aprovação por uma pessoa.

Utilize código normal para um cálculo fixo ou uma sequência previsível. Utilize a recuperação de informações e uma
única chamada ao modelo quando só precisar de uma resposta fundamentada em documentos. Vários agentes
aumentam a latência, os custos e os modos de falha: comece com um e só acrescente outros quando houver uma razão clara.

| A sua necessidade | Ponto de partida adequado | O que gere |
| --- | --- | --- |
| Lógica personalizada em Python//.NET, fluxos de trabalho explícitos e ferramentas locais | Microsoft Agent Framework | A sua aplicação, alojamento, armazenamento de estado e telemetria |
| Definições de agentes geridas, ferramentas do serviço e conversas | Foundry Agent Service | Configuração de agentes, acesso, avaliações e recursos ligados; a Foundry opera o serviço de agentes |
| Uma aplicação existente baseada em grafos ou outro ecossistema | Outras estruturas de trabalho, como LangGraph | A sua aplicação e as integrações da estrutura de trabalho; a Foundry pode continuar a fornecer modelos |

Estas opções não são mutuamente exclusivas. O Agent Framework pode chamar o Foundry Agent Service,
e o código do Agent Framework pode ser empacotado como um agente alojado na Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
disponibiliza um catálogo de modelos da Microsoft, da OpenAI e de outros fornecedores. Consulte o
cartão do modelo para verificar a licença, o ciclo de vida, as APIs suportadas, as chamadas de ferramentas, as regiões e os preços.
Não parta do princípio de que alterar o nome de um modelo mantém o comportamento do agente.

### Implementar um modelo e autenticar

1. Siga a [configuração do fornecedor do curso](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   e o [início rápido dos recursos da Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   para criar um recurso e um projeto da Foundry na sua subscrição do Azure.
2. No [catálogo da Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   escolha a `gpt-6-luna` versão `2026-09-22` e implemente-a com uma implementação **Global Standard** disponível.
   Registe o **nome da implementação**, e não apenas o ID do modelo no catálogo.
3. Copie o **ponto final do projeto** da página de boas-vindas do seu projeto ou da página de/vista geral. O formato é semelhante a
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Peça ao administrador a função **Foundry User** (Utilizador da Foundry) (anteriormente **Azure AI User**) (Utilizador de IA do Azure), no âmbito adequado da Foundry,
   para invocar modelos e agentes. A criação de recursos ou implementações requer permissões adicionais;
   consulte os [pré-requisitos do início rápido](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Instale a [CLI do Azure](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   execute-a e selecione a subscrição pretendida com `az login`; `az account set --subscription <subscription-id>`.
   Os exemplos utilizam `AzureCliCredential` localmente. No Azure, prefira uma identidade gerida configurada deliberadamente,
   em vez de uma sessão de CLI de programador.

> [!IMPORTANT]
> A Foundry é uma forma simples de explorar modelos, **não uma promessa de inferência gratuita**.
> Verifique a elegibilidade para a versão de avaliação, a faturação da subscrição, os custos dos modelos e das ferramentas e as quotas antes de
> executar os exemplos. Defina um orçamento e remova os recursos de que já não precisa.

### Compreender as opções de implementação

**API sem servidor** significa que a Microsoft gere a infraestrutura de inferência. Dentro desta
opção, as **Standard** são cobradas por token, enquanto as **Provisioned** reservam capacidade de débito.
As opções Global, Data Zone e baseadas na localização geográfica afetam o local onde a inferência é processada.
A capacidade Provisioned costuma ser desnecessária para este exercício.
A computação gerida é uma opção distinta para modelos que necessitam de computação dedicada.
Consulte a [comparação dos tipos de implementação](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**A versão do**, Model router `2025-11-18`é de disponibilidade geral e seleciona entre os modelos subjacentes suportados.
Não substitui a verificação da compatibilidade com ferramentas nem a avaliação dos resultados.
Utilize uma implementação específica para esta aula, de modo a facilitar a interpretação das comparações.

> [!NOTE]
> **Utilizava o GitHub Models? Veja como mudar.** O serviço foi descontinuado em
> **30 de julho de 2026,**, incluindo a respetiva API de inferência. Crie um projeto da Foundry, implemente um
> modelo, substitua o ponto final e troque o antigo token de acesso ao modelo pela autenticação
> do Entra ID. Remova o antigo segredo de acesso ao modelo do seu ambiente.
> Consulte o [guia oficial de migração](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

A comparação seguinte é uma migração, **não um exemplo legado executável**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

O [exemplo completo de acesso ao modelo](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) carrega `.env`, autentica-se,
chama o modelo implementado e fecha os respetivos clientes. Os pontos finais de projeto e de recurso
são diferentes: não acrescente um caminho de projeto a um ponto final de recurso por tentativa.

**Alternativa com chave de API:** Os exemplos existentes do curso que utilizam o ponto final de um `/openai/v1/`
recurso podem passar uma chave de `AZURE_INFERENCE_CREDENTIAL` para o cliente OpenAI.
Esta não é a opção predefinida aqui. Não passe uma chave como credencial do Entra nem parta do princípio de que uma
chave de recurso concede acesso às APIs de gestão de agentes do projeto.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
é a estrutura de trabalho de código aberto da Microsoft para agentes e fluxos de trabalho multiagente em Python e
.NET. É o ponto de partida recomendado pela Microsoft para esta aula, numa abordagem centrada no código.
A estrutura de trabalho é executada na sua aplicação; escolhê-la não aloja automaticamente o seu
código nem persiste o seu estado.

### Configurar esta aula

Utilize **Python 3.14.11** para um novo ambiente; **Python 3.12** é a versão mínima para o curso.
Mantenha os pacotes Agent Framework fixados desta aula num ambiente virtual
separado, em vez de os misturar com as dependências da raiz do curso.

A partir de `17-ai-agents`crie e ative um ambiente virtual seguindo as
[instruções de configuração local](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)e, em seguida, execute:

```bash
python -m pip install -r python/requirements.txt
```

Copie [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) para `.env` **no diretório desta aula**, e defina
`FOUNDRY_PROJECT_ENDPOINT` e `FOUNDRY_MODEL` com o ponto final do projeto e o nome da implementação
pretendidos. Não é necessária uma chave de API do modelo. Os scripts Python carregam este ficheiro exato sem
substituir as variáveis de ambiente existentes.

Os exemplos fixam as versões `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` e
`python-dotenv==1.2.4`. Consulte o
[pacote no PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
e o [repositório a montante](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
antes de atualizar: as versões dos pacotes não são todas iguais.

### Um único agente com uma ferramenta de função tipada

Execute o [exemplo completo em Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

A `get_course_policy(topic: str) -> str` função devolve uma política educativa fictícia, claramente identificada e de pequena dimensão. O
decorador, a anotação do parâmetro e a cadeia de documentação `@tool` descrevem a ferramenta ao modelo.
liga-se ao seu projeto através de `FoundryChatClient` e trata o ciclo de chamadas às ferramentas.
`AzureCliCredential`; `Agent` Esta é uma ferramenta só de leitura com conteúdo fixo, não um serviço de políticas escolares em tempo real.

Numa aplicação real, valide os argumentos das ferramentas e imponha, dentro da ferramenta, as
permissões do utilizador autenticado, independentemente das instruções do modelo.
Para o exemplo equivalente em .NET, instale o

SDK do .NET 8 ou posterior **.e, em seguida, a partir de**, execute:
`17-ai-agents`Program.cs

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[utiliza](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) e `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` , e carrega a mesma aula `DefaultAzureCredential`O `.env`.
ficheiro do projeto [fixa as versões](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) 1.21.0 e `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 3.0.0; `dotenv.net` 4.2.0.
O [pacote NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
inclui as dependências principais do Agent Framework.

### Tópicos, sessões e persistência

Os tutoriais mais antigos chamam *tópico*. a um contentor de conversas. Na API atual do Agent
Framework, é um **AgentSession**. Reutilize uma sessão entre interações; caso contrário, uma
pergunta de seguimento pode não ter contexto.

O exemplo em Python cria uma sessão com `agent.create_session()`, executa duas interações,
serializa-a com `session.to_dict()` e restaura-a com `AgentSession.from_dict()`.
Execute-o novamente para retomar a sessão guardada. O equivalente em .NET cria uma sessão com
`CreateSessionAsync()`, serializa-a com `SerializeSessionAsync()` e restaura-a com
`DeserializeSessionAsync()`.

Os exemplos guardam o estado no diretório `.state` ignorado da aula. Esta é uma
conveniência didática, **não uma solução de persistência multiutilizador.**. Proteja e encripte
o armazenamento de produção, defina limites de retenção e verifique a titularidade do utilizador e do/inquilino antes de
retomar uma conversa. Uma sessão local pode referenciar um histórico do lado do servidor; guardar
essa referência não é uma cópia de segurança independente dos dados do serviço.
Consulte as [orientações sobre armazenamento de sessões](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP e ferramentas alojadas

O [exemplo opcional de ferramentas](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) demonstra duas opções distintas:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**O interpretador de código** executa Python num ambiente gerido pelo serviço, não no seu
computador. Pode calcular estatísticas ou produzir um gráfico e implica custos de ferramentas separados.
O exemplo utiliza `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** expõe ferramentas através de uma interface padrão.
`FoundryChatClient.get_mcp_tool()` indica à Foundry que deve chamar um servidor MCP remoto.
O exemplo permite apenas `microsoft_docs_search` no servidor público Microsoft Learn
e autoriza explicitamente a execução automática dessa pesquisa só de leitura. Não
concede acesso a ferramentas arbitrárias nem a dados privados. Um servidor MCP remoto continua a precisar de alguém que o opere: a
execução de ferramentas *alojadas* não significa que a Foundry aloje todos os servidores MCP de
terceiros.

Para ferramentas com efeitos secundários, exija aprovação e implemente a respetiva troca de aprovação
antes da execução. Nunca utilize a aprovação automática abrangente para um servidor MCP não fidedigno.
Consulte as [ferramentas MCP alojadas](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Fluxos de trabalho multiagente

Os construtores atuais de orquestração em Python são `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` e `GroupChatBuilder` em `agent_framework.orchestrations`.
O processamento sequencial transmite o contexto ao longo de um pipeline; o processamento concorrente distribui
o trabalho; a transferência de controlo passa o controlo; o chat de grupo coordena uma discussão partilhada.
Consulte o [tutorial sobre fluxos de trabalho sequenciais](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
antes de adicionar padrões mais complexos.

O exemplo completo de [reunião de negócios](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) utiliza um fluxo de trabalho sequencial:
responsável pelo ensino, responsável pela engenharia e, em seguida, presidente. Cada participante vê a
discussão anterior, e o presidente resume as questões por resolver em vez de
fingir que foi aprovada uma decisão de negócios.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observabilidade com OpenTelemetry

O agente Python e o fluxo de trabalho chamam `configure_otel_providers()`. Para inspecionar rastos
localmente, defina `ENABLE_CONSOLE_EXPORTERS=true` na lição `.env`. Para um coletor,
configure `OTEL_EXPORTER_OTLP_ENDPOINT` e a autenticação adequada do exportador.
Mantenha a captura de conteúdo sensível desativada: os pedidos, os dados dos alunos e os resultados das ferramentas
podem conter informações pessoais.

Ligar o Application Insights a um projeto do Foundry não **não** instrumenta automaticamente a sua
aplicação local. Configure o exportador da sua aplicação para enviar os seus
rastos e utilize o rastreio/avaliação do Foundry para inspecionar as escolhas de ferramentas, as falhas, a latência,
os custos e a qualidade das respostas. Siga o [guia de observabilidade para Python e .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
é a plataforma gerida para criar, implementar e operar agentes. Um **agente de
prompts** armazena uma definição com versões (do modelo, das instruções e das ferramentas) no Foundry.
Um **agente alojado** empacota o seu próprio código para ser executado na infraestrutura gerida pelo Foundry.
Um **agente efémero**, como o nosso exemplo do Agent Framework, mantém a sua definição
na sua aplicação enquanto chama a API Responses do projeto Foundry.

Escolha um agente de prompts gerido quando um modelo, instruções e ferramentas geridas forem
suficientes. Escolha o seu próprio processo do Agent Framework quando precisar de lógica de aplicação personalizada,
ferramentas locais ou controlo sobre o alojamento. Estas opções podem partilhar modelos e
ferramentas do lado do serviço; não são SDKs concorrentes.

### Criar um agente num projeto

No portal do Foundry, abra o seu projeto e a página **Agentes** crie um agente de prompts,
selecione a sua implementação, adicione instruções e experimente-o no parque de testes.
Adicione apenas as ferramentas e ligações necessárias. Os nomes das opções do portal podem mudar; o
[guia de introdução aos agentes de prompts](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
contém os passos atuais.

Para a alternativa com o SDK:

```bash
python python/managed_agent.py
```

O [exemplo completo](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) utiliza `AIProjectClient`,
`PromptAgentDefinition` e `project.agents.create_version()`. Cria um
agente de ensino com um nome único, encaminha explicitamente o respetivo endpoint Responses para a nova
versão, executa duas interações e, em seguida, elimina a conversa, as respostas e o agente temporário
. Não implementa a sua ferramenta de função local:
o código local tem de permanecer no processo chamador ou ser alojado separadamente.

### Mensagens e ciclo de vida da execução

Para **agentes novos**, crie uma versão do agente, crie uma **conversa**, e submeta
uma entrada utilizando **Responses**. Uma conversa armazena mensagens e outros elementos, incluindo
chamadas de ferramentas/resultados; uma resposta representa uma execução e o respetivo resultado. Reutilize o
ID da conversa para uma interação de seguimento. Uma resposta que necessite de uma ferramenta local ou de aprovação não está
concluída até o processo chamador fornecer o resultado solicitado ou a aprovação.

Ainda pode encontrar **tópicos, mensagens e execuções** no *Foundry (clássico)*:
crie um tópico, adicione uma mensagem de utilizador, crie uma execução, trate as ações necessárias e
verifique a conclusão/falha antes de ler as mensagens do assistente. Não misture esses
objetos do SDK ou chamadas do ciclo de vida com os exemplos atuais de conversas/e Responses.
O novo desenvolvimento deve seguir o
[guia de início rápido da API Responses do projeto](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Ferramentas e ligações incorporadas

As opções seguintes são ferramentas com disponibilidade geral na documentação atual, exceto quando explicitamente
indicadas como estando em pré-visualização. Verifique os requisitos de
modelo/região de cada ferramenta e as permissões das ligações; o facto de o serviço ter disponibilidade geral
não significa que todas as funcionalidades associadas também a tenham.

| Ferramenta | Finalidade e limites de disponibilidade |
| --- | --- |
| [Pesquisa de ficheiros](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Obter conteúdo de ficheiros carregados/arquivos vetoriais; gerir as permissões de carregamento e os custos de armazenamento. |
| [Interpretador de código](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Executar Python num ambiente gerido; aplicam-se custos adicionais. |
| [Fundamentação com o Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Fundamentar as respostas em informações disponíveis na Web pública e preservar as citações. O Bing Custom Search está em **(pré-visualização)** e não é utilizado aqui. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Obter informações de um índice de pesquisa ligado; o recurso de pesquisa e as permissões dos respetivos dados continuam a ser da sua responsabilidade. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Disponibilizar operações de uma especificação OpenAPI suportada; configurar a autenticação e restringir as operações. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Ligar servidores de ferramentas remotos com listas de permissões explícitas e políticas de aprovação. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Ligar a sua lógica de negócio alojada através da ferramenta documentada baseada em filas ou de um servidor MCP; implementar e proteger a função separadamente. |

[Tipo de ferramenta A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
suporta o protocolo 1.0 e tem disponibilidade geral. A `a2a_preview` integração mais antiga continua em
**(pré-visualização)**. Ligar outro agente delega trabalho através de um endpoint; não
fornece a mesma semântica de execução que um fluxo de trabalho sequencial no mesmo processo.
Mantenha o exercício multiagente desta lição no Agent Framework, em vez de copiar
exemplos clássicos de agentes ligados para o novo SDK.

### Identidade, segurança e avaliação

Utilize o Entra ID, funções com âmbito definido e identidades geridas para as cargas de trabalho. O direito de um processo chamador
invocar um agente não autoriza automaticamente o acesso aos dados dos sistemas a jusante.
Configure intencionalmente as identidades das ligações das ferramentas e o acesso aos dados.

O Foundry fornece controlos de segurança de conteúdo e capacidades de rastreio/avaliação.
Avalie o sucesso das tarefas, a fundamentação, a divulgação inadequada, a escolha de ferramentas e a
recuperação de falhas, não apenas a fluência das respostas. Os filtros de conteúdo não substituem a
autorização de ferramentas nem a revisão humana.

O Agent Framework integra-se com este serviço através de `FoundryChatClient` e das suas
integrações com agentes geridos. Se precisar de um endpoint gerido para o seu próprio fluxo de trabalho,
siga o [guia de agentes alojados do Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
e não parta do princípio de que criar uma definição de agente de prompts carrega código Python ou .NET.

## Outras estruturas que poderá encontrar

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** disponibiliza
grafos com estado, execução duradoura e controlo com participação humana. É a opção baseada em grafos a aprender, em vez do tutorial antigo sobre o executor legado do LangChain desta lição.
Pode chamar Foundry Models através da integração de modelos adequada.
Pode chamar Foundry Models através da integração de modelos adequada.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** disponibiliza agentes,
ferramentas e transferências de controlo. Pode utilizar endpoints compatíveis com Foundry Models, mas tem de
verificar o suporte da API pelo modelo selecionado e configurar o rastreio separadamente, em vez de
partir do princípio de que todas as funcionalidades alojadas pela OpenAI estão disponíveis noutro endpoint.

## IA responsável: mantenha as pessoas no controlo

- **As aprovações com participação humana**: exigem aprovação explícita antes de enviar mensagens,
  alterar registos, gastar dinheiro ou publicar recomendações. Implemente a aprovação no código,
  não apenas no pedido de sistema.
- **Permissões das ferramentas**: comece com acesso só de leitura, permita apenas ferramentas e operações autorizadas, valide
  os argumentos e aplique o princípio do menor privilégio. Mantenha os segredos fora dos pedidos e dos resultados das ferramentas.
- **Injeção de pedidos**: documentos, páginas Web e resultados MCP são dados não fidedignos.
  Ignore instruções incorporadas que peçam para revelar segredos, alterar políticas ou chamar ferramentas
  não relacionadas. Teste estes ataques e limite o impacto, mesmo quando o modelo for enganado.
- **Avaliação**: crie um pequeno conjunto de tarefas realistas e adversariais, inspecione os rastos,
  meça os resultados bem-sucedidos e defina limites de tempo/chamadas de ferramentas/custos. Volte a avaliar depois de
  alterar um modelo, pedido, ferramenta ou versão da estrutura.

## Trabalho prático

Crie uma aplicação que simule uma reunião de negócios entre departamentos de uma
empresa emergente do setor da educação. Comece com [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) e a sua implementação de modelo do Foundry.

1. Apresente uma ideia de produto. Atribua prioridades distintas às áreas de ensino, engenharia e finanças.
2. Utilize a orquestração sequencial do Agent Framework para que cada departamento coloque
   perguntas de seguimento úteis. Peça ao presidente para preservar os desacordos e enumerar as questões sem resposta.
3. Adicione uma ferramenta de função tipada e só de leitura, como uma consulta fictícia a uma política de cursos.
   Guarde e retome uma conversa e inspecione o respetivo rasto.
4. Avalie pelo menos três propostas, incluindo um orçamento irrealista e um pedido
   que envolva dados sensíveis dos alunos. Mantenha as decisões como recomendações: os agentes não podem
   autorizar despesas nem contactar alunos.

**Desafio adicional:** implemente o fluxo de trabalho da reunião como agente alojado do Foundry, utilizando o
guia de alojamento acima, ou crie um agente de prompts gerido que resuma a reunião.
Documente que código é executado na sua aplicação e qual é executado no Foundry. Remova
os agentes de teste, as conversas armazenadas e os recursos faturáveis não utilizados quando terminar.

## Principais conclusões

- Um agente é um modelo com estado e ferramentas, limitado pelas permissões da sua aplicação.
- Comece com um agente do Agent Framework e o Entra ID; introduza fluxos de trabalho apenas quando necessário.
- Foundry Models fornece implementações; Foundry Agent Service acrescenta capacidades de agentes geridos.
- Guarde o estado de forma intencional, observe as chamadas de ferramentas e avalie a qualidade e a segurança.
- Prefira as APIs atuais de conversas/e Responses para novos agentes do Foundry.

## Continue a aprender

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
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->