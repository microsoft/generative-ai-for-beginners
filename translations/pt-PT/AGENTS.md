# AGENTS.md

## Visão geral do projeto

Este repositório contém um currículo abrangente de 21 aulas que ensina os fundamentos da IA generativa e o desenvolvimento de aplicações. O curso foi concebido para principiantes e abrange tudo, desde conceitos básicos até à criação de aplicações prontas para produção.

**Tecnologias principais:**
- Python 3.12+ (Python 3.14.11 recomendado) com bibliotecas: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript com Node.js e bibliotecas: `openai` (Azure OpenAI e Microsoft Foundry Models, ambos através do `/openai/v1/` endpoint)
- A versão beta do `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK foi descontinuado em 2026-08-26; não o utilize — use o `openai` SDK com o endpoint do Foundry `/openai/v1/` em vez disso
- Azure OpenAI Service, OpenAI API e Microsoft Foundry Models (GitHub Models foi descontinuado no final de julho de 2026)
- Notebooks Jupyter para aprendizagem interativa
- Dev Containers para um ambiente de desenvolvimento consistente

**Estrutura do repositório:**
- Diretórios de aulas numerados, num total de 21 (00-21) com READMEs, exemplos de código e exercícios
- Várias implementações: exemplos em Python, TypeScript e, por vezes, .NET
- Diretório de traduções com versões em mais de 40 idiomas
- Configuração centralizada através do `.env` ficheiro (utilize `.env.copy` como modelo)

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

Utilize Python 3.14.11 para novos ambientes. Python 3.12 é a versão mínima suportada.
Crie um ambiente separado para as aulas que tenham o seu próprio ficheiro de requisitos.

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
2. O Dev Container irá automaticamente:
   - Instalar as dependências de Python a partir de `requirements.txt`
   - Executar o script pós-criação (`.devcontainer/post-create.sh`)
   - Configurar o kernel Jupyter

## Fluxo de trabalho de desenvolvimento

### Variáveis de ambiente

Todas as aulas que necessitam de acesso à API utilizam variáveis de ambiente definidas em `.env`:

- `OPENAI_API_KEY` - Para a OpenAI API
- `OPENAI_IMAGE_MODEL` - Substituição opcional direta do instantâneo de imagem da OpenAI (predefinição: `gpt-image-2.5-flare-2026-09-08`; a condição de ciclo de vida permanece em aberto)
- `AZURE_OPENAI_API_KEY` - Para Azure OpenAI no Microsoft Foundry (Azure OpenAI Service faz agora parte do Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL do endpoint do Azure OpenAI (endpoint do recurso do Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Nome da implementação do modelo de texto (candidato para o curso: `gpt-6-luna`, versão do Azure `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Nome da implementação do modelo de incorporações (predefinição do curso: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Implementação de imagem separada para a aula 09; nunca utilize a implementação de texto
- `AZURE_OPENAI_API_VERSION` - Versão da API (predefinição: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Para modelos Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL base do recurso Microsoft Foundry (por exemplo, `https://<resource-name>.services.ai.azure.com`, sem `/models` sufixo) para o catálogo de modelos multiprovedor; os exemplos acrescentam `/openai/v1/` e utilizam o `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Chave da API do Microsoft Foundry Models (substitui o `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Apenas para o exemplo autónomo da receita em Python da aula 06: `key` (predefinição) ou `entra` utilizando credenciais da CLI do Azure. Os outros exemplos que utilizam chaves não leem esta opção.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` implementação utilizada pela receita autónoma da aula 06 e `temperature` exemplos com raciocínio desativado
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` implementação utilizada para incorporações de documentos e consultas na aula 20

### Convenções relativas aos modelos (importante)

- **Analise separadamente a descontinuação e o fim de vida.** A análise datada de **2026-12-11** tem como alvo **2027-06-11**. Registe o fornecedor, o método de alojamento, a versão exata, o tipo de implementação, a fase do ciclo de vida e as datas. Uma indicação de disponibilidade geral (GA) ou a ausência de uma data não garantem suporte. Consulte [a lista de verificação do ciclo de vida do fornecedor](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **O candidato à migração de texto é `gpt-6-luna`**, que utiliza a Responses API. O seu lançamento GA verificado no Azure em `2026-09-22` juntamente com a política normal de doze meses, estabelece um limite de descontinuação derivado da política em `2027-09-22`; a data de fim de vida programada é, separadamente, `2028-03-11`. Isto sustenta o período da análise, não a conclusão das aulas práticas em ambiente real. Não deduza datas apenas a partir das cadeias de versão. A data de fim de vida da versão 1 das incorporações não comprova a disponibilidade para novas subscrições durante todo o período. A OpenAI direta tem um ciclo de vida separado.
- **O suporte para amostragem depende do modelo.** As aulas 04/e 06 incluem exercícios que utilizam `gpt-6-luna` através de Chat Completions com `reasoning_effort="none"`, `temperature`/`top_p` e `max_completion_tokens`. Não envie `max_tokens` nem presuma que outros modelos de raciocínio aceitam estas definições.
- **Mantenha utilizáveis os limites reduzidos de saída.** Os exercícios de texto simples com limites de tokens apertados desativam o raciocínio (`reasoning={"effort": "none"}` para Responses). Nos exercícios que necessitam de raciocínio, reserve tokens tanto para o raciocínio como para a saída visível. Preserve todos os itens de saída da resposta ao devolver resultados de funções.
- **Preserve os objetivos bloqueados.** O exercício de SFT da aula 18 e as aulas 20/e 21, que utilizam Mistral/e geração com Meta, permanecem bloqueados durante o período da análise. O suporte para inferência ou RFT não substitui o SFT; outro editor não equivale a um laboratório Mistral/Meta. A aula 20 volta a gerar todos os vetores de documentos/e consultas, bem como o respetivo índice FAISS, com a mesma implementação de incorporações.
- **As imagens utilizam uma implementação e uma API separadas.** O candidato em Python da aula 09/e a migração de TypeScript utilizam `gpt-image-2.5-flare` com a Images API v1, qualidade média e saída PNG/em base64, sem uma versão da API datada nem a API legada `response_format`. A validação exata do ciclo de vida e das imagens em ambiente real continua bloqueada; o percurso .NET não está validado.
- **Foundry Local não é um endpoint na nuvem diretamente substituível.** O diagnóstico de texto verificado da CLI 0.14.0 utiliza `/v1/chat/completions`, não `/openai/v1/responses`na nuvem. O horizonte de suporte da versão de pré-visualização não está definido. Uma resposta de texto Phi em cache não valida incorporações, imagens, agentes alojados, SFT, Mistral ou Meta. Nunca aplique datas de fim de vida do Azure alojado a pesos transferidos.
- **Mantenha os diagnósticos locais limitados.** `19-slm/python/foundrylocal-chat.py` deteta a porta dinâmica do servidor existente e um ID de modelo em cache, sem iniciar um servidor nem transferir modelos. Utilize o anfitrião nativo, não a interface de loopback de um Codespace ou contentor.

### Executar exemplos de Python

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Executar exemplos de TypeScript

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

### Trabalhar com diferentes tipos de aulas

- **"Aprender**: Dê prioridade à documentação e aos conceitos apresentados em README.md
- **"Criar**: Inclua exemplos de código funcionais em Python e TypeScript
- Cada aula tem um README.md com teoria, explicações do código e ligações para conteúdos em vídeo

## Diretrizes de estilo de código

### Python

- Utilize `python-dotenv` para gerir variáveis de ambiente
- Importe a biblioteca `openai` para interações com a API
- Utilize `pylint` para análise estática (alguns exemplos incluem `# pylint: disable=all` por uma questão de simplicidade)
- Siga as convenções de nomenclatura da PEP 8
- Guarde as credenciais da API no ficheiro `.env` , nunca no código

### TypeScript

- Utilize o pacote `dotenv` para variáveis de ambiente
- Configure o TypeScript em `tsconfig.json` para cada aplicação
- Utilize o pacote `openai` para Azure OpenAI e Microsoft Foundry Models (aponte o cliente para o endpoint `/openai/v1/` do Foundry). Utilize `client.responses.create` para exemplos de texto e chamadas de funções com `gpt-6-luna`; utilize `client.chat.completions.create` para modelos específicos do fornecedor e demonstrações de temperatura explicitamente configuradas
- Utilize `nodemon` para desenvolvimento com recarregamento automático
- Compile antes de executar: `npm run build` e, em seguida, `npm start`

### Convenções gerais

- Mantenha os exemplos de código simples e pedagógicos
- Inclua comentários que expliquem os conceitos principais
- O código de cada aula deve ser autónomo e executável
- Utilize uma nomenclatura consistente: `aoai-` prefixo para Azure OpenAI, `oai-` para OpenAI API, `githubmodels-` para Microsoft Foundry Models (prefixo legado mantido desde a época do GitHub Models)

## Diretrizes de documentação

### Estilo Markdown

- Utilize ligações Markdown descritivas, com o texto da ligação entre parênteses retos e o URL entre parênteses curvos
- As ligações relativas devem começar por `./` ou `../`
- Todas as ligações para domínios Microsoft devem incluir o ID de acompanhamento: `?WT.mc_id=academic-105485-koreyst`
- As ligações para o diretório `translations/` gerado não precisam de IDs de acompanhamento; os ficheiros de destino têm, ainda assim, de existir
- Não utilize URLs com variantes específicas de países (evite `/en-us/`)
- As imagens devem ser guardadas na pasta `./images` com nomes descritivos
- Utilize caracteres ingleses, números e hífenes nos nomes dos ficheiros

### Suporte para traduções

- O repositório suporta mais de 40 idiomas através de GitHub Actions automatizadas
- As traduções estão guardadas no diretório `translations/` do repositório
- Não submeta traduções parciais
- Não são aceites traduções automáticas
- As imagens traduzidas estão guardadas no diretório `translated_images/` do repositório

## Testes e validação

### Verificações antes da submissão

Este repositório utiliza GitHub Actions para validação. Antes de submeter pull requests:

1. **Verifique as ligações Markdown**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Testes manuais**:
   - Teste os exemplos de Python: ative o venv e execute os scripts
   - Teste os exemplos de TypeScript: `npm install`, `npm run build`, `npm start`
   - Verifique se as variáveis de ambiente estão configuradas corretamente
   - Confirme que as chaves da API funcionam com os exemplos de código

3. **Exemplos de código**:
   - Certifique-se de que todo o código é executado sem erros
   - Teste com Azure OpenAI e OpenAI API, quando aplicável
   - Verifique se os exemplos funcionam com Microsoft Foundry Models, quando suportado

### Testes automatizados

Execute os testes das ferramentas partilhadas e as verificações de regressão dos exemplos científicos a partir da raiz do repositório:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

As verificações científicas executam o código dos notebooks com bibliotecas numéricas reais e respostas sintéticas de
fornecedores. Não validam a disponibilidade de modelos em ambiente real, as credenciais nem o
comportamento do serviço. Mantenha separados os testes com fornecedores em ambiente real e nunca submeta os respetivos segredos.
Os testes de pedidos a modelos utilizam o SDK real de Python da OpenAI com um transporte HTTP simulado;
validam a serialização dos pedidos e o tratamento das respostas, não a inferência alojada.

## Diretrizes para pull requests

### Antes de submeter

1. Teste as alterações de código em Python e TypeScript, quando aplicável
2. Execute a validação Markdown (executada automaticamente em cada PR)
3. Certifique-se de que todas as URLs da Microsoft incluem IDs de acompanhamento
4. Verifique se as ligações relativas são válidas
5. Confirme que as imagens estão corretamente referenciadas

### Formato do título do PR

- Utilize títulos descritivos: `[Lesson 06] Fix Python example typo` ou `Update README for lesson 08`
- Referencie os números das issues, quando aplicável: `Fixes #123`

### Descrição do PR

- Explique o que foi alterado e porquê
- Inclua ligações para issues relacionadas
- Nas alterações de código, especifique que exemplos foram testados
- Nos PRs de tradução, inclua todos os ficheiros necessários para uma tradução completa

### Requisitos de contribuição

- Assine o Microsoft CLA (automaticamente no primeiro PR)
- Crie um fork do repositório para a sua conta antes de fazer alterações
- Um PR por alteração lógica (não combine correções sem relação entre si)
- Sempre que possível, mantenha os PRs focados e pequenos

## Fluxos de trabalho comuns

### Adicionar um novo exemplo de código

1. Aceda ao diretório da aula adequada
2. Crie o exemplo no subdiretório `python/` ou `typescript/` do projeto
3. Siga a convenção de nomenclatura: `{provider}-{example-name}.{py|ts|js}`
4. Teste com credenciais reais da API
5. Documente no README da aula todas as novas variáveis de ambiente

### Atualizar a documentação

1. Edite o README.md no diretório da aula
2. Siga as diretrizes Markdown (IDs de acompanhamento, ligações relativas)
3. As atualizações das traduções são geridas por GitHub Actions (não as edite manualmente)
4. Verifique se todas as ligações são válidas

### Trabalhar com Dev Containers

1. O repositório inclui `.devcontainer/devcontainer.json`
2. O script pós-criação instala automaticamente as dependências de Python
3. As extensões para Python e Jupyter estão pré-configuradas
4. O ambiente baseia-se em `mcr.microsoft.com/devcontainers/universal:2.13`, com Python 3.14.11 selecionado pela funcionalidade Python

## Implementação e publicação

Este é um repositório de aprendizagem — não existe um processo de implementação. O currículo é utilizado através de:

1. **Repositório GitHub**: Acesso direto ao código e à documentação
2. **GitHub Codespaces**: Ambiente de desenvolvimento instantâneo com configuração prévia
3. **Microsoft Learn**: O conteúdo pode ser publicado na plataforma oficial de aprendizagem
4. **docsify**: Site de documentação criado a partir de Markdown (consulte `docsifytopdf.js` e `package.json`)

### Criar um site de documentação

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Resolução de problemas

### Problemas comuns

**Erros de importação do Python**:
- Certifique-se de que o ambiente virtual está ativado
- Execute `pip install -r requirements.txt`
- Verifique se a versão do Python é 3.12 ou posterior (recomendada: 3.14.11)

**Erros de compilação do TypeScript**:
- Execute `npm install` no diretório da aplicação em questão
- Verifique se a versão do Node.js é compatível
- Limpe `node_modules` e, se necessário, instale novamente

**Erros de autenticação da API**:
- Verifique se o ficheiro `.env` existe e contém os valores corretos
- Verifique se as chaves da API são válidas e não expiraram
- Certifique-se de que os URLs dos pontos de acesso estão corretos para a sua região

**Variáveis de ambiente em falta**:
- Copie `.env.copy` para `.env`
- Preencha todos os valores obrigatórios para a lição em que está a trabalhar
- Reinicie a aplicação depois de atualizar `.env`

## Recursos adicionais

- [Guia de configuração do curso](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Diretrizes de contribuição](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Código de conduta](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Política de segurança](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord do Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Coleção de exemplos de código avançados](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Notas específicas do projeto

- Este é um **repositório educativo** centrado na aprendizagem, não em código de produção
- Os exemplos são intencionalmente simples e centrados no ensino de conceitos
- A qualidade do código é equilibrada com a clareza pedagógica
- Cada lição é autónoma e pode ser concluída de forma independente
- O repositório suporta vários fornecedores de API: Azure OpenAI, OpenAI, Microsoft Foundry Models e fornecedores offline, como Foundry Local e Ollama
- O conteúdo é multilingue, com fluxos de trabalho de tradução automatizados
- Comunidade ativa no Discord para perguntas e apoio

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->