# Registro de alterações

Todas as alterações relevantes no currículo de IA Generativa para Iniciantes estão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Como este é um
currículo de aprendizagem, e não um pacote de software versionado, as entradas são agrupadas por data.

## [2026-12-04] — Atualização do desenvolvimento de agentes da lição 17

### Alterado

- O Microsoft Agent Framework passou a ser o framework principal da lição 17, substituindo os tutoriais antigos
  sobre executores e projetos de pesquisa por Foundry Models, ciclos de vida gerenciados de agentes,
  permissões de ferramentas, observabilidade e um fluxo de trabalho para uma startup de educação.
- Foram adicionados exemplos com Python 3.11+ e versões de dependências fixadas e um equivalente em .NET usando Entra ID, ferramentas tipadas
  e sessões persistidas; as orientações de configuração compartilhadas e o texto alternativo das imagens foram atualizados.
- As traduções geradas e os metadados das imagens foram sinalizados para regeneração pelo fluxo de trabalho;
  os arquivos traduzidos permanecem inalterados.

## [2026-11-03] — Migração do Azure AI Inference SDK descontinuado

### Alterado

- O SDK beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) foi
  [descontinuado em 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Os exemplos do Microsoft Foundry Models nas lições 04, 06, 07, 08, 11 e 21 (`githubmodels-*` e
  `js-githubmodels`) agora usam o SDK estável `openai` com o endpoint do Foundry `/openai/v1/` :
  `client.responses.create()` para `gpt-5-mini`, e `client.chat.completions.create()` para as
  demonstrações de Llama `temperature` e os modelos Llama da lição 21. O exemplo JS de chamada de ferramentas da lição 11 agora usa
  itens da Responses API `function_call` / `function_call_output` .
- `AZURE_INFERENCE_ENDPOINT` agora é a URL base do recurso Foundry
  (`https://<resource-name>.services.ai.azure.com`, sem o sufixo `/models` .); os exemplos acrescentam `/openai/v1/`.
- Foi removido `azure-ai-inference` de `requirements.txt`, `pyproject.toml`, e do ambiente
  do contêiner de desenvolvimento, e `@azure-rest/ai-inference` / `@azure/core-auth` da raiz e dos arquivos
  `js-githubmodels` `package.json` . A versão mínima do Python `openai` foi elevada para `>=1.66.0` (Responses API).

## [2026-07-16] — Validação de conteúdo e arquivos de imagem da lição 09

### Alterado

- **Lição 10 (aplicativos de IA com pouco código):** dois links descontinuados do `docs.microsoft.com/powerapps/...` Dataverse
  foram atualizados para o link atual `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (verificado e ativo).
- **Lição 17 (agentes de IA):** um exemplo de modelo desatualizado foi modernizado (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) e um nome de implantação provisório foi atualizado no exemplo do Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Na raiz, `README.md`:** foi adicionado o ID de rastreamento `?WT.mc_id=academic-105485-koreyst` ausente ao link do
  *Microsoft for Startups* .
- **Arquivos de imagem da lição 09** foram gerados novamente com o modelo `gpt-image` : `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, e
  `images/startup.png` (o par de imagens de antes/depois do exemplo de edição foi produzido por meio de uma chamada real a
  `client.images.edit` com uma máscara gerada).

### Validado

- Os READMEs das lições 01, 03, 05, 12, 14 e 16 foram auditados — todos estão atualizados (com nomes e links corretos do Microsoft Foundry
  .); nenhuma alteração foi necessária.
- Foi executada uma validação completa de Markdown em todos os 41 arquivos Markdown do repositório (excluindo traduções) para identificar
  caminhos de documentação descontinuados, `/en-us/` localidades da Microsoft, nomes de produtos/modelos desatualizados, IDs de rastreamento
  ausentes e links relativos quebrados/imagens. Apenas a ausência de um ID de rastreamento do *Microsoft for Startups* exigiu uma ação;
  todos os demais alertas foram confirmados como falsos positivos (links de tradução gerados automaticamente,
  marcadores provisórios comentados e URLs estruturais de `/en/` terceiros).

## [2026-07-15] — Reescrita da lição 09 (Aplicações de imagem) para modelos GPT Image

### Alterado

- **A lição 09 "Construindo aplicativos de geração de imagens"** foi reescrita com foco na família atual de modelos **`gpt-image`**
  . (padrão **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` também em disponibilidade geral), substituindo o conteúdo antigo sobre
  DALL·E 2/3. Principais correções:
  - `gpt-image` os modelos retornam a imagem em **base64 (`b64_json`)**, e não como URL. Todos os exemplos foram atualizados para usar
    `base64.b64decode(...)` em vez de baixar um `url` com `requests`.
  - A versão da API de imagens foi atualizada para `2025-04-01-preview`.
  - A seção inventada sobre "temperatura" foi substituída (modelos de imagem não aceitam `temperature`) e o
    conteúdo sobre **variações** de imagem exclusivo do DALL·E 2 foi substituído por uma seção de **edição de imagens** (máscara/inpainting) .
  - Foram atualizados `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, os dois
    notebooks de exercícios (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)e o notebook .NET `.dib` .

### Removido

- Foram excluídos os exemplos obsoletos `python/aoai-app-variation.py` e `python/oai-app-variation.py` .
  (`images.create_variation` é exclusivo do DALL·E 2 e não é compatível com `gpt-image`).
- Foram excluídos 4 arquivos de imagem órfãos vinculados à seção removida de comparação de temperatura
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Foi removida a dependência desnecessária `requests` dos exemplos Python e dos requisitos da lição.

### Validado

- Foi executado `aoai-app.py` de ponta a ponta com um modelo `gpt-image-1.5` implantado e foi confirmado que o fluxo de
  decodificação/salvamento em base64 produz um PNG. Os notebooks foram confirmados como JSON válido.

## [2026-07-14] — Atualização do modelo padrão e orientações sobre modelos de raciocínio

### Alterado

- **Modelo de chat padrão `gpt-4o-mini` → `gpt-5-mini`** nos exemplos executáveis,
  na documentação e na configuração do currículo. A alteração foi motivada pelo status do ciclo de vida dos modelos: no Microsoft Foundry,
  `gpt-4o-mini` (será descontinuado em 2026-10-01) e toda a família `gpt-4.1` . (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, serão descontinuados em 2026-10-14) estão em **descontinuação**, enquanto a **família GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) está em disponibilidade geral** (será descontinuado em 2027-02-06). Foram atualizados:
  - `.env.copy`, `00-course-setup/03-providers.md` (implantação recomendada e comandos de implantação `az cognitiveservices`
    .), além dos READMEs das lições 04, 06, 07 e 15.
  - Exemplos Python da lição 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) e scripts da lição 08.
  - Exemplos TypeScript / JavaScript das lições 06, 07 e 11, e os notebooks .NET `.dib` das
    lições 06 e 07.
  - Notebooks de exercícios das lições 04, 06, 07 e 11 (células de código), além dos exemplos de docstring `shared/python/api_utils.py`
    .
