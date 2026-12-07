# Roteiro de Funcionalidades Avançadas e Melhorias

Este documento apresenta melhorias e aperfeiçoamentos recomendados para o currículo Generative AI for Beginners, com base numa revisão abrangente do código e numa análise das melhores práticas do setor.

## Resumo Executivo

A base de código foi analisada quanto à segurança, à qualidade do código e à eficácia educativa. Este documento apresenta recomendações para correções imediatas, melhorias a curto prazo e aperfeiçoamentos futuros.

---

## 1. Melhorias de Segurança (Prioridade: Crítica)

### 1.1 Correções Imediatas (Concluídas)

| Problema | Ficheiros Afetados | Estado |
|-------|----------------|--------|
| SECRET_KEY codificada diretamente | `05-advanced-prompts/python/aoai-solution.py` | Corrigido |
| Validação de ambiente em falta | Vários ficheiros JS/TS | Corrigido |
| Chamadas de funções inseguras | `11-integrating-with-function-calling/js-githubmodels/app.js` | Corrigido |
| Fugas de identificadores de ficheiros | `08-building-search-applications/scripts/` | Corrigido |
| Tempos limite de pedidos em falta | `09-building-image-applications/python/` | Corrigido |

### 1.2 Funcionalidades de Segurança Adicionais Recomendadas

1. **Exemplos de Limitação de Taxa**
   - Adicionar código de exemplo que mostre como implementar a limitação de taxa nas chamadas à API
   - Demonstrar padrões de espera exponencial

2. **Rotação de Chaves de API**
   - Adicionar documentação sobre as melhores práticas para a rotação de chaves de API
   - Incluir exemplos de utilização do Azure Key Vault ou de serviços semelhantes

3. **Integração da Segurança de Conteúdos**
   - Adicionar exemplos com a Azure Content Safety API
   - Demonstrar padrões de moderação de entrada/saída

---

## 2. Melhorias da Qualidade do Código

### 2.1 Ficheiros de Configuração Adicionados

| Ficheiro | Finalidade |
|------|---------|
| `.eslintrc.json` | Regras de linting para JavaScript/TypeScript |
| `.prettierrc` | Normas de formatação do código |
| `pyproject.toml` | Configuração de ferramentas Python (Black, Ruff, mypy) |

### 2.2 Utilitários Partilhados Criados

Novo módulo `shared/python/` com:
- `env_utils.py` - Gestão de variáveis de ambiente
- `input_validation.py` - Validação e sanitização de entradas
- `api_utils.py` - Wrappers seguros para pedidos à API

### 2.3 Melhorias de Código Recomendadas

1. **Cobertura de Anotações de Tipo**
   - Adicionar anotações de tipo a todos os ficheiros Python
   - Ativar o modo estrito do TypeScript em todos os projetos TS

2. **Normas de Documentação**
   - Adicionar docstrings a todas as funções Python
   - Adicionar comentários JSDoc a todas as funções JavaScript/TypeScript

3. **Estrutura de Testes**
   - Adicionar configuração do pytest e testes de exemplo _(concluído: configuração do pytest em `pyproject.toml`; os testes de exemplo para os utilitários partilhados em [`tests/`](../../../tests) são executados em CI)_
   - Adicionar configuração do Jest para JavaScript/TypeScript

---

## 3. Melhorias Educativas

### 3.1 Novos Tópicos de Aulas

1. **Segurança em Aplicações de IA** (Aula 22 Proposta)
   - Ataques de injeção de prompts e defesas
   - Gestão de chaves de API
   - Moderação de conteúdos
   - Limitação de taxa e prevenção de abusos

2. **Implementação em Produção** (Aula 23 Proposta)
   - Conteinerização com Docker
   - Pipelines de CI/CD
   - Monitorização e registo
   - Gestão de custos

3. **Técnicas Avançadas de RAG** (Aula 24 Proposta)
   - Pesquisa híbrida (por palavras-chave + semântica)
   - Estratégias de reclassificação
   - RAG multimodal
   - Métricas de avaliação

