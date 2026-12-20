# Elegir y configurar un proveedor de LLM 🔑

Las tareas **también pueden** configurarse para funcionar con uno o varios despliegues de modelos de lenguaje de gran tamaño (LLM) a través de un proveedor de servicios compatible, como OpenAI, Azure o Hugging Face. Estos ofrecen un _punto de conexión alojado_ (API) al que podemos acceder mediante programación con las credenciales adecuadas (clave de API o token). En este curso, analizamos estos proveedores:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) con diversos modelos, incluida la serie GPT principal.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) para modelos de OpenAI con énfasis en la preparación empresarial
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) para modelos de OpenAI, Meta, Mistral, Cohere, Microsoft y otros, con autenticación de Microsoft Entra ID o mediante una clave de API de recurso, según lo admita el punto de conexión
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) para modelos de código abierto y servidores de inferencia
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) o [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) para inferencia en el dispositivo después de las descargas iniciales, con comprobaciones de compatibilidad independientes para el/entorno de ejecución del modelo

**Para estos ejercicios, tendrás que usar tus propias cuentas**. Las tareas son opcionales, así que puedes elegir configurar uno, todos o ninguno de los proveedores según tus intereses. Aquí tienes algunas indicaciones para registrarte:

| Registro | Costo | Clave de API | Área de juegos | Comentarios |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Precios](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Basado en proyectos](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Sin código, web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Hay varios modelos disponibles |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Precios](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Inicio rápido del SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Inicio rápido de Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Hay que solicitar el acceso con antelación](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Precios](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Configuración del proyecto](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Área de juegos de Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Se requiere una suscripción a Azure; consulta los cargos de la/herramienta por modelo, los requisitos para acceder a la prueba y las cuotas |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Precios](https://huggingface.co/pricing) | [Tokens de acceso](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat ofrece una selección limitada de modelos](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Se ejecuta en tu dispositivo; requiere/almacenamiento de hardware | No se requiere | [CLI local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Versión preliminar; inferencia sin conexión tras las descargas, sin equivalencia con la API en la nube |
| | | | | |

Sigue las instrucciones a continuación para _configurar_ este repositorio para usarlo con distintos proveedores. Las tareas que requieren un proveedor específico tendrán una de estas etiquetas en el nombre de archivo:

- `aoai` - requiere un punto de conexión y una clave de Azure OpenAI
- `oai` - requiere un punto de conexión y una clave de OpenAI
- `hf` - requiere un token de Hugging Face
- `githubmodels` - prefijo de nombre de archivo heredado; estos ejemplos usan Microsoft Foundry Models. La mayoría requiere una clave; el script de receta independiente de Python de la lección 06 también admite Entra ID.

Puedes configurar uno, ninguno o todos los proveedores. Las tareas relacionadas simplemente darán error si faltan las credenciales.

## Revisión del ciclo de vida del modelo

Antes de implementar, comprueba que el modelo elegido seguirá disponible durante el tiempo que lo necesites. **La obsolescencia** puede impedir que nuevos estudiantes implementen un modelo, aunque los despliegues existentes sigan funcionando; la **retirada** detiene la inferencia. Esta revisión se realizó el **11 de diciembre de 2026** para un período de aprendizaje que termina el **11 de junio de 2027**.

Las opciones que se indican a continuación se basan en la información publicada actualmente, no en una promesa de que los proveedores no anunciarán novedades. Azure y OpenAI directo tienen calendarios distintos. Comprueba la **versión**, del servicio de hospedaje, la región y el tipo de despliegue (la forma en que Azure ofrece y factura tu modelo), en lugar de basarte únicamente en el nombre del modelo.

| Ruta de ejemplo | Opción o limitación existente | Resultado de la revisión |
| --- | --- | --- |
| Azure/Foundry text, Responses API | `gpt-6-luna`, versión `2026-09-22` | **Admite el período del ciclo de vida de la política normal; se superaron las comprobaciones de texto en vivo acotadas.** Su lanzamiento GA verificado el **22 de septiembre de 2026** más la política de doce meses de Azure establecen un **límite de obsolescencia derivado de la política: 22 de septiembre de 2027**. Por separado, la retirada programada es el **11 de marzo de 2028**, confirmado por el calendario y la API de Models. Ambas fechas son posteriores al límite de revisión; las fechas del ciclo de vida no validan un laboratorio completo. Consulta el alcance de las pruebas rápidas a continuación. |
| Ejercicios de temperatura, lecciones 04/06 | `gpt-6-luna` a través de Chat Completions | Establece `reasoning_effort="none"` y usa `max_completion_tokens`. Los controles de muestreo siguen formando parte del ejercicio; esto no es una regla general para todos los modelos de razonamiento. |
| OpenAI directo, texto, Responses API | `gpt-6-luna` | Activo, sin cierre anunciado en el calendario consultado; esto por sí solo **no certifica seis meses sin obsolescencia**. OpenAI directo `gpt-5-mini` se cerrará el **11 de diciembre de 2026**, a diferencia del calendario de Azure. |
| Incorporaciones de Azure, incluida la lección 20 | `text-embedding-3-small`, versión `1` | Actualmente GA; retirada programada para el **9 de febrero de 2028** respalda el período de inferencia para las suscripciones que lo implementen mientras cumplan los requisitos. **No se ha verificado que esté disponible para nuevas suscripciones durante todo el período de aprendizaje.** Una fecha de retirada posterior no amplía el acceso para nuevos clientes. Usa un único despliegue y dimensiones coincidentes para documentos y consultas; vuelve a crear todos los vectores almacenados y los índices al cambiar de modelo. |
| Generación de imágenes, lección 09 | Python/TypeScript: `gpt-image-2.5-flare` a través de la API Images v1 | **Bloqueado para el período estricto del ciclo de vida; solo se admite la migración sin conexión.** El calendario de Azure indica la versión `2026-09-09` y la retirada **el 9 de septiembre de 2027**, mientras que la referencia de la API indica la instantánea `2026-09-08`; no son equivalentes. No se encontró ninguna entrada de Flare en el catálogo regional del recurso consultado. OpenAI directo indica la instantánea `gpt-image-2.5-flare-2026-09-08` sin cierre anunciado, pero los modelos de imagen solo tienen un preaviso mínimo de retirada de tres meses. La ruta del SDK de .NET sigue sin validarse. |
| Entrenamiento SFT, lección 18 | Ejercicio `gpt-4.1-mini` existente | **Bloqueado.** El ajuste fino de autoservicio de OpenAI directo cierra el **15 de diciembre de 2026**. Azure indica que la retirada del entrenamiento no será antes del **14 de abril de 2027** (para los clientes existentes) y la retirada del despliegue ajustado está prevista para el **14 de octubre de 2027**; son garantías distintas. Un modelo solo de inferencia no sustituye a uno SFT. |
| Generación de Mistral, lección 20 | Ejercicios existentes con Mistral Small/y Large | **Bloqueado.** `mistral-small-2503` está obsoleto y se retirará el **15 de febrero de 2027**. `Mistral-Large-3` es una versión preliminar sin fecha de retirada publicada. El reemplazo Small sugerido usa recursos informáticos administrados y no es un reemplazo directo verificado. |
| Inferencia hospedada de Meta, lección 21 | Ofertas existentes de Llama 3.3/4 | **Bloqueado.** Estas ofertas hospedadas se retirarán el **3 de febrero de 2027**. Reemplazar Meta por otro editor cambiaría el objetivo de la lección. |
| Otros ejemplos de catálogos hospedados | Familia Phi-4; incorporaciones de Cohere v3 | **No son alternativas para este período.** Las ofertas hospedadas de Phi-4 se retirarán el **17 de enero de 2027**; Las ofertas de incorporación de Cohere v3 se retirarán el **15 de febrero de 2027**. Estas fechas no se aplican a los pesos descargados localmente. |
| Modelos descargados/tokenizadores, lección 19 y partes locales de la 20/21 | Pesos locales y archivos de tokenizador | La retirada de una oferta hospedada no **retira** estas descargas. Verifica por separado la licencia, el hardware y el entorno de ejecución local; aquí no se certifica que las descargas sigan estando disponibles. |
| Diagnóstico de Foundry Local, lección 19 | CLI `0.14.0`, en caché `Phi-4-mini-instruct-generic-cpu:5` | La CLI y las solicitudes de texto del SDK de OpenAI devolvieron respuestas no vacías. **La aprobación de compatibilidad durante seis meses sigue bloqueada:** la CLI/La API REST es una versión preliminar y su documentación permite cambios incompatibles sin previo aviso. Esto demuestra que la ruta de texto funciona hoy, no que exista una garantía del ciclo de vida ni que se haya validado la lección completa. |

A modo de comparación, Azure `gpt-5-mini` versión `2025-08-07` actualmente está en GA, con
la retirada de inferencia programada para el **13 de julio de 2027**. Esa fecha queda fuera del límite de revisión,
pero no establece cuándo comienza la obsolescencia para nuevos clientes. OpenAI directo
anunció la obsolescencia de `gpt-5-mini` / `gpt-5-mini-2025-08-07` el **11 de junio de 2026**
y fija su cierre para el **11 de diciembre de 2026**. No se puede sustituir un calendario
por el otro. Los modelos de uso general activos de OpenAI tienen un preaviso mínimo de retirada de seis meses, sujeto a excepciones por cumplimiento
de seguridad; esto no es una promesa/de que no se anunciará la obsolescencia.
La comprobación inicial de solo lectura no encontró despliegues de modelos. Tras obtener una aprobación independiente,

se superaron 7 solicitudes de texto y 4 de incorporación
**en comprobaciones en vivo acotadas que usaron despliegues temporales de** Azure
y `gpt-6-luna` . Se `text-embedding-3-small` prueba rápida **es una** prueba pequeña y limitada en el tiempo de comportamientos seleccionados, no una ejecución completa de la lección. Ambos
despliegues temporales se eliminaron después de las pruebas.
Estas comprobaciones probaron la receta sin clave de la lección 06, algunos auxiliares de la lección 04, la comparación de incorporaciones de la lección 08 y pequeñas pruebas de la API de

funciones de chat.
No/validan
todas las rutas de un ejemplo, cuadernos completos, ejemplos de TypeScript **ni el curso completo. Las comprobaciones de los auxiliares de los cuadernos usaron un cliente de Entra ID** proporcionado por el ejecutor de pruebas, no las celdas de configuración basadas en claves. Las configuraciones basadas en claves
siguen siendo incompatibles con los recursos donde las claves de API están deshabilitadas, a menos que se
adapten por separado. Mantén privados los datos reales de cuentas, recursos y puntos de conexión al compartir
los
resultados.
Usa conjuntamente el

calendario de retirada de Foundry [la política del ciclo de vida](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [, y las](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)obsolescencias de OpenAI directo [. La política estándar de Azure inicia la obsolescencia a los 12 meses y la retirada a los 18 meses, con excepciones específicas por editor. No calcules una fecha exacta de obsolescencia a partir de la cadena de versión del modelo ni supongas que una fecha de retirada extendida amplía el acceso para nuevos clientes.](https://developers.openai.com/api/docs/deprecations) Para Azure Luna, el

anuncio oficial de lanzamiento GA [establece](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) el 22 de septiembre de 2026 **independientemente de la cadena de versión. Si se le suman los doce meses de la política, se obtiene el** 22 de septiembre de 2027 **Este es un límite derivado de la política, no una fecha de obsolescencia específica del modelo publicada por separado. Mantén aparte la fecha de retirada programada del**. 11 de marzo de 2028 **. Los compromisos de la política normal son evidencia suficiente para planificar esta revisión; no eliminan los límites de capacidad regional ni las retiradas excepcionales por motivos de seguridad.** Azure define a un cliente existente en el nivel de

suscripción y versión exacta del modelo **: la suscripción debe haber implementado esa versión previamente. Una nueva suscripción en el mismo inquilino no hereda el acceso. Esto es importante para las incorporaciones: implementar la versión actualmente habilitada permite seguir usándola hasta su retirada programada, pero no establece cuándo podrá implementarla por primera vez la nueva suscripción de un futuro estudiante.** Comprueba tu despliegue

• **Inspecciona**: y el SKU de cada uno mediante la `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` API de Models `deprecationDate` . La [asignación de la API en la política completa del ciclo de vida](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst)define explícitamente [como GA,](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) como obsoleto pero aún disponible para los clientes existentes, y `GenerallyAvailable` como retirado. Lee conjuntamente el estado y las fechas: `Deprecating` es el límite de retirada de la inferencia, no el inicio de la obsolescencia para nuevos clientes. Compáralo con el calendario actual y distingue las fechas publicadas, los límites derivados de la política y las fechas aún sin resolver. `Deprecated` Comprueba la solicitud `deprecation.inference` Confirma la compatibilidad con Responses
• **y con los parámetros de razonamiento y muestreo**: , y consulta las [instrucciones de migración de GPT-6](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [. Nuestros ejemplos breves, con límite de tokens, desactivan el razonamiento para que el presupuesto reducido pueda producir texto visible. No sustituyas](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)por [Prueba un ejemplo pequeño](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra)Comprueba indicaciones representativas, llamadas a funciones, incorporaciones y resultados de imágenes en tu propio despliegue antes de ejecutar una lección completa. Las pruebas de sintaxis local o de solicitudes simuladas no pueden demostrar la disponibilidad del servicio, la calidad de las respuestas ni el costo. La `max_tokens` ficha del modelo GPT-6 Luna `max_output_tokens`.
• **lo describe como una opción rentable; comprueba los precios y las cuotas reales de tu proveedor.**: Mantén privada la configuración [Guarda las claves y los puntos de conexión reales solo en tu archivo ignorado](https://developers.openai.com/api/docs/models/gpt-6-luna) . Usa marcadores de posición en el código fuente, las capturas de pantalla y las salidas de los cuadernos. Vuelve a comprobar las fechas del ciclo de vida antes de cada ejecución del curso y sigue los avisos del proveedor.
• **Crear**: archivo `.env`Coloca las claves y los puntos de conexión reales únicamente en el archivo ignorado

## Crea `.env` archivo

Suponemos que ya has leído las instrucciones anteriores, te has registrado con el proveedor correspondiente y has obtenido las credenciales de autenticación necesarias (API_KEY o el token). En el caso de Azure OpenAI, suponemos que también tienes una implementación válida de Azure OpenAI Service (punto de conexión) con al menos un modelo GPT implementado para completar chats.

El siguiente paso es configurar las **variables de entorno locales** de la siguiente manera:

1. Busca en la carpeta raíz un `.env.copy` archivo que debería tener un contenido como este:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Copia ese archivo como `.env` con el siguiente comando. Este archivo está _excluido por git_, para mantener las claves secretas a salvo.

   ```bash
   cp .env.copy .env
   ```

3. Rellena los valores (sustituye los marcadores de posición del lado derecho de `=`) como se describe en la siguiente sección.

4. (Opción) Si usas GitHub Codespaces, tienes la opción de guardar las variables de entorno como _secretos de Codespaces_ asociados a este repositorio. En ese caso, no necesitarás configurar un archivo .env local. **Sin embargo, ten en cuenta que esta opción solo funciona si usas GitHub Codespaces.** Si usas Docker Desktop, tendrás que configurar el archivo .env igualmente.

## Completa el archivo `.env` archivo

Echemos un vistazo rápido a los nombres de las variables para entender qué representan:

| Variable  | Descripción  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Este es el token de acceso de usuario que configuraste en tu perfil |
| OPENAI_API_KEY | Esta es la clave de autorización para usar el servicio en puntos de conexión que no sean Azure OpenAI |
| OPENAI_IMAGE_MODEL | Anulación opcional de la instantánea de imagen para el script de OpenAI directo; revisa su ciclo de vida por separado del de Azure |
| AZURE_OPENAI_API_KEY | Esta es la clave de autorización para usar ese servicio |
| AZURE_OPENAI_ENDPOINT | Este es el punto de conexión implementado para un recurso de Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Este es el punto de conexión de implementación del modelo de _generación de texto_ Este es el punto de conexión de implementación del modelo de |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | incrustaciones de texto _Este es el punto de conexión de implementación del modelo de_ Este es el punto de conexión de implementación del modelo de |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | imagen independiente _generación de imágenes_ nombre de implementación que usa la lección 09 |
| AZURE_INFERENCE_ENDPOINT | Este es el punto de conexión base de tu recurso de Microsoft Foundry (p. ej. `https://<resource-name>.services.ai.azure.com`), usado para Microsoft Foundry Models. Los ejemplos añaden `/openai/v1/` a este punto de conexión |
| AZURE_INFERENCE_CREDENTIAL | Clave API del recurso para los ejemplos de Microsoft Foundry que usan claves, solo cuando esté permitido |
| AZURE_INFERENCE_AUTH | Solo el ejemplo independiente de Python de la lección 06 lee esta opción opcional: `key` (predeterminado) o `entra`. No modifica otros cuadernos ni aplicaciones. |
| AZURE_INFERENCE_CHAT_MODEL | Nombre de implementación para los ejercicios de temperatura y el script de recetas independiente de la lección 06 que usa `gpt-6-luna` con el razonamiento desactivado |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Nombre de implementación para las incrustaciones de la lección 20; usa el mismo modelo para documentos y consultas |
| | |

Nota: Las variables de implementación de Azure OpenAI mantienen separados los modelos de texto, incrustaciones e imágenes. Sigue las instrucciones de asignación de modelos y ciclo de vida correspondientes al configurarlas; una implementación de texto no puede generar imágenes.

## Configurar Azure OpenAI: desde el portal

> **Nota:** Azure OpenAI Service ahora forma parte de [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Los recursos y las implementaciones siguen apareciendo en Azure Portal, pero la gestión diaria de modelos (implementaciones, entorno de pruebas y supervisión) ahora se realiza en el portal de Foundry, en lugar del antiguo «Azure OpenAI Studio» independiente.

Los valores de clave y punto de conexión de Azure OpenAI se encuentran en [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) así que empecemos por ahí.

1. Ve a [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Haz clic en la opción **Claves y punto de conexión** de la barra lateral (del menú de la izquierda).
1. Haz clic en **Mostrar claves** ; deberían aparecer los siguientes valores: KEY 1, KEY 2 y Endpoint.
1. Usa el valor KEY 1 para AZURE_OPENAI_API_KEY
1. Usa el valor Endpoint para AZURE_OPENAI_ENDPOINT

A continuación, necesitamos los puntos de conexión de los modelos específicos que hemos implementado.

1. Haz clic en la opción **Implementaciones de modelos** de la barra lateral (del menú de la izquierda) del recurso de Azure OpenAI.
1. En la página de destino, haz clic en **Ir al portal de Microsoft Foundry** (o **Administrar implementaciones**, según el tipo de recurso)

Esto te llevará al portal de Microsoft Foundry, donde encontraremos los demás valores descritos a continuación.

## Configurar Azure OpenAI: desde el portal de Microsoft Foundry

1. Ve al [portal de Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **desde tu recurso** como se describió anteriormente.
1. Haz clic en la pestaña **Implementaciones** de la barra lateral (izquierda) para ver los modelos implementados actualmente.
1. Si el modelo que quieres no está implementado, usa **Implementar modelo** para implementarlo desde el [catálogo de modelos](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Necesitarás un modelo de _generación de texto_ ; usa **gpt-6-luna**, versión **2026-09-22**, después de completar las comprobaciones del ciclo de vida indicadas anteriormente.
1. Necesitarás un modelo de _incrustaciones de texto_ ; recomendamos **text-embedding-3-small**

Ahora actualiza las variables de entorno para que reflejen el _nombre de implementación_ que se usó. Por lo general, será el mismo que el nombre del modelo, a menos que lo hayas cambiado explícitamente. Por ejemplo, podrías tener:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**No olvides guardar el archivo .env cuando termines**. Ahora puedes salir del archivo y volver a las instrucciones para ejecutar el cuaderno.

## Configurar OpenAI: desde el perfil

Puedes encontrar tu clave de API de OpenAI en tu [cuenta de OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Si no tienes una, puedes crear una cuenta y generar una clave de API. Una vez que tengas la clave, puedes usarla para completar la variable `OPENAI_API_KEY` en el `.env` archivo.

## Configurar Hugging Face: desde el perfil

Puedes encontrar tu token de Hugging Face en tu perfil, en [Tokens de acceso](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). No los publiques ni los compartas. En su lugar, crea un token nuevo para este proyecto y cópialo en el `.env` archivo, en la variable `HUGGING_FACE_API_KEY` . _Nota:_ Técnicamente, no es una clave de API, sino que se usa para la autenticación; mantenemos esta convención de nombres por coherencia.

## Configurar Microsoft Foundry Models: desde el portal

> **Nota:** Microsoft Foundry Models ofrece un catálogo de modelos de varios proveedores. El uso no es necesariamente gratuito: comprueba la facturación de la suscripción, los precios de los modelos y las cuotas. Los ejemplos existentes del curso usan el SDK estándar de OpenAI a través del punto de conexión de un recurso. `/openai/v1/` punto de conexión.

1. Ve a [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) y crea (o abre) un proyecto de Foundry.
1. Explora el [catálogo de modelos](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) e implementa `gpt-6-luna` la versión `2026-09-22` en una región y un tipo de implementación compatibles.
1. Copia la **URL base del recurso** de `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, sin incluir `/models` ni `/api/projects/...`.
1. Para un ejemplo que use una clave, obtén la clave del recurso solo si tu organización permite la autenticación local con/claves y configura `AZURE_INFERENCE_CREDENTIAL`. Si las claves están deshabilitadas, usa el ejemplo sin clave de abajo en lugar de cambiar la configuración de seguridad del recurso. Los ejemplos añaden `/openai/v1/`; cada modelo necesita su propia implementación y una comprobación de compatibilidad.

### Lección 06: generación de texto sin clave

El [ejemplo de recetas independiente](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
admite **Microsoft Entra ID**, que usa tu identidad con la sesión iniciada en lugar de una clave de modelo
almacenada. Así se mantiene intacto el ejercicio de recetas en un recurso donde las claves están
deshabilitadas. Otros `githubmodels-*` ejemplos siguen necesitando las claves documentadas;
este parámetro no los migra de forma silenciosa.

Usa una identidad con permiso para invocar el modelo, como **Cognitive Services
OpenAI User** en el ámbito de recurso adecuado, y sigue el
[ejemplo de solicitud sin clave](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Inicia sesión con `az login` si es necesario y selecciona tu suscripción. Un administrador
debe resolver cualquier falta de acceso; este ejemplo no crea roles, recursos ni
implementaciones.

En el archivo del repositorio excluido `.env`, configura:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

El primer valor selecciona la autenticación. El segundo es la dirección del recurso, no
la dirección del proyecto. El tercero es el nombre de una implementación **existente**, que puede diferir
del nombre del modelo en el catálogo. `AZURE_INFERENCE_CREDENTIAL` se ignora en el modo Entra.

Crea el entorno de Python independiente de la lección 06, descrito en la guía de configuración local,
y ejecuta estos comandos desde la raíz del repositorio:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

El ejemplo usa `AzureCliCredential` y un proveedor de tokens renovables para el ámbito
`https://cognitiveservices.azure.com/.default` . Realiza una solicitud de Responses facturable con un presupuesto de salida limitado. Mantén la configuración predeterminada con clave cuando
uses una configuración de claves existente y permitida. Las opciones de autenticación no válidas generan un error
explícito en lugar de recurrir a otra identidad.
Lección 17: configuración de agentes sin clave

### Lección 17

[usa el](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) punto de conexión del proyecto **y no la URL base del recurso anterior. Requiere Python 3.12 o posterior,
el SDK de .NET 8**, o (una implementación de modelo y una identidad de Entra con el rol
Foundry User)asignado **anteriormente** Azure AI User
(en el **ámbito adecuado. La creación de recursos e**) implementaciones
requiere permisos adicionales./Sigue la
guía de inicio rápido de recursos de Foundry [Ejecuta](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

, selecciona tu suscripción y copia el `az login`de la lección 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) en ese directorio de la lección: `.env` Instala las dependencias fijadas de la lección en lugar de añadir Agent Framework al entorno de todo el

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

curso. Los ejemplos usan
en Python y `AzureCliCredential` en .NET. Para las aplicaciones implementadas, configura explícitamente una identidad
`DefaultAzureCredential` administrada. No se necesita una clave de API del modelo ni credenciales de GitHub.
Sin conexión

## Proveedores locales / La inferencia en el dispositivo significa que el modelo procesa la solicitud en tu ordenador, en lugar de enviarla a un recurso en la nube. Esto puede ser útil para explorar modelos de lenguaje pequeños, pero instalar un entorno de ejecución local no hace que todas las tareas del curso sean compatibles con él.

Empieza con el
diagnóstico de texto de la lección 19
en tu equipo nativo. Foundry Local necesita acceso a Internet para descargar inicialmente los modelos y proveedores de ejecución. Su
CLI

y la [API REST](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
siguen en versión preliminar; no se ha establecido un periodo de soporte de seis meses.
Objetivo del curso [Estado de Foundry Local en esta revisión](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
Generación de texto básica y una solicitud sencilla [El diagnóstico de texto Phi en caché se ejecutó correctamente mediante CLI y OpenAI Chat Completions; solo es una opción preliminar y opcional.](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
Comparaciones de temperatura en las lecciones 04

| Una única respuesta local no constituye un ejercicio comparativo ni una validación de la calidad del modelo. La ruta de muestreo GPT-6 en la nube sigue siendo independiente. | Incrustaciones y RAG en las lecciones 07 |
| --- | --- |
| No se ha validado localmente. Comprueba un modelo de incrustaciones real y vuelve a generar todos los vectores almacenados; la compatibilidad con generación de texto no es suficiente. | Generación de imágenes |
| y edición en la lección 09/06 | No se ha validado ningún laboratorio local equivalente de generación de imágenes. La entrada de imágenes en un modelo de visión no es generación de imágenes. |
| Herramientas de funciones y agentes alojados en las lecciones 11/08/15/20 | No se ha validado localmente. Una marca del catálogo |
| no demuestra que las llamadas a herramientas funcionen. En esta revisión,/tenía esa marca, pero Foundry Local devolvió un error del servidor cuando la solicitud incluía una herramienta de función. No se superó ninguna prueba local de ciclo de herramientas, servicio alojado ni gestión de estado. | SFT en la lección 18 |
| No está disponible en el diagnóstico de texto local; no sustituyas el entrenamiento por la inferencia./17 | Generación con Mistral en la lección 20 `supportsToolCalling` La variante descargada `mistral-nemo-12b-instruct-generic-cpu:1` de unos 7 GB |
| respondió a una solicitud breve y a una traducción al español. La solicitud de herramienta de función falló. Estas comprobaciones no permiten certificar el ejercicio de comparación o RAG con Large | Small. |
| Herramientas Meta | y visión en la lección 21 `mistral-nemo-12b-instruct-generic-cpu:1` No se encontró ninguna entrada de Meta (Llama) en el catálogo local consultado. No se afirma que Foundry Local sea una alternativa equivalente./Ollama |
| es un entorno de ejecución local independiente/que se analiza en la lección 19. La compatibilidad de sus modelos y su ciclo de vida requieren sus propias | comprobaciones; no es una alternativa aprobada automáticamente para los laboratorios de Foundry bloqueados./consulta |

[el](https://ollama.com/?WT.mc_id=academic-105485-koreyst) de tiempo de ejecución
los
comprobaciones

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->