- **Orientações sobre parâmetros de modelos de raciocínio (novo).** `gpt-5-mini` é um modelo de *raciocínio* ele **não**
  oferece suporte a `temperature`/`top_p`e usa `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) em vez de `max_tokens`. Assim:
  - Foi removido `temperature`/`top_p`/`max_tokens` dos exemplos que agora usam por padrão `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, README de RAG da lição 15).
  - Foi adicionada uma observação **"Modelos de raciocínio não usam `temperature`"** à lição 06, explicando que
    modelos de raciocínio são orientados por **engenharia de prompt + controles de raciocínio** em vez de
    parâmetros de amostragem, enquanto `temperature`/`top_p` continuam válidos em modelos que não são de raciocínio
    (GPT-4.x, Mistral, Llama, Phi, modelos abertos).
- **`gpt-5-mini` não é usado no tutorial de ajuste fino (lição 18).** O GPT-5 oferece suporte apenas a
  ajuste fino por reforço (RFT); o tutorial de ajuste fino supervisionado da lição 18 (SFT) mantém
  `gpt-4.1-mini`, que oferece suporte a SFT/DPO.
- **Demonstrações de temperatura usam um modelo Llama.** Para continuar ensinando `temperature` (que modelos de raciocínio
  rejeitam), um modelo `Llama-3.3-70B-Instruct` é usado por meio do endpoint Foundry Models. Foi adicionada uma nova variável
  `AZURE_INFERENCE_CHAT_MODEL` a `.env.copy`; os notebooks da lição 04/06 `githubmodels` e
  o exemplo `06` `js-githubmodels` leem essa variável (usando como alternativa `Llama-3.3-70B-Instruct`) e mantêm suas demonstrações de
  `temperature`/`top_p`/`max_tokens` .
- **Exemplos JS / .NET atualizados para GPT-5.** Foi removido `temperature`/`top_p`/`max_tokens` dos exemplos GPT-5
  . (`06` `recipe-app` TypeScript, `06` `.dib` .NET — que também aumenta `MaxOutputTokenCount`
  para que a saída de raciocínio não seja truncada). O exemplo `06` `js-githubmodels` agora usa Llama para manter sua
  demonstração de temperatura. O `.dib` observa que `Azure.AI.Inference` + um modelo Llama é a forma de
  demonstrar `Temperature` em .NET.
- Foram mantidos `gpt-4o-mini` / `gpt-5-mini` onde continuam corretos: `tiktoken` referências à codificação de tokens
  , listas de disponibilidade do catálogo de modelos e modelos de fala da lição 02 (`gpt-4o-transcribe`).
- Os exemplos da lição 20 (Mistral) e da lição 21 (Meta) mantêm `temperature`/`max_tokens` porque usam modelos
  Mistral/Llama, que oferecem suporte a esses parâmetros.

## [2026-07-06] — Atualização e modernização do conteúdo

