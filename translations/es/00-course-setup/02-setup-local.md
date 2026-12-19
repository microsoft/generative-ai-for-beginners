# Configuración local 🖥️

**Usa esta guía si prefieres ejecutar todo en tu propio portátil.**   
Tienes dos opciones: **(A) Python nativo + entorno virtual** o **(B) Contenedor de desarrollo de VS Code con Docker**.  
Elige la que te resulte más sencilla; ambas conducen a las mismas lecciones.

**El código local y la inferencia local son diferentes.** Las opciones siguientes instalan las
herramientas en tu máquina; los ejemplos en la nube siguen requiriendo su proveedor. Para la inferencia en el dispositivo,
usa el entorno nativo y el [diagnóstico de Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces no puede acceder a la dirección de loopback de tu portátil, y el
`localhost` se refiere a ese contenedor, no a la máquina host.

## 1. Requisitos previos

| Herramienta               | Versión / Notas                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) recomendado; Python 3.12 como mínimo |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) para los ejemplos de TypeScript de las lecciones 6-9 y 11 |
| **Git**            | Última versión (incluido con Xcode / Git para Windows / administrador de paquetes de Linux)                   |
| **VS Code**        | Opcional, pero recomendado <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Solo* para la opción B. Instalación gratuita: <https://docs.docker.com/desktop/>                |

> 💡 **Consejo** – Verifica las herramientas en una terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Para los ejemplos de TypeScript, comprueba `node --version` antes de instalar las dependencias. En el directorio de cada ejemplo, ejecuta `npm ci`, `npm run build`, y `npm start`. Conserva el compilador de TypeScript 5 incluido: los ejemplos usan `ts-node`, que necesita una API del compilador que TypeScript 7 no proporciona.

