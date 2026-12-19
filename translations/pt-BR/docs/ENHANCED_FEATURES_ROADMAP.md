# Roteiro de recursos aprimorados e melhorias

Este documento descreve aprimoramentos e melhorias recomendados para o currículo de IA generativa para iniciantes, com base em uma análise abrangente do código e nas melhores práticas do setor.

## Resumo executivo

A base de código foi analisada quanto à segurança, à qualidade do código e à eficácia educacional. Este documento apresenta recomendações para correções imediatas, melhorias de curto prazo e aprimoramentos futuros.

---

## 1. Aprimoramentos de segurança (Prioridade: crítica)

### 1.1 Correções imediatas (Concluído)

| Problema | Arquivos afetados | Status |
|-------|----------------|--------|
| Chave codificada diretamente SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Corrigido |
| Validação de env ausente | Vários arquivos JS/TS | Corrigido |
| Chamadas de função inseguras | `11-integrating-with-function-calling/js-githubmodels/app.js` | Corrigido |
| Vazamentos de identificadores de arquivo | `08-building-search-applications/scripts/` | Corrigido |
| Tempos limite de solicitação ausentes | `09-building-image-applications/python/` | Corrigido |

### 1.2 Recursos de segurança adicionais recomendados

1. **Exemplos de limitação de taxa**
   - Adicionar código de exemplo que mostre como implementar a limitação de taxa para chamadas de API
   - Demonstrar padrões de recuo exponencial

2. **Rotação de chaves de API**
   - Adicionar documentação sobre as melhores práticas para rotacionar chaves de API
   - Incluir exemplos de uso do Azure Key Vault ou de serviços semelhantes

3. **Integração com segurança de conteúdo**
   - Adicionar exemplos usando a API Azure Content Safety
   - Demonstrar padrões de moderação de entrada/e saída

---

## 2. Melhorias na qualidade do código

### 2.1 Arquivos de configuração adicionados

| Arquivo | Finalidade |
|------|---------|
| `.eslintrc.json` | JavaScript/Regras de lint para TypeScript |
| `.prettierrc` | Padrões de formatação de código |
| `pyproject.toml` | Configuração de ferramentas Python (Black, Ruff, mypy) |

### 2.2 Utilitários compartilhados criados

Novo `shared/python/` módulo com:
- `env_utils.py` - Tratamento de variáveis de ambiente
- `input_validation.py` - Validação e sanitização de entrada
- `api_utils.py` - Wrappers seguros para solicitações de API

### 2.3 Melhorias de código recomendadas

1. **Cobertura de dicas de tipo**
   - Adicionar dicas de tipo a todos os arquivos Python
   - Ativar o modo estrito do TypeScript em todos os projetos TS

2. **Padrões de documentação**
   - Adicionar docstrings a todas as funções Python
   - Adicionar comentários JSDoc a todas as funções/JavaScript e TypeScript

3. **Estrutura de testes**
   - Adicionar configuração do pytest e testes de exemplo _(concluído: configuração do pytest em `pyproject.toml`; testes de exemplo para os utilitários compartilhados em [`tests/`](../../../tests) executados em CI)_
   - Adicionar configuração do Jest para JavaScript/e TypeScript

---

## 3. Aprimoramentos educacionais

### 3.1 Novos tópicos de aula

1. **Segurança em aplicações de IA** (Aula 22 proposta)
   - Ataques de injeção de prompt e defesas
   - Gerenciamento de chaves de API
   - Moderação de conteúdo
   - Limitação de taxa e prevenção de abuso

2. **Implantação em produção** (Aula 23 proposta)
   - Conteinerização com Docker
   - Pipelines de CI/CD
   - Monitoramento e registro em log
   - Gerenciamento de custos

3. **Técnicas avançadas de RAG** (Aula 24 proposta)
   - Pesquisa híbrida (por palavra-chave + semântica)
   - Estratégias de reclassificação
   - RAG multimodal
   - Métricas de avaliação

### 3.2 Melhorias nas aulas existentes

| Aula | Melhoria recomendada |
|--------|------------------------|
| 06 - Geração de texto | Adicionar exemplos de respostas em streaming |
| 07 - Aplicações de chat | Adicionar padrões de memória de conversação |
| 08 - Aplicações de pesquisa | Adicionar comparação entre bancos de dados vetoriais |
| 09 - Geração de imagens | Adicionar exemplos de edição de imagem/e variação |
| 11 - Chamada de funções | Adicionar chamadas paralelas de funções |
| 15 - RAG | Adicionar comparação de estratégias de divisão em blocos |
| 17 - Agentes de IA | Adicionar orquestração multiagente |

