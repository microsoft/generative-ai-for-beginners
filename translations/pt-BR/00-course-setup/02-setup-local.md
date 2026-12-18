# Configuração local 🖥️

**Use este guia se preferir executar tudo no seu próprio laptop.**   
Você tem duas opções: **(A) Python nativo + ambiente virtual** ou **(B) Contêiner de desenvolvimento do VS Code com Docker**.  
Escolha a opção que parecer mais fácil — ambas levam às mesmas lições.

## 1. Pré-requisitos

| Ferramenta               | Versão / Observações                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) recomendado; Python 3.12 é o mínimo |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) para os exemplos de TypeScript nas lições 6 a 9 e 11 |
| **Git**            | Mais recente (incluído com o Xcode / Git para Windows / gerenciador de pacotes do Linux)                   |
| **VS Code**        | Opcional, mas recomendado <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Somente* para a opção B. Instalação gratuita: <https://docs.docker.com/desktop/>                |

> 💡 **Dica** – Verifique as ferramentas em um terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Para os exemplos de TypeScript, confira `node --version` antes de instalar as dependências. Em cada diretório de exemplo, execute `npm ci`, `npm run build`, e `npm start`. Mantenha o compilador TypeScript 5 incluído: os exemplos usam `ts-node`, que precisa de uma API do compilador que o TypeScript 7 não oferece.

