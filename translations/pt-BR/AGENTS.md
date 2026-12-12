# AGENTS.md

## Visão Geral do Projeto

Este repositório contém um currículo abrangente de 21 aulas ensinando fundamentos de IA Generativa e desenvolvimento de aplicações. O curso é projetado para iniciantes e cobre desde conceitos básicos até a construção de aplicações prontas para produção.

**Principais Tecnologias:**
- Python 3.12+ (Python 3.14.11 recomendado) com bibliotecas: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript com Node.js e bibliotecas: `openai` (Azure OpenAI e Microsoft Foundry Models, ambos por meio do `/openai/v1/` endpoint)
- A versão beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK foi descontinuado em 2026-08-26; não o use — use o `openai` SDK para o Foundry `/openai/v1/` endpoint em vez disso
- Azure OpenAI Service, OpenAI API e Microsoft Foundry Models (GitHub Models foi descontinuado no final de julho de 2026)
- Jupyter Notebooks para aprendizado interativo
- Dev Containers para um ambiente de desenvolvimento consistente

**Estrutura do Repositório:**
- 21 diretórios numerados de aulas (00-21) contendo READMEs, exemplos de código e tarefas
- Múltiplas implementações: exemplos em Python, TypeScript e às vezes .NET
- Diretório de traduções com versões em mais de 40 idiomas
- Configuração centralizada via arquivo `.env` (use `.env.copy` como modelo)

## Comandos de Configuração

### Configuração Inicial do Repositório

```bash
# Clone o repositório
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copie o template do ambiente
cp .env.copy .env
# Edite o .env com suas chaves API e endpoints
```

### Configuração do Ambiente Python

Use Python 3.14.11 para novos ambientes. Python 3.12 é a versão mínima com suporte.
Crie um ambiente separado para as aulas com seu próprio arquivo de requisitos.

```bash
# Criar ambiente virtual
python3 -m venv venv

# Ativar ambiente virtual
# No macOS/Linux:
source venv/bin/activate
# No Windows:
venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt
```

### Configuração Node.js/TypeScript

```bash
# Instale as dependências no nível root (para ferramentas de documentação)
npm install

# Para exemplos de TypeScript de lições individuais, navegue até a lição específica:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Configuração do Dev Container (Recomendado)

O repositório inclui uma configuração `.devcontainer` para GitHub Codespaces ou VS Code Dev Containers:

1. Abra o repositório no GitHub Codespaces ou no VS Code com a extensão Dev Containers
2. O Dev Container automaticamente:
   - Instala dependências Python do `requirements.txt`
   - Executa o script pós-criação (`.devcontainer/post-create.sh`)
   - Configura o kernel do Jupyter

## Fluxo de Desenvolvimento

### Variáveis de Ambiente

Todas as aulas que requerem acesso à API usam variáveis de ambiente definidas no `.env`:

- `OPENAI_API_KEY` - Para a API da OpenAI
- `AZURE_OPENAI_API_KEY` - Para o Azure OpenAI no Microsoft Foundry (O Azure OpenAI Service agora faz parte do Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL do endpoint do Azure OpenAI (Endpoint do recurso do Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Nome da implantação do modelo de conclusão de chat (padrão do curso: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Nome da implantação do modelo de embeddings (padrão do curso: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Versão da API (padrão: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Para modelos do Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL base do recurso do Microsoft Foundry (por exemplo, `https://<resource-name>.services.ai.azure.com`, sem `/models` sufixo) para o catálogo de modelos multiprovedor; os exemplos acrescentam `/openai/v1/` e usam o `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Chave da API do Microsoft Foundry Models (substitui a chave descontinuada `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Um modelo sem raciocínio (por exemplo, `Llama-3.3-70B-Instruct`) usado pelos `temperature` exemplos, pois modelos de raciocínio não oferecem suporte a controles de amostragem

### Convenções de Modelos (importante)

- **Modelo de chat padrão é `gpt-5-mini`** - um modelo atual e não depreciado de **raciocínio**. A partir de 2026, os modelos antigos "mini" que suportam temperatura (`gpt-4o-mini`, `gpt-4.1-mini`) estão *depreciando*, então o currículo padroniza na família GPT-5.
- **Modelos de raciocínio rejeitam `temperature` e `top_p`**, e usam `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) ao invés de `max_tokens`. Não adicione `temperature`/`top_p`/`max_tokens` em exemplos que chamem o `gpt-5-mini`.
- **Para demonstrar `temperature`**, os exemplos usam um modelo **Llama** (`Llama-3.3-70B-Instruct`) via o endpoint Microsoft Foundry Models (`AZURE_INFERENCE_CHAT_MODEL`). Controle modelos de raciocínio com engenharia de prompt + controles de raciocínio em vez de botões de amostragem.
- **Fine-tuning (aula 18)** mantém o `gpt-4.1-mini`: GPT-5 só suporta fine-tuning por reforço (RFT), não o fine-tuning supervisionado (SFT) mostrado nessa aula.
- As aulas 20 (Mistral) e 21 (Meta) mantêm o uso de `temperature`/`max_tokens` pois são focadas em modelos Mistral/Llama que os suportam.

### Executando Exemplos em Python

```bash
# Navegue até o diretório da lição
cd 06-text-generation-apps/python

