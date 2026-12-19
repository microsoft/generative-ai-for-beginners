# Configuração local 🖥️

**Utilize este guia se preferir executar tudo no seu próprio computador portátil.**   
Tem duas opções: **(A) Python nativo + ambiente virtual** ou **(B) Contentor de desenvolvimento do VS Code com Docker**.  
Escolha a opção que lhe parecer mais fácil — ambas conduzem às mesmas lições.

**O código local e a inferência local são diferentes.** As opções abaixo instalam as ferramentas do curso
no seu computador; os exemplos na nuvem continuam a exigir o respetivo fornecedor. Para a
inferência no dispositivo, utilize o ambiente nativo e o diagnóstico [Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
O Codespaces não consegue aceder ao endereço de loopback do seu computador portátil, e o
`localhost` refere-se a esse contentor, não à máquina anfitriã.

## 1. Pré-requisitos

| Ferramenta               | Versão / Notas                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) recomendado; mínimo de Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) para os exemplos de TypeScript nas lições 6–9 e 11 |
| **Git**            | Mais recente (incluído com o Xcode / Git para Windows / gestor de pacotes do Linux)                   |
| **VS Code**        | Opcional, mas recomendado <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Apenas* para a Opção B. Instalação gratuita: <https://docs.docker.com/desktop/>                |

> 💡 **Sugestão** – Verifique as ferramentas num terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Para os exemplos de TypeScript, verifique `node --version` antes de instalar as dependências. Em cada diretório de exemplo, execute `npm ci`, `npm run build`, e `npm start`. Mantenha o compilador TypeScript 5 incluído: os exemplos utilizam `ts-node`, que requer uma API de compilador que o TypeScript 7 não disponibiliza.

