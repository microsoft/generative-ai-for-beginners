# Escolher e configurar um fornecedor de LLM 🔑

As atribuições **podem** também ser configuradas para funcionar com uma ou mais implementações de Modelos de Linguagem de Grande Escala (LLM) através de um fornecedor de serviços suportado, como OpenAI, Azure ou Hugging Face. Estes disponibilizam um _ponto final alojado_ (API) a que podemos aceder programaticamente com as credenciais adequadas (chave API ou token). Neste curso, abordamos estes fornecedores:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) com diversos modelos, incluindo a série GPT principal.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) para modelos OpenAI com foco na preparação para uso empresarial
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) para modelos da OpenAI, Meta, Mistral, Cohere, Microsoft e outros, com autenticação Microsoft Entra ID ou por chave API do recurso, conforme suportado pelo ponto final
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) para modelos de código aberto e servidores de inferência
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ou [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) para inferência no dispositivo após as transferências iniciais, com verificações de suporte do/ambiente de execução do modelo

**Terá de usar as suas próprias contas para estes exercícios**. As atribuições são opcionais, pelo que pode optar por configurar um, todos ou nenhum dos fornecedores, consoante os seus interesses. Algumas indicações para se registar:

| Registo | Custo | Chave API | Playground | Comentários |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Preços](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Baseado em projetos](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Sem código, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Vários modelos disponíveis |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Preços](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Início rápido do SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Início rápido do Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [É necessário solicitar acesso com antecedência](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Preços](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Configuração do projeto](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | É necessária uma subscrição do Azure; verifique os custos de/ferramentas, a elegibilidade para avaliações e as quotas do modelo |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Preços](https://huggingface.co/pricing) | [Tokens de acesso](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [O Hugging Chat tem modelos limitados](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Executa-se no seu dispositivo; requer/armazenamento de hardware | Não é necessário | [CLI local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Pré-visualização; inferência offline após transferências, sem paridade com a API na nuvem |
| | | | | |

Siga as instruções abaixo para _configurar_ este repositório para utilização com diferentes fornecedores. As atribuições que exigem um fornecedor específico terão uma destas etiquetas no nome do ficheiro:

- `aoai` - requer ponto final e chave do Azure OpenAI
- `oai` - requer ponto final e chave da OpenAI
- `hf` - requer token do Hugging Face
- `githubmodels` - prefixo de nome de ficheiro legado; estes exemplos usam Microsoft Foundry Models. A maioria requer uma chave; o script autónomo de receita Python da Lição 06 também suporta Entra ID.

Pode configurar um, nenhum ou todos os fornecedores. As atribuições relacionadas simplesmente apresentarão um erro se faltarem credenciais.

## Revisão do ciclo de vida dos modelos

Antes de implementar, verifique se o modelo escolhido continuará disponível durante o período de que necessita. **A descontinuação** pode impedir novos alunos de implementar um modelo, mesmo que as implementações existentes continuem a funcionar; a **retirada** interrompe a inferência. Esta revisão foi verificada em **11 de dezembro de 2026** para um período de aprendizagem que termina em **11 de junho de 2027**.

As opções abaixo baseiam-se em informações publicadas atualmente, não numa promessa de que os fornecedores não farão novos anúncios. O Azure e a OpenAI direta têm calendários diferentes. Verifique a **versão**, serviço de alojamento, região e tipo de implementação (a forma como o Azure disponibiliza o seu modelo e lhe cobra a utilização), em vez de confiar apenas no nome do modelo.

| Caminho de exemplo | Opção ou limitação existente | Resultado da revisão |
| --- | --- | --- |
| Azure/Foundry text, Responses API | `gpt-6-luna`, versão `2026-09-22` | **Período do ciclo de vida suportado pela política normal; as verificações limitadas de texto em produção foram aprovadas.** O lançamento GA verificado em **22 de setembro de 2026** e a política de doze meses do Azure dão um **limite de descontinuação calculado com base na política de 22 de setembro de 2027**. Separadamente, a retirada programada está marcada para **11 de março de 2028**, confirmada pelo calendário e pela Models API. Ambas as datas são posteriores à data-limite da revisão; as datas do ciclo de vida não validam um laboratório completo. Consulte abaixo o âmbito dos testes rápidos. |
| Exercícios de temperatura, lições 04/06 | `gpt-6-luna` a Completions de Chat | Defina `reasoning_effort="none"` e utilize `max_completion_tokens`. Os controlos de amostragem continuam a fazer parte do exercício; esta não é uma regra geral para todos os modelos de raciocínio. |
| Texto da OpenAI direta, Responses API | `gpt-6-luna` | Ativo, sem encerramento anunciado no calendário verificado; isto, por si só, **não certifica seis meses sem descontinuação**. A OpenAI direta `gpt-5-mini` encerra em **11 de dezembro de 2026**, ao contrário do calendário do Azure. |
| Incorporações do Azure, incluindo a lição 20 | `text-embedding-3-small`, versão `1` | Atualmente GA; retirada programada em **9 de fevereiro de 2028** suporta o período de inferência das subscrições que implementem o modelo enquanto elegíveis. **A disponibilidade para novas subscrições durante todo o período de aprendizagem continua por verificar.** Uma data de retirada alargada não prolonga o acesso de novos clientes. Utilize uma implementação e dimensões correspondentes para documentos e consultas; recrie todos os vetores e índices armazenados quando mudar de modelo. |
| Geração de imagens, lição 09 | Python/TypeScript: `gpt-image-2.5-flare` através da API Images v1 | **Bloqueado para o período estrito do ciclo de vida; apenas é possível migrar offline.** O calendário do Azure indica a versão `2026-09-09` e a retirada em **9 de setembro de 2027**, enquanto a referência da API indica o instantâneo `2026-09-08`; estes não são equivalentes. Não foi encontrada nenhuma entrada Flare no catálogo regional do recurso verificado. A OpenAI direta indica o instantâneo `gpt-image-2.5-flare-2026-09-08` sem encerramento anunciado, mas os modelos de imagem têm apenas um aviso mínimo de retirada de três meses. O caminho do SDK .NET continua por validar. |
| Formação SFT, lição 18 | Existente `gpt-4.1-mini` exercício | **Bloqueado.** A afinação fina de autosserviço da OpenAI direta encerra em **15 de dezembro de 2026**. O Azure indica que a retirada da formação não ocorrerá antes de **14 de abril de 2027** (para clientes existentes) e a retirada das implementações afinadas ocorrerá em **14 de outubro de 2027**; são garantias diferentes. Um modelo apenas de inferência não substitui um modelo SFT. |
| Geração Mistral, lição 20 | Exercícios existentes com Mistral Small/e Large | **Bloqueado.** `mistral-small-2503` está descontinuado e será retirado em **15 de fevereiro de 2027**. `Mistral-Large-3` está em pré-visualização, sem data de retirada publicada. A substituição Small sugerida utiliza computação gerida e não é uma substituição direta verificada. |
| Inferência alojada da Meta, lição 21 | Ofertas existentes de Llama 3.3/4 | **Bloqueado.** Estas ofertas alojadas serão retiradas em **3 de fevereiro de 2027**. Substituir a Meta por outro editor alteraria o objetivo da lição. |
| Outros exemplos de catálogos alojados | Família Phi-4; incorporações Cohere v3 | **Não são alternativas para este período.** As ofertas Phi-4 alojadas serão retiradas em **17 de janeiro de 2027**; As ofertas de incorporação Cohere v3 serão retiradas em **15 de fevereiro de 2027**. Estas datas não se aplicam a pesos transferidos localmente. |
| Modelos transferidos/tokenizadores, lição 19 e componentes locais da lição 20/21 | Ficheiros de pesos e de tokenizador locais | A retirada de uma oferta alojada não **retira** estas transferências. Verifique separadamente a licença, o hardware e o ambiente de execução local; a disponibilidade contínua para transferência não está certificada aqui. |
| Diagnóstico do Foundry Local, lição 19 | CLI `0.14.0`, em cache `Phi-4-mini-instruct-generic-cpu:5` | A CLI e os pedidos de texto do SDK OpenAI devolveram respostas não vazias. **A aprovação de suporte por seis meses continua bloqueada:** A/API REST da CLI está em pré-visualização e a documentação permite alterações incompatíveis sem aviso. Isto comprova o funcionamento atual do caminho de texto, não constitui uma promessa relativa ao ciclo de vida nem valida a lição completa. |

Para comparação, o Azure `gpt-5-mini` versão `2025-08-07` está atualmente GA, com
retirada da inferência programada para **13 de julho de 2027**. Essa data é posterior à data-limite,
mas não determina quando começa a descontinuação para novos clientes. A OpenAI direta
anunciou a descontinuação de `gpt-5-mini` / `gpt-5-mini-2025-08-07` em **11 de junho de 2026**
e indica o encerramento em **11 de dezembro de 2026**. Nenhum dos calendários pode ser substituído
pelo outro. Os modelos de uso geral ativos da OpenAI têm um aviso mínimo de retirada de seis meses, sujeito a exceções de segurança e
conformidade; isto não é uma promessa/de que não será anunciada nenhuma descontinuação.
A verificação inicial, em modo só de leitura, não encontrou implementações de modelos. Após aprovação separada,

7 pedidos de texto e 4 pedidos de incorporação foram aprovados
**em verificações limitadas em produção, utilizando implementações temporárias do** Azure
e `gpt-6-luna` A `text-embedding-3-small` verificação rápida **é um** teste pequeno e limitado no tempo de comportamentos selecionados, não a execução completa de uma lição. Ambas as
implementações temporárias foram eliminadas após os testes.
Estas verificações abrangeram a receita da Lição 06 sem chave, auxiliares selecionados da Lição 04, a comparação de incorporações da Lição 08 e pequenas sondagens à API de funções de chat.

Não
validam todos os caminhos de um exemplo, blocos de notas completos, exemplos TypeScript/nem o curso completo. As verificações dos auxiliares dos blocos de notas utilizaram um cliente Entra ID
fornecido pelo executor de testes, e não as respetivas células de configuração baseadas em chave. As configurações baseadas em chave **continuam a ser incompatíveis com recursos nos quais as chaves API estão desativadas, salvo se forem adaptadas separadamente. Ao partilhar** resultados, mantenha privados os dados reais da conta, do recurso e do ponto final.
Utilize em conjunto o
calendário de retirada do Foundry
e a
política do ciclo de vida
, bem como as

descontinuações da OpenAI direta [. A política padrão do Azure inicia a descontinuação aos 12 meses e a retirada aos 18 meses, com exceções específicas de cada editor. Não calcule uma data exata de descontinuação a partir da cadeia da versão do modelo nem suponha que uma data de retirada alargada prolonga o acesso de novos clientes.](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [Para o Azure Luna, o](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)anúncio oficial do lançamento GA [estabelece,](https://developers.openai.com/api/docs/deprecations) independentemente da cadeia da versão,

22 de setembro de 2026 [. Ao acrescentar os doze meses da política, obtém-se](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) 22 de setembro de 2027 **. Este é um limite calculado com base na política, não uma data de descontinuação específica do modelo publicada separadamente. Mantenha separada a data de retirada programada de** 11 de março de 2028 **. Os compromissos da política normal são evidências de planeamento suficientes para esta revisão; não eliminam os limites de capacidade regionais nem as retiradas excecionais motivadas por segurança.**. O Azure define um cliente existente ao nível da **subscrição e da versão exata do modelo: essa subscrição tem de ter implementado a versão anteriormente. Uma nova subscrição no mesmo inquilino não herda o acesso. Isto é importante para as incorporações: implementar a versão atualmente elegível permite a utilização contínua até à retirada programada, mas não determina quando uma futura subscrição de um aluno poderá implementá-la pela primeira vez.** Verifique a sua implementação

Inspecione **e o SKU de cada implementação na** Models API

• **. O**: mapeamento da API da política completa do ciclo de vida `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` define explicitamente `deprecationDate` como GA, [como descontinuado, mas ainda disponível para clientes existentes, e](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst)como retirado. Leia em conjunto o estado e as datas: [é o limite da retirada da inferência, não o início da descontinuação para novos clientes. Compare com o calendário atual e distinga as datas publicadas, os limites calculados com base na política e as datas por determinar.](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) Verifique o pedido `GenerallyAvailable` Confirme o suporte de Responses `Deprecating` aos parâmetros de raciocínio e amostragem `Deprecated` e as `deprecation.inference` orientações de migração para GPT-6
• **. Os nossos exemplos curtos, com limite de tokens, desativam o raciocínio para que o orçamento reduzido possa produzir texto visível. Não substitua**: por [Experimente um exemplo pequeno](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [Teste pedidos representativos, chamadas de funções, incorporações e resultados de imagens na sua própria implementação antes de executar uma lição completa. Os testes de sintaxe local ou de pedidos simulados não comprovam a disponibilidade do serviço, a qualidade das respostas nem os custos. O](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)cartão do modelo GPT-6 Luna [descreve-o como uma opção eficiente em termos de custo; verifique os preços e as quotas efetivos do seu fornecedor.](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra)Mantenha a configuração privada `max_tokens` Coloque as chaves e os pontos finais reais apenas no seu `max_output_tokens`.
• **ignorado**: . Partilhe marcadores de posição no código-fonte, nas capturas de ecrã e nos resultados dos blocos de notas. Volte a verificar as datas do ciclo de vida antes de cada execução do curso e acompanhe os avisos do fornecedor. [Crie](https://developers.openai.com/api/docs/models/gpt-6-luna) ficheiro
• **Inspecione**: e cada SKU de implementação na `.env`Models API

## Crie `.env` ficheiro

Partimos do princípio de que já leu as orientações acima, se registou junto do fornecedor relevante e obteve as credenciais de autenticação necessárias (API_KEY ou o token). No caso do Azure OpenAI, partimos também do princípio de que tem uma implementação válida de um Azure OpenAI Service (endpoint) com, pelo menos, um modelo GPT implementado para a conclusão de conversas.

O passo seguinte é configurar as **variáveis de ambiente locais** da seguinte forma:

1. Procure na pasta raiz um ficheiro `.env.copy` que deverá ter um conteúdo semelhante a este:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Copie esse ficheiro para `.env` utilizando o comando abaixo. Este ficheiro é _ignorado pelo git_, para manter os segredos seguros.

   ```bash
   cp .env.copy .env
   ```

3. Preencha os valores (substituindo os marcadores de posição do lado direito de `=`) conforme descrito na secção seguinte.

4. (Opção) Se utilizar o GitHub Codespaces, pode guardar as variáveis de ambiente como _segredos do Codespaces_ associados a este repositório. Nesse caso, não será necessário configurar um ficheiro .env local. **No entanto, tenha em atenção que esta opção só funciona se utilizar o GitHub Codespaces.** Se utilizar o Docker Desktop, continuará a ter de configurar o ficheiro .env.

## Preencher o `.env` ficheiro

Vejamos rapidamente os nomes das variáveis para perceber o que representam:

| Variável  | Descrição  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Este é o token de acesso do utilizador que configurou no seu perfil |
| OPENAI_API_KEY | Esta é a chave de autorização para utilizar o serviço em endpoints que não sejam do Azure OpenAI |
| OPENAI_IMAGE_MODEL | Substituição opcional do instantâneo de imagem para o script OpenAI direto; reveja o respetivo ciclo de vida separadamente do Azure |
| AZURE_OPENAI_API_KEY | Esta é a chave de autorização para utilizar esse serviço |
| AZURE_OPENAI_ENDPOINT | Este é o endpoint implementado de um recurso Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Este é o endpoint de implementação do modelo de _geração de texto_ Este é o endpoint de implementação do modelo de geração de texto |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Este é o endpoint de implementação do modelo de _incorporações de texto_ Este é o endpoint de implementação do modelo de incorporações de texto |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Este é o nome separado da implementação de _geração de imagens_ utilizado na lição 09 |
| AZURE_INFERENCE_ENDPOINT | Este é o endpoint base do seu recurso Microsoft Foundry (por exemplo, `https://<resource-name>.services.ai.azure.com`), utilizado para os modelos Microsoft Foundry. Os exemplos acrescentam `/openai/v1/` ao mesmo |
| AZURE_INFERENCE_CREDENTIAL | Chave de API do recurso para os exemplos Microsoft Foundry que utilizam uma chave, apenas quando permitido |
| AZURE_INFERENCE_AUTH | Apenas o exemplo Python autónomo da Lição 06 lê esta opção facultativa: `key` (predefinição) ou `entra`. Não altera outros notebooks nem aplicações. |
| AZURE_INFERENCE_CHAT_MODEL | Nome da implementação para os exercícios de temperatura e o script de receitas autónomo da Lição 06 que utiliza `gpt-6-luna` com o raciocínio desativado |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Nome da implementação para as incorporações da lição 20; utilize o mesmo modelo para documentos e consultas |
| | |

Nota: as variáveis de implementação do Azure OpenAI mantêm separados os modelos de texto, incorporações e imagens. Ao configurá-las, siga as orientações de cada tarefa relativas ao modelo e ao ciclo de vida; uma implementação de texto não consegue gerar imagens.

## Configurar o Azure OpenAI: a partir do Portal

> **Nota:** O Azure OpenAI Service faz agora parte do [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Os recursos e as implementações continuam visíveis no Portal do Azure, mas a gestão diária dos modelos (das implementações, do playground e da monitorização) é agora feita no portal Foundry, em vez do antigo «Azure OpenAI Studio» autónomo.

Os valores da chave e do endpoint do Azure OpenAI encontram-se no [Portal do Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) por isso, comecemos por aí.

1. Aceda ao [Portal do Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Clique na opção **Chaves e Endpoint** na barra lateral (à esquerda).
1. Clique em **Mostrar chaves** — deverá ver o seguinte: KEY 1, KEY 2 e Endpoint.
1. Utilize o valor KEY 1 para AZURE_OPENAI_API_KEY
1. Utilize o valor Endpoint para AZURE_OPENAI_ENDPOINT

Em seguida, precisamos dos endpoints dos modelos específicos que implementámos.

1. Clique na opção **Implementações de modelos** na barra lateral (do menu à esquerda) do recurso Azure OpenAI.
1. Na página de destino, clique em **Aceder ao portal Microsoft Foundry** (ou **Gerir implementações**, consoante o tipo de recurso)

Isto levará ao portal Microsoft Foundry, onde encontraremos os restantes valores, conforme descrito abaixo.

## Configurar o Azure OpenAI: a partir do portal Microsoft Foundry

1. Aceda ao [portal Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **a partir do seu recurso** conforme descrito acima.
1. Clique no separador **Implementações** do (menu lateral à esquerda) para ver os modelos atualmente implementados.
1. Se o modelo pretendido ainda não estiver implementado, utilize **Implementar modelo** para o implementar a partir do [catálogo de modelos](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Precisará de um modelo de _geração de texto_ — utilize **gpt-6-luna**, na versão **2026-09-22**, depois de concluir as verificações do ciclo de vida acima.
1. Precisará de um modelo de _incorporações de texto_ — recomendamos **text-embedding-3-small**

Atualize agora as variáveis de ambiente para refletirem o _nome da implementação_ utilizada. Normalmente, será igual ao nome do modelo, a menos que o tenha alterado explicitamente. Por exemplo, poderá ter:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Não se esqueça de guardar o ficheiro .env quando terminar**. Pode agora sair do ficheiro e voltar às instruções para executar o notebook.

## Configurar o OpenAI: a partir do perfil

A sua chave de API do OpenAI encontra-se na sua [conta OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Se ainda não tiver uma conta, pode registar-se e criar uma chave de API. Depois de obter a chave, pode utilizá-la para preencher a `OPENAI_API_KEY` variável no `.env` ficheiro.

## Configurar o Hugging Face: a partir do perfil

O seu token do Hugging Face encontra-se no perfil, em [Tokens de acesso](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Não os publique nem partilhe. Em vez disso, crie um novo token para este projeto e copie-o para o `.env` ficheiro, na `HUGGING_FACE_API_KEY` variável. _Nota:_ Tecnicamente, não se trata de uma chave de API, mas é utilizada para autenticação, pelo que mantemos esta convenção de nomenclatura por consistência.

## Configurar os modelos Microsoft Foundry: a partir do Portal

> **Nota:** O Microsoft Foundry Models disponibiliza um catálogo de modelos de vários fornecedores. A utilização não é necessariamente gratuita: verifique a faturação da subscrição, os preços dos modelos e as quotas. Os exemplos existentes do curso utilizam o SDK OpenAI padrão através do `/openai/v1/` endpoint de um recurso.

1. Aceda ao [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) e crie (ou abra) um projeto Foundry.
1. Explore o [catálogo de modelos](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) e implemente a `gpt-6-luna` versão `2026-09-22` numa região e num tipo de implementação suportados.
1. Copie o **URL base do recurso** para `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, sem `/models` nem `/api/projects/...`.
1. Para um exemplo que utilize uma chave, obtenha a chave do recurso apenas se a sua organização permitir a autenticação local por/chave e defina `AZURE_INFERENCE_CREDENTIAL`. Se as chaves estiverem desativadas, utilize o exemplo sem chave abaixo em vez de alterar as definições de segurança do recurso. Os exemplos acrescentam `/openai/v1/`; cada modelo continua a precisar da sua própria implementação e de uma verificação de compatibilidade.

### Lição 06: geração de texto sem chave

O [exemplo autónomo de receitas](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
suporta o **Microsoft Entra ID**, que utiliza a sua identidade autenticada em vez de uma
chave de modelo guardada. Assim, o exercício de receitas continua a funcionar num recurso em que as chaves
estão desativadas. Outros `githubmodels-*` exemplos continuam a exigir as chaves documentadas;
esta opção não os migra automaticamente.

Utilize uma identidade com permissão para invocar o modelo, como a função **Cognitive Services
OpenAI User** no âmbito adequado do recurso, e siga o
[exemplo de pedido sem chave](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Inicie sessão com `az login` se necessário, e selecione a sua subscrição. Um administrador
terá de resolver quaisquer problemas de acesso; este exemplo não cria funções, recursos nem
implementações.

No ficheiro ignorado pelo repositório `.env`, defina:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

O primeiro valor seleciona o método de autenticação. O segundo é o endereço do recurso, não
o endereço do projeto. O terceiro é o nome de uma **implementação existente**, que pode ser diferente
do nome do modelo no catálogo. `AZURE_INFERENCE_CREDENTIAL` é ignorado no modo Entra.

Crie o ambiente Python separado da Lição 06, conforme descrito no guia de configuração local
e, em seguida, execute estes comandos a partir da raiz do repositório:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

O exemplo utiliza `AzureCliCredential` e um fornecedor de tokens renováveis para o âmbito
`https://cognitiveservices.azure.com/.default` . Faz um pedido Responses faturável, com um limite de saída definido. Mantenha a predefinição que utiliza uma chave
quando utilizar uma configuração existente com chave permitida. As opções de autenticação inválidas falham
explicitamente, em vez de recorrerem a outra identidade.
Lição 17: configuração de agentes sem chave

### Lição 17: configuração de agentes sem chave

[A Lição 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) utiliza o **endpoint do projeto
e não o URL base do recurso acima. Requer Python 3.12+**, ou o SDK .NET 8 (e uma identidade Entra com a função
SDK)Foundry User **e não a função** no âmbito
(anteriormente denominada **Azure AI User**) no
âmbito adequado. A criação de recursos e/implementações requer permissões adicionais.
Siga o [guia de início rápido dos recursos Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Execute `az login`, selecione a sua subscrição e copie o
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) da Lição 17 para `.env` nesse diretório da lição:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Instale os requisitos fixados da lição em vez de adicionar o Agent Framework ao ambiente de todo o
curso. Os exemplos utilizam `AzureCliCredential` em Python e
`DefaultAzureCredential` em .NET. Para aplicações implementadas, configure explicitamente uma identidade gerida. Não é necessária qualquer chave de API do modelo nem credencial do GitHub.
Não é necessária qualquer chave de API do modelo nem credencial do GitHub.

## Fornecedores / locais offline

A inferência no dispositivo significa que o modelo processa o pedido no seu computador, em vez de o enviar
para um recurso na nuvem. Isto pode ser útil para explorar modelos de linguagem
pequenos, mas instalar um ambiente de execução local não torna todas as tarefas do curso
compatíveis com ele.

Comece pelo [diagnóstico de texto da Lição 19](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
na sua máquina local. O Foundry Local precisa de acesso à Internet para transferir inicialmente os modelos e
os fornecedores de execução. A respetiva [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
e a [API REST](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
continuam em pré-visualização; ainda não foi estabelecido um período de suporte de seis meses.

| Objetivo do curso | Estado do Foundry Local nesta análise |
| --- | --- |
| Geração de texto básica e um pedido simples | O diagnóstico de texto Phi em cache foi aprovado através da CLI e do OpenAI Chat Completions; apenas um percurso de pré-visualização opcional. |
| Comparações de temperatura nas lições 04/06 | Uma única resposta local não constitui um exercício de comparação nem uma validação da qualidade do modelo. O percurso de amostragem na nuvem com GPT-6 é independente. |
| Incorporações e RAG nas lições 07/08/15/20 | Não validado localmente. Verifique um modelo de incorporações real e volte a gerar todos os vetores armazenados; o suporte para geração de texto não é suficiente. |
| Geração de imagens/e edição na lição 09 | Não foi validado um laboratório local equivalente de geração de imagens. A entrada de imagens num modelo de visão não equivale à geração de imagens. |
| Ferramentas de funções e agentes alojados nas lições 11/17 | Não validado localmente. Uma indicação no catálogo `supportsToolCalling` não prova que as chamadas de ferramentas funcionem. Nesta análise, `mistral-nemo-12b-instruct-generic-cpu:1` tinha essa indicação, mas o Foundry Local devolveu um erro do servidor quando o pedido incluía uma ferramenta de função. Não foi aprovado qualquer ciclo local de ferramentas, serviço alojado ou teste de gestão de estado. |
| SFT na lição 18 | Não fornecido pelo diagnóstico de texto local; não substitua o treino pela inferência. |
| Geração Mistral na lição 20 | A variante `mistral-nemo-12b-instruct-generic-cpu:1` transferida (de cerca de 7 GB) respondeu a um pedido curto e a uma tradução para espanhol. O pedido de ferramenta de função falhou. Estas verificações não certificam os exercícios de comparação ou RAG com Large/e Small. |
| Ferramentas Meta/e visão na lição 21 | Não foi devolvida nenhuma entrada Meta/Llama no catálogo local verificado. Não se afirma que exista uma substituição no Foundry Local. |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) é um ambiente de execução local independente
abordado na Lição 19. O suporte dos seus modelos e o respetivo ciclo de vida exigem verificações próprias
; não é uma alternativa automaticamente aprovada para laboratórios Foundry bloqueados.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->