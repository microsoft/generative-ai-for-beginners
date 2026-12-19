# Desarrollo con los modelos de la familia Meta 

## Introducción 

En esta lección veremos: 

- Explorar los dos modelos principales de la familia Meta: Llama 3.1 y Llama 3.2, además de las alternativas disponibles actualmente que se usan en los ejemplos de código (Llama 3.3 y Llama 4) 
- Comprender los casos de uso y las situaciones para cada modelo 
- Ejemplo de código que muestra las características únicas de cada modelo 


## La familia de modelos Meta 

En esta lección exploraremos 2 modelos de la familia Meta, o «manada de Llama»: Llama 3.1 y Llama 3.2. Los ejemplos de código existentes usan las ofertas alojadas de Llama 3.3 y Llama 4, pero estas siguen bloqueadas durante el período de aprendizaje de seis meses que se describe a continuación.

Estos modelos vienen en distintas variantes y están disponibles en el [catálogo de modelos de Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Nota:** GitHub Models se retiró a finales de julio de 2026. Aquí encontrarás más detalles sobre cómo usar [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) para crear prototipos con modelos de IA.

> **Bloqueo por ciclo de vida (verificado el 11 de diciembre de 2026):** Los modelos alojados `Llama-3.3-70B-Instruct` y `Llama-4-Scout-17B-16E-Instruct` dejan de estar disponibles el **3 de febrero de 2027**, antes de la fecha límite del **11 de junio de 2027** Sus opciones de generación no cambian porque no se ha verificado ningún reemplazo compatible de Meta que cumpla con el horizonte requerido. Consulta la [revisión del ciclo de vida del proveedor](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Esto no implica que se retiren los pesos de Llama que se pueden descargar ni que otro editor sea un reemplazo equivalente para esta lección de Meta.

Para desbloquear el laboratorio alojado, una persona encargada del mantenimiento debe elegir una opción de alojamiento del mismo editor con un ciclo de vida documentado: una implementación aprobada en cómputo administrado o un entorno de ejecución local con soporte independiente. Antes de cambiar el código, confirma la licencia de Llama, los requisitos de aceleradores o hardware local, el costo y los comportamientos de llamadas a herramientas y entrada de imágenes que se usan a continuación. En el calendario verificado no se indica ningún reemplazo para estas ofertas alojadas; no cambies a otro editor ni supongas que descargar los pesos demuestra que el laboratorio alojado sigue funcionando.

No se devolvió ninguna entrada de Meta/Llama en el catálogo de Foundry Local consultado para esta
revisión. No se afirma que exista un sustituto de Foundry Local ni un laboratorio local funcional de herramientas y/visión.
Consulta la [matriz de compatibilidad local](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Variantes de modelos (tal como se presentaron originalmente en esta lección): 
- Llama 3.1 - 70B Instruct (retirado) 
- Llama 3.1 - 405B Instruct (retirado) 
- Llama 3.2 - 11B Vision Instruct (retirado) 
- Llama 3.2 - 90B Vision Instruct (retirado) 

Alternativas disponibles actualmente que se usan en los ejemplos de código: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Nota: Las variantes de Llama 3 mencionadas anteriormente se conservan como referencia histórica y ya no están disponibles en Microsoft Foundry Models.*

## Llama 3.1 

Con 405 mil millones de parámetros, Llama 3.1 pertenece a la categoría de LLM de código abierto. 

El modelo mejora la versión anterior, Llama 3, al ofrecer: 

- Una ventana de contexto más amplia: 128k tokens frente a 8k tokens 
- Más tokens de salida máximos: 4096 frente a 2048 
- Mejor compatibilidad multilingüe, gracias al aumento de tokens de entrenamiento 

Esto permite que Llama 3.1 gestione casos de uso más complejos al crear aplicaciones de IA generativa, entre ellos: 
- Llamadas nativas a funciones: capacidad de llamar a herramientas y funciones externas al flujo de trabajo del LLM
- Mejor rendimiento de RAG, gracias a la ventana de contexto más amplia 
- Generación de datos sintéticos: capacidad de crear datos eficaces para tareas como el ajuste fino 

### Llamadas nativas a funciones 

Llama 3.1 se ha ajustado para ser más eficaz al realizar llamadas a funciones o herramientas. También cuenta con dos herramientas integradas que el modelo puede identificar como necesarias según el mensaje del usuario. Estas herramientas son: 

- **Brave Search** - Se puede usar para obtener información actualizada, como el clima, mediante una búsqueda web 
- **Wolfram Alpha** - Se puede usar para cálculos matemáticos más complejos, sin necesidad de escribir funciones propias. 

También puedes crear tus propias herramientas personalizadas que el LLM pueda invocar. 

En el ejemplo de código siguiente: 

- Definimos las herramientas disponibles (brave_search, wolfram_alpha) en el mensaje del sistema. 
- Enviamos un mensaje del usuario que pregunta por el clima en una ciudad determinada. 
- El LLM responderá con una llamada a la herramienta Brave Search, que tendrá un aspecto similar a este `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Nota: Este ejemplo solo realiza la llamada a la herramienta. Si quieres obtener los resultados, tendrás que crear una cuenta gratuita en la página de la API de Brave y definir la función.

```python 
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Meta-Llama-3.1-405B-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-3.3-70B-Instruct, a currently available alternative, instead
model_name = "Llama-3.3-70B-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)


tool_prompt=f"""
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

Environment: ipython
Tools: brave_search, wolfram_alpha
Cutting Knowledge Date: December 2023
Today Date: 23 July 2024

You are a helpful assistant<|eot_id|>
"""

messages = [
    {"role": "system", "content": tool_prompt},
    {"role": "user", "content": "What is the weather in Stockholm?"},

]

response = client.chat.completions.create(messages=messages, model=model_name)

print(response.choices[0].message.content)
```

## Llama 3.2 

A pesar de ser un LLM, una limitación de Llama 3.1 es su falta de multimodalidad; es decir, la incapacidad de usar distintos tipos de entrada, como imágenes, en los mensajes y de proporcionar respuestas. Esta capacidad es una de las características principales de Llama 3.2. Entre sus características también se incluyen: 

- Multimodalidad: capacidad de analizar mensajes de texto e imágenes 
- Variantes de tamaño pequeño a mediano (11B y 90B) - esto ofrece opciones de implementación flexibles, 
- Variantes solo de texto (1B y 3B) - esto permite implementar el modelo en dispositivos periféricos / móviles y ofrece una latencia baja 

La compatibilidad multimodal representa un gran avance en el mundo de los modelos de código abierto. El ejemplo de código siguiente usa tanto una imagen como un mensaje de texto para analizar la imagen. Como Llama 3.2 90B Vision Instruct se ha retirado, el ejemplo usa `Llama-4-Scout-17B-16E-Instruct`, una alternativa multimodal nativa que está disponible actualmente. 


### Compatibilidad multimodal (concepto de Llama 3.2; el ejemplo usa `Llama-4-Scout-17B-16E-Instruct`)

```python 
import base64
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Llama-3.2-90B-Vision-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-4-Scout-17B-16E-Instruct, a currently available natively multimodal alternative, instead
model_name = "Llama-4-Scout-17B-16E-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)

# Images are sent as a base64-encoded data URL inside the user message
with open("sample.jpg", "rb") as image_file:
    image_data = base64.b64encode(image_file.read()).decode("utf-8")

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that describes images in detail.",
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}",
                        "detail": "low",
                    },
                },
            ],
        },
    ],
    model=model_name,
)

print(response.choices[0].message.content)
```

## El aprendizaje no termina aquí: sigue adelante

Cuando termines esta lección, visita nuestra [colección de aprendizaje de IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para seguir ampliando tus conocimientos sobre IA generativa!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->