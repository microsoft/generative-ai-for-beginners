# Roadmap for Better Features and Improvements

Dis document dey show recommended upgrades and improvements for Generative AI for Beginners curriculum, based on full code review and analysis of best practices for the industry.

## Executive Summary

Dem don analyze the codebase for security, code quality, and how well e dey teach. Dis document get recommendations for urgent fixes, improvements for near future, and upgrades for later.

---

## 1. Security Upgrades (Priority: Critical)

### 1.1 Urgent Fixes (Don complete)

| Problem | Files wey e affect | Status |
|-------|----------------|--------|
| Hardcoded SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Don fix am |
| Environment validation dey miss | Several JS/TS files | Don fix am |
| Unsafe function calls | `11-integrating-with-function-calling/js-githubmodels/app.js` | Don fix am |
| File handles dey leak | `08-building-search-applications/scripts/` | Don fix am |
| Request timeouts dey miss | `09-building-image-applications/python/` | Don fix am |

### 1.2 Other Security Features We Recommend

1. **Examples for Rate Limiting**
   - Add example code wey show how to set rate limiting for API calls
   - Show examples of exponential backoff patterns

2. **API Key Rotation**
   - Add documentation about best practices for rotating API keys
   - Add examples wey show how to use Azure Key Vault or similar services

3. **Content Safety Integration**
   - Add examples wey use Azure Content Safety API
   - Show examples for input/and output moderation patterns

---

## 2. Code Quality Improvements

### 2.1 Configuration Files Wey Dem Add

| File | Wetin e do |
|------|---------|
| `.eslintrc.json` | JavaScript/TypeScript linting rules |
| `.prettierrc` | Code formatting standards |
| `pyproject.toml` | Python tooling configuration (Black, Ruff, mypy) |

### 2.2 Shared Utilities Wey Dem Create

New `shared/python/` module wey get:
- `env_utils.py` - How to handle environment variables
- `input_validation.py` - Input validation and sanitization
- `api_utils.py` - Safe API request wrappers

### 2.3 Code Improvements We Recommend

1. **Type Hints Coverage**
   - Add type hints to all Python files
   - Turn on strict TypeScript mode for all TS projects

2. **Documentation Standards**
   - Add docstrings to all Python functions
   - Add JSDoc comments to all JavaScript/and TypeScript functions

3. **Testing Framework**
   - Add pytest configuration and example tests _(don finish: pytest config dey inside `pyproject.toml`; example tests for the shared utilities dey inside [`tests/`](../../../tests) and dem dey run for CI)_
   - Add Jest configuration for JavaScript/and TypeScript

---

## 3. Teaching Improvements

### 3.1 New Lesson Topics

1. **Security for AI Applications** (Proposed Lesson 22)
   - Prompt injection attacks and how to defend against dem
   - How to manage API keys
   - Content moderation
   - Rate limiting and how to prevent abuse

2. **Production Deployment** (Proposed Lesson 23)
   - Containerization with Docker
   - CI/and CD pipelines
   - Monitoring and logging
   - Cost management

3. **Advanced RAG Techniques** (Proposed Lesson 24)
   - Hybrid search (keyword + semantic)
   - Re-ranking strategies
   - Multi-modal RAG
   - Evaluation metrics

### 3.2 Improvements for Existing Lessons

| Lesson | Improvement we recommend |
|--------|------------------------|
| 06 - Text Generation | Add streaming response examples |
| 07 - Chat Applications | Add examples for conversation memory patterns |
| 08 - Search Applications | Add comparison of vector databases |
| 09 - Image Generation | Add examples for image editing/and variation |
| 11 - Function Calling | Add parallel function calling |
| 15 - RAG | Add comparison of chunking strategies |
| 17 - AI Agents | Add examples for multi-agent orchestration |

---

## 4. API Modernization

### 4.1 Deprecated API Patterns (Migration don complete)

All Python and TypeScript **chat** samples don move from Chat Completions API go **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Old Pattern | New Pattern | Status |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Don complete |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Don complete |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` package `client.responses.create()` → `response.output_text` | Don complete |
| `df.append()` (pandas) | `pd.concat()` | Don complete |

> **Note:** The beta `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) dem retire am on 2026-08-26. Microsoft Foundry Models samples now dey use the `openai` SDK with the Foundry `/openai/v1/` endpoint: `client.responses.create()` for OpenAI models like `gpt-5-mini`, and `client.chat.completions.create()` for models wey no be OpenAI (for example Llama) and the `temperature` demos. `AzureOpenAI()` dem keep am on purpose where e still dey work (embeddings and image generation).

### 4.2 New API Features to Show

1. **Structured Outputs** (OpenAI)
   - JSON mode
   - Function calling with strict schemas

2. **Vision Capabilities**
   - Image analysis with GPT-4o (vision)
   - Multi-modal prompts

3. **Built-in Tools for Responses API** (wey replace the old Assistants API)
   - Code interpreter
   - File search
   - Web search and custom tools

---

## 5. Infrastructure Improvements

### 5.1 CI/and CD Improvements

Don implement am inside [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): Python linting/and formatting (Ruff + Black) dey **enforced** for the utilities module wey dem maintain `shared/` and e dey run as advice **as advisory** for the rest of the curriculum, plus one advisory ESLint check for JavaScript/and TypeScript. The example baseline na:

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

### 5.2 Security Scanning

Don implement am inside [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): CodeQL analysis for Python and JavaScript/and TypeScript (when dem push, open pull request, and every week) plus dependency review for pull requests. The example baseline na:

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

## 6. Improvements for Developer Experience

### 6.1 DevContainer Improvements

Don implement am inside [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) and [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): the container now come with Pylance, Black formatter, Ruff, ESLint, Prettier, and Copilot extensions, e enable format-on-save wey connect to the repo Black/and Prettier config, and e install the developer tools (`ruff`, `black`, `mypy`, `pytest`) so the [code-quality workflow](../../../.github/workflows/code-quality.yml) fit run again for local computer. The `mcr.microsoft.com/devcontainers/universal` base image don already include Python and Node, so no extra features dey needed. The example baseline na:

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

### 6.2 Interactive Playground

Think about adding:
- Jupyter notebooks wey get API keys already inside (through environment)
- Gradio/and Streamlit demos for people wey dey learn better with pictures
- Interactive quizzes to check wetin people don learn

---

## 7. Support for Multiple Languages

### 7.1 Languages Wey E Support Now

| Technology | Lessons wey e cover | Status |
|------------|-----------------|--------|
| Python | All | Complete |
| TypeScript | 06-09, 11 | Partly |
| JavaScript | 06-08, 11 | Partly |
| .NET/C# | Some | Partly |

### 7.2 Additions We Recommend

1. **Go** - E dey grow for AI/and ML tools
2. **Rust** - Applications wey performance matter well-well
3. **Java/Kotlin** - Applications for enterprise

---

## 8. Performance Improvements

### 8.1 Code-Level Improvements

1. **Async/and Await Patterns**
   - Add async examples for batch processing
   - Show examples of concurrent API calls

2. **Caching Strategies**
   - Add examples for embedding caching
   - Show examples for response caching patterns

3. **Token Optimization**
   - Add examples for how to use tiktoken
   - Show techniques for prompt compression

### 8.2 Examples for Cost Optimization

Add examples wey show:
- How to choose model based on how complex the task be
- Prompt engineering to use tokens well
- Batch processing for bulk operations

---

## 9. Accessibility and Internationalization

### 9.1 Current Translation Status

All translations don **complete** and dem generate am automatically with the [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), wey dey create and keep 50+ language versions of the curriculum in sync with the English source. Translated content dey inside `translations/` and localized images dey inside `translated_images/`; dem publish the full list of available languages for the top of the repository README.

| Area | Status |
|--------|--------|
| Translation coverage | Complete — 50+ languages, all lessons |
| Translation method | Automatically through [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| E dey sync with the English source | Yes — dem dey regenerate am automatically |

### 9.2 Accessibility Improvements

1. Add alt text to all images
2. Make sure say code samples get correct syntax highlighting
3. Add video transcripts for all video content
4. Make sure say color contrast follow WCAG guidelines

---

## 10. Implementation Priority

### Phase 1: Urgent (Week 1-2)
- [x] Fix serious security problems
- [x] Add code quality configuration
- [x] Create shared utilities
- [x] Write down security guidelines

### Phase 2: Short-term (Week 3-4)
- [x] Update deprecated API patterns (Chat Completions → Responses API, Python + TypeScript)
- [ ] Add type hints to all Python files (don do am for the utilities module wey dem maintain `shared/` make lesson samples simple)
- [x] Add CI/and CD workflows for code quality
- [x] Create security scanning workflow

### Phase 3: Medium-term (Month 2-3)
- [ ] Add new security lesson
- [ ] Add production deployment lesson
- [x] Improve DevContainer setup
- [ ] Add interactive demos

### Phase 4: Long-term (Month 4+)
- [ ] Add advanced RAG lesson
- [ ] Expand language coverage
- [ ] Add full test suite
- [ ] Create certification program

---

## Conclusion

Dis roadmap give clear steps to improve Generative AI for Beginners curriculum. If we handle security issues, modernize APIs, and add teaching content, the course go prepare students better to develop AI applications for real-world use.

If you get questions or wan contribute, abeg open an issue for the GitHub repository.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->