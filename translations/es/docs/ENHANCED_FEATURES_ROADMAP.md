# Hoja de ruta de funciones mejoradas y mejoras

Este documento describe las mejoras y optimizaciones recomendadas para el plan de estudios de IA generativa para principiantes, basadas en una revisión exhaustiva del código y un análisis de las prácticas recomendadas del sector.

## Resumen ejecutivo

Se ha analizado el código base en cuanto a seguridad, calidad del código y eficacia educativa. Este documento ofrece recomendaciones para correcciones inmediatas, mejoras a corto plazo y optimizaciones futuras.

---

## 1. Mejoras de seguridad (Prioridad: crítica)

### 1.1 Correcciones inmediatas (Completadas)

| Problema | Archivos afectados | Estado |
|-------|----------------|--------|
| Codificado directamente en el código SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Corregido |
| Falta la validación de variables de entorno | Varios archivos JS/y TS | Corregido |
| Llamadas a funciones no seguras | `11-integrating-with-function-calling/js-githubmodels/app.js` | Corregido |
| Fugas de identificadores de archivos | `08-building-search-applications/scripts/` | Corregido |
| Faltan tiempos de espera para las solicitudes | `09-building-image-applications/python/` | Corregido |

### 1.2 Otras funciones de seguridad recomendadas

1. **Ejemplos de limitación de velocidad**
   - Agregar código de ejemplo que muestre cómo implementar la limitación de velocidad para las llamadas a la API
   - Mostrar patrones de retroceso exponencial

2. **Rotación de claves de API**
   - Agregar documentación sobre las prácticas recomendadas para rotar las claves de API
   - Incluir ejemplos del uso de Azure Key Vault o servicios similares

3. **Integración de seguridad de contenido**
   - Agregar ejemplos que usen la API de Azure Content Safety
   - Mostrar patrones de moderación de entradas/y salidas

---

## 2. Mejoras de calidad del código

### 2.1 Archivos de configuración agregados

| Archivo | Propósito |
|------|---------|
| `.eslintrc.json` | JavaScript/reglas de linting de TypeScript |
| `.prettierrc` | Estándares de formato del código |
| `pyproject.toml` | Configuración de herramientas de Python (Black, Ruff, mypy) |

### 2.2 Utilidades compartidas creadas

Nuevo `shared/python/` módulo con:
- `env_utils.py` - Gestión de variables de entorno
- `input_validation.py` - Validación y saneamiento de entradas
- `api_utils.py` - Envoltorios seguros para solicitudes de API

### 2.3 Mejoras de código recomendadas

1. **Cobertura de sugerencias de tipo**
   - Agregar sugerencias de tipo a todos los archivos Python
   - Habilitar el modo estricto de TypeScript en todos los proyectos TS

2. **Estándares de documentación**
   - Agregar docstrings a todas las funciones de Python
   - Agregar comentarios JSDoc a todas las funciones de JavaScript/y TypeScript

3. **Marco de pruebas**
   - Agregar configuración de pytest y pruebas de ejemplo _(hecho: configuración de pytest en `pyproject.toml`; pruebas de ejemplo para las utilidades compartidas en [`tests/`](../../../tests) se ejecutan en CI)_
   - Agregar configuración de Jest para JavaScript/y TypeScript

---

## 3. Mejoras educativas

### 3.1 Nuevos temas de lecciones

1. **Seguridad en aplicaciones de IA** (Lección 22 propuesta)
   - Ataques de inyección de prompts y defensas
   - Gestión de claves de API
   - Moderación de contenido
   - Limitación de velocidad y prevención de abusos

2. **Implementación en producción** (Lección 23 propuesta)
   - Contenerización con Docker
   - Pipelines de CI/y CD
   - Supervisión y registro
   - Gestión de costos

3. **Técnicas avanzadas de RAG** (Lección 24 propuesta)
   - Búsqueda híbrida (por palabras clave + semántica)
   - Estrategias de reordenamiento
   - RAG multimodal
   - Métricas de evaluación

### 3.2 Mejoras de las lecciones existentes

| Lección | Mejora recomendada |
|--------|------------------------|
| 06 - Generación de texto | Agregar ejemplos de respuestas en streaming |
| 07 - Aplicaciones de chat | Agregar patrones de memoria de conversaciones |
| 08 - Aplicaciones de búsqueda | Agregar una comparación de bases de datos vectoriales |
| 09 - Generación de imágenes | Agregar ejemplos de edición/y variación de imágenes |
| 11 - Llamadas a funciones | Agregar llamadas paralelas a funciones |
| 15 - RAG | Agregar una comparación de estrategias de división en fragmentos |
| 17 - Agentes de IA | Agregar orquestación multiagente |

