# Hoja de Ruta de Funciones Mejoradas y Mejoras

Este documento describe las mejoras y optimizaciones recomendadas para el currículo de Generative AI for Beginners, basándose en una revisión integral del código y un análisis de las mejores prácticas de la industria.

## Resumen Ejecutivo

Se ha analizado la base de código en cuanto a seguridad, calidad del código y efectividad educativa. Este documento proporciona recomendaciones para correcciones inmediatas, mejoras a corto plazo y futuras actualizaciones.

---

## 1. Mejoras de Seguridad (Prioridad: Crítica)

### 1.1 Correcciones Inmediatas (Completadas)

| Problema | Archivos Afectados | Estado |
|-------|----------------|--------|
| SECRET_KEY codificado | `05-advanced-prompts/python/aoai-solution.py` | Corregido |
| Falta validación de entorno | Múltiples archivos JS/TS | Corregido |
| Llamadas a funciones inseguras | `11-integrating-with-function-calling/js-githubmodels/app.js` | Corregido |
| Fugas de manejadores de archivos | `08-building-search-applications/scripts/` | Corregido |
| Falta de timeouts en peticiones | `09-building-image-applications/python/` | Corregido |

### 1.2 Características Adicionales de Seguridad Recomendadas

1. **Ejemplos de Limitación de Tasa**
   - Añadir código ejemplo que muestre cómo implementar limitación de tasa para llamadas API
   - Demostrar patrones de retroceso exponencial

2. **Rotación de Claves API**
   - Añadir documentación sobre buenas prácticas para rotar claves API
   - Incluir ejemplos del uso de Azure Key Vault o servicios similares

3. **Integración de Seguridad de Contenido**
   - Añadir ejemplos usando la API Azure Content Safety
   - Demostrar patrones de moderación de entrada/salida

---

## 2. Mejoras en la Calidad del Código

### 2.1 Archivos de Configuración Añadidos

| Archivo | Propósito |
|------|---------|
| `.eslintrc.json` | Reglas de linting para JavaScript/TypeScript |
| `.prettierrc` | Estándares de formateo de código |
| `pyproject.toml` | Configuración de herramientas Python (Black, Ruff, mypy) |

### 2.2 Utilidades Compartidas Creadas

Nuevo módulo `shared/python/` con:
- `env_utils.py` - Manejo de variables de entorno
- `input_validation.py` - Validación y saneamiento de entradas
- `api_utils.py` - Wrappers seguros para llamadas API

### 2.3 Mejoras de Código Recomendadas

1. **Cobertura de Hintas de Tipo**
   - Añadir hintas de tipo a todos los archivos Python
   - Habilitar modo estricto de TypeScript en todos los proyectos TS

2. **Estándares de Documentación**
   - Añadir docstrings a todas las funciones Python
   - Añadir comentarios JSDoc a todas las funciones JavaScript/TypeScript

3. **Framework de Pruebas**
   - Añadir configuración de pytest y pruebas de ejemplo _(hecho: configuración pytest en `pyproject.toml`; pruebas de ejemplo para utilidades compartidas en [`tests/`](../../../tests) ejecutadas en CI)_
   - Añadir configuración Jest para JavaScript/TypeScript

---

## 3. Mejoras Educativas

### 3.1 Nuevos Temas para Lecciones

1. **Seguridad en Aplicaciones de IA** (Lección Propuesta 22)
   - Ataques y defensas contra inyección de prompts
   - Gestión de claves API
   - Moderación de contenido
   - Limitación de tasa y prevención de abusos

2. **Despliegue en Producción** (Lección Propuesta 23)
   - Contenerización con Docker
   - Pipelines CI/CD
   - Monitoreo y registro
   - Gestión de costos

3. **Técnicas Avanzadas RAG** (Lección Propuesta 24)
   - Búsqueda híbrida (palabra clave + semántica)
   - Estrategias de reordenamiento
   - RAG multimodal
   - Métricas de evaluación

