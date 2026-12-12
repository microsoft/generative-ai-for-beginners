# Primeiros passos neste curso

Estamos muito animados para que você comece este curso e veja o que se sente inspirado a criar com IA generativa!

Para garantir seu sucesso, esta página apresenta as etapas de configuração, os requisitos técnicos e onde buscar ajuda, se necessário.

## Etapas de configuração

Para começar este curso, você precisará concluir as etapas a seguir.

### 1. Faça um fork deste repositório

[Faça um fork de todo este repositório](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) para sua própria conta do GitHub, para poder alterar qualquer código e concluir os desafios. Você também pode [marcar com estrela (🌟) este repositório](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) para encontrá-lo e localizar outros repositórios relacionados com mais facilidade.

### 2. Crie um codespace

Para evitar problemas com dependências ao executar o código, recomendamos fazer este curso em um [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

No seu fork: **Code -> Codespaces -> New on main**

![Caixa de diálogo mostrando os botões para criar um codespace](../../../translated_images/pt-BR/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Adicione um segredo para os exemplos da OpenAI

1. ⚙️ Ícone de engrenagem -> Command Palette -> Codespaces : Manage user secret -> Add a new secret.
2. Nome OPENAI_API_KEY, cole sua chave e clique em Save.

Para a [Lição 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ignore esta etapa da chave de API. Os exemplos em Python e .NET usam o login do Microsoft Entra ID com um projeto Foundry. Siga as instruções próprias da lição para configurar as dependências e o ambiente, incluindo Python 3.12 ou posterior (recomendamos a versão 3.14.11) ou o SDK do .NET 8 ou posterior.

### 3. O que vem a seguir?

| Quero…          | Ir para…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Começar a lição 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Trabalhar offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Configurar um provedor de LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Conhecer outros alunos | [Participe do nosso Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Solução de problemas


| Sintoma                                   | Solução                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Compilação do contêiner travada > 10 min            | **Codespaces ➜ “Rebuild Container””**                            |
| `python: command not found`               | O terminal não foi conectado; clique em **+** ➜ *bash*                    |
| `401 Unauthorized` da OpenAI            | Errada / expirada `OPENAI_API_KEY`                                |
| O VS Code mostra “Dev container mounting…”   | Atualize a guia do navegador — às vezes o Codespaces perde a conexão   |
| Kernel do notebook ausente                   | Menu Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Sistemas baseados em Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edite o `.env` arquivo**: Abra o `.env` arquivo em um editor de texto (por exemplo, VS Code, Notepad++ ou qualquer outro editor). Adicione as linhas a seguir ao arquivo, substituindo os espaços reservados pelo endpoint e pela chave reais do Microsoft Foundry Models (consulte [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) para saber como obtê-los):

   > **Observação:** Use [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) para modelos hospedados. [A Lição 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) usa o Microsoft Entra ID em vez de chaves de API de modelo; siga as instruções de configuração específicas da lição.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Salve o arquivo**: Salve as alterações e feche o editor de texto.

5. **Instale `python-dotenv`**: Se ainda não tiver feito isso, você precisará instalar o `python-dotenv` pacote para carregar variáveis de ambiente do `.env` arquivo no seu aplicativo Python. Você pode instalá-lo usando `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Carregue as variáveis de ambiente no seu script Python**: No seu script Python, use o `python-dotenv` pacote para carregar as variáveis de ambiente do `.env` arquivo:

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

Pronto! Você criou com sucesso um `.env` arquivo, adicionou suas credenciais do Microsoft Foundry Models e as carregou no seu aplicativo Python.

## Como executar localmente no seu computador

Para executar exemplos de Python localmente, [instale o Python 3.14.11](https://www.python.org/downloads/release/python-31411/) e siga o [guia de configuração local](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 é a versão mínima exigida pelo curso. A Lição 17 tem dependências próprias; a alternativa em .NET requer o SDK do .NET 8 ou posterior.

Em seguida, para usar o repositório, você precisa cloná-lo:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Depois de clonar tudo, você já pode começar!

## Etapas opcionais

### Instalando o Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) é um instalador leve para instalar o [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python e também alguns pacotes.
O próprio Conda é um gerenciador de pacotes que facilita configurar e alternar entre diferentes ambientes virtuais de Python [**ambientes virtuais**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) e pacotes. Ele também é útil para instalar pacotes que não estão disponíveis pelo `pip`.

Você pode seguir o [guia de instalação do Miniconda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) para configurá-lo.

Com o Miniconda instalado, você precisa clonar o [repositório](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (caso ainda não tenha feito isso)

Use o arquivo `.devcontainer/environment.yml` . Ele seleciona a versão mais recente do Python
3.14 disponível no canal do Conda: `defaults` canal:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

As versões do Conda podem ficar defasadas em relação às do Python.org. Para usar exatamente a versão Python 3.14.11,
siga a opção de instalação nativa do Python no [guia de configuração local](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Para uma lição que tenha seu próprio arquivo de requisitos, crie um ambiente separado e
instale esses requisitos em vez de misturar pilhas de SDKs.

Feito isso, você pode criar seu ambiente Conda executando os comandos abaixo na linha de comando do/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Consulte o [guia de ambientes Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) se tiver algum problema.

### Usando o Visual Studio Code com a extensão de suporte a Python

Recomendamos usar o editor [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) com a [extensão de suporte a Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) instalada para este curso. No entanto, isso é apenas uma recomendação, não um requisito obrigatório

> **Observação**: Ao abrir o repositório do curso no VS Code, você terá a opção de configurar o projeto em um contêiner. Isso é possível graças ao diretório [especial `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) presente no repositório do curso. Falaremos mais sobre isso adiante.

> **Observação**: Depois de clonar e abrir o diretório no VS Code, o programa sugerirá automaticamente a instalação de uma extensão de suporte a Python.

> **Observação**: Se o VS Code sugerir que você reabra o repositório em um contêiner, recuse para usar a versão do Python instalada localmente.

### Usando o Jupyter no navegador

Você também pode trabalhar no projeto usando o ambiente [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) diretamente no navegador. Tanto o Jupyter clássico quanto o [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) oferecem um ambiente de desenvolvimento bastante agradável, com recursos como preenchimento automático, realce de código etc.

Para iniciar o Jupyter localmente, abra o terminal/na linha de comando, navegue até o diretório do curso e execute:

```bash
jupyter notebook
```

ou

```bash
jupyterhub
```

Isso iniciará uma instância do Jupyter, e o URL para acessá-la será exibido na janela da linha de comando.

Ao acessar o URL, você verá o sumário do curso e poderá navegar até qualquer `*.ipynb` arquivo. Por exemplo, `08-building-search-applications/python/oai-solution.ipynb`.

### Executando em um contêiner

Uma alternativa a configurar tudo no seu computador ou no Codespace é usar um [contêiner](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). A pasta especial `.devcontainer` no repositório do curso permite que o VS Code configure o projeto em um contêiner. Fora do Codespaces, será necessário instalar o Docker e, para ser sincero, isso dá um pouco de trabalho; por isso, recomendamos essa opção apenas para quem tem experiência trabalhando com contêineres.

Uma das melhores maneiras de manter suas chaves de API seguras ao usar o GitHub Codespaces é utilizar os segredos do Codespace. Siga o [guia de gerenciamento de segredos do Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) para saber mais.


## Lições e requisitos técnicos

O curso tem lições “Aprender”, que explicam conceitos de IA generativa, e lições “Criar”, com exemplos práticos de código em **Python** e **TypeScript** quando possível.

Nas lições de programação, usamos o Azure OpenAI no Microsoft Foundry. Você precisará de uma assinatura do Azure e de uma chave de API. O acesso é aberto — não é necessário fazer uma solicitação —, então você pode [criar um recurso do Microsoft Foundry e implantar um modelo](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) para obter seu endpoint e sua chave.

Cada lição de programação também inclui um arquivo `README.md` que permite ver o código e os resultados sem executar nada.

## Usando o Azure OpenAI Service pela primeira vez

Se esta for a primeira vez que você trabalha com o Azure OpenAI Service, siga este guia para saber como [criar e implantar um recurso do Azure OpenAI Service.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Usando a API da OpenAI pela primeira vez

Se esta for a primeira vez que você trabalha com a API da OpenAI, siga o guia para saber como [criar e usar a interface.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Conheça outros alunos

Criamos canais no nosso servidor oficial do [Discord da Comunidade de IA](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) para que você conheça outros alunos. Essa é uma ótima maneira de fazer contatos com empreendedores, criadores, estudantes e qualquer pessoa com interesses semelhantes que queira avançar na área de IA generativa.

[![Entre no canal do Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

A equipe do projeto também estará nesse servidor do Discord para ajudar os alunos.

## Contribua

Este curso é uma iniciativa de código aberto. Se encontrar pontos a melhorar ou problemas, crie uma [solicitação de pull](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ou registre um [problema no GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

A equipe do projeto acompanhará todas as contribuições. Contribuir com projetos de código aberto é uma ótima maneira de desenvolver sua carreira em IA generativa.

A maioria das contribuições exige que você concorde com um Contrato de Licença de Colaborador (CLA) declarando que você tem o direito de conceder, e de fato concede, os direitos de uso da sua contribuição. Para obter detalhes, visite o site [do CLA, o Contrato de Licença de Colaborador](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Importante: ao traduzir textos neste repositório, não use tradução automática. As traduções serão verificadas pela comunidade; portanto, ofereça-se para traduzir apenas para idiomas nos quais você tenha proficiência.

Quando você enviar uma solicitação de pull, um bot de CLA determinará automaticamente se você precisa fornecer um CLA e sinalizará a solicitação adequadamente (por exemplo, com um rótulo ou comentário). Basta seguir as instruções fornecidas pelo bot. Você só precisará fazer isso uma vez em todos os repositórios que usam nosso CLA.

Este projeto adotou o [Código de Conduta de Código Aberto da Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Para obter mais informações, leia as perguntas frequentes sobre o Código de Conduta ou entre em contato por [e-mail com a equipe opencode](mailto:opencode@microsoft.com) se tiver outras dúvidas ou comentários.

## Vamos começar

Agora que você concluiu as etapas necessárias para fazer este curso, vamos começar com uma [introdução à IA generativa e aos LLMs](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->