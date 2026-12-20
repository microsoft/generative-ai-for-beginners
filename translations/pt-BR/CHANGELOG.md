# Registro de alterações

Todas as alterações relevantes no currículo Generative AI for Beginners estão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Como este é um
currículo de aprendizagem, e não um pacote de software com versões, as entradas são agrupadas por data.

## [2026-12-04] — Atualização do desenvolvimento de agentes da Lição 17

### Alterações

- Tornamos o Microsoft Agent Framework a estrutura principal da Lição 17, substituindo os tutoriais antigos de
  executor e projeto de pesquisa por Foundry Models, ciclos de vida de agentes gerenciados,
  permissões de ferramentas, observabilidade e um fluxo de trabalho de startup educacional.
- Adicionamos exemplos fixados no Python 3.11+ e um equivalente em .NET usando Entra ID, ferramentas tipadas
  e sessões persistidas; atualizamos as instruções compartilhadas de configuração e o texto alternativo das imagens.
- Sinalizamos traduções geradas e metadados de imagens para regeneração pelo fluxo de trabalho;
  os arquivos traduzidos permanecem inalterados.

## [2026-11-03] — Migração do SDK Azure AI Inference desativado

### Alterações

- O SDK beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) foi
  [desativado em 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Os exemplos de Microsoft Foundry Models nas lições 04, 06, 07, 08, 11 e 21 (`githubmodels-*` e
  `js-githubmodels`) agora usam o SDK estável `openai` com o endpoint do Foundry `/openai/v1/` :
  `client.responses.create()` para `gpt-5-mini`, e `client.chat.completions.create()` para as
  demonstrações com Llama `temperature` e os modelos Llama da Lição 21. O exemplo de chamada de ferramentas em JS da Lição 11 agora usa a
  API Responses `function_call` / `function_call_output` itens.
- `AZURE_INFERENCE_ENDPOINT` agora é a URL base do recurso Foundry
  (`https://<resource-name>.services.ai.azure.com`, sem `/models` sufixo); os exemplos acrescentam `/openai/v1/`.
- Removemos `azure-ai-inference` de `requirements.txt`, `pyproject.toml`, e o contêiner de desenvolvimento
  do ambiente, e `@azure-rest/ai-inference` / `@azure/core-auth` dos arquivos da raiz e
  `js-githubmodels` `package.json` Aumentamos o mínimo do Python `openai` para `>=1.66.0` (API Responses).

## [2026-07-16] — Validação de conteúdo + recursos de imagem da Lição 09

### Alterações

- **Lição 10 (aplicativos de IA com pouco código):** atualizamos dois links obsoletos do `docs.microsoft.com/powerapps/...` Dataverse
  para apontar para os atuais `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (verificados e ativos).
- **Lição 17 (agentes de IA):** modernizamos um exemplo de modelo desatualizado (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) e um nome de implantação de espaço reservado no exemplo do Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Raiz `README.md`:** adicionamos o `?WT.mc_id=academic-105485-koreyst` ID de rastreamento ausente ao link do
  *Microsoft for Startups* .
- **Recursos de imagem da Lição 09** regenerados com o `gpt-image` modelo: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, e
  `images/startup.png` (o par de antes e depois do exemplo de edição foi produzido por meio de uma chamada real/com uma máscara gerada
  `client.images.edit` pela chamada).

### Validado

- Auditamos os READMEs das lições 01, 03, 05, 12, 14 e 16 — todos estão atualizados (com a nomenclatura e os links corretos do Microsoft Foundry
  e); nenhuma alteração foi necessária.
- Executamos uma validação completa de Markdown em todos os 41 arquivos Markdown do repositório (sem incluir traduções) para verificar
  caminhos de documentação obsoletos, `/en-us/` localidades da Microsoft, nomes de produtos e/modelos desatualizados, IDs de rastreamento ausentes
  e links relativos quebrados/para imagens. Apenas a única *lacuna no ID de rastreamento do Microsoft for Startups* exigia ação; todos os outros alertas foram confirmados como falsos positivos:
  todos os demais alertas eram falsos positivos confirmados (links de tradução gerados automaticamente,
  espaços reservados comentados e URLs estruturais `/en/` de terceiros).

## [2026-07-15] — Lição 09 (Aplicações de imagem) Reformulação para modelos GPT Image

### Alterações

- **Reescrevemos a Lição 09, "Criando Aplicativos de Geração de Imagens"** com base na atual **`gpt-image`**
  família de modelos (padrão **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` também disponível em geral), substituindo o conteúdo
  antigo sobre DALL·E 2/e 3. Principais correções:
  - `gpt-image` os modelos retornam a imagem em **base64 (`b64_json`)**, e não como URL. Atualizamos todos os exemplos para
    `base64.b64decode(...)` em vez de baixar uma `url` com `requests`.
  - Atualizamos a versão da API de imagens para `2025-04-01-preview`.
  - Substituímos a seção fictícia sobre "temperatura" (os modelos de imagem não aceitam `temperature`) e o conteúdo exclusivo de
    imagens do DALL·E-2 sobre **variações** por uma seção sobre **edição de imagens** (máscara/preenchimento interno) .
  - Atualizamos `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, os dois
    notebooks de exercícios (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)e o `.dib` notebook do .NET.

### Removemos

- Excluímos os obsoletos `python/aoai-app-variation.py` e `python/oai-app-variation.py` exemplos
  (`images.create_variation` é exclusivo do DALL·E-2 e não tem suporte do `gpt-image`).
- Excluímos 4 recursos de imagem órfãos vinculados à seção removida de comparação de temperatura
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Removemos a dependência `requests` desnecessária dos exemplos e do arquivo requirements do Python da lição.

### Validado

- Executamos `aoai-app.py` de ponta a ponta com um modelo implantado `gpt-image-1.5` e confirmamos que o fluxo de decodificação e
  salvamento/de base64 produz um PNG. Os notebooks foram confirmados como JSON válido.

## [2026-07-14] — Atualização do modelo padrão + orientações sobre modelos de raciocínio

### Alterações

- **Modelo de chat padrão `gpt-4o-mini` → `gpt-5-mini`** nos exemplos executáveis do currículo,
  na documentação e na configuração. A mudança foi motivada pelo status do ciclo de vida dos modelos: no Microsoft Foundry,
  `gpt-4o-mini` (será desativado em 2026-10-01) e toda a família `gpt-4.1` de modelos (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, será desativada em 2026-10-14) estão **em processo de descontinuação**, enquanto a **família GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) está disponível em geral** (será desativada em 2027-02-06). Atualizamos:
  - `.env.copy`, `00-course-setup/03-providers.md` (a implantação recomendada e os `az cognitiveservices`
    comandos de implantação), além dos READMEs das lições 04, 06, 07 e 15.
  - Os exemplos de Python da Lição 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) e os scripts da Lição 08.
  - Os exemplos de TypeScript / e JavaScript nas lições 06, 07 e 11, e os `.dib` notebooks de .NET das
    lições 06 e 07.
  - Notebooks de exercícios nas lições 04, 06, 07 e 11 (células de código), além de `shared/python/api_utils.py`
    exemplos de docstrings.
- **Orientações sobre parâmetros de modelos de raciocínio (O novo).** `gpt-5-mini` é um modelo de *raciocínio* : ele não **oferece suporte**
  a `temperature`/`top_p`, e usa `max_completion_tokens` (conclusões de chat) /
  `max_output_tokens` (a API Responses) em vez da `max_tokens`. Portanto:
  - Removemos `temperature`/`top_p`/`max_tokens` dos exemplos que agora usam por padrão `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, e do README de RAG da Lição 15).
  - Adicionamos uma **"Os modelos de raciocínio não usam `temperature`"** observação à Lição 06 explicando que
    os modelos de raciocínio são orientados por **engenharia de prompts + controles de raciocínio** em vez de
    parâmetros de amostragem, enquanto `temperature`/`top_p` continuam válidos para modelos que não são de raciocínio
    (GPT-4.x, Mistral, Llama, Phi, modelos abertos).
