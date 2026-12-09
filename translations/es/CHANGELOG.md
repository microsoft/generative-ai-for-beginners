# Registro de cambios

Todos los cambios notables en el currículo de Inteligencia Artificial Generativa para Principiantes están documentados en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Debido a que este es un
currículo de aprendizaje en lugar de un paquete de software versionado, las entradas están agrupadas por fecha.

## [2026-12-04] — Actualización del desarrollo del agente en la Lección 17

### Cambiado

- Se convirtió a Microsoft Agent Framework en el marco principal de la Lección 17, reemplazando los tutoriales antiguos
  de ejecutores y proyectos de investigación con Modelos Foundry, ciclos de vida de agentes gestionados,
  permisos de herramientas, observabilidad y un flujo de trabajo para start-ups educativas.
- Se añadieron ejemplos fijos en Python 3.11+ y un equivalente en .NET usando Entra ID, herramientas tipadas
  y sesiones persistentes; se actualizó la guía compartida de configuración y textos alternativos de imágenes.
- Se marcaron las traducciones generadas y metadatos de imágenes para regeneración del flujo de trabajo;
  los archivos traducidos permanecen sin cambios.

## [2026-11-03] — Migrar desde el SDK retirado de Azure AI Inference

### Cambiado

- El SDK beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) fue
  [retirado el 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Las muestras de Modelos Foundry de Microsoft en las lecciones 04, 06, 07, 08, 11 y 21 (`githubmodels-*` y
  `js-githubmodels`) ahora usan el SDK estable `openai` contra el punto de acceso Foundry `/openai/v1/`:
  `client.responses.create()` para `gpt-5-mini`, y `client.chat.completions.create()` para las
  demos de Llama `temperature` y los modelos Llama de la lección 21. La muestra de llamada a herramientas en JS de la lección 11 ahora usa
  los elementos de la API de Responses `function_call` / `function_call_output`.
- `AZURE_INFERENCE_ENDPOINT` es ahora la URL base del recurso Foundry
  (`https://<resource-name>.services.ai.azure.com`, sin sufijo `/models`); las muestras añaden `/openai/v1/`.
- Se eliminó `azure-ai-inference` de `requirements.txt`, `pyproject.toml` y del contenedor de desarrollo
  environment, y `@azure-rest/ai-inference` / `@azure/core-auth` desde la raíz y
  los archivos `js-githubmodels` `package.json`. Se elevó el piso de Python `openai` a `>=1.66.0` (API de Respuestas).

## [2026-07-16] — Validación de contenido + activos de imagen de la lección 09

### Cambios

- **Lección 10 (aplicaciones IA de bajo código):** se actualizaron dos enlaces retirados de `docs.microsoft.com/powerapps/...` Dataverse
  al `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro` actual
  (verificados en vivo).
- **Lección 17 (agentes de IA):** modernizado un ejemplo de modelo anticuado (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) y un nombre de implementación de marcador de posición en el ejemplo del Marco de Agentes
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **`README.md` raíz:** se añadió el identificador de seguimiento `?WT.mc_id=academic-105485-koreyst` faltante al enlace
  *Microsoft for Startups*.
- **Activos de imagen de la lección 09** regenerados con el modelo `gpt-image`: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, y
  `images/startup.png` (el par antes/después del ejemplo de edición fue producido vía una llamada real de
  `client.images.edit` con una máscara generada).

### Validado

- Se auditaron los READMEs de las lecciones 01, 03, 05, 12, 14 y 16 — todos actuales (nomenclatura y enlaces correctos de Microsoft Foundry);
  no se requirieron cambios.
- Se realizó una validación completa de markdown en los 41 archivos markdown en el repositorio (excluyendo traducciones)
  para rutas de documentación obsoletas, `/en-us/` locales de Microsoft, nombres de productos/modelos desactualizados,
  identificadores de seguimiento faltantes, y enlaces/imagenes relativas rotas. Sólo se encontró el único
  accionable; todas las demás banderas fueron confirmadas como falsos positivos (enlaces de traducción auto-generados,
  marcadores de posición comentados y URLs estructurales de terceros `/en/`).

## [2026-07-15] — Lección 09 (Aplicaciones de Imágenes) Reescritura para Modelos de Imágenes GPT

### Cambiado

- **Reescribió la lección 09 "Construyendo Aplicaciones de Generación de Imágenes"** alrededor del actual **`gpt-image`**
  familia de modelos (por defecto **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` también GA), reemplazando el
  contenido legado de DALL·E 2/3. Correcciones clave:
  - Los modelos `gpt-image` devuelven la imagen como **base64 (`b64_json`)**, no una URL. Se actualizaron todas las muestras para
    `base64.b64decode(...)` en lugar de descargar un `url` con `requests`.
  - Se actualizó la versión de la API de imagen a `2025-04-01-preview`.
  - Se reemplazó la sección fabricada de "temperatura" (los modelos de imagen no usan `temperature`) y el
    contenido de **variaciones** de imagen exclusivo de DALL·E-2 por una sección de **edición de imagen** (máscara/repintado).
  - Se actualizaron `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, ambos
    cuadernos de asignación (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), y el cuaderno .NET `.dib`.

### Eliminado

- Eliminadas las muestras obsoletas `python/aoai-app-variation.py` y `python/oai-app-variation.py`
  (`images.create_variation` es exclusivo de DALL·E-2 y no está soportado por `gpt-image`).
- Eliminados 4 activos de imagen huérfanos vinculados a la sección eliminada de comparación de temperatura
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Eliminada la dependencia innecesaria `requests` de las muestras de Python y requisitos de la lección.

### Validado

- Se ejecutó `aoai-app.py` de extremo a extremo contra un modelo `gpt-image-1.5` desplegado y se confirmó que el flujo de decodificación/guardado base64
  produce un PNG. Se confirmó que los cuadernos son JSON válido.

## [2026-07-14] — Actualización de modelo predeterminado + Guía del modelo de razonamiento

### Cambiado

- **Modelo de chat predeterminado `gpt-4o-mini` → `gpt-5-mini`** en las muestras ejecutables del plan de estudios,
  documentación y configuración. Esto fue impulsado por el estado del ciclo de vida del modelo: en Microsoft Foundry,
  `gpt-4o-mini` (se retira el 2026-10-01) y toda la familia `gpt-4.1` (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, se retiran el 2026-10-14) están **en desuso**, mientras que la **familia GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) está Generalmente Disponible** (se retira el 2027-02-06). Actualizado:
  - `.env.copy`, `00-course-setup/03-providers.md` (comandos recomendados de implementación y `az cognitiveservices`
    deploy), y los READMEs de las lecciones 04, 06, 07 y 15.
  - Ejemplos en Python en la lección 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) y scripts de la lección 08.
  - Ejemplos en TypeScript / JavaScript en las lecciones 06, 07 y 11, y los cuadernos `.dib` .NET para
    las lecciones 06 y 07.
  - Cuadernos de tareas en las lecciones 04, 06, 07 y 11 (celdas de código), además de `shared/python/api_utils.py`
    ejemplos en docstrings.
