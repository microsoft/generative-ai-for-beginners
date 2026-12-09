# Registo de alterações

Todas as alterações relevantes ao currículo Generative AI for Beginners são documentadas neste ficheiro.

O formato baseia-se em [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Por se tratar de um
currículo de aprendizagem e não de um pacote de software com versões, as entradas são agrupadas por data.

## [2026-12-04] — Atualização do desenvolvimento de agentes da Lição 17

### Alterado

- O Microsoft Agent Framework passou a ser a framework principal da Lição 17, substituindo os antigos
  tutoriais sobre executores e projetos de investigação por Foundry Models, ciclos de vida
  de agentes geridos, permissões de ferramentas, observabilidade e um fluxo de trabalho para uma start-up de educação.
- Adicionados exemplos com versão fixa para Python 3.11+ e um equivalente em .NET que utiliza Entra ID, ferramentas tipadas
  e sessões persistentes; atualizadas as instruções de configuração partilhadas e o texto alternativo das imagens.
- As traduções geradas e os metadados das imagens foram assinalados para regeneração no fluxo de trabalho;
  os ficheiros traduzidos permanecem inalterados.

## [2026-11-03] — Migração do Azure AI Inference SDK descontinuado

### Alterado

- O SDK beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) foi
  [descontinuado em 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Os exemplos de Microsoft Foundry Models nas lições 04, 06, 07, 08, 11 e 21 (`githubmodels-*` e
  `js-githubmodels`) utilizam agora o SDK estável `openai` com o endpoint `/openai/v1/` do Foundry:
  `client.responses.create()` para `gpt-5-mini`, e `client.chat.completions.create()` para as
  demonstrações de Llama `temperature` e os modelos Llama da lição 21. O exemplo JS de chamada de ferramentas da lição 11 utiliza agora
  itens da Responses API `function_call` / `function_call_output` .
- `AZURE_INFERENCE_ENDPOINT` é agora o URL de base do recurso Foundry
  (`https://<resource-name>.services.ai.azure.com`, sem o sufixo `/models` adicional); os exemplos acrescentam `/openai/v1/`.
- Removido `azure-ai-inference` de `requirements.txt`, `pyproject.toml`, do ambiente do contentor de desenvolvimento
  e `@azure-rest/ai-inference` / `@azure/core-auth` dos ficheiros da raiz e
  `js-githubmodels` `package.json` . Elevada a versão mínima de `openai` Python para `>=1.66.0` (Responses API).

## [2026-07-16] — Validação de conteúdos + recursos de imagem da Lição 09

### Alterado

- **Lição 10 (aplicações de IA de baixo código):** atualizadas duas ligações Dataverse `docs.microsoft.com/powerapps/...` descontinuadas
  para a ligação atual `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (verificada e ativa).
- **Lição 17 (agentes de IA):** modernizado um exemplo de modelo desatualizado (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) e um nome de implementação provisório no exemplo do Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Raiz `README.md`:** adicionado o ID de acompanhamento `?WT.mc_id=academic-105485-koreyst` em falta à ligação
  *Microsoft for Startups* .
- **Recursos de imagem da Lição 09** regenerados com o modelo `gpt-image` : `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`e
  `images/startup.png` (o par antes/depois do exemplo de edição foi produzido através de uma chamada real a
  `client.images.edit` com uma máscara gerada).

### Validado

- Auditados os ficheiros README das lições 01, 03, 05, 12, 14 e 16 — todos atualizados (designação e ligações corretas
  do Microsoft Foundry); não foram necessárias alterações.
- Executada uma validação Markdown completa em todos os 41 ficheiros Markdown do repositório (excluindo traduções) para detetar
  caminhos de documentação descontinuados, `/en-us/` localidades Microsoft, nomes de produtos/modelos desatualizados, IDs de acompanhamento
  em falta e ligações relativas quebradas/imagens. Apenas a ausência do ID de acompanhamento de *Microsoft for Startups* exigia intervenção;
  todos os outros alertas foram confirmados como falsos positivos (ligações de tradução geradas automaticamente,
  marcadores de posição comentados e URLs estruturais `/en/` de terceiros).

## [2026-07-15] — Reescrita da Lição 09 (Aplicações de imagem) para modelos GPT Image

### Alterado

- **Reescrita da lição 09 «Criar aplicações de geração de imagens"** com base na atual família de modelos **`gpt-image`**
  . (predefinição **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` também em disponibilidade geral), substituindo o conteúdo antigo de
  DALL·E 2/3. Principais correções:
  - `gpt-image` os modelos devolvem a imagem em **base64 (`b64_json`)**, não como URL. Atualizados todos os exemplos para
    `base64.b64decode(...)` em vez de transferir um `url` com `requests`.
  - Atualizada a versão da API de imagem para `2025-04-01-preview`.
  - Substituída a secção fictícia sobre «temperature» (os modelos de imagem não aceitam `temperature`) e o conteúdo sobre
    variações de imagem exclusivas do DALL·E-2 **,** por uma secção sobre **edição de imagens** (máscara/inpainting) .
  - Atualizados `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, ambos os
    notebooks dos exercícios (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), e o notebook .NET `.dib` .

### Removido

- Eliminados os exemplos obsoletos `python/aoai-app-variation.py` e `python/oai-app-variation.py` .
  (`images.create_variation` é exclusivo do DALL·E-2 e não é suportado por `gpt-image`).
- Eliminados 4 recursos de imagem órfãos associados à secção removida de comparação de temperatura
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Removida a dependência desnecessária `requests` dos exemplos Python e dos respetivos requisitos da lição.

### Validado

- Executado `aoai-app.py` de ponta a ponta com um modelo `gpt-image-1.5` implementado e confirmado que o processo de
  descodificação/gravação em base64 produz um PNG. Confirmado que os notebooks são JSON válido.

## [2026-07-14] — Atualização do modelo predefinido + orientações para modelos de raciocínio

### Alterado

- **Modelo de chat predefinido `gpt-4o-mini` → `gpt-5-mini`** nos exemplos executáveis,
  na documentação e na configuração do currículo. Esta alteração deveu-se ao estado do ciclo de vida dos modelos: no Microsoft Foundry,
  `gpt-4o-mini` (será descontinuado em 2026-10-01) e toda a família `gpt-4.1` de modelos (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`será descontinuada em 2026-10-14) estão em **descontinuação**, enquanto a **família GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) está em disponibilidade geral** (será descontinuado em 2027-02-06). Atualizados:
  - `.env.copy`, `00-course-setup/03-providers.md` (implementação recomendada e comandos de implementação `az cognitiveservices`
    de), e os ficheiros README das lições 04, 06, 07 e 15.
  - Exemplos Python da lição 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) e scripts da lição 08.
  - Exemplos TypeScript / JavaScript das lições 06, 07 e 11, e os `.dib` notebooks .NET das
    lições 06 e 07.
  - Notebooks dos exercícios das lições 04, 06, 07 e 11 (células de código), bem como exemplos de docstrings de `shared/python/api_utils.py`
    .