### 3.2 Mejoras en Lecciones Existentes

| Lección | Mejora Recomendada |
|--------|------------------------|
| 06 - Generación de Texto | Añadir ejemplos de respuesta en streaming |
| 07 - Aplicaciones de Chat | Añadir patrones de memoria de conversación |
| 08 - Aplicaciones de Búsqueda | Añadir comparación de bases de datos vectoriales |
| 09 - Generación de Imágenes | Añadir ejemplos de edición/variación de imágenes |
| 11 - Llamadas a Funciones | Añadir llamadas a funciones en paralelo |
| 15 - RAG | Añadir comparación de estrategias de fragmentación |
| 17 - Agentes IA | Añadir orquestación multi-agente |

---

## 4. Modernización de la API

### 4.1 Patrones API Obsoletos (Migración Completada)

Todas las muestras **chat** en Python y TypeScript han sido migradas de la API Chat Completions a la **API Responses** (`client.responses.create(...)` → `response.output_text`).

| Patrón Antiguo | Patrón Nuevo | Estado |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (API Responses) | Completado |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Completado |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | Paquete `openai` `client.responses.create()` → `response.output_text` | Completado |
| `df.append()` (pandas) | `pd.concat()` | Completado |

> **Nota:** El SDK beta `azure-ai-inference` / `@azure-rest/ai-inference` (`client.complete()`) fue retirado el 2026-08-26. Las muestras de Microsoft Foundry Models ahora usan el SDK `openai` contra el endpoint Foundry `/openai/v1/`: `client.responses.create()` para modelos OpenAI como `gpt-5-mini`, y `client.chat.completions.create()` para modelos no OpenAI (por ejemplo, Llama) y las demos `temperature`. `AzureOpenAI()` se retiene intencionadamente donde aún es válido (embeddings y generación de imágenes).

### 4.2 Nuevas Funciones de la API a Demostrar

1. **Salidas Estructuradas** (OpenAI)
   - Modo JSON
   - Llamada a funciones con schemas estrictos

2. **Capacidades de Visión**
   - Análisis de imágenes con GPT-4o (visión)
   - Prompts multimodales

3. **Herramientas Incorporadas en la API Responses** (reemplaza la API Assistants legacy)
   - Intérprete de código
   - Búsqueda de archivos
   - Búsqueda web y herramientas personalizadas

---

## 5. Mejoras en la Infraestructura

### 5.1 Mejoras en CI/CD

Implementado en [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): linting/formateo Python (Ruff + Black) es **aplicado** en el módulo de utilidades `shared/` mantenido y se ejecuta como **asesor** en el resto del currículo, además de una pasada asesora ESLint para JavaScript/TypeScript. La base ilustrativa fue:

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

### 5.2 Escaneo de Seguridad

Implementado en [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): análisis CodeQL para Python y JavaScript/TypeScript (en push, pull request y en programación semanal) además de revisión de dependencias en pull requests. La base ilustrativa fue:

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

## 6. Mejoras en la Experiencia del Desarrollador

### 6.1 Mejoras en DevContainer

Implementado en [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) y [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): el contenedor ahora incluye Pylance, el formateador Black, Ruff, ESLint, Prettier y extensiones Copilot, habilita formato al guardar conectado a la configuración Black/Prettier del repositorio, e instala las herramientas de desarrollo (`ruff`, `black`, `mypy`, `pytest`) para que el [flujo de trabajo de calidad de código](../../../.github/workflows/code-quality.yml) pueda reproducirse localmente. La imagen base `mcr.microsoft.com/devcontainers/universal` ya incluye Python y Node, por lo que no se requieren características adicionales. La base ilustrativa fue:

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

### 6.2 Playground Interactivo

Considerar añadir:
- Notebooks Jupyter con claves API prellenadas (a través de entorno)
- Demos Gradio/Streamlit para aprendices visuales
- Cuestionarios interactivos para evaluación de conocimientos

---

## 7. Soporte Multilenguaje

