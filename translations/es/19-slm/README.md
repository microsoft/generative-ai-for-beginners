# Introducción a los Modelos de Lenguaje Pequeños para IA Generativa para Principiantes
La IA generativa es un campo fascinante de la inteligencia artificial que se centra en crear sistemas capaces de generar contenido nuevo. Este contenido puede variar desde texto e imágenes hasta música e incluso entornos virtuales completos. Una de las aplicaciones más emocionantes de la IA generativa es en el ámbito de los modelos de lenguaje.

## ¿Qué son los Modelos de Lenguaje Pequeños?

Un Modelo de Lenguaje Pequeño (SLM) representa una variante reducida de un modelo de lenguaje grande (LLM), aprovechando muchos de los principios arquitectónicos y técnicas de los LLM, mientras exhibe una huella computacional significativamente reducida. 

Los SLM son un subconjunto de modelos de lenguaje diseñados para generar texto similar al humano. A diferencia de sus contrapartes más grandes, como GPT-4, los SLM son más compactos y eficientes, lo que los hace ideales para aplicaciones donde los recursos computacionales son limitados. A pesar de su tamaño más pequeño, todavía pueden realizar una variedad de tareas. Normalmente, los SLM se construyen comprimiendo o destilando LLM, con el objetivo de conservar una parte sustancial de la funcionalidad y habilidades lingüísticas del modelo original. Esta reducción en el tamaño del modelo disminuye la complejidad general, haciendo que los SLM sean más eficientes tanto en términos de uso de memoria como de requisitos computacionales. A pesar de estas optimizaciones, los SLM pueden seguir realizando una amplia gama de tareas de procesamiento de lenguaje natural (PLN):

- Generación de Texto: Crear oraciones o párrafos coherentes y contextualmente relevantes.
- Completar Texto: Predecir y completar oraciones basadas en un aviso dado.
- Traducción: Convertir texto de un idioma a otro.
- Resumen: Condensar textos largos en resúmenes más cortos y digeribles.

Aunque con algunos compromisos en desempeño o profundidad de comprensión en comparación con sus contrapartes más grandes. 

## ¿Cómo Funcionan los Modelos de Lenguaje Pequeños?
Los SLM se entrenan con grandes cantidades de datos textuales. Durante el entrenamiento, aprenden los patrones y estructuras del lenguaje, lo que les permite generar texto que sea gramaticalmente correcto y contextualmente apropiado. El proceso de entrenamiento implica:

- Recolección de Datos: Reunir grandes conjuntos de datos de texto de diversas fuentes.
- Preprocesamiento: Limpiar y organizar los datos para hacerlos adecuados para el entrenamiento.
- Entrenamiento: Usar algoritmos de aprendizaje automático para enseñar al modelo a entender y generar texto.
- Ajuste Fino: Ajustar el modelo para mejorar su desempeño en tareas específicas.

El desarrollo de SLM está alineado con la creciente necesidad de modelos que puedan desplegarse en entornos con recursos limitados, como dispositivos móviles o plataformas de computación en el borde (edge computing), donde los LLM a gran escala pueden ser imprácticos debido a sus altos requerimientos de recursos. Al enfocarse en la eficiencia, los SLM equilibran desempeño con accesibilidad, permitiendo una aplicación más amplia en diversos dominios.