Python 3.14 recibe correcciones de errores y de seguridad del proyecto Python. Python
3.12 y 3.13 siguen recibiendo correcciones de seguridad, pero no son el punto de partida recomendado
para un entorno nuevo. Consulta el [estado de las versiones de Python](https://devguide.python.org/versions/)
al elegir un intérprete.

Empieza con la versión recomendada en lugar de dar por sentado que una versión más reciente de Python
tiene paquetes para todas las lecciones. En particular, la biblioteca FAISS que se usa en la lección 20
necesita una compilación para tu versión de Python y sistema operativo.

## 2. Opción A: Python nativo (la más rápida)

### Paso 1: Clona este repositorio

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Paso 2: Crea y activa un entorno virtual

Primero, ejecuta `python --version` para comprobar qué intérprete usa tu terminal.
Si vas a actualizar un entorno existente, crea uno nuevo con la instalación más reciente de
Python en lugar de copiar el entorno anterior. Un entorno virtual
mantiene los paquetes de este curso separados de los de otros proyectos.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ El símbolo del sistema debería empezar ahora con (.venv); eso significa que estás dentro del entorno.

### Paso 3: Instala las dependencias

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Si una lección tiene su propio `requirements.txt`, crea un entorno virtual separado
para esa lección e instala ese archivo en su lugar. Así se mantienen juntas las versiones de su SDK;
por ejemplo, la lección 17 usa una pila de Agent Framework con versiones fijadas por separado.

Ve a la sección 3 sobre [claves de API](#3-add-your-api-keys)

## 2. Opción B: contenedor de desarrollo de VS Code (Docker)

Configuramos este repositorio y curso con un [contenedor de desarrollo](https://containers.dev?WT.mc_id=academic-105485-koreyst) que incluye las herramientas .NET, Node.js y Java de la imagen Universal y selecciona Python 3.14.11. La configuración está en `.devcontainer/devcontainer.json`. Al abrir un cuaderno, selecciona el kernel **Python (del curso GenAI)** .

>**¿Por qué elegir esta opción??**
>Entorno idéntico al de Codespaces; sin divergencias en las dependencias.

### Paso 0: Instala los complementos

Docker Desktop: confirma que ```docker --version``` funciona.
Extensión Remote – Containers de VS Code (ID: ms-vscode-remote.remote-containers).

### Paso 1: Abre el repositorio en VS Code

Archivo ▸ Abrir carpeta… → generative-ai-for-beginners

VS Code detecta .devcontainer/ y muestra una solicitud.

### Paso 2: Vuelve a abrir en el contenedor

Haz clic en «Volver a abrir en el contenedor». La primera compilación puede tardar varios minutos mientras se instalan Python y los paquetes del curso.
Cuando aparezca el símbolo del sistema de la terminal, estarás dentro del contenedor.

## 2. Opción C: Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) es un instalador ligero para instalar [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python y algunos paquetes.
Conda es un administrador de paquetes que facilita la configuración y el cambio entre distintos entornos virtuales de Python [**entornos virtuales**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) y paquetes. También resulta útil para instalar paquetes que no están disponibles mediante `pip`.

### Paso 0: Instala Miniconda

Sigue la [guía de instalación de MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) para configurarlo.

```bash
conda --version
```

### Paso 1: Crea un entorno virtual

Usa el archivo `.devcontainer/environment.yml` proporcionado en la raíz del repositorio.

### Paso 2: Completa el archivo de entorno

El archivo selecciona la última versión de Python 3.14 disponible en el canal `defaults`
de Conda. Los paquetes de Conda pueden publicarse después que una versión de Python.org; usa la opción A
si necesitas inmediatamente el intérprete exacto de Python 3.14.11.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Paso 3: Crea tu entorno Conda

Ejecuta los comandos siguientes en la/terminal de la línea de comandos

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Consulta la [guía de entornos Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) si tienes algún problema.

## 2. Opción D: Jupyter clásico / Jupyter Lab (en tu navegador)

> **¿Para quién es esta opción??**  
> Para quienes prefieren la interfaz clásica de Jupyter o quieren ejecutar cuadernos sin VS Code.  

### Paso 1: Asegúrate de que Jupyter esté instalado

Para iniciar Jupyter localmente, abre la terminal/de la línea de comandos, ve al directorio del curso y ejecuta:

```bash
jupyter notebook
```

o

```bash
jupyterhub
```

Esto iniciará una instancia de Jupyter y mostrará la URL para acceder a ella en la ventana de la línea de comandos.

Al acceder a la URL, deberías ver el esquema del curso y poder navegar a cualquier `*.ipynb` archivo. Por ejemplo, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Añade tus claves de API

Es importante mantener tus claves de API seguras al crear cualquier tipo de aplicación. Recomendamos no guardar ninguna clave de API directamente en el código. Si publicas esos datos en un repositorio público, podrías sufrir problemas de seguridad e incluso cargos no deseados si alguien malintencionado los utiliza.
Aquí tienes una guía paso a paso para crear un archivo `.env` para Python y añadir tus credenciales de Microsoft Foundry Models:

> **Nota:** En esta sección se configuran los ejemplos de [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) que usan claves. Si tu recurso tiene deshabilitadas las claves de API, no las habilites solo para el curso: usa la configuración sin clave de la [lección 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) o la [lección 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). Foundry Local no necesita una clave en la nube, pero las descargas iniciales del modelo/requieren conexión a la red y aún no se ha verificado el periodo de soporte de su versión preliminar.

1. **Ve al directorio de tu proyecto**: Abre tu terminal o símbolo del sistema y ve al directorio raíz del proyecto donde quieras crear el archivo `.env` .

   ```bash
   cd path/to/your/project
   ```

2. **Crea el archivo `.env` Archivo**: Usa tu editor de texto preferido para crear un archivo nuevo llamado `.env`. Si usas la línea de comandos, puedes usar `touch` (en sistemas basados en Unix) o `echo` (en Windows):

   Sistemas basados en Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edita el archivo `.env` Archivo**: Abre el archivo `.env` en un editor de texto (por ejemplo, VS Code, Notepad++ u otro editor). Añade las siguientes líneas al archivo y sustituye los marcadores de posición por el punto de conexión de tu proyecto de Microsoft Foundry y tu clave de API reales:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Guarda el archivo**: Guarda los cambios y cierra el editor de texto.

5. **Instala `python-dotenv`**: Si aún no lo has hecho, tendrás que instalar el paquete `python-dotenv` para cargar las variables de entorno del archivo `.env` en tu aplicación Python. Puedes instalarlo con `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Carga las variables de entorno en tu script de Python**: En tu script de Python, usa el paquete `python-dotenv` para cargar las variables de entorno del archivo `.env` :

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

¡Listo! Has creado correctamente un archivo `.env` , añadido tus credenciales de Microsoft Foundry Models y las has cargado en tu aplicación Python.

🔐 Nunca publiques .env; ya está incluido en .gitignore.
Encontrarás las instrucciones completas de cada proveedor en [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. ¿Qué sigue?

| Quiero…          | Ir a…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Empezar la lección 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Configurar un proveedor de LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Conocer a otros estudiantes | [Únete a nuestro Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Solución de problemas

| Síntoma                                   | Solución                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Añade Python a PATH o vuelve a abrir la terminal después de la instalación            |
| `pip` no se pueden compilar las ruedas (Windows)       | `pip install --upgrade pip setuptools wheel` y vuelve a intentarlo.        |
| `ModuleNotFoundError: dotenv`             | Ejecuta `pip install -r requirements.txt` (no se instaló el entorno).   |
| Falla la compilación de Docker *No queda espacio*        | Docker Desktop ▸ *Configuración* ▸ *Recursos* → aumenta el tamaño del disco. |
| VS Code sigue pidiendo que vuelvas a abrir         | Puede que tengas activas ambas opciones; elige una: (entorno virtual **o** contenedor)|
| Errores 401 de OpenAI / y 429                   | Comprueba el valor de `OPENAI_API_KEY` y los límites de velocidad de las solicitudes. / límite de solicitudes.             |
| Conda no encuentra la versión de Python solicitada    | Comprueba las versiones disponibles en el canal seleccionado o usa la opción A para instalar la versión de Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->