# Escolher e configurar um fornecedor de LLM 🔑

As atribuições **podem** também ser configuradas para funcionar com uma ou mais implementações de modelos de linguagem de grande dimensão (LLM) através de um fornecedor de serviços compatível, como OpenAI, Azure ou Hugging Face. Estes disponibilizam um _ponto final alojado_ (API) a que podemos aceder programaticamente com as credenciais corretas (chave API ou token). Neste curso, abordamos estes fornecedores:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) com diversos modelos, incluindo a série GPT principal.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) para modelos OpenAI com foco na preparação para utilização empresarial
 - [Modelos do Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) para modelos da OpenAI, Meta, Mistral, Cohere, Microsoft e outros, com autenticação Microsoft Entra ID ou chave API do recurso, conforme suportado pelo ponto final
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) para modelos de código aberto e servidores de inferência
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ou [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) se preferir executar os modelos totalmente offline no seu próprio dispositivo, sem necessidade de uma subscrição na nuvem

**Terá de utilizar as suas próprias contas para estes exercícios**. As atribuições são opcionais, pelo que pode optar por configurar um, todos ou nenhum dos fornecedores, conforme os seus interesses. Algumas orientações para o registo:

| Registo | Custo | Chave API | Ambiente de testes | Comentários |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Preços](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Com base em projetos](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Sem código, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Disponíveis vários modelos |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Preços](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Início rápido do SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Início rápido do Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [É necessário pedir acesso antecipadamente](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Preços](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Configuração do projeto](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Ambiente de testes do Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | É necessária uma subscrição Azure; verifique os custos/de utilização das ferramentas, a elegibilidade para avaliação e as quotas |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Preços](https://huggingface.co/pricing) | [Tokens de acesso](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [O Hugging Chat tem um número limitado de modelos](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Gratuito (é executado no seu dispositivo) | Não necessário | [CLI local/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Totalmente offline, ponto final compatível com OpenAI |
| | | | | |

Siga as instruções abaixo para _configurar_ este repositório para utilização com diferentes fornecedores. As atribuições que exigem um fornecedor específico terão uma destas etiquetas no nome do ficheiro:

- `aoai` - requer ponto final e chave do Azure OpenAI
- `oai` - requer ponto final e chave da OpenAI
- `hf` - requer token da Hugging Face
- `githubmodels` - prefixo antigo do nome do ficheiro; estes exemplos migrados requerem um ponto final e uma chave do Microsoft Foundry Models

Pode configurar um, nenhum ou todos os fornecedores. As atribuições relacionadas simplesmente apresentarão um erro se não existirem as credenciais necessárias.

## Criar `.env` ficheiro

Partimos do princípio de que já leu as orientações acima, se registou junto do fornecedor relevante e obteve as credenciais de autenticação necessárias (API_KEY ou o token). No caso do Azure OpenAI, partimos também do princípio de que tem uma implementação válida de um serviço Azure OpenAI (ponto final) com pelo menos um modelo GPT implementado para conclusão de conversas.

O passo seguinte consiste em configurar as **variáveis de ambiente locais** da seguinte forma:

1. Procure na pasta raiz um `.env.copy` ficheiro que deverá ter um conteúdo semelhante a este:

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

2. Copie esse ficheiro para `.env` utilizando o comando abaixo. Este ficheiro é _ignorado pelo git_, para manter os segredos seguros.

   ```bash
   cp .env.copy .env
   ```

3. Preencha os valores (substituindo os marcadores de posição no lado direito de `=`) conforme descrito na secção seguinte.

4. (Opção) Se utilizar o GitHub Codespaces, pode guardar as variáveis de ambiente como _segredos do Codespaces_ associados a este repositório. Nesse caso, não precisará de configurar um ficheiro .env local. **No entanto, tenha em atenção que esta opção só funciona se utilizar o GitHub Codespaces.** Se utilizar o Docker Desktop, continuará a precisar de configurar o ficheiro .env.

## Preencher o `.env` ficheiro

Vejamos rapidamente os nomes das variáveis para perceber o que representam:

| Variável  | Descrição  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Este é o token de acesso de utilizador que configurou no seu perfil |
| OPENAI_API_KEY | Esta é a chave de autorização para utilizar o serviço em pontos finais que não sejam do Azure OpenAI |
| AZURE_OPENAI_API_KEY | Esta é a chave de autorização para utilizar esse serviço |
| AZURE_OPENAI_ENDPOINT | Este é o ponto final implementado para um recurso Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Este é o ponto final de implementação do modelo de _geração de texto_ Este é o ponto final de implementação do modelo |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Este é o ponto final de implementação do modelo de _incorporações de texto_ Este é o ponto final de implementação do modelo |
| AZURE_INFERENCE_ENDPOINT | Este é o ponto final base do seu recurso Microsoft Foundry (por exemplo `https://<resource-name>.services.ai.azure.com`), utilizado para o Microsoft Foundry Models. Os exemplos acrescentam-lhe `/openai/v1/` ao final |
| AZURE_INFERENCE_CREDENTIAL | Esta é a chave API do seu projeto Microsoft Foundry |
| | |

Nota: as duas últimas variáveis do Azure OpenAI indicam um modelo predefinido para conclusão de conversas (geração de texto) e pesquisa vetorial (por incorporações) respetivamente. As instruções para as configurar serão apresentadas nas atribuições relevantes.

## Configurar o Azure OpenAI: através do Portal

> **Nota:** O Azure OpenAI Service faz agora parte do [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Os recursos e as implementações continuam visíveis no Portal do Azure, mas a gestão diária dos modelos (implementações, ambientes de testes e monitorização) é agora feita no portal Foundry, em vez de no antigo «Azure OpenAI Studio» autónomo.

Os valores do ponto final e da chave do Azure OpenAI encontram-se no [Portal do Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) por isso, comecemos por aí.

1. Aceda ao [Portal do Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Clique na opção **Chaves e ponto final** na barra lateral (do menu à esquerda).
1. Clique em **Mostrar chaves** - deverá ver o seguinte: KEY 1, KEY 2 e Endpoint.
1. Utilize o valor KEY 1 para AZURE_OPENAI_API_KEY
1. Utilize o valor Endpoint para AZURE_OPENAI_ENDPOINT

Em seguida, precisamos dos pontos finais dos modelos específicos que implementámos.

1. Clique na opção **Implementações de modelos** na barra lateral (do menu à esquerda) do recurso Azure OpenAI.
1. Na página de destino, clique em **Aceder ao portal Microsoft Foundry** (ou **Gerir implementações**, consoante o tipo do seu recurso)

Irá aceder ao portal Microsoft Foundry, onde encontraremos os outros valores, conforme descrito abaixo.

## Configurar o Azure OpenAI: através do portal Microsoft Foundry

1. Aceda ao [portal Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **a partir do seu recurso** conforme descrito acima.
1. Clique no separador **Implementações** no (menu lateral à esquerda) para ver os modelos atualmente implementados.
1. Se o modelo pretendido ainda não estiver implementado, utilize **Implementar modelo** para o implementar a partir do [catálogo de modelos](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Precisará de um modelo de _geração de texto_ - recomendamos: **gpt-5-mini**
1. Precisará de um modelo de _incorporação de texto_ - recomendamos **text-embedding-3-small**

Agora, atualize as variáveis de ambiente para refletirem o _nome da implementação_ utilizado. Normalmente, será igual ao nome do modelo, a menos que o tenha alterado explicitamente. Por exemplo, poderá ter:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Não se esqueça de guardar o ficheiro .env quando terminar**. Pode agora sair do ficheiro e voltar às instruções para executar o bloco de notas.

## Configurar a OpenAI: através do perfil

A sua chave API da OpenAI encontra-se na sua [conta OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Se ainda não tiver uma conta, pode registar-se e criar uma chave API. Depois de obter a chave, pode utilizá-la para preencher a variável `OPENAI_API_KEY` no `.env` ficheiro.

## Configurar a Hugging Face: através do perfil

O seu token da Hugging Face encontra-se no seu perfil, em [Tokens de acesso](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Não publique nem partilhe estes dados. Em vez disso, crie um token novo para utilização neste projeto e copie-o para o `.env` ficheiro, na variável `HUGGING_FACE_API_KEY` . _Nota:_ Tecnicamente, não se trata de uma chave API, mas é utilizada para autenticação; por isso, mantemos essa convenção de nomenclatura para garantir a consistência.

## Configurar o Microsoft Foundry Models: através do Portal

> **Nota:** O Microsoft Foundry Models disponibiliza um catálogo de modelos de vários fornecedores. A utilização não é necessariamente gratuita: verifique a faturação da subscrição, os preços dos modelos e as quotas. Os exemplos existentes do curso utilizam o SDK padrão da OpenAI através do `/openai/v1/` ponto final de um recurso.

1. Aceda ao [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) e crie (ou abra) um projeto Foundry.
1. Explore o [catálogo de modelos](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) e implemente um modelo, por exemplo `gpt-5-mini`.
1. Na página **Descrição geral** do projeto, copie o **ponto final** e a **chave API**.
1. Utilize o valor da chave para `AZURE_INFERENCE_CREDENTIAL` e o URL base do recurso para `AZURE_INFERENCE_ENDPOINT` no seu `.env` ficheiro; apenas `https://<resource-name>.services.ai.azure.com`, sem qualquer sufixo `/models` ou `/api/projects/...` . Os exemplos acrescentam `/openai/v1/` ao final e utilizam o `openai` SDK, pelo que o mesmo ponto final funciona com modelos OpenAI (por exemplo `gpt-5-mini`) e com outros modelos do catálogo (por exemplo `Llama-3.3-70B-Instruct`).

### Lição 17: configuração de agente sem chave

[A Lição 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) utiliza o ponto final do **projeto
em vez do ponto final base do recurso acima. Requer Python 3.12+**, ou o SDK .NET 8 (do
SDK), uma implementação de modelo e uma identidade Entra com a função **Utilizador do Foundry** função
(anteriormente **Utilizador do Azure AI**) no
âmbito adequado. A criação de implementações de recursos/requer permissões adicionais.
Siga o [guia de início rápido do recurso Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Execute `az login`, selecione a sua subscrição e, em seguida, copie o
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) para `.env` no diretório dessa lição:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Instale os requisitos fixados da lição, em vez de adicionar o Agent Framework ao ambiente
geral do curso. Os exemplos utilizam `AzureCliCredential` em Python e
`DefaultAzureCredential` em .NET. Para aplicações implementadas, configure explicitamente uma identidade gerida. Não é necessária nenhuma chave API do modelo nem credencial do GitHub.
Não é necessária nenhuma chave API do modelo nem credencial do GitHub.

## Fornecedores offline / locais

Se preferir não utilizar uma subscrição na nuvem, pode executar modelos abertos compatíveis diretamente no seu dispositivo:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - o ambiente de execução no dispositivo da Microsoft. Seleciona automaticamente o melhor fornecedor de execução (NPU, GPU ou CPU) e disponibiliza um ponto final compatível com OpenAI, pelo que pode reutilizar a maior parte do código de exemplo deste curso com alterações mínimas. Consulte a [documentação do Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) para começar, ou instale com `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - uma alternativa popular para executar localmente modelos abertos como Llama, Phi, Mistral e Gemma.

Consulte [Lição 19: Desenvolvimento com SLMs](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) para ver exemplos práticos com ambas as opções.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->