### 3.2 Melhorias das Aulas Existentes

| Aula | Melhoria Recomendada |
|--------|------------------------|
| 06 - Geração de Texto | Adicionar exemplos de respostas em streaming |
| 07 - Aplicações de Chat | Adicionar padrões de memória de conversação |
| 08 - Aplicações de Pesquisa | Adicionar comparação de bases de dados vetoriais |
| 09 - Geração de Imagens | Adicionar exemplos de edição/variação de imagens |
| 11 - Chamada de Funções | Adicionar chamadas paralelas a funções |
| 15 - RAG | Adicionar comparação de estratégias de divisão em blocos |
| 17 - Agentes de IA | Adicionar orquestração multiagente |

---

## 4. Modernização da API

### 4.1 Padrões de API Obsoletos (Migração Concluída)

Todas as amostras **chat** em Python e TypeScript foram migradas da Chat Completions API para a **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Padrão Antigo | Novo Padrão | Estado |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Concluído |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Concluído |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | pacote `openai` `client.responses.create()` → `response.output_text` | Concluído |
| `df.append()` (pandas) | `pd.concat()` | Concluído |

> **Nota:** O SDK beta `azure-ai-inference` / `@azure-rest/ai-inference` (`client.complete()`) foi retirado em 2026-08-26. As amostras do Microsoft Foundry Models utilizam agora o SDK `openai` com o endpoint Foundry `/openai/v1/`: `client.responses.create()` para modelos OpenAI, como `gpt-5-mini`, e `client.chat.completions.create()` para modelos que não são da OpenAI (por exemplo, Llama) e as demonstrações `temperature`. `AzureOpenAI()` é mantido intencionalmente nos casos em que continua a ser válido (embeddings e geração de imagens).

### 4.2 Novas Funcionalidades da API a Demonstrar

1. **Saídas Estruturadas** (OpenAI)
   - Modo JSON
   - Chamada de funções com esquemas estritos

2. **Capacidades de Visão**
   - Análise de imagens com GPT-4o (visão)
   - Prompts multimodais

3. **Ferramentas Integradas da Responses API** (substitui a antiga Assistants API)
   - Interpretador de código
   - Pesquisa de ficheiros
   - Pesquisa na Web e ferramentas personalizadas

---

## 5. Melhorias de Infraestrutura

### 5.1 Melhorias de CI/CD

Implementado em [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): o linting/a formatação de Python (Ruff + Black) é **obrigatório** no módulo de utilitários `shared/` mantido e é executado em modo **informativo** no resto do currículo, além de uma execução informativa do ESLint para JavaScript/TypeScript. A configuração de referência ilustrativa era:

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

### 5.2 Análise de Segurança

Implementado em [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): análise CodeQL para Python e JavaScript/TypeScript (em envios, pedidos de pull e com uma agenda semanal), além de uma revisão de dependências nos pedidos de pull. A configuração de referência ilustrativa era:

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

## 6. Melhorias da Experiência dos Programadores

### 6.1 Melhorias do DevContainer

Implementado em [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) e [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): o contentor inclui agora as extensões Pylance, o formatador Black, Ruff, ESLint, Prettier e Copilot, ativa a formatação ao guardar configurada com as definições Black/Prettier do repositório e instala as ferramentas de desenvolvimento (`ruff`, `black`, `mypy`, `pytest`), para que o [fluxo de trabalho de qualidade do código](../../../.github/workflows/code-quality.yml) possa ser reproduzido localmente. A imagem base `mcr.microsoft.com/devcontainers/universal` já inclui Python e Node, pelo que não são necessárias funcionalidades adicionais. A configuração de referência ilustrativa era:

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

### 6.2 Espaço de Experimentação Interativo

Considere adicionar:
- Notebooks Jupyter com chaves de API pré-preenchidas (através do ambiente)
- Demonstrações Gradio/Streamlit para quem aprende visualmente
- Questionários interativos para avaliar conhecimentos

---

## 7. Suporte Multilingue