---

## 4. Modernização de API

### 4.1 Padrões de API obsoletos (Migração concluída)

Todos os exemplos de Python e TypeScript **chat** foram migrados da API Chat Completions para a **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Padrão antigo | Novo padrão | Status |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Concluído |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Concluído |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` pacote `client.responses.create()` → `response.output_text` | Concluído |
| `df.append()` (pandas) | `pd.concat()` | Concluído |

> **Observação:** O beta `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) foi descontinuado em 26/08/2026. Os exemplos do Microsoft Foundry Models agora usam o `openai` SDK com o endpoint do Foundry `/openai/v1/` : `client.responses.create()` para modelos OpenAI como `gpt-5-mini`, e `client.chat.completions.create()` para modelos que não são da OpenAI (por exemplo, Llama) e as `temperature` demonstrações. `AzureOpenAI()` é mantido intencionalmente onde ainda é válido (embeddings e geração de imagens).

### 4.2 Novos recursos de API a demonstrar

1. **Saídas estruturadas** (OpenAI)
   - Modo JSON
   - Chamada de funções com esquemas estritos

2. **Recursos de visão**
   - Análise de imagens com GPT-4o (vision)
   - Prompts multimodais

3. **Ferramentas integradas da Responses API** (substitui a API Assistants legada)
   - Interpretador de código
   - Pesquisa em arquivos
   - Pesquisa na Web e ferramentas personalizadas

---

## 5. Melhorias na infraestrutura

### 5.1 CI/Aprimoramentos de CD

Implementado em [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): linting de Python/e formatação (Ruff + Black) é **aplicado** no módulo de utilitários mantido `shared/` e executado **em modo consultivo** no restante do currículo, além de uma verificação ESLint consultiva para JavaScript/e TypeScript. A configuração ilustrativa era:

```yaml
# .github/workflows/code-quality.yml
name: Code Quality

on: [push, pull_request]

jobs:
  python-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.10'
      - run: pip install ruff black mypy
      - run: ruff check .
      - run: black --check .

  js-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - run: npx eslint .
```

### 5.2 Verificação de segurança

Implementado em [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): análise CodeQL para Python e JavaScript/e TypeScript (em envios, solicitações pull e com uma programação semanal) além de uma revisão de dependências em solicitações pull. A configuração ilustrativa era:

```yaml
# .github/workflows/security.yml
name: Security Scan

on: [push, pull_request]

jobs:
  codeql:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: github/codeql-action/init@v3
        with:
          languages: javascript, python
      - uses: github/codeql-action/analyze@v3

  dependency-review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/dependency-review-action@v4
```

---

## 6. Melhorias na experiência do desenvolvedor

### 6.1 Aprimoramentos do DevContainer

Implementado em [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) e [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): o contêiner agora inclui as extensões Pylance, formatador Black, Ruff, ESLint, Prettier e Copilot, ativa a formatação ao salvar, configurada com as configurações Black/e Prettier do repositório, e instala as ferramentas de desenvolvimento (`ruff`, `black`, `mypy`, `pytest`) para que o [fluxo de trabalho de qualidade do código](../../../.github/workflows/code-quality.yml) possa ser reproduzido localmente. A `mcr.microsoft.com/devcontainers/universal` imagem base já inclui Python e Node, portanto não são necessários recursos adicionais. A configuração ilustrativa era:

```json
{
  "name": "Generative AI for Beginners",
  "image": "mcr.microsoft.com/devcontainers/universal:2",
  "features": {
    "ghcr.io/devcontainers/features/python:1": {
      "version": "3.11"
    },
    "ghcr.io/devcontainers/features/node:1": {
      "version": "20"
    }
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python",
        "ms-python.vscode-pylance",
        "ms-toolsai.jupyter",
        "dbaeumer.vscode-eslint",
        "esbenp.prettier-vscode",
        "github.copilot"
      ],
      "settings": {
        "python.formatting.provider": "black",
        "editor.formatOnSave": true
      }
    }
  },
  "postCreateCommand": "pip install -e .[dev] && npm install"
}
```