O Python 3.14 recebe correções de bugs e de segurança do projeto Python. As versões Python
3.12 e 3.13 continuam recebendo correções de segurança, mas não são a opção recomendada
para começar em um novo ambiente. Consulte o [status das versões do Python](https://devguide.python.org/versions/)
ao escolher um interpretador.

Comece pela versão recomendada em vez de presumir que uma versão mais recente do Python
tenha pacotes para todas as lições. Em particular, a biblioteca FAISS usada na Lição 20
precisa de uma compilação compatível com sua versão do Python e seu sistema operacional.

## 2. Opção A – Python nativo (mais rápida)

### Etapa 1: clone este repositório

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Etapa 2: crie e ative um ambiente virtual

Primeiro, execute `python --version` para verificar qual interpretador seu terminal está usando.
Se estiver atualizando um ambiente existente, crie um novo com a instalação mais recente do
Python em vez de copiar o ambiente antigo. Um ambiente virtual
mantém os pacotes deste curso separados dos outros projetos.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ O prompt agora deve começar com (.venv)— isso significa que você está dentro do ambiente.

### Etapa 3: instale as dependências

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Se uma lição tiver seu próprio `requirements.txt`, crie um ambiente virtual separado
para essa lição e instale esse arquivo. Assim, as versões do SDK ficam agrupadas;
por exemplo, a Lição 17 usa uma pilha do Agent Framework com versões fixadas separadamente.

Pule para a Seção 3, sobre [chaves de API](#3-add-your-api-keys)

## 2. Opção B – Contêiner de desenvolvimento do VS Code (Docker)

Configuramos este repositório e o curso com um [contêiner de desenvolvimento](https://containers.dev?WT.mc_id=academic-105485-koreyst) que mantém as ferramentas .NET, Node.js e Java da imagem Universal e seleciona o Python 3.14.11. A configuração está em `.devcontainer/devcontainer.json`. Ao abrir um notebook, selecione o kernel **Python (do curso de GenAI)** .

>**Por que escolher esta opção?**
>Ambiente idêntico ao Codespaces; sem divergências de dependências.

### Etapa 0: instale os complementos

Docker Desktop – confirme que ```docker --version``` está funcionando.
Extensão Remote – Containers do VS Code (ID: ms-vscode-remote.remote-containers).

### Etapa 1: abra o repositório no VS Code

Arquivo ▸ Abrir Pasta… → generative-ai-for-beginners

O VS Code detecta .devcontainer/ e exibe uma solicitação.

### Etapa 2: reabra no contêiner

Clique em “Reopen in Container”. A primeira compilação pode levar vários minutos enquanto o Python e os pacotes do curso são instalados.
Quando o prompt do terminal aparecer, você estará dentro do contêiner.

## 2. Opção C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) é um instalador leve para instalar [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python e alguns pacotes.
O próprio Conda é um gerenciador de pacotes que facilita configurar e alternar entre diferentes [**ambientes virtuais**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) do Python e pacotes. Também é útil para instalar pacotes que não estão disponíveis pelo `pip`.

### Etapa 0: instale o Miniconda

Siga o [guia de instalação do Miniconda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) para configurá-lo.

```bash
conda --version
```

### Etapa 1: crie um ambiente virtual

Use o arquivo `.devcontainer/environment.yml` fornecido no diretório raiz do repositório.

### Etapa 2: preencha seu arquivo de ambiente

O arquivo seleciona a versão de patch mais recente do Python 3.14 disponível no canal `defaults`
. Os pacotes do Conda podem ser disponibilizados depois de uma versão do Python.org; use a Opção A
se precisar imediatamente do interpretador Python 3.14.11 exato.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Etapa 3: crie seu ambiente Conda

Execute os comandos abaixo na linha de comando/do terminal

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Consulte o [guia de ambientes Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) se tiver algum problema.

## 2. Opção D – Jupyter clássico / Jupyter Lab (no navegador)

> **Para quem é esta opção??**  
> Para quem gosta da interface clássica do Jupyter ou quer executar notebooks sem o VS Code.  

### Etapa 1: verifique se o Jupyter está instalado

Para iniciar o Jupyter localmente, abra o terminal/na linha de comando, navegue até o diretório do curso e execute:

```bash
jupyter notebook
```

ou

```bash
jupyterhub
```

Isso iniciará uma instância do Jupyter, e a URL para acessá-la será exibida na janela da linha de comando.

Depois de acessar a URL, você verá o índice do curso e poderá navegar até qualquer `*.ipynb` arquivo. Por exemplo, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Adicione suas chaves de API

É importante manter suas chaves de API seguras ao criar qualquer tipo de aplicativo. Recomendamos não armazenar chaves de API diretamente no código. Cometer esses dados em um repositório público pode causar problemas de segurança e até custos indesejados se forem usados por alguém mal-intencionado.
Veja um guia passo a passo para criar um arquivo `.env` para Python e adicionar suas credenciais do Microsoft Foundry Models:

> **Observação:** Este guia usa o [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [A Lição 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) usa o mesmo requisito mínimo do Python e a autenticação do Microsoft Entra ID em vez de chaves de API do modelo; siga as instruções de configuração específicas da lição. Prefere trabalhar totalmente offline? Consulte o [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Navegue até o diretório do seu projeto**: Abra o terminal ou o prompt de comando e navegue até o diretório raiz do projeto onde você quer criar o arquivo `.env` .

   ```bash
   cd path/to/your/project
   ```

2. **Crie o arquivo `.env` Arquivo**: Use seu editor de texto preferido para criar um arquivo novo chamado `.env`. Se estiver usando a linha de comando, você pode usar `touch` (em sistemas baseados em Unix) ou `echo` (no Windows):

   Sistemas baseados em Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edite o arquivo `.env` Arquivo**: Abra o arquivo `.env` em um editor de texto (por exemplo, VS Code, Notepad++ ou qualquer outro editor). Adicione as linhas a seguir ao arquivo, substituindo os marcadores de posição pelo endpoint e pela chave de API reais do seu projeto do Microsoft Foundry:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Salve o arquivo**: Salve as alterações e feche o editor de texto.

5. **Instale `python-dotenv`**: Se ainda não tiver feito isso, você precisará instalar o pacote `python-dotenv` para carregar variáveis de ambiente do arquivo `.env` no seu aplicativo Python. Você pode instalá-lo usando `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Carregue as variáveis de ambiente no seu script Python**: No seu script Python, use o pacote `python-dotenv` para carregar as variáveis de ambiente do arquivo `.env` :

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

Pronto!! Você criou com sucesso um arquivo `.env` , adicionou suas credenciais do Microsoft Foundry Models e as carregou no seu aplicativo Python.

🔐 Nunca faça commit do .env — ele já está no .gitignore.
As instruções completas dos provedores estão em [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. E agora?

| Quero…          | Acessar…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Começar a Lição 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Configurar um provedor de LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Conhecer outros alunos | [Participar do nosso Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Solução de problemas

| Sintoma                                   | Solução                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Adicione o Python ao PATH ou reabra o terminal após a instalação            |
| `pip` não é possível compilar wheels (Windows)       | `pip install --upgrade pip setuptools wheel` e tente novamente.        |
| `ModuleNotFoundError: dotenv`             | Execute `pip install -r requirements.txt` (o ambiente não foi instalado).   |
| Falha na compilação do Docker *Sem espaço disponível*        | Docker Desktop ▸ *Configurações* ▸ *Recursos* → aumente o tamanho do disco. |
| O VS Code continua solicitando que você reabra         | Talvez as duas opções estejam ativas; escolha uma (ambiente virtual **ou** contêiner)|
| Erro 401 da OpenAI / Erros 429                   | Verifique o `OPENAI_API_KEY` valor / e os limites de taxa das solicitações.             |
| O Conda não encontra a versão do Python solicitada    | Verifique as versões disponíveis no canal selecionado ou use a Opção A para a versão do Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->