Uma ampla atualização para manter o currículo adequado a 2026: APIs modernas, nomes atuais de produtos e
modelos, orientações atualizadas para provedores e novas ferramentas para melhorar a experiência de desenvolvimento.

### Adicionado

- **Microsoft Agent Framework** seção na lição `17-ai-agents` que aborda agentes individuais de chat,
  ferramentas/chamada de funções, configuração do Azure OpenAI (Microsoft Foundry) e orquestração de fluxos de trabalho
  com múltiplos agentes (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** documentado como um provedor offline / local no dispositivo (ao lado do Ollama) em
  `00-course-setup/03-providers.md` e na lição `19-slm`.
- **Fluxos de trabalho de integração contínua**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (obrigatórios no módulo `shared/`
    mantido, com alertas para o restante do currículo), uma verificação ESLint informativa e uma tarefa pytest.
  - `.github/workflows/security.yml` — análise CodeQL (Python + JavaScript/TypeScript) e
    revisão de dependências em pull requests.
- **Conjunto de testes** em `tests/` — 41 testes pytest que abrangem o módulo de utilitários compartilhado.
- **Habilidade de migração do Azure OpenAI para a Responses API** em
  `.github/skills/azure-openai-to-responses/` usada para orientar a migração de API.

### Alterado

- **Chat Completions API → Responses API** em todos os exemplos de chat em Python e TypeScript
  (`client.responses.create(...)` → `response.output_text`), incluindo as lições 04, 06, 07, 11,
  15 e 18, além de seus READMEs.
- **GitHub Models → Microsoft Foundry Models** em todo o texto, links e exemplos. O GitHub Models
  será descontinuado no final de julho de 2026; os exemplos agora apontam para o catálogo de modelos do Microsoft Foundry e usam
  as `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` variáveis de ambiente.
- **`.env.copy`, `AGENTS.md`, e a documentação do provedor** atualizada para refletir que o Azure OpenAI agora faz parte
  do Microsoft Foundry, e a versão padrão da API foi atualizada para `2024-10-21`.
- **Exemplos de TypeScript** (lições 06, 07, 08 e 11) migrados do `@azure/openai`
  SDK beta para o `openai` pacote (os aplicativos de chat usam a API Responses; o aplicativo de pesquisa usa o
  cliente de embeddings).
- **.notebooks .NET** (`dotnet/*.dib`) padronizados em `Azure.AI.OpenAI` **2.1.0**: lições 06 e 07
  usam a `ChatClient` API, a lição 08 usa `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), e
  a lição 09 usa `ImageClient` (`GenerateImage`) com `gpt-image-1`, substituindo o legado
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` de `1.0.0-beta.9`.
- **Modernização dos nomes dos produtos**: "Azure AI Studio / Azure AI Foundry **Microsoft Foundry**
  (lições 14, 16 e 17) e “Bing” → **Microsoft Copilot** (lição 12), onde se referiam aos
  produtos atuais.
- **DevContainer** (`.devcontainer/`) agora inclui Pylance, Black, Ruff, ESLint, Prettier e Copilot
  extensões, ativa a formatação ao salvar e instala `ruff`, `black`, `mypy`, e `pytest` para que as verificações de CI
  possam ser reproduzidas localmente.
- **Geração de imagens** (lição 09) recomenda `gpt-image-1` para o Azure (o catálogo do Azure removeu
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** atualizado para refletir o trabalho concluído (migração da API, CI,
  DevContainer, testes) e informações atuais (as traduções são produzidas automaticamente pelo
  Azure Co-op Translator; a API Assistants foi substituída pela API Responses).

### Corrigido

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` agora retorna uma
  string vazia para entradas que contêm apenas espaços em branco, em vez de gerar um erro de “muito curto” (em consonância com o
  `None` caso). Encontrado e coberto pelo novo conjunto de testes.
- **Exemplos de imagens da lição 09** — bugs reais corrigidos: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  e uma variável que sobrescrevia o `openai` módulo.
- **Notebook de RAG da lição 15** — corrigiu a configuração do cliente, substituiu o `DataFrame.append`
  por `pd.concat`, e modernizou o uso do SDK legado.
- Nomes de modelos / descontinuados (`gpt-3.5-turbo`, `gpt-35-turbo`) substituídos por `gpt-4o-mini`
  nos exemplos ativos; os resultados históricos de fine-tuning da lição 18 foram preservados e anotados
  em vez de reescritos.

### Obsoletos / Observações

- **Exemplos do Microsoft Foundry Models** que usam o `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — os `githubmodels-*` e `js-githubmodels` exemplos e as lições 19, 20,
  e 21 — continuam usando a API Model Inference, que **não** é compatível com a API Responses. Estes são
  mantidos intencionalmente nesse SDK.
- `AzureOpenAI()` é mantido intencionalmente quando ainda é apropriado (embeddings e geração de imagens),
  pois esses fluxos de trabalho não fazem parte da migração para a API Responses.
- `text-embedding-ada-002` as referências são mantidas quando um índice de embeddings pré-computado depende delas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->