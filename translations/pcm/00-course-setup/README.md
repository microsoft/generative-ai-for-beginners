# How to Start This Course

We dey very excited say you go start this course and see wetin go inspire you to build with Generative AI!

To make sure say you succeed, this page show the setup steps, technical requirements, and where to get help if you need am.

## Setup Steps

To start this course, you go need to complete these steps.

### 1. Fork This Repo

[Fork this whole repo](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) go put am for your own GitHub account so you fit change any code and complete the challenges. You fit also [star (🌟) this repo](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) so e go easier to find am and related repos.

### 2. Create a codespace

To avoid dependency wahala when you dey run the code, we recommend make you run this course inside [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

For your fork: **Code -> Codespaces -> New on main**

![Dialog wey show buttons to create a codespace](../../../translated_images/pcm/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Add a secret for OpenAI examples

1. ⚙️ Gear icon -> Command Pallete-> Codespaces : Manage user secret -> Add a new secret.
2. Name OPENAI_API_KEY, paste your key, then Save.

For [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), skip this API-key step. The Python and .NET samples dey use Microsoft Entra ID sign-in with a Foundry project. Follow the lesson own dependency and environment setup, including Python 3.12+ (3.14.11 na wetin we recommend) or .NET 8 SDK or newer.

### 3. Wetin go next?

| I wan…          | Go to…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Start Lesson 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Work offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Set up an LLM Provider | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Meet other learners | [Join our Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Troubleshooting


| Wetin you notice                                   | How to fix am                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Container build don stuck > 10 min            | **Codespaces ➜ “Rebuild Container””**                            |
| `python: command not found`               | Terminal no connect; click **+** ➜ *bash*                    |
| `401 Unauthorized` from OpenAI            | Wrong / expired `OPENAI_API_KEY`                                |
| VS Code dey show “Dev container mounting…”   | Refresh the browser tab—sometimes Codespaces dey lose connection   |
| Notebook kernel no dey                   | Notebook menu ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-based systems:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edit the `.env` File**: Open the `.env` file with text editor (for example, VS Code, Notepad++, or any other editor). Add these lines to the file, and replace the placeholders with your real Microsoft Foundry Models endpoint and key (see [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) how to get them):

   > **Note:** Use [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) for models wey dey hosted. [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) dey use Microsoft Entra ID instead of model API keys; follow the setup wey dey inside that lesson.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Save the File**: Save the changes and close the text editor.

5. **Install `python-dotenv`**: If you never install am before, you go need to install the `python-dotenv` package to load environment variables from the `.env` file into your Python application. You fit install am with `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Load Environment Variables in Your Python Script**: For your Python script, use the `python-dotenv` package to load environment variables from the `.env` file:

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

Na so!! You don successfully create `.env` file, add your Microsoft Foundry Models credentials, and load them into your Python application.

## How to Run am Locally for Your Computer

To run Python examples for your computer, [install Python 3.14.11](https://www.python.org/downloads/release/python-31411/) and follow the [local setup guide](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 na the lowest version for this course. Lesson 17 get its own dependencies; its .NET alternative need .NET 8 SDK or newer.

To use the repository after that, you need to clone am:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Once you don get all the files, you fit start!

## Optional Steps

### Installing Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) na small installer wey you fit use install [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, and some packages too.
Conda na package manager wey make am easy to set up and switch between different Python [**virtual environments**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) and packages. E still dey useful for installing packages wey you no fit get through `pip`.

You fit follow the [MiniConda installation guide](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) to set am up.

After you install Miniconda, you need to clone the [repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (if you never do am already)

Use the `.devcontainer/environment.yml` file wey dem provide. E go select the latest Python
3.14 patch wey dey available for Conda `defaults` channel:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda releases fit come later than Python.org. To use the exact Python 3.14.11 release,
follow the native Python option inside the [local setup guide](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
For any lesson wey get its own requirements file, create a separate environment and
install those requirements instead of mixing SDK stacks.

After you don do that, you fit create your Conda environment by running the commands below for your command line/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Check the [Conda environments guide](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) if you get any wahala.

### Using Visual Studio Code with the Python support extension

We recommend make you use [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) editor with the [Python support extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) installed for this course. But na recommendation, e no be strict requirement

> **Note**: When you open the course repository with VS Code, you fit choose to set up the project inside a container. Na because of the [special `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) directory wey dey inside the course repository. We go talk more about am later.

> **Note**: Once you clone and open the directory with VS Code, e go automatically suggest make you install a Python support extension.

> **Note**: If VS Code suggest make you reopen the repository inside a container, no accept the request if you wan use the Python version wey you install for your computer.

### Using Jupyter in the Browser

You fit also work on the project with the [Jupyter environment](https://jupyter.org?WT.mc_id=academic-105485-koreyst) inside your browser. Both classic Jupyter and [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) get fine development environments with features like auto-completion, code highlighting, and so on.

To start Jupyter for your computer, go to the terminal/command line, enter the course directory, and run:

```bash
jupyter notebook
```

or

```bash
jupyterhub
```

This go start one Jupyter instance, and e go show the URL wey you fit use access am inside the command line window.

Once you open the URL, you suppose see the course outline and fit go to any `*.ipynb` file. For example, `08-building-search-applications/python/oai-solution.ipynb`.

### Running in a container

Another option instead of setting everything up for your computer or Codespace na to use a [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). The special `.devcontainer` folder inside the course repository make VS Code fit set up the project inside a container. If you no dey use Codespaces, you go need install Docker, and to talk true, e get small work. So we recommend this only for people wey get experience working with containers.

One of the best ways to keep your API keys safe when you dey use GitHub Codespaces na to use Codespace Secrets. Abeg follow the [Codespaces secrets management](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) guide to learn more about am.


## Lessons and Technical Requirements

The course get “Learn” lessons wey explain Generative AI ideas and “Build” lessons wey get hands-on code examples for both **Python** and **TypeScript** where e dey possible.

For the coding lessons, we dey use Azure OpenAI in Microsoft Foundry. You go need Azure subscription and API key. Anybody fit access am—no application dey needed—so you fit [create a Microsoft Foundry resource and deploy a model](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) to get your endpoint and key.

Every coding lesson still get one `README.md` file wey you fit use view the code and results without running anything.

## Using the Azure OpenAI Service for the First Time

If na your first time working with Azure OpenAI service, abeg follow this guide to learn how to [create and deploy an Azure OpenAI Service resource.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Using the OpenAI API for the First Time

If na your first time working with OpenAI API, abeg follow the guide to learn how to [create and use the Interface.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Meet Other Learners

We don create channels for our official [AI Community Discord server](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) so people fit meet other learners. Na good way to connect with entrepreneurs, builders, students, and anybody wey wan improve their Generative AI skills.

[![Join Discord channel](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

The project team go dey on this Discord server too, to help learners.

## Contribute

This course na open-source project. If you see anything wey fit improve or any problem, abeg create a [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) or report a [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

The project team go follow all contributions. Contributing to open source na great way to build your career for Generative AI.

Most contributions need you to agree to a Contributor License Agreement (CLA) wey declare say you get the right to give us permission—and say you dey give us permission—to use your contribution. For details, visit [CLA, Contributor License Agreement website](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Important: when you dey translate text for this repo, abeg no use machine translation. The community go check the translations, so abeg volunteer to translate only for languages wey you sabi well.

When you send pull request, CLA-bot go automatically check whether you need to provide CLA and label the PR the right way (for example, label or comment). Just follow the instructions wey the bot give you. You go only need to do this once for all repositories wey dey use our CLA.

This project don adopt the [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). To get more information, read the Code of Conduct FAQ or contact [Email opencode](mailto:opencode@microsoft.com) if you get any other question or comment.

## Make We Start

Now wey you don complete the steps wey you need for this course, make we start by getting an [introduction to Generative AI and LLMs](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->