# Execute um script Python
python aoai-app.py
```

### Executando Exemplos em TypeScript

```bash
# Navegue até o diretório do aplicativo TypeScript
cd 06-text-generation-apps/typescript/recipe-app

# Compile o código TypeScript
npm run build

# Execute o aplicativo
npm start
```

### Executando Jupyter Notebooks

```bash
# Inicie o Jupyter na raiz do repositório
jupyter notebook

# Ou use o VS Code com a extensão Jupyter
```

### Trabalhando com Diferentes Tipos de Aula

- Aulas **"Aprender"**: Foco na documentação README.md e conceitos
- Aulas **"Construir"**: Incluem exemplos funcionais em Python e TypeScript
- Cada aula possui README.md com teoria, explicações de código e links para conteúdo em vídeo

## Diretrizes de Estilo de Código

### Python

- Use `python-dotenv` para gerenciamento de variáveis de ambiente
- Importe a biblioteca `openai` para interações com a API
- Use `pylint` para linting (alguns exemplos incluem `# pylint: disable=all` para simplicidade)
- Siga as convenções de nomenclatura PEP 8
- Guarde credenciais da API no arquivo `.env`, nunca no código

### TypeScript

- Use o `dotenv` pacote para variáveis de ambiente
- Configuração do TypeScript em `tsconfig.json` para cada app
- Use o `openai` pacote para Azure OpenAI e Microsoft Foundry Models (configure o cliente para usar o `/openai/v1/` endpoint). Chame `client.responses.create` para modelos OpenAI, como `gpt-5-mini`; use `client.chat.completions.create` para modelos que não sejam OpenAI (por exemplo, Llama, Mistral) e para as `temperature` demonstrações
- Use `nodemon` para desenvolvimento com recarga automática
- Compile antes de executar: `npm run build` e depois `npm start`

### Convenções Gerais

- Mantenha exemplos simples e educacionais
- Inclua comentários explicando conceitos-chave
- Código de cada aula deve ser autocontido e executável
- Use nomenclatura consistente: prefixo `aoai-` para Azure OpenAI, `oai-` para OpenAI API, `githubmodels-` para Microsoft Foundry Models (prefixo legado do tempo GitHub Models)

## Diretrizes de Documentação

### Estilo Markdown

- Use links Markdown descritivos, com o texto do link entre colchetes e a URL entre parênteses
- Links relativos devem começar com `./` ou `../`
- Todos os links para domínios da Microsoft devem incluir o ID de rastreamento: `?WT.mc_id=academic-105485-koreyst`
- Links para o diretório gerado `translations/` não precisam de IDs de rastreamento; os arquivos de destino ainda devem existir
- Não use localidades específicas de países em URLs (evite `/en-us/`)
- Imagens armazenadas na `./images` pasta com nomes descritivos
- Use caracteres do alfabeto inglês, números e hífens nos nomes de arquivos

### Suporte a Tradução

- Repositório suporta mais de 40 idiomas via GitHub Actions automatizadas
- Traduções armazenadas no diretório `translations/`
- Não envie traduções parciais
- Traduções automáticas por máquina não são aceitas
- Imagens traduzidas armazenadas no diretório `translated_images/`

## Testes e Validação

### Verificações antes do envio

Este repositório usa GitHub Actions para validação. Antes de enviar Pull Requests:

1. **Verifique links em Markdown**:
   ```bash
   # O fluxo de trabalho validate-markdown.yml verifica:
   # - Caminhos relativos quebrados
   # - IDs de rastreamento ausentes nos caminhos
   # - IDs de rastreamento ausentes nas URLs
   # - URLs com localidade do país
   # - URLs externas quebradas
   ```

2. **Testes manuais**:
   - Teste exemplos Python: Ative venv e execute scripts
   - Teste exemplos TypeScript: `npm install`, `npm run build`, `npm start`
   - Verifique se variáveis de ambiente estão configuradas corretamente
   - Confirme que chaves API funcionam com os exemplos de código

3. **Exemplos de Código**:
   - Assegure que todo código rode sem erros
   - Teste com Azure OpenAI e OpenAI API quando aplicável
   - Verifique se os exemplos funcionam com Microsoft Foundry Models onde suportado

### Testes Automatizados

Execute os testes dos utilitários compartilhados e as verificações de regressão das amostras científicas a partir da raiz do repositório:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

