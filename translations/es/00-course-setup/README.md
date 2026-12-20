# Cómo empezar este curso

Nos entusiasma mucho que empieces este curso y ver qué te inspira a crear con IA generativa!

Para garantizar que tengas éxito, esta página describe los pasos de configuración, los requisitos técnicos y dónde obtener ayuda si la necesitas.

## Pasos de configuración

Para empezar este curso, deberás completar los siguientes pasos.

Primero, elige dónde se ejecutará tu **modelo** . Ejecutar Python en tu portátil no
convierte automáticamente una lección en offline: los ejemplos en la nube siguen enviando solicitudes a
su proveedor configurado. Consulta la [guía de proveedores y ciclo de vida](./03-providers.md?WT.mc_id=academic-105485-koreyst)
antes de elegir un modelo o pagar por una implementación.

| Tu objetivo | Punto de partida |
| --- | --- |
| Usar modelos en la nube de Microsoft Foundry | Sigue la [configuración del proveedor en la nube](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Cada modelo necesita una implementación, un método de autenticación permitido y una comprobación del ciclo de vida. |
| Usar un recurso de Foundry con las claves de API deshabilitadas | Usa el [ejemplo de Python sin claves de la Lección 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) o la configuración propia de la Lección 17. Otros ejemplos que usan claves requieren adaptación; iniciar sesión solo en la CLI no cambia su autenticación. |
| Inspeccionar un modelo descargado en tu propio dispositivo | Sigue el [diagnóstico de texto de Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). Es una comprobación preliminar opcional, no un reemplazo aprobado para seis meses de los laboratorios en la nube. Ejecútalo de forma nativa, fuera de Codespaces. |

### 1. Haz un fork de este repositorio

[Haz un fork de todo este repositorio](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) a tu propia cuenta de GitHub para poder cambiar cualquier código y completar los desafíos. También puedes [dar una estrella a (🌟) este repositorio](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) para encontrarlo a él y a otros repositorios relacionados más fácilmente.

### 2. Crea un codespace

Para evitar problemas de dependencias al ejecutar el código, recomendamos realizar este curso en [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

En tu fork: **Code -> Codespaces -> New on main**

![Diálogo que muestra botones para crear un codespace](../../../translated_images/es/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Añade un secreto para los ejemplos de OpenAI

1. ⚙️ Icono de engranaje -> Paleta de comandos-> Codespaces : Manage user secret -> Añade un secreto nuevo.
2. Nombre OPENAI_API_KEY, pega tu clave y guarda.

Para [la Lección 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), omite este paso de la clave de API. Sus ejemplos de Python y .NET usan el inicio de sesión de Microsoft Entra ID con un proyecto de Foundry. Sigue la configuración propia de dependencias y entorno de la lección, incluido Python 3.12+ (se recomienda 3.14.11) o el SDK de .NET 8 o una versión posterior.

### 3. ¿Qué sigue?

| Quiero…          | Ir a…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Empezar la Lección 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Trabajar sin conexión        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Configurar un proveedor de LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Conocer a otros estudiantes | [Únete a nuestro Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Solución de problemas


| Síntoma                                   | Solución                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| La compilación del contenedor se atasca > 10 min            | **Codespaces ➜ “Rebuild Container”**                            |
| `python: command not found`               | La terminal no se conectó; haz clic en **+** ➜ *bash*                    |
| `401 Unauthorized` de OpenAI            | Incorrecta / caducada `OPENAI_API_KEY`                                |
| VS Code muestra “Dev container mounting…”   | Actualiza la pestaña del navegador: a veces Codespaces pierde la conexión   |
| Falta el kernel del notebook                   | Menú de Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Sistemas basados en Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edita el `.env` archivo**: Abre el `.env` archivo en un editor de texto (por ejemplo, VS Code, Notepad++ o cualquier otro editor). Añade las siguientes líneas al archivo y reemplaza los marcadores de posición por el endpoint y la clave reales de Microsoft Foundry Models (consulta [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) para saber cómo obtenerlos):

   > **Nota:** Usa [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) para los modelos alojados. [La Lección 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) usa Microsoft Entra ID en lugar de claves de API de modelos; sigue la configuración específica de esa lección.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Guarda el archivo**: Guarda los cambios y cierra el editor de texto.

5. **Instala `python-dotenv`**: Si aún no lo has hecho, tendrás que instalar el `python-dotenv` paquete para cargar variables de entorno desde el `.env` archivo en tu aplicación de Python. Puedes instalarlo con `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Carga las variables de entorno en tu script de Python**: En tu script de Python, usa el `python-dotenv` paquete para cargar las variables de entorno desde el `.env` archivo:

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

Eso es todo! Has creado correctamente un archivo `.env` , has añadido tus credenciales de Microsoft Foundry Models y las has cargado en tu aplicación de Python.

## Cómo ejecutarlo localmente en tu ordenador

Para ejecutar ejemplos de Python localmente, [instala Python 3.14.11](https://www.python.org/downloads/release/python-31411/) y sigue la [guía de configuración local](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 es la versión mínima para el curso. La Lección 17 tiene sus propias dependencias; su alternativa de .NET requiere el SDK de .NET 8 o una versión posterior.

A continuación, para usar el repositorio, tienes que clonarlo:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Una vez que hayas descargado todo, puedes empezar!

## Pasos opcionales

### Instalar Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) es un instalador ligero para instalar [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python y algunos paquetes.
Conda es un gestor de paquetes que facilita configurar y cambiar entre distintos entornos [**virtuales**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) de Python y paquetes. También resulta práctico para instalar paquetes que no están disponibles a través de `pip`.

Puedes seguir la [guía de instalación de MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) para configurarlo.

Con Miniconda instalado, tienes que clonar el [repositorio](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (si aún no lo has hecho)

Usa el archivo `.devcontainer/environment.yml` proporcionado. Selecciona la versión más reciente de Python
3.14 disponible en el canal de Conda `defaults` :

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Las versiones de Conda pueden retrasarse con respecto a Python.org. Para usar exactamente la versión Python 3.14.11,
sigue la opción de Python nativo en la [guía de configuración local](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Para una lección que tenga su propio archivo de requisitos, crea un entorno separado e
instala esos requisitos en lugar de mezclar pilas de SDK.

Una vez hecho esto, puedes crear tu entorno de Conda ejecutando los comandos siguientes en tu/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Consulta la [guía de entornos de Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) si tienes algún problema.

### Usar Visual Studio Code con la extensión de compatibilidad con Python

Recomendamos usar el editor [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) con la [extensión de compatibilidad con Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) instalada para este curso. Sin embargo, esto es una recomendación, no un requisito estricto

> **Nota**: Al abrir el repositorio del curso en VS Code, tienes la opción de configurar el proyecto dentro de un contenedor. Esto se debe al directorio [especial `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) que se encuentra en el repositorio del curso. Hablaremos de esto más adelante.

> **Nota**: Cuando clones y abras el directorio en VS Code, se te sugerirá automáticamente instalar una extensión de compatibilidad con Python.

> **Nota**: Si VS Code te sugiere volver a abrir el repositorio en un contenedor, rechaza la solicitud para usar la versión de Python instalada localmente.

### Usar Jupyter en el navegador

También puedes trabajar en el proyecto usando el [entorno de Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) directamente en el navegador. Tanto Jupyter clásico como [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) ofrecen un entorno de desarrollo muy agradable, con funciones como autocompletado, resaltado de código, etc.

Para iniciar Jupyter localmente, ve a la terminal/de línea de comandos, navega hasta el directorio del curso y ejecuta:

```bash
jupyter notebook
```

o

```bash
jupyterhub
```

Esto iniciará una instancia de Jupyter y mostrará la URL para acceder a ella en la ventana de la línea de comandos.

Cuando accedas a la URL, verás el esquema del curso y podrás navegar a cualquier `*.ipynb` archivo. Por ejemplo, `08-building-search-applications/python/oai-solution.ipynb`.

### Ejecución en un contenedor

Una alternativa a configurar todo en tu ordenador o Codespace es usar un [contenedor](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). La carpeta especial `.devcontainer` del repositorio del curso permite que VS Code configure el proyecto dentro de un contenedor. Fuera de Codespaces, será necesario instalar Docker y, francamente, requiere algo de trabajo, así que recomendamos esta opción solo a quienes tengan experiencia trabajando con contenedores.

Una de las mejores formas de mantener seguras tus claves de API al usar GitHub Codespaces es utilizar los secretos de Codespace. Sigue la [guía de administración de secretos de Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) para obtener más información.


## Lecciones y requisitos técnicos

El curso tiene lecciones «Aprender» que explican conceptos de IA generativa y lecciones «Crear» con ejemplos prácticos de código tanto en **Python** como en **TypeScript** cuando sea posible.

Muchas lecciones de programación usan Azure OpenAI en Microsoft Foundry. Necesitas una suscripción de Azure
, una implementación de modelo apta y el método de autenticación compatible
con ese ejemplo. El acceso al modelo, la región, la cuota y el ciclo de vida varían. Sigue la
[configuración del proveedor](./03-providers.md?WT.mc_id=academic-105485-koreyst) en lugar de
suponer que todos los recursos permiten claves de API o que se puede implementar cualquier modelo del catálogo.

Cada lección de programación también incluye un archivo `README.md` que te permite ver el código y los resultados sin ejecutar nada.

## Usar Azure OpenAI Service por primera vez

Si es la primera vez que trabajas con Azure OpenAI Service, sigue esta guía para saber cómo [crear e implementar un recurso de Azure OpenAI Service.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Usar la API de OpenAI por primera vez

Si es la primera vez que trabajas con la API de OpenAI, sigue la guía para saber cómo [crear y usar la interfaz.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Conoce a otros estudiantes

Hemos creado canales en nuestro servidor oficial de [Discord de la comunidad de IA](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) para conocer a otros estudiantes. Es una excelente manera de conectar con emprendedores, creadores, estudiantes y cualquier persona con intereses afines que quiera profundizar sus conocimientos en IA generativa.

[![Únete al canal de Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

El equipo del proyecto también estará en este servidor de Discord para ayudar a los estudiantes.

## Colabora

Este curso es una iniciativa de código abierto. Si detectas aspectos que se pueden mejorar o problemas, crea una [solicitud de incorporación de cambios](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) o registra un [problema en GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

El equipo del proyecto hará seguimiento de todas las contribuciones. Contribuir al código abierto es una manera excelente de desarrollar tu carrera en IA generativa.

La mayoría de las contribuciones requieren que aceptes un Acuerdo de licencia de colaborador (CLA) en el que declaras que tienes derecho a otorgarnos, y que efectivamente nos otorgas, los derechos para usar tu contribución. Para obtener más información, visita el sitio web [del CLA, Acuerdo de licencia de colaborador](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Importante: al traducir texto en este repositorio, asegúrate de no usar traducción automática. Verificaremos las traducciones con la comunidad, así que ofrece tu ayuda únicamente para traducir a idiomas que domines.

Cuando envíes una solicitud de incorporación de cambios, un bot de CLA determinará automáticamente si debes proporcionar un CLA y etiquetará la solicitud según corresponda (por ejemplo, con una etiqueta o un comentario). Solo tienes que seguir las instrucciones del bot. Tendrás que hacerlo una sola vez para todos los repositorios que usan nuestro CLA.

Este proyecto ha adoptado el [Código de conducta de código abierto de Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Para obtener más información, lee las preguntas frecuentes sobre el Código de conducta o ponte en contacto con [Enviar un correo a opencode](mailto:opencode@microsoft.com) si tienes alguna otra pregunta o comentario.

## Empecemos

Ahora que has completado los pasos necesarios para completar este curso, comencemos con una [introducción a la IA generativa y los LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->