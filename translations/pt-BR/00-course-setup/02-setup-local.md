# Configuração local 🖥️

**Use este guia se preferir executar tudo no seu próprio laptop.**   
Há dois caminhos&#58; **(A) Python nativo &#43; ambiente virtual** ou **(B) Contêiner de desenvolvimento do VS Code com Docker**.  
Escolha o que parecer mais fácil — ambos levam às mesmas lições&#46;

**Código local e inferência local são coisas diferentes.** As opções abaixo instalam as ferramentas do curso
na sua máquina; os exemplos na nuvem ainda exigem o provedor correspondente&#46; Para inferência no dispositivo,
use o ambiente nativo e o diagnóstico do [Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
O Codespaces não consegue acessar o endereço de loopback do seu laptop, e
`localhost` refere&#45;se ao contêiner, não à máquina host&#46;

## 1&#46; Pré&#45;requisitos

| Ferramenta               | Versão / Observações                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) recomendado; mínimo Python 3&#46;12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) para os exemplos de TypeScript nas lições 6 a 9 e 11 |
| **Git**            | Mais recente (vem com o Xcode / Git para Windows / gerenciador de pacotes do Linux)                   |
| **VS Code**        | Opcional, mas recomendado <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Somente* para a Opção B&#46; Instalação gratuita&#58; <https://docs.docker.com/desktop/>                |

> 💡 **Dica** – Verifique as ferramentas em um terminal&#58;  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Para os exemplos de TypeScript, verifique `node --version` antes de instalar as dependências&#46; Em cada diretório de exemplo, execute `npm ci`, `npm run build`, e `npm start`&#46; Mantenha o compilador TypeScript 5 incluído&#58; os exemplos usam `ts-node`, que precisa de uma API de compilador que o TypeScript 7 não oferece&#46;

O Python 3&#46;14 recebe correções de bugs e de segurança do projeto Python&#46; O Python
3&#46;12 e 3&#46;13 continuam recebendo correções de segurança, mas não são a opção recomendada
para começar um novo ambiente&#46; Consulte o [status das versões do Python](https://devguide.python.org/versions/)
ao escolher um interpretador&#46;

Comece pela versão recomendada, em vez de presumir que uma versão mais recente do Python
tenha pacotes para todas as lições&#46; Em particular, a biblioteca FAISS usada na Lição 20
precisa de uma compilação para a sua versão do Python e sistema operacional&#46;

## 2&#46; Opção A – Python nativo (mais rápida)

### Etapa 1&#58; clone este repositório

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Etapa 2&#58; crie e ative um ambiente virtual

Primeiro, execute `python --version` para verificar qual interpretador seu terminal está usando&#46;
Se estiver atualizando um ambiente existente, crie um novo com a instalação mais recente do
Python, em vez de copiar o ambiente antigo&#46; Um ambiente virtual
mantém os pacotes deste curso separados dos outros projetos&#46;

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ O prompt agora deve começar com (.venv)— isso significa que você está dentro do ambiente&#46;

### Etapa 3&#58; instale as dependências

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Se uma lição tiver seu próprio `requirements.txt`, crie um ambiente virtual separado
para essa lição e instale esse arquivo no lugar&#46; Isso mantém juntas as versões do SDK;
por exemplo, a Lição 17 usa uma pilha do Agent Framework com versões fixadas separadamente&#46;

