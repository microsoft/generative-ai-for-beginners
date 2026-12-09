# How to Strat Dis Course

We dey very happy make you start dis course and see wetin go fit inspire you to build wit Generative AI!

To make sure you successful, dis page go explain how to set up, technical needs, and where to find help if you need am.

## Setup Steps

To start to do dis course, you go need complete dis steps dem.

### 1. Fork dis Repo

[Fork dis whole repo](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) go your own GitHub account so you fit change code and finish the challenges. You fit also [star (🌟) dis repo](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) make e easy to find am and related repo dem.

### 2. Create codespace

To avoid wahala with dependencies when you dey run code, we recommend sey you run dis course for [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

For your fork: **Code -> Codespaces -> New on main**

![Dialog showing buttons to create a codespace](../../../translated_images/pcm/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Add secret for OpenAI examples

1. ⚙️ Gear icon -> Command Pallete-> Codespaces : Manage user secret -> Add new secret.
2. Call am OPENAI_API_KEY, paste your key, Save.

For [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), no need dis API-key step. E be Python and .NET samples wey use Microsoft Entra ID sign-in with Foundry project. Follow lesson own dependency and environment setup, like Python 3.11+ or the .NET 8 SDK or later.

### 3. Wetin next?

| I want to…          | Go to…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Start Lesson 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Work offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Setup LLM Provider  | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Meet other learners | [Join our Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Troubleshooting


| Symptom                                   | Fix                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Container build stuck > 10 min            | **Codespaces ➜ “Rebuild Container”**                            |
| `python: command not found`               | Terminal no attach; click **+** ➜ *bash*                        |
| `401 Unauthorized` from OpenAI            | Wrong / expired `OPENAI_API_KEY`                                |
| VS Code show “Dev container mounting…”   | Refresh browser tab—Codespaces fit lose connection              |
| Notebook kernel missing                   | Notebook menu ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-based systems:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edit the `.env` File**: Open `.env` file for text editor (like VS Code, Notepad++, or any other editor). Add these lines to the file, replace the placeholders with your real Microsoft Foundry Models endpoint and key (check [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) to see how to get dem):

   > **Note:** Use [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) for hosted models. [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) use Microsoft Entra ID no be model API keys; follow the lesson own setup.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Save the File**: Save the changes and close the text editor.

5. **Install `python-dotenv`**: If you never install am, you need install `python-dotenv` package so that you fit load environment variables from `.env` file into your Python app. You fit install am using `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Load Environment Variables inside Your Python Script**: For your Python script, use `python-dotenv` package to load environment variables from `.env` file:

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

Na so e be! You don create `.env` file, add your Microsoft Foundry Models credentials, and don load dem inside your Python app.

## How to Run for your own computer

To run Python examples locally, [install Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) and check wetin your lesson need. Lesson 17 need Python 3.11+ and its own dependencies; e .NET version need .NET 8 SDK or later.

To use the repo, you go need clone am:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

After you don check everything, you fit start!

## Optional Steps

### Installing Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) na small installer wey you fit use install [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, plus some packages.
Conda na package manager wey e dey easy to setup and switch between different Python [**virtual environments**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) and packages. E still dey useful to install packages wey no dey available through `pip`.

You fit follow [MiniConda installation guide](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) to set am up.

After Miniconda install, you need clone this [repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (if you never do am)

Next, you need create virtual environment. To do dis with Conda, create new environment file (_environment.yml_). If you dey follow along with Codespaces, create dis inside `.devcontainer` directory, dat be `.devcontainer/environment.yml`.

Go and put dis snippet inside your environment file:

```yml
name: <environment-name>
channels:
  - defaults
  - microsoft
dependencies:
  - python=<python-version>
  - openai
  - python-dotenv
  - pip
  - pip:
      - azure-ai-ml
```

If you dey get errors with conda, you fit manually install Microsoft AI Libraries with this command for terminal.

```
conda install -c microsoft azure-ai-ml
```

The environment file show dependencies we need. `<environment-name>` na the name you want for your Conda environment, and `<python-version>` na the version of Python wey you want use. For Lesson 17, choose `3.11` or later and install the lesson local requirements instead of only using this general environment.

Wit dat done, you fit go ahead run create your Conda environment by running di commands wey dey below for your command line/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Refer to di [Conda environments guide](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) if you jam any wahala.

### Using Visual Studio Code wit di Python support extension

We dey recommend sey you use di [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) editor wit di [Python support extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) wey don install for dis course. Dis one na recommendation but no be strict requirement.

> **Note**: If you open di course repository for VS Code, you get option to set di project for inside container. Na because of di [special `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) directory wey dey inside di course repository. More talk go come later.

> **Note**: As soon as you clone and open di directory for VS Code, e go automatically suggest make you install Python support extension.

> **Note**: If VS Code suggest make you open di repository again for inside container, no approve am if you wan use di Python wey dey for your machine.

### Using Jupyter for di Browser

You fit still work for di project using di [Jupyter environment](https://jupyter.org?WT.mc_id=academic-105485-koreyst) kjai for your browser. Both classic Jupyter and [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) dey provide better development environment wit features like auto-completion, code highlighting, and so on.

To start Jupyter local, waka go terminal/command line, enter di course directory, then run:

```bash
jupyter notebook
```

or

```bash
jupyterhub
```

Dis one go start Jupyter instance and di URL wey you go take access am go show for inside command line window.

As soon as you access di URL, you go fit see di course outline and fit waka go any `*.ipynb` file. Like example, `08-building-search-applications/python/oai-solution.ipynb`.

### Running for inside container

Another way to set everything for your computer or Codespace na to use [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Di special `.devcontainer` folder inside di course repository dey make am possible for VS Code to set up di project inside container. Outside Codespaces, you go need install Docker, and honestly, e need small work, so we recommend am only for people wey don sabi use containers before.

One of di best way to secure your API keys if you dey use GitHub Codespaces na to use Codespace Secrets. Abeg follow di [Codespaces secrets management](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) guide make you learn more about am.


## Lessons and Technical Requirements

Di course get "Learn" lessons wey dey explain Generative AI concepts and "Build" lessons wey get hands-on code examples for both **Python** and **TypeScript** wherever e possible.

For di coding lessons, we dey use Azure OpenAI for Microsoft Foundry. You go need Azure subscription and API key. Di access open - no application needed - so you fit [create Microsoft Foundry resource and deploy model](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) for get your endpoint and key.

Each coding lesson get `README.md` file wey you fit check di code and output without running anything.

## Using Azure OpenAI Service for di first time

If na your first time to work wit Azure OpenAI service, abeg follow dis guide on how to [create and deploy Azure OpenAI Service resource.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Using OpenAI API for di first time

If na your first time to work wit OpenAI API, abeg follow di guide on how to [create and use di Interface.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Meet Other Learners

We don create channels for our official [AI Community Discord server](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) to meet other learners. Na beta way to network wit other people wey get di same mind - entrepreneurs, builders, students, and anybody wey wan improve for Generative AI.

[![Join discord channel](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Di project team go still dey for dis Discord server to help any learners.

## Contribute

Dis course na open-source project. If you see where dem fit improve or find any problem, abeg create [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) or open [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Di project team go dey watch all contributions. To contribute to open source na beta way to build your career for Generative AI.

Most contributions need say you agree to Contributor License Agreement (CLA) wey talk sey you get di right, and you really dey give us di rights to use your contribution. For more details, check [CLA, Contributor License Agreement website](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Important: when you dey translate text for dis repo, abeg make sure say you no use machine translation. We go check translations with help from di community, so abeg only volunteer for translation for languages wey you sabi well.

When you submit pull request, CLA-bot go automatically check whether you need to provide CLA and go mark di PR well (like label, comment). Just follow di instructions wey di bot go give. You go only need do am once for all repositories wey dey use our CLA.

Dis project don adopt [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). For more info, read Code of Conduct FAQ or contact [Email opencode](mailto:opencode@microsoft.com) if you get any questions or comments.

## Make we Start

Now wey you don finish all di steps wey you need to complete dis course, make we start by getting [introduction to Generative AI and LLMs](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->