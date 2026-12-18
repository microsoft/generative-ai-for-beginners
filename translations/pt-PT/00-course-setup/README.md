# Começar a utilizar este curso

Estamos muito entusiasmados por começar este curso e ver o que se sente inspirado a criar com IA generativa!

Para garantir o seu sucesso, esta página apresenta os passos de configuração, os requisitos técnicos e onde obter ajuda, se necessário.

## Passos de configuração

Para começar este curso, terá de concluir os seguintes passos.

### 1. Crie uma bifurcação deste repositório

[Crie uma bifurcação de todo este repositório](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) para a sua própria conta do GitHub, de modo a poder alterar qualquer código e concluir os desafios. Também pode [marcar com uma estrela (🌟) este repositório](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) para encontrar mais facilmente este e outros repositórios relacionados.

### 2. Crie um codespace

Para evitar problemas com dependências ao executar o código, recomendamos que faça este curso num [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Na sua bifurcação: **Code -> Codespaces -> New on main**

![Caixa de diálogo com botões para criar um codespace](../../../translated_images/pt-PT/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Adicione um segredo para os exemplos do OpenAI

1. ⚙️ Ícone de engrenagem -> Command Pallete-> Codespaces : Manage user secret -> Adicione um novo segredo.
2. Nome OPENAI_API_KEY, cole a sua chave e clique em Save.

Para a [Lição 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ignore este passo da chave API. Os exemplos em Python e .NET utilizam o início de sessão com o Microsoft Entra ID e um projeto Foundry. Siga as instruções próprias da lição para configurar as dependências e o ambiente, incluindo Python 3.12+ (3.14.11 recomendado) ou o SDK do .NET 8 ou posterior.

### 3. O que se segue?

| Quero…          | Ir para…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Começar a Lição 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Trabalhar offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Configurar um fornecedor de LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Conhecer outros alunos | [Juntar-me ao nosso Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Resolução de problemas


| Sintoma                                   | Solução                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| A compilação do contentor está bloqueada > 10 min            | **Codespaces ➜ “Recompilar contentor””**                            |
| `python: command not found`               | O terminal não foi ligado; clique em **+** ➜ *bash*                    |
| `401 Unauthorized` do OpenAI            | Errada / expirada `OPENAI_API_KEY`                                |
| O VS Code mostra «A montar o contentor de desenvolvimento…»   | Atualize o separador do browser — por vezes, o Codespaces perde a ligação   |
| O kernel do notebook está em falta                   | Menu do notebook ➜ **Kernel ▸ Selecionar kernel ▸ Python 3**           |

   Sistemas baseados em Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edite o `.env` ficheiro**: Abra o `.env` ficheiro num editor de texto (por exemplo, VS Code, Notepad++ ou qualquer outro editor). Adicione as seguintes linhas ao ficheiro, substituindo os marcadores de posição pelo endpoint e pela chave reais do Microsoft Foundry Models (consulte [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) para saber como os obter):

   > **Nota:** Utilize [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) para modelos alojados. [A Lição 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) utiliza o Microsoft Entra ID em vez de chaves API de modelos; siga as instruções de configuração específicas da lição.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Guarde o ficheiro**: Guarde as alterações e feche o editor de texto.

5. **Instalar `python-dotenv`**: Se ainda não o tiver feito, terá de instalar o `python-dotenv` pacote para carregar variáveis de ambiente do `.env` ficheiro para a sua aplicação Python. Pode instalá-lo utilizando `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Carregar variáveis de ambiente no seu script Python**: No seu script Python, utilize o `python-dotenv` pacote para carregar as variáveis de ambiente do `.env` ficheiro:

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

É tudo! Criou com êxito um `.env` ficheiro, adicionou as suas credenciais do Microsoft Foundry Models e carregou-as para a sua aplicação Python.

## Como executar localmente no seu computador

Para executar exemplos de Python localmente, [instale Python 3.14.11](https://www.python.org/downloads/release/python-31411/) e siga o [guia de configuração local](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 é a versão mínima exigida pelo curso. A Lição 17 tem as suas próprias dependências; a alternativa em .NET requer o SDK do .NET 8 ou posterior.

Depois, para utilizar o repositório, tem de o clonar:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Depois de ter tudo transferido, pode começar!

## Passos opcionais

### Instalar o Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) é um instalador leve para instalar [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python e alguns pacotes.
O Conda é, por si só, um gestor de pacotes que facilita a configuração e a alternância entre diferentes [**ambientes virtuais**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) e pacotes Python. Também é útil para instalar pacotes que não estão disponíveis através de `pip`.

Pode seguir o [guia de instalação do Miniconda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) para o configurar.

Depois de instalar o Miniconda, tem de clonar o [repositório](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (se ainda não o tiver feito)

Utilize o ficheiro `.devcontainer/environment.yml` fornecido. Este seleciona a versão mais recente do Python
3.14 disponível no canal `defaults` do Conda:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

As versões do Conda podem ficar desatualizadas em relação às do Python.org. Para utilizar exatamente a versão Python 3.14.11,
siga a opção de Python nativo no [guia de configuração local](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Para uma lição com o seu próprio ficheiro de requisitos, crie um ambiente separado e
instale esses requisitos em vez de misturar conjuntos de SDK.

Feito isso, pode criar o seu ambiente Conda executando os comandos abaixo na linha de comandos do/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Consulte o [guia de ambientes Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) se tiver algum problema.

### Utilizar o Visual Studio Code com a extensão de suporte para Python

Recomendamos que utilize o [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) editor com a [extensão de suporte para Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) instalada para este curso. No entanto, trata-se apenas de uma recomendação, não de um requisito obrigatório

> **Nota**: Ao abrir o repositório do curso no VS Code, tem a opção de configurar o projeto num contentor. Isto deve-se ao [diretório especial `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) existente no repositório do curso. Falaremos mais sobre isto adiante.

> **Nota**: Depois de clonar e abrir o diretório no VS Code, ser-lhe-á automaticamente sugerido que instale uma extensão de suporte para Python.

> **Nota**: Se o VS Code sugerir que volte a abrir o repositório num contentor, recuse o pedido para utilizar a versão do Python instalada localmente.

### Utilizar o Jupyter no browser

Também pode trabalhar no projeto utilizando o [ambiente Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) diretamente no browser. Tanto o Jupyter clássico como o [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) proporcionam um ambiente de desenvolvimento bastante agradável, com funcionalidades como preenchimento automático, realce de código, etc.

Para iniciar o Jupyter localmente, abra o terminal/linha de comandos, navegue até ao diretório do curso e execute:

```bash
jupyter notebook
```

ou

```bash
jupyterhub
```

Isto iniciará uma instância do Jupyter e o URL para aceder à mesma será apresentado na janela da linha de comandos.

Depois de aceder ao URL, deverá ver o esquema do curso e poder navegar para qualquer `*.ipynb` ficheiro. Por exemplo, `08-building-search-applications/python/oai-solution.ipynb`.

### Executar num contentor

Uma alternativa a configurar tudo no seu computador ou no Codespace é utilizar um [contentor](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). A pasta especial `.devcontainer` no repositório do curso permite ao VS Code configurar o projeto num contentor. Fora do Codespaces, será necessário instalar o Docker e, francamente, dá algum trabalho, pelo que recomendamos esta opção apenas a quem tenha experiência com contentores.

Uma das melhores formas de manter as suas chaves API seguras ao utilizar o GitHub Codespaces é recorrer aos segredos do Codespace. Consulte o [guia de gestão de segredos do Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) para saber mais.


## Lições e requisitos técnicos

O curso inclui lições «Aprender», que explicam conceitos de IA generativa, e lições «Criar», com exemplos práticos de código em **Python** e **TypeScript** sempre que possível.

Nas lições de programação, utilizamos o Azure OpenAI no Microsoft Foundry. Necessitará de uma subscrição do Azure e de uma chave API. O acesso é aberto — não é necessário candidatar-se —, pelo que pode [criar um recurso do Microsoft Foundry e implementar um modelo](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) para obter o seu endpoint e a sua chave.

Cada lição de programação também inclui um `README.md` ficheiro onde pode ver o código e os resultados sem executar nada.

## Utilizar o Azure OpenAI Service pela primeira vez

Se esta for a primeira vez que utiliza o Azure OpenAI Service, siga este guia para saber como [criar e implementar um recurso do Azure OpenAI Service.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Utilizar a API do OpenAI pela primeira vez

Se esta for a primeira vez que utiliza a API do OpenAI, siga o guia para saber como [criar e utilizar a Interface.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Conhecer outros alunos

Criámos canais no nosso servidor oficial [AI Community Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) para conhecer outros alunos. É uma ótima forma de estabelecer contactos com outros empreendedores, criadores, estudantes e qualquer pessoa que queira aprofundar os seus conhecimentos em IA generativa.

[![Juntar-se ao canal do Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

A equipa do projeto também estará neste servidor do Discord para ajudar os alunos.

## Contribuir

Este curso é uma iniciativa de código aberto. Se encontrar aspetos a melhorar ou problemas, crie um [pedido de alteração](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ou registe um [problema no GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

A equipa do projeto acompanhará todas as contribuições. Contribuir para projetos de código aberto é uma excelente forma de desenvolver a sua carreira em IA generativa.

A maioria das contribuições exige que aceite um Contrato de Licença de Contribuidor (CLA) que declara que tem o direito de nos conceder — e que efetivamente nos concede — os direitos de utilização da sua contribuição. Para obter mais informações, visite [o site do CLA, Contrato de Licença de Contribuidor](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Importante: ao traduzir texto neste repositório, certifique-se de que não utiliza tradução automática. As traduções serão verificadas pela comunidade, por isso candidate-se apenas a traduções para idiomas em que seja proficiente.

Quando submeter um pedido de alteração, um bot do CLA determinará automaticamente se precisa de fornecer um CLA e identificará o pedido de alteração em conformidade (por exemplo, etiqueta, comentário). Basta seguir as instruções fornecidas pelo bot. Só terá de o fazer uma vez para todos os repositórios que utilizem o nosso CLA.

Este projeto adotou o [Código de Conduta de Código Aberto da Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Para obter mais informações, leia as perguntas frequentes sobre o Código de Conduta ou contacte [o endereço de e-mail opencode](mailto:opencode@microsoft.com) se tiver outras perguntas ou comentários.

## Vamos começar

Agora que concluiu os passos necessários para concluir este curso, vamos começar com uma [introdução à IA generativa e aos LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->