O Python 3.14 recebe correções de erros e de segurança do projeto Python. O Python
3.12 e 3.13 continuam a receber correções de segurança, mas não são a opção
recomendada para iniciar um novo ambiente. Consulte o [estado das versões do Python](https://devguide.python.org/versions/)
ao escolher um interpretador.

Comece pela versão recomendada, em vez de presumir que uma versão mais recente do Python
tem pacotes para todas as lições. Em particular, a biblioteca FAISS utilizada na Lição 20
necessita de uma compilação compatível com a sua versão do Python e o seu sistema operativo.

## 2. Opção A – Python nativo (mais rápida)

### Passo 1 Clonar este repositório

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Passo 2 Criar e ativar um ambiente virtual

Primeiro, execute `python --version` para verificar qual o interpretador utilizado pelo seu terminal.
Se estiver a atualizar um ambiente existente, crie um novo com a instalação mais recente do
Python, em vez de copiar o ambiente antigo. Um ambiente virtual
mantém os pacotes deste curso separados dos restantes projetos.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ A linha de comandos deverá agora começar por (.venv)— isso significa que está dentro do ambiente.

### Passo 3 Instalar as dependências

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Se uma lição tiver o seu próprio `requirements.txt`, crie um ambiente virtual separado
para essa lição e instale esse ficheiro. Assim, as versões do SDK ficam agrupadas;
por exemplo, a Lição 17 utiliza uma pilha do Agent Framework com versões fixadas em separado.

Avance para a Secção 3, sobre [chaves de API](#3-add-your-api-keys)

## 2. Opção B – Contentor de desenvolvimento do VS Code (Docker)

Configurámos este repositório e curso com um [contentor de desenvolvimento](https://containers.dev?WT.mc_id=academic-105485-koreyst) que mantém as ferramentas .NET, Node.js e Java da imagem Universal e seleciona o Python 3.14.11. A configuração encontra-se em `.devcontainer/devcontainer.json`. Ao abrir um bloco de notas, selecione o núcleo **Python (do curso GenAI)** .

>**Porquê escolher esta opção?**
>Ambiente idêntico ao do Codespaces; sem divergências nas dependências.

### Passo 0 Instalar os extras

Docker Desktop – confirme que ```docker --version``` funciona.
Extensão VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Passo 1 Abrir o repositório no VS Code

Ficheiro ▸ Abrir Pasta… → generative-ai-for-beginners

O VS Code deteta o .devcontainer/ e apresenta uma solicitação.

### Passo 2 Reabrir no contentor

Clique em «Reabrir no Contentor». A primeira compilação pode demorar vários minutos enquanto o Python e os pacotes do curso são instalados.
Quando aparecer a linha de comandos do terminal, estará dentro do contentor.

## 2. Opção C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) é um instalador leve para instalar [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python e também alguns pacotes.
O próprio Conda é um gestor de pacotes que facilita a configuração e a alternância entre diferentes ambientes virtuais de Python [**e pacotes**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) . Também é útil para instalar pacotes que não estão disponíveis através de `pip`.

### Passo 0 Instalar o Miniconda

Siga o [guia de instalação do MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) para o configurar.

```bash
conda --version
```

### Passo 1 Criar um ambiente virtual

Utilize o ficheiro `.devcontainer/environment.yml` fornecido na raiz do repositório.

### Passo 2 Preencher o ficheiro do ambiente

O ficheiro seleciona a versão de correção mais recente do Python 3.14 disponível no canal `defaults`
do Conda. Os pacotes do Conda podem ficar disponíveis mais tarde do que uma versão do Python.org; utilize a Opção A
se precisar imediatamente do interpretador Python 3.14.11 exato.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Passo 3 Criar o ambiente Conda

Execute os comandos abaixo no seu terminal de linha de comandos/de comandos

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Consulte o [guia de ambientes Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) se tiver algum problema.

## 2. Opção D – Jupyter clássico / Jupyter Lab (no seu browser)

> **A quem se destina esta opção?**  
> A quem gosta da interface clássica do Jupyter ou pretende executar blocos de notas sem o VS Code.  

### Passo 1 Certificar-se de que o Jupyter está instalado

Para iniciar o Jupyter localmente, abra o terminal/de linha de comandos, navegue até ao diretório do curso e execute:

```bash
jupyter notebook
```

ou

```bash
jupyterhub
```

Isto iniciará uma instância do Jupyter; o URL de acesso será apresentado na janela da linha de comandos.

Depois de aceder ao URL, deverá ver o índice do curso e poder navegar para qualquer `*.ipynb` ficheiro. Por exemplo, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Adicionar as suas chaves de API

É importante manter as suas chaves de API seguras ao criar qualquer tipo de aplicação. Recomendamos que não guarde chaves de API diretamente no código. A inclusão desses dados num repositório público pode causar problemas de segurança e até custos indesejados se forem utilizados por alguém mal-intencionado.
Segue-se um guia passo a passo sobre como criar um ficheiro `.env` para Python e adicionar as suas credenciais do Microsoft Foundry Models:

> **Nota:** Esta secção configura os exemplos do [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) que utilizam chaves. Se o seu recurso tiver as chaves de API desativadas, não as ative apenas para o curso: utilize a configuração da [Lição 06 sem chave](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) ou a [Lição 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). O Foundry Local não necessita de uma chave da nuvem, mas as transferências iniciais do/runtime do modelo requerem uma ligação à rede e o prazo de suporte da versão de pré-visualização ainda não foi confirmado.

1. **Navegar até ao diretório do projeto**: Abra o terminal ou a linha de comandos e navegue até ao diretório raiz do projeto onde pretende criar o ficheiro `.env` .

   ```bash
   cd path/to/your/project
   ```

2. **Criar o ficheiro `.env` Env**: Utilize o editor de texto da sua preferência para criar um ficheiro novo com o nome `.env`. Se estiver a utilizar a linha de comandos, pode utilizar `touch` (em sistemas baseados em Unix) ou `echo` (no Windows):

   Sistemas baseados em Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Editar o ficheiro `.env` Env**: Abra o ficheiro `.env` num editor de texto (por exemplo, VS Code, Notepad++ ou outro editor). Adicione as linhas seguintes ao ficheiro, substituindo os marcadores de posição pelo endpoint real do seu projeto Microsoft Foundry e pela chave de API:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Guardar o ficheiro**: Guarde as alterações e feche o editor de texto.

5. **Instalar `python-dotenv`**: Se ainda não o tiver feito, terá de instalar o pacote `python-dotenv` para carregar as variáveis de ambiente do ficheiro `.env` na sua aplicação Python. Pode instalá-lo utilizando `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Carregar variáveis de ambiente no seu script Python**: No seu script Python, utilize o pacote `python-dotenv` para carregar as variáveis de ambiente do ficheiro `.env` :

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

E pronto! Criou com êxito um ficheiro `.env` , adicionou as suas credenciais do Microsoft Foundry Models e carregou-as na sua aplicação Python.

🔐 Nunca submeta o .env para o repositório — já está incluído no .gitignore.
As instruções completas dos fornecedores encontram-se em [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. O que se segue?

| Quero…          | Ir para…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Começar a Lição 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Configurar um fornecedor de LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Conhecer outros formandos | [Junte-se ao nosso Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Resolução de problemas

| Sintoma                                   | Solução                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Adicione o Python ao PATH ou reabra o terminal após a instalação            |
| `pip` não consegue compilar wheels (Windows)       | `pip install --upgrade pip setuptools wheel` e tente novamente.        |
| `ModuleNotFoundError: dotenv`             | Execute `pip install -r requirements.txt` (o ambiente não foi instalado).   |
| Falha na compilação do Docker *Sem espaço em disco*        | Docker Desktop ▸ *Definições* ▸ *Recursos* → aumente o tamanho do disco. |
| O VS Code continua a pedir para reabrir         | Pode ter ambas as opções ativas; escolha uma (ambiente virtual **ou** contentor)|
| Erros 401 da OpenAI / erros 429                   | Verifique o valor de `OPENAI_API_KEY` a chave / os limites de taxa dos pedidos.             |
| O Conda não encontra a versão de Python solicitada    | Verifique as versões disponíveis no canal selecionado ou utilize a Opção A para a versão do Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->