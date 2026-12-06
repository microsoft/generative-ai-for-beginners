# Creando prompts avanzados

[![Creando Prompts Avanzados](../../../translated_images/es/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Recapitulemos algunos aprendizajes del capítulo anterior:

> La _ingeniería_ de prompts es el proceso por el cual **guiamos al modelo hacia respuestas más relevantes** proporcionando instrucciones o contexto más útiles.

También hay dos pasos para escribir prompts: construir el prompt, proporcionando contexto relevante, y la _optimización_, cómo mejorar gradualmente el prompt.

En este punto, tenemos un entendimiento básico de cómo escribir prompts, pero necesitamos profundizar. En este capítulo, pasarás de probar varios prompts a entender por qué un prompt es mejor que otro. Aprenderás cómo construir prompts siguiendo algunas técnicas básicas que se pueden aplicar a cualquier LLM.

## Introducción

En este capítulo cubriremos los siguientes temas:

- Amplía tu conocimiento de la ingeniería de prompts aplicando diferentes técnicas a tus prompts.
- Configurar tus prompts para variar la salida.

## Objetivos de aprendizaje

Después de completar esta lección, serás capaz de:

- Aplicar técnicas de ingeniería de prompts que mejoran el resultado de tus prompts.
- Realizar promptings que sean variados o deterministas.

## Ingeniería de prompts

La ingeniería de prompts es el proceso de crear prompts que produzcan el resultado deseado. Hay más en la ingeniería de prompts que simplemente escribir un prompt de texto. La ingeniería de prompts no es una disciplina de ingeniería, es más bien un conjunto de técnicas que puedes aplicar para obtener el resultado deseado.

### Un ejemplo de un prompt

Tomemos un prompt básico como este:

> Genera 10 preguntas sobre geografía.

En este prompt, en realidad estás aplicando un conjunto de diferentes técnicas de prompt.

Desglosemos esto.

- **Contexto**, especificas que debe ser sobre "geografía".
- **Limitar la salida**, quieres no más de 10 preguntas.

### Limitaciones del prompting simple

Puede que obtengas o no el resultado deseado. Obtendrás tus preguntas generadas, pero la geografía es un tema amplio y puede que no obtengas lo que quieres debido a las siguientes razones:

- **Tema amplio**, no sabes si será sobre países, capitales, ríos, etc.
- **Formato**, ¿qué pasa si quieres que las preguntas tengan un formato específico?

Como ves, hay mucho que considerar cuando creas prompts.

Hasta ahora, hemos visto un ejemplo de prompt simple, pero la IA generativa es capaz de mucho más para ayudar a personas en una variedad de roles e industrias. Exploremos algunas técnicas básicas a continuación.

### Técnicas para hacer prompting

Primero, necesitamos entender que el prompting es una propiedad _emergente_ de un LLM, lo que significa que no es una función incorporada en el modelo sino algo que descubrimos al usar el modelo.

Hay algunas técnicas básicas que podemos usar para hacer prompting a un LLM. Vamos a explorarlas.

- **Prompting sin ejemplos (zero-shot)**, esta es la forma más básica de prompting. Es un prompt único solicitando una respuesta del LLM basada únicamente en sus datos de entrenamiento.
- **Prompting con pocos ejemplos (few-shot)**, este tipo de prompting guía al LLM proporcionando uno o más ejemplos en los que puede apoyarse para generar su respuesta.
- **Cadena de pensamiento (chain-of-thought)**, este tipo de prompting indica al LLM cómo dividir un problema en pasos.
- **Conocimiento generado**, para mejorar la respuesta de un prompt, puedes proporcionar hechos o conocimientos generados además de tu prompt.
- **De menor a mayor (least to most)**, como cadena de pensamiento, esta técnica trata de descomponer un problema en una serie de pasos y luego pedir que se realicen en orden.
- **Auto-mejora (self-refine)**, esta técnica trata de criticar la salida del LLM y luego pedirle que la mejore.
- **Prompting mayéutico (maieutic prompting)**. Aquí lo que quieres es asegurarte de que la respuesta del LLM sea correcta y le pides que explique varias partes de la respuesta. Es una forma de auto-mejora.

### Prompting sin ejemplos (zero-shot)

Este estilo de prompting es muy simple, consiste en un solo prompt. Esta técnica es probablemente la que estás usando mientras comienzas a aprender sobre los LLM. Aquí tienes un ejemplo:

- Prompt: "¿Qué es Álgebra?"
- Respuesta: "El álgebra es una rama de las matemáticas que estudia los símbolos matemáticos y las reglas para manipular estos símbolos."

### Prompting con pocos ejemplos (few-shot)

Este estilo de prompting ayuda al modelo proporcionando algunos ejemplos junto con la solicitud. Consiste en un solo prompt con datos adicionales específicos de la tarea. Aquí tienes un ejemplo:

- Prompt: "Escribe un poema al estilo de Shakespeare. Aquí tienes algunos ejemplos de sonetos shakesperianos:
  Soneto 18: '¿Debería compararte con un día de verano? Eres más hermoso y más templado...'
  Soneto 116: 'No permitamos impedimentos en la unión de verdaderas almas. El amor no es amor que cambia cuando encuentra cambios...'
  Soneto 132: 'Amo tus ojos, y ellos, apiadándose de mí, sabiendo que tu corazón me atormenta con desprecio,...'
  Ahora, escribe un soneto sobre la belleza de la luna."
- Respuesta: "Sobre el cielo, la luna brilla suavemente, con luz plateada que arroja su dulce gracia,..."

Los ejemplos proporcionan al LLM el contexto, formato o estilo de la salida deseada. Ayudan al modelo a entender la tarea específica y generar respuestas más precisas y relevantes.

### Cadena de pensamiento (chain-of-thought)

La cadena de pensamiento es una técnica muy interesante ya que se trata de guiar al LLM a través de una serie de pasos. La idea es instruir al LLM de forma que entienda cómo hacer algo. Considera el siguiente ejemplo, con y sin cadena de pensamiento:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

El LLM responde con 5, lo cual es incorrecto. La respuesta correcta es 1 manzana, dado el cálculo (5 -3 -2 + 1 = 1).

Entonces, ¿cómo podemos enseñar al LLM a hacer esto correctamente?

Probemos con cadena de pensamiento. Aplicar cadena de pensamiento significa:

1. Dar al LLM un ejemplo similar.
1. Mostrar el cálculo y cómo calcularlo correctamente.
1. Proporcionar el prompt original.

Así es como:

- Prompt: "Lisa tiene 7 manzanas, tira 1 manzana, da 4 manzanas a Bart y Bart devuelve una:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice tiene 5 manzanas, tira 3, da 2 a Bob y Bob devuelve una, ¿cuántas manzanas tiene Alice?"
  Respuesta: 1

Nótese cómo escribimos prompts sustancialmente más largos con otro ejemplo, un cálculo y luego el prompt original y llegamos a la respuesta correcta 1.

Como ves, la cadena de pensamiento es una técnica muy poderosa.

### Conocimiento generado

Muchas veces cuando quieres construir un prompt, quieres hacerlo usando los datos de tu propia empresa. Quieres que parte del prompt provenga de la empresa y la otra parte sea el prompt real que te interesa.

Como ejemplo, así puede verse tu prompt si estás en el negocio de seguros:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Arriba, ves cómo el prompt se construye usando una plantilla. En la plantilla hay varias variables, denotadas por `{{variable}}`, que serán reemplazadas por valores reales de una API de la empresa.

Aquí hay un ejemplo de cómo podría verse el prompt una vez que las variables han sido reemplazadas por contenido de tu empresa:

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- Car, cheap, 500 USD
- Car, expensive, 1100 USD
- Home, cheap, 600 USD
- Home, expensive, 1200 USD
- Life, cheap, 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000
Requirements: Car, Home, and Life insurance
```

Ejecutar este prompt a través de un LLM producirá una respuesta como esta:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Como puedes ver, también sugiere el seguro de Vida, lo que no debería. Este resultado indica que necesitamos optimizar el prompt cambiando el prompt para que sea más claro sobre lo que puede permitir. Después de algo de _prueba y error_, llegamos al siguiente prompt:

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- type: Car, cheap, cost: 500 USD
- type: Car, expensive, cost: 1100 USD
- type: Home, cheap, cost: 600 USD
- type: Home, expensive, cost: 1200 USD
- type: Life, cheap, cost: 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000 restrict choice to types: Car, Home
```

Nota cómo añadir _tipo_ y _costo_ y también usar la palabra clave _restringir_ ayuda al LLM a entender lo que queremos.

Ahora obtenemos la siguiente respuesta:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

El punto de este ejemplo era mostrar que aunque usamos una técnica básica como _conocimiento generado_, aún necesitamos optimizar el prompt en la mayoría de los casos para obtener el resultado deseado.

### De menor a mayor (least-to-most)

La idea con el prompting de De menor a mayor es dividir un problema mayor en subproblemas. De esa forma, ayudas a guiar al LLM sobre cómo "conquistar" el problema mayor. Un buen ejemplo podría ser para ciencia de datos donde puedes pedir al LLM que dividida un problema así:

> Prompt: ¿Cómo realizar ciencia de datos en 5 pasos?

Con tu asistente de IA respondiendo con:

1. Recopilar datos
1. Limpiar datos
1. Analizar datos
1. Graficar datos
1. Presentar datos

### Auto-mejora, criticar los resultados

Con las IA generativas y los LLM, no puedes confiar ciegamente en la salida. Necesitas verificarla. Después de todo, el LLM sólo te presenta qué es lo siguiente más probable que decir, no lo que es correcto. Por lo tanto, una buena idea es pedir al LLM que se critique a sí mismo, lo que nos lleva a la técnica de auto-mejora.

Cómo funciona es que sigues los siguientes pasos:

1. Prompt inicial pidiendo al LLM resolver un problema
1. El LLM responde
1. Criticas la respuesta y pides a la IA mejorarla
1. El LLM responde nuevamente, esta vez considerando la crítica y sugiere soluciones que se le ocurrieron

Puedes repetir este proceso tantas veces como quieras.

Aquí un ejemplo usando esta técnica:

> Prompt: "Crea una API web en Python con rutas productos y clientes"

Respuesta de IA:

```python
import flask
app = Flask(__name__)

@app.route('/products')
def products():
    return 'Products'

@app.route('/customers')
def customers():
    return 'Customers'
```

> Prompt: sugiere 3 mejoras del código anterior

Respuesta de IA:

```text
Sure, here are three suggestions to improve the code:

Import the correct module: The first line should import Flask instead of flask. The correct import statement should be from flask import Flask.

Add a main function: Add a if __name__ == '__main__': block to the end of the file to run the application when the file is executed.

Use f-strings: Use f-strings to format the return statements in the route functions. For example, return 'Products' can be changed to return f'This is the {request.path} page'.
```

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/products')
def products():
    return f'This is the {request.path} page'

@app.route('/customers')
def customers():
    return f'This is the {request.path} page'

if __name__ == '__main__':
    app.run()
```

Como puedes ver, la respuesta de IA anterior está mejorando el primer código sugerido gracias a criticar la primera respuesta.

### Prompting mayéutico

El prompting mayéutico es una técnica similar a auto-mejora pero es más sobre pedir al LLM que se explique a sí mismo. El objetivo es reducir inconsistencias en la salida del LLM para asegurarse de que llegue a la respuesta correcta. El flujo de trabajo a seguir es:

1. Pedir al LLM que responda una pregunta
1. Por cada parte de la respuesta, pedir al LLM que la explique con más detalle.
1. Si hay inconsistencias, descartar las partes que son inconsistentes.

Repetir 2 y 3 hasta que hayas revisado todas las partes y estés satisfecho con la respuesta.

Aquí un ejemplo de prompt:

> prompt: ¿Cómo puedo crear un plan de crisis para mitigar una pandemia en 5 pasos?
> Respuesta LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Se identificaron 5 pasos, pero ¿podemos determinar si esto es correcto? Preguntémosle al LLM que explique cada paso:

> prompt: Explica el primer paso con más detalle, ¿cuáles son los riesgos en detalle con una pandemia?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

En este punto, queremos asegurarnos de que el LLM sea correcto, así que le pedimos que explique el primer riesgo con más detalle y esperamos que sea consistente con la respuesta anterior:

> prompt: En una pandemia, ¿cuál es el riesgo más grande y por qué?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> ¿Cuáles son los dos riesgos más grandes en una pandemia?

```text
The two biggest risks are loss of life and loss of business.
```

En este punto, el LLM es consistente y menciona "vida" y "negocios" como los dos principales riesgos. Ahora podemos continuar al siguiente paso y sentirnos bastante confiados. Sin embargo, no debemos confiar ciegamente en el LLM, siempre debemos verificar la salida.

## Varía tu salida

Los LLM son no deterministas por naturaleza, lo que significa que obtendrás resultados diferentes cada vez que ejecutes el mismo prompt. Prueba el siguiente prompt, por ejemplo:

> "Genera código para una API web en Python"

```python
# Import necessary modules
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result as JSON
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

Ejecutar el mismo prompt nuevamente genera una respuesta ligeramente diferente:

```python
#import necessary packages
import flask
from flask import request, jsonify

#create the Flask application
app = flask.Flask(__name__)
app.config["DEBUG"] = True

#create a list of books
books = [
    {'id': 0,
     'title': 'A Fire Upon the Deep',
     'author': 'Vernor Vinge',
     'first_sentence': 'The coldsleep itself was dreamless.',
     'year_published': '1992'},
    {'id': 1,
     'title': 'The Ones Who Walk Away From Omelas',
     'author': 'Ursula K. Le Guin',
     'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.',
     'published': '1973'},
    {'id': 2,
     'title': 'Dhalgren',
     'author': 'Samuel R. Delany',
     'first_sentence': 'to wound the autumnal city.',
     'published': '1975'}
]

#create an endpoint for the API
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Books API</h1>
<p>A prototype API for retrieving books.</p>'''

#create an endpoint to return all books
@app.route('/api/v1/resources/books/all', methods=['GET'])
def api_all():
    return jsonify(books)

#create an endpoint to return a single book
@app.route('/api/v1/resources/books', methods=['GET'])
def api_id():
    #check if an ID was provided as part of the URL
    #if ID is provided, assign it to a variable
    #if no ID is provided, display an error
    if 'id' in request.args:
        id = int(request.args['id'])
    else:
        return "Error: No id field provided. Please specify an id."

    #create an empty list for our results
    results = []

    #loop through the data and match results that fit the requested ID
    #IDs are unique, but other fields might return many results
    for book in books:
        if book['id'] == id:
            results.append(book)

    #use the jsonify function from Flask to convert our list of
    #Python dictionaries to the JSON format
    return jsonify(results)

app.run()
```

> ¿Entonces es un problema que la salida sea variada?

Depende de lo que estés tratando de hacer. Si quieres una respuesta específica, entonces es un problema. Si estás bien con una salida variada como "Genera cualquier 3 preguntas sobre geografía", entonces no es un problema.

### Usando la temperatura para variar tu salida

Bien, entonces hemos decidido que queremos limitar la salida para que sea más predecible, es decir, más determinista. ¿Cómo hacemos eso?

La temperatura es un valor entre 0 y 1, donde 0 es lo más determinista y 1 es lo más variado. El valor predeterminado es 0.7. Veamos qué pasa con dos ejecuciones del mismo prompt con la temperatura en 0.1:

> "Genera código para una API web en Python"

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create an instance of the Flask class
app = flask.Flask(__name__)

#create an endpoint for the API
@app.route('/api/v1/endpoint', methods=['GET'])
def api_endpoint():
    #get the request data
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#function to process the data
def process_data(data):
    #process the data
    result = {'result': 'success'}

    #return the result
    return result

#run the Flask app
if __name__ == '__main__':
    app.run()

```

Ejecutar el prompt otra vez nos da este resultado:

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create a Flask app
app = flask.Flask(__name__)

#create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    #get the data from the request
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#define the process_data function
def process_data(data):
    #do something with the data
    result = data + 1

    #return the result
    return result

#run the app
if __name__ == '__main__':
    app.run()

```

Sólo hay una pequeñísima diferencia entre estas dos salidas. Hagamos lo contrario esta vez, fijemos la temperatura a 0.9:

```python
# Import necessary libraries
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

y el segundo intento con temperatura 0.9:

```python
import flask
from flask import request, jsonify

# create the Flask app
app = flask.Flask(__name__)
app.config['DEBUG'] = True

# create some test data
books = [
    {'id': 0, 'title': 'A Fire Upon The Deep', 'author': 'Vernor Vinge', 'first_sentence': 'The coldsleep itself was dreamless.', 'year_published': '1992'},
    {'id': 1, 'title': 'The Ones Who Walk Away From Omelas', 'author': 'Ursula K. Le Guin', 'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.', 'published': '1973'},
    {'id': 2, 'title': 'Dhalgren', 'author': 'Samuel R. Delany', 'first_sentence': 'to wound the autumnal city.', 'published': '1975'}
]

# create an endpoint
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Welcome to our book API!</h1>'''

@app.route('/api/v1/resources/books

```

Como ves, los resultados no podrían ser más variados.

> Nota, que hay más parámetros que puedes cambiar para variar la salida, como top-k, top-p, penalización por repetición, penalización de longitud y penalización de diversidad pero estos están fuera del alcance de este currículo.

## Buenas prácticas

Hay muchas prácticas que puedes aplicar para intentar obtener lo que deseas. Encontrarás tu propio estilo a medida que uses el prompting cada vez más.

Además de las técnicas que hemos cubierto, hay algunas buenas prácticas a considerar al hacer prompting a un LLM.

Aquí hay algunas buenas prácticas a considerar:

- **Especifica el contexto**. El contexto importa, cuanto más puedas especificar como dominio, tema, etc., mejor.
- Limita la salida. Si quieres un número específico de ítems o una longitud específica, especifícalo.
- **Especifica tanto qué como cómo**. Recuerda mencionar tanto qué quieres como cómo lo quieres, por ejemplo "Crea una API Web en Python con rutas productos y clientes, divídela en 3 archivos".
- **Usa plantillas**. A menudo, querrás enriquecer tus prompts con datos de tu empresa. Usa plantillas para esto. Las plantillas pueden tener variables que reemplazas con datos reales.
- **Escribe correctamente**. Los LLM pueden proporcionarte una respuesta correcta, pero si escribes correctamente, obtendrás una mejor respuesta.

## Tarea

Desde la raíz del repositorio, instala las dependencias para la tarea de Flask y la solución de referencia.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Ejecuta el starter desde la raíz del repositorio.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Aquí hay código en Python que muestra cómo construir una API sencilla usando Flask:

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def hello():
    name = request.args.get('name', 'World')
    return f'Hello, {name}!'

if __name__ == '__main__':
    app.run()
```

Usa un asistente de IA como GitHub Copilot o ChatGPT y aplica la técnica de "auto-refinamiento" para mejorar el código.

## Solución

Intenta resolver la tarea añadiendo prompts adecuados al código.

> [!TIP]
> Formula un prompt para pedir que mejore, es buena idea limitar cuántas mejoras. También puedes pedir que lo mejore de una forma específica, por ejemplo arquitectura, rendimiento, seguridad, etc.

[Solución](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Después de detener el servidor starter, ejecuta la solución usando el mismo entorno de Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Revisión de conocimiento

¿Por qué usaría el prompting en cadena de razonamiento? Muéstrame 1 respuesta correcta y 2 respuestas incorrectas.

1. Para enseñar al LLM cómo resolver un problema.
1. B, Para enseñar al LLM a encontrar errores en el código.
1. C, Para instruir al LLM a proponer diferentes soluciones.

A: 1, porque la cadena de razonamiento se trata de mostrar al LLM cómo resolver un problema proporcionando una serie de pasos, y problemas similares y cómo se resolvieron.

## 🚀 Desafío

Acabas de usar la técnica de auto-refinamiento en la tarea. Toma cualquier programa que hayas construido y considera qué mejoras querrías aplicarle. Ahora usa la técnica de auto-refinamiento para aplicar los cambios propuestos. ¿Qué piensas del resultado, mejor o peor?

## ¡Excelente trabajo! Continúa tu aprendizaje

Después de completar esta lección, revisa nuestra [colección de Aprendizaje de IA Generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuar mejorando tu conocimiento en IA Generativa.

Dirígete a la Lección 6 donde aplicaremos nuestro conocimiento de Ingeniería de Prompts construyendo [aplicaciones de generación de texto](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->