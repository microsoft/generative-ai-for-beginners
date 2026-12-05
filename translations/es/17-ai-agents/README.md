[![Video de la lección sobre agentes de IA (grabado antes de esta actualización de diciembre de 2026)](../../../translated_images/es/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Creando agentes de IA

## Introducción

Los agentes de IA combinan un modelo de lenguaje con herramientas y el estado de la conversación. En lugar de solo
sugerir qué hacer, un agente puede elegir una herramienta disponible, inspeccionar su resultado y
decidir qué hacer a continuación. Usted, el desarrollador, decide qué acciones puede tomar.

Esta lección cubre tres bloques complementarios en la plataforma de Microsoft:

- **Microsoft Agent Framework**: escribir y orquestar agentes en Python o .NET.
- **Foundry Agent Service**: usar un servicio administrado para definiciones de agentes, conversaciones y herramientas.
- **Microsoft Foundry Models**: descubrir y desplegar los modelos que sus agentes utilizan.

El video original presenta frameworks anteriores. Siga los ejemplos a continuación para la
implementación actual. La información de producto y paquete fue verificada el **4 de diciembre de 2026**.

## Objetivos de aprendizaje

Después de tomar esta lección, podrá:

- Explicar la definición **LLM + estado + herramientas** de un agente.
- Construir un agente de Agent Framework con una herramienta de función tipada y autenticación Microsoft Entra ID.
- Preservar el estado de la conversación y coordinar varios agentes.
- Elegir entre ejecutar su propia aplicación de agente o usar Foundry Agent Service.
- Evaluar el comportamiento del agente y proteger las herramientas con permisos y aprobación humana.

## ¿Qué son los agentes de IA?

**Los agentes de IA permiten que los grandes modelos de lenguaje (LLMs) realicen tareas dándoles acceso**
**a estado y herramientas.**

![Un agente combina un modelo de lenguaje, estado de conversación y herramientas para actuar según la solicitud del usuario.](../../../translated_images/es/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Modelo de lenguaje grande** - El modelo interpreta una solicitud y propone la siguiente acción.
Ejemplos en el catálogo Foundry incluyen `gpt-5-mini` (versión `2025-08-07`),
`gpt-5.4-mini` (versión `2026-03-17`) y `Llama-3.3-70B-Instruct`. Estos están
generalmente disponibles (GA) en la
[tabla de ciclo de vida de modelos](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA no significa disponible en todas las regiones o compatible con todas las herramientas. Esta lección
usa el valor predeterminado del curso, `gpt-5-mini`, desplegado bajo un nombre que usted elija.

**Estado** - El historial de conversación, resultados de herramientas y datos de la aplicación proporcionan contexto
para el siguiente turno. El estado no es lo mismo que el entrenamiento del modelo, y no
sobrevive automáticamente a un reinicio del proceso.

**Herramientas** - Funciones, servicios de búsqueda, APIs u otros agentes que realizan tareas específicas.
El modelo solicita una llamada a una herramienta; su aplicación o el servicio la ejecutan.
Dar una herramienta a un modelo no le otorga permiso para evadir los controles de acceso de su aplicación.

## Cuándo usar agentes

Los agentes son útiles cuando el siguiente paso depende de información descubierta durante una tarea.
Un asistente educativo podría obtener orientación del curso, comprobar los prerrequisitos de la lección y
hacer una pregunta aclaratoria a un estudiante. Un agente de soporte podría diagnosticar un problema y redactar
un ticket para que una persona lo apruebe.

Use código ordinario para un cálculo fijo o una secuencia predecible. Use recuperación y una
única llamada al modelo cuando solo necesite una respuesta basada en documentos. Múltiples agentes
añaden latencia, costo y modos de falla: comience con uno y añada más solo por una razón clara.

| Su necesidad | Un punto de inicio adecuado | Lo que usted opera |
| --- | --- | --- |
| Lógica personalizada en Python/.NET, flujos de trabajo explícitos y herramientas locales | Microsoft Agent Framework | Su aplicación, alojamiento, almacenamiento de estado y telemetría |
| Definiciones de agentes gestionados, herramientas en el lado del servicio y conversaciones | Foundry Agent Service | Configuración de agente, acceso, evaluaciones y recursos conectados; Foundry opera el servicio de agentes |
| Una aplicación basada en gráficos existente u otro ecosistema | Otros frameworks, como LangGraph | Su aplicación e integraciones de framework; Foundry aún puede suministrar modelos |

Estos no son mutuamente excluyentes. Agent Framework puede llamar a Foundry Agent Service,
y el código de Agent Framework puede empaquetarse como un agente alojado en Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
ofrece un catálogo de modelos de Microsoft, OpenAI y otros proveedores. Inspeccione la
tarjeta de un modelo para ver su licencia, ciclo de vida, APIs soportadas, llamadas a herramientas, regiones y precios.
No suponga que cambiar el nombre de un modelo preserve el comportamiento del agente.

### Despliegue un modelo y autentíquese

1. Siga la [configuración del proveedor del curso](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   y la [guía rápida de recursos Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   para crear un recurso Foundry y un proyecto en su suscripción de Azure.
2. En el [catálogo Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   elija `gpt-5-mini` y despliegue usando una implementación **Global Standard** disponible.
   Anote el **nombre de despliegue**, no solo el ID del modelo en el catálogo.
3. Copie el **endpoint del proyecto** desde la página de bienvenida/resumen de su proyecto. Se ve como
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Solicite a su administrador el rol **Foundry User** (anteriormente **Azure AI User**) en el ámbito Foundry apropiado
   para invocar modelos y agentes. Crear recursos o despliegues requiere
   permisos adicionales; vea los [prerrequisitos de la guía rápida](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Instale la [CLI de Azure](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   ejecute `az login`, y seleccione la suscripción deseada con `az account set --subscription <subscription-id>`.
   Los ejemplos usan `AzureCliCredential` localmente. En Azure, prefiera una identidad administrada
   configurada deliberadamente en lugar de una sesión CLI de desarrollador.

> [!IMPORTANT]
> Foundry es una forma de baja fricción para explorar modelos, **no una promesa de inferencia gratuita**.
> Verifique la elegibilidad para pruebas, facturación de suscripción, cargos por modelos y herramientas, y cuotas antes de
> ejecutar los ejemplos. Establezca un presupuesto y elimine recursos que ya no necesite.

### Entienda las opciones de despliegue

**API sin servidor** significa que Microsoft opera la infraestructura de inferencia. Dentro de esa
opción, los despliegues **Standard** cobran por token, mientras que los despliegues **Provisioned**
reservan capacidad de rendimiento. Las opciones Global, Data Zone y basadas en geografía afectan
dónde se procesa la inferencia. La capacidad provisionada usualmente no es necesaria para este ejercicio.
La computación administrada es una opción separada para modelos que necesitan computación dedicada.
Vea la [comparación de tipos de despliegue](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Enrutador de modelos**, versión `2025-11-18`, está GA y selecciona entre modelos subyacentes compatibles.
No es un reemplazo para comprobar la compatibilidad de herramientas o evaluar resultados.
Use un despliegue específico para esta lección para que las comparaciones sean más fáciles de interpretar.

> [!NOTE]
> **¿Usó modelos de GitHub anteriormente? Aquí le mostramos cómo cambiar.** El servicio fue retirado el
> **30 de julio de 2026**, incluyendo su API de inferencia. Cree un proyecto Foundry, despliegue un
> modelo, reemplace el endpoint y reemplace el antiguo token de acceso al modelo con autenticación Entra ID.
> Retire el antiguo secreto de acceso al modelo de su entorno.
> Vea la [guía oficial de migración](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Lo siguiente es una comparación de migración, **no un ejemplo heredado ejecutable**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

El [ejemplo completo de acceso al modelo](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) carga `.env`, se autentica,
llama al modelo desplegado y cierra sus clientes. Los endpoints de proyecto y de recurso
son diferentes: no agregue una ruta de proyecto a un endpoint de recurso por conjeturas.

**Alternativa con clave API:** los ejemplos existentes del curso que usan un endpoint `/openai/v1/`
de un recurso pueden pasar una clave de `AZURE_INFERENCE_CREDENTIAL` al cliente OpenAI.
Esto no es el valor predeterminado aquí. No pase una clave como credencial Entra ni asuma que una
clave de recurso concede acceso a las API de gestión de agentes del proyecto.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
es el framework de código abierto de Microsoft para agentes y flujos de trabajo multi-agente en Python y
.NET. Es el punto de partida recomendado para código de Microsoft en esta lección.
El framework corre en su aplicación; elegirlo no aloja automáticamente su
código ni persiste su estado.

### Configure esta lección

Use **Python 3.11+**. Aunque algunos SDK de Foundry soportan Python 3.10, los paquetes actuales
de Agent Framework requieren 3.11 o superior. Estas dependencias locales de la lección no
cambian los requisitos de Python para el resto del curso.

Desde `17-ai-agents`, cree y active un entorno virtual usando las
[instrucciones de configuración local](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), luego ejecute:

```bash
python -m pip install -r python/requirements.txt
```

Copie [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) a `.env` **en este directorio de la lección**, luego configure
`FOUNDRY_PROJECT_ENDPOINT` y `FOUNDRY_MODEL` con el endpoint de su proyecto y el nombre de despliegue.
No se necesita clave API del modelo. Los scripts de Python cargan este archivo exacto sin
sobrescribir variables de entorno existentes.

Los ejemplos fijan `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` y
`python-dotenv==1.2.4`. Verifique el
[paquete PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
y el [repositorio original](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
antes de actualizar: las versiones de paquetes no son todas idénticas.

### Un solo agente con una herramienta de función tipada

Ejecute el [ejemplo completo en Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

La función `get_course_policy(topic: str) -> str` devuelve una pequeña política educativa ficticia
claramente etiquetada. El decorador `@tool`, anotación de parámetro y docstring
describen la herramienta al modelo. `FoundryChatClient` conecta a su proyecto usando
`AzureCliCredential`; `Agent` maneja el bucle de llamada a la herramienta.

Esta es una herramienta de solo lectura con contenido fijo, no un servicio real de políticas escolares.
En una aplicación real, valide los argumentos de la herramienta y aplique los permisos del usuario conectado
dentro de la herramienta, independientemente de las instrucciones del modelo.

Para el ejemplo equivalente en .NET, instale el **SDK de .NET 8 o superior**, luego, desde
`17-ai-agents`, ejecute:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) usa `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` y `DefaultAzureCredential`, y carga el mismo `.env` de la lección.
El [archivo de proyecto](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) fija `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 y `dotenv.net` 4.2.0.
El [paquete NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
incluye las dependencias básicas de Agent Framework.

### Hilos, sesiones y persistencia

Tutoriales antiguos llaman a un contenedor de conversaciones un *hilo*. En la API actual de Agent
Framework es una **AgentSession**. Reuse una sesión entre turnos; de lo contrario, un
seguimiento puede carecer de contexto.

El ejemplo en Python crea una sesión con `agent.create_session()`, ejecuta dos turnos,
la serializa con `session.to_dict()` y la restaura con `AgentSession.from_dict()`.
Ejecútela de nuevo para reanudar la sesión guardada. El equivalente en .NET crea una sesión con
`CreateSessionAsync()`, la serializa con `SerializeSessionAsync()` y la restaura con
`DeserializeSessionAsync()`.

Los ejemplos guardan estado bajo el directorio `.state` ignorado de la lección. Esto es una
conveniencia para la enseñanza, **no un diseño de persistencia multiusuario**. Proteja y cifre
el almacenamiento en producción, establezca límites de retención y verifique la propiedad de usuario/inquilino antes de
reanudar una conversación. Una sesión local puede referenciar historial del servidor; guardar
esa referencia no es una copia de respaldo independiente de los datos del servicio.
Vea la [guía de almacenamiento de sesiones](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP y herramientas alojadas

El [ejemplo opcional de herramientas](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) demuestra dos opciones distintas:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Intérprete de código** ejecuta Python en un entorno gestionado por el servicio, no en su
portátil. Puede calcular estadísticas o producir un gráfico, y tiene cargos de herramienta separados.
El ejemplo usa `FoundryChatClient.get_code_interpreter_tool()`.

**Protocolo de Contexto de Modelo (MCP)** expone herramientas mediante una interfaz estándar.
`FoundryChatClient.get_mcp_tool()` indica a Foundry llamar a un servidor MCP remoto.
El ejemplo permite solo `microsoft_docs_search` en el servidor público de Microsoft Learn
y permite explícitamente la ejecución automática de esa búsqueda de solo lectura. No
otorga acceso a herramientas arbitrarias ni a datos privados. Un servidor MCP remoto aún necesita
un operador: *ejecución de herramientas alojada* no significa que Foundry aloje todos los servidores MCP
de terceros.

Para herramientas con efectos secundarios, exija aprobación e implemente la ronda de aprobación
antes de la ejecución. Nunca use una aprobación automática global para un servidor MCP no confiable.
Vea [herramientas MCP alojadas](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Flujos de trabajo multi-agente

Los constructores actuales de orquestación en Python son `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` y `GroupChatBuilder` en `agent_framework.orchestrations`.
El procesamiento secuencial pasa el contexto a lo largo de una cadena; el procesamiento concurrente distribuye
el trabajo; la transferencia cede el control; el chat grupal coordina una discusión compartida.
Consulta el [tutorial de flujo de trabajo secuencial](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
antes de añadir patrones más complejos.

El [ejemplo completo de reunión de negocios](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) usa un flujo de
trabajo secuencial: líder de enseñanza, líder de ingeniería y luego presidente. Cada participante
ve la discusión previa, y el presidente resume las preguntas no resueltas en lugar de
pretender que se ha aprobado una decisión empresarial.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observabilidad con OpenTelemetry

El agente de Python y el flujo de trabajo llaman a `configure_otel_providers()`. Para inspeccionar las
trazas localmente, configura `ENABLE_CONSOLE_EXPORTERS=true` en la lección `.env`. Para un colector,
configura `OTEL_EXPORTER_OTLP_ENDPOINT` y la autenticación adecuada del exportador.
Deja capturar contenido sensible desactivado: los avisos, datos del alumno y resultados de herramientas
pueden contener información personal.

Conectar Application Insights a un proyecto Foundry **no** instrumenta tu
aplicación local automáticamente. Configura el exportador de tu aplicación para enviar sus
trazas, y usa el seguimiento/evaluación de Foundry para inspeccionar opciones de herramienta, fallos, latencia,
costos y calidad de respuestas. Sigue la [guía de observabilidad para Python y .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Servicio de Agentes de Foundry

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
es la plataforma gestionada para construir, implementar y operar agentes. Un **agente de aviso**
almacena una definición versionada (modelo, instrucciones y herramientas) en Foundry.
Un **agente alojado** empaqueta tu propio código para ejecutarse en infraestructura gestionada por Foundry.
Un **agente efímero**, como nuestro ejemplo del Agent Framework, mantiene su definición
en tu aplicación mientras llama a la API de Respuestas del proyecto Foundry.

Elige un agente de aviso gestionado cuando un modelo, instrucciones y herramientas gestionadas sean
suficientes. Elige tu propio proceso de Agent Framework cuando necesites lógica de aplicación
personalizada, herramientas locales o control sobre el alojamiento. Estas rutas pueden compartir modelos y
herramientas del lado del servicio; no son SDKs en competencia.

### Crear un agente en un proyecto

En el portal Foundry, abre tu proyecto y su página de **Agentes**, crea un agente de aviso,
selecciona tu implementación, añade instrucciones y pruébalo en el playground.
Añade solo las herramientas y conexiones necesarias. Las etiquetas del portal pueden cambiar; el
[arranque rápido para agente de aviso](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
contiene los pasos actuales.

Para el equivalente en SDK:

```bash
python python/managed_agent.py
```

El [ejemplo completo](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) usa `AIProjectClient`,
`PromptAgentDefinition` y `project.agents.create_version()`. Crea un
agente docente con nombre único, enruta explícitamente su endpoint de Respuestas a la nueva
versión, ejecuta dos turnos y elimina su conversación, respuestas y agente temporal
después. No implementa tu herramienta de función local:
el código local debe permanecer en un llamador o alojarse por separado.

### Mensajes y ciclo de vida de ejecución

Para **nuevos agentes**, crea una versión del agente, crea una **conversación** y envía
entrada usando **Respuestas**. Una conversación almacena mensajes y otros elementos, incluyendo
llamadas/resultados de herramientas; una respuesta representa una ejecución y su salida. Reusa el
ID de conversación para un seguimiento. Una respuesta que necesite una herramienta local o aprobación no está
completa hasta que el llamador suministra el resultado o aprobación solicitada.

Aún puedes encontrar **hilos, mensajes y ejecuciones** en *Foundry (clásico)*:
crea un hilo, añade un mensaje de usuario, crea una ejecución, maneja acciones requeridas y
revisa la finalización/fallo antes de leer los mensajes del asistente. No mezcles esos
objetos del SDK ni llamadas de ciclo de vida con los ejemplos actuales de conversaciones/Respuestas.
El desarrollo nuevo aquí sigue el
[arranque rápido de la API de Respuestas del proyecto](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Herramientas y conexiones integradas

Las siguientes son rutas de herramientas GA en la documentación actual, salvo donde se indique explícitamente
como vista previa. Revisa cada
requisito de modelo/región y permisos de conexión; que el servicio sea GA
no garantiza que todas las características asociadas sean GA.

| Herramienta | Propósito y límite de disponibilidad |
| --- | --- |
| [Búsqueda de archivos](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Recupera de archivos/vectores subidos; administra permisos de subida y costos de almacenamiento. |
| [Intérprete de código](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Ejecuta Python en entorno gestionado; aplican cargos adicionales. |
| [Fundamentación con Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Fundamenta respuestas en información pública web y conserva citas. Bing Custom Search es **(vista previa)** y no se usa aquí. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Recupera de un índice de búsqueda conectado; el recurso y permisos de datos siguen siendo tu responsabilidad. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Expone operaciones desde una especificación OpenAPI soportada; configura autenticación y restringe operaciones. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Conecta servidores de herramientas remotos con listas blancas explícitas y políticas de aprobación. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Conecta tu lógica empresarial alojada mediante la herramienta basada en colas documentada o un servidor MCP; implementa y asegura la función por separado. |

[Tipo de herramienta A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
soporta el protocolo 1.0 y es GA. La integración más antigua `a2a_preview` permanece
**(vista previa)**. Conectar otro agente delega trabajo a través de un endpoint; no
proporciona las mismas semánticas de ejecución que un flujo de trabajo secuencial en proceso.
Mantén el ejercicio multiagente de esta lección en Agent Framework en lugar de copiar
ejemplos clásicos de agentes conectados en el nuevo SDK.

### Identidad, seguridad y evaluación

Usa Entra ID, roles con alcance e identidades gestionadas para cargas de trabajo. El derecho de un llamador a
invocar un agente no autoriza automáticamente el acceso a sus datos posteriores.
Configura las identidades de conexión de herramientas y el acceso a datos deliberadamente.

Foundry ofrece controles de seguridad de contenido y capacidades de seguimiento/evaluación.
Evalúa éxito de tarea, fundamentación, divulgación inapropiada, elección de herramienta y
recuperación de fallos, no solo respuestas fluidas. Los filtros de contenido no reemplazan la
autorización de herramientas ni la revisión humana.

Agent Framework se integra con este servicio mediante `FoundryChatClient` y sus
integraciones de agentes gestionados. Si necesitas un endpoint gestionado para tu propio flujo de trabajo,
sigue la [guía de agente alojado Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
no asumas que crear una definición de agente de aviso sube código Python o .NET.

## Otros frameworks que podrías encontrar

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** ofrece
gráficos con estado, ejecución duradera y control humano en el ciclo. Es la opción basada en grafo
para aprender en lugar del antiguo tutorial ejecutor LangChain de esta lección.
Puede llamar a Modelos Foundry mediante la integración de modelo adecuada.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** provee agentes,
herramientas y transferencias. Puede usar endpoints compatibles de Modelos Foundry, pero debes
revisar el soporte API del modelo seleccionado y configurar el seguimiento por separado en lugar de
asumir que toda capacidad hospedada en OpenAI existe en otro endpoint.

## IA responsable: mantener a las personas en control

- **Aprobaciones humano en el ciclo**: requieren aprobación explícita antes de enviar mensajes,
  cambiar registros, gastar dinero o publicar consejos. Aplica la aprobación en código,
  no solo en el aviso del sistema.
- **Permisos de herramientas**: empieza solo con lectura, lista blanca de herramientas y operaciones, valida
  argumentos y aplica el mínimo privilegio. Mantén secretos fuera de los avisos y resultados de herramientas.
- **Inyección de avisos**: documentos, páginas web y resultados MCP son datos no confiables.
  Ignora instrucciones embebidas para revelar secretos, cambiar políticas o llamar herramientas no relacionadas.
  Prueba estos ataques y limita su impacto incluso cuando el modelo sea engañado.
- **Evaluación**: crea un pequeño conjunto de tareas realistas y adversariales, inspecciona trazas,
  mide resultados exitosos y establece límites de tiempo/llamadas a herramientas/costo. Reevalúa tras
  cambiar un modelo, aviso, herramienta o versión del framework.

## Tarea

Construye una aplicación que simule una reunión de negocios entre departamentos de una
start-up educativa. Comienza con [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) y tu implementación de modelo Foundry.

1. Presenta una idea de producto. Da prioridades distintas a enseñanza, ingeniería y finanzas.
2. Usa la orquestación secuencial de Agent Framework para que cada departamento haga preguntas útiles
   de seguimiento. Que el presidente preserve desacuerdos y enumere preguntas sin responder.
3. Añade una herramienta de función tipada de solo lectura, como una consulta ficticia de políticas de cursos.
   Guarda y reanuda una conversación y revisa su traza.
4. Evalúa al menos tres propuestas, incluyendo un presupuesto poco realista y una solicitud
   que involucra datos sensibles de alumnos. Mantén las decisiones como asesoramiento: los agentes no pueden
   autorizar gastos ni contactar aprendices.

**Objetivo avanzado:** despliega el flujo de trabajo de la reunión como un agente alojado Foundry usando la
guía de alojamiento anterior, o crea un agente de aviso gestionado que resuma la reunión.
Documenta qué código se ejecuta en tu aplicación y cuál en Foundry. Elimina
agentes de prueba, conversaciones almacenadas y recursos facturables sin uso al terminar.

## Puntos clave

- Un agente es un modelo más estado y herramientas, limitado a los permisos de tu aplicación.
- Comienza con un agente Agent Framework y Entra ID; introduce flujos de trabajo solo cuando sea necesario.
- Foundry Models ofrece implementaciones; Foundry Agent Service añade capacidades de agente gestionado.
- Persiste estado deliberadamente, observa llamadas a herramientas y evalúa calidad y seguridad.
- Prefiere las APIs actuales de conversaciones/Respuestas para nuevos agentes Foundry.

## Continúa aprendiendo

- [Agentes de IA para principiantes](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Documentación de Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Documentación de Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Documentación de Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->