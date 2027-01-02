# Introducción a los modelos de lenguaje pequeños para la IA generativa: para principiantes
La IA generativa es un fascinante campo de la inteligencia artificial que se centra en crear sistemas capaces de generar contenido nuevo. Este contenido puede abarcar desde texto e imágenes hasta música e incluso entornos virtuales completos. Una de las aplicaciones más interesantes de la IA generativa está en el ámbito de los modelos de lenguaje.

## ¿Qué son los modelos de lenguaje pequeños?

Un modelo de lenguaje pequeño (SLM) representa una variante reducida de un modelo de lenguaje grande (LLM), que aprovecha muchos de los principios y técnicas arquitectónicos de los LLM, a la vez que requiere muchos menos recursos computacionales. 

Los SLM son un subconjunto de modelos de lenguaje diseñados para generar texto similar al humano. A diferencia de sus homólogos más grandes, como GPT-4, los SLM son más compactos y eficientes, por lo que resultan ideales para aplicaciones con recursos computacionales limitados. A pesar de su menor tamaño, pueden realizar diversas tareas. Normalmente, los SLM se crean comprimiendo o destilando LLM, con el objetivo de conservar una parte sustancial de la funcionalidad y las capacidades lingüísticas del modelo original. Esta reducción del tamaño del modelo disminuye la complejidad general, lo que hace que los SLM sean más eficientes tanto en el uso de memoria como en los requisitos computacionales. A pesar de estas optimizaciones, los SLM pueden realizar una amplia variedad de tareas de procesamiento del lenguaje natural (PLN) como:

- Generación de texto: crear oraciones o párrafos coherentes y pertinentes al contexto.
- Compleción de texto: predecir y completar oraciones a partir de una indicación determinada.
- Traducción: convertir texto de un idioma a otro.
- Resumen: condensar textos extensos en resúmenes más breves y fáciles de asimilar.

Aunque con ciertas concesiones en el rendimiento o la profundidad de comprensión en comparación con sus homólogos más grandes. 

## ¿Cómo funcionan los modelos de lenguaje pequeños?
Los SLM se entrenan con grandes cantidades de datos de texto. Durante el entrenamiento, aprenden los patrones y las estructuras del lenguaje, lo que les permite generar texto gramaticalmente correcto y adecuado al contexto. El proceso de entrenamiento incluye:

- Recopilación de datos: reunir grandes conjuntos de datos de texto de diversas fuentes.
- Preprocesamiento: limpiar y organizar los datos para que sean adecuados para el entrenamiento.
- Entrenamiento: usar algoritmos de aprendizaje automático para enseñar al modelo a comprender y generar texto.
- Ajuste fino: ajustar el modelo para mejorar su rendimiento en tareas específicas.

El desarrollo de los SLM responde a la creciente necesidad de modelos que puedan implementarse en entornos con recursos limitados, como dispositivos móviles o plataformas de computación en el borde, donde los LLM de tamaño completo pueden resultar poco prácticos debido a sus elevadas demandas de recursos. Al centrarse en la eficiencia, los SLM equilibran el rendimiento con la accesibilidad, lo que permite aplicarlos más ampliamente en distintos ámbitos.

