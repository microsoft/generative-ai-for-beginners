# Make We Start This Course

We dey very excited make you start this course and see wetin go inspire you to build wit Generative AI!

To make sure say you succeed, dis page explain setup steps, technical requirements, and where to get help if you need am.

## Setup Steps

To start dis course, you go need to complete dese steps.

First, choose where your **model** go run. Running Python for your laptop no
automatically mean say lesson dey offline: cloud samples still dey send requests to
the provider wey dem configure. Check the [provider and lifecycle guide](./03-providers.md?WT.mc_id=academic-105485-koreyst)
before you choose model or pay for deployment.

| Wetin you wan do | Where to start |
| --- | --- |
| Use Microsoft Foundry cloud models | Follow the [cloud provider setup](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Every model need deployment, an authentication method wey dem allow, and lifecycle check. |
| Use Foundry resource wey dem disable API keys for | Use the [keyless Lesson 06 Python sample](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) or the setup for Lesson 17. Other samples wey use keys need adjustment; CLI sign-in by itself no go change their authentication. |
| Check downloaded model for your own device | Follow the [Foundry Local text diagnostic](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). Na optional preview check, e no replace cloud labs wey dem approve for six months. Run am natively, outside Codespaces. |

### 1. Fork Dis Repo

[Fork dis whole repo](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) go your own GitHub account so you fit change any code and complete the challenges. You fit also [star (🌟) dis repo](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) so e go easy to find am and related repos.

### 2. Create a codespace

To avoid any dependency wahala when you dey run the code, we recommend say you run dis course for [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

For your fork: **Code -> Codespaces -> New on main**

![Dialog wey show buttons to create codespace](../../../translated_images/pcm/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Add secret for OpenAI examples

1. ⚙️ Gear icon -> Command Pallete-> Codespaces : Manage user secret -> Add a new secret.
2. Name OPENAI_API_KEY, paste your key, then Save.

For [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), skip dis API-key step. The Python and .NET samples use Microsoft Entra ID sign-in wit Foundry project. Follow the lesson’s own dependency and environment setup, including Python 3.12+ (dem recommend 3.14.11) or .NET 8 SDK or later.

### 3. Wetin next?

| I wan…          | Go to…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Start Lesson 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Work offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Set up LLM Provider | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Meet other learners | [Join our Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Troubleshooting


| Wetin happen                                   | How to fix am                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Container build don stuck > 10 min            | **Codespaces ➜ “Rebuild Container””**                            |
| `python: command not found`               | Terminal no connect; click **+** ➜ *bash*                    |
| `401 Unauthorized` from OpenAI            | Wrong / expired `OPENAI_API_KEY`                                |
| VS Code dey show “Dev container mounting…”   | Refresh browser tab—sometimes Codespaces dey lose connection   |
| Notebook kernel no dey                   | Notebook menu ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   For Unix-based systems:

   ```bash
   touch .env
   ```

   For Windows:

   ```cmd
   echo . > .env
   ```

3. **Edit the `.env` File**: Open the `.env` file wit text editor (for example, VS Code, Notepad++, or any other editor). Add dese lines to the file, and replace the placeholders wit your real Microsoft Foundry Models endpoint and key (see [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) how to get dem):

   > **Note:** Use [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) for hosted models. [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) dey use Microsoft Entra ID instead of model API keys; follow the setup wey dey inside the lesson.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Save the File**: Save the changes and close the text editor.

5. **Install `python-dotenv`**: If you never do am before, you go need to install the `python-dotenv` package to load environment variables from the `.env` file enter your Python application. You fit install am wit `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Load Environment Variables in Your Python Script**: For your Python script, use the `python-dotenv` package to load the environment variables from the `.env` file:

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

Na dat! You don successfully create `.env` file, add your Microsoft Foundry Models credentials, and load dem enter your Python application.

## How to Run am Locally for Your Computer

To run Python examples locally, [install Python 3.14.11](https://www.python.org/downloads/release/python-31411/) and follow the [local setup guide](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 na the minimum for dis course. Lesson 17 get its own dependencies; the .NET alternative need .NET 8 SDK or later.

To use the repository after dat, you need to clone am:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Once you don check out everything, you fit start!

## Optional Steps

### Install Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) na lightweight installer wey you fit use install [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, plus some packages.
Conda na package manager wey make am easy to set up and switch between different Python [**virtual environments**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) and packages. E dey useful too for installing packages wey no dey available through `pip`.

You fit follow the [MiniConda installation guide](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) to set am up.

After you install Miniconda, you need to clone the [repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (if you never do am before)

Use the `.devcontainer/environment.yml` file wey dem provide. E go choose the latest Python
3.14 patch wey dey available for Conda’s `defaults` channel:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda releases fit come later than Python.org. To use the exact Python 3.14.11 release,
follow the native Python option for the [local setup guide](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
For lesson wey get its own requirements file, create separate environment and
install those requirements instead of mixing SDK stacks.

After dat, you fit create your Conda environment by running the commands below for your command line/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Check the [Conda environments guide](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) if you get any wahala.

### Use Visual Studio Code wit the Python support extension

We recommend say you use [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) editor wit the [Python support extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) installed for dis course. But na recommendation, e no be compulsory requirement

> **Note**: When you open the course repository for VS Code, you fit set up the project inside container. Na because of the [special `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) directory wey dey inside the course repository. We go explain more later.

> **Note**: Once you clone and open the directory for VS Code, e go automatically suggest say you install Python support extension.

> **Note**: If VS Code suggest say make you open the repository again inside container, decline am so you go use the Python version wey you install locally.

### Use Jupyter for Browser

You fit also work on the project wit the [Jupyter environment](https://jupyter.org?WT.mc_id=academic-105485-koreyst) right inside your browser. Both classic Jupyter and [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) get a nice development environment wit features like auto-completion, code highlighting, and so on.

To start Jupyter locally, go to the terminal/command line, go inside the course directory, and run:

```bash
jupyter notebook
```

or

```bash
jupyterhub
```

Dis go start Jupyter instance, and the URL to access am go show for the command line window.

Once you open the URL, you suppose see the course outline and fit go to any `*.ipynb` file. For example, `08-building-search-applications/python/oai-solution.ipynb`.

### Run am inside container

Another way instead of setting everything up for your computer or Codespace na to use [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). The special `.devcontainer` folder wey dey inside the course repository make am possible for VS Code to set up the project inside container. Outside Codespaces, you go need install Docker, and truth be say e involve small work, so we recommend am only for people wey don get experience working wit containers.

One of the best ways to keep your API keys safe when you dey use GitHub Codespaces na to use Codespace Secrets. Abeg follow the [Codespaces secrets management](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) guide to learn more about am.


## Lessons and Technical Requirements

The course get “Learn” lessons wey explain Generative AI ideas and “Build” lessons wey get practical code examples for both **Python** and **TypeScript** where e possible.

Many coding lessons dey use Azure OpenAI for Microsoft Foundry. You need Azure
subscription, model deployment wey dem allow, and the authentication method wey the sample support
by dat sample. Model access, region, quota, and lifecycle fit dey different. Follow the
[provider setup](./03-providers.md?WT.mc_id=academic-105485-koreyst) instead of
assuming say every resource allow API keys or say you fit deploy every model for the catalog.

Every coding lesson get `README.md` file too, where you fit see the code and results without running anything.

## Use Azure OpenAI Service for the First Time

If na your first time working wit Azure OpenAI service, abeg follow dis guide to learn how to [create and deploy Azure OpenAI Service resource.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Use OpenAI API for the First Time

If na your first time working wit OpenAI API, abeg follow the guide to learn how to [create and use the Interface.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Meet Other Learners

We don create channels for our official [AI Community Discord server](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) so learners fit meet each other. Na good way to connect wit other entrepreneurs, builders, students, and anybody wey wan improve for Generative AI.

[![Join Discord channel](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

The project team go dey this Discord server too to help learners.

## Contribute

Dis course na open-source project. If you see areas wey fit improve or problems, abeg create [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) or report a [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

The project team go dey track all contributions. Contributing to open source na wonderful way to build your career for Generative AI.

Most contributions need you to agree to Contributor License Agreement (CLA) wey state say you get the right, and you really dey give us the rights to use your contribution. For details, visit [CLA, Contributor License Agreement website](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Important: when you dey translate text for dis repo, abeg no use machine translation. The community go check the translations, so abeg volunteer to translate only languages wey you sabi well.

When you submit pull request, CLA-bot go automatically check whether you need to provide CLA and mark the PR as appropriate (for example, label, comment). Just follow the instructions wey the bot give you. You go only need to do dis once for all repositories wey dey use our CLA.

Dis project don adopt the [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). To get more information, read the Code of Conduct FAQ or contact [Email opencode](mailto:opencode@microsoft.com) if you get any other question or comment.

## Make We Start

Now wey you don complete di steps wey you need to complete dis course, make we start by getting one [small intro to Generative AI and LLMs](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->