### 7.1 Cobertura Atual de Linguagens

| Tecnologia | Aulas Abrangidas | Estado |
|------------|-----------------|--------|
| Python | Todas | Completa |
| TypeScript | 06-09, 11 | Parcial |
| JavaScript | 06-08, 11 | Parcial |
| .NET/C# | Algumas | Parcial |

### 7.2 Adições Recomendadas

1. **Go** - Em crescimento nas ferramentas de IA/ML
2. **Rust** - Aplicações críticas em termos de desempenho
3. **Java/Kotlin** - Aplicações empresariais

---

## 8. Otimizações de Desempenho

### 8.1 Otimizações ao Nível do Código

1. **Padrões Async/Await**
   - Adicionar exemplos assíncronos para processamento em lote
   - Demonstrar chamadas concorrentes à API

2. **Estratégias de Cache**
   - Adicionar exemplos de cache de embeddings
   - Demonstrar padrões de cache de respostas

3. **Otimização de Tokens**
   - Adicionar exemplos de utilização do tiktoken
   - Demonstrar técnicas de compressão de prompts

### 8.2 Exemplos de Otimização de Custos

Adicionar exemplos que demonstrem:
- Seleção de modelos com base na complexidade da tarefa
- Engenharia de prompts para uma utilização eficiente de tokens
- Processamento em lote para operações em massa

---

## 9. Acessibilidade e Internacionalização

### 9.1 Estado Atual das Traduções

Todas as traduções estão **concluídas** e são geradas automaticamente pelo [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), que produz e mantém sincronizadas com a versão inglesa mais de 50 versões linguísticas do currículo. O conteúdo traduzido encontra-se em `translations/` e as imagens localizadas em `translated_images/`; a lista completa dos idiomas disponíveis está publicada no início do README do repositório.

| Aspeto | Estado |
|--------|--------|
| Cobertura das traduções | Completa — mais de 50 idiomas, todas as aulas |
| Método de tradução | Automatizado através do [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Sincronizado com a versão inglesa | Sim — regenerado automaticamente |

### 9.2 Melhorias de Acessibilidade

1. Adicionar texto alternativo a todas as imagens
2. Garantir que os exemplos de código têm realce de sintaxe adequado
3. Adicionar transcrições de vídeo para todos os conteúdos em vídeo
4. Garantir que o contraste das cores cumpre as diretrizes WCAG

---

## 10. Prioridade de Implementação

### Fase 1: Imediata (Semana 1-2)
- [x] Corrigir problemas críticos de segurança
- [x] Adicionar configuração de qualidade do código
- [x] Criar utilitários partilhados
- [x] Documentar diretrizes de segurança

### Fase 2: Curto prazo (Semana 3-4)
- [x] Atualizar padrões de API obsoletos (Chat Completions → Responses API, Python + TypeScript)
- [ ] Adicionar anotações de tipo a todos os ficheiros Python (concluído para o módulo `shared/` mantido; as amostras das aulas foram mantidas simples)
- [x] Adicionar fluxos de trabalho de CI/CD para a qualidade do código
- [x] Criar fluxo de trabalho de análise de segurança

### Fase 3: Médio prazo (Mês 2-3)
- [ ] Adicionar aula sobre segurança
- [ ] Adicionar aula sobre implementação em produção
- [x] Melhorar a configuração do DevContainer
- [ ] Adicionar demonstrações interativas

### Fase 4: Longo prazo (Mês 4+)
- [ ] Adicionar aula avançada sobre RAG
- [ ] Alargar a cobertura de linguagens
- [ ] Adicionar conjunto abrangente de testes
- [ ] Criar programa de certificação

---

## Conclusão

Este roteiro apresenta uma abordagem estruturada para melhorar o currículo Generative AI for Beginners. Ao abordar questões de segurança, modernizar as APIs e adicionar conteúdos educativos, o curso preparará melhor os estudantes para o desenvolvimento de aplicações de IA no mundo real.

Para colocar questões ou contribuir, abra uma issue no repositório do GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->