Pule para a Seção 3 sobre [chaves de API](#3-add-your-api-keys)

## 2&#46; Opção B – Contêiner de desenvolvimento do VS Code (Docker)

Configuramos este repositório e curso com um [contêiner de desenvolvimento](https://containers.dev?WT.mc_id=academic-105485-koreyst) que mantém as ferramentas &#46;NET, Node&#46;js e Java da imagem Universal e seleciona o Python 3&#46;14&#46;11&#46; A configuração está em `.devcontainer/devcontainer.json`&#46; Ao abrir um notebook, selecione o kernel **Python (do curso GenAI)** &#46;

>**Por que escolher esta opção?**
>Ambiente idêntico ao do Codespaces; sem divergência de dependências&#46;

### Etapa 0&#58; instale os extras

Docker Desktop – confirme se ```docker --version``` funciona&#46;
Extensão Remote – Containers do VS Code (ID: ms-vscode-remote.remote-containers).

### Etapa 1&#58; abra o repositório no VS Code

Arquivo ▸ Abrir Pasta… → generative&#45;ai&#45;for&#45;beginners

O VS Code detecta &#46;devcontainer/ e exibe um aviso&#46;

### Etapa 2&#58; reabra no contêiner

Clique em “Reabrir no Contêiner”&#46; A primeira compilação pode levar vários minutos enquanto o Python e os pacotes do curso são instalados&#46;
Quando o prompt do terminal aparecer, você estará dentro do contêiner&#46;

## 2&#46; Opção C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) é um instalador leve para instalar o [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), o Python e alguns pacotes&#46;
O próprio Conda é um gerenciador de pacotes que facilita configurar e alternar entre diferentes ambientes virtuais do Python [**e pacotes&#46; Também é útil para instalar pacotes que não estão disponíveis por meio de**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) &#46; `pip`.

### Etapa 0&#58; instale o Miniconda

Siga o [guia de instalação do MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) para configurá&#45;lo&#46;

```bash
conda --version
```

### Etapa 1&#58; crie um ambiente virtual

Use o arquivo `.devcontainer/environment.yml` fornecido na raiz do repositório&#46;

### Etapa 2&#58; preencha o arquivo do ambiente

O arquivo seleciona a versão de correção mais recente do Python 3&#46;14 disponível no canal `defaults`
do Conda&#46; Os pacotes do Conda podem ser disponibilizados depois de uma versão do Python&#46;org; use a Opção A
se precisar imediatamente do interpretador exato Python 3&#46;14&#46;11&#46;

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Etapa 3&#58; crie seu ambiente Conda

Execute os comandos abaixo na linha de comando/do terminal

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Consulte o [guia de ambientes Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) se encontrar algum problema&#46;

## 2&#46; Opção D – Jupyter clássico / Jupyter Lab (no navegador)

> **Para quem é esta opção?**  
> Para quem gosta da interface clássica do Jupyter ou quer executar notebooks sem o VS Code&#46;  

### Etapa 1&#58; confirme se o Jupyter está instalado

Para iniciar o Jupyter localmente, abra o terminal/na linha de comando, navegue até o diretório do curso e execute&#58;

```bash
jupyter notebook
```

ou

```bash
jupyterhub
```

Isso iniciará uma instância do Jupyter, e a URL para acessá&#45;la será exibida na janela da linha de comando&#46;

Depois de acessar a URL, você deverá ver o índice do curso e poderá navegar até qualquer `*.ipynb` arquivo&#46; Por exemplo, `08-building-search-applications/python/oai-solution.ipynb`.

## 3&#46; Adicione suas chaves de API

Manter suas chaves de API protegidas é importante ao criar qualquer tipo de aplicativo&#46; Recomendamos não armazenar chaves de API diretamente no código&#46; Enviar esses dados para um repositório público pode causar problemas de segurança e até custos indesejados se forem usados por alguém mal&#45;intencionado&#46;
Veja um guia passo a passo sobre como criar um arquivo `.env` para Python e adicionar suas credenciais do Microsoft Foundry Models&#58;

> **Observação:** Esta seção configura exemplos do Microsoft Foundry Models [com autenticação por chave](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) &#46; Se o seu recurso desabilitar chaves de API, não as habilite apenas para o curso&#58; use a configuração sem chave da Lição 06 [ou](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) a Lição 17 [&#46; O Foundry Local não precisa de uma chave de nuvem, mas os downloads iniciais do modelo](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)exigem uma conexão de rede, e o período de suporte da versão prévia ainda não foi confirmado&#46;/Navegue até o diretório do seu projeto

1. **Abra o terminal ou o prompt de comando e navegue até o diretório raiz do projeto onde deseja criar o arquivo**: &#46; `.env` Crie o arquivo

   ```bash
   cd path/to/your/project
   ```

2. **Use seu editor de texto preferido para criar um novo arquivo chamado `.env` &#46; Se estiver usando a linha de comando, você pode usar**: em sistemas baseados em Unix `.env`ou `touch` (no Windows) Sistemas baseados em Unix&#58; `echo` (Windows&#58;):

   Edite o arquivo

   ```bash
   touch .env
   ```

   Abra o arquivo

   ```cmd
   echo . > .env
   ```

3. **em um editor de texto `.env` por exemplo, VS Code, Notepad&#43;&#43; ou qualquer outro editor**: &#46; Adicione as linhas a seguir ao arquivo, substituindo os marcadores pelos dados reais do endpoint do seu projeto Microsoft Foundry e da chave de API&#58; `.env` Salve o arquivo (Salve as alterações e feche o editor de texto&#46;)Instale

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Se ainda não tiver feito isso, você precisará instalar o pacote**: para carregar variáveis de ambiente do arquivo

5. **no seu aplicativo Python&#46; Você pode instalá&#45;lo usando `python-dotenv`**: Carregue as variáveis de ambiente no seu script Python `python-dotenv` No seu script Python, use o pacote `.env` para carregar as variáveis de ambiente do arquivo `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **&#58;**: Pronto `python-dotenv` Você criou um arquivo `.env` , adicionou suas credenciais do Microsoft Foundry Models e as carregou no aplicativo Python&#46;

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

🔐 Nunca envie o &#46;env para o repositório — ele já está no &#46;gitignore&#46;! As instruções completas dos provedores estão em `.env` &#46;

4&#46; E agora?
Quero… [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## Acessar…

| Começar a Lição 1          | Configurar um provedor de LLM                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Conhecer outros participantes      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Entrar no nosso Discord | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| 5&#46; Solução de problemas | [Sintoma](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Correção

| Adicione o Python ao PATH ou reabra o terminal após a instalação                                   | não consegue compilar wheels                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Windows            |
| `pip` e tente novamente&#46; (Execute)       | `pip install --upgrade pip setuptools wheel` o ambiente não foi instalado        |
| `ModuleNotFoundError: dotenv`             | Falha na compilação do Docker `pip install -r requirements.txt` (Sem espaço em disco).   |
| Docker Desktop ▸ *Configurações*        | Recursos *→ aumente o tamanho do disco&#46;* ▸ *O VS Code continua solicitando a reabertura* Talvez você tenha as duas opções ativas; escolha uma&#58; |
| ambiente virtual         | ou (contêiner **Erros 401 da OpenAI** e 429)|
| Verifique o valor de / e os limites de taxa das solicitações&#46;                   | O Conda não encontra a versão solicitada do Python `OPENAI_API_KEY` Confira as versões disponíveis no canal selecionado ou use a Opção A para instalar a versão do Python&#46;org&#46; / Confira as versões disponíveis no canal selecionado ou use a Opção A para instalar a versão do Python&#46;org&#46;             |
| O Conda não encontra a versão solicitada do Python    | Confira as versões disponíveis no canal selecionado ou use a Opção A para instalar a versão do Python&#46;org&#46; |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->