# Introdução a este curso

Estamos muito entusiasmados por começar este curso e ver o que se sente inspirado a criar com IA generativa!

Para garantir o seu sucesso, esta página descreve os passos de configuração, os requisitos técnicos e onde obter ajuda, se necessário.

## Passos de configuração

Para começar este curso, terá de concluir os seguintes passos.

Primeiro, escolha onde o seu **modelo** será executado. Executar Python no seu portátil não
significa automaticamente que uma lição funciona offline: os exemplos na nuvem continuam a enviar pedidos para
o fornecedor configurado. Consulte o [guia do fornecedor e do ciclo de vida](./03-providers.md?WT.mc_id=academic-105485-koreyst)
antes de escolher um modelo ou pagar por uma implementação.

| O seu objetivo | Ponto de partida |
| --- | --- |
| Usar modelos na nuvem do Microsoft Foundry | Siga a [configuração do fornecedor na nuvem](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Cada modelo precisa de uma implementação, de um método de autenticação permitido e de uma verificação do ciclo de vida. |
| Usar um recurso do Foundry com chaves de API desativadas | Use o [exemplo Python sem chave da Lição 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) ou a configuração própria da Lição 17. Os outros exemplos que usam chaves precisam de ser adaptados; iniciar sessão apenas na CLI não altera a respetiva autenticação. |
| Inspecionar um modelo transferido no seu próprio dispositivo | Siga o [diagnóstico de texto do Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). É uma verificação de pré-visualização opcional, não uma alternativa aprovada por seis meses aos laboratórios na nuvem. Execute-a nativamente, fora do Codespaces. |

### 1. Crie uma bifurcação deste repositório

[Crie uma bifurcação de todo este repositório](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) para a sua conta do GitHub, de modo a poder alterar qualquer código e concluir os desafios. Também pode [marcar com uma estrela (🌟) este repositório](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) para o encontrar, bem como a repositórios relacionados, mais facilmente.

### 2. Crie um codespace

Para evitar problemas de dependências ao executar o código, recomendamos que faça este curso num [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Na sua bifurcação: **Código -> Codespaces -> Novo em main**

![Caixa de diálogo com botões para criar um codespace](../../../translated_images/pt-PT/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Adicione um segredo para os exemplos do OpenAI

1. ⚙️ Ícone de engrenagem -> Paleta de comandos -> Codespaces: Gerir segredo do utilizador -> Adicione um novo segredo.
2. Nome OPENAI_API_KEY, cole a sua chave e clique em Guardar.

Para a [Lição 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ignore este passo da chave de API. Os exemplos em Python e .NET usam o início de sessão do Microsoft Entra ID com um projeto do Foundry. Siga as instruções próprias da lição para as dependências e a configuração do ambiente, incluindo Python 3.12 ou posterior (recomenda-se a versão 3.14.11) ou o SDK do .NET 8 ou posterior.

### 3. E agora?

| Quero…          | Ir para…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Começar a Lição 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Trabalhar offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Configurar um fornecedor de LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Conhecer outros alunos | [Aderir ao nosso Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Resolução de problemas


| Sintoma                                   | Solução                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Compilação do contentor bloqueada > 10 min            | **Codespaces ➜ «Reconstruir contentor”**                            |
| `python: command not found`               | O terminal não se associou; clique em **+** ➜ *bash*                    |
| `401 Unauthorized` do OpenAI            | Errada / expirada `OPENAI_API_KEY`                                |
| O VS Code apresenta «A montar o contentor de desenvolvimento…»   | Atualize o separador do browser — por vezes, o Codespaces perde a ligação   |
| Kernel do bloco de notas em falta                   | Menu do bloco de notas ➜ **Kernel ▸ Selecionar kernel ▸ Python 3**           |

   Sistemas baseados em Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edite o `.env` ficheiro**: Abra o `.env` ficheiro num editor de texto (por exemplo, VS Code, Notepad++ ou qualquer outro editor). Adicione as linhas seguintes ao ficheiro, substituindo os marcadores de posição pelo endpoint e pela chave reais do Microsoft Foundry Models (consulte [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) para saber como os obter):

   > **Nota:** Utilize [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) para modelos alojados. [A Lição 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) usa o Microsoft Entra ID em vez de chaves de API de modelos; siga as instruções de configuração próprias da lição.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Guarde o ficheiro**: Guarde as alterações e feche o editor de texto.

5. **Instale `python-dotenv`**: Se ainda não o fez, terá de instalar o `python-dotenv` pacote para carregar variáveis de ambiente do `.env` ficheiro na sua aplicação Python. Pode instalá-lo com `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Carregue as variáveis de ambiente no seu script Python**: No seu script Python, utilize o `python-dotenv` pacote para carregar as variáveis de ambiente do `.env` ficheiro:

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

E já está! Criou com êxito um `.env` ficheiro, adicionou as suas credenciais do Microsoft Foundry Models e carregou-as na sua aplicação Python.

## Como executar localmente no seu computador

Para executar exemplos em Python localmente, [instale Python 3.14.11](https://www.python.org/downloads/release/python-31411/) e siga o [guia de configuração local](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 é a versão mínima exigida para o curso. A Lição 17 tem as suas próprias dependências; a alternativa em .NET requer o SDK do .NET 8 ou posterior.

Para utilizar o repositório, terá de o clonar:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Depois de ter tudo no seu computador, pode começar!

## Passos opcionais

### Instalar o Miniconda

[O Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) é um instalador leve para instalar o [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python e também alguns pacotes.
O próprio Conda é um gestor de pacotes que facilita a configuração e a alternância entre diferentes [**ambientes virtuais**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) de Python e pacotes. Também é útil para instalar pacotes que não estão disponíveis através do `pip`.

Pode seguir o [guia de instalação do Miniconda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) para o configurar.

Com o Miniconda instalado, terá de clonar o [repositório](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (se ainda não o tiver feito)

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

As versões do Conda podem ter um atraso em relação ao Python.org. Para utilizar exatamente a versão Python 3.14.11,
siga a opção de Python nativo no [guia de configuração local](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Para uma lição com o seu próprio ficheiro de requisitos, crie um ambiente separado e
instale esses requisitos, em vez de misturar conjuntos de SDK.

Feito isso, pode criar o seu ambiente Conda executando os comandos abaixo na linha de comandos do seu/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Consulte o [guia de ambientes Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) se tiver algum problema.

### Utilizar o Visual Studio Code com a extensão de suporte para Python

Recomendamos que utilize o [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) editor com a [extensão de suporte para Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) instalada para este curso. No entanto, trata-se apenas de uma recomendação, não de um requisito obrigatório

> **Nota**: Ao abrir o repositório do curso no VS Code, tem a opção de configurar o projeto dentro de um contentor. Isto é possível graças ao diretório [especial `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) presente no repositório do curso. Falaremos mais sobre isto adiante.

> **Nota**: Depois de clonar e abrir o diretório no VS Code, será sugerida automaticamente a instalação de uma extensão de suporte para Python.

> **Nota**: Se o VS Code sugerir que volte a abrir o repositório num contentor, recuse o pedido para utilizar a versão do Python instalada localmente.

### Utilizar o Jupyter no browser

Também pode trabalhar no projeto utilizando o [ambiente Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) diretamente no seu browser. Tanto o Jupyter clássico como o [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) proporcionam um ambiente de desenvolvimento bastante agradável, com funcionalidades como preenchimento automático, realce de código, etc.

Para iniciar o Jupyter localmente, abra o terminal/de linha de comandos, navegue até ao diretório do curso e execute:

```bash
jupyter notebook
```

ou

```bash
jupyterhub
```

Isto iniciará uma instância do Jupyter e o URL de acesso será apresentado na janela da linha de comandos.

Depois de aceder ao URL, deverá ver a estrutura do curso e poder navegar para qualquer `*.ipynb` ficheiro. Por exemplo, `08-building-search-applications/python/oai-solution.ipynb`.

### Executar num contentor

Uma alternativa a configurar tudo no seu computador ou no Codespace é utilizar um [contentor](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). A pasta `.devcontainer` especial no repositório do curso permite ao VS Code configurar o projeto num contentor. Fora do Codespaces, será necessário instalar o Docker e, para ser franco, dá algum trabalho, pelo que só recomendamos esta opção a quem tenha experiência com contentores.

Uma das melhores formas de manter as suas chaves de API seguras ao utilizar o GitHub Codespaces é recorrer aos segredos do Codespaces. Consulte o [guia de gestão de segredos do Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) para saber mais.


## Lições e requisitos técnicos

O curso inclui lições «Aprender», que explicam conceitos de IA generativa, e lições «Construir», com exemplos práticos de código em **Python** e **TypeScript** sempre que possível.

Muitas lições de programação utilizam o Azure OpenAI no Microsoft Foundry. É necessária uma
subscrição do Azure, uma implementação de modelo elegível e o método de autenticação suportado
por esse exemplo. O acesso a modelos, a região, a quota e o ciclo de vida variam. Siga a
[configuração do fornecedor](./03-providers.md?WT.mc_id=academic-105485-koreyst) em vez de
presumir que todos os recursos permitem chaves de API ou que todos os modelos do catálogo podem ser implementados.

Cada lição de programação inclui também um ficheiro `README.md` que lhe permite ver o código e os resultados sem executar nada.

## Utilizar o Azure OpenAI Service pela primeira vez

Se esta é a primeira vez que trabalha com o serviço Azure OpenAI, siga este guia para saber como [criar e implementar um recurso do Azure OpenAI Service.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Utilizar a API do OpenAI pela primeira vez

Se esta é a primeira vez que trabalha com a API do OpenAI, siga o guia para saber como [criar e utilizar a interface.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Conheça outros alunos

Criámos canais no nosso servidor oficial [AI Community Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) para conhecer outros alunos. Esta é uma excelente forma de estabelecer contactos com outros empreendedores, criadores, estudantes e todas as pessoas interessadas em aprofundar os seus conhecimentos de IA generativa.

[![Aderir ao canal do Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

A equipa do projeto também estará neste servidor do Discord para ajudar os alunos.

## Contribuir

Este curso é uma iniciativa de código aberto. Se detetar aspetos a melhorar ou problemas, crie um [pedido de pull](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ou registe um [problema no GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

A equipa do projeto acompanhará todas as contribuições. Contribuir para projetos de código aberto é uma excelente forma de construir a sua carreira em IA generativa.

A maioria das contribuições exige que aceite um Contrato de Licença de Contribuidor (CLA) que declara que tem o direito de nos conceder, e que efetivamente nos concede, os direitos de utilizar a sua contribuição. Para obter mais informações, visite [o site do CLA (Contrato de Licença de Contribuidor)](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Importante: ao traduzir texto neste repositório, não utilize tradução automática. As traduções serão verificadas pela comunidade, por isso, candidate-se apenas a traduções em idiomas que domine.

Quando submeter um pedido de pull, um bot do CLA determinará automaticamente se precisa de fornecer um CLA e identificará o PR de forma adequada (por exemplo, com uma etiqueta ou um comentário). Basta seguir as instruções do bot. Só terá de o fazer uma vez em todos os repositórios que utilizem o nosso CLA.

Este projeto adotou o [Código de Conduta de Código Aberto da Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Para obter mais informações, leia as perguntas frequentes sobre o Código de Conduta ou contacte [o endereço de e-mail opencode](mailto:opencode@microsoft.com) se tiver outras perguntas ou comentários.

## Vamos começar

Agora que concluiu os passos necessários para concluir este curso, vamos começar por obter uma [introdução à IA generativa e aos LLMs](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->