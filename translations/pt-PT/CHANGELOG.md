# Registo de alterações

Todas as alterações relevantes ao currículo Generative AI for Beginners estão documentadas neste ficheiro.

O formato baseia-se em [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Como se trata de um
currículo de aprendizagem e não de um pacote de software com versões, as entradas estão agrupadas por data.

## [2026-12-04] — Atualização do desenvolvimento de agentes da Lição 17

### Alterações

- O Microsoft Agent Framework passou a ser a estrutura principal da Lição 17, substituindo os tutoriais antigos de
  executor e de projetos de investigação por Foundry Models, ciclos de vida de agentes geridos,
  permissões de ferramentas, observabilidade e um fluxo de trabalho para uma startup de educação.
- Adicionadas amostras fixadas para Python 3.11+ e um equivalente em .NET com Entra ID, ferramentas tipadas
  e sessões persistidas; atualizadas as orientações de configuração partilhadas e o texto alternativo das imagens.
- Assinaladas as traduções geradas e os metadados das imagens para regeneração pelo fluxo de trabalho;
  os ficheiros traduzidos permanecem inalterados.

## [2026-11-03] — Migração do SDK Azure AI Inference descontinuado

### Alterações

- O `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK beta foi
  [descontinuado em 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  As amostras de Microsoft Foundry Models nas lições 04, 06, 07, 08, 11 e 21 (`githubmodels-*` e
  `js-githubmodels`) passam agora a utilizar o `openai` SDK estável com o endpoint `/openai/v1/` do Foundry:
  `client.responses.create()` para `gpt-5-mini`, e `client.chat.completions.create()` para as demonstrações de
  Llama `temperature` e os modelos Llama da lição 21. A amostra JS de chamada de ferramentas da lição 11 utiliza agora a
  API Responses `function_call` / `function_call_output` itens.
- `AZURE_INFERENCE_ENDPOINT` é agora o URL base do recurso Foundry
  (`https://<resource-name>.services.ai.azure.com`, sem `/models` sufixo); as amostras acrescentam `/openai/v1/`.
- Removido `azure-ai-inference` do `requirements.txt`, `pyproject.toml`, e o contentor de desenvolvimento
  ambiente, e `@azure-rest/ai-inference` / `@azure/core-auth` dos ficheiros raiz e
  `js-githubmodels` `package.json` ficheiros. O limite mínimo de Python foi elevado para `openai` API Responses `>=1.66.0` (API Responses).

## [2026-07-16] — Validação de conteúdo + recursos de imagem da Lição 09

### Alterações

- **Lição 10 (aplicações de IA com pouco código):** atualizadas duas ligações descontinuadas de `docs.microsoft.com/powerapps/...` Dataverse
  para as atuais `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (verificadas e ativas).
- **Lição 17 (agentes de IA):** modernizado um exemplo de modelo desatualizado (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) e um nome de implementação de marcador de posição na amostra Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Raiz `README.md`:** adicionado o `?WT.mc_id=academic-105485-koreyst` ID de acompanhamento em falta à ligação
  *Microsoft for Startups* .
- **Recursos de imagem da Lição 09** regenerados com o `gpt-image` modelo: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, e
  `images/startup.png` (o par antes/depois do exemplo de edição foi criado através de uma/chamada real
  `client.images.edit` com uma máscara gerada).

### Validado

- Auditados os READMEs das lições 01, 03, 05, 12, 14 e 16 — todos atualizados com (a nomenclatura e as ligações corretas do Microsoft Foundry
  ; não foram necessárias alterações.); não foram necessárias alterações.
- Executada uma validação completa de Markdown em todos os 41 ficheiros Markdown do repositório (excluindo traduções) para detetar
  caminhos de documentação obsoletos, `/en-us/` localizações Microsoft, nomes de/modelos de produtos desatualizados, IDs de acompanhamento em falta
  e ligações relativas/a imagens inválidas. Apenas a lacuna do ID de acompanhamento de *Microsoft for Startups* exigiu ação; todos os outros sinalizadores foram confirmados como falsos positivos
  ; os restantes sinalizadores foram confirmados como falsos positivos (ligações de traduções geradas automaticamente,
  marcadores de posição comentados e URLs estruturais de terceiros `/en/` URLs estruturais).

## [2026-07-15] — Lição 09 (Aplicações de imagem) Reescrita para modelos GPT Image

### Alterações

- **Reescrita da lição 09 «Criar aplicações de geração de imagens"** com base na atual **`gpt-image`**
  família de modelos (predefinida **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` também GA), substituindo o
  conteúdo antigo de DALL·E 2/3. Principais correções:
  - `gpt-image` os modelos devolvem a imagem em formato **base64 (`b64_json`)**, e não como URL. Todas as amostras foram atualizadas para
    `base64.b64decode(...)` em vez de transferirem um `url` com `requests`.
  - Atualizada a versão da API de imagem para `2025-04-01-preview`.
  - Substituída a secção inventada sobre «temperatura» (os modelos de imagem não aceitam `temperature`) e o conteúdo exclusivo de
    imagem DALL·E-2 **variações** por uma secção sobre **edição de imagens** (máscara/preenchimento de áreas) .
  - Atualizados `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, ambos os
    blocos de notas de trabalhos (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)e o bloco de notas .NET `.dib` bloco de notas.

### Removido

- Eliminada a `python/aoai-app-variation.py` e as `python/oai-app-variation.py` amostras
  (`images.create_variation` é exclusivo de DALL·E-2 e não é suportado por `gpt-image`).
- Eliminados 4 recursos de imagem órfãos associados à secção removida de comparação de temperaturas
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Removida a dependência `requests` desnecessária das amostras e dos requisitos de Python da lição.

### Validado

- Executado `aoai-app.py` de ponta a ponta com um modelo `gpt-image-1.5` implementado e confirmado que o fluxo de descodificação
  e gravação/produz um PNG. Confirmou-se que os blocos de notas são JSON válido.

## [2026-07-14] — Atualização do modelo predefinido + Orientações sobre modelos de raciocínio

### Alterações

- **Modelo de chat predefinido `gpt-4o-mini` → `gpt-5-mini`** nas amostras executáveis do currículo,
  documentação e configuração. A alteração foi motivada pelo estado do ciclo de vida dos modelos: no Microsoft Foundry,
  `gpt-4o-mini` (é descontinuado em 2026-10-01) e toda a família `gpt-4.1` de modelos (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`é descontinuada em 2026-10-14) estão **em descontinuação**, enquanto a **família GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) está geralmente disponível** (é descontinuado em 2027-02-06). Atualizados:
  - `.env.copy`, `00-course-setup/03-providers.md` (implementação recomendada e `az cognitiveservices`
    comandos de implementação), bem como os READMEs das lições 04, 06, 07 e 15.
  - Amostras de Python na lição 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) e scripts da lição 08.
  - TypeScript / amostras de JavaScript nas lições 06, 07 e 11, e os `.dib` blocos de notas .NET das
    lições 06 e 07.
  - Blocos de notas de trabalhos nas lições 04, 06, 07 e 11 (células de código), além de `shared/python/api_utils.py`
    exemplos de docstrings.
