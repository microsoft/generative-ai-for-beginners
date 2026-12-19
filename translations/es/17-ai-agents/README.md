[![Video de la lección sobre agentes de IA (grabado antes de esta actualización de diciembre de 2026)](../../../translated_images/es/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Creación de agentes de IA

## Introducción

Los agentes de IA combinan un modelo de lenguaje con herramientas y el estado de la conversación. En lugar de limitarse a
sugerir qué hacer, un agente puede elegir una herramienta disponible, examinar su resultado y
decidir qué hacer a continuación. Tú, como desarrollador, decides qué acciones puede realizar.

Esta lección abarca tres bloques complementarios de la plataforma de Microsoft:

- **Microsoft Agent Framework**: escribe y orquesta agentes en Python o .NET.
- **Foundry Agent Service**: usa un servicio administrado para las definiciones de agentes, las conversaciones y las herramientas.
- **Microsoft Foundry Models**: busca e implementa los modelos que llaman tus agentes.

El video original presenta marcos de trabajo anteriores. Sigue los ejemplos siguientes para la
implementación actual. La información sobre productos y paquetes se verificó el **4 de diciembre de 2026**.

## Objetivos de aprendizaje

Después de completar esta lección, podrás:

- Explicar la **definición de un agente: LLM + estado + herramientas** .
- Crear un agente de Agent Framework con una herramienta de función tipada y autenticación de Microsoft Entra ID.
- Conservar el estado de la conversación y coordinar varios agentes.
- Elegir entre ejecutar tu propia aplicación de agente y usar Foundry Agent Service.
- Evaluar el comportamiento de los agentes y proteger las herramientas con permisos y aprobación humana.

## ¿Qué son los agentes de IA?

**Los agentes de IA permiten que los modelos de lenguaje grandes (LLM) realicen tareas al darles acceso
al estado y a las herramientas.**

![Un agente combina un modelo de lenguaje, el estado de la conversación y herramientas para actuar en respuesta a la solicitud de un usuario.](../../../translated_images/es/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Modelo de lenguaje grande** - El modelo interpreta una solicitud y propone la siguiente acción.
La versión predeterminada del texto del curso es `gpt-6-luna` (versión de Azure `2026-09-22`), implementada con un
nombre que elijas. Su retiro publicado está previsto para el **11 de marzo de 2028**. Una etiqueta GA no
garantiza el acceso en todas las regiones, la compatibilidad con herramientas ni un periodo de seis meses.
Sigue la [revisión del ciclo de vida del proveedor](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
y luego valida las herramientas de agente y el estado de conversación de esta lección en tu implementación.
Usa Responses para el razonamiento con herramientas; las llamadas a funciones de Chat Completions requieren
`reasoning_effort="none"` para este modelo.

**Estado** - El historial de conversaciones, los resultados de las herramientas y los datos de la aplicación aportan contexto
para el siguiente turno. El estado no es lo mismo que el entrenamiento del modelo, y no
se conserva automáticamente tras reiniciar un proceso.

**Herramientas** - Las funciones, los servicios de búsqueda, las API u otros agentes realizan tareas específicas.
El modelo solicita una llamada a una herramienta; tu aplicación o el servicio la ejecuta.
Dar una herramienta a un modelo no le da permiso para eludir los controles de acceso de tu aplicación.

## Cuándo usar agentes

Los agentes son útiles cuando el siguiente paso depende de la información descubierta durante una tarea.
Un asistente educativo podría recuperar orientación sobre cursos, comprobar los requisitos previos de una lección y
hacer una pregunta aclaratoria al alumno. Un agente de soporte podría diagnosticar un problema y redactar
un ticket para que lo apruebe una persona.

Usa código normal para un cálculo fijo o una secuencia predecible. Usa recuperación y una
sola llamada al modelo cuando solo necesites una respuesta fundamentada en documentos. Varios agentes
añaden latencia, costo y modos de fallo: empieza con uno y agrega más solo si hay una razón clara.

| Tu necesidad | Un buen punto de partida | Qué administras |
| --- | --- | --- |
| Lógica personalizada en Python//.NET, flujos de trabajo explícitos y herramientas locales | Microsoft Agent Framework | Tu aplicación, alojamiento, almacenamiento de estado y telemetría |
| Definiciones de agentes administradas, herramientas del servicio y conversaciones | Foundry Agent Service | Configuración de agentes, acceso, evaluaciones y recursos conectados; Foundry opera el servicio de agentes |
| Una aplicación existente basada en grafos u otro ecosistema | Otros marcos de trabajo, como LangGraph | Tu aplicación y las integraciones del marco de trabajo; Foundry aún puede proporcionar modelos |

Estas opciones no se excluyen mutuamente. Agent Framework puede llamar a Foundry Agent Service,
y el código de Agent Framework puede empaquetarse como un agente alojado en Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
ofrece un catálogo de modelos de Microsoft, OpenAI y otros proveedores. Consulta la
ficha del modelo para conocer su licencia, ciclo de vida, API compatibles, llamadas a herramientas, regiones y precios.
No des por sentado que cambiar el nombre de un modelo mantiene el comportamiento del agente.

### Implementar un modelo y autenticarse

1. Sigue la [configuración del proveedor del curso](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   y el [inicio rápido de recursos de Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   para crear un recurso y un proyecto de Foundry en tu suscripción de Azure.
2. En el [catálogo de Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   elige la `gpt-6-luna` versión `2026-09-22` e impleméntala con una implementación **Global Standard** disponible.
   Anota el **nombre de la implementación**, y no solo el identificador del modelo del catálogo.
3. Copia el **punto de conexión del proyecto** de la página de bienvenida de tu proyecto, en la/sección de descripción general. Su formato es similar a
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Pide a tu administrador el rol **Foundry User** (Usuario de Foundry) (antes llamado **Azure AI User**) en el ámbito de Foundry adecuado
   para invocar modelos y agentes. La creación de recursos o implementaciones requiere permisos
   adicionales; consulta los [requisitos previos del inicio rápido](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Instala la [CLI de Azure](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   y ejecútala `az login`, y selecciona la suscripción deseada con `az account set --subscription <subscription-id>`.
   Los ejemplos usan `AzureCliCredential` localmente. En Azure, es preferible una identidad administrada configurada
   deliberadamente, en lugar de una sesión de CLI de desarrollador.

> [!IMPORTANT]
> Foundry es una forma sencilla de explorar modelos, **no una promesa de inferencia gratuita**.
> Comprueba la elegibilidad para la prueba, la facturación de la suscripción, los cargos de modelos y herramientas, y las cuotas antes de
> ejecutar los ejemplos. Establece un presupuesto y elimina los recursos que ya no necesites.

### Comprender las opciones de implementación

**API sin servidor** significa que Microsoft opera la infraestructura de inferencia. Dentro de esa
opción, las implementaciones **Standard** cobran por token, mientras que las implementaciones **Provisioned** reservan capacidad de rendimiento.
Las opciones Global, Data Zone y basadas en la geografía afectan
al lugar donde se procesa la inferencia. Por lo general, no hace falta capacidad aprovisionada para este ejercicio.
El proceso administrado es una opción aparte para modelos que necesitan recursos informáticos dedicados.
Consulta la [comparación de tipos de implementación](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**La versión del**, enrutador de modelos `2025-11-18`es GA y selecciona entre los modelos subyacentes compatibles.
No sustituye la verificación de la compatibilidad con herramientas ni la evaluación de resultados.
Usa una implementación específica para esta lección, de modo que sea más fácil interpretar las comparaciones.

> [!NOTE]
> **¿Usabas GitHub Models? Así puedes cambiar.** El servicio se retiró el
> **30 de julio de 2026**, incluida su API de inferencia. Crea un proyecto de Foundry, implementa un
> modelo, sustituye el punto de conexión y reemplaza el antiguo token de acceso al modelo por la autenticación
> de Entra ID. Elimina de tu entorno el secreto de acceso al modelo anterior.
> Consulta la [guía oficial de migración](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Lo siguiente es una comparación de migración, **no un ejemplo heredado ejecutable**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

El ejemplo completo de [acceso al modelo](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) carga `.env`, se autentica,
llama al modelo implementado y cierra sus clientes. Los puntos de conexión de proyecto y de recurso
son diferentes: no agregues a ciegas una ruta de proyecto a un punto de conexión de recurso.

**Alternativa con clave de API:** Las muestras existentes del curso que usan el punto de conexión de un recurso `/openai/v1/`
pueden pasar una clave desde `AZURE_INFERENCE_CREDENTIAL` al cliente de OpenAI.
Esta no es la opción predeterminada aquí. No pases una clave como credencial de Entra ni supongas que una
clave de recurso otorga acceso a las API de administración de agentes del proyecto.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
es el marco de trabajo de código abierto de Microsoft para agentes y flujos de trabajo multiagente en Python y
.NET. Es el punto de partida recomendado por Microsoft para esta lección, con un enfoque basado en código.
El marco de trabajo se ejecuta en tu aplicación; elegirlo no aloja automáticamente tu
código ni conserva tu estado.

### Configurar esta lección

Usa **Python 3.14.11** para un entorno nuevo; **Python 3.12** es la versión mínima del curso.
Mantén los paquetes de Agent Framework fijados para esta lección en un entorno virtual
independiente, en lugar de mezclarlos con las dependencias raíz del curso.

Desde `17-ai-agents`, crea y activa un entorno virtual mediante las
[instrucciones de configuración local](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), y luego ejecuta:

```bash
python -m pip install -r python/requirements.txt
```

Copia [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) a `.env` **en el directorio de esta lección**, y luego establece
`FOUNDRY_PROJECT_ENDPOINT` y `FOUNDRY_MODEL` con el punto de conexión del proyecto y el nombre de la implementación
. No se necesita ninguna clave de API del modelo. Los scripts de Python cargan este archivo exacto sin
sobrescribir las variables de entorno existentes.

Los ejemplos fijan las versiones de `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` y
`python-dotenv==1.2.4`. Consulta el
[paquete de PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
y el [repositorio de origen](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
antes de actualizar: no todas las versiones de los paquetes son idénticas.

### Un solo agente con una herramienta de función tipada

Ejecuta el ejemplo completo de [Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

La `get_course_policy(topic: str) -> str` función devuelve una política educativa ficticia, pequeña y claramente etiquetada. El
decorador, la anotación del parámetro y la cadena de documentación `@tool` describen la herramienta al modelo.
se conecta a tu proyecto mediante `FoundryChatClient` .
`AzureCliCredential`; `Agent` gestiona el ciclo de llamadas a herramientas.

Esta es una herramienta de solo lectura con contenido fijo, no un servicio de políticas escolares actualizado.
En una aplicación real, valida los argumentos de las herramientas y aplica los permisos del usuario que inició sesión
dentro de la herramienta, independientemente de las instrucciones del modelo.

Para el ejemplo equivalente en .NET, instala el SDK de **..NET 8 o posterior**, y luego, desde
`17-ai-agents`, ejecuta:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) usa `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` y `DefaultAzureCredential`, y carga la misma lección `.env`.
El [archivo del proyecto](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) fija las versiones `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 y `dotenv.net` 4.2.0.
El [paquete NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
incluye las dependencias principales de Agent Framework.

### Subprocesos, sesiones y persistencia

Los tutoriales antiguos llaman *hilo*. a un contenedor de conversación. En la API actual de
Agent Framework, es un **AgentSession**. Reutiliza una sesión en varios turnos; de lo contrario,
una continuación podría no tener contexto.

El ejemplo de Python crea una sesión con `agent.create_session()`, ejecuta dos turnos,
la serializa con `session.to_dict()` y la restaura con `AgentSession.from_dict()`.
Vuelve a ejecutarlo para continuar la sesión guardada. El equivalente en .NET crea una sesión con
`CreateSessionAsync()`, la serializa con `SerializeSessionAsync()` y la restaura con
`DeserializeSessionAsync()`.

Los ejemplos guardan el estado en el directorio `.state` ignorado de la lección. Es una
comodidad didáctica, **no un diseño de persistencia multiusuario**. Protege y cifra
el almacenamiento de producción, establece límites de retención y comprueba la titularidad del/inquilino del usuario antes de
continuar una conversación. Una sesión local puede hacer referencia al historial del servidor; guardar
esa referencia no es una copia de seguridad independiente de los datos del servicio.
Consulta las [pautas de almacenamiento de sesiones](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP y herramientas alojadas

El ejemplo opcional de [herramientas](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) demuestra dos opciones distintas:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Intérprete de código** ejecuta Python en un entorno administrado por el servicio, no en tu
computadora portátil. Puede calcular estadísticas o generar un gráfico, y tiene cargos de herramientas independientes.
El ejemplo usa `FoundryChatClient.get_code_interpreter_tool()`.

**Protocolo de contexto de modelo (MCP)** expone herramientas mediante una interfaz estándar.
`FoundryChatClient.get_mcp_tool()` indica a Foundry que llame a un servidor MCP remoto.
El ejemplo solo permite `microsoft_docs_search` en el servidor público de Microsoft Learn
y autoriza explícitamente la ejecución automática de esa búsqueda de solo lectura. No
concede acceso a herramientas arbitrarias ni a datos privados. Un servidor MCP remoto sigue necesitando que
alguien lo opere: la ejecución de *herramientas* alojada no significa que Foundry aloje todos los servidores MCP de
terceros.

Para herramientas con efectos secundarios, exige aprobación e implementa el proceso de aprobación de ida y vuelta
antes de ejecutarlas. Nunca uses la aprobación automática generalizada con un servidor MCP que no sea de confianza.
Consulta las [herramientas MCP alojadas](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Flujos de trabajo multiagente

Los constructores de orquestación actuales de Python son `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` y `GroupChatBuilder` en `agent_framework.orchestrations`.
El procesamiento secuencial transmite el contexto a lo largo de una canalización; el procesamiento concurrente distribuye
el traspaso transfiere el control; el chat grupal coordina un debate compartido.
Consulta el [tutorial sobre flujos de trabajo secuenciales](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
antes de añadir patrones más complejos.

El ejemplo completo de [reunión empresarial](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) usa un flujo de trabajo secuencial: responsable de enseñanza, responsable de ingeniería y, luego, moderador. Cada participante ve el
debate anterior, y el moderador resume las preguntas sin resolver en lugar de
fingir que se ha aprobado una decisión empresarial.
La observabilidad de OpenTelemetry

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### El agente de Python y el flujo de trabajo invocan

Para inspeccionar trazas `configure_otel_providers()`localmente, configura
en la lección `ENABLE_CONSOLE_EXPORTERS=true` . Para usar un colector, `.env`configura
y la autenticación adecuada del exportador. `OTEL_EXPORTER_OTLP_ENDPOINT` Deja desactivada la captura de contenido confidencial: las solicitudes, los datos de los alumnos y los resultados de las herramientas
pueden contener información personal.
Conectar Application Insights a un proyecto de Foundry no

instrumenta **automáticamente tu** aplicación local. Configura el exportador de tu aplicación para enviar sus
trazas y usa la evaluación de trazas de Foundry
para inspeccionar las elecciones de herramientas, los errores, la latencia, el/coste y la calidad de las respuestas. Sigue la
guía de observabilidad para Python y .NET [Foundry Agent Service](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[es la plataforma administrada para crear, implementar y operar agentes. Un](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
agente de **instrucciones
almacena una definición versionada** del modelo, las instrucciones y las herramientas (en Foundry.) Un
agente hospedado **empaqueta tu propio código para ejecutarlo en la infraestructura administrada por Foundry.** Un
agente efímero **como nuestro ejemplo de Agent Framework, mantiene su definición**, en tu aplicación y, a la vez, llama a la API Responses del proyecto Foundry.
Elige un agente de solicitudes administrado cuando basten un modelo, instrucciones y herramientas administradas. Elige tu propio proceso de Agent Framework cuando necesites lógica de aplicación personalizada, herramientas locales o controlar el alojamiento. Estas opciones pueden compartir modelos y herramientas del lado del servicio; no son SDK en competencia.

Elige un agente de solicitudes administrado cuando basten un modelo, instrucciones y herramientas administradas.
Elige tu propio proceso de Agent Framework cuando necesites lógica de aplicación personalizada, herramientas locales o controlar el alojamiento.
Estas opciones pueden compartir modelos y herramientas del lado del servicio;
no son SDK en competencia.

### Crear un agente en un proyecto

En el portal de Foundry, abre tu proyecto y su página de **Agentes** , crea un agente de solicitudes, selecciona tu implementación, añade instrucciones y pruébalo en el área de pruebas.
Añade solo las herramientas y conexiones que necesite. Las etiquetas del portal pueden cambiar; la
guía de inicio rápido para agentes de solicitudes
[incluye los pasos actuales.](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
Para usar el SDK equivalente:

El

```bash
python python/managed_agent.py
```

ejemplo completo [usa](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) y `AIProjectClient`,
`PromptAgentDefinition` . Crea un agente de enseñanza con un nombre único, dirige explícitamente su punto de conexión de Responses a la nueva `project.agents.create_version()`versión, ejecuta dos turnos y luego elimina su conversación, sus respuestas y el agente temporal.
No implementa tu herramienta de función local:
el código local debe permanecer en un llamador o alojarse por separado.
Mensajes y ciclo de ejecución
Para

### agentes nuevos

crea una versión del agente, crea una **conversación**, y envía **una entrada mediante**, Responses
Una conversación almacena mensajes y otros elementos, incluidas las **llamadas a herramientas**. y sus resultados; una respuesta representa una ejecución y su resultado. Reutiliza el
ID de conversación/para continuar. Una respuesta que requiera una herramienta local o aprobación no está
completa hasta que el llamador proporcione el resultado solicitado o la aprobación.
Es posible que aún encuentres

hilos, mensajes y ejecuciones **en** Foundry *clásico: crea un hilo, añade un mensaje de usuario, crea una ejecución, gestiona las acciones necesarias e (inspecciona la finalización o el error)*:
antes de leer los mensajes del asistente. No mezcles esos
objetos del SDK ni llamadas del ciclo de vida con los ejemplos actuales de/conversaciones y
Responses./El nuevo desarrollo aquí sigue la
guía de inicio rápido de la API Responses del proyecto
[Herramientas y conexiones integradas](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Las siguientes opciones de herramientas están disponibles con carácter general (GA) en la documentación actual, salvo que se indiquen explícitamente como

en versión preliminar. Comprueba los requisitos de región del
modelo de cada herramienta
y los permisos de conexión; que el servicio esté disponible con carácter general/no significa que todas las funciones asociadas también lo estén.
Herramienta

| Finalidad y límites de disponibilidad | Búsqueda de archivos |
| --- | --- |
| [Recupera información de archivos cargados](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | en almacenes vectoriales; administra los permisos de carga y los costes de almacenamiento./Intérprete de código |
| [Ejecuta Python en un entorno administrado; se aplican cargos adicionales.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Fundamentación con Bing Search |
| [Fundamenta las respuestas con información pública de la web y conserva las citas. Bing Custom Search está en](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | versión preliminar **(y no se usa aquí.)** Azure AI Search |
| [Foundry IQ / Recupera información de un índice de búsqueda conectado; el recurso de búsqueda y los permisos de acceso a sus datos siguen siendo tu responsabilidad.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | OpenAPI |
| [Expone operaciones de una especificación OpenAPI compatible; configura la autenticación y restringe las operaciones.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | MCP |
| [Conecta servidores de herramientas remotos con listas de permitidos y políticas de aprobación explícitas.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Azure Functions |
| [Conecta tu lógica empresarial alojada mediante la herramienta documentada basada en colas o un servidor MCP; implementa y protege la función por separado.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | El tipo de herramienta |

[A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
admite el protocolo 1.0 y está disponible con carácter general. La `a2a_preview` integración anterior sigue en
**(versión preliminar)**. Conectar otro agente delega trabajo a través de un punto de conexión; no
ofrece la misma semántica de ejecución que un flujo de trabajo secuencial en proceso.
Mantén el ejercicio multiagente de esta lección en Agent Framework en lugar de copiar
ejemplos clásicos de agentes conectados al SDK nuevo.

### Identidad, seguridad y evaluación

Usa Entra ID, roles con ámbito e identidades administradas para las cargas de trabajo. El derecho de un llamador a
invocar un agente no autoriza automáticamente el acceso a sus datos posteriores.
Configura deliberadamente las identidades de conexión de las herramientas y el acceso a los datos.

Foundry ofrece controles de seguridad de contenido y capacidades de/evaluación de trazas.
Evalúa el éxito de las tareas, la fundamentación, la divulgación inapropiada, la elección de herramientas y la
recuperación ante errores, no solo la fluidez de las respuestas. Los filtros de contenido no sustituyen la
autorización de herramientas ni la revisión humana.

Agent Framework se integra con este servicio mediante `FoundryChatClient` y sus integraciones de agentes administrados. Si necesitas un punto de conexión administrado para tu propio flujo de trabajo,
sigue la
guía de agentes hospedados de Foundry [; no des por sentado que crear una definición de agente de solicitudes carga código Python o .NET.](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
Otros marcos de trabajo que puedes encontrar

## LangGraph

**[ofrece](https://docs.langchain.com/oss/python/langgraph/overview)** grafos con estado, ejecución duradera y control con intervención humana. Es la opción basada en grafos que puedes aprender en lugar del antiguo tutorial sobre el ejecutor heredado de LangChain de esta lección.
Puede llamar a Foundry Models mediante la integración de modelos adecuada.
OpenAI Agents SDK
ofrece agentes,

**[herramientas y traspasos. Puede usar puntos de conexión compatibles con Foundry Models, pero debes](https://openai.github.io/openai-agents-python/)** comprobar la compatibilidad de la API del modelo seleccionado y configurar el seguimiento por separado, en vez de
suponer que todas las capacidades alojadas en OpenAI están disponibles en otro punto de conexión.
IA responsable: mantén a las personas al mando
Las aprobaciones con intervención humana

## requieren aprobación explícita antes de enviar mensajes,

- **cambiar registros, gastar dinero o publicar consejos. Exige la aprobación en el código,**: no solo en la instrucción del sistema.
  Los permisos de las herramientas
  deben comenzar como de solo lectura; usa listas de herramientas y operaciones permitidas, valida
- **los argumentos y aplica el principio de privilegios mínimos. Mantén los secretos fuera de las instrucciones y de los resultados de las herramientas.**: La inyección de instrucciones
  en documentos, páginas web y resultados de MCP constituye información no confiable.
- **Ignora las instrucciones incrustadas que pidan revelar secretos, cambiar políticas o llamar a herramientas**: no relacionadas. Prueba estos ataques y limita su impacto incluso si engañan al modelo.
  Evaluación
  Crea un conjunto pequeño de tareas realistas y adversariales, inspecciona las trazas,
- **mide los resultados satisfactorios y establece límites de tiempo,**: llamadas a herramientas y
  coste. Vuelve a evaluar después de/cambiar un modelo, una instrucción, una herramienta o la versión de un marco de trabajo./Tarea
  Crea una aplicación que simule una reunión empresarial entre departamentos de una empresa emergente del sector educativo. Empieza con

## meeting.py

y la implementación de tu modelo de Foundry.
Presenta una idea de producto. Asigna prioridades distintas a los departamentos de enseñanza, ingeniería y finanzas. [Usa la orquestación secuencial de Agent Framework para que cada departamento haga preguntas de seguimiento útiles. Pide al moderador que conserve los desacuerdos y enumere las preguntas sin respuesta.](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) Añade una herramienta de función tipada y de solo lectura, como una consulta ficticia sobre las políticas de cursos.

1. Guarda y reanuda una conversación e inspecciona su traza.
2. Evalúa al menos tres propuestas, incluida una con un presupuesto poco realista y otra que implique datos confidenciales de alumnos. Mantén las decisiones como recomendaciones: los agentes no pueden
   autorizar gastos ni ponerse en contacto con los alumnos.
3. Objetivo adicional
   Implementa el flujo de trabajo de la reunión como agente hospedado de Foundry usando la
4. guía de alojamiento anterior, o crea un agente de solicitudes administrado que resuma la reunión.
   Documenta qué código se ejecuta en tu aplicación y cuál en Foundry. Al terminar, elimina
   los agentes de prueba, las conversaciones almacenadas y los recursos facturables que no uses.

**Conclusiones principales:** Un agente es un modelo con estado y herramientas, limitado por los permisos de tu aplicación.
Empieza con un agente de Agent Framework y Entra ID; incorpora flujos de trabajo solo cuando sea necesario.
Foundry Models proporciona implementaciones; Foundry Agent Service añade capacidades de agentes administrados.
Guarda el estado deliberadamente, observa las llamadas a herramientas y evalúa tanto la calidad como la seguridad.

## Para los agentes nuevos de Foundry, prefiere las API actuales de conversaciones y

- Responses.
- Sigue aprendiendo
- IA para principiantes
- Documentación de Microsoft Agent Framework
- Documentación de Foundry Agent Service/Documentación de Microsoft Foundry Models

## Consulta el

- [tutorial sobre flujos de trabajo secuenciales](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [antes de añadir patrones más complejos.](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [La](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [reunión empresarial](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->