- **Guía de parámetros para modelos de razonamiento (nuevo).** `gpt-5-mini` es un modelo de *razonamiento*: **no**
  soporta `temperature`/`top_p`, y usa `max_completion_tokens` (completaciones de chat) /
  `max_output_tokens` (API de respuestas) en lugar de `max_tokens`. En consecuencia:
  - Se eliminaron `temperature`/`top_p`/`max_tokens` de ejemplos que ahora usan por defecto `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, lesson 15 RAG README).
  - Se añadió una nota **"Los modelos de razonamiento no usan `temperature`"** a la lección 06, explicando que
    a los modelos de razonamiento se les dirige con **ingeniería de prompt + controles de razonamiento** en lugar de
    perillas de muestreo, mientras que `temperature`/`top_p` permanecen válidos en modelos no de razonamiento
    (GPT-4.x, Mistral, Llama, Phi, modelos abiertos).
- **`gpt-5-mini` no se usa para el tutorial de fine-tuning (lección 18).** GPT-5 solo soporta
  fine-tuning por refuerzo (RFT); el paseo guiado de la lección 18 para fine-tuning supervisado (SFT) mantiene
  `gpt-4.1-mini`, que soporta SFT/DPO.
- **Las demostraciones de temperatura usan un modelo Llama.** Para seguir enseñando `temperature` (que los modelos de razonamiento
  rechazan), se usa un modelo `Llama-3.3-70B-Instruct` a través del endpoint Foundry Models. Se agregó una nueva
  variable `AZURE_INFERENCE_CHAT_MODEL` a `.env.copy`; los cuadernos de la lección 04/06 `githubmodels` y
  el ejemplo `06` `js-githubmodels` la leen (volviendo a `Llama-3.3-70B-Instruct`) y mantienen sus
  demostraciones `temperature`/`top_p`/`max_tokens`.
- **Ejemplos de JS / .NET actualizados para GPT-5.** Se eliminaron `temperature`/`top_p`/`max_tokens` de GPT-5
  ejemplos (`06` `recipe-app` TypeScript, `06` `.dib` .NET - que también aumenta `MaxOutputTokenCount`
  para que la salida del razonamiento no esté truncada). El ejemplo `06` `js-githubmodels` ahora usa Llama para mantener su
  demostración de temperatura. La `.dib` señala que `Azure.AI.Inference` + un modelo Llama es la forma de
  demostrar `Temperature` en .NET.
- Izquierdo `gpt-4o-mini` / `gpt-5-mini` en el lugar donde permanecen precisos: referencias de codificación de tokens `tiktoken`,
  listas de disponibilidad de catálogo de modelos y modelos de habla de la lección 02 (`gpt-4o-transcribe`).
- Los ejemplos de la lección 20 (Mistral) y 21 (Meta) mantienen `temperature`/`max_tokens` porque están dirigidos a
  modelos Mistral/Llama, que soportan esos parámetros.

## [2026-07-06] — Actualización de Modernización de Contenido

Una actualización amplia para mantener el currículo exacto para 2026: APIs modernas, nombres actuales de productos y
nombres de modelos, guía actualizada de proveedores y nuevas herramientas para la experiencia del desarrollador.

### Agregado

- Sección **Microsoft Agent Framework** en la lección `17-ai-agents` que cubre agentes de chat individuales,
  herramientas/llamadas de función, configuración de Azure OpenAI (Microsoft Foundry) y orquestación
  de flujo de trabajo multi-agente (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** documentado como proveedor offline / en dispositivo (junto con Ollama) en
  `00-course-setup/03-providers.md` y lección `19-slm`.
- **Flujos de trabajo de integración continua**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (impuesto en el módulo mantenido `shared/`,
    asesoría en el resto del currículo), un pase asesor de ESLint y un trabajo de pytest.
  - `.github/workflows/security.yml` — Análisis CodeQL (Python + JavaScript/TypeScript) y
    revisión de dependencias en solicitudes de extracción.
- **Suite de pruebas** bajo `tests/` — 41 pruebas pytest cubriendo el módulo de utilidad compartido.
- **Habilidad de migración Azure OpenAI → Responses API** bajo
  `.github/skills/azure-openai-to-responses/` usada para guiar la migración del API.

### Cambiado

- **Chat Completions API → Responses API** en todos los ejemplos de chat de Python y TypeScript
  (`client.responses.create(...)` → `response.output_text`), incluyendo las lecciones 04, 06, 07, 11,
  15 y 18, además de sus archivos README.
- **GitHub Models → Microsoft Foundry Models** a lo largo del texto, enlaces y ejemplos. GitHub Models
  se retira a finales de julio de 2026; los ejemplos ahora apuntan al catálogo de modelos de Microsoft Foundry y usan
  las variables de entorno `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL`.
- **`.env.copy`, `AGENTS.md`, y la documentación del proveedor** actualizada para reflejar que Azure OpenAI ahora forma parte
  de Microsoft Foundry, y la versión predeterminada de la API se actualizó a `2024-10-21`.
- **Ejemplos en TypeScript** (lecciones 06, 07, 08, 11) migrados del SDK beta obsoleto `@azure/openai`
  al paquete `openai` (las aplicaciones de chat usan la API Responses; la aplicación de búsqueda usa el
  cliente de embeddings).
- **Cuadernos .NET** (`dotnet/*.dib`) estandarizados en `Azure.AI.OpenAI` **2.1.0**: las lecciones 06 y 07
  usan la API `ChatClient`, la lección 08 usa `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), y
  la lección 09 usa `ImageClient` (`GenerateImage`) con `gpt-image-1`, reemplazando las
  antiguas `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` de `1.0.0-beta.9`.
- **Modernización de nombres de productos**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (lecciones 14, 16, 17) y "Bing" → **Microsoft Copilot** (lección 12), donde se referían a los
  productos actuales.
- **DevContainer** (`.devcontainer/`) ahora incluye las extensiones Pylance, Black, Ruff, ESLint, Prettier y Copilot,
  habilita el formato al guardar, e instala `ruff`, `black`, `mypy` y `pytest` para que las comprobaciones de CI
  puedan reproducirse localmente.
- **Generación de imágenes** (lección 09) recomienda `gpt-image-1` para Azure (el catálogo de Azure eliminó
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** actualizado para reflejar el trabajo completado (migración de API, CI,
  DevContainer, pruebas) y hechos actuales (las traducciones se producen automáticamente mediante el
  Traductor Cooperativo de Azure; la API Assistants está reemplazada por la API Responses).

### Corregido

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` ahora devuelve una
  cadena vacía para entradas que sólo contienen espacios en blanco en lugar de generar un error de "demasiado corto" (consistente con el
  caso `None`). Encontrado y cubierto por la nueva suite de pruebas.
- **Ejemplos de imágenes de la lección 09** — corregidos errores reales: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  y una variable que ocultaba el módulo `openai`.
- **Cuaderno RAG de la lección 15** — reparado el setup del cliente, reemplazada la eliminación de `DataFrame.append`
  por `pd.concat`, y modernizado el uso del SDK legado.
- Nombres de modelos obsoletos / retirados (`gpt-3.5-turbo`, `gpt-35-turbo`) reemplazados con `gpt-4o-mini`
  en ejemplos activos; los resultados históricos de fine-tuning en la lección 18 se preservaron y anotaron
  en lugar de reescribir.

### Obsoletos / Notas

- **Ejemplos de Microsoft Foundry Models** que usan `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — las muestras `githubmodels-*` y `js-githubmodels` y las lecciones 19, 20,
  y 21 — permanecen en la API de Inferencia de Modelos, que **no** soporta la API de Respuestas. Estas están
  intencionadamente mantenidas en ese SDK.
- `AzureOpenAI()` se conserva intencionadamente donde todavía es apropiado (embeddings y generación de imágenes),
  ya que esos flujos de trabajo no forman parte de la migración a la API de Respuestas.
- Las referencias a `text-embedding-ada-002` se mantienen cuando un índice incrustado precomputado depende de ellas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->