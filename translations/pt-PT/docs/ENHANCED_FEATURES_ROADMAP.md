# Roteiro de funcionalidades avançadas e melhorias

Este documento descreve melhorias e aperfeiçoamentos recomendados para o currículo Generative AI for Beginners, com base numa análise abrangente do código e das melhores práticas do setor.

## Resumo executivo

A base de código foi analisada quanto à segurança, à qualidade do código e à eficácia pedagógica. Este documento apresenta recomendações para correções imediatas, melhorias a curto prazo e aperfeiçoamentos futuros.

---

## 1. Melhorias de segurança (Prioridade: crítica)

### 1.1 Correções imediatas (Concluído)

| Problema | Ficheiros afetados | Estado |
|-------|----------------|--------|
| Chave secreta SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Corrigido |
| Validação de variáveis de ambiente em falta | Vários ficheiros JS/e TS | Corrigido |
| Chamadas de função inseguras | `11-integrating-with-function-calling/js-githubmodels/app.js` | Corrigido |
| Fugas de identificadores de ficheiros | `08-building-search-applications/scripts/` | Corrigido |
| Tempos limite de pedidos em falta | `09-building-image-applications/python/` | Corrigido |

### 1.2 Funcionalidades de segurança adicionais recomendadas

1. **Exemplos de limitação de taxa**
   - Adicionar código de exemplo que mostre como implementar a limitação de taxa para chamadas à API
   - Demonstrar padrões de recuo exponencial

2. **Rotação de chaves de API**
   - Adicionar documentação sobre as melhores práticas para rodar chaves de API
   - Incluir exemplos de utilização do Azure Key Vault ou de serviços semelhantes

3. **Integração de segurança de conteúdos**
   - Adicionar exemplos que utilizem a API Azure Content Safety
   - Demonstrar padrões de moderação de entradas/e saídas

---

## 2. Melhorias da qualidade do código

### 2.1 Ficheiros de configuração adicionados

| Ficheiro | Finalidade |
|------|---------|
| `.eslintrc.json` | Regras de análise estática de JavaScript/e TypeScript |
| `.prettierrc` | Normas de formatação do código |
| `pyproject.toml` | Configuração de ferramentas Python (Black, Ruff, mypy) |

### 2.2 Utilitários partilhados criados

Novo `shared/python/` módulo com:
- `env_utils.py` - Gestão de variáveis de ambiente
- `input_validation.py` - Validação e sanitização de entradas
- `api_utils.py` - Wrappers seguros para pedidos à API

### 2.3 Melhorias de código recomendadas

1. **Cobertura de anotações de tipos**
   - Adicionar anotações de tipos a todos os ficheiros Python
   - Ativar o modo estrito de TypeScript em todos os projetos TS

2. **Normas de documentação**
   - Adicionar docstrings a todas as funções Python
   - Adicionar comentários JSDoc a todas as funções/JavaScript e TypeScript

3. **Estrutura de testes**
   - Adicionar configuração do pytest e testes de exemplo _(concluído: configuração do pytest em `pyproject.toml`; testes de exemplo para os utilitários partilhados em [`tests/`](../../../tests) executados no CI)_
   - Adicionar configuração do Jest para JavaScript/e TypeScript

---

## 3. Melhorias pedagógicas

### 3.1 Novos temas de aulas

1. **Segurança em aplicações de IA** (Aula 22 proposta)
   - Ataques de injeção de prompts e defesas
   - Gestão de chaves de API
   - Moderação de conteúdos
   - Limitação de taxa e prevenção de abusos

2. **Implementação em produção** (Aula 23 proposta)
   - Contentorização com Docker
   - Pipelines de CI/e CD
   - Monitorização e registo
   - Gestão de custos

3. **Técnicas avançadas de RAG** (Aula 24 proposta)
   - Pesquisa híbrida (por palavras-chave + semântica)
   - Estratégias de reordenação
   - RAG multimodal
   - Métricas de avaliação