### 7.1 Cobertura Actual de Idiomas

| Tecnología | Lecciones Cubiertas | Estado |
|------------|-----------------|--------|
| Python | Todas | Completo |
| TypeScript | 06-09, 11 | Parcial |
| JavaScript | 06-08, 11 | Parcial |
| .NET/C# | Algunas | Parcial |

### 7.2 Añadidos Recomendados

1. **Go** - Creciente en herramientas AI/ML
2. **Rust** - Aplicaciones críticas en rendimiento
3. **Java/Kotlin** - Aplicaciones empresariales

---

## 8. Optimizaciones de Rendimiento

### 8.1 Optimizaciones a Nivel de Código

1. **Patrones Async/Await**
   - Añadir ejemplos async para procesamiento por lotes
   - Demostrar llamadas API concurrentes

2. **Estrategias de Caché**
   - Añadir ejemplos de caché de embeddings
   - Demostrar patrones de caché de respuestas

3. **Optimización de Tokens**
   - Añadir ejemplos de uso de tiktoken
   - Demostrar técnicas de compresión de prompts

### 8.2 Ejemplos de Optimización de Costos

Añadir ejemplos que demuestren:
- Selección de modelo según la complejidad de la tarea
- Ingeniería de prompts para eficiencia de tokens
- Procesamiento por lotes para operaciones masivas

---

## 9. Accesibilidad e Internacionalización

### 9.1 Estado Actual de Traducción

Todas las traducciones están **completas** y son generadas automáticamente por [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), que produce y mantiene sincronizadas más de 50 versiones del currículo en diferentes idiomas con la fuente en inglés. El contenido traducido está bajo `translations/` y las imágenes localizadas bajo `translated_images/`; la lista completa de idiomas disponibles está publicada al comienzo del README del repositorio.

| Aspecto | Estado |
|--------|--------|
| Cobertura de traducción | Completa — más de 50 idiomas, todas las lecciones |
| Método de traducción | Automatizado mediante [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Sincronización con fuente inglesa | Sí — regenerada automáticamente |

### 9.2 Mejoras de Accesibilidad

1. Añadir texto alternativo a todas las imágenes
2. Asegurar que los ejemplos de código tienen resaltado de sintaxis adecuado
3. Añadir transcripciones de video para todo el contenido audiovisual
4. Asegurar que el contraste de color cumple con las pautas WCAG

---

## 10. Prioridad de Implementación

### Fase 1: Inmediata (Semana 1-2)
- [x] Corregir problemas críticos de seguridad
- [x] Añadir configuración de calidad de código
- [x] Crear utilidades compartidas
- [x] Documentar directrices de seguridad

### Fase 2: Corto plazo (Semana 3-4)
- [x] Actualizar patrones API obsoletos (Chat Completions → Responses API, Python + TypeScript)
- [ ] Añadir hintas de tipo a todos los archivos Python (hecho para el módulo `shared/` mantenido; las muestras de lecciones se mantienen simples)
- [x] Añadir flujos CI/CD para calidad de código
- [x] Crear flujo de análisis de seguridad

### Fase 3: Medio plazo (Mes 2-3)
- [ ] Añadir nueva lección de seguridad
- [ ] Añadir lección de despliegue en producción
- [x] Mejorar configuración de DevContainer
- [ ] Añadir demos interactivas

### Fase 4: Largo plazo (Mes 4+)
- [ ] Añadir lección avanzada de RAG
- [ ] Expandir cobertura de idiomas
- [ ] Añadir suite de pruebas comprensiva
- [ ] Crear programa de certificación

---

## Conclusión

Esta hoja de ruta ofrece un enfoque estructurado para mejorar el currículo Generative AI for Beginners. Al abordar preocupaciones de seguridad, modernizar APIs y agregar contenido educativo, el curso preparará mejor a los estudiantes para el desarrollo de aplicaciones de IA en el mundo real.

Para preguntas o contribuciones, por favor abra un issue en el repositorio de GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->