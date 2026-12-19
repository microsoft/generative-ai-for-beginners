# Preparación de datos de transcripción

Los scripts de preparación de datos de transcripción descargan las transcripciones de videos de YouTube y las preparan para usarlas con el ejemplo de búsqueda semántica con embeddings y funciones de OpenAI.

Los scripts de preparación de datos de transcripción se han probado en las versiones más recientes de Windows 11, macOS Ventura y Ubuntu 22.04 (y versiones posteriores).

## Crear los recursos necesarios de Azure OpenAI Service

> [!IMPORTANT]
> Sugerimos actualizar la CLI de Azure a la versión más reciente para garantizar la compatibilidad con OpenAI
> Consulte [la documentación](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Crear un grupo de recursos

> [!NOTE]
> Para estas instrucciones, usamos el grupo de recursos llamado "semantic-video-search" en Este de EE. UU.
> Puede cambiar el nombre del grupo de recursos, pero si cambia la ubicación de los recursos, 
> consulte [la tabla de disponibilidad de modelos](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Crear un recurso de Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Obtener el punto de conexión y las claves para usarlos en esta aplicación

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Implementar los siguientes modelos:
   - `text-embedding-3-small` versión `1`, denominado `text-embedding-3-small`
   - `gpt-6-luna` versión `2026-09-22`, denominado `gpt-6-luna`; consulte primero [la revisión del ciclo de vida del proveedor](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) y la disponibilidad regional

```console
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --scale-settings-scale-type "Standard"
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name gpt-6-luna \
    --model-name gpt-6-luna \
    --model-version "2026-09-22" \
    --model-format OpenAI \
    --sku-capacity 100 \
    --sku-name "GlobalStandard"
```

## Software necesario

- [Python 3.12 o posterior](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); se recomienda Python 3.14.11 para un entorno nuevo.

## Variables de entorno

Se necesitan las siguientes variables de entorno para ejecutar los scripts de preparación de datos de transcripción de YouTube.

### En Windows

Se recomienda agregar las variables a las `user` variables de entorno.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` para [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### En Linux y macOS

Se recomienda agregar las siguientes exportaciones al archivo `~/.bashrc` o `~/.zshrc` .

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Instalar las bibliotecas de Python necesarias

Los scripts de preparación de datos se incluyen en este repositorio; no es necesario clonar un repositorio de ejemplo aparte. Desde la raíz del repositorio, acceda a la carpeta de scripts y cree un entorno virtual.

En Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

En macOS y Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Ejecutar los scripts de preparación de datos de transcripción de YouTube

Ejecute el comando correspondiente a su sistema operativo desde la carpeta `08-building-search-applications/scripts` . Los scripts llaman a la API de datos de YouTube y a Azure OpenAI, lo que puede generar cargos.

### En Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### En macOS y Linux

```bash
./prepare_transcripts_ai_show.sh
```

El índice de búsqueda de tres minutos se escribe en `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->