# Escolhendo e Configurando um Provedor de LLM 🔑

As tarefas **podem** também ser configuradas para funcionar com uma ou mais implantações de Modelos de Linguagem Grande (LLM) através de um provedor de serviço suportado como OpenAI, Azure ou Hugging Face. Estes fornecem um _endpoint hospedado_ (API) que podemos acessar programaticamente com as credenciais corretas (chave de API ou token). Neste curso, discutimos esses provedores:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) com diversos modelos, incluindo a série principal GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) para modelos OpenAI com foco na preparação para uso empresarial
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) para modelos da OpenAI, Meta, Mistral, Cohere, Microsoft e outros, com autenticação do Microsoft Entra ID ou por chave de API do recurso, conforme o suporte do endpoint
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) para modelos de código aberto e servidor de inferência
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ou [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) se preferir executar modelos totalmente offline no seu próprio dispositivo, sem necessidade de assinatura na nuvem

**Você precisará usar suas próprias contas para esses exercícios**. As tarefas são opcionais para que você possa escolher configurar um, todos - ou nenhum - dos provedores com base em seus interesses. Algumas orientações para cadastro:

| Cadastro | Custo | Chave de API | Playground | Comentários |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Preços](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Baseado em projeto](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Sem código, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Vários modelos disponíveis |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Preços](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Início rápido do SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Início rápido do Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [É necessário solicitar acesso com antecedência](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Preços](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Configuração do projeto](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Playground do Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | É necessária uma assinatura do Azure; verifique as cobranças de modelos/ferramentas, a elegibilidade para avaliação e as cotas |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Preços](https://huggingface.co/pricing) | [Tokens de acesso](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [O Hugging Chat tem modelos limitados](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Grátis (executado no seu dispositivo) | Não necessário | [CLI/SDK local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Totalmente offline, endpoint compatível com OpenAI |
| | | | | |

Siga as instruções abaixo para _configurar_ este repositório para uso com diferentes provedores. As tarefas que requerem um provedor específico conterão uma destas tags no nome do arquivo:

- `aoai` - requer endpoint e chave do Azure OpenAI
- `oai` - requer endpoint e chave do OpenAI
- `hf` - requer token do Hugging Face
- `githubmodels` - prefixo de nome de arquivo legado; estes exemplos migrados requerem um endpoint e uma chave do Microsoft Foundry Models

Você pode configurar um, nenhum ou todos os provedores. As tarefas relacionadas irão simplesmente falhar se as credenciais estiverem faltando.

## Criar arquivo `.env`

Assumimos que você já leu as orientações acima e fez o cadastro com o provedor relevante, obtendo as credenciais necessárias de autenticação (API_KEY ou token). No caso do Azure OpenAI, assumimos que você também possui uma implantação válida de um Serviço Azure OpenAI (endpoint) com pelo menos um modelo GPT implantado para conclusão de chat.

O próximo passo é configurar suas **variáveis de ambiente locais** da seguinte forma:

1. Procure na pasta raiz um arquivo `.env.copy` que deve ter um conteúdo como este:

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

2. Copie esse arquivo para `.env` usando o comando abaixo. Esse arquivo é _ignorado pelo git_, mantendo os segredos protegidos.

   ```bash
   cp .env.copy .env
   ```

3. Preencha os valores (substitua os espaços reservados à direita de `=`) conforme descrito na próxima seção.

4. (Opcional) Se você usa o GitHub Codespaces, pode salvar variáveis de ambiente como _segredos do Codespaces_ associados a este repositório. Nesse caso, você não precisará configurar um arquivo .env local. **No entanto, observe que essa opção funciona apenas se você usar o GitHub Codespaces.** Você ainda precisará configurar o arquivo .env se usar o Docker Desktop.

## Preencher arquivo `.env`

Vamos dar uma olhada rápida nos nomes das variáveis para entender o que representam:

| Variável  | Descrição  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Este é o token de acesso do usuário que você configurou no seu perfil |
| OPENAI_API_KEY | Esta é a chave de autorização para usar o serviço com endpoints do OpenAI que não sejam do Azure |
| AZURE_OPENAI_API_KEY | Esta é a chave de autorização para usar esse serviço |
| AZURE_OPENAI_ENDPOINT | Este é o endpoint implantado para um recurso do Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Este é o endpoint de implantação do modelo de _geração de texto_ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Este é o endpoint de implantação do modelo de _embeddings de texto_ |
| AZURE_INFERENCE_ENDPOINT | Este é o endpoint base do seu recurso do Microsoft Foundry (por exemplo, `https://<resource-name>.services.ai.azure.com`), usado para os modelos do Microsoft Foundry. Os exemplos acrescentam `/openai/v1/` a ele |
| AZURE_INFERENCE_CREDENTIAL | Esta é a chave de API do seu projeto do Microsoft Foundry |
| | |

Nota: As duas últimas variáveis do Azure OpenAI refletem um modelo padrão para conclusão de chat (geração de texto) e busca vetorial (embeddings), respectivamente. Instruções para configurá-las serão definidas nas tarefas relevantes.

## Configurar Azure OpenAI: Pelo Portal

> **Nota:** O Serviço Azure OpenAI agora faz parte do [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Recursos e implantações ainda aparecem no Portal Azure, mas a gestão diária dos modelos (implantações, playground, monitoramento) agora acontece no portal Foundry em vez do antigo "Azure OpenAI Studio" isolado.

Os valores do endpoint e chave do Azure OpenAI serão encontrados no [Portal Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst), então vamos começar por lá.

1. Vá ao [Portal Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Clique na opção **Chaves e Endpoint** na barra lateral (menu à esquerda).
1. Clique em **Mostrar Chaves** - você deve ver o seguinte: CHAVE 1, CHAVE 2 e Endpoint.
1. Use o valor da CHAVE 1 para AZURE_OPENAI_API_KEY
1. Use o valor do Endpoint para AZURE_OPENAI_ENDPOINT

Em seguida, precisamos dos endpoints para os modelos específicos que implantamos.

1. Clique na opção **Implantações de modelo** na barra lateral (menu à esquerda) do recurso Azure OpenAI.
1. Na página de destino, clique em **Ir para o portal Microsoft Foundry** (ou **Gerenciar Implantações**, dependendo do tipo do seu recurso)

Isso o levará ao portal Microsoft Foundry, onde encontraremos os outros valores conforme descrito abaixo.

## Configurar Azure OpenAI: Pelo portal Microsoft Foundry

1. Navegue até o [portal Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **a partir do seu recurso** conforme descrito acima.
1. Clique na aba **Implantações** (barra lateral, à esquerda) para ver os modelos atualmente implantados.
1. Se o modelo desejado não estiver implantado, use **Implantar modelo** para implantá-lo a partir do [catálogo de modelos](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Você precisará de um modelo de _geração de texto_ - recomendamos: **gpt-5-mini**
1. Você precisará de um modelo de _embedding de texto_ - recomendamos **text-embedding-3-small**

Agora atualize as variáveis de ambiente para refletir o _nome da Implantação_ usado. Normalmente será o mesmo nome do modelo, a menos que você o tenha alterado explicitamente. Então, como exemplo, você pode ter:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Não esqueça de salvar o arquivo .env quando terminar**. Agora você pode sair do arquivo e retornar às instruções para executar o notebook.

## Configurar OpenAI: Pelo Perfil

Sua chave de API OpenAI pode ser encontrada na sua [conta OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Se não tiver uma, pode criar uma conta e gerar uma chave de API. Depois de obtê-la, use-a para preencher a variável `OPENAI_API_KEY` no arquivo `.env`.

## Configurar Hugging Face: Pelo Perfil

Seu token Hugging Face pode ser encontrado no seu perfil em [Tokens de Acesso](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Não publique ou compartilhe isso publicamente. Em vez disso, crie um token novo para uso neste projeto e copie-o no arquivo `.env` sob a variável `HUGGING_FACE_API_KEY`. _Nota:_ Isso tecnicamente não é uma chave de API, mas é usado para autenticação, então mantemos essa nomenclatura para consistência.

## Configurar Microsoft Foundry Models: Pelo Portal

> **Observação:** O Microsoft Foundry Models oferece um catálogo de modelos de vários provedores. O uso não é necessariamente gratuito: verifique a cobrança da assinatura, os preços dos modelos e as cotas. Os exemplos existentes do curso usam o SDK padrão da OpenAI por meio do endpoint `/openai/v1/` de um recurso.

1. Acesse o [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) e crie (ou abra) um projeto do Foundry.
1. Explore o [catálogo de modelos](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) e implante um modelo, por exemplo `gpt-5-mini`.
1. Na página **Visão geral** do projeto, copie o **endpoint** e a **chave de API**.
1. Use o valor da chave para `AZURE_INFERENCE_CREDENTIAL` e a URL base do recurso para `AZURE_INFERENCE_ENDPOINT` no seu arquivo `.env` - apenas `https://<resource-name>.services.ai.azure.com`, sem nenhum sufixo `/models` ou `/api/projects/...`. Os exemplos acrescentam `/openai/v1/` a ela e usam o SDK `openai`, então o mesmo endpoint funciona para modelos OpenAI (por exemplo, `gpt-5-mini`) e outros modelos do catálogo (por exemplo, `Llama-3.3-70B-Instruct`).

### Lição 17: configuração de agente sem chave

[Lição 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) usa o **endpoint do
projeto**, não a URL base do recurso acima. Ele requer Python 3.11+ (ou o SDK do .NET 8
), uma implantação de modelo e uma identidade do Entra com a função **Foundry User**
(anteriormente **Azure AI User**) no
escopo apropriado. A criação de recursos/implantações requer permissões adicionais.
Siga o [guia de início rápido do recurso do Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Execute `az login`, selecione sua assinatura e copie o
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) da Lição 17 para `.env` nesse diretório da lição:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Instale os requisitos fixados da lição em vez de adicionar o Agent Framework ao
ambiente de todo o curso. Os exemplos usam `AzureCliCredential` em Python e
`DefaultAzureCredential` em .NET. Para aplicações implantadas, configure explicitamente uma
identidade gerenciada. Não é necessária nenhuma chave de API de modelo ou credencial do GitHub.

## Provedores Offline / Locais

Se preferir não usar uma assinatura na nuvem, você pode rodar modelos compatíveis de código aberto diretamente no seu dispositivo:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - ambiente de execução local da Microsoft. Ele seleciona automaticamente o melhor provedor de execução (NPU, GPU ou CPU) e expõe um endpoint compatível com OpenAI, para que você possa reutilizar a maior parte do código exemplo deste curso com mudanças mínimas. Veja a [documentação Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) para começar, ou instale com `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - uma alternativa popular para rodar modelos abertos como Llama, Phi, Mistral e Gemma localmente.


Veja [Lição 19: Construindo com SLMs](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) para exemplos práticos usando ambas as opções.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->