As verificações científicas executam código de notebook com bibliotecas numéricas reais e sintéticas
respostas de provedores. Elas não validam a disponibilidade de modelos ativos, credenciais ou
o comportamento do serviço. Mantenha as verificações com provedores ativos separadas e nunca inclua os segredos delas em commits.

## Diretrizes para Pull Requests

### Antes de Enviar

1. Teste mudanças de código em Python e TypeScript quando aplicável
2. Rode validação Markdown (disparado automaticamente no PR)
3. Garanta que IDs de rastreamento estão presentes em todas URLs Microsoft
4. Verifique se links relativos são válidos
5. Confirme que imagens estão corretamente referenciadas

### Formato do Título do PR

- Use títulos descritivos: `[Lesson 06] Corrige erro de digitação no exemplo Python` ou `Atualiza README para aula 08`
- Referencie números de issues quando aplicável: `Corrige #123`

### Descrição do PR

- Explique o que foi alterado e por quê
- Link para issues relacionadas
- Para mudanças de código, especifique quais exemplos foram testados
- Para PRs de tradução, inclua todos os arquivos para tradução completa

### Requisitos para Contribuição

- Assine o Microsoft CLA (automático no primeiro PR)
- Faça fork do repositório para sua conta antes de modificar
- Um PR por mudança lógica (não combine correções não relacionadas)
- Mantenha PRs focados e pequenos quando possível

## Fluxos Comuns de Trabalho

### Adicionando um Novo Exemplo de Código

1. Navegue até o diretório da aula apropriada
2. Crie o exemplo na subpasta `python/` ou `typescript/`
3. Siga a convenção de nomes: `{provider}-{nome-exemplo}.{py|ts|js}`
4. Teste com credenciais reais da API
5. Documente novas variáveis de ambiente no README da aula

### Atualizando Documentação

1. Edite README.md no diretório da aula
2. Siga diretrizes Markdown (IDs de rastreamento, links relativos)
3. Atualizações em traduções são feitas por GitHub Actions (não edite manualmente)
4. Teste se todos os links são válidos

### Trabalhando com Dev Containers

1. O repositório inclui `.devcontainer/devcontainer.json`
2. O script pós-criação instala automaticamente as dependências do Python
3. As extensões para Python e Jupyter vêm pré-configuradas
4. O ambiente é baseado em `mcr.microsoft.com/devcontainers/universal:2.13`, com Python 3.14.11 selecionado pelo recurso Python

## Implantação e Publicação

Este é um repositório de aprendizado - não existe processo de implantação. O currículo é consumido por:

1. **Repositório GitHub**: Acesso direto ao código e documentação
2. **GitHub Codespaces**: Ambiente de desenvolvimento instantâneo com configuração prévia
3. **Microsoft Learn**: Conteúdo pode ser distribuído para plataforma oficial de aprendizado
4. **docsify**: Site de documentação gerado a partir de Markdown (veja `docsifytopdf.js` e `package.json`)

### Construindo Site de Documentação

```bash
# Gerar PDF da documentação (se necessário)
npm run convert
```

## Solução de Problemas

### Problemas Comuns

**Erros de Importação em Python**:
- Garanta que o ambiente virtual esteja ativado
- Execute `pip install -r requirements.txt`
- Verifique se a versão do Python é 3.12 ou posterior (3.14.11 recomendado)

**Erros de Build em TypeScript**:
- Rode `npm install` no diretório da app específica
- Verifique se a versão do Node.js é compatível
- Limpe `node_modules` e reinstale se necessário

**Erros de Autenticação da API**:
- Verifique se o arquivo `.env` existe e possui valores corretos
- Cheque se as chaves API são válidas e não expiradas
- Certifique-se que URLs dos endpoints estão corretos para sua região

**Variáveis de Ambiente Faltando**:
- Copie `.env.copy` para `.env`
- Preencha todos os valores requeridos para a aula em que você está trabalhando
- Reinicie sua aplicação após atualizar `.env`

## Recursos Adicionais

- [Guia de configuração do curso](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Diretrizes para contribuições](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Código de Conduta](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Política de Segurança](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord do Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Coleção de exemplos avançados de código](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Notas Específicas do Projeto

- Este é um **repositório educacional** focado em aprendizado, não código de produção
- Exemplos são intencionalmente simples e focados em ensino de conceitos
- Qualidade de código é equilibrada com clareza educacional
- Cada aula é autocontida e pode ser concluída de forma independente
- O repositório suporta múltiplos provedores de API: Azure OpenAI, OpenAI, Microsoft Foundry Models e provedores offline como Foundry Local e Ollama
- Conteúdo é multilíngue com fluxos automáticos de tradução
- Comunidade ativa no Discord para perguntas e suporte

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->