### 3.2 Melhorias às aulas existentes

| Aula | Melhoria recomendada |
|--------|------------------------|
| 06 - Geração de texto | Adicionar exemplos de respostas em streaming |
| 07 - Aplicações de chat | Adicionar padrões de memória de conversação |
| 08 - Aplicações de pesquisa | Adicionar comparação de bases de dados vetoriais |
| 09 - Geração de imagens | Adicionar exemplos de edição de imagens/e variações |
| 11 - Chamadas de funções | Adicionar chamadas paralelas de funções |
| 15 - RAG | Adicionar comparação de estratégias de divisão em blocos |
| 17 - Agentes de IA | Adicionar orquestração multiagente |

---

## 4. Modernização da API

### 4.1 Padrões de API descontinuados (Migração concluída)

Todos os exemplos Python e TypeScript **chat** foram migrados da API Chat Completions para a **API Responses** (`client.responses.create(...)` → `response.output_text`).

| Padrão antigo | Padrão novo | Estado |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (API Responses) | Concluído |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Concluído |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` pacote `client.responses.create()` → `response.output_text` | Concluído |
| `df.append()` (pandas) | `pd.concat()` | Concluído |

> **Nota:** A versão beta do `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) foi descontinuada em 2026-08-26. Os exemplos do Microsoft Foundry Models utilizam agora o `openai` SDK com o ponto final do Foundry `/openai/v1/` : `client.responses.create()` para modelos OpenAI, como `gpt-5-mini`, e `client.chat.completions.create()` para modelos que não são da OpenAI (por exemplo, Llama) e as `temperature` demonstrações. `AzureOpenAI()` é intencionalmente mantido quando continua a ser válido (embeddings e geração de imagens).

### 4.2 Novas funcionalidades da API a demonstrar

1. **Saídas estruturadas** (OpenAI)
   - Modo JSON
   - Chamadas de funções com esquemas estritos

2. **Capacidades de visão**
   - Análise de imagens com GPT-4o (Vision)
   - Prompts multimodais

3. **Ferramentas integradas da API Responses** (substitui a API Assistants antiga)
   - Interpretador de código
   - Pesquisa de ficheiros
   - Pesquisa na Web e ferramentas personalizadas

---

## 5. Melhorias de infraestrutura

### 5.1 CI/Melhorias de CD

Implementado em [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): análise estática de Python/e formatação (Ruff + Black) é **obrigatório** no módulo de utilitários mantido e é executado `shared/` no módulo de utilitários **a título consultivo** no resto do currículo, juntamente com uma passagem consultiva do ESLint para JavaScript/e TypeScript. A configuração de referência ilustrativa era:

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

### 5.2 Análise de segurança

Implementado em [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): análise CodeQL para Python e JavaScript/e TypeScript (a cada push, pedido de pull e semanalmente) além de uma revisão de dependências nos pedidos de pull. A configuração de referência ilustrativa era:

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

## 6. Melhorias da experiência dos programadores

### 6.1 Melhorias do DevContainer

Implementado em [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) e [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): o contentor inclui agora as extensões Pylance, o formatador Black, Ruff, ESLint, Prettier e Copilot, ativa a formatação ao guardar configurada com as definições Black/e Prettier do repositório e instala as ferramentas de desenvolvimento (`ruff`, `black`, `mypy`, `pytest`) para que o [fluxo de trabalho de qualidade do código](../../../.github/workflows/code-quality.yml) possa ser reproduzido localmente. A imagem `mcr.microsoft.com/devcontainers/universal` base já inclui Python e Node, pelo que não são necessárias funcionalidades adicionais. A configuração de referência ilustrativa era:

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
- Notebooks Jupyter com chaves de API pré-preenchidas (através do ambiente)
- Demonstrações Gradio/e Streamlit para aprendentes visuais
- Questionários interativos para avaliar conhecimentos

---

## 7. Suporte multilingue

### 7.1 Cobertura linguística atual

