# Escolhendo e configurando um provedor de LLM 🔑

Atividades **podem** também ser configuradas para funcionar com uma ou mais implantações de modelos de linguagem de grande porte (LLM) por meio de um provedor de serviços compatível, como OpenAI, Azure ou Hugging Face. Eles fornecem um _endpoint hospedado_ (API) que podemos acessar programaticamente com as credenciais corretas (chave de API ou token). Neste curso, discutimos estes provedores:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) com diversos modelos, incluindo a série GPT principal.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) para modelos OpenAI com foco em prontidão empresarial
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) para modelos da OpenAI, Meta, Mistral, Cohere, Microsoft e outros, com autenticação do Microsoft Entra ID ou por chave de API do recurso, conforme compatibilidade do endpoint
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) para modelos de código aberto e servidores de inferência
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ou [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) para inferência no dispositivo após os downloads iniciais, com verificações de compatibilidade separadas do/runtime do modelo

**Você precisará usar suas próprias contas nestes exercícios**. As atividades são opcionais; portanto, você pode escolher configurar um, todos ou nenhum dos provedores, conforme seus interesses. Algumas orientações para criar uma conta:

| Cadastro | Custo | Chave de API | Playground | Comentários |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Preços](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Baseado em projetos](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Sem código, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Vários modelos disponíveis |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Preços](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Início rápido do SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Início rápido do Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [É necessário solicitar acesso com antecedência](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Preços](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Configuração do projeto](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | É necessária uma assinatura do Azure; verifique os encargos do modelo/por ferramenta, a elegibilidade para avaliação e as cotas |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Preços](https://huggingface.co/pricing) | [Tokens de acesso](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [O Hugging Chat tem modelos limitados](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Executa no seu dispositivo; são necessários/armazenamento de hardware | Não é necessário | [CLI local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Prévia; inferência offline após os downloads, sem equivalência com a API de nuvem |
| | | | | |

Siga as instruções abaixo para _configurar_ este repositório para uso com diferentes provedores. As atividades que exigem um provedor específico terão uma destas tags no nome do arquivo:

- `aoai` - requer endpoint e chave do Azure OpenAI
- `oai` - requer endpoint e chave da OpenAI
- `hf` - requer token do Hugging Face
- `githubmodels` - prefixo legado no nome do arquivo; estes exemplos usam Microsoft Foundry Models. A maioria exige uma chave; o script independente de receita Python da Lição 06 também oferece suporte ao Entra ID.

Você pode configurar um, nenhum ou todos os provedores. As atividades relacionadas simplesmente apresentarão um erro se faltarem credenciais.

## Análise do ciclo de vida do modelo

Antes de implantar, verifique se o modelo escolhido continuará disponível pelo período necessário. **A descontinuação** pode impedir novos alunos de implantar um modelo, mesmo que as implantações existentes continuem funcionando; a **retirada** interrompe a inferência. Esta análise foi verificada em **11 de dezembro de 2026** para um período de aprendizagem que termina em **11 de junho de 2027**.

As opções abaixo se baseiam nas informações publicadas atualmente, não em uma promessa de que os provedores não farão novos anúncios. O Azure e a OpenAI direta têm cronogramas diferentes. Verifique a versão exata do modelo, **o serviço de hospedagem**, a região e o tipo de implantação (a forma como o Azure hospeda e cobra pelo seu modelo), em vez de confiar apenas no nome do modelo.

| Caminho de exemplo | Opção ou limitação existente | Resultado da análise |
| --- | --- | --- |
| Azure/Texto do Foundry, API Responses | `gpt-6-luna`, versão `2026-09-22` | **Compatível com a janela do ciclo de vida da política padrão; verificações de texto ao vivo limitadas aprovadas.** Seu lançamento GA verificado em **22 de setembro de 2026** mais a política de doze meses do Azure resultam em um **limite de descontinuação derivado da política em 22 de setembro de 2027**. Separadamente, a retirada programada está marcada para **11 de março de 2028**, conforme confirmado pelo cronograma e pela Models API. Ambas as datas são posteriores ao limite da análise; as datas do ciclo de vida não validam um laboratório inteiro. Consulte abaixo o escopo da verificação rápida. |
| Exercícios de temperatura, lições 04/06 | `gpt-6-luna` até Chat Completions | Defina `reasoning_effort="none"` e use `max_completion_tokens`. Os controles de amostragem continuam fazendo parte do exercício; isso não é uma regra geral para todos os modelos de raciocínio. |
| Texto da OpenAI direta, API Responses | `gpt-6-luna` | Ativo, sem encerramento anunciado no cronograma verificado; isso, por si só, **não certifica seis meses sem descontinuação**. A OpenAI direta `gpt-5-mini` será encerrada em **11 de dezembro de 2026**, ao contrário do cronograma do Azure. |
| Incorporações do Azure, incluindo a lição 20 | `text-embedding-3-small`, versão `1` | Atualmente GA; retirada programada em **9 de fevereiro de 2028** é compatível com a janela de inferência para assinaturas que implantarem enquanto estiverem elegíveis. **A disponibilidade para novas assinaturas durante todo o período de aprendizagem não foi verificada.** Uma data de retirada estendida não prolonga o acesso de novos clientes. Use uma implantação e dimensões correspondentes para documentos e consultas; recrie todos os vetores armazenados e índices ao mudar de modelo. |
| Geração de imagens, lição 09 | Python/TypeScript: `gpt-image-2.5-flare` pela API Images v1 | **Bloqueado para a janela estrita do ciclo de vida; migração apenas offline.** O cronograma do Azure lista a versão `2026-09-09` e a retirada em **9 de setembro de 2027**, enquanto a referência da API lista o snapshot `2026-09-08`; eles não são intercambiáveis. Nenhuma entrada do Flare foi retornada no catálogo regional do recurso verificado. A OpenAI direta lista o snapshot `gpt-image-2.5-flare-2026-09-08` sem encerramento anunciado, mas os modelos de imagem têm apenas um aviso mínimo de retirada de três meses. O caminho do SDK .NET continua sem validação. |
| Treinamento SFT, lição 18 | Exercício `gpt-4.1-mini` existente | **Bloqueado.** O ajuste fino self-service da OpenAI direta será encerrado em **15 de dezembro de 2026**. O Azure informa que a retirada do treinamento não ocorrerá antes de **14 de abril de 2027** (para clientes existentes) e a retirada das implantações ajustadas ocorrerá em **14 de outubro de 2027**; essas são garantias diferentes. Um modelo apenas de inferência não substitui um SFT. |
| Geração da Mistral, lição 20 | Exercícios existentes do Mistral Small/e Large | **Bloqueado.** `mistral-small-2503` está descontinuado e será retirado em **15 de fevereiro de 2027**. `Mistral-Large-3` está em prévia, sem data de retirada publicada. A substituição sugerida do Small usa computação gerenciada e não é uma substituição direta verificada. |
| Inferência hospedada da Meta, lição 21 | Ofertas existentes do Llama 3.3/4 | **Bloqueado.** Essas ofertas hospedadas serão retiradas em **3 de fevereiro de 2027**. Substituir a Meta por outro fornecedor mudaria o objetivo da lição. |
| Outros exemplos de catálogo hospedado | Família Phi-4; incorporações Cohere v3 | **Não são alternativas para este período.** As ofertas hospedadas do Phi-4 serão retiradas em **17 de janeiro de 2027**; As ofertas de incorporação Cohere v3 serão retiradas em **15 de fevereiro de 2027**. Essas datas não se aplicam a pesos baixados localmente. |
| Modelos baixados/tokenizers, lição 19 e partes locais da lição 20/21 | Pesos locais e arquivos de tokenizer | A retirada de uma oferta hospedada não **retira** esses downloads. Verifique separadamente a licença, o hardware e o runtime local; a continuidade da disponibilidade para download não está certificada aqui. |
| Diagnóstico do Foundry Local, lição 19 | CLI `0.14.0`, em cache `Phi-4-mini-instruct-generic-cpu:5` | A CLI e as solicitações de texto do SDK OpenAI retornaram respostas não vazias. **A aprovação de suporte por seis meses continua bloqueada:** A CLI/e a API REST estão em prévia, e a documentação permite alterações incompatíveis sem aviso. Isso comprova o caminho de texto atual, não é uma promessa sobre o ciclo de vida nem uma validação da lição completa. |

Para comparação, a versão do Azure `gpt-5-mini` está `2025-08-07` atualmente GA, com
retirada da inferência programada para **13 de julho de 2027**. Essa data é posterior ao limite da análise,
mas não estabelece quando começa a descontinuação para novos clientes. A OpenAI direta
anunciou a descontinuação de `gpt-5-mini` / `gpt-5-mini-2025-08-07` em **11 de junho de 2026**
e lista o encerramento em **11 de dezembro de 2026**. Nenhum dos cronogramas pode substituir
o outro. Os modelos de uso geral ativos da OpenAI têm um aviso mínimo de retirada de seis meses, sujeito a exceções de segurança e
conformidade; isso não é uma promessa/de que nenhuma descontinuação será anunciada.
A verificação inicial, somente leitura, não encontrou implantações de modelos. Após aprovação separada,

7 solicitações de texto e 4 de incorporação foram aprovadas
**em verificações ao vivo limitadas, usando implantações temporárias do** Azure
e da `gpt-6-luna` OpenAI. Uma `text-embedding-3-small` verificação rápida **é um** teste pequeno e limitado no tempo de comportamentos selecionados, não a execução completa de uma lição. As duas implantações temporárias foram excluídas após os testes.
Essas verificações exercitaram a receita da Lição 06 sem chave, auxiliares selecionados da Lição 04, a comparação de incorporações da Lição 08 e pequenas sondagens da API de chat
para funções.

Elas não
validam todos os caminhos de um exemplo, notebooks inteiros,/exemplos TypeScript ou o curso completo. As verificações dos auxiliares do notebook usaram um cliente Entra ID fornecido pelo executor dos testes, não as células de configuração baseadas em chave. As configurações baseadas em chave continuam incompatíveis com recursos nos quais as chaves de API estão desabilitadas, a menos que sejam adaptadas separadamente. Mantenha privados os dados reais da conta, do recurso e do endpoint ao compartilhar os resultados.
Use em conjunto o **cronograma de retirada do Foundry** e a política do ciclo de vida
, além das
descontinuações da OpenAI direta
. A política padrão do Azure inicia a descontinuação após 12 meses e a retirada após 18 meses, com exceções específicas dos fornecedores. Não calcule uma data exata de descontinuação a partir da string da versão do modelo nem suponha que uma data de retirada estendida prolongue o acesso de novos clientes.
Para o Azure Luna, o
anúncio oficial de lançamento GA

estabelece [22 de setembro de 2026](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [independentemente da string da versão. Somar os doze meses da política resulta em](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)22 de setembro de 2027 [Este é um limite derivado da política, não uma data de descontinuação específica do modelo publicada separadamente. Mantenha separada a data de retirada programada de](https://developers.openai.com/api/docs/deprecations) 11 de março de 2028

em vez de recalculá-la. Os compromissos da política padrão são evidências suficientes para o planejamento desta análise; eles não eliminam os limites de capacidade regional nem retiradas excepcionais motivadas por segurança. [O Azure define um cliente existente no nível da](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) assinatura e da versão exata do modelo **: essa assinatura precisa ter implantado a versão anteriormente. Uma nova assinatura no mesmo locatário não herda o acesso. Isso é importante para incorporações: implantar a versão atualmente elegível permite seu uso contínuo até a retirada programada, mas não estabelece quando a assinatura de um novo aluno poderá implantá-la pela primeira vez.** Verifique sua implantação **Inspecione**. e cada SKU na **Models API** . O

mapeamento da API da política de ciclo de vida completa **define explicitamente** como GA,

• **como descontinuado, mas ainda atendendo clientes existentes, e**: como retirado. Leia em conjunto o status e as datas: `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` é o limite de retirada da inferência, não o início da descontinuação para novos clientes. Compare com o cronograma atual e diferencie datas publicadas, limites derivados da política e datas ainda não resolvidas. `deprecationDate` Verifique a solicitação [Confirme o suporte de Responses a](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst)parâmetros de raciocínio e amostragem [, bem como as](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) orientações de migração do GPT-6 `GenerallyAvailable` . Nossos exemplos curtos, limitados por tokens, desabilitam o raciocínio para que o orçamento pequeno possa produzir texto visível. Não substitua `Deprecating` por `Deprecated` Experimente um exemplo pequeno `deprecation.inference` Verifique prompts representativos, chamadas de função, incorporações e saídas de imagem na sua própria implantação antes de executar uma lição inteira. Testes de sintaxe local ou de solicitações simuladas não comprovam a disponibilidade do serviço, a qualidade das respostas nem o custo. O
• **cartão do modelo GPT-6 Luna**: o descreve como uma opção econômica; verifique os preços e as cotas reais do seu provedor. [Mantenha a configuração privada](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [Coloque chaves e endpoints reais apenas no seu](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)ignorado [. Compartilhe valores substitutos no código-fonte, nas capturas de tela e nas saídas dos notebooks. Verifique novamente as datas do ciclo de vida antes de cada execução do curso e acompanhe os avisos do provedor.](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra)Crie o `max_tokens` arquivo `max_output_tokens`.
• **ficheiro**: arquivo [arquivo](https://developers.openai.com/api/docs/models/gpt-6-luna) arquivo
• **arquivo**: arquivo `.env`arquivo

## Crie `.env` arquivo

Partimos do pressuposto de que você já leu as orientações acima, inscreveu-se no provedor relevante e obteve as credenciais de autenticação necessárias (API_KEY ou o token). No caso do Azure OpenAI, partimos do pressuposto de que você também tem uma implantação válida de um Azure OpenAI Service (endpoint) com pelo menos um modelo GPT implantado para conclusão de chat.

A próxima etapa é configurar as **variáveis de ambiente locais** da seguinte forma:

1. Procure na pasta raiz um `.env.copy` arquivo que deve ter um conteúdo semelhante a este:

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

2. Copie esse arquivo para `.env` usando o comando abaixo. Esse arquivo é _ignorado pelo Git_, mantendo os segredos protegidos.

   ```bash
   cp .env.copy .env
   ```

3. Preencha os valores (substituindo os espaços reservados no lado direito de `=`) conforme descrito na próxima seção.

4. (Opção) Se você usa o GitHub Codespaces, pode salvar variáveis de ambiente como _segredos do Codespaces_ associados a este repositório. Nesse caso, não será necessário configurar um arquivo .env local. **No entanto, observe que essa opção funciona apenas se você usar o GitHub Codespaces.** Você ainda precisará configurar o arquivo .env se usar o Docker Desktop.

## Preencha o `.env` arquivo

Vamos dar uma olhada rápida nos nomes das variáveis para entender o que representam:

| Variável  | Descrição  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Este é o token de acesso do usuário que você configurou no seu perfil |
| OPENAI_API_KEY | Esta é a chave de autorização para usar o serviço em endpoints que não sejam do Azure OpenAI |
| OPENAI_IMAGE_MODEL | Substituição opcional do instantâneo de imagem para o script OpenAI direto; verifique seu ciclo de vida separadamente do Azure |
| AZURE_OPENAI_API_KEY | Esta é a chave de autorização para usar esse serviço |
| AZURE_OPENAI_ENDPOINT | Este é o endpoint implantado de um recurso do Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Este é o endpoint de implantação do modelo de _geração de texto_ Este é o endpoint de implantação do modelo de |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | incorporações de texto _Este é o endpoint de implantação do modelo de_ incorporações de texto |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Este é o nome de implantação separado de _geração de imagens_ usado pela lição 09 |
| AZURE_INFERENCE_ENDPOINT | Este é o endpoint base do seu recurso do Microsoft Foundry (por exemplo, `https://<resource-name>.services.ai.azure.com`), usado para os Modelos do Microsoft Foundry. Os exemplos acrescentam `/openai/v1/` a ele |
| AZURE_INFERENCE_CREDENTIAL | Chave de API do recurso para exemplos do Microsoft Foundry com autenticação por chave, somente quando permitido |
| AZURE_INFERENCE_AUTH | Somente o exemplo autônomo em Python da Lição 06 lê esta opção opcional: `key` (padrão) ou `entra`. Isso não altera outros notebooks nem aplicativos. |
| AZURE_INFERENCE_CHAT_MODEL | Nome da implantação para exercícios de temperatura e para o script de receita autônomo da Lição 06, usando `gpt-6-luna` com raciocínio desativado |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Nome da implantação para incorporações da lição 20; use o mesmo modelo para documentos e consultas |
| | |

Observação: as variáveis de implantação do Azure OpenAI mantêm separados os modelos de texto, incorporações e imagens. Siga as orientações de modelo e ciclo de vida de cada tarefa ao configurá-las; uma implantação de texto não pode gerar imagens.

## Configurar o Azure OpenAI: pelo portal

> **Observação:** O Azure OpenAI Service agora faz parte do [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Os recursos e as implantações ainda aparecem no Azure Portal, mas o gerenciamento diário de modelos (implantações, playground e monitoramento) agora acontece no portal do Foundry, e não no antigo "Azure OpenAI Studio" independente.

Os valores do endpoint e da chave do Azure OpenAI estão no [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) então vamos começar por lá.

1. Acesse o [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Clique na opção **Chaves e Endpoint** na barra lateral (do menu à esquerda).
1. Clique em **Mostrar chaves** — você deverá ver o seguinte: KEY 1, KEY 2 e Endpoint.
1. Use o valor de KEY 1 para AZURE_OPENAI_API_KEY
1. Use o valor de Endpoint para AZURE_OPENAI_ENDPOINT

Em seguida, precisamos dos endpoints para os modelos específicos que implantamos.

1. Clique na opção **Implantações de modelo** na barra lateral (do menu à esquerda) do recurso do Azure OpenAI.
1. Na página de destino, clique em **Acessar o portal do Microsoft Foundry** (ou **Gerenciar implantações**, dependendo do tipo do seu recurso)

Isso levará você ao portal do Microsoft Foundry, onde encontraremos os outros valores descritos abaixo.

## Configurar o Azure OpenAI: pelo portal do Microsoft Foundry

1. Acesse o [portal do Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **a partir do seu recurso** conforme descrito acima.
1. Clique na guia **Implantações** na (barra lateral à esquerda) para ver os modelos implantados atualmente.
1. Se o modelo desejado não estiver implantado, use **Implantar modelo** para implantá-lo a partir do [catálogo de modelos](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Você precisará de um modelo de _geração de texto_ — use **gpt-6-luna**, versão **2026-09-22**, após concluir as verificações de ciclo de vida acima.
1. Você precisará de um modelo de _incorporação de texto_ — recomendamos **text-embedding-3-small**

Agora atualize as variáveis de ambiente para refletir o _nome da implantação_ utilizado. Normalmente, será igual ao nome do modelo, a menos que você o tenha alterado explicitamente. Por exemplo, você poderia ter:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Não se esqueça de salvar o arquivo .env quando terminar**. Agora você pode sair do arquivo e voltar às instruções para executar o notebook.

## Configurar o OpenAI: pelo perfil

Sua chave de API do OpenAI pode ser encontrada na sua [conta OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Se você ainda não tiver uma, pode criar uma conta e gerar uma chave de API. Depois de obter a chave, você poderá usá-la para preencher a `OPENAI_API_KEY` variável no `.env` arquivo.

## Configurar o Hugging Face: pelo perfil

Seu token do Hugging Face pode ser encontrado no seu perfil, em [Tokens de acesso](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Não publique nem compartilhe esses dados. Em vez disso, crie um novo token para este projeto e copie-o para o `.env` arquivo, na `HUGGING_FACE_API_KEY` variável. _Observação:_ Tecnicamente, isso não é uma chave de API, mas é usado para autenticação; por isso, mantemos essa convenção de nomenclatura para garantir consistência.

## Configurar os Modelos do Microsoft Foundry: pelo portal

> **Observação:** Os Modelos do Microsoft Foundry oferecem um catálogo de modelos de vários provedores. O uso não é necessariamente gratuito: verifique a cobrança da assinatura, os preços dos modelos e as cotas. Os exemplos existentes do curso usam o SDK padrão do OpenAI por meio do `/openai/v1/` endpoint de um recurso.

1. Acesse o [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) e crie (ou abra) um projeto do Foundry.
1. Navegue pelo [catálogo de modelos](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) e implante a `gpt-6-luna` versão `2026-09-22` em uma região e um tipo de implantação compatíveis.
1. Copie a **URL base do recurso** para `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, sem `/models` ou `/api/projects/...`.
1. Para um exemplo que use chave, obtenha a chave do recurso somente se sua organização permitir autenticação local por/chave e defina `AZURE_INFERENCE_CREDENTIAL`. Se as chaves estiverem desativadas, use o exemplo sem chave abaixo em vez de alterar as configurações de segurança do recurso. Os exemplos acrescentam `/openai/v1/`; cada modelo ainda precisa da própria implantação e de uma verificação de compatibilidade.

### Lição 06: geração de texto sem chave

O [exemplo autônomo de receita](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
é compatível com **Microsoft Entra ID**, que usa sua identidade autenticada em vez de uma
chave de modelo armazenada. Assim, o exercício de receita continua funcionando em um recurso no qual as chaves
estão desativadas. Outros `githubmodels-*` exemplos ainda exigem as chaves documentadas;
essa opção não os migra silenciosamente.

Use uma identidade com permissão para invocar o modelo, como **Cognitive Services
OpenAI User** no escopo apropriado do recurso, e siga o
[exemplo de solicitação sem chave](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Entre com `az login` se necessário e selecione sua assinatura. Um administrador
deve resolver qualquer falta de acesso; este exemplo não cria funções, recursos ou
implantações.

No arquivo ignorado pelo repositório `.env`, defina:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

O primeiro valor seleciona o método de autenticação. O segundo é o endereço do recurso, não
o endereço do projeto. O terceiro é um nome de implantação **existente**, que pode ser diferente
do nome do modelo no catálogo. `AZURE_INFERENCE_CREDENTIAL` é ignorado no modo Entra.

Crie o ambiente Python separado da Lição 06, descrito no guia de configuração local
e execute estes comandos na raiz do repositório:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

O exemplo usa `AzureCliCredential` e um provedor de token renovável para o escopo
`https://cognitiveservices.azure.com/.default` . Ele faz uma única solicitação
Responses cobrável, com um orçamento de saída limitado. Mantenha o padrão com chave ao usar uma configuração de chave existente e permitida. Escolhas de autenticação inválidas falham
explicitamente, sem recorrer a outra identidade.
explicitamente, sem recorrer a outra identidade.

### Lição 17: configuração de agente sem chave

[A Lição 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) usa o **endpoint do projeto
e não a URL base do recurso acima. Ela requer Python 3.12+**, ou o SDK do .NET 8 (e uma implantação de modelo, além de uma identidade do Entra com a função
Foundry User)anteriormente **Azure AI User** no
(escopo apropriado. A criação de recursos e implantações **exige permissões adicionais.**) Siga o
guia de início rápido do recurso do Foundry/.
Execute [, selecione sua assinatura e copie o](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

da Lição 17 `az login`para
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) no diretório dessa lição: `.env` Instale os requisitos fixados da lição em vez de adicionar o Agent Framework ao ambiente de todo o curso. Os exemplos usam

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

em Python e
em .NET. Para aplicativos implantados, configure explicitamente uma identidade `AzureCliCredential` gerenciada. Não é necessária nenhuma chave de API do modelo nem credencial do GitHub.
`DefaultAzureCredential` gerenciada. Não é necessária nenhuma chave de API do modelo nem credencial do GitHub.
gerenciada. Não é necessária nenhuma chave de API do modelo nem credencial do GitHub.

## Provedores / locais offline

A inferência no dispositivo significa que o modelo processa o prompt no seu computador, em vez de enviá-lo a um recurso na nuvem. Isso pode ser útil para explorar modelos de linguagem pequenos, mas instalar um ambiente de execução local não torna todas as tarefas do curso compatíveis com ele.
Isso pode ser útil para explorar modelos de linguagem pequenos, mas instalar um ambiente de execução local não torna todas as tarefas do curso compatíveis com ele.
mas instalar um ambiente de execução local não torna todas as tarefas do curso compatíveis com ele.
mas instalar um ambiente de execução local não torna todas as tarefas do curso compatíveis com ele.

Comece pelo [diagnóstico de texto da Lição 19](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
na sua máquina nativa. O Foundry Local precisa de acesso à internet para baixar inicialmente os modelos e os provedores de execução. A
CLI [e a](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
API REST [continuam em versão prévia; ainda não foi estabelecido um período de suporte de seis meses.](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
continuam em versão prévia; ainda não foi estabelecido um período de suporte de seis meses.

| Objetivo do curso | Status do Foundry Local nesta análise |
| --- | --- |
| Geração básica de texto e um prompt simples | O diagnóstico de texto do Phi em cache foi aprovado via CLI e Chat Completions do OpenAI; é apenas um caminho opcional em versão prévia. |
| Comparações de temperatura nas lições 04/06 | Uma única resposta local não constitui um exercício de comparação nem uma validação da qualidade do modelo. O caminho de amostragem GPT-6 na nuvem continua separado. |
| Incorporações e RAG nas lições 07/08/15/20 | Não validado localmente. Verifique um modelo de incorporação real e regenere todos os vetores armazenados; o suporte à geração de texto não é suficiente. |
| Geração de imagens/e edição na lição 09 | Nenhum laboratório equivalente de geração local de imagens foi validado. A entrada de imagens em um modelo de visão não é geração de imagens. |
| Ferramentas de função e agentes hospedados nas lições 11/17 | Não validado localmente. Uma `supportsToolCalling` flag do catálogo não comprova que chamadas de ferramentas funcionam. Nesta análise, `mistral-nemo-12b-instruct-generic-cpu:1` tinha essa flag, mas o Foundry Local retornou um erro do servidor quando a solicitação incluía uma ferramenta de função. Nenhum ciclo local de ferramentas, serviço hospedado ou teste de gerenciamento de estado foi aprovado. |
| SFT na lição 18 | Não fornecido pelo diagnóstico de texto local; não substitua treinamento por inferência. |
| Geração do Mistral na lição 20 | A variante `mistral-nemo-12b-instruct-generic-cpu:1` baixada (de cerca de 7 GB) respondeu a um prompt curto e a uma tradução para o espanhol. A solicitação de ferramenta de função falhou. Essas verificações não certificam os exercícios de comparação do Large/e do Small nem o exercício de RAG. |
| Ferramentas Meta/e visão na lição 21 | Nenhuma entrada do Meta/Llama foi retornada pelo catálogo local verificado. Não se afirma que haja uma substituição pelo Foundry Local. |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) é um ambiente de execução local separado
discutido na Lição 19. O suporte aos modelos e o ciclo de vida precisam de verificações próprias; ele não é uma alternativa automaticamente aprovada para laboratórios do Foundry bloqueados.
discutido na Lição 19. O suporte aos modelos e o ciclo de vida precisam de verificações próprias; ele não é uma alternativa automaticamente aprovada para laboratórios do Foundry bloqueados.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->