![slm](../../../translated_images/es/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Objetivos de aprendizaje

En esta lección, esperamos presentar los conocimientos sobre SLM y combinarlos con Microsoft Phi-3 para aprender distintos escenarios relacionados con contenido de texto, visión y MoE.

Al terminar esta lección, deberías poder responder a las siguientes preguntas:

- ¿Qué es un SLM?
- ¿En qué se diferencian SLM y LLM?
- ¿Qué es la familia Microsoft Phi-3/3.5?
- ¿Cómo se ejecuta la inferencia con la familia Microsoft Phi-3/3.5?

¿Todo listo? Empecemos. Las comparaciones de Phi-3/3.5 que aparecen a continuación siguen siendo los
objetivos de aprendizaje. La [diagnóstica de texto de Foundry Local](#foundry-local-text-diagnostic)
comprueba un modelo Phi almacenado en caché por separado; no completa los ejercicios de visión ni de
mezcla de expertos.

## Las diferencias entre los modelos de lenguaje grandes (LLM) y los modelos de lenguaje pequeños (SLM)

Tanto los LLM como los SLM se basan en principios fundamentales del aprendizaje automático probabilístico y siguen enfoques similares en el diseño de su arquitectura, las metodologías de entrenamiento, los procesos de generación de datos y las técnicas de evaluación de modelos. Sin embargo, varios factores clave diferencian estos dos tipos de modelos.

## Aplicaciones de los modelos de lenguaje pequeños

Los SLM tienen una amplia variedad de aplicaciones, entre ellas:

- Chatbots: ofrecer atención al cliente e interactuar con usuarios de forma conversacional.
- Creación de contenido: ayudar a los escritores a generar ideas o incluso a redactar artículos completos.
- Educación: ayudar a los estudiantes con trabajos de redacción o a aprender nuevos idiomas.
- Accesibilidad: crear herramientas para personas con discapacidades, como sistemas de conversión de texto a voz.

**Tamaño**
  
Una diferencia fundamental entre los LLM y los SLM radica en la escala de los modelos. Los LLM, como ChatGPT (GPT-4), pueden tener aproximadamente 1,76 billones de parámetros, mientras que los SLM de código abierto, como Mistral 7B, están diseñados con muchos menos parámetros: aproximadamente 7.000 millones. Esta disparidad se debe principalmente a diferencias en la arquitectura de los modelos y en los procesos de entrenamiento. Por ejemplo, ChatGPT emplea un mecanismo de autoatención dentro de un marco de codificador-decodificador, mientras que Mistral 7B usa atención de ventana deslizante, que permite un entrenamiento más eficiente en un modelo exclusivamente decodificador. Esta variación arquitectónica tiene profundas implicaciones para la complejidad y el rendimiento de estos modelos.

**Comprensión**

Los SLM suelen optimizarse para ofrecer un buen rendimiento en ámbitos específicos, lo que los hace muy especializados, pero posiblemente limita su capacidad para ofrecer una comprensión contextual amplia en múltiples campos del conocimiento. En cambio, los LLM aspiran a simular una inteligencia similar a la humana de forma más integral. Entrenados con conjuntos de datos amplios y diversos, están diseñados para rendir bien en distintos ámbitos, ofreciendo mayor versatilidad y adaptabilidad. Por consiguiente, los LLM son más adecuados para una gama más amplia de tareas posteriores, como el procesamiento del lenguaje natural y la programación.

**Computación**

El entrenamiento y la implementación de los LLM requieren muchos recursos y suelen necesitar una infraestructura computacional considerable, incluidos grandes clústeres de GPU. Por ejemplo, entrenar desde cero un modelo como ChatGPT puede requerir miles de GPU durante períodos prolongados. En cambio, los SLM, con su menor cantidad de parámetros, son más accesibles en cuanto a recursos computacionales. Modelos como Mistral 7B pueden entrenarse y ejecutarse en equipos locales con una capacidad de GPU moderada, aunque el entrenamiento sigue requiriendo varias horas en múltiples GPU.

**Sesgo**

El sesgo es un problema conocido en los LLM, debido principalmente a la naturaleza de los datos de entrenamiento. Estos modelos suelen depender de datos sin procesar y disponibles públicamente en Internet, que pueden representar insuficientemente o de forma errónea a ciertos grupos, introducir etiquetas incorrectas o reflejar sesgos lingüísticos influidos por dialectos, variaciones geográficas y reglas gramaticales. Además, la complejidad de las arquitecturas de los LLM puede exacerbar involuntariamente el sesgo, que podría pasar desapercibido sin un ajuste fino cuidadoso. Por otro lado, como los SLM se entrenan con conjuntos de datos más acotados y específicos de cada ámbito, son inherentemente menos susceptibles a esos sesgos, aunque no son inmunes a ellos.

**Inferencia**

El tamaño reducido de los SLM les proporciona una ventaja significativa en cuanto a la velocidad de inferencia, lo que les permite generar resultados de manera eficiente en hardware local sin necesidad de un procesamiento paralelo extenso. En cambio, los LLM, por su tamaño y complejidad, suelen requerir abundantes recursos computacionales paralelos para alcanzar tiempos de inferencia aceptables. La presencia de varios usuarios simultáneos ralentiza aún más los tiempos de respuesta de los LLM, especialmente cuando se implementan a gran escala.

En resumen, aunque tanto los LLM como los SLM comparten una base fundamental de aprendizaje automático, difieren significativamente en cuanto al tamaño del modelo, los requisitos de recursos, la comprensión contextual, la susceptibilidad al sesgo y la velocidad de inferencia. Estas diferencias reflejan su idoneidad para distintos casos de uso: los LLM son más versátiles, pero consumen muchos recursos, mientras que los SLM ofrecen una eficiencia más específica para cada ámbito y requieren menos recursos computacionales.

***Nota: En esta lección, presentaremos los SLM usando Microsoft Phi-3 / 3.5 como ejemplo.***

## Presentación de Phi-3 / familia Phi-3.5

La familia Phi-3 / 3.5 se centra principalmente en escenarios de aplicación de texto, visión y agentes (MoE) :

### Phi-3 / 3.5 Instruct

Principalmente para generar texto, completar conversaciones, extraer información de contenido, etc.

**Phi-3-mini**

El modelo de lenguaje de 3.8B se ofrecía en Microsoft Foundry y se distribuía a través de Hugging Face y Ollama. La oferta alojada por Microsoft ya se retiró; la disponibilidad de pesos descargables y entornos de ejecución locales debe comprobarse por separado. Los modelos Phi-3 superan significativamente a modelos de lenguaje de igual o mayor tamaño en pruebas de referencia clave (consulta las cifras de referencia a continuación; cuanto más altas, mejor). Phi-3-mini supera a modelos que duplican su tamaño, mientras que Phi-3-small y Phi-3-medium superan a modelos más grandes, incluido GPT-3.5.

**Phi-3-small y medium**

Con apenas 7B parámetros, Phi-3-small supera a GPT-3.5T en diversas pruebas de referencia de lenguaje, razonamiento, programación y matemáticas.

Phi-3-medium, con 14B parámetros, mantiene esta tendencia y supera a Gemini 1.0 Pro.

**Phi-3.5-mini**

Podemos considerarlo una actualización de Phi-3-mini. Aunque el número de parámetros no cambia, mejora la compatibilidad con varios idiomas (admite más de 20 idiomas: árabe, chino, checo, danés, neerlandés, inglés, finés, francés, alemán, hebreo, húngaro, italiano, japonés, coreano, noruego, polaco, portugués, ruso, español, sueco, tailandés, turco y ucraniano) ​​y añade una compatibilidad más sólida con contextos largos.

Phi-3.5-mini, con 3.8B parámetros, supera a modelos de lenguaje de su mismo tamaño y está a la par de modelos que duplican su tamaño.

### Phi-3 / 3.5 Vision

Podemos considerar el modelo Instruct de Phi-3/3.5 como la capacidad de Phi para comprender, y Vision es lo que le da ojos para entender el mundo.


**Phi-3-Vision**

Phi-3-vision, con solo 4.2B parámetros, mantiene esta tendencia y supera a modelos más grandes, como Claude-3 Haiku y Gemini 1.0 Pro V, en tareas generales de razonamiento visual, OCR y comprensión de tablas y diagramas.


**Phi-3.5-Vision**

Phi-3.5-Vision también es una actualización de Phi-3-Vision y añade compatibilidad con varias imágenes. Puedes considerarla una mejora de la visión: no solo permite ver imágenes, sino también vídeos.

Phi-3.5-vision supera a modelos más grandes, como Claude-3.5 Sonnet y Gemini 1.5 Flash, en tareas de OCR y comprensión de tablas y gráficos, y está a la par en tareas generales de razonamiento sobre conocimiento visual. Admite entradas de varios fotogramas, es decir, permite razonar sobre varias imágenes de entrada


### Phi-3.5-MoE

***Mezcla de expertos(MoE)*** permite preentrenar modelos con muchos menos recursos computacionales, lo que significa que se puede aumentar considerablemente el tamaño del modelo o del conjunto de datos con el mismo presupuesto computacional que un modelo denso. En particular, un modelo MoE debería alcanzar durante el preentrenamiento la misma calidad que su homólogo denso mucho más rápido.

Phi-3.5-MoE consta de 16 módulos expertos de 3.8B cada uno. Phi-3.5-MoE, con solo 6.6B parámetros activos, alcanza un nivel similar al de modelos mucho más grandes en razonamiento, comprensión del lenguaje y matemáticas

Podemos usar el modelo de la familia Phi-3/3.5 en función de distintos escenarios. A diferencia de los LLM, puedes implementar Phi-3/3.5-mini o Phi-3/3.5-Vision en dispositivos de borde.


## Cómo usar los modelos de la familia Phi-3/3.5

Esperamos usar Phi-3/3.5 en distintos escenarios. A continuación, usaremos Phi-3/3.5 en diferentes escenarios.

![phi3](../../../translated_images/es/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferencia mediante API en la nube

**Modelos de Microsoft Foundry**

> **Nota:** GitHub Models se retiró a finales de julio de 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) es su reemplazo directo.

> **Bloqueo por ciclo de vida (verificado el 11 de diciembre de 2026):** Las ofertas alojadas de Phi-3/3.5 se retiraron de Microsoft Foundry. Las ofertas alojadas de sus sucesores Phi-4 se retiran el **17 de enero de 2027**, por lo que no cumplen con la fecha límite de revisión del curso, **11 de junio de 2027** . No las aprovisiones como reemplazos para seis meses. Consulta la [revisión del ciclo de vida del proveedor](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

Las comparaciones siguientes muestran los escenarios didácticos originales, no una recomendación de implementación actual.
Los pesos descargables, los entornos de ejecución locales y el alojamiento de terceros tienen licencias y políticas de soporte distintas; ninguno queda cubierto por la
fecha de retirada de una oferta alojada por Microsoft.
fecha de retirada de una oferta alojada por Microsoft.

- Demostración: comparación de los efectos de Phi-3-mini y Phi-3.5-mini en escenarios en chino

![phi3](../../../translated_images/es/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/es/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Los ejercicios en la nube de texto, visión y MoE siguen bloqueados hasta que se verifique una opción de alojamiento de Phi con soporte durante el período de aprendizaje requerido. Un modelo solo de texto
no puede sustituir a un modelo de visión, y la inferencia con un modelo denso no demuestra el funcionamiento de MoE. El
no puede sustituir a un modelo de visión, y la inferencia con un modelo denso no demuestra el funcionamiento de MoE. El
no puede sustituir a un modelo de visión, y la inferencia con un modelo denso no demuestra el funcionamiento de MoE. El [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
ofrece información de referencia sobre la implementación, pero sus ejemplos también requieren las comprobaciones anteriores de ciclo de vida
y capacidades.


**NVIDIA NIM**

Además del catálogo de modelos en la nube de Microsoft Foundry, también puedes usar [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) para realizar llamadas relacionadas. Puedes visitar NVIDIA NIM para realizar llamadas a la API de la familia Phi-3/3.5. NVIDIA NIM (Microservicios de inferencia de NVIDIA) es un conjunto de microservicios de inferencia acelerada diseñado para ayudar a los desarrolladores a implementar modelos de IA de manera eficiente en diversos entornos, como la nube, los centros de datos y las estaciones de trabajo.

Estas son algunas características clave de NVIDIA NIM:

- **Facilidad de implementación:** NIM permite implementar modelos de IA con un solo comando, lo que facilita su integración en los flujos de trabajo existentes.
- **Rendimiento optimizado:** Aprovecha los motores de inferencia preoptimizados de NVIDIA, como TensorRT y TensorRT-LLM, para garantizar una latencia baja y un alto rendimiento.
- **Escalabilidad:** NIM admite el escalado automático en Kubernetes, lo que le permite gestionar eficazmente cargas de trabajo variables.
- **Seguridad y control:** Las organizaciones pueden mantener el control de sus datos y aplicaciones al alojar los microservicios de NIM en su propia infraestructura administrada.
- **API estándar:** NIM proporciona API estándar del sector, lo que facilita la creación e integración de aplicaciones de IA, como chatbots, asistentes de IA y más.

NIM forma parte de NVIDIA AI Enterprise, cuyo objetivo es simplificar la implementación y puesta en funcionamiento de modelos de IA, garantizando que se ejecuten de forma eficiente en las GPU de NVIDIA.

- Demostración: uso de NVIDIA NIM para llamar a Phi-3.5-Vision-API  [[Haz clic en este enlace](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Ejecución de Phi-3/3.5 localmente
La inferencia en relación con Phi-3, o con cualquier modelo de lenguaje como GPT-3, se refiere al proceso de generar respuestas o predicciones basadas en la entrada que recibe. Cuando proporcionas una instrucción o una pregunta a Phi-3, utiliza su red neuronal entrenada para inferir la respuesta más probable y relevante, analizando los patrones y las relaciones de los datos con los que se entrenó.

**Transformers de Hugging Face**
Hugging Face Transformers es una potente biblioteca diseñada para el procesamiento del lenguaje natural (PLN) y otras tareas de aprendizaje automático. Estos son algunos puntos clave:

1. **Modelos preentrenados**: Proporciona miles de modelos preentrenados que pueden utilizarse para diversas tareas, como la clasificación de texto, el reconocimiento de entidades con nombre, la respuesta a preguntas, el resumen, la traducción y la generación de texto.

2. **Interoperabilidad entre marcos de trabajo**: La biblioteca es compatible con varios marcos de aprendizaje profundo, incluidos PyTorch, TensorFlow y JAX. Esto permite entrenar un modelo en un marco y utilizarlo en otro.

3. **Capacidades multimodales**: Además del PLN, Hugging Face Transformers también admite tareas de visión artificial (p. ej., clasificación de imágenes y detección de objetos) y procesamiento de audio (p. ej., reconocimiento del habla y clasificación de audio).

4. **Facilidad de uso**: La biblioteca ofrece API y herramientas para descargar y ajustar modelos fácilmente, lo que la hace accesible tanto para principiantes como para expertos.

5. **Comunidad y recursos**: Hugging Face cuenta con una comunidad dinámica y documentación, tutoriales y guías exhaustivos para ayudar a los usuarios a empezar y sacar el máximo partido a la biblioteca.
[documentación oficial](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) o su [repositorio de GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Este es el método más utilizado, pero también requiere aceleración por GPU. Al fin y al cabo, escenarios como Vision y MoE requieren muchos cálculos, que se ejecutarán muy lentamente en la CPU si los modelos no están cuantizados.


- Demostración: uso de Transformer para llamar a Phi-3.5-Instruct [Haz clic en este enlace](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demostración: uso de Transformer para llamar a Phi-3.5-Vision [Haz clic en este enlace](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demostración: uso de Transformer para llamar a Phi-3.5-MoE [Haz clic en este enlace](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) es una plataforma diseñada para facilitar la ejecución local de modelos de lenguaje grandes (LLM) en tu equipo. Admite diversos modelos, como Llama 3.1, Phi 3, Mistral y Gemma 2, entre otros. La plataforma simplifica el proceso al agrupar los pesos del modelo, la configuración y los datos en un único paquete, lo que facilita a los usuarios personalizar y crear sus propios modelos. Ollama está disponible para macOS, Linux y Windows. Es una herramienta excelente si quieres experimentar con LLM o implementarlos sin depender de servicios en la nube. Ollama es la opción más directa: solo tienes que ejecutar el siguiente comando.


```bash

ollama run phi3.5

```

### Diagnóstico de texto de Foundry Local

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ejecuta
la inferencia en tu propio hardware, sin una suscripción a la nube ni una clave de API de modelo.
La instalación inicial, las descargas de modelos y las descargas de proveedores de ejecución requieren
una conexión de red y suficiente espacio en disco. Un **proveedor de ejecución** es el
componente de tiempo de ejecución que ejecuta el modelo en una CPU, GPU o NPU.

Este diagnóstico opcional se comprobó con la CLI **0.14.0** y la variante de CPU
almacenada en caché **`Phi-4-mini-instruct-generic-cpu:5`**. Tanto las solicitudes de la CLI como las del SDK de OpenAI
devolvieron texto. La [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
y la [API REST](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
son versiones preliminares: su documentación permite cambios incompatibles sin previo aviso.
**No se ha verificado un período de soporte de seis meses.** Considéralo un diagnóstico de texto actual
y no como la finalización de esta lección ni como sustituto de los laboratorios en la nube.

Instala el entorno de ejecución siguiendo la [guía de configuración de Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Ejecuta lo siguiente en tu máquina nativa, no dentro de Codespaces ni de un contenedor
. En la CLI 0.14.0, inspecciona el servidor existente y el modelo seleccionado:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Si no hay ningún servidor en ejecución, inícialo con `foundry server start`. Si el modelo seleccionado
no está almacenado en caché, revisa primero su licencia, el tamaño de la descarga y el hardware compatible. La descarga es una operación independiente y explícita:
Una vez que el modelo esté almacenado en caché, prueba una solicitud breve. Esto comprueba la generación, no la

```shell
foundry model download phi-4-mini
```

precisión del modelo ni su período de soporte:
A continuación, usa el entorno de Python del curso con el paquete

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

instalado. `openai` Desde la raíz del repositorio, ejecuta el
diagnóstico de Python [El script lee la dirección de bucle local actual del servidor y el ID real del modelo](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

seleccionado por la CLI. No descarga un modelo, no inicia un servidor ni utiliza credenciales de la nube. El puerto puede cambiar entre ejecuciones, así que no copies una dirección antigua.
Si el modelo seleccionado no está almacenado en caché o el servidor no está listo, el script se detiene y muestra una explicación.
Foundry Local utiliza
aquí, no la ruta de la nube
. La clave de marcador de posición solo es necesaria para la interfaz del cliente de OpenAI; no es un secreto de Azure. Sustituir únicamente el punto de conexión no permite trasladar el historial de Responses del curso, los embeddings, las imágenes, los agentes alojados ni los ejercicios de ajuste fino. En este diagnóstico no se validó ningún ejercicio local de visión, MoE o ejecución de herramientas.

ONNX Runtime para GenAI `/v1/chat/completions` ONNX Runtime
`/openai/v1/responses` es un acelerador multiplataforma de aprendizaje automático para inferencia y entrenamiento. ONNX Runtime para IA generativa
GENAI
es una potente herramienta que te ayuda a ejecutar modelos de IA generativa de forma eficiente en diversas plataformas.
¿Qué es ONNX Runtime?
ONNX Runtime es un proyecto de código abierto que permite realizar inferencias de alto rendimiento con modelos de aprendizaje automático. Admite modelos en el formato Open Neural Network Exchange (

**ONNX**

[), que es un estándar para representar modelos de aprendizaje automático. La inferencia con ONNX Runtime puede ofrecer experiencias más rápidas a los clientes y reducir los costos. Es compatible con modelos de marcos de aprendizaje profundo como PyTorch y TensorFlow,](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) Keras, así como con bibliotecas clásicas de aprendizaje automático como scikit-learn, LightGBM, XGBoost, etc. ONNX Runtime es compatible con distintos tipos de hardware, controladores y sistemas operativos, y ofrece un rendimiento óptimo al aprovechar los aceleradores de hardware cuando corresponda, además de optimizar y transformar los grafos. (¿Qué es la IA generativa?) La IA generativa se refiere a sistemas de IA que pueden generar contenido nuevo, como texto, imágenes o música, a partir de los datos con los que se han entrenado. Algunos ejemplos son los modelos de lenguaje como GPT-3 y los modelos de generación de imágenes como Stable Diffusion. La biblioteca ONNX Runtime for GenAI proporciona el ciclo de IA generativa para modelos ONNX, incluida la inferencia con ONNX Runtime, el procesamiento de logits, la búsqueda y el muestreo, y la gestión de la caché KV. 

## ONNX Runtime para GENAI
ONNX Runtime para GENAI amplía las capacidades de ONNX Runtime para admitir modelos de IA generativa. Estas son algunas de sus características clave: (Amplia compatibilidad con plataformas) Funciona en diversas plataformas, como Windows, Linux, macOS, Android e iOS./Compatibilidad con modelos

## Admite muchos modelos populares de IA generativa, como LLaMA, GPT-Neo, BLOOM y más.
Optimización del rendimiento

## Incluye optimizaciones para distintos aceleradores de hardware, como las GPU de NVIDIA, las GPU de AMD y más2.
Facilidad de uso

- **Proporciona API para integrarse fácilmente en aplicaciones y generar texto, imágenes y otros contenidos con un mínimo de código:** Los usuarios pueden llamar a un método de generación de alto nivel
- **o ejecutar cada iteración del modelo en un bucle, generando un token a la vez y, de forma opcional, actualizando los parámetros de generación dentro del bucle.:** ONNX Runtime también admite la búsqueda voraz
- **y la búsqueda de haces, así como el muestreo TopP y TopK para generar secuencias de tokens y el procesamiento de logits integrado, como las penalizaciones por repetición. También puedes añadir fácilmente puntuaciones personalizadas.:** Primeros pasos
- **Para empezar a usar ONNX Runtime para GENAI, puedes seguir estos pasos::** Instala ONNX Runtime:
- Instala las extensiones de IA generativa:() Ejecuta un modelo: aquí tienes un ejemplo sencillo en Python:
- Demostración: uso de ONNX Runtime GenAI para llamar a Phi-3.5-Vision/Otros

## Además de los métodos de referencia de ONNX Runtime, Ollama y Foundry Local, también podemos hacer referencia a modelos cuantizados utilizando los métodos de referencia de modelos que ofrecen distintos fabricantes, como el marco Apple MLX con Apple Metal, Qualcomm QNN con NPU e Intel OpenVINO con CPU
y GPU, etc. También puedes encontrar más contenido en

### Phi-3 Cookbook
```Python
pip install onnxruntime
```
### Más
```Python
pip install onnxruntime-genai
```

### Hemos aprendido los conceptos básicos de la familia Phi-3
```Python
import onnxruntime_genai as og

model = og.Model('path_to_your_model.onnx')

tokenizer = og.Tokenizer(model)

input_text = "Hello, how are you?"

input_tokens = tokenizer.encode(input_text)

output_tokens = model.generate(input_tokens)

output_text = tokenizer.decode(output_tokens)

print(output_text) 
```
### 3.5, pero para aprender más sobre los SLM necesitamos más conocimientos. Puedes encontrar las respuestas en Phi-3 Cookbook. Si quieres aprender más, visita


```python

import onnxruntime_genai as og

model_path = './Your Phi-3.5-vision-instruct ONNX Path'

img_path = './Your Image Path'

model = og.Model(model_path)

processor = model.create_multimodal_processor()

tokenizer_stream = processor.create_stream()

text = "Your Prompt"

prompt = "<|user|>\n"

prompt += "<|image_1|>\n"

prompt += f"{text}<|end|>\n"

prompt += "<|assistant|>\n"

image = og.Images.open(img_path)

inputs = processor(prompt, images=image)

params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=3072)

generator = og.Generator(model, params)

while not generator.is_done():

    generator.compute_logits()
    
    generator.generate_next_token()

    new_token = generator.get_next_tokens()[0]
    
    output = tokenizer_stream.decode(new_token)
    
    print(tokenizer_stream.decode(new_token), end='', flush=True)

```


**Phi-3 Cookbook**

Más/Hemos aprendido los conceptos básicos de la familia Phi-3 [3.5, pero para aprender más sobre los SLM necesitamos más conocimientos. Puedes encontrar las respuestas en Phi-3 Cookbook. Si quieres aprender más, visita](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Phi-3 Cookbook

Más/Hemos aprendido los conceptos básicos de la familia Phi-3 [3.5, pero para aprender más sobre los SLM necesitamos más conocimientos. Puedes encontrar las respuestas en Phi-3 Cookbook. Si quieres aprender más, visita](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->