| Tecnologia | Aulas abrangidas | Estado |
|------------|-----------------|--------|
| Python | Todas | Concluído |
| TypeScript | 06-09, 11 | Parcial |
| JavaScript | 06-08, 11 | Parcial |
| .NET/C# | Algumas | Parcial |

### 7.2 Adições recomendadas

1. **Go** - Ferramentas de IA em crescimento/e ML
2. **Rust** - Aplicações críticas em termos de desempenho
3. **Java/Kotlin** - Aplicações empresariais

---

## 8. Otimizações de desempenho

### 8.1 Otimizações ao nível do código

1. **Padrões assíncronos/de await**
   - Adicionar exemplos assíncronos para processamento em lote
   - Demonstrar chamadas concorrentes à API

2. **Estratégias de colocação em cache**
   - Adicionar exemplos de colocação em cache de embeddings
   - Demonstrar padrões de colocação em cache de respostas

3. **Otimização de tokens**
   - Adicionar exemplos de utilização do tiktoken
   - Demonstrar técnicas de compressão de prompts

### 8.2 Exemplos de otimização de custos

Adicionar exemplos que demonstrem:
- Seleção de modelos com base na complexidade da tarefa
- Engenharia de prompts para eficiência de tokens
- Processamento em lote para operações em massa

---

## 9. Acessibilidade e internacionalização

### 9.1 Estado atual das traduções

Todas as traduções estão **concluídas** e são geradas automaticamente pelo [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), que produz e mantém sincronizadas com a fonte em inglês mais de 50 versões linguísticas do currículo. O conteúdo traduzido encontra-se em `translations/` e as imagens localizadas em `translated_images/`; a lista completa dos idiomas disponíveis está publicada no início do README do repositório.

| Aspeto | Estado |
|--------|--------|
| Cobertura das traduções | Completa — mais de 50 idiomas, todas as aulas |
| Método de tradução | Automatizado através do [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Sincronizado com a fonte em inglês | Sim — regenerado automaticamente |

### 9.2 Melhorias de acessibilidade

1. Adicionar texto alternativo a todas as imagens
2. Garantir que os exemplos de código têm realce de sintaxe adequado
3. Adicionar transcrições para todos os conteúdos de vídeo
4. Garantir que o contraste das cores cumpre as diretrizes WCAG

---

## 10. Prioridades de implementação

### Fase 1: Imediato (Semanas 1–2)
- [x] Corrigir problemas de segurança críticos
- [x] Adicionar configuração de qualidade do código
- [x] Criar utilitários partilhados
- [x] Documentar as diretrizes de segurança

### Fase 2: Curto prazo (Semanas 3–4)
- [x] Atualizar os padrões de API descontinuados (Chat Completions → Responses API, Python + TypeScript)
- [ ] Adicionar anotações de tipos a todos os ficheiros Python (concluído para o módulo de utilitários `shared/` mantido; os exemplos das aulas foram mantidos simples)
- [x] Adicionar fluxos de trabalho de CI/e CD para a qualidade do código
- [x] Criar fluxo de trabalho de análise de segurança

### Fase 3: Médio prazo (Meses 2–3)
- [ ] Adicionar uma nova aula sobre segurança
- [ ] Adicionar uma aula sobre implementação em produção
- [x] Melhorar a configuração do DevContainer
- [ ] Adicionar demonstrações interativas

### Fase 4: Longo prazo (Mês 4+)
- [ ] Adicionar uma aula avançada sobre RAG
- [ ] Alargar a cobertura linguística
- [ ] Adicionar um conjunto abrangente de testes
- [ ] Criar um programa de certificação

---

## Conclusão

Este roteiro proporciona uma abordagem estruturada para melhorar o currículo Generative AI for Beginners. Ao abordar questões de segurança, modernizar as APIs e acrescentar conteúdos pedagógicos, o curso preparará melhor os estudantes para desenvolver aplicações de IA no mundo real.

Para colocar questões ou contribuir, abra uma issue no repositório GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->