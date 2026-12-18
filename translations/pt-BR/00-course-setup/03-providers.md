# Como escolher e configurar um provedor de LLM 🔑

As tarefas **também podem** ser configuradas para funcionar com uma ou mais implantações de Modelos de Linguagem Grande (LLM) por meio de um provedor de serviços compatível, como OpenAI, Azure ou Hugging Face. Eles fornecem um _endpoint hospedado_ (API) que podemos acessar programaticamente com as credenciais corretas (chave de API ou token). Neste curso, abordaremos estes provedores:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) com diversos modelos, incluindo a série GPT principal.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) para modelos OpenAI, com foco na prontidão para uso empresarial
 - [Modelos do Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) para modelos da OpenAI, Meta, Mistral, Cohere, Microsoft e outros, com autenticação pelo Microsoft Entra ID ou por chave de API do recurso, conforme o suporte do endpoint
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) para modelos de código aberto e servidor de inferência
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ou [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) se preferir executar modelos totalmente offline no seu próprio dispositivo, sem precisar de uma assinatura de nuvem

**Você precisará usar suas próprias contas para estes exercícios**. As tarefas são opcionais, então você pode configurar um, todos ou nenhum dos provedores, de acordo com seus interesses. Algumas orientações para criar uma conta:

| Cadastro | Custo | Chave de API | Playground | Observações |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Preços](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Com base em projetos](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Sem código, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Vários modelos disponíveis |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Preços](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Início rápido com SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Início rápido no Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [É necessário solicitar acesso com antecedência](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Preços](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Configuração do projeto](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Playground do Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | É necessária uma assinatura do Azure; verifique o modelo/cobranças por uso, elegibilidade para avaliação e cotas |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Preços](https://huggingface.co/pricing) | [Tokens de acesso](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [O Hugging Chat tem modelos limitados](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Gratuito (executado no seu dispositivo) | Não é necessário | [CLI local/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Totalmente offline, endpoint compatível com OpenAI |
| | | | | |

Siga as instruções abaixo para _configurar_ este repositório para usar diferentes provedores. As tarefas que exigem um provedor específico terão uma destas tags no nome do arquivo:

- `aoai` - requer endpoint e chave do Azure OpenAI
- `oai` - requer endpoint e chave da OpenAI
- `hf` - requer token do Hugging Face
- `githubmodels` - prefixo legado no nome do arquivo; estes exemplos migrados exigem um endpoint e uma chave do Microsoft Foundry Models

Você pode configurar um, nenhum ou todos os provedores. As tarefas relacionadas simplesmente apresentarão um erro se faltarem credenciais.

## Criar o arquivo `.env` arquivo

Partimos do princípio de que você já leu as orientações acima, criou uma conta com o provedor relevante e obteve as credenciais de autenticação necessárias (API_KEY ou o token). No caso do Azure OpenAI, também presumimos que você tenha uma implantação válida de um serviço Azure OpenAI (endpoint) com pelo menos um modelo GPT implantado para conclusão de chat.

A próxima etapa é configurar as **variáveis de ambiente locais** da seguinte forma:

1. Procure na pasta raiz por um `.env.copy` arquivo que deve ter um conteúdo semelhante a este:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Copie esse arquivo para `.env` usando o comando abaixo. Esse arquivo é _ignorado pelo Git_, para manter os segredos protegidos.

   ```bash
   cp .env.copy .env
   ```

3. Preencha os valores (substitua os marcadores de posição no lado direito de `=`) conforme descrito na próxima seção.

4. (Opção) Se você usa o GitHub Codespaces, pode salvar as variáveis de ambiente como _segredos do Codespaces_ associados a este repositório. Nesse caso, não será necessário configurar um arquivo .env local. **No entanto, observe que essa opção funciona somente se você usar o GitHub Codespaces.** Você ainda precisará configurar o arquivo .env se usar o Docker Desktop.

## Preencher o arquivo `.env` arquivo

Vamos dar uma olhada rápida nos nomes das variáveis para entender o que representam:

| Variável  | Descrição  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Este é o token de acesso do usuário configurado no seu perfil |
| OPENAI_API_KEY | Esta é a chave de autorização para usar o serviço em endpoints OpenAI que não sejam do Azure |
| AZURE_OPENAI_API_KEY | Esta é a chave de autorização para usar esse serviço |
| AZURE_OPENAI_ENDPOINT | Este é o endpoint implantado de um recurso do Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Este é o ponto de extremidade de implantação do modelo de _geração de texto_ modelo |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Este é o ponto de extremidade de implantação do modelo de _embeddings de texto_ modelo |
| AZURE_INFERENCE_ENDPOINT | Este é o endpoint base do seu recurso do Microsoft Foundry (por exemplo `https://<resource-name>.services.ai.azure.com`), usado para Microsoft Foundry Models. Os exemplos acrescentam `/openai/v1/` a ele |
| AZURE_INFERENCE_CREDENTIAL | Esta é a chave de API do seu projeto do Microsoft Foundry |
| | |

Observação: as duas últimas variáveis do Azure OpenAI indicam um modelo padrão para conclusão de chat (geração de texto) e pesquisa vetorial (embeddings) respectivamente. As instruções para configurá-las serão apresentadas nas tarefas pertinentes.

## Configurar o Azure OpenAI: pelo portal

> **Observação:** O Azure OpenAI Service agora faz parte do [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Os recursos e as implantações ainda aparecem no Portal do Azure, mas o gerenciamento cotidiano de modelos (implantações, playground e monitoramento) agora é feito no portal do Foundry, em vez do antigo "Azure OpenAI Studio" independente.

Os valores do endpoint e da chave do Azure OpenAI podem ser encontrados no [Portal do Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) então vamos começar por lá.

1. Acesse o [Portal do Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Clique na opção **Chaves e Endpoint** na barra lateral (à esquerda).
1. Clique em **Mostrar chaves** — você deverá ver o seguinte: KEY 1, KEY 2 e Endpoint.
1. Use o valor de KEY 1 para AZURE_OPENAI_API_KEY
1. Use o valor de Endpoint para AZURE_OPENAI_ENDPOINT

Em seguida, precisamos dos endpoints dos modelos específicos que implantamos.

1. Clique na opção **Implantações de modelo** na barra lateral (do menu à esquerda) do recurso do Azure OpenAI.
1. Na página de destino, clique em **Acessar o portal do Microsoft Foundry** (ou **Gerenciar implantações**, dependendo do tipo do seu recurso)

Isso levará você ao portal do Microsoft Foundry, onde encontraremos os outros valores, conforme descrito abaixo.

## Configurar o Azure OpenAI: pelo portal do Microsoft Foundry

1. Acesse o [portal do Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **a partir do seu recurso** conforme descrito acima.
1. Clique na guia **Implantações** na (barra lateral à esquerda) para ver os modelos implantados no momento.
1. Se o modelo desejado não estiver implantado, use **Implantar modelo** para implantá-lo a partir do [catálogo de modelos](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Você precisará de um modelo de _geração de texto_ — recomendamos: **gpt-5-mini**
1. Você precisará de um modelo de _embedding de texto_ — recomendamos **text-embedding-3-small**

Agora atualize as variáveis de ambiente para refletir o _nome da implantação_ utilizado. Normalmente, ele será igual ao nome do modelo, a menos que você o tenha alterado explicitamente. Por exemplo, você poderia ter:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Não se esqueça de salvar o arquivo .env ao terminar**. Agora você pode sair do arquivo e voltar às instruções para executar o notebook.

## Configurar a OpenAI: pelo perfil

Sua chave de API da OpenAI pode ser encontrada na sua [conta da OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Se ainda não tiver uma, você pode criar uma conta e gerar uma chave de API. Depois de obter a chave, use-a para preencher a `OPENAI_API_KEY` variável no `.env` arquivo.

## Configurar o Hugging Face: pelo perfil

Seu token do Hugging Face pode ser encontrado no seu perfil, em [Tokens de acesso](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Não publique nem compartilhe esses tokens. Em vez disso, crie um novo token para este projeto e copie-o para o `.env` arquivo, na `HUGGING_FACE_API_KEY` variável. _Observação:_ Tecnicamente, esta não é uma chave de API, mas é usada para autenticação; por isso, mantemos essa convenção de nomenclatura por consistência.

## Configurar o Microsoft Foundry Models: pelo portal

> **Observação:** O Microsoft Foundry Models oferece um catálogo de modelos de vários provedores. O uso não é necessariamente gratuito: verifique a cobrança da assinatura, os preços dos modelos e as cotas. Os exemplos existentes do curso usam o SDK padrão da OpenAI por meio do `/openai/v1/` endpoint de um recurso.

1. Acesse o [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) e crie (ou abra) um projeto do Foundry.
1. Navegue pelo [catálogo de modelos](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) e implante um modelo, por exemplo `gpt-5-mini`.
1. Na página **Visão geral** do projeto, copie o **endpoint** e a **chave de API**.
1. Use o valor da chave para `AZURE_INFERENCE_CREDENTIAL` e a URL base do recurso para `AZURE_INFERENCE_ENDPOINT` no seu `.env` arquivo — apenas `https://<resource-name>.services.ai.azure.com`, sem nenhum sufixo `/models` ou `/api/projects/...` . Os exemplos acrescentam `/openai/v1/` a ele e usam o `openai` SDK; assim, o mesmo endpoint funciona para modelos OpenAI (por exemplo `gpt-5-mini`) e outros modelos do catálogo (por exemplo `Llama-3.3-70B-Instruct`).

### Aula 17: configuração de agente sem chave

[Aula 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) usa o endpoint do **projeto
,**, não a URL base do recurso acima. Ela requer Python 3.12+ (ou o SDK do .NET 8
SDK), uma implantação de modelo e uma identidade do Entra com a função **Usuário do Foundry** , anteriormente chamada de
(Usuário do Azure AI **no**) escopo apropriado. A criação de implantações de recursos
exige permissões adicionais./Siga o
início rápido do recurso do Foundry [Execute](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

, selecione sua assinatura e copie o valor de Lesson 17 `az login`para
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) no diretório dessa aula: `.env` Instale os requisitos fixados da aula em vez de adicionar o Agent Framework ao ambiente de todo o

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

curso. Os exemplos usam
em Python e `AzureCliCredential` em .NET. Para aplicativos implantados, configure explicitamente uma identidade gerenciada. Não é necessária uma chave de API do modelo nem uma credencial do GitHub.
`DefaultAzureCredential` identidade explicitamente. Não é necessária nenhuma chave de API do modelo nem credencial do GitHub.
Consulte

## Offline / Provedores locais

Se preferir não usar uma assinatura de nuvem, você pode executar modelos abertos compatíveis diretamente no seu dispositivo:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** — o ambiente de execução da Microsoft no dispositivo. Ele seleciona automaticamente o melhor provedor de execução (NPU, GPU ou CPU) e disponibiliza um endpoint compatível com OpenAI, para que você possa reutilizar a maior parte do código de exemplo deste curso com alterações mínimas. Consulte a [documentação do Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) para começar, ou instale com `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** — uma alternativa popular para executar localmente modelos abertos como Llama, Phi, Mistral e Gemma.

Consulte [Aula 19: Desenvolvendo com SLMs](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) para ver exemplos práticos usando as duas opções.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->