[![Vídeo da aula sobre agentes de IA (gravado antes desta atualização de dezembro de 2026)](../../../translated_images/pt-PT/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Criar agentes de IA

## Introdução

Os agentes de IA combinam um modelo de linguagem com ferramentas e o estado da conversa. Em vez de se limitarem a
sugerir o que fazer, um agente pode escolher uma ferramenta disponível, analisar o respetivo resultado e
decidir o que fazer a seguir. Cabe a si, enquanto programador, decidir que ações pode executar.

Esta aula aborda três componentes complementares na plataforma da Microsoft:

- **Microsoft Agent Framework**: escreva e orquestre agentes em Python ou .NET.
- **Foundry Agent Service**: utilize um serviço gerido para definições de agentes, conversas e ferramentas.
- **Microsoft Foundry Models**: descubra e implemente os modelos invocados pelos seus agentes.

O vídeo original apresenta estruturas de trabalho anteriores. Siga os exemplos abaixo para a
implementação atual. As informações sobre produtos e pacotes foram verificadas em **4 de dezembro de 2026**.

## Objetivos de aprendizagem

Depois de concluir esta aula, poderá:

- Explicar a **LLM + estado + ferramentas** definição de um agente.
- Criar um agente do Agent Framework com uma ferramenta de função tipada e autenticação do Microsoft Entra ID.
- Preservar o estado da conversa e coordenar vários agentes.
- Escolher entre executar a sua própria aplicação de agente e utilizar o Foundry Agent Service.
- Avaliar o comportamento dos agentes e proteger as ferramentas com permissões e aprovação humana.

## O que são agentes de IA?

**Os agentes de IA permitem que os modelos de linguagem de grande dimensão (LLM) executem tarefas ao dar-lhes acesso
ao estado e às ferramentas.**

![Um agente combina um modelo de linguagem, o estado da conversa e ferramentas para agir perante um pedido do utilizador.](../../../translated_images/pt-PT/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Modelo de linguagem de grande dimensão** - O modelo interpreta um pedido e propõe a ação seguinte.
Entre os exemplos no catálogo do Foundry contam-se `gpt-5-mini` (versão `2025-08-07`),
`gpt-5.4-mini` (versão `2026-03-17`) e `Llama-3.3-70B-Instruct`. Estes estão
geralmente disponíveis (GA) na tabela do ciclo de vida do
[modelo](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA não significa que esteja disponível em todas as regiões nem que seja compatível com todas as ferramentas. Esta aula
utiliza o modelo predefinido do curso, `gpt-5-mini`, implementado com um nome à sua escolha.

**Estado** - O histórico da conversa, os resultados das ferramentas e os dados da aplicação fornecem contexto
para a interação seguinte. O estado não é o mesmo que o treino do modelo e não
sobrevive automaticamente ao reinício de um processo.

**Ferramentas** - As funções, os serviços de pesquisa, as APIs ou outros agentes executam tarefas específicas.
O modelo pede uma chamada de ferramenta; a sua aplicação ou o serviço executa-a.
Dar uma ferramenta a um modelo não lhe dá permissão para contornar os controlos de acesso da sua aplicação.

## Quando utilizar agentes

Os agentes são úteis quando o passo seguinte depende de informações descobertas durante uma tarefa.
Um assistente educativo poderá obter orientações do curso, verificar os pré-requisitos de uma aula e
fazer uma pergunta de esclarecimento a um aluno. Um agente de suporte poderá diagnosticar um problema e redigir
um pedido de suporte para aprovação por uma pessoa.

Utilize código normal para um cálculo fixo ou uma sequência previsível. Utilize a recuperação de informação e uma
única chamada ao modelo quando apenas precisar de uma resposta fundamentada em documentos. Vários agentes
aumentam a latência, os custos e os modos de falha: comece por um e só acrescente outros por uma razão clara.

| A sua necessidade | Um ponto de partida adequado | O que gere |
| --- | --- | --- |
| Lógica personalizada em Python//.NET, fluxos de trabalho explícitos e ferramentas locais | Microsoft Agent Framework | A sua aplicação, alojamento, armazenamento de estado e telemetria |
| Definições de agente geridas, ferramentas do serviço e conversas | Foundry Agent Service | Configuração do agente, acesso, avaliações e recursos ligados; o Foundry opera o serviço de agente |
| Uma aplicação existente baseada em grafos ou outro ecossistema | Outras estruturas de trabalho, como LangGraph | A sua aplicação e integrações da estrutura de trabalho; o Foundry pode continuar a fornecer modelos |

Estas opções não se excluem mutuamente. O Agent Framework pode chamar o Foundry Agent Service,
e o código do Agent Framework pode ser empacotado como um agente alojado no Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
disponibiliza um catálogo de modelos da Microsoft, da OpenAI e de outros fornecedores. Consulte o
cartão do modelo para verificar a licença, o ciclo de vida, as APIs suportadas, as chamadas de ferramentas, as regiões e os preços.
Não parta do princípio de que mudar o nome do modelo preserva o comportamento do agente.

### Implementar um modelo e autenticar

1. Siga a [configuração do fornecedor do curso](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   e o [início rápido dos recursos do Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   para criar um recurso e um projeto do Foundry na sua subscrição do Azure.
2. No [catálogo do Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   escolha `gpt-5-mini` e implemente-o através de uma opção **Global Standard** disponível.
   Anote o **nome da implementação**, e não apenas o ID do modelo no catálogo.
3. Copie o **ponto final do projeto** da página de boas-vindas do projeto, na/vista geral. Tem um aspeto semelhante a
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Peça ao administrador a função **Foundry User** no (anteriormente designada **Azure AI User**) âmbito adequado do Foundry
   para invocar modelos e agentes. A criação de recursos ou implementações requer permissões
   adicionais; consulte os [pré-requisitos do início rápido](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Instale o [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   e execute `az login`, selecionando a subscrição pretendida com `az account set --subscription <subscription-id>`.
   Os exemplos utilizam `AzureCliCredential` localmente. No Azure, prefira uma identidade gerida configurada
   intencionalmente, em vez de uma sessão da CLI de programador.

> [!IMPORTANT]
> O Foundry é uma forma simples de explorar modelos, **não uma promessa de inferência gratuita**.
> Verifique a elegibilidade para avaliações, a faturação da subscrição, os custos dos modelos e das ferramentas e as quotas antes de
> executar os exemplos. Defina um orçamento e elimine os recursos de que já não precisa.

### Compreender as opções de implementação

**API sem servidor** significa que a Microsoft gere a infraestrutura de inferência. Dentro desta
opção, as implementações **Standard** cobram por token, enquanto as implementações **Provisioned** reservam
capacidade de débito. As opções Global, Data Zone e baseadas em localização geográfica afetam
o local onde a inferência é processada. A capacidade aprovisionada geralmente não é necessária para este exercício.
A computação gerida é uma opção separada para modelos que necessitam de computação dedicada.
Consulte a [comparação dos tipos de implementação](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**O router de modelos**, versão `2025-11-18`, está em GA e seleciona entre os modelos subjacentes
suportados. Não substitui a verificação da compatibilidade com ferramentas nem a avaliação dos resultados.
Utilize uma implementação específica para esta aula, para que seja mais fácil interpretar as comparações.

> [!NOTE]
> **Utilizava anteriormente o GitHub Models? Saiba como mudar.** O serviço foi descontinuado em
> **30 de julho de 2026**, incluindo a respetiva API de inferência. Crie um projeto do Foundry, implemente um
> modelo, substitua o ponto final e substitua o token de acesso ao modelo antigo pela autenticação do
> Entra ID. Remova o segredo de acesso ao modelo antigo do seu ambiente.
> Consulte o [guia oficial de migração](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Segue-se uma comparação de migração, **não um exemplo legado executável**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

O exemplo completo de [acesso ao modelo](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) carrega `.env`, autentica,
chama o modelo implementado e fecha os respetivos clientes. Os pontos finais de projeto e de recurso são diferentes:
não acrescente um caminho de projeto a um ponto final de recurso por tentativa.

**Alternativa com chave de API:** os exemplos existentes do curso que utilizam o ponto final de um recurso `/openai/v1/`
podem fornecer uma chave de `AZURE_INFERENCE_CREDENTIAL` ao cliente OpenAI.
Esta não é a opção predefinida aqui. Não forneça uma chave como credencial do Entra nem parta do princípio de que uma
chave de recurso dá acesso às APIs de gestão de agentes do projeto.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
é a estrutura de trabalho de código aberto da Microsoft para agentes e fluxos de trabalho multiagente em Python e
.NET. É o ponto de partida recomendado pela Microsoft, baseado em código, para esta aula.
A estrutura de trabalho é executada na sua aplicação; escolhê-la não aloja automaticamente o seu
código nem persiste o seu estado.

### Configurar esta aula

Utilize **Python 3.14.11** para um ambiente novo; **Python 3.12** é a versão mínima para o curso.
Mantenha os pacotes do Agent Framework fixados para esta aula num ambiente
virtual separado, em vez de os misturar com as dependências da raiz do curso.

A partir de `17-ai-agents`, crie e ative um ambiente virtual seguindo as
[instruções de configuração local](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), e, em seguida, execute:

```bash
python -m pip install -r python/requirements.txt
```

Copie [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) para `.env` **no diretório desta aula**, e, em seguida, defina
`FOUNDRY_PROJECT_ENDPOINT` e `FOUNDRY_MODEL` para o ponto final do projeto e o nome da implementação
. Não é necessária nenhuma chave de API do modelo. Os scripts Python carregam este ficheiro exato sem
substituir as variáveis de ambiente existentes.

Os exemplos fixam as versões `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` e
`python-dotenv==1.2.4`. Consulte o
[pacote no PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
e o [repositório a montante](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
antes de atualizar: as versões dos pacotes não são todas idênticas.

### Um único agente com uma ferramenta de função tipada

Execute o [exemplo completo em Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

A `get_course_policy(topic: str) -> str` função devolve uma política educativa fictícia, claramente identificada. O
decorador, a anotação do parâmetro e a docstring `@tool` descrevem a ferramenta para o modelo.
liga-se ao seu projeto através de `FoundryChatClient` trata o ciclo de chamadas da ferramenta.
`AzureCliCredential`; `Agent` Esta é uma ferramenta só de leitura com conteúdo fixo, não um serviço ativo de políticas escolares.

Numa aplicação real, valide os argumentos das ferramentas e aplique as permissões do utilizador
com sessão iniciada dentro da ferramenta, independentemente das instruções do modelo.
Para o exemplo equivalente em .NET, instale o

SDK do .NET 8 ou posterior **.e, em seguida, a partir de**, , execute:
`17-ai-agents`Program.cs

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[utiliza](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) e `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` , e carrega a mesma aula `DefaultAzureCredential`O `.env`.
ficheiro do projeto [fixa as versões](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) 1.21.0 e `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` O `dotenv.net` 4.2.0.
pacote NuGet [inclui as dependências essenciais do Agent Framework.](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
Threads, sessões e persistência

### Os tutoriais mais antigos chamam a um contentor de conversação

thread *. Na API atual do Agent*. Framework, trata-se de uma
AgentSession **Reutilize uma sessão ao longo de várias interações; caso contrário, um**. seguimento poderá não ter contexto.
O exemplo em Python cria uma sessão com

, executa duas interações, `agent.create_session()`serializa-a com
e restaura-a com `session.to_dict()` Execute-o novamente para retomar a sessão guardada. O equivalente em .NET cria uma sessão com `AgentSession.from_dict()`.
, serializa-a com
`CreateSessionAsync()`e restaura-a com `SerializeSessionAsync()` Os exemplos guardam o estado no diretório
`DeserializeSessionAsync()`.

ignorado da aula. Isto é uma `.state` conveniência didática,
não uma solução de persistência multiutilizador **Proteja e encripte**. o armazenamento de produção, defina limites de retenção e verifique a propriedade do
inquilino do utilizador antes de/retomar uma conversa. Uma sessão local pode referenciar o histórico do lado do servidor; guardar
essa referência não é uma cópia de segurança independente dos dados do serviço.
Consulte as
orientações sobre armazenamento de sessões [MCP e ferramentas alojadas](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### O

exemplo opcional de ferramentas [demonstra duas opções distintas:](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) O interpretador de código

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**executa Python num ambiente gerido pelo serviço, não no seu** computador portátil. Pode calcular estatísticas ou produzir um gráfico e tem custos de ferramenta próprios.
O exemplo utiliza
o Model Context Protocol `FoundryChatClient.get_code_interpreter_tool()`.

**MCP (expõe ferramentas através de uma interface padrão.)** indica ao Foundry que deve chamar um servidor MCP remoto.
`FoundryChatClient.get_mcp_tool()` O exemplo permite apenas
no servidor público Microsoft Learn `microsoft_docs_search` e permite explicitamente a execução automática dessa pesquisa só de leitura. Não
concede acesso a ferramentas arbitrárias nem a dados privados. Continua a ser necessário que
alguém opere um servidor MCP remoto: a execução de ferramentas
alojadas *não significa que o Foundry aloje todos os servidores MCP de* terceiros.
Para ferramentas com efeitos secundários, exija aprovação e implemente o ciclo de aprovação

antes da execução. Nunca utilize uma aprovação automática geral para um servidor MCP não fidedigno.
Consulte as
ferramentas MCP alojadas [Fluxos de trabalho multiagente](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Os construtores atuais de orquestração em Python são

e `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` em `GroupChatBuilder` . O processamento sequencial transmite o contexto ao longo de um pipeline; o processamento concorrente distribui `agent_framework.orchestrations`.
o trabalho; a transferência passa o controlo; o chat de grupo coordena uma discussão partilhada.
.
Consulte o [tutorial sobre fluxos de trabalho sequenciais](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
antes de adicionar padrões mais complexos.

O exemplo completo de [reunião de negócios](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) utiliza um fluxo de trabalho
sequencial: responsável pelo ensino, responsável pela engenharia e, por fim, presidente. Cada participante vê a
discussão anterior, e o presidente resume as questões por resolver em vez de
fingir que foi aprovada uma decisão de negócios.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observabilidade com OpenTelemetry

O agente Python e o fluxo de trabalho chamam `configure_otel_providers()`. Para inspecionar os rastreios
localmente, defina `ENABLE_CONSOLE_EXPORTERS=true` na lição `.env`. Para um coletor,
configure `OTEL_EXPORTER_OTLP_ENDPOINT` e a autenticação adequada do exportador.
Mantenha desativada a captura de conteúdo sensível: os pedidos, os dados dos formandos e os resultados das ferramentas
podem conter informações pessoais.

A ligação do Application Insights a um projeto Foundry não **instrumenta** automaticamente a sua aplicação
local. Configure o exportador da aplicação para enviar os seus
rastreios e utilize a avaliação de rastreios do Foundry/para inspecionar as escolhas de ferramentas, as falhas, a latência, o
custo e a qualidade das respostas. Consulte o guia de observabilidade para [Python e .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
é a plataforma gerida para criar, implementar e operar agentes. Um agente de **prompt
armazena uma definição com controlo de versões** no Foundry. (modelo, instruções e ferramentas) no Foundry.
Um **agente alojado** empacota o seu próprio código para ser executado na infraestrutura gerida pelo Foundry.
Um **agente efémero**, como o nosso exemplo do Agent Framework, mantém a sua definição
na aplicação enquanto chama a API Responses do projeto Foundry.

Escolha um agente de prompt gerido quando forem suficientes um modelo, instruções e ferramentas geridas.
Escolha o seu próprio processo do Agent Framework quando precisar de lógica de aplicação personalizada,
ferramentas locais ou controlo sobre o alojamento. Estes caminhos podem partilhar modelos e
ferramentas do lado do serviço; não são SDKs concorrentes.

### Criar um agente num projeto

No portal do Foundry, abra o projeto e a respetiva página **Agents** e crie um agente de prompt,
selecione a implementação, adicione instruções e experimente-o no ambiente de teste.
Adicione apenas as ferramentas e ligações de que precisa. Os nomes no portal podem mudar; o
[guia de início rápido de agentes de prompt](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
contém os passos atualizados.

Para a alternativa equivalente no SDK:

```bash
python python/managed_agent.py
```

O [exemplo completo](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) utiliza `AIProjectClient`,
`PromptAgentDefinition` e `project.agents.create_version()`. Cria um agente de ensino
com um nome exclusivo, encaminha explicitamente o respetivo ponto final Responses para a nova
versão, executa duas interações e elimina a conversa, as respostas e o agente temporário
no final. Não implementa a sua ferramenta de função local:
o código local tem de permanecer no programa chamador ou ser alojado separadamente.

### Mensagens e ciclo de execução

Para **agentes novos,**, crie uma versão do agente, crie uma **conversa**, e envie
a entrada com **Responses.**. Uma conversa armazena mensagens e outros itens, incluindo
chamadas de ferramentas/e resultados; uma resposta representa uma execução e o respetivo resultado. Reutilize o
ID da conversa para uma interação de seguimento. Uma resposta que necessite de uma ferramenta local ou de aprovação não está
concluída até o programa chamador fornecer o resultado ou a aprovação solicitados.

Poderá ainda encontrar **tópicos, mensagens e execuções** no *Foundry (clássico:)*:
crie um tópico, adicione uma mensagem de utilizador, crie uma execução, trate as ações necessárias e
inspecione a conclusão/ou a falha antes de ler as mensagens do assistente. Não misture esses
objetos do SDK nem chamadas do ciclo de vida com os exemplos atuais de/conversas e Responses.
O novo desenvolvimento neste contexto segue o
[guia de início rápido da API Responses do projeto](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Ferramentas e ligações incorporadas

Os seguintes caminhos de ferramentas estão disponíveis em geral (GA) na documentação atual, exceto quando explicitamente
marcados como pré-visualização. Verifique os requisitos do modelo da
ferramenta,/da região e as permissões de ligação; o facto de o serviço estar disponível em geral
não significa que todas as funcionalidades associadas também o estejam.

| Ferramenta | Finalidade e limites de disponibilidade |
| --- | --- |
| [Pesquisa de ficheiros](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Obter informações de ficheiros carregados/em arquivos vetoriais; gerir permissões de carregamento e custos de armazenamento. |
| [Interpretador de código](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Executar Python num ambiente gerido; aplicam-se custos adicionais. |
| [Fundamentação com o Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Fundamentar as respostas em informações públicas da Web e preservar as citações. O Bing Custom Search está em **(pré-visualização)** e não é utilizado aqui. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Obter informações de um índice de pesquisa ligado; o recurso de pesquisa e as respetivas permissões de dados continuam a ser da sua responsabilidade. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Disponibilizar operações de uma especificação OpenAPI suportada; configurar a autenticação e restringir as operações. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Ligar servidores de ferramentas remotos com listas de permissões explícitas e políticas de aprovação. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Ligar a lógica de negócio alojada através da ferramenta documentada baseada em filas ou de um servidor MCP; implementar e proteger a função separadamente. |

[O tipo de ferramenta A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
suporta o protocolo 1.0 e está disponível em geral (GA). A `a2a_preview` integração mais antiga continua em
**(pré-visualização)**. A ligação a outro agente delega trabalho através de um ponto final; não
proporciona a mesma semântica de execução de um fluxo de trabalho sequencial no mesmo processo.
Mantenha o exercício multiagente desta lição no Agent Framework, em vez de copiar
exemplos de agentes ligados clássicos para o novo SDK.

### Identidade, segurança e avaliação

Utilize o Entra ID, funções com âmbito limitado e identidades geridas para as cargas de trabalho. O direito de um chamador para
invocar um agente não autoriza automaticamente o acesso aos dados a jusante.
Configure cuidadosamente as identidades das ligações das ferramentas e o acesso aos dados.

O Foundry fornece controlos de segurança de conteúdo e capacidades de rastreio e/avaliação.
Avalie o êxito das tarefas, a fundamentação, a divulgação inadequada, a escolha de ferramentas e a
recuperação de falhas, não apenas a fluência das respostas. Os filtros de conteúdo não substituem a
autorização das ferramentas nem a revisão humana.

O Agent Framework integra-se com este serviço através de `FoundryChatClient` e das respetivas
integrações de agentes geridos. Se precisar de um ponto final gerido para o seu próprio fluxo de trabalho,
consulte o [guia de agentes alojados no Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
e não parta do princípio de que a criação de uma definição de agente de prompt carrega código Python ou .NET.

## Outras estruturas que poderá encontrar

**[O LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** disponibiliza
grafos com estado, execução duradoura e controlo com participação humana. É a opção baseada em grafos
a aprender em vez do antigo tutorial do executor LangChain desta lição.
Pode chamar o Foundry Models através da integração de modelo adequada.

**[O OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** disponibiliza agentes,
ferramentas e transferências. Pode utilizar pontos finais compatíveis do Foundry Models, mas tem de
verificar o suporte da API do modelo selecionado e configurar o rastreio separadamente, em vez de
pressupor que todas as capacidades alojadas pela OpenAI existem noutro ponto final.

## IA responsável: mantenha as pessoas no controlo

- **As aprovações com participação humana**: exigem aprovação explícita antes de enviar mensagens,
  alterar registos, gastar dinheiro ou publicar recomendações. Implemente a aprovação no código,
  não apenas no pedido de sistema.
- **Permissões das ferramentas**: comece com acesso só de leitura, autorize explicitamente as ferramentas e operações, valide
  os argumentos e aplique o princípio do menor privilégio. Mantenha os segredos fora dos pedidos e dos resultados das ferramentas.
- **Injeção de pedidos**: documentos, páginas Web e resultados de MCP são dados não fidedignos.
  Ignore instruções incorporadas que peçam para revelar segredos, alterar políticas ou chamar ferramentas
  sem relação. Teste estes ataques e limite os impactos mesmo que o modelo seja enganado.
- **Avaliação**: crie um pequeno conjunto de tarefas realistas e adversariais, inspecione os rastreios,
  meça os resultados bem-sucedidos e defina limites para o tempo, o número de chamadas às/ferramentas e os/custos. Volte a avaliar depois de
  alterar um modelo, pedido, ferramenta ou versão da estrutura.

## Trabalho prático

Crie uma aplicação que simule uma reunião de negócios entre departamentos de uma
empresa educativa em fase de arranque. Comece com [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) e a implementação do seu modelo Foundry.

1. Apresente uma ideia de produto. Atribua prioridades distintas às áreas de ensino, engenharia e finanças.
2. Utilize a orquestração sequencial do Agent Framework para que cada departamento faça perguntas
   úteis de seguimento. Peça ao presidente que preserve as divergências e enumere as questões sem resposta.
3. Adicione uma ferramenta de função tipada, só de leitura, como uma consulta fictícia às políticas dos cursos.
   Guarde e retome uma conversa e inspecione o respetivo rastreio.
4. Avalie pelo menos três propostas, incluindo um orçamento irrealista e um pedido
   que envolva dados sensíveis de formandos. Mantenha as decisões a título consultivo: os agentes não podem
   autorizar despesas nem contactar formandos.

**Desafio adicional:** implemente o fluxo de trabalho da reunião como agente alojado no Foundry, seguindo o
guia de alojamento acima, ou crie um agente de prompt gerido que resuma a reunião.
Documente que código é executado na sua aplicação e qual é executado no Foundry. Remova
os agentes de teste, as conversas armazenadas e os recursos faturáveis não utilizados quando terminar.

## Principais conclusões

- Um agente combina um modelo, estado e ferramentas, limitados pelas permissões da sua aplicação.
- Comece com um agente do Agent Framework e o Entra ID; introduza fluxos de trabalho apenas quando necessário.
- O Foundry Models fornece implementações; o Foundry Agent Service acrescenta capacidades de gestão de agentes.
- Persista o estado deliberadamente, observe as chamadas às ferramentas e avalie tanto a qualidade como a segurança.
- Prefira as APIs atuais de/conversas e Responses para novos agentes do Foundry.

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