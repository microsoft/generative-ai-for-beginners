# Registro de cambios

En este archivo se documentan todos los cambios importantes del plan de estudios de IA generativa para principiantes.

El formato se basa en [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Como se trata de un
plan de estudios y no de un paquete de software con versiones, las entradas se agrupan por fecha.

## [2026-12-04] — Actualización de la lección 17 sobre el desarrollo de agentes

### Cambiado

- Se estableció Microsoft Agent Framework como el marco principal de la lección 17, en sustitución de los tutoriales heredados sobre
  executor y proyectos de investigación por Foundry Models, ciclos de vida de agentes administrados,
  permisos de herramientas, observabilidad y un flujo de trabajo para una empresa emergente educativa.
- Se añadieron ejemplos fijados a Python 3.11+ y un equivalente en .NET que usan Entra ID, herramientas tipadas
  y sesiones persistentes; también se actualizaron las instrucciones de configuración compartidas y el texto alternativo de las imágenes.
- Se marcaron las traducciones generadas y los metadatos de las imágenes para regenerarlos mediante el flujo de trabajo;
  los archivos traducidos permanecen sin cambios.

## [2026-11-03] — Migración desde el SDK retirado de Azure AI Inference

### Cambiado

- El `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK beta se
  [retiró el 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Los ejemplos de Microsoft Foundry Models de las lecciones 04, 06, 07, 08, 11 y 21 (`githubmodels-*` y
  `js-githubmodels`) ahora usan el `openai` estable con el endpoint de Foundry `/openai/v1/` :
  `client.responses.create()` para `gpt-5-mini`, y `client.chat.completions.create()` para las
  demostraciones de Llama `temperature` y los modelos Llama de la lección 21. El ejemplo de llamada a herramientas de JS de la lección 11 ahora usa
  elementos de la API Responses `function_call` / `function_call_output` .
- `AZURE_INFERENCE_ENDPOINT` ahora es la URL base del recurso de Foundry
  (`https://<resource-name>.services.ai.azure.com`, sin `/models` sufijo); los ejemplos añaden `/openai/v1/`.
- Se eliminó `azure-ai-inference` del `requirements.txt`, `pyproject.toml`, y del contenedor de desarrollo
  el entorno, y `@azure-rest/ai-inference` / `@azure/core-auth` de los archivos raíz y
  `js-githubmodels` `package.json` . Se elevó la versión mínima de Python a `openai` la API Responses `>=1.66.0` (API Responses).

## [2026-07-16] — Validación de contenido y recursos de imágenes de la lección 09

### Cambiado

- **Lección 10 (aplicaciones de IA de bajo código):** actualizó dos enlaces obsoletos de `docs.microsoft.com/powerapps/...` Dataverse
  a los actuales y `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (verificados como activos).
- **Lección 17 (agentes de IA):** modernizó un ejemplo de modelo anticuado (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) y un nombre de implementación de marcador de posición en el ejemplo de Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Raíz `README.md`:** añadió el identificador de seguimiento que faltaba al `?WT.mc_id=academic-105485-koreyst` enlace de
  *Microsoft for Startups* .
- **Recursos de imágenes de la lección 09** regenerados con el `gpt-image` modelo: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, y
  `images/startup.png` (el par de imágenes de antes y después del ejemplo de edición se produjo mediante una llamada/real
  `client.images.edit` con una máscara generada).

### Validado

- Se auditaron los archivos README de las lecciones 01, 03, 05, 12, 14 y 16: todos tienen (la nomenclatura y los enlaces correctos de Microsoft Foundry
  ; no se requieren cambios.)Se
- ejecutó una validación completa de Markdown en los 41 archivos Markdown del repositorio (sin incluir las traducciones) para detectar
  rutas de documentación obsoletas, `/en-us/` locales de Microsoft y nombres de productos y/modelos desactualizados, identificadores de seguimiento
  faltantes y enlaces relativos e/imágenes rotos. Solo el único *identificador de seguimiento de Microsoft for Startups* faltante requería una acción; todos los demás avisos se confirmaron como falsos positivos
  : enlaces de traducciones generados automáticamente, (marcadores de posición comentados y URL estructurales de terceros
  y URL estructurales de terceros `/en/` URL estructurales).

## [2026-07-15] — Lección 09 (Aplicaciones de imágenes) Reescritura para modelos GPT Image

### Cambiado

- **Se reescribió la lección 09, «Creación de aplicaciones de generación de imágenes"** con la familia de modelos **`gpt-image`**
  actual (predeterminada **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` también de disponibilidad general), reemplazando el contenido heredado de
  DALL·E 2/y 3. Correcciones principales:
  - `gpt-image` los modelos devuelven la imagen como **base64 (`b64_json`)**, . Se actualizaron todos los ejemplos para usar
    `base64.b64decode(...)` en lugar de descargar una `url` con `requests`.
  - Se actualizó la versión de la API de imágenes a `2025-04-01-preview`.
  - Se reemplazó la sección inventada «temperatura» (los modelos de imagen no aceptan `temperature`) y el contenido de
    variaciones de imagen exclusivas de **DALL·E 2** por una sección sobre **edición de imágenes** (con máscara/e inpainting) .
  - Se actualizaron `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, ambos
    cuadernos de tareas (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)y el cuaderno de .NET `.dib` .

### Eliminado

- Se eliminaron los ejemplos obsoletos `python/aoai-app-variation.py` y los `python/oai-app-variation.py` ejemplos
  (`images.create_variation` son exclusivos de DALL·E 2 y no son compatibles con `gpt-image`).
- Se eliminaron 4 recursos de imágenes huérfanos vinculados a la sección de comparación de temperatura retirada
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Se eliminó la dependencia `requests` innecesaria de los ejemplos de Python y los requisitos de la lección.

### Validado

- Se ejecutó una prueba `aoai-app.py` de extremo a extremo con un modelo `gpt-image-1.5` implementado y se confirmó que el flujo de decodificación y
  guardado/de base64 produce un PNG. Se confirmó que los cuadernos son JSON válidos.

## [2026-07-14] — Actualización del modelo predeterminado y orientación sobre modelos de razonamiento

### Cambiado

- **Modelo de chat predeterminado `gpt-4o-mini` → `gpt-5-mini`** en los ejemplos ejecutables del plan de estudios,
  la documentación y la configuración. El cambio se debe al estado del ciclo de vida de los modelos: en Microsoft Foundry,
  `gpt-4o-mini` (se retira el 2026-10-01) y toda la `gpt-4.1` familia (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, se retiran el 2026-10-14) y están **en proceso de retirada**, mientras que la **familia GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) está disponible con carácter general** (se retira el 2027-02-06). Se actualizaron:
  - `.env.copy`, `00-course-setup/03-providers.md` (la implementación recomendada y los `az cognitiveservices`
    comandos de implementación), además de los archivos README de las lecciones 04, 06, 07 y 15.
  - Ejemplos de Python de la lección 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) y scripts de la lección 08.
  - TypeScript / Ejemplos de JavaScript de las lecciones 06, 07 y 11, y los `.dib` cuadernos de .NET de las
    lecciones 06 y 07.
  - Cuadernos de tareas de las lecciones 04, 06, 07 y 11 (celdas de código), además de los `shared/python/api_utils.py`
    ejemplos de docstrings.
- **Orientación sobre los parámetros de los modelos de razonamiento (nuevo).** `gpt-5-mini` es un modelo de *razonamiento* : no **admite**
  y usa `temperature`/`top_p`en su lugar `max_completion_tokens` (completions de chat) /
  `max_output_tokens` (la API Responses) en vez de `max_tokens`. Por consiguiente:
  - Se eliminó `temperature`/`top_p`/`max_tokens` de los ejemplos que ahora usan de forma predeterminada `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, y del archivo README de RAG de la lección 15).
  - Se añadió una nota sobre **"Los modelos de razonamiento no usan `temperature`"** a la lección 06, donde se explica que
    los modelos de razonamiento se guían mediante **ingeniería de prompts + controles de razonamiento** en lugar de
    parámetros de muestreo, que siguen siendo válidos en modelos que no son de razonamiento `temperature`/`top_p` siguen siendo válidos en modelos que no son de razonamiento
    (GPT-4.x, Mistral, Llama, Phi y modelos abiertos).
- **`gpt-5-mini` no se usa para el tutorial de ajuste fino (lección 18).** GPT-5 solo admite
  ajuste fino por refuerzo (RFT); el tutorial de ajuste fino supervisado de la lección 18 (SFT) conserva
  `gpt-4.1-mini`, que admite SFT/DPO.
- **Las demostraciones de temperatura usan un modelo Llama.** Para seguir enseñando `temperature` (qué modelos de razonamiento
  rechazan), se usa un modelo `Llama-3.3-70B-Instruct` mediante el endpoint de Foundry Models. Se añadió una nueva
  `AZURE_INFERENCE_CHAT_MODEL` variable a `.env.copy`; los cuadernos de la lección 04 y/06 `githubmodels` el ejemplo
  de la `06` `js-githubmodels` la leen (como alternativa, usan `Llama-3.3-70B-Instruct`) y mantienen sus
  `temperature`/`top_p`/`max_tokens` demostraciones.
- **JS / Se actualizaron los ejemplos de .NET para GPT-5.** Se eliminó `temperature`/`top_p`/`max_tokens` de los ejemplos de GPT-5
  de TypeScript y (`06` `recipe-app` TypeScript, `06` `.dib` .NET, lo que también aumenta `MaxOutputTokenCount`
  para que la salida de razonamiento no se trunque). El `06` `js-githubmodels` ejemplo ahora usa Llama para conservar su
  demostración de temperatura. Las `.dib` notas indican que `Azure.AI.Inference` + un modelo Llama es la forma de
  demostrar `Temperature` en .NET.
- Se dejaron `gpt-4o-mini` / `gpt-5-mini` donde siguen siendo precisos: `tiktoken` referencias a la codificación de tokens
  , listas de disponibilidad del catálogo de modelos y modelos de voz de la lección 02 (`gpt-4o-transcribe`).
- Los ejemplos de la lección 20 con (Mistral) y de la lección 21 con (Meta) conservan `temperature`/`max_tokens` porque están dirigidos a modelos
  Mistral/y Llama, que admiten esos parámetros.

## [2026-07-06] — Actualización de modernización del contenido

Una amplia actualización para mantener el plan de estudios al día en 2026: API modernas, nombres actuales de productos y
modelos, orientación actualizada sobre proveedores y nuevas herramientas para la experiencia de desarrollo.

### Añadido

- **Microsoft Agent Framework** sección en la lección `17-ai-agents` sobre agentes de chat individuales,
  herramientas/llamadas a funciones, Azure OpenAI, (Microsoft Foundry) configuración y orquestación de flujos de trabajo
  multiagente (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** documentado como proveedor sin conexión / en el dispositivo (junto con Ollama) en
  `00-course-setup/03-providers.md` y la lección `19-slm`.
- **Flujos de trabajo de integración continua**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (aplicados al módulo mantenido `shared/`
    como recomendación para el resto del plan de estudios), además de una ejecución recomendada de ESLint y un trabajo de pytest.
  - `.github/workflows/security.yml` — Análisis de CodeQL (Python + JavaScript/TypeScript) y
    revisión de dependencias en solicitudes de incorporación de cambios.
- **Conjunto de pruebas** con `tests/` — 41 pruebas de pytest que cubren el módulo de utilidades compartidas.
- **Habilidad de migración de Azure OpenAI → API Responses** con
  `.github/skills/azure-openai-to-responses/` usada para guiar la migración de la API.

### Cambiado

- **API Chat Completions → API Responses** en todos los ejemplos de chat de Python y TypeScript
  (`client.responses.create(...)` → `response.output_text`), incluidas las lecciones 04, 06, 07 y 11,
  15 y 18, además de sus archivos README.
- **GitHub Models → Microsoft Foundry Models** en todo el texto, los enlaces y los ejemplos. GitHub Models
  se retirará a finales de julio de 2026; los ejemplos ahora apuntan al catálogo de modelos de Microsoft Foundry y usan
  las `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` variables de entorno.
- **`.env.copy`, `AGENTS.md`, y la documentación del proveedor** se actualizó para reflejar que Azure OpenAI ahora forma parte
  de Microsoft Foundry, y que la versión predeterminada de la API se actualizó a `2024-10-21`.
- **Ejemplos de TypeScript** (lecciones 06, 07, 08, 11) se migraron fuera del SDK beta obsoleto `@azure/openai`
  al `openai` paquete (las aplicaciones de chat usan la API de Responses; la aplicación de búsqueda usa el
  cliente de embeddings).
- **.Cuadernos de .NET** (`dotnet/*.dib`) se estandarizaron en `Azure.AI.OpenAI` **2.1.0**: las lecciones 06 y 07
  usan la `ChatClient` API, la lección 08 usa `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)y
  la lección 09 usa `ImageClient` (`GenerateImage`) con `gpt-image-1`, reemplazando la versión heredada
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` de `1.0.0-beta.9`.
- **Modernización de nombres de productos**: "Azure AI Studio» / «Azure AI Foundry» → **Microsoft Foundry**
  (las lecciones 14, 16, 17) y «Bing» → **Microsoft Copilot** (la lección 12), cuando se referían a los
  productos actuales.
- **DevContainer** (`.devcontainer/`) ahora incluye Pylance, Black, Ruff, ESLint, Prettier y Copilot
  extensiones, activa el formato al guardar e instala `ruff`, `black`, `mypy`, y `pytest` para que las comprobaciones de CI
  se puedan reproducir localmente.
- **Generación de imágenes** (la lección 09) recomienda `gpt-image-1` para Azure (el catálogo de Azure ya no incluye
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** actualizado para reflejar el trabajo completado (migración de API, CI,
  DevContainer, pruebas) y datos actuales (las traducciones se generan automáticamente mediante
  Azure Co-op Translator; la API de Assistants queda sustituida por la API de Responses).

### Correcciones

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` ahora devuelve una
  cadena vacía para entradas que solo contienen espacios en blanco, en lugar de generar un error de «demasiado corto» (coherente con el
  `None` caso). Detectado y cubierto por la nueva suite de pruebas.
- **Ejemplos de imágenes de la lección 09** — se corrigieron errores reales: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  y una variable que ocultaba el `openai` módulo.
- **Cuaderno RAG de la lección 15** — se reparó la configuración del cliente, se sustituyó el `DataFrame.append`
  por `pd.concat`, y se modernizó el uso del SDK heredado.
- Obsoletos / nombres de modelos retirados (`gpt-3.5-turbo`, `gpt-35-turbo`) se reemplazaron por `gpt-4o-mini`
  en los ejemplos activos; los resultados históricos de ajuste fino de la lección 18 se conservaron y anotaron
  en lugar de reescribirse.

### Obsoletas / Notas

- **Ejemplos de Microsoft Foundry Models** que usan el `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — los `githubmodels-*` y `js-githubmodels` ejemplos y las lecciones 19, 20,
  y 21 — siguen usando la API de Model Inference, que no **es compatible con la** API de Responses. Estos se
  dejaron intencionalmente en ese SDK.
- `AzureOpenAI()` se conserva intencionalmente cuando sigue siendo adecuado (embeddings y generación de imágenes),
  ya que esos flujos de trabajo no forman parte de la migración a la API de Responses.
- `text-embedding-ada-002` las referencias se conservan cuando un índice de embeddings precalculado depende de ellas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->