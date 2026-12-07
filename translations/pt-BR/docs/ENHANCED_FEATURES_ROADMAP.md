# Roteiro de Recursos Aprimorados e Melhorias

Este documento descreve aprimoramentos e melhorias recomendados para o currículo de IA Generativa para Iniciantes, com base em uma análise abrangente do código e das melhores práticas do setor.

## Resumo Executivo

A base de código foi analisada quanto à segurança, à qualidade do código e à eficácia educacional. Este documento apresenta recomendações para correções imediatas, melhorias de curto prazo e aprimoramentos futuros.

---

## 1. Aprimoramentos de Segurança (Prioridade: Crítica)

### 1.1 Correções Imediatas (Concluídas)

| Problema | Arquivos Afetados | Status |
|-------|----------------|--------|
| SECRET_KEY codificada diretamente | `05-advanced-prompts/python/aoai-solution.py` | Corrigido |
| Validação de ambiente ausente | Vários arquivos JS/TS | Corrigido |
| Chamadas de função inseguras | `11-integrating-with-function-calling/js-githubmodels/app.js` | Corrigido |
| Vazamentos de identificadores de arquivo | `08-building-search-applications/scripts/` | Corrigido |
| Tempos limite de solicitação ausentes | `09-building-image-applications/python/` | Corrigido |

### 1.2 Recursos de Segurança Adicionais Recomendados

1. **Exemplos de Limitação de Taxa**
   - Adicionar código de exemplo que mostre como implementar a limitação de taxa para chamadas de API
   - Demonstrar padrões de espera exponencial

2. **Rotação de Chaves de API**
   - Adicionar documentação sobre as práticas recomendadas para a rotação de chaves de API
   - Incluir exemplos de uso do Azure Key Vault ou de serviços semelhantes

3. **Integração de Segurança de Conteúdo**
   - Adicionar exemplos usando a API Azure Content Safety
   - Demonstrar padrões de moderação de entrada/saída

---

## 2. Melhorias na Qualidade do Código

### 2.1 Arquivos de Configuração Adicionados

| Arquivo | Finalidade |
|------|---------|
| `.eslintrc.json` | Regras de lint para JavaScript/TypeScript |
| `.prettierrc` | Padrões de formatação de código |
| `pyproject.toml` | Configuração de ferramentas Python (Black, Ruff, mypy) |

### 2.2 Utilitários Compartilhados Criados

Novo módulo `shared/python/` com:
- `env_utils.py` - Gerenciamento de variáveis de ambiente
- `input_validation.py` - Validação e sanitização de entrada
- `api_utils.py` - Wrappers seguros para solicitações de API

### 2.3 Melhorias de Código Recomendadas

1. **Cobertura de Anotações de Tipo**
   - Adicionar anotações de tipo a todos os arquivos Python
   - Habilitar o modo estrito do TypeScript em todos os projetos TS

2. **Padrões de Documentação**
   - Adicionar docstrings a todas as funções Python
   - Adicionar comentários JSDoc a todas as funções JavaScript/TypeScript

3. **Estrutura de Testes**
   - Adicionar configuração do pytest e testes de exemplo _(feito: configuração do pytest em `pyproject.toml`; os testes de exemplo para os utilitários compartilhados em [`tests/`](../../../tests) são executados no CI)_
   - Adicionar configuração do Jest para JavaScript/TypeScript

---

## 3. Aprimoramentos Educacionais

### 3.1 Novos Tópicos de Aula

1. **Segurança em Aplicações de IA** (Aula 22 proposta)
   - Ataques de injeção de prompt e defesas
   - Gerenciamento de chaves de API
   - Moderação de conteúdo
   - Limitação de taxa e prevenção de abuso

2. **Implantação em Produção** (Aula 23 proposta)
   - Conteinerização com Docker
   - Pipelines de CI/CD
   - Monitoramento e registro em log
   - Gerenciamento de custos

3. **Técnicas Avançadas de RAG** (Aula 24 proposta)
   - Busca híbrida (por palavra-chave + semântica)
   - Estratégias de reclassificação
   - RAG multimodal
   - Métricas de avaliação

### 3.2 Melhorias nas Aulas Existentes

| Aula | Melhoria Recomendada |
|--------|------------------------|
| 06 - Geração de Texto | Adicionar exemplos de respostas em streaming |
| 07 - Aplicações de Chat | Adicionar padrões de memória de conversa |
| 08 - Aplicações de Busca | Adicionar comparação entre bancos de dados vetoriais |
| 09 - Geração de Imagens | Adicionar exemplos de edição/variação de imagens |
| 11 - Chamadas de Função | Adicionar chamadas paralelas de função |
| 15 - RAG | Adicionar comparação entre estratégias de fragmentação |
| 17 - Agentes de IA | Adicionar orquestração multiagente |

---

## 4. Modernização de API

### 4.1 Padrões de API Obsoletos (Migração Concluída)

Todas as amostras de **chat** em Python e TypeScript foram migradas da API Chat Completions para a **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Padrão Antigo | Novo Padrão | Status |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Concluído |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Concluído |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | pacote `openai` `client.responses.create()` → `response.output_text` | Concluído |
| `df.append()` (pandas) | `pd.concat()` | Concluído |

> **Nota:** O SDK beta `azure-ai-inference` / `@azure-rest/ai-inference` (`client.complete()`) foi descontinuado em 2026-08-26. As amostras do Microsoft Foundry Models agora usam o SDK `openai` com o endpoint Foundry `/openai/v1/`: `client.responses.create()` para modelos OpenAI como `gpt-5-mini`, e `client.chat.completions.create()` para modelos que não são da OpenAI (por exemplo, Llama) e as demonstrações `temperature`. `AzureOpenAI()` é mantido intencionalmente onde continua válido (incorporações e geração de imagens).