---

## 4. Modernización de API

### 4.1 Patrones de API obsoletos (Migración completada)

Todos los ejemplos de Python y TypeScript de **chat** se migraron de la API Chat Completions a la **API Responses** (`client.responses.create(...)` → `response.output_text`).

| Patrón anterior | Patrón nuevo | Estado |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (API Responses) | Completado |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Completado |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` paquete `client.responses.create()` → `response.output_text` | Completado |
| `df.append()` (pandas) | `pd.concat()` | Completado |

> **Nota:** La versión beta del `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) se retiró el 2026-08-26. Los ejemplos de Microsoft Foundry Models ahora usan el `openai` SDK con el punto de conexión de Foundry `/openai/v1/` : `client.responses.create()` para modelos de OpenAI, como `gpt-5-mini`, y `client.chat.completions.create()` para modelos que no son de OpenAI (por ejemplo, Llama) y las `temperature` demostraciones. `AzureOpenAI()` se conserva intencionalmente cuando sigue siendo válido (incrustaciones y generación de imágenes).

### 4.2 Nuevas funciones de API que se deben mostrar

1. **Salidas estructuradas** (OpenAI)
   - Modo JSON
   - Llamadas a funciones con esquemas estrictos

2. **Capacidades de visión**
   - Análisis de imágenes con GPT-4o (Visión)
   - Prompts multimodales

3. **Herramientas integradas de la API Responses** (reemplaza la API Assistants heredada)
   - Intérprete de código
   - Búsqueda de archivos
   - Búsqueda web y herramientas personalizadas

---

## 5. Mejoras de infraestructura

### 5.1 CI/y mejoras de CD

Implementado en [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): linting de Python/y formato (Ruff + Black) se **aplica** a las utilidades mantenidas `shared/` módulo, y se ejecuta **de forma orientativa** en el resto del plan de estudios, además de una pasada orientativa de ESLint para JavaScript/y TypeScript. La configuración de referencia ilustrativa era:

```yaml
# .github/workflows/code-quality.yml
name: Code Quality

on: [push, pull_request]

jobs:
  python-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.10'
      - run: pip install ruff black mypy
      - run: ruff check .
      - run: black --check .

  js-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - run: npx eslint .
```

### 5.2 Análisis de seguridad

Implementado en [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): análisis de CodeQL para Python y JavaScript/y TypeScript (en cada push, solicitud de incorporación de cambios y según una programación semanal) además de una revisión de dependencias en las solicitudes de incorporación de cambios. La configuración de referencia ilustrativa era:

```yaml
# .github/workflows/security.yml
name: Security Scan

on: [push, pull_request]

jobs:
  codeql:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: github/codeql-action/init@v3
        with:
          languages: javascript, python
      - uses: github/codeql-action/analyze@v3

  dependency-review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/dependency-review-action@v4
```

---

## 6. Mejoras de la experiencia del desarrollador

### 6.1 Mejoras de DevContainer

Implementado en [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) y [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): el contenedor ahora incluye las extensiones Pylance, el formateador Black, Ruff, ESLint, Prettier y Copilot, habilita el formato al guardar configurado según la configuración de Black/y Prettier del repositorio, e instala las herramientas para desarrolladores (`ruff`, `black`, `mypy`, `pytest`) para que el [flujo de trabajo de calidad del código](../../../.github/workflows/code-quality.yml) se pueda reproducir localmente. La `mcr.microsoft.com/devcontainers/universal` imagen base ya incluye Python y Node, por lo que no se necesitan funciones adicionales. La configuración de referencia ilustrativa era:

```json
{
  "name": "Generative AI for Beginners",
  "image": "mcr.microsoft.com/devcontainers/universal:2",
  "features": {
    "ghcr.io/devcontainers/features/python:1": {
      "version": "3.11"
    },
    "ghcr.io/devcontainers/features/node:1": {
      "version": "20"
    }
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python",
        "ms-python.vscode-pylance",
        "ms-toolsai.jupyter",
        "dbaeumer.vscode-eslint",
        "esbenp.prettier-vscode",
        "github.copilot"
      ],
      "settings": {
        "python.formatting.provider": "black",
        "editor.formatOnSave": true
      }
    }
  },
  "postCreateCommand": "pip install -e .[dev] && npm install"
}
```