- **Orientações sobre parâmetros de modelos de raciocínio (novo).** `gpt-5-mini` é um modelo de *raciocínio* : **não**
  suporta `temperature`/`top_p`e utiliza `max_completion_tokens` (conclusões de chat) /
  `max_output_tokens` (Responses API) em vez de `max_tokens`. Assim:
  - Removidos `temperature`/`top_p`/`max_tokens` dos exemplos que agora utilizam por predefinição `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, README de RAG da lição 15).
  - Adicionada uma nota **"Os modelos de raciocínio não utilizam `temperature`"** à lição 06, explicando que
    os modelos de raciocínio são orientados através de **engenharia de prompts + controlos de raciocínio** em vez de
    parâmetros de amostragem, embora `temperature`/`top_p` continuem a ser válidos em modelos que não são de raciocínio
    (GPT-4.x, Mistral, Llama, Phi, modelos abertos).
- **`gpt-5-mini` não é utilizado no tutorial de ajuste fino (lição 18).** O GPT-5 suporta apenas
  ajuste fino por reforço (RFT); o tutorial de ajuste fino supervisionado da lição 18 (SFT) mantém
  `gpt-4.1-mini`, que suporta SFT/DPO.
- **As demonstrações de temperatura utilizam um modelo Llama.** Para continuar a ensinar `temperature` (que os modelos de raciocínio
  rejeitam), é utilizado um modelo `Llama-3.3-70B-Instruct` através do endpoint Foundry Models. Adicionada uma nova variável
  `AZURE_INFERENCE_CHAT_MODEL` a `.env.copy`; os notebooks da lição 04/06 `githubmodels` e
  o exemplo `06` `js-githubmodels` leem-na (recorrendo a `Llama-3.3-70B-Instruct`) e mantêm as respetivas demonstrações de
  `temperature`/`top_p`/`max_tokens` .
- **Exemplos JS / .NET atualizados para GPT-5.** Removidos `temperature`/`top_p`/`max_tokens` dos exemplos GPT-5
  . (`06` `recipe-app` TypeScript, `06` `.dib` .NET - que também aumenta `MaxOutputTokenCount`
  para que a saída do raciocínio não seja truncada). O exemplo `06` `js-githubmodels` utiliza agora Llama para manter a respetiva demonstração de temperatura
  . O ficheiro `.dib` assinala que `Azure.AI.Inference` + um modelo Llama é a forma de
  demonstrar `Temperature` em .NET.
- Mantidos `gpt-4o-mini` / `gpt-5-mini` onde continuam corretos: `tiktoken` referências à codificação
  de tokens, listas de disponibilidade do catálogo de modelos e modelos de fala da lição 02 (`gpt-4o-transcribe`).
- Os exemplos da lição 20 (Mistral) e da lição 21 (Meta) mantêm `temperature`/`max_tokens` porque se destinam a
  modelos Mistral/Llama, que suportam esses parâmetros.

## [2026-07-06] — Atualização e modernização de conteúdos

Uma atualização abrangente para manter o currículo correto para 2026: APIs modernas, nomes atuais de produtos e
modelos, orientações atualizadas sobre fornecedores e novas ferramentas para melhorar a experiência dos programadores.

### Adicionado

- **Microsoft Agent Framework** secção na lição `17-ai-agents` que aborda agentes de chat individuais,
  ferramentas/chamada de funções, configuração do Azure OpenAI (Microsoft Foundry) e orquestração de fluxos de trabalho
  com vários agentes (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** documentado como fornecedor offline / no dispositivo (a par do Ollama) em
  `00-course-setup/03-providers.md` e na lição `19-slm`.
- **Fluxos de trabalho de integração contínua**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (obrigatório no módulo `shared/`
    mantido, consultivo no resto do currículo), uma verificação consultiva do ESLint e uma tarefa pytest.
  - `.github/workflows/security.yml` — análise CodeQL (Python + JavaScript/TypeScript) e
    revisão de dependências em pull requests.
- **Conjunto de testes** em `tests/` — 41 testes pytest que abrangem o módulo de utilitários partilhado.
- **Competência de migração de Azure OpenAI → Responses API** em
  `.github/skills/azure-openai-to-responses/` utilizada para orientar a migração da API.

### Alterado

- **Chat Completions API → Responses API** em todos os exemplos de chat em Python e TypeScript
  (`client.responses.create(...)` → `response.output_text`), incluindo as lições 04, 06, 07, 11,
  15 e 18, bem como os respetivos ficheiros README.
- **GitHub Models → Microsoft Foundry Models** em todo o texto, ligações e exemplos. O GitHub Models
  será descontinuado no final de julho de 2026; os exemplos apontam agora para o catálogo de modelos do Microsoft Foundry e utilizam
  as `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` variáveis de ambiente.
- **`.env.copy`, `AGENTS.md`, e documentação dos fornecedores** atualizados para refletir que o Azure OpenAI faz agora parte
  do Microsoft Foundry, e a versão predefinida da API foi atualizada para `2024-10-21`.
- **Exemplos em TypeScript** (lições 06, 07, 08, 11) migrados do obsoleto `@azure/openai`
  SDK beta para o `openai` pacote (as aplicações de chat utilizam a Responses API; a aplicação de pesquisa utiliza o
  cliente de embeddings).
- **.NET notebooks** (`dotnet/*.dib`) normalizados para `Azure.AI.OpenAI` **2.1.0**: as lições 06 e 07
  utilizam a `ChatClient` API, a lição 08 utiliza `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), e
  a lição 09 utiliza `ImageClient` (`GenerateImage`) com `gpt-image-1`, substituindo os antigos
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` de `1.0.0-beta.9`.
- **Modernização dos nomes dos produtos**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (lições 14, 16, 17) e "Bing" → **Microsoft Copilot** (lição 12), nos casos em que esses nomes se referiam aos
  produtos atuais.
- **DevContainer** (`.devcontainer/`) inclui agora as extensões Pylance, Black, Ruff, ESLint, Prettier e Copilot,
  ativa a formatação ao guardar e instala `ruff`, `black`, `mypy`, e `pytest` para que as verificações de CI
  possam ser reproduzidas localmente.
- **Geração de imagens** (lição 09) recomenda `gpt-image-1` para o Azure (o catálogo do Azure deixou de incluir
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** atualizado para refletir o trabalho concluído (migração da API, CI,
  DevContainer, testes) e a situação atual (as traduções são produzidas automaticamente pelo
  Azure Co-op Translator; a Assistants API foi substituída pela Responses API).

### Corrigido

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` devolve agora uma
  cadeia vazia para entradas compostas apenas por espaços em branco, em vez de apresentar um erro de "demasiado curta" (em conformidade com o
  `None` caso). Detetado e abrangido pela nova suite de testes.
- **Exemplos de imagens da lição 09** — corrigidos erros reais: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  e uma variável que ocultava o `openai` módulo.
- **Notebook RAG da lição 15** — corrigida a configuração do cliente, substituído o removido `DataFrame.append`
  por `pd.concat`, e modernizada a utilização do SDK antigo.
- Obsoletos / nomes de modelos descontinuados (`gpt-3.5-turbo`, `gpt-35-turbo`) substituídos por `gpt-4o-mini`
  nos exemplos ativos; os resultados históricos de fine-tuning na lição 18 foram preservados e anotados
  em vez de reescritos.

### Obsoleto / Notas

- **Exemplos do Microsoft Foundry Models** que utilizam o `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — os exemplos `githubmodels-*` e `js-githubmodels` e as lições 19, 20,
  e 21 — continuam a utilizar a Model Inference API, que **não** suporta a Responses API. Estes foram
  intencionalmente mantidos nesse SDK.
- `AzureOpenAI()` é intencionalmente mantido onde continua a ser apropriado (embeddings e geração de imagens),
  uma vez que esses fluxos de trabalho não fazem parte da migração para a Responses API.
- `text-embedding-ada-002` referências são mantidas quando um índice de embeddings pré-calculado depende delas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->