### 6.2 Ambiente interativo

Considere adicionar:
- Notebooks Jupyter com chaves de API pré-preenchidas (por meio do ambiente)
- Demonstrações com Gradio/e Streamlit para estudantes visuais
- Questionários interativos para avaliar o conhecimento

---

## 7. Suporte a vários idiomas

### 7.1 Cobertura atual de idiomas

| Tecnologia | Aulas abrangidas | Status |
|------------|-----------------|--------|
| Python | Todas | Concluído |
| TypeScript | 06-09, 11 | Parcial |
| JavaScript | 06-08, 11 | Parcial |
| .NET/C# | Algumas | Parcial |

### 7.2 Adições recomendadas

1. **Go** - Ecossistema crescente de ferramentas de IA/e ML
2. **Rust** - Aplicações críticas em termos de desempenho
3. **Java/Kotlin** - Aplicações empresariais

---

## 8. Otimizações de desempenho

### 8.1 Otimizações no nível do código

1. **Padrões de Async/e Await**
   - Adicionar exemplos assíncronos para processamento em lote
   - Demonstrar chamadas simultâneas de API

2. **Estratégias de cache**
   - Adicionar exemplos de cache de embeddings
   - Demonstrar padrões de cache de respostas

3. **Otimização de tokens**
   - Adicionar exemplos de uso do tiktoken
   - Demonstrar técnicas de compressão de prompts

### 8.2 Exemplos de otimização de custos

Adicionar exemplos que demonstrem:
- Seleção de modelos com base na complexidade da tarefa
- Engenharia de prompt para eficiência de tokens
- Processamento em lote para operações em massa

---

## 9. Acessibilidade e internacionalização

### 9.1 Status atual das traduções

Todas as traduções estão **concluídas** e são geradas automaticamente pelo [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), que produz e mantém sincronizadas com a fonte em inglês mais de 50 versões do currículo em diferentes idiomas. O conteúdo traduzido fica em `translations/` e as imagens localizadas em `translated_images/`; a lista completa de idiomas disponíveis está publicada no início do README do repositório.

| Aspecto | Status |
|--------|--------|
| Cobertura da tradução | Concluída — mais de 50 idiomas, todas as aulas |
| Método de tradução | Automatizada por meio do [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Mantida sincronizada com a fonte em inglês | Sim — regenerada automaticamente |

### 9.2 Melhorias de acessibilidade

1. Adicionar texto alternativo a todas as imagens
2. Garantir que os exemplos de código tenham realce de sintaxe adequado
3. Adicionar transcrições para todo o conteúdo em vídeo
4. Garantir que o contraste de cores atenda às diretrizes WCAG

---

## 10. Prioridade de implementação

### Fase 1: imediata (Semana 1–2)
- [x] Corrigir problemas críticos de segurança
- [x] Adicionar configuração de qualidade de código
- [x] Criar utilitários compartilhados
- [x] Documentar diretrizes de segurança

### Fase 2: curto prazo (Semana 3–4)
- [x] Atualizar padrões de API obsoletos (Chat Completions → Responses API, Python + TypeScript)
- [ ] Adicionar dicas de tipo a todos os arquivos Python (concluído para o `shared/` módulo mantido; exemplos das aulas mantidos simples)
- [x] Adicionar fluxos de trabalho de CI/e CD para qualidade de código
- [x] Criar fluxo de trabalho de verificação de segurança

### Fase 3: médio prazo (Mês 2–3)
- [ ] Adicionar nova aula de segurança
- [ ] Adicionar aula de implantação em produção
- [x] Melhorar a configuração do DevContainer
- [ ] Adicionar demonstrações interativas

### Fase 4: longo prazo (Mês 4 ou posterior)
- [ ] Adicionar aula avançada de RAG
- [ ] Ampliar a cobertura de idiomas
- [ ] Adicionar conjunto abrangente de testes
- [ ] Criar programa de certificação

---

## Conclusão

Este roteiro oferece uma abordagem estruturada para aprimorar o currículo de IA generativa para iniciantes. Ao abordar questões de segurança, modernizar APIs e adicionar conteúdo educacional, o curso preparará melhor os estudantes para o desenvolvimento de aplicações de IA no mundo real.

Em caso de dúvidas ou para contribuir, abra uma issue no repositório do GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->