### 6.2 Entorno interactivo

Considerar agregar:
- Cuadernos de Jupyter con claves de API rellenadas previamente (mediante el entorno)
- Demostraciones de Gradio/y Streamlit para estudiantes visuales
- Cuestionarios interactivos para evaluar conocimientos

---

## 7. Compatibilidad con varios lenguajes

### 7.1 Cobertura actual de lenguajes

| Tecnología | Lecciones cubiertas | Estado |
|------------|-----------------|--------|
| Python | Todas | Completa |
| TypeScript | 06-09, 11 | Parcial |
| JavaScript | 06-08, 11 | Parcial |
| .NET/C# | Algunas | Parcial |

### 7.2 Incorporaciones recomendadas

1. **Go** - Herramientas de IA/y ML en crecimiento
2. **Rust** - Aplicaciones de rendimiento crítico
3. **Java/y Kotlin** - Aplicaciones empresariales

---

## 8. Optimizaciones de rendimiento

### 8.1 Optimizaciones a nivel de código

1. **Patrones/async/await**
   - Agregar ejemplos asincrónicos para el procesamiento por lotes
   - Mostrar llamadas concurrentes a la API

2. **Estrategias de almacenamiento en caché**
   - Agregar ejemplos de almacenamiento en caché de incrustaciones
   - Mostrar patrones de almacenamiento en caché de respuestas

3. **Optimización de tokens**
   - Agregar ejemplos de uso de tiktoken
   - Mostrar técnicas de compresión de prompts

### 8.2 Ejemplos de optimización de costos

Agregar ejemplos que muestren:
- Selección de modelos según la complejidad de la tarea
- Ingeniería de prompts para usar tokens de forma eficiente
- Procesamiento por lotes para operaciones masivas

---

## 9. Accesibilidad e internacionalización

### 9.1 Estado actual de las traducciones

Todas las traducciones están **completas** y se generan automáticamente con [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), que produce y mantiene sincronizadas con el original en inglés más de 50 versiones lingüísticas del plan de estudios. El contenido traducido se encuentra en `translations/` y las imágenes localizadas en `translated_images/`; la lista completa de los idiomas disponibles se publica al principio del archivo README del repositorio.

| Aspecto | Estado |
|--------|--------|
| Cobertura de traducción | Completa: más de 50 idiomas, todas las lecciones |
| Método de traducción | Automatizado mediante [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Sincronizado con el original en inglés | Sí, se vuelve a generar automáticamente |

### 9.2 Mejoras de accesibilidad

1. Agregar texto alternativo a todas las imágenes
2. Asegurarse de que los ejemplos de código tengan el resaltado de sintaxis adecuado
3. Agregar transcripciones para todos los videos
4. Asegurarse de que el contraste de colores cumpla las pautas WCAG

---

## 10. Prioridades de implementación

### Fase 1: inmediata (Semana 1-2)
- [x] Corregir los problemas de seguridad críticos
- [x] Agregar configuración de calidad del código
- [x] Crear utilidades compartidas
- [x] Documentar las pautas de seguridad

### Fase 2: a corto plazo (Semana 3-4)
- [x] Actualizar los patrones de API obsoletos (Chat Completions → Responses API, Python + TypeScript)
- [ ] Agregar sugerencias de tipo a todos los archivos Python (hecho en el `shared/` módulo mantenido; los ejemplos de las lecciones se mantienen sencillos)
- [x] Agregar flujos de trabajo de CI/y CD para la calidad del código
- [x] Crear un flujo de trabajo de análisis de seguridad

### Fase 3: a mediano plazo (Mes 2-3)
- [ ] Agregar una nueva lección sobre seguridad
- [ ] Agregar una lección sobre implementación en producción
- [x] Mejorar la configuración de DevContainer
- [ ] Agregar demostraciones interactivas

### Fase 4: a largo plazo (Mes 4 o más)
- [ ] Agregar una lección avanzada sobre RAG
- [ ] Ampliar la cobertura de lenguajes
- [ ] Agregar un conjunto completo de pruebas
- [ ] Crear un programa de certificación

---

## Conclusión

Esta hoja de ruta ofrece un enfoque estructurado para mejorar el plan de estudios de IA generativa para principiantes. Al abordar las cuestiones de seguridad, modernizar las API y agregar contenido educativo, el curso preparará mejor a los estudiantes para desarrollar aplicaciones de IA en situaciones reales.

Si tiene preguntas o desea contribuir, abra una incidencia en el repositorio de GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->