![slm](../../../translated_images/es/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Objetivos de Aprendizaje

En esta lección, esperamos introducir el conocimiento de los SLM y combinarlo con Microsoft Phi-3 para explorar diferentes escenarios en contenido textual, visión y MoE.

Al final de esta lección, deberías ser capaz de responder las siguientes preguntas:

- ¿Qué es un SLM?
- ¿Cuál es la diferencia entre SLM y LLM?
- ¿Qué es la Familia Microsoft Phi-3/3.5?
- ¿Cómo ejecutar inferencias con la Familia Microsoft Phi-3/3.5?

¿Listo? Empecemos.

## Las Distinciones entre los Modelos de Lenguaje Grandes (LLMs) y los Modelos de Lenguaje Pequeños (SLMs)

Tanto los LLM como los SLM se construyen sobre principios fundamentales de aprendizaje automático probabilístico, siguiendo enfoques similares en su diseño arquitectónico, metodologías de entrenamiento, procesos de generación de datos y técnicas de evaluación de modelos. Sin embargo, varios factores clave diferencian estos dos tipos de modelos.

## Aplicaciones de los Modelos de Lenguaje Pequeños

Los SLM tienen una amplia gama de aplicaciones, incluyendo:

- Chatbots: Proporcionar soporte al cliente y entablar conversaciones con los usuarios.
- Creación de Contenido: Ayudar a escritores generando ideas o incluso redactando artículos completos.
- Educación: Ayudar a estudiantes con tareas escritas o aprendizaje de nuevos idiomas.
- Accesibilidad: Crear herramientas para personas con discapacidades, como sistemas de texto a voz.

**Tamaño**
  
Una distinción principal entre los LLM y los SLM reside en la escala de los modelos. Los LLM, como ChatGPT (GPT-4), pueden tener aproximadamente 1.76 billones de parámetros, mientras que los SLM de código abierto como Mistral 7B están diseñados con muchos menos parámetros—aproximadamente 7 mil millones. Esta disparidad se debe principalmente a diferencias en la arquitectura del modelo y en los procesos de entrenamiento. Por ejemplo, ChatGPT emplea un mecanismo de autoatención dentro de un marco codificador-decodificador, mientras que Mistral 7B utiliza atención de ventana deslizante, lo que permite un entrenamiento más eficiente dentro de un modelo solo decodificador. Esta variación arquitectónica tiene profundas implicaciones para la complejidad y el desempeño de estos modelos.

**Comprensión**

Los SLM suelen estar optimizados para el desempeño en dominios específicos, haciéndolos altamente especialistas pero potencialmente limitados en su capacidad para proporcionar entendimiento contextual amplio a través de múltiples campos del conocimiento. En contraste, los LLM apuntan a simular una inteligencia similar a la humana a un nivel más integral. Entrenados con vastos y diversos conjuntos de datos, los LLM están diseñados para rendir bien en una variedad de dominios, ofreciendo mayor versatilidad y adaptabilidad. En consecuencia, los LLM son más adecuados para una gama más amplia de tareas posteriores, como procesamiento de lenguaje natural y programación.

**Computación**

El entrenamiento y despliegue de los LLM son procesos intensivos en recursos, que a menudo requieren una infraestructura computacional significativa, incluyendo clústeres de GPU a gran escala. Por ejemplo, entrenar un modelo como ChatGPT desde cero puede necesitar miles de GPUs durante períodos prolongados. En contraste, los SLM, con su menor cantidad de parámetros, son más accesibles en términos de recursos computacionales. Modelos como Mistral 7B pueden ser entrenados y ejecutados en máquinas locales con capacidades moderadas de GPU, aunque el entrenamiento aún requiere varias horas utilizando múltiples GPUs.

**Sesgo**

El sesgo es un problema conocido en los LLM, principalmente debido a la naturaleza de los datos de entrenamiento. Estos modelos a menudo se basan en datos crudos, disponibles públicamente en internet, que pueden subrepresentar o malrepresentar ciertos grupos, introducir etiquetado erróneo o reflejar sesgos lingüísticos influenciados por dialectos, variaciones geográficas y reglas gramaticales. Además, la complejidad de las arquitecturas de LLM puede involuntariamente exacerbar el sesgo, que puede pasar desapercibido sin un ajuste fino cuidadoso. Por otro lado, los SLM, entrenados con conjuntos de datos más limitados y específicos de dominio, son inherentemente menos susceptibles a tales sesgos, aunque no están completamente exentos de ellos.

**Inferencia**

El tamaño reducido de los SLM les otorga una ventaja significativa en términos de velocidad de inferencia, permitiéndoles generar salidas de manera eficiente en hardware local sin la necesidad de procesamiento paralelo extenso. En contraste, los LLM, debido a su tamaño y complejidad, a menudo requieren recursos computacionales paralelos sustanciales para lograr tiempos de inferencia aceptables. La presencia de múltiples usuarios concurrentes ralentiza aún más los tiempos de respuesta de los LLM, especialmente cuando se despliegan a gran escala.

En resumen, aunque tanto los LLM como los SLM comparten una base fundamental en el aprendizaje automático, difieren significativamente en términos de tamaño del modelo, requerimientos de recursos, comprensión contextual, susceptibilidad a sesgos y velocidad de inferencia. Estas diferencias reflejan su idoneidad respectiva para distintos casos de uso, siendo los LLM más versátiles pero exigentes en recursos, y los SLM ofreciendo eficiencia más específica de dominio con menores demandas computacionales.

***Nota: En esta lección, presentaremos SLM usando Microsoft Phi-3 / 3.5 como ejemplo.***

## Introducción a la Familia Phi-3 / Phi-3.5

La Familia Phi-3 / 3.5 se enfoca principalmente en escenarios de aplicación de texto, visión y Agente (MoE):

### Phi-3 / 3.5 Instruct

Principalmente para generación de texto, finalización de chat y extracción de información de contenido, etc.

**Phi-3-mini**

El modelo de lenguaje de 3.8B está disponible en Microsoft Foundry, Hugging Face y Ollama. Los modelos Phi-3 superan significativamente en rendimiento a modelos de lenguaje de tamaño igual o mayor en benchmarks clave (ver números de benchmark abajo, números más altos son mejores). Phi-3-mini supera a modelos del doble de su tamaño, mientras que Phi-3-small y Phi-3-medium superan a modelos más grandes, incluyendo GPT-3.5.

**Phi-3-small & medium**

Con solo 7B de parámetros, Phi-3-small supera a GPT-3.5T en una variedad de benchmarks de lenguaje, razonamiento, codificación y matemáticas.

El Phi-3-medium con 14B de parámetros continúa esta tendencia y supera al Gemini 1.0 Pro.

**Phi-3.5-mini**

Podemos considerarlo como una mejora de Phi-3-mini. Aunque los parámetros permanecen igual, mejora la capacidad para soportar múltiples idiomas (soporta más de 20 idiomas: árabe, chino, checo, danés, holandés, inglés, finlandés, francés, alemán, hebreo, húngaro, italiano, japonés, coreano, noruego, polaco, portugués, ruso, español, sueco, tailandés, turco, ucraniano) y añade soporte más fuerte para contextos largos.

Phi-3.5-mini con 3.8B de parámetros supera a modelos de lenguaje del mismo tamaño y está a la par con modelos del doble de tamaño.

### Phi-3 / 3.5 Vision

Podemos pensar que el modelo Instruct de Phi-3/3.5 es la capacidad de Phi para entender, y Vision es lo que le da a Phi ojos para comprender el mundo.


**Phi-3-Vision**

Phi-3-vision, con solo 4.2B de parámetros, continúa esta tendencia y supera a modelos más grandes como Claude-3 Haiku y Gemini 1.0 Pro V en tareas generales de razonamiento visual, OCR y comprensión de tablas y diagramas.


**Phi-3.5-Vision**

Phi-3.5-Vision es también una mejora de Phi-3-Vision, añadiendo soporte para múltiples imágenes. Se puede considerar como una mejora en visión: no solo puede ver imágenes, sino también videos.

Phi-3.5-vision supera a modelos más grandes como Claude-3.5 Sonnet y Gemini 1.5 Flash en tareas de OCR, entendimiento de tablas y gráficos, y está a la par en tareas generales de razonamiento visual. Soporta entrada multi-frame, es decir, razonamiento sobre múltiples imágenes de entrada.


### Phi-3.5-MoE

***Mixture of Experts (MoE)*** permite que los modelos se preentrenen con mucho menos cómputo, lo que significa que puedes escalar dramáticamente el tamaño del modelo o del conjunto de datos con el mismo presupuesto computacional que un modelo denso. En particular, un modelo MoE debería alcanzar la misma calidad que su contraparte densa mucho más rápido durante el preentrenamiento.

Phi-3.5-MoE comprende 16 módulos expertos de 3.8B. Phi-3.5-MoE con solo 6.6B de parámetros activos logra un nivel similar de razonamiento, comprensión del lenguaje y matemáticas que modelos mucho más grandes.

Podemos usar el modelo de la Familia Phi-3/3.5 basado en diferentes escenarios. A diferencia de los LLM, puedes desplegar Phi-3/3.5-mini o Phi-3/3.5-Vision en dispositivos edge.


## Cómo usar los modelos de la Familia Phi-3/3.5

Esperamos usar Phi-3/3.5 en diferentes escenarios. A continuación, usaremos Phi-3/3.5 basado en diferentes escenarios.

![phi3](../../../translated_images/es/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferencia a través de APIs en la Nube

**Modelos Microsoft Foundry**

> **Nota:** Los Modelos GitHub se retiraron a finales de julio de 2026. [Modelos Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) es el reemplazo directo.

> **Nota:** Toda la familia Phi-3/3.5 (variantes Instruct, Vision y MoE) fue retirada del catálogo de Modelos Microsoft Foundry el 30-08-2025. Usa `Phi-4` (Instruct) o `Phi-4-mini-instruct` allí en su lugar — los ejemplos de Phi-3/3.5 aquí abajo siguen funcionando vía Hugging Face, Ollama, ONNX Runtime y NVIDIA NIM.

Microsoft Foundry Models ahora proporciona los sucesores Phi-4. Usa `Phi-4` o `Phi-4-mini-instruct` en lugar de los modelos Phi-3/3.5 retirados al seguir los ejemplos de API en la nube.

- Demo: Comparación de los efectos de Phi-3-mini y Phi-3.5-mini en escenarios en chino

![phi3](../../../translated_images/es/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/es/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Si deseas usar modelos de visión (multimodales) en la nube, usa `Phi-4-multimodal-instruct` disponible actualmente a través de Microsoft Foundry en lugar de los modelos Phi-3/3.5 Vision retirados; para tareas textuales usa `Phi-4` o `Phi-4-mini-instruct`. El modelo Phi-3.5 MoE ha sido retirado de Microsoft Foundry, así que usa las otras opciones descritas en esta lección (por ejemplo, Hugging Face) si quieres experimentar con él. Si te interesa, puedes leer el Phi Cookbook para aprender a llamar modelos Phi a través de Microsoft Foundry [Haz clic en este enlace](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Además del catálogo de modelos en la nube Microsoft Foundry Models, también puedes usar [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) para completar llamadas relacionadas. Puedes visitar NVIDIA NIM para completar las llamadas API de la Familia Phi-3/3.5. NVIDIA NIM (NVIDIA Inference Microservices) es un conjunto de microservicios de inferencia acelerada diseñados para ayudar a los desarrolladores a desplegar modelos de IA de manera eficiente en diversos entornos, incluyendo nubes, centros de datos y estaciones de trabajo.

Aquí hay algunas características clave de NVIDIA NIM:

- **Facilidad de Despliegue:** NIM permite el despliegue de modelos de IA con un solo comando, lo que facilita su integración en flujos de trabajo existentes.
- **Rendimiento Optimizado:** Utiliza los motores de inferencia preoptimizados de NVIDIA, como TensorRT y TensorRT-LLM, para asegurar baja latencia y alto rendimiento.
- **Escalabilidad:** NIM soporta escalado automático en Kubernetes, lo que le permite manejar cargas de trabajo variables de manera eficiente.
- **Seguridad y Control:** Las organizaciones pueden mantener el control sobre sus datos y aplicaciones al alojar los microservicios NIM en su propia infraestructura gestionada.
- **APIs Estándar:** NIM proporciona APIs estándar de la industria, facilitando la construcción e integración de aplicaciones de IA como chatbots, asistentes de IA y más.

NIM es parte de NVIDIA AI Enterprise, que tiene como objetivo simplificar el despliegue y la operacionalización de modelos de IA, asegurando que funcionen eficientemente en GPUs de NVIDIA.

- Demo: Usando NVIDIA NIM para llamar a Phi-3.5-Vision-API [[Haz clic en este enlace](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Ejecutando Phi-3/3.5 Localmente
La inferencia en relación con Phi-3, o cualquier modelo de lenguaje como GPT-3, se refiere al proceso de generar respuestas o predicciones basadas en la entrada que recibe. Cuando proporcionas un aviso o pregunta a Phi-3, utiliza su red neuronal entrenada para inferir la respuesta más probable y relevante analizando patrones y relaciones en los datos con los que fue entrenado.

**Hugging Face Transformer**
Hugging Face Transformers es una biblioteca poderosa diseñada para procesamiento de lenguaje natural (NLP) y otras tareas de aprendizaje automático. Aquí algunos puntos clave sobre ella:

1. **Modelos Preentrenados**: Proporciona miles de modelos preentrenados que pueden usarse para tareas diversas como clasificación de texto, reconocimiento de entidades nombradas, preguntas y respuestas, resumen, traducción y generación de texto.

2. **Interoperabilidad de Frameworks**: La biblioteca soporta múltiples frameworks de aprendizaje profundo, incluyendo PyTorch, TensorFlow y JAX. Esto permite entrenar un modelo en un framework y usarlo en otro.

3. **Capacidades Multimodales:** Además de NLP, Hugging Face Transformers también soporta tareas en visión por computadora (por ejemplo, clasificación de imágenes, detección de objetos) y procesamiento de audio (por ejemplo, reconocimiento de voz, clasificación de audio).

4. **Facilidad de Uso:** La biblioteca ofrece APIs y herramientas para descargar y ajustar modelos fácilmente, haciéndola accesible tanto para principiantes como para expertos.

5. **Comunidad y Recursos:** Hugging Face tiene una comunidad vibrante y documentación extensa, tutoriales y guías para ayudar a los usuarios a comenzar y aprovechar al máximo la biblioteca.
[documentación oficial](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) o su [repositorio de GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Este es el método más comúnmente utilizado, pero también requiere aceleración por GPU. Después de todo, escenarios como Visión y MoE requieren muchos cálculos, los cuales serán muy lentos en CPU si no están cuantificados.


- Demo: Usando Transformer para llamar a Phi-3.5-Instruct [Haz clic en este enlace](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Usando Transformer para llamar a Phi-3.5-Vision [Haz clic en este enlace](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Usando Transformer para llamar a Phi-3.5-MoE [Haz clic en este enlace](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) es una plataforma diseñada para facilitar la ejecución local de grandes modelos de lenguaje (LLMs) en tu máquina. Soporta varios modelos como Llama 3.1, Phi 3, Mistral y Gemma 2, entre otros. La plataforma simplifica el proceso al empaquetar pesos del modelo, configuración y datos en un solo paquete, facilitando a los usuarios personalizar y crear sus propios modelos. Ollama está disponible para macOS, Linux y Windows. Es una gran herramienta si deseas experimentar o desplegar LLMs sin depender de servicios en la nube. Ollama es la forma más directa, solo necesitas ejecutar el siguiente comando.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) es el entorno de ejecución sin conexión y en dispositivo de Microsoft para ejecutar modelos como Phi completamente en tu propio hardware - no requiere suscripción a Azure, clave API ni conexión a red. Selecciona automáticamente el mejor proveedor de ejecución disponible (NPU, GPU o CPU) y expone un endpoint compatible con OpenAI, de modo que el código existente de `openai`/Azure AI Inference SDK pueda apuntar a él con cambios mínimos. Consulta la [documentación de Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) para empezar.

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

O usa directamente el SDK en Python:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime para GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) es un acelerador multiplataforma para inferencia y entrenamiento de aprendizaje automático. ONNX Runtime para Generative AI (GENAI) es una herramienta potente que te ayuda a ejecutar modelos de IA generativa de manera eficiente en varias plataformas.

## ¿Qué es ONNX Runtime?
ONNX Runtime es un proyecto de código abierto que permite inferencia de alto rendimiento de modelos de aprendizaje automático. Soporta modelos en el formato Open Neural Network Exchange (ONNX), que es un estándar para representar modelos de aprendizaje automático. La inferencia con ONNX Runtime puede ofrecer experiencias más rápidas para el usuario y reducir costos, soportando modelos de frameworks de aprendizaje profundo como PyTorch y TensorFlow/Keras, así como de bibliotecas clásicas de aprendizaje automático como scikit-learn, LightGBM, XGBoost, etc. ONNX Runtime es compatible con diferentes hardware, controladores y sistemas operativos, y proporciona rendimiento óptimo aprovechando aceleradores de hardware donde sea aplicable junto con optimizaciones y transformaciones de grafos.

## ¿Qué es la IA Generativa?
La IA generativa se refiere a sistemas de IA que pueden generar contenido nuevo, como texto, imágenes o música, basándose en los datos con los que han sido entrenados. Ejemplos incluyen modelos de lenguaje como GPT-3 y modelos de generación de imágenes como Stable Diffusion. La biblioteca ONNX Runtime para GenAI provee el ciclo de IA generativa para modelos ONNX, incluyendo inferencia con ONNX Runtime, procesamiento de logits, búsqueda y muestreo, y gestión de caché KV.

## ONNX Runtime para GENAI
ONNX Runtime para GENAI extiende las capacidades de ONNX Runtime para soportar modelos de IA generativa. Aquí algunas características clave:

- **Amplio Soporte de Plataformas:** Funciona en varias plataformas, incluyendo Windows, Linux, macOS, Android e iOS.
- **Soporte de Modelos:** Soporta muchos modelos populares de IA generativa, como LLaMA, GPT-Neo, BLOOM y más.
- **Optimización de Rendimiento:** Incluye optimizaciones para diversos aceleradores de hardware como GPUs NVIDIA, GPUs AMD y más.
- **Facilidad de Uso:** Proporciona APIs para integración sencilla en aplicaciones, permitiendo generar texto, imágenes y otro contenido con código mínimo.
- Los usuarios pueden llamar a un método de alto nivel generate(), o ejecutar cada iteración del modelo en un bucle, generando un token a la vez y opcionalmente actualizando parámetros de generación dentro del bucle.
- ONNX Runtime también soporta búsqueda greedy/beam y muestreo TopP, TopK para generar secuencias de tokens y procesamiento de logits incorporado como penalizaciones por repetición. También puedes añadir fácilmente puntuación personalizada.

## Comenzando
Para comenzar con ONNX Runtime para GENAI, puedes seguir estos pasos:

### Instalar ONNX Runtime:
```Python
pip install onnxruntime
```
### Instalar las Extensiones de IA Generativa:
```Python
pip install onnxruntime-genai
```

### Ejecutar un Modelo: Aquí un ejemplo simple en Python:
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
### Demo: Usando ONNX Runtime GenAI para llamar a Phi-3.5-Vision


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


**Otros**

Además de los métodos de referencia ONNX Runtime, Ollama y Foundry Local, también podemos completar la referencia de modelos cuantitativos basados en los métodos de referencia de modelos proporcionados por diferentes fabricantes. Como el framework Apple MLX con Apple Metal, Qualcomm QNN con NPU, Intel OpenVINO con CPU/GPU, etc. También puedes obtener más contenido en el [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Más

Hemos aprendido los conceptos básicos de la familia Phi-3/3.5, pero para aprender más sobre SLM necesitamos más conocimientos. Puedes encontrar las respuestas en el Phi-3 Cookbook. Si quieres saber más, visita el [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->