- **`gpt-5-mini` não é usado no tutorial de ajuste fino (da Lição 18).** GPT-5 oferece suporte apenas a
  ajuste fino por reforço (RFT); o passo a passo de ajuste fino supervisionado da Lição 18 (SFT) mantém
  `gpt-4.1-mini`, que oferece suporte a SFT/e DPO.
- **As demonstrações de temperatura usam um modelo Llama.** Para continuar ensinando `temperature` (que os modelos de raciocínio
  rejeitam), usamos um modelo `Llama-3.3-70B-Instruct` por meio do endpoint Foundry Models. Adicionamos uma nova
  `AZURE_INFERENCE_CHAT_MODEL` variável a `.env.copy`; os/06 `githubmodels` notebooks da Lição 04 e
  o `06` `js-githubmodels` exemplo a leem (com fallback para `Llama-3.3-70B-Instruct`) e mantêm suas
  `temperature`/`top_p`/`max_tokens` demonstrações.
- **Exemplos de JS / e .NET atualizados para GPT-5.** Removemos `temperature`/`top_p`/`max_tokens` dos exemplos com GPT-5
  de (`06` `recipe-app` TypeScript, `06` `.dib` .NET — o que também aumenta `MaxOutputTokenCount`
  para que a saída de raciocínio não seja truncada). O `06` `js-githubmodels` exemplo agora usa Llama para manter sua
  demonstração de temperatura. O `.dib` observa que `Azure.AI.Inference` + um modelo Llama é a maneira de
  demonstrar `Temperature` no .NET.
- Mantivemos `gpt-4o-mini` / `gpt-5-mini` onde continuam precisas: `tiktoken` referências à codificação de tokens
  listas de disponibilidade no catálogo de modelos e modelos de fala da Lição 02 (`gpt-4o-transcribe`).
- Os exemplos da Lição 20 com (Mistral) e da Lição 21 com (Meta) mantêm `temperature`/`max_tokens` porque têm como alvo os modelos
  Mistral/e Llama, que oferecem suporte a esses parâmetros.