### 4.2 Novos Recursos de API a Demonstrar

1. **Saídas Estruturadas** (OpenAI)
   - Modo JSON
   - Chamada de função com esquemas estritos

2. **Recursos de Visão**
   - Análise de imagens com GPT-4o (visão)
   - Prompts multimodais

3. **Ferramentas Integradas da Responses API** (substitui a API Assistants legada)
   - Interpretador de código
   - Busca de arquivos
   - Busca na Web e ferramentas personalizadas

---

## 5. Melhorias de Infraestrutura

### 5.1 Aprimoramentos de CI/CD

Implementado em [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): lint/formatação de Python (Ruff + Black) é **obrigatório** no módulo de utilitários `shared/` mantido e executado de forma **consultiva** no restante do currículo, além de uma verificação ESLint consultiva para JavaScript/TypeScript. A configuração ilustrativa era:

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

### 5.2 Verificação de Segurança

Implementado em [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): análise CodeQL para Python e JavaScript/TypeScript (em envios, solicitações de pull e com uma programação semanal), além de uma revisão de dependências em solicitações de pull. A configuração ilustrativa era:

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

## 6. Melhorias na Experiência do Desenvolvedor

### 6.1 Aprimoramentos do DevContainer

Implementado em [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) e [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): o contêiner agora inclui as extensões Pylance, formatador Black, Ruff, ESLint, Prettier e Copilot, habilita a formatação ao salvar configurada com as definições de Black/Prettier do repositório e instala as ferramentas de desenvolvimento (`ruff`, `black`, `mypy`, `pytest`) para que o [fluxo de trabalho de qualidade do código](../../../.github/workflows/code-quality.yml) possa ser reproduzido localmente. A imagem base `mcr.microsoft.com/devcontainers/universal` já inclui Python e Node, portanto não são necessários recursos adicionais. A configuração ilustrativa era:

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

### 6.2 Ambiente Interativo

Considere adicionar:
- Notebooks Jupyter com chaves de API pré-preenchidas (via ambiente)
- Demonstrações Gradio/Streamlit para aprendizes visuais
- Questionários interativos para avaliar conhecimentos

---

## 7. Suporte a Várias Linguagens

### 7.1 Cobertura Atual de Linguagens

| Tecnologia | Aulas Abrangidas | Status |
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

### 8.1 Otimizações no Nível do Código

1. **Padrões Async/Await**
   - Adicionar exemplos assíncronos para processamento em lote
   - Demonstrar chamadas de API simultâneas

2. **Estratégias de Cache**
   - Adicionar exemplos de cache de incorporações
   - Demonstrar padrões de cache de respostas

3. **Otimização de Tokens**
   - Adicionar exemplos de uso do tiktoken
   - Demonstrar técnicas de compressão de prompts

### 8.2 Exemplos de Otimização de Custos

Adicione exemplos que demonstrem:
- Seleção de modelo com base na complexidade da tarefa
- Engenharia de prompt para eficiência de tokens
- Processamento em lote para operações em massa

---

## 9. Acessibilidade e Internacionalização

### 9.1 Status Atual das Traduções

Todas as traduções estão **concluídas** e são geradas automaticamente pelo [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), que produz e mantém sincronizadas com a fonte em inglês mais de 50 versões do currículo. O conteúdo traduzido fica em `translations/` e as imagens localizadas em `translated_images/`; a lista completa dos idiomas disponíveis é publicada no início do README do repositório.

| Aspecto | Status |
|--------|--------|
| Cobertura da tradução | Completa — mais de 50 idiomas, todas as aulas |
| Método de tradução | Automatizado pelo [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Sincronização com a fonte em inglês | Sim — regenerada automaticamente |

### 9.2 Melhorias de Acessibilidade

1. Adicionar texto alternativo a todas as imagens
2. Garantir que as amostras de código tenham realce de sintaxe adequado
3. Adicionar transcrições para todo o conteúdo em vídeo
4. Garantir que o contraste de cores atenda às diretrizes WCAG

---

## 10. Prioridade de Implementação

### Fase 1: Imediata (Semana 1-2)
- [x] Corrigir problemas críticos de segurança
- [x] Adicionar configuração de qualidade do código
- [x] Criar utilitários compartilhados
- [x] Documentar diretrizes de segurança

### Fase 2: Curto Prazo (Semana 3-4)
- [x] Atualizar padrões de API obsoletos (Chat Completions → Responses API, Python + TypeScript)
- [ ] Adicionar anotações de tipo a todos os arquivos Python (feito no módulo `shared/` mantido; exemplos das aulas mantidos simples)
- [x] Adicionar fluxos de trabalho de CI/CD para qualidade do código
- [x] Criar fluxo de trabalho de verificação de segurança

### Fase 3: Médio Prazo (Mês 2-3)
- [ ] Adicionar nova aula sobre segurança
- [ ] Adicionar aula sobre implantação em produção
- [x] Melhorar a configuração do DevContainer
- [ ] Adicionar demonstrações interativas

### Fase 4: Longo Prazo (Mês 4+)
- [ ] Adicionar aula avançada sobre RAG
- [ ] Ampliar a cobertura de linguagens
- [ ] Adicionar conjunto abrangente de testes
- [ ] Criar programa de certificação

---

## Conclusão

Este roteiro oferece uma abordagem estruturada para melhorar o currículo de IA Generativa para Iniciantes. Ao abordar questões de segurança, modernizar APIs e adicionar conteúdo educacional, o curso preparará melhor os alunos para o desenvolvimento de aplicações de IA no mundo real.

Para dúvidas ou contribuições, abra uma issue no repositório do GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->