- **Orientações sobre parâmetros de modelos de raciocínio (novo).** `gpt-5-mini` é um modelo de *raciocínio* : não **suporta**
  e utiliza `temperature`/`top_p`, recorrendo a `max_completion_tokens` (conclusões de chat) /
  `max_output_tokens` (API Responses) em vez disso `max_tokens`. Assim:
  - Removido `temperature`/`top_p`/`max_tokens` das amostras que agora utilizam por predefinição `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, README de RAG da lição 15).
  - Adicionada uma **"Os modelos de raciocínio não utilizam `temperature`"** nota à lição 06, que explica que
    os modelos de raciocínio são orientados através de **engenharia de prompts + controlos de raciocínio** em vez de
    parâmetros de amostragem, embora `temperature`/`top_p` continuem a ser válidos em modelos sem raciocínio
    (GPT-4.x, Mistral, Llama, Phi, modelos abertos).
- **`gpt-5-mini` não é utilizado no tutorial de ajuste fino (lição 18).** O GPT-5 só suporta
  ajuste fino por reforço (RFT); o tutorial de ajuste fino supervisionado da lição 18 (SFT) mantém
  `gpt-4.1-mini`, que suporta SFT/DPO.
- **As demonstrações de temperatura utilizam um modelo Llama.** Para continuar a ensinar `temperature` (que os modelos de raciocínio
  rejeitam), é utilizado um modelo `Llama-3.3-70B-Instruct` através do endpoint Foundry Models. Adicionada uma nova variável
  `AZURE_INFERENCE_CHAT_MODEL` a `.env.copy`; os blocos de notas da lição 04 e/06 `githubmodels` o
  a `06` `js-githubmodels` amostra leem-na (recorrendo a `Llama-3.3-70B-Instruct`) e mantêm as suas
  `temperature`/`top_p`/`max_tokens` demonstrações.
- **JS / Amostras .NET atualizadas para GPT-5.** Removido `temperature`/`top_p`/`max_tokens` das amostras GPT-5
  amostras (`06` `recipe-app` TypeScript, `06` `.dib` .NET — o que também aumenta `MaxOutputTokenCount`
  para que a saída de raciocínio não seja truncada). A `06` `js-githubmodels` amostra utiliza agora Llama para manter a sua
  demonstração de temperatura. A `.dib` nota indica que `Azure.AI.Inference` + um modelo Llama é a forma de
  demonstrar `Temperature` em .NET.
- Mantidos `gpt-4o-mini` / `gpt-5-mini` onde continuam corretos: `tiktoken` referências à codificação de tokens
  listas de disponibilidade no catálogo de modelos e modelos de voz da lição 02 (`gpt-4o-transcribe`).
- As amostras da lição 20 (Mistral) e da lição 21 (Meta) mantêm `temperature`/`max_tokens` porque têm como alvo
  modelos Mistral/e Llama, que suportam esses parâmetros.

## [2026-07-06] — Atualização de modernização de conteúdo

Uma ampla atualização para manter o currículo correto para 2026: APIs modernas, nomes atuais de produtos e
modelos, orientações atualizadas sobre fornecedores e novas ferramentas para a experiência dos programadores.

### Adicionado

- **Microsoft Agent Framework** secção na lição `17-ai-agents` que abrange agentes de chat individuais,
  ferramentas,/chamadas de funções, Azure OpenAI (Microsoft Foundry) configuração e orquestração de fluxos de trabalho
  multiagente (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** documentado como fornecedor offline / no dispositivo (juntamente com Ollama) em
  `00-course-setup/03-providers.md` e na lição `19-slm`.
- **Fluxos de trabalho de integração contínua**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (aplicados ao `shared/`
    módulo mantido, consultivos no resto do currículo), uma execução consultiva de ESLint e uma tarefa pytest.
  - `.github/workflows/security.yml` — Análise CodeQL (Python + JavaScript/TypeScript) e
    revisão de dependências em pedidos de pull.
- **Conjunto de testes** em `tests/` — 41 testes pytest que abrangem o módulo de utilitários partilhado.
- **Competência de migração de Azure OpenAI → API Responses** em
  `.github/skills/azure-openai-to-responses/` utilizada para orientar a migração da API.

### Alterações

- **API Chat Completions → API Responses** em todas as amostras de chat Python e TypeScript
  (`client.responses.create(...)` → `response.output_text`), incluindo as lições 04, 06, 07, 11,
  15 e 18, bem como os respetivos READMEs.
- **GitHub Models → Microsoft Foundry Models** ao longo do texto, das ligações e dos exemplos. GitHub Models
  será descontinuado no final de julho de 2026; os exemplos apontam agora para o catálogo de modelos do Microsoft Foundry e utilizam
  as `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` variáveis de ambiente.
- **`.env.copy`, `AGENTS.md`, e a documentação do fornecedor** atualizada para refletir que o Azure OpenAI faz agora parte
  do Microsoft Foundry, e a versão predefinida da API foi atualizada para `2024-10-21`.
- **exemplos de TypeScript** (lições 06, 07, 08, 11) migrados do SDK beta preterido `@azure/openai`
  para o `openai` pacote (as aplicações de chat utilizam a Responses API; a aplicação de pesquisa utiliza o cliente de
  embeddings).
- **.cadernos .NET** (`dotnet/*.dib`) padronizados com `Azure.AI.OpenAI` **2.1.0**: as lições 06 e 07
  utilizam a `ChatClient` API, a lição 08 utiliza `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)e
  a lição 09 utiliza `ImageClient` (`GenerateImage`) com `gpt-image-1`, substituindo o legado
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` de `1.0.0-beta.9`.
- **Modernização dos nomes dos produtos**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (lições 14, 16, 17) e "Bing" → **Microsoft Copilot** (lição 12), quando se referiam aos
  produtos atuais.
- **DevContainer** (`.devcontainer/`) inclui agora Pylance, Black, Ruff, ESLint, Prettier e Copilot
  extensões, ativa a formatação ao guardar e instala `ruff`, `black`, `mypy`, e `pytest` para que as verificações de CI
  possam ser reproduzidas localmente.
- **Geração de imagens** (lição 09) recomenda `gpt-image-1` para o Azure (o catálogo do Azure deixou de incluir
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** atualizado para refletir o trabalho concluído (migração da API, CI,
  DevContainer, testes) e informações atuais (as traduções são geradas automaticamente pelo
  Azure Co-op Translator; a Assistants API foi substituída pela Responses API).

### Corrigido

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` devolve agora uma
  cadeia vazia para uma entrada composta apenas por espaços em branco, em vez de gerar um erro «demasiado curto» (em consonância com o
  `None` caso). Identificado e abrangido pela nova bateria de testes.
- **Exemplos de imagens da lição 09** — corrigidos erros reais: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  e uma variável que ocultava o `openai` módulo.
- **Caderno RAG da lição 15** — configuração do cliente reparada, elemento removido substituído `DataFrame.append`
  por `pd.concat`e utilização do SDK legado modernizada.
- Obsoletos / nomes de modelos descontinuados (`gpt-3.5-turbo`, `gpt-35-turbo`) substituídos `gpt-4o-mini`
  nos exemplos ativos; os resultados históricos de fine-tuning da lição 18 foram preservados e anotados
  em vez de serem reescritos.

### Obsoletos / Notas

- **Exemplos do Microsoft Foundry Models** que utilizam o `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — os `githubmodels-*` e os `js-githubmodels` exemplos e lições 19, 20,
  e 21 — continuam a utilizar a Model Inference API, que não **suporta a** Responses API. Estes são
  mantidos intencionalmente nesse SDK.
- `AzureOpenAI()` é mantido intencionalmente quando continua a ser adequado (embeddings e geração de imagens),
  uma vez que esses fluxos de trabalho não fazem parte da migração para a Responses API.
- `text-embedding-ada-002` as referências são mantidas quando um índice de embeddings pré-calculado depende delas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->