## [2026-07-06] — Atualização de modernização do conteúdo

Uma ampla atualização para manter o currículo preciso em 2026: APIs modernas, nomes atuais de produtos e
modelos, orientações atualizadas sobre provedores e novas ferramentas para a experiência de desenvolvimento.

### Adicionado

- **Microsoft Agent Framework** seção na lição `17-ai-agents` sobre agentes de chat individuais,
  ferramentas,/chamadas de função, Azure OpenAI, (Microsoft Foundry,) configuração e orquestração de fluxos de trabalho
  multiagente (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** documentado como provedor offline / no dispositivo (junto com Ollama) em
  `00-course-setup/03-providers.md` e na Lição `19-slm`.
- **Fluxos de trabalho de integração contínua**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (aplicados ao `shared/`
    módulo mantido e recomendados para o restante do currículo), uma verificação ESLint recomendada e uma tarefa pytest.
  - `.github/workflows/security.yml` — Análise CodeQL (Python + JavaScript/TypeScript) e
    revisão de dependências em solicitações de pull.
- **Conjunto de testes** com `tests/` — 41 testes pytest que abrangem o módulo de utilitários compartilhado.
- **Habilidade de migração da API Azure OpenAI → Responses API** em
  `.github/skills/azure-openai-to-responses/` usada para orientar a migração da API.

### Alterações

- **API Chat Completions → API Responses** em todos os exemplos de chat em Python e TypeScript
  (`client.responses.create(...)` → `response.output_text`), incluindo as lições 04, 06, 07, 11,
  15 e 18, além dos respectivos READMEs.
- **GitHub Models → Microsoft Foundry Models** em todo o texto, links e exemplos. O GitHub Models
  será descontinuado no fim de julho de 2026; os exemplos agora apontam para o catálogo de modelos do Microsoft Foundry e usam
  as `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` variáveis de ambiente.
- **`.env.copy`, `AGENTS.md`, e a documentação do provedor** atualizada para refletir que o Azure OpenAI agora faz parte
  do Microsoft Foundry, e a versão padrão da API foi atualizada para `2024-10-21`.
- **Exemplos em TypeScript** (lições 06, 07, 08, 11) migraram do SDK `@azure/openai`
  beta obsoleto para o `openai` pacote (os aplicativos de chat usam a API Responses; o aplicativo de busca usa o
  cliente de embeddings).
- **.NET notebooks** (`dotnet/*.dib`) padronizados em `Azure.AI.OpenAI` **2.1.0**: lições 06 e 07
  usam a `ChatClient` API, a lição 08 usa `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), e
  a lição 09 usa `ImageClient` (`GenerateImage`) com `gpt-image-1`, substituindo o legado
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` de `1.0.0-beta.9`.
- **Modernização dos nomes dos produtos**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (lições 14, 16, 17) e "Bing" → **Microsoft Copilot** (lição 12), quando se referiam aos
  produtos atuais.
- **DevContainer** (`.devcontainer/`) agora inclui Pylance, Black, Ruff, ESLint, Prettier e Copilot
  extensões, habilita a formatação ao salvar e instala `ruff`, `black`, `mypy`, e `pytest` para que as verificações de CI
  possam ser reproduzidas localmente.
- **Geração de imagens** (lição 09) recomenda `gpt-image-1` para o Azure (o catálogo do Azure deixou de oferecer
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** atualizados para refletir o trabalho concluído (migração da API, CI,
  DevContainer, testes) e informações atuais (as traduções são produzidas automaticamente pelo
  Azure Co-op Translator; a API Assistants foi substituída pela API Responses).

### Corrigido

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` agora retorna uma
  string vazia para entradas compostas apenas por espaços em branco, em vez de gerar um erro de "muito curto" (consistente com o
  `None` caso). Encontrado e coberto pela nova suíte de testes.
- **Exemplos de imagens da lição 09** — bugs reais corrigidos: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  e uma variável que ocultava o `openai` módulo.
- **Notebook de RAG da lição 15** — configuração do cliente corrigida, o `DataFrame.append`
  removido foi substituído por `pd.concat`e o uso do SDK legado foi modernizado.
- Obsoletos / nomes de modelos descontinuados (`gpt-3.5-turbo`, `gpt-35-turbo`) substituídos por `gpt-4o-mini`
  em exemplos ativos; os resultados históricos de fine-tuning da lição 18 foram preservados e anotados
  em vez de reescritos.

### Obsoletos / Notas

- **Exemplos do Microsoft Foundry Models** que usam o `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — os `githubmodels-*` e os `js-githubmodels` exemplos e as lições 19, 20,
  e 21 — continuam usando a API Model Inference, que **não** é compatível com a API Responses. Eles foram
  intencionalmente mantidos nesse SDK.
- `AzureOpenAI()` é mantido intencionalmente quando ainda é apropriado (embeddings e geração de imagens),
  pois esses fluxos de trabalho não fazem parte da migração para a API Responses.
- `text-embedding-ada-002` as referências são mantidas quando um índice de embeddings pré-calculado depende delas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->