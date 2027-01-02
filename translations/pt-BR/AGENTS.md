# AGENTS.md

## Visão geral do projeto

Este repositório contém um currículo abrangente de 21 aulas que ensina os fundamentos da IA generativa e o desenvolvimento de aplicativos. O curso foi desenvolvido para iniciantes e abrange desde conceitos básicos até a criação de aplicativos prontos para produção.

**Principais tecnologias:**
- Python 3.12+ (Python 3.14.11 recomendado) com bibliotecas: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript com Node.js e bibliotecas: `openai` (Azure OpenAI e Microsoft Foundry Models, ambos por meio do `/openai/v1/` endpoint)
- O `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK beta foi descontinuado em 2026-08-26; não o use — use o `openai` SDK com o `/openai/v1/` do Foundry
- Azure OpenAI Service, API da OpenAI e Microsoft Foundry Models (O GitHub Models foi descontinuado no final de julho de 2026)
- Notebooks Jupyter para aprendizado interativo
- Dev Containers para um ambiente de desenvolvimento consistente

**Estrutura do repositório:**
- 21 diretórios de aulas numerados (00-21) contendo READMEs, exemplos de código e exercícios
- Várias implementações: exemplos em Python, TypeScript e, às vezes, .NET
- Diretório de traduções com mais de 40 versões em diferentes idiomas
- Configuração centralizada por meio do arquivo `.env` arquivo (use `.env.copy` como modelo)

## Comandos de configuração

### Configuração inicial do repositório

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Configuração do ambiente Python

Use Python 3.14.11 para novos ambientes. Python 3.12 é a versão mínima compatível.
Crie um ambiente separado para aulas com seu próprio arquivo de dependências.

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/Configuração do TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Configuração do Dev Container (Recomendado)

O repositório inclui uma `.devcontainer` configuração para GitHub Codespaces ou VS Code Dev Containers:

1. Abra o repositório no GitHub Codespaces ou no VS Code com a extensão Dev Containers
2. O Dev Container fará automaticamente o seguinte:
   - Instalar as dependências do Python de `requirements.txt`
   - Executar o script pós-criação (`.devcontainer/post-create.sh`)
   - Configurar o kernel do Jupyter

## Fluxo de trabalho de desenvolvimento

### Variáveis de ambiente

Todas as aulas que exigem acesso à API usam variáveis de ambiente definidas em `.env`:

- `OPENAI_API_KEY` - Para a API da OpenAI
- `OPENAI_IMAGE_MODEL` - Substituição opcional para o snapshot de imagem direto da OpenAI (padrão: `gpt-image-2.5-flare-2026-09-08`; o controle do ciclo de vida permanece aberto)
- `AZURE_OPENAI_API_KEY` - Para Azure OpenAI no Microsoft Foundry (O Azure OpenAI Service agora faz parte do Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL do endpoint do Azure OpenAI (endpoint do recurso do Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Nome da implantação do modelo de texto (candidato do curso: `gpt-6-luna`, versão do Azure `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Nome da implantação do modelo de embeddings (padrão do curso: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Implantação de imagem separada para a aula 09; nunca use a implantação de texto
- `AZURE_OPENAI_API_VERSION` - Versão da API (padrão: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Para modelos do Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL base do recurso do Microsoft Foundry (por exemplo, `https://<resource-name>.services.ai.azure.com`, sem `/models` sufixo) para o catálogo de modelos multiprovedor; os exemplos acrescentam `/openai/v1/` e usam o `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Chave da API do Microsoft Foundry Models (substitui o `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Somente para o exemplo independente da receita em Python da Aula 06: `key` (padrão) ou `entra` usando credenciais da CLI do Azure. Outros exemplos que usam chave não leem esta opção.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` implantação usada pela receita independente da Aula 06 e `temperature` exemplos com raciocínio desativado
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` implantação usada para embeddings de documentos e consultas na aula 20

### Convenções de modelos (importante)

- **Analise a descontinuação e o encerramento separadamente.** A análise datada de **2026-12-11** tem como alvo **2027-06-11**. Registre o provedor, o caminho de hospedagem, a versão exata, o tipo de implantação, o estágio do ciclo de vida e as datas. Uma indicação de GA ou a ausência de uma data não garantem suporte. Consulte [a lista de verificação do ciclo de vida do provedor](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **O candidato à migração de texto é `gpt-6-luna`**, usando a API Responses. Seu lançamento GA verificado no Azure em `2026-09-22` mais a política usual de doze meses resultam em um limite de descontinuação derivado da política em `2027-09-22`; o encerramento programado é separado e está `2028-03-11`. Isso dá suporte ao período da análise, não à conclusão de laboratórios ao vivo. Não deduza datas apenas pelas strings de versão. A data de encerramento da versão 1 de embeddings não comprova a disponibilidade para novas assinaturas durante todo o período. A OpenAI direta tem um ciclo de vida separado.
- **O suporte a amostragem varia conforme o modelo.** As aulas 04/e os exercícios da 06 usam `gpt-6-luna` por meio de Chat Completions com `reasoning_effort="none"`, `temperature`/`top_p` e `max_completion_tokens`. Não envie `max_tokens` nem presuma que outros modelos de raciocínio aceitam essas configurações.
- **Mantenha utilizáveis os limites baixos de saída.** Exercícios simples de texto com limites rígidos de tokens desativam o raciocínio (`reasoning={"effort": "none"}` para Responses). Para exercícios que exigem raciocínio, reserve tokens para raciocínio e também para a saída visível. Preserve todos os itens da resposta ao retornar resultados de funções.
- **Preserve os objetivos bloqueados.** O exercício de SFT da aula 18 e as aulas 20/e 21 de geração com Mistral/e Meta permanecem bloqueados durante o período da análise. O suporte à inferência ou RFT não substitui SFT; outro editor não equivale a um laboratório de Mistral/e Meta. A aula 20 regenera todos os vetores de documentos/e de consultas, além do índice FAISS, usando a mesma implantação de embeddings.
- **Imagens usam uma implantação e uma API separadas.** A migração candidata de Python/e TypeScript da aula 09 usa `gpt-image-2.5-flare` com a API Images v1, qualidade média e saída PNG/em base64, sem uma versão datada da API nem a API legada `response_format`. A validação exata do ciclo de vida e das imagens ao vivo continua bloqueada; o caminho .NET não foi validado.
- **Foundry Local não é um endpoint de nuvem substituto direto.** O diagnóstico de texto verificado da CLI 0.14.0 usa `/v1/chat/completions`, não a nuvem `/openai/v1/responses`. O horizonte de suporte da versão prévia não foi resolvido. Uma resposta de texto do Phi em cache não valida embeddings, imagens, agentes hospedados, SFT, Mistral ou Meta. Nunca aplique a pesos baixados datas de encerramento do Azure hospedado.
- **Mantenha os diagnósticos locais limitados.** `19-slm/python/foundrylocal-chat.py` localiza a porta dinâmica do servidor existente e um ID de modelo em cache sem iniciar um servidor nem baixar modelos. Use o host nativo, não a interface de loopback de um Codespace ou contêiner.

### Executar exemplos em Python

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Executar exemplos em TypeScript

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Executar notebooks Jupyter

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Trabalhar com diferentes tipos de aula

- **"Aprender**: Concentre-se na documentação e nos conceitos do README.md
- **"Criar**: Inclua exemplos de código funcionais em Python e TypeScript
- Cada aula tem um README.md com teoria, explicações do código e links para conteúdo em vídeo

## Diretrizes de estilo de código

### Python

- Use `python-dotenv` para gerenciar variáveis de ambiente
- Importe a biblioteca `openai` para interações com a API
- Use `pylint` para linting (alguns exemplos incluem `# pylint: disable=all` por simplicidade)
- Siga as convenções de nomenclatura da PEP 8
- Armazene as credenciais da API no arquivo `.env` , nunca no código

### TypeScript

- Use o pacote `dotenv` para variáveis de ambiente
- Configuração do TypeScript em `tsconfig.json` para cada aplicativo
- Use o pacote `openai` para Azure OpenAI e Microsoft Foundry Models (configure o cliente para usar o endpoint `/openai/v1/` do Foundry). Use `client.responses.create` para exemplos de texto e chamadas de função com `gpt-6-luna`; use `client.chat.completions.create` para modelos específicos do provedor e demonstrações de temperatura configuradas explicitamente
- Use `nodemon` para desenvolvimento com recarga automática
- Compile antes de executar: `npm run build` então `npm start`

### Convenções gerais

- Mantenha os exemplos de código simples e educativos
- Inclua comentários que expliquem os principais conceitos
- O código de cada aula deve ser independente e executável
- Use nomenclatura consistente: `aoai-` prefixo para Azure OpenAI, `oai-` para a API da OpenAI, `githubmodels-` para Microsoft Foundry Models (prefixo legado mantido desde a época do GitHub Models)

## Diretrizes de documentação

### Estilo Markdown

- Use links Markdown descritivos, com o texto do link entre colchetes e a URL entre parênteses
- Links relativos devem começar com `./` ou `../`
- Todos os links para domínios da Microsoft devem incluir o ID de rastreamento: `?WT.mc_id=academic-105485-koreyst`
- Links para o diretório `translations/` gerado não precisam de IDs de rastreamento; os arquivos de destino ainda devem existir
- Não use localidades específicas de países nas URLs (evite `/en-us/`)
- Imagens armazenadas na pasta `./images` com nomes descritivos
- Use caracteres em inglês, números e hífens nos nomes de arquivo

### Suporte a traduções

- O repositório oferece suporte a mais de 40 idiomas por meio de GitHub Actions automatizadas
- Traduções armazenadas no diretório `translations/` diretório
- Não envie traduções parciais
- Traduções automáticas não são aceitas
- Imagens traduzidas armazenadas no diretório `translated_images/` diretório

## Testes e validação

### Verificações antes do envio

Este repositório usa GitHub Actions para validação. Antes de enviar PRs:

1. **Verifique os links Markdown**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Testes manuais**:
   - Teste os exemplos em Python: ative o venv e execute os scripts
   - Teste os exemplos em TypeScript: `npm install`, `npm run build`, `npm start`
   - Verifique se as variáveis de ambiente estão configuradas corretamente
   - Verifique se as chaves de API funcionam com os exemplos de código

3. **Exemplos de código**:
   - Certifique-se de que todo o código seja executado sem erros
   - Teste com Azure OpenAI e a API da OpenAI, quando aplicável
   - Verifique se os exemplos funcionam com Microsoft Foundry Models, quando houver suporte

### Testes automatizados

Execute os testes dos utilitários compartilhados e as verificações de regressão dos exemplos científicos na raiz do repositório:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

As verificações científicas executam o código dos notebooks com bibliotecas numéricas reais e respostas sintéticas de
provedores. Elas não validam a disponibilidade de modelos ao vivo, credenciais ou
o comportamento do serviço. Mantenha separados os testes com provedores ao vivo e nunca inclua segredos nos commits.
Os testes de solicitações de modelo usam o SDK real do OpenAI para Python com um transporte HTTP simulado;
eles validam a serialização das solicitações e o tratamento das respostas, não a inferência hospedada.

## Diretrizes para pull requests

### Antes de enviar

1. Teste as alterações de código em Python e TypeScript, quando aplicável
2. Execute a validação Markdown (executada automaticamente em PRs)
3. Certifique-se de que todas as URLs da Microsoft tenham IDs de rastreamento
4. Verifique se os links relativos são válidos
5. Verifique se as imagens estão referenciadas corretamente

### Formato do título da PR

- Use títulos descritivos: `[Lesson 06] Fix Python example typo` ou `Update README for lesson 08`
- Referencie números de issues, quando aplicável: `Fixes #123`

### Descrição da PR

- Explique o que foi alterado e por quê
- Inclua links para issues relacionadas
- Para alterações de código, especifique quais exemplos foram testados
- Para PRs de tradução, inclua todos os arquivos para uma tradução completa

### Requisitos para contribuir

- Assine o Microsoft CLA (automático na primeira PR)
- Faça um fork do repositório para sua conta antes de fazer alterações
- Uma PR por alteração lógica (não combine correções sem relação entre si)
- Mantenha as PRs focadas e pequenas sempre que possível

## Fluxos de trabalho comuns

### Adicionar um novo exemplo de código

1. Acesse o diretório da aula apropriada
2. Crie o exemplo no subdiretório `python/` ou `typescript/` subdiretório
3. Siga a convenção de nomenclatura: `{provider}-{example-name}.{py|ts|js}`
4. Teste com credenciais reais da API
5. Documente quaisquer novas variáveis de ambiente no README da aula

### Atualizar a documentação

1. Edite o README.md no diretório da aula
2. Siga as diretrizes de Markdown (IDs de rastreamento, links relativos)
3. As atualizações das traduções são tratadas pelo GitHub Actions (não edite manualmente)
4. Teste se todos os links são válidos

### Trabalhar com Dev Containers

1. O repositório inclui `.devcontainer/devcontainer.json`
2. O script pós-criação instala automaticamente as dependências do Python
3. As extensões para Python e Jupyter já estão pré-configuradas
4. O ambiente é baseado em `mcr.microsoft.com/devcontainers/universal:2.13`, com Python 3.14.11 selecionado pelo recurso Python

## Implantação e publicação

Este é um repositório de aprendizado — não há processo de implantação. O currículo é consumido por:

1. **Repositório do GitHub**: Acesso direto ao código e à documentação
2. **GitHub Codespaces**: Ambiente instantâneo de desenvolvimento com configuração prévia
3. **Microsoft Learn**: O conteúdo pode ser distribuído na plataforma oficial de aprendizagem
4. **docsify**: Site de documentação criado com Markdown (consulte `docsifytopdf.js` e `package.json`)

### Criando um site de documentação

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Solução de problemas

### Problemas comuns

**Erros de importação do Python**:
- Certifique-se de que o ambiente virtual esteja ativado
- Execute `pip install -r requirements.txt`
- Verifique se a versão do Python é 3.12 ou posterior (3.14.11 recomendado)

**Erros de compilação do TypeScript**:
- Execute `npm install` no diretório específico do app
- Verifique se a versão do Node.js é compatível
- Limpe `node_modules` e reinstale, se necessário

**Erros de autenticação da API**:
- Verifique se o `.env` arquivo existe e contém os valores corretos
- Verifique se as chaves de API são válidas e não expiraram
- Certifique-se de que os URLs dos endpoints estejam corretos para sua região

**Variáveis de ambiente ausentes**:
- Copie `.env.copy` para `.env`
- Preencha todos os valores obrigatórios da lição em que você está trabalhando
- Reinicie o aplicativo após fazer as atualizações `.env`

## Recursos adicionais

- [Guia de configuração do curso](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Diretrizes de contribuição](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Código de conduta](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Política de segurança](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord do Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Coleção de exemplos avançados de código](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Observações específicas do projeto

- Este é um **repositório educacional** com foco no aprendizado, não em código de produção
- Os exemplos são intencionalmente simples e focados no ensino de conceitos
- A qualidade do código é equilibrada com a clareza didática
- Cada lição é independente e pode ser concluída separadamente
- O repositório oferece suporte a vários provedores de API: Azure OpenAI, OpenAI, Microsoft Foundry Models e provedores offline, como Foundry Local e Ollama
- O conteúdo é multilíngue e conta com fluxos de trabalho automatizados de tradução
- Comunidade ativa no Discord para dúvidas e suporte

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->