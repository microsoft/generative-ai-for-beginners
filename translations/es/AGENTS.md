# AGENTS.md

## Descripción del Proyecto

Este repositorio contiene un currículo integral de 21 lecciones que enseña los fundamentos de la IA Generativa y el desarrollo de aplicaciones. El curso está diseñado para principiantes y cubre desde conceptos básicos hasta la creación de aplicaciones listas para producción.

**Tecnologías Clave:**
- Python 3.12+ (se recomienda Python 3.14.11) con bibliotecas: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript con Node.js y bibliotecas: `openai` (Azure OpenAI y Microsoft Foundry Models, ambos a través del `/openai/v1/` punto de conexión)
- La versión beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK se retiró el 2026-08-26; no lo uses: usa el `openai` con Foundry `/openai/v1/` en su lugar
- Azure OpenAI Service, OpenAI API y Microsoft Foundry Models (GitHub Models se retiró a finales de julio de 2026)
- Jupyter Notebooks para el aprendizaje interactivo
- Dev Containers para un entorno de desarrollo coherente

**Estructura del Repositorio:**
- 21 directorios numerados de lecciones (00-21) que contienen README, ejemplos de código y ejercicios
- Múltiples implementaciones: ejemplos en Python, TypeScript y a veces .NET
- Directorio de traducciones con más de 40 versiones en distintos idiomas
- Configuración centralizada mediante archivo `.env` (usar `.env.copy` como plantilla)

## Comandos para Configuración

### Configuración Inicial del Repositorio

```bash
# Clona el repositorio
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copia la plantilla de entorno
cp .env.copy .env
# Edita .env con tus claves API y puntos finales
```

### Configuración del Entorno Python

Utiliza Python 3.14.11 para los entornos nuevos. Python 3.12 es la versión mínima compatible.
Crea un entorno separado para las lecciones con su propio archivo de requisitos.

```bash
# Crear entorno virtual
python3 -m venv venv

# Activar entorno virtual
# En macOS/Linux:
source venv/bin/activate
# En Windows:
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

### Configuración de Node.js/TypeScript

```bash
# Instalar dependencias a nivel raíz (para herramientas de documentación)
npm install

# Para ejemplos de TypeScript de lecciones individuales, navega a la lección específica:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Configuración del Contenedor de Desarrollo (Recomendado)

El repositorio incluye una configuración `.devcontainer` para GitHub Codespaces o VS Code Dev Containers:

1. Abre el repositorio en GitHub Codespaces o en VS Code con la extensión de Dev Containers
2. El Contenedor de Desarrollo automáticamente:
   - Instala dependencias de Python desde `requirements.txt`
   - Ejecuta el script post-creación (`.devcontainer/post-create.sh`)
   - Configura el kernel de Jupyter

## Flujo de Trabajo de Desarrollo

### Variables de Entorno

Todas las lecciones que requieren acceso a la API usan variables de entorno definidas en `.env`:

- `OPENAI_API_KEY` - Para la API de OpenAI
- `OPENAI_IMAGE_MODEL` - Anulación opcional directa de la instantánea de imagen de OpenAI (predeterminado: `gpt-image-2.5-flare-2026-09-08`; la compuerta del ciclo de vida permanece abierta)
- `AZURE_OPENAI_API_KEY` - Para Azure OpenAI en Microsoft Foundry (Azure OpenAI Service ahora forma parte de Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL del endpoint de Azure OpenAI (endpoint del recurso de Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Nombre de implementación del modelo de texto (candidato del curso: `gpt-6-luna`, versión de Azure `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Nombre de implementación del modelo de embeddings (valor predeterminado del curso: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Implementación de imagen independiente para la lección 09; nunca uses la implementación de texto
- `AZURE_OPENAI_API_VERSION` - Versión de la API (predeterminado: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Para modelos de Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL base del recurso de Microsoft Foundry (p. ej., `https://<resource-name>.services.ai.azure.com`, sin `/models` sufijo) para el catálogo de modelos de múltiples proveedores; los ejemplos añaden `/openai/v1/` y usan el `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Clave de API de Microsoft Foundry Models (sustituye a la retirada `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Solo para el ejemplo independiente de receta de Python de la lección 06: `key` (predeterminado) o `entra` usando credenciales de Azure CLI. Los demás ejemplos que usan claves no leen esta opción.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` implementación usada por la receta independiente de la lección 06 y `temperature` ejemplos con el razonamiento desactivado
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` implementación usada para los embeddings de documentos y consultas en la lección 20

### Convenciones de Modelos (importante)

- **Revisar por separado la obsolescencia y la retirada.** La revisión con fecha de **2026-12-11** apunta al **2027-06-11**. Anota el proveedor, la ruta de alojamiento, la versión exacta, el tipo de implementación, la etapa del ciclo de vida y las fechas. Una etiqueta GA o la ausencia de una fecha no garantizan la compatibilidad. Consulta [la lista de verificación del ciclo de vida del proveedor](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **El candidato para la migración de texto es `gpt-6-luna`**, que usa la API Responses. Su lanzamiento GA verificado en Azure el `2026-09-22` más la política habitual de doce meses establece un límite de obsolescencia derivado de la política el `2027-09-22`; la retirada programada, por separado, es el `2028-03-11`. Esto respalda el período de revisión, no la finalización del laboratorio en vivo. No infieras fechas solo a partir de cadenas de versión. La fecha de retirada de Embedding version 1 no demuestra que esté disponible para nuevas suscripciones durante todo el período. OpenAI directo tiene un ciclo de vida independiente.
- **La compatibilidad con el muestreo depende del modelo.** Los ejercicios de las lecciones 04/06 usan `gpt-6-luna` a través de Chat Completions con `reasoning_effort="none"`, `temperature`/`top_p` y `max_completion_tokens`. No envíes `max_tokens` ni des por hecho que otros modelos de razonamiento aceptan estos ajustes.
- **Mantén utilizables los presupuestos de salida pequeños.** Los ejercicios de texto sencillos con límites estrictos de tokens desactivan el razonamiento (`reasoning={"effort": "none"}` para Responses). Para los ejercicios que necesitan razonamiento, reserva tokens tanto para el razonamiento como para la salida visible. Conserva todos los elementos de respuesta al devolver resultados de funciones.
- **Conserva los objetivos bloqueados.** El ejercicio de SFT de la lección 18 y la generación de Mistral/Meta de las lecciones 20//21 siguen bloqueados durante el período de revisión. La compatibilidad con inferencia o RFT no sustituye a SFT; otro editor no equivale a un laboratorio de Mistral/La lección 20 vuelve a generar todos los vectores de documentos/y su índice FAISS con la misma implementación de embeddings.
- **Las imágenes usan una implementación y una API independientes.** La migración candidata de Python//TypeScript de la lección 09 usa `gpt-image-2.5-flare` con la API Images v1, calidad media y salida PNG/en base64, sin una versión de API fechada ni la API heredada `response_format`. El ciclo de vida exacto y la validación de imágenes en vivo siguen bloqueados; la ruta de .NET no está validada.
- **Foundry Local no es un endpoint en la nube intercambiable directamente.** El diagnóstico de texto verificado de CLI 0.14.0 usa `/v1/chat/completions`, no la nube `/openai/v1/responses`. Su horizonte de compatibilidad en versión preliminar no está resuelto. Una respuesta de texto de Phi almacenada en caché no valida embeddings, imágenes, agentes alojados, SFT, Mistral ni Meta. Nunca apliques fechas de retirada del alojamiento de Azure a pesos descargados.
- **Mantén acotados los diagnósticos locales.** `19-slm/python/foundrylocal-chat.py` detecta el puerto dinámico del servidor existente y un ID de modelo almacenado en caché sin iniciar un servidor ni descargar modelos. Usa el host nativo, no la interfaz de loopback de un Codespace o contenedor.

### Ejecutando Ejemplos en Python

```bash
# Navegar al directorio de la lección
cd 06-text-generation-apps/python

# Ejecutar un script de Python
python aoai-app.py
```

### Ejecutando Ejemplos en TypeScript

```bash
# Navegar al directorio de la aplicación TypeScript
cd 06-text-generation-apps/typescript/recipe-app

# Compilar el código TypeScript
npm run build

# Ejecutar la aplicación
npm start
```

### Ejecutando Jupyter Notebooks

```bash
# Inicie Jupyter en la raíz del repositorio
jupyter notebook

# O use VS Code con la extensión de Jupyter
```

### Trabajando con Diferentes Tipos de Lecciones

- Lecciones de **"Aprendizaje"**: Enfocadas en la documentación de README.md y conceptos
- Lecciones de **"Construcción"**: Incluyen ejemplos funcionales en Python y TypeScript
- Cada lección tiene un README.md con teoría, walkthroughs de código y enlaces a contenido en video

## Guías de Estilo de Código

### Python

- Usar `python-dotenv` para manejo de variables de entorno
- Importar la biblioteca `openai` para interacciones con API
- Usar `pylint` para linting (algunos ejemplos incluyen `# pylint: disable=all` para simplicidad)
- Seguir la convención de nombres PEP 8
- Guardar credenciales API en `.env`, nunca en el código

### TypeScript

- Usa `dotenv` paquete para las variables de entorno
- Configuración de TypeScript en `tsconfig.json` para cada aplicación
- Usa el `openai` paquete para Azure OpenAI y Microsoft Foundry Models (dirige el cliente al `/openai/v1/` punto de conexión). Llama a `client.responses.create` para ejemplos de texto y llamadas a funciones usando `gpt-6-luna`; usa `client.chat.completions.create` para modelos específicos del proveedor y demos con la temperatura configurada explícitamente
- Usa `nodemon` para desarrollo con recarga automática
- Compila antes de ejecutar: `npm run build` y luego `npm start`

### Convenciones Generales

- Mantener los ejemplos de código simples y educativos
- Incluir comentarios explicando conceptos clave
- El código de cada lección debe ser autocontenible y ejecutable
- Usar nomenclatura consistente: prefijo `aoai-` para Azure OpenAI, `oai-` para OpenAI API, `githubmodels-` para Microsoft Foundry Models (prefijo legado de la era GitHub Models)

## Directrices para Documentación

### Estilo Markdown

- Usa enlaces descriptivos en Markdown, con el texto del enlace entre corchetes y la URL entre paréntesis
- Los enlaces relativos deben comenzar con `./` o `../`
- Todos los enlaces a dominios de Microsoft deben incluir el ID de seguimiento: `?WT.mc_id=academic-105485-koreyst`
- Los enlaces al directorio generado `translations/` no necesitan ID de seguimiento; sus archivos de destino deben existir
- No uses configuraciones regionales específicas de países en las URL (evita `/en-us/`)
- Imágenes almacenadas en `./images` carpeta con nombres descriptivos
- Usa caracteres ingleses, números y guiones en los nombres de archivo

### Soporte para Traducciones

- El repositorio soporta más de 40 idiomas mediante GitHub Actions automatizadas
- Las traducciones se almacenan en el directorio `translations/`
- No enviar traducciones parciales
- No se aceptan traducciones automáticas
- Las imágenes traducidas se almacenan en el directorio `translated_images/`

## Pruebas y Validación

### Revisiones Previo a la Presentación

Este repositorio usa GitHub Actions para validación. Antes de enviar pull requests:

1. **Verificar enlaces Markdown**:
   ```bash
   # El flujo de trabajo validate-markdown.yml verifica:
   # - Rutas relativas rotas
   # - IDs de seguimiento faltantes en rutas
   # - IDs de seguimiento faltantes en URLs
   # - URLs con localización de país
   # - URLs externas rotas
   ```

2. **Pruebas manuales**:
   - Probar ejemplos en Python: activar venv y ejecutar scripts
   - Probar ejemplos en TypeScript: `npm install`, `npm run build`, `npm start`
   - Verificar que variables de entorno estén configuradas correctamente
   - Comprobar que las claves API funcionan con los ejemplos de código

3. **Ejemplos de código**:
   - Asegurarse de que todo el código corre sin errores
   - Probar con Azure OpenAI y OpenAI API cuando aplique
   - Verificar que los ejemplos funcionen con Microsoft Foundry Models cuando sean soportados

### Pruebas automatizadas

Ejecuta las pruebas de utilidades compartidas y las comprobaciones de regresión de muestras científicas desde la raíz del repositorio:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Las comprobaciones científicas ejecutan código de cuaderno con bibliotecas numéricas reales y respuestas sintéticas
de proveedores. No validan la disponibilidad de modelos en vivo, las credenciales ni
el comportamiento del servicio. Mantén separadas las comprobaciones de proveedores en vivo y nunca incluyas sus secretos en commits.
Las pruebas de solicitudes al modelo usan el SDK de OpenAI para Python real con un transporte HTTP simulado;
validan la serialización de solicitudes y el manejo de respuestas, no la inferencia alojada.

## Guías para Pull Requests

### Antes de Enviar

1. Probar cambios de código en Python y TypeScript cuando aplique
2. Ejecutar la validación de Markdown (se activa automáticamente en PR)
3. Asegurar que los ID de seguimiento estén presentes en todas las URL de Microsoft
4. Verificar que los enlaces relativos sean válidos
5. Confirmar que las imágenes estén correctamente referenciadas

### Formato del Título del PR

- Usar títulos descriptivos: `[Lesson 06] Corrige error tipográfico en ejemplo Python` o `Actualiza README de la lección 08`
- Referenciar números de issues cuando sea aplicable: `Fixes #123`

### Descripción del PR

- Explicar qué cambios se hicieron y por qué
- Enlazar issues relacionados
- Para cambios de código, especificar qué ejemplos se probaron
- Para PRs de traducción, incluir todos los archivos para una traducción completa

### Requisitos de Contribución

- Firmar CLA de Microsoft (automático en el primer PR)
- Hacer fork del repositorio en tu cuenta antes de hacer cambios
- Un PR por cambio lógico (no combinar correcciones no relacionadas)
- Mantener los PRs enfocados y pequeños cuando sea posible

## Flujos de Trabajo Comunes

### Añadiendo un Nuevo Ejemplo de Código

1. Navegar al directorio de la lección correspondiente
2. Crear el ejemplo en el subdirectorio `python/` o `typescript/`
3. Seguir la convención de nombres: `{proveedor}-{nombre-ejemplo}.{py|ts|js}`
4. Probar con credenciales API reales
5. Documentar cualquier nueva variable de entorno en el README de la lección

### Actualizando Documentación

1. Editar README.md en el directorio de la lección
2. Seguir guías Markdown (ID de seguimiento, enlaces relativos)
3. Las actualizaciones de traducciones son manejadas por GitHub Actions (no editar manualmente)
4. Probar que todos los enlaces son válidos

### Trabajando con Contenedores de Desarrollo

1. El repositorio incluye `.devcontainer/devcontainer.json`
2. El script posterior a la creación instala automáticamente las dependencias de Python
3. Las extensiones de Python y Jupyter están preconfiguradas
4. El entorno se basa en `mcr.microsoft.com/devcontainers/universal:2.13`, con Python 3.14.11 seleccionado mediante la característica de Python

## Despliegue y Publicación

Este es un repositorio de aprendizaje - no hay proceso de despliegue. El currículo se consume mediante:

1. **Repositorio GitHub**: acceso directo a código y documentación
2. **GitHub Codespaces**: entorno de desarrollo instantáneo con configuración preestablecida
3. **Microsoft Learn**: el contenido puede ser sindicado a la plataforma oficial de aprendizaje
4. **docsify**: sitio de documentación construido desde Markdown (ver `docsifytopdf.js` y `package.json`)

### Construyendo el Sitio de Documentación

```bash
# Generar PDF a partir de la documentación (si es necesario)
npm run convert
```

## Solución de Problemas

### Problemas Comunes

**Errores de Importación en Python**:
- Asegúrate de que el entorno virtual esté activado
- Ejecuta `pip install -r requirements.txt`
- Comprueba que la versión de Python sea 3.12 o posterior (se recomienda 3.14.11)

**Errores de Compilación en TypeScript**:
- Ejecutar `npm install` en el directorio de la aplicación específica
- Verificar que la versión de Node.js sea compatible
- Limpiar `node_modules` y reinstalar si es necesario

**Errores de Autenticación API**:
- Verificar que el archivo `.env` exista y tenga los valores correctos
- Comprobar que las claves API sean válidas y no hayan expirado
- Asegurar que las URLs de endpoint sean correctas para tu región

**Variables de Entorno Faltantes**:
- Copiar `.env.copy` a `.env`
- Completar todos los valores requeridos para la lección en la que trabajas
- Reiniciar la aplicación después de actualizar `.env`

## Recursos Adicionales

- [Guía de configuración del curso](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Directrices para contribuir](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Código de conducta](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Política de seguridad](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord de Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Colección de ejemplos de código avanzados](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Notas Específicas del Proyecto

- Este es un repositorio **educativo** enfocado en aprendizaje, no en código para producción
- Los ejemplos son intencionadamente simples y centrados en enseñar conceptos
- La calidad del código se balancea con la claridad educativa
- Cada lección es autónoma y puede completarse independientemente
- El repositorio soporta múltiples proveedores de API: Azure OpenAI, OpenAI, Microsoft Foundry Models y proveedores offline como Foundry Local y Ollama
- El contenido es multilingüe con flujos de trabajo automáticos de traducción
- Comunidad activa en Discord para preguntas y soporte

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->