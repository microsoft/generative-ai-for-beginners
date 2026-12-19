# Configuration locale 🖥️

**Utilisez ce guide si vous préférez tout exécuter sur votre propre ordinateur portable.**   
Vous avez deux possibilités : **(A) Python natif + environnement virtuel** ou **(B) conteneur de développement VS Code avec Docker**.  
Choisissez l’option qui vous semble la plus simple : les deux permettent de suivre les mêmes leçons.

**Le code local et l’inférence locale sont différents.** Les options ci-dessous installent les
outils sur votre machine ; les exemples cloud nécessitent toujours le fournisseur correspondant. Pour l’inférence sur l’appareil, utilisez l’environnement natif et le
diagnostic [Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces ne peut pas accéder à l’adresse loopback de votre ordinateur portable, et le
`localhost` d’un conteneur désigne ce conteneur, et non la machine hôte.

## 1. Prérequis

| Outil               | Version / Remarques                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) recommandé ; Python 3.12 minimum |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) pour les exemples TypeScript des leçons 6 à 9 et 11 |
| **Git**            | Dernière version (fourni avec Xcode / Git pour Windows / gestionnaire de paquets Linux)                   |
| **VS Code**        | Facultatif, mais recommandé <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Uniquement* pour l’option B. Installation gratuite : <https://docs.docker.com/desktop/>                |

> 💡 **Conseil** – Vérifiez les outils dans un terminal :  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Pour les exemples TypeScript, vérifiez `node --version` avant d’installer les dépendances. Dans le répertoire de chaque exemple, exécutez `npm ci`, `npm run build`, puis `npm start`. Conservez le compilateur TypeScript 5 inclus : les exemples utilisent `ts-node`, qui nécessite une API de compilateur absente de TypeScript 7.

Python 3.14 reçoit des correctifs de bogues et de sécurité de la part du projet Python. Python
3.12 et 3.13 restent prises en charge pour les correctifs de sécurité, mais ne sont pas le choix recommandé
pour un nouvel environnement. Consultez l’ [état des versions de Python](https://devguide.python.org/versions/)
pour choisir un interpréteur.

Commencez par la version recommandée plutôt que de supposer qu’une version plus récente de Python
dispose de paquets pour chaque leçon. En particulier, la bibliothèque FAISS utilisée dans la leçon 20
nécessite une compilation adaptée à votre version de Python et à votre système d’exploitation.

## 2. Option A – Python natif (la plus rapide)

### Étape 1 : cloner ce dépôt

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Étape 2 : créer et activer un environnement virtuel

Commencez par exécuter `python --version` pour vérifier quel interpréteur est utilisé par votre terminal.
Si vous mettez à niveau un environnement existant, créez-en un nouveau avec la nouvelle installation
de Python plutôt que de copier l’ancien environnement. Un environnement virtuel
permet de séparer les paquets de ce cours de ceux des autres projets.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ L’invite devrait maintenant commencer par (.venv)— cela signifie que vous êtes dans l’environnement virtuel.

### Étape 3 : installer les dépendances

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Si une leçon possède son propre `requirements.txt`, créez un environnement virtuel distinct
pour cette leçon et installez plutôt ce fichier. Cela permet de conserver ensemble les versions de son SDK ;
par exemple, la leçon 17 utilise une pile Agent Framework avec des versions épinglées séparément.

Passez à la section 3 pour les [clés API](#3-add-your-api-keys)

## 2. Option B – Conteneur de développement VS Code (Docker)

Nous avons configuré ce dépôt et ce cours avec un [conteneur de développement](https://containers.dev?WT.mc_id=academic-105485-koreyst) qui conserve les outils .NET, Node.js et Java de l’image Universal et sélectionne Python 3.14.11. La configuration se trouve dans `.devcontainer/devcontainer.json`. Lorsque vous ouvrez un notebook, sélectionnez le noyau **Python (du cours GenAI)** .

>**Pourquoi choisir cette option?**
>Environnement identique à celui de Codespaces ; aucune dérive des dépendances.

### Étape 0 : installer les composants supplémentaires

Docker Desktop – vérifiez que ```docker --version``` fonctionne.
Extension VS Code Remote – Containers (ID : ms-vscode-remote.remote-containers).

### Étape 1 : ouvrir le dépôt dans VS Code

Fichier ▸ Ouvrir le dossier… → generative-ai-for-beginners

VS Code détecte .devcontainer/ et affiche une invite.

### Étape 2 : rouvrir dans le conteneur

Cliquez sur « Rouvrir dans le conteneur ». La première compilation peut prendre plusieurs minutes, le temps que Python et les paquets du cours soient installés.
Lorsque l’invite du terminal apparaît, vous êtes dans le conteneur.

## 2. Option C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) est un programme d’installation léger qui permet d’installer [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python ainsi que quelques paquets.
Conda est lui-même un gestionnaire de paquets qui facilite la configuration et le passage d’un environnement Python à un autre [**environnements virtuels**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) et d’un ensemble de paquets à un autre. Il est également pratique pour installer des paquets qui ne sont pas disponibles via `pip`.

### Étape 0 : installer Miniconda

Suivez le [guide d’installation de Miniconda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) pour le configurer.

```bash
conda --version
```

### Étape 1 : créer un environnement virtuel

Utilisez le fichier `.devcontainer/environment.yml` fourni à la racine du dépôt.

### Étape 2 : renseigner votre fichier d’environnement

Le fichier sélectionne le correctif le plus récent de Python 3.14 disponible dans le canal `defaults`
Conda. Les paquets Conda peuvent être disponibles plus tard que les versions publiées sur Python.org ; utilisez l’option A
si vous avez besoin immédiatement de l’interpréteur Python 3.14.11 exact.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Étape 3 : créer votre environnement Conda

Exécutez les commandes ci-dessous dans votre terminal/en ligne de commande

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Consultez le [guide des environnements Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) si vous rencontrez des problèmes.

## 2. Option D – Jupyter classique / Jupyter Lab (dans votre navigateur)

> **À qui s’adresse cette option?**  
> À toute personne qui aime l’interface Jupyter classique ou souhaite exécuter des notebooks sans VS Code.  

### Étape 1 : vérifier que Jupyter est installé

Pour démarrer Jupyter localement, ouvrez le terminal/en ligne de commande, accédez au répertoire du cours, puis exécutez :

```bash
jupyter notebook
```

ou

```bash
jupyterhub
```

Cela démarrera une instance Jupyter et l’URL permettant d’y accéder s’affichera dans la fenêtre de ligne de commande.

Une fois l’URL ouverte, vous devriez voir le plan du cours et pouvoir accéder à n’importe quel `*.ipynb` fichier. Par exemple, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Ajouter vos clés API

Il est important de protéger vos clés API lorsque vous développez une application, quel qu’en soit le type. Nous vous recommandons de ne pas stocker directement de clés API dans votre code. La publication de ces informations dans un dépôt public peut entraîner des problèmes de sécurité, voire des coûts indésirables si une personne malveillante les utilise.
Voici un guide étape par étape pour créer un `.env` pour Python et y ajouter vos identifiants Microsoft Foundry Models :

> **Remarque:** Cette section configure les exemples [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) utilisant des clés. Si votre ressource désactive les clés API, ne les activez pas uniquement pour suivre le cours : utilisez la configuration sans clé de la [leçon 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) ou de la [leçon 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). Foundry Local ne nécessite aucune clé cloud, mais le téléchargement initial des modèles/nécessite une connexion réseau et la durée de prise en charge de sa version préliminaire n’est pas confirmée.

1. **Accédez au répertoire de votre projet**: Ouvrez votre terminal ou votre invite de commande et accédez au répertoire racine de votre projet dans lequel vous souhaitez créer le fichier `.env` .

   ```bash
   cd path/to/your/project
   ```

2. **Créer le fichier `.env` File**: Utilisez votre éditeur de texte préféré pour créer un fichier nommé `.env`. Si vous utilisez la ligne de commande, vous pouvez utiliser `touch` (sur les systèmes Unix) ou `echo` (sur Windows):

   Systèmes Unix :

   ```bash
   touch .env
   ```

   Windows :

   ```cmd
   echo . > .env
   ```

3. **Modifier le fichier `.env` File**: Ouvrez le fichier `.env` dans un éditeur de texte (par exemple VS Code, Notepad++ ou tout autre éditeur). Ajoutez les lignes suivantes au fichier en remplaçant les espaces réservés par le point de terminaison de votre projet Microsoft Foundry et votre clé API :

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Enregistrer le fichier**: Enregistrez les modifications et fermez l’éditeur de texte.

5. **Installer `python-dotenv`**: Si ce n’est pas déjà fait, vous devez installer le paquet `python-dotenv` pour charger les variables d’environnement du fichier `.env` dans votre application Python. Vous pouvez l’installer à l’aide de `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Charger les variables d’environnement dans votre script Python**: Dans votre script Python, utilisez le paquet `python-dotenv` pour charger les variables d’environnement du fichier `.env` :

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

Et voilà! Vous avez créé avec succès un fichier `.env` , ajouté vos identifiants Microsoft Foundry Models et les avez chargés dans votre application Python.

🔐 Ne validez jamais .env dans un dépôt : il figure déjà dans .gitignore.
Les instructions complètes des fournisseurs se trouvent dans [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Et ensuite ?

| Je veux…          | Aller à…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Commencer la leçon 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Configurer un fournisseur de LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Rencontrer d’autres personnes qui suivent le cours | [Rejoindre notre Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Dépannage

| Symptôme                                   | Solution                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Ajoutez Python à PATH ou rouvrez le terminal après l’installation            |
| `pip` impossible de compiler les wheels (Windows)       | `pip install --upgrade pip setuptools wheel` puis réessayez.        |
| `ModuleNotFoundError: dotenv`             | Exécutez `pip install -r requirements.txt` (l’environnement n’a pas été installé).   |
| Échec de la compilation Docker *Espace disque insuffisant*        | Docker Desktop ▸ *Paramètres* ▸ *Ressources* → augmentez la taille du disque. |
| VS Code demande sans cesse de rouvrir         | Plusieurs options sont peut-être activées ; choisissez-en une (environnement virtuel **ou** conteneur)|
| Erreur 401 OpenAI / erreurs 429                   | Vérifiez la `OPENAI_API_KEY` valeur / les limites de débit des requêtes.             |
| Conda ne trouve pas la version de Python demandée    | Vérifiez les versions disponibles dans le canal sélectionné, ou utilisez l’option A pour obtenir la version de Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->