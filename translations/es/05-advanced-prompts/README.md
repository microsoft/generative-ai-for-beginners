# Creación de prompts avanzados

[![Creación de prompts avanzados](../../../translated_images/es/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Repasemos algunos conceptos aprendidos en el capítulo anterior:

> La ingeniería _de prompts_ es el proceso mediante el cual **guiamos al modelo hacia respuestas más pertinentes** al proporcionar instrucciones o contexto más útiles.

También hay dos pasos para redactar prompts: construir el prompt proporcionando contexto pertinente y _optimizarlo_, para mejorarlo gradualmente.

En este punto, entendemos lo básico sobre cómo redactar prompts, pero debemos profundizar. En este capítulo, pasarás de probar varios prompts a comprender por qué uno es mejor que otro. Aprenderás a construir prompts siguiendo algunas técnicas básicas que se pueden aplicar a cualquier LLM.

## Introducción

En este capítulo, abordaremos los siguientes temas:

- Amplía tus conocimientos sobre ingeniería de prompts aplicando diferentes técnicas a tus prompts.
- Configurar tus prompts para variar el resultado.

## Objetivos de aprendizaje

Al completar esta lección, podrás:

- Aplicar técnicas de ingeniería de prompts que mejoren los resultados de tus prompts.
- Crear prompts que produzcan resultados variados o deterministas.

## Ingeniería de prompts

La ingeniería de prompts es el proceso de crear prompts que produzcan el resultado deseado. La ingeniería de prompts es mucho más que simplemente redactar un prompt de texto. No es una disciplina de ingeniería, sino más bien un conjunto de técnicas que puedes aplicar para obtener el resultado deseado.

### Un ejemplo de prompt

Tomemos un prompt básico como este:

> Genera 10 preguntas sobre geografía.

En este prompt, en realidad estás aplicando un conjunto de diferentes técnicas de prompting.

Veamos esto en detalle.

- **Contexto**, especificas que debe tratar sobre «geografía».
- **Limitar el resultado**, quieres como máximo 10 preguntas.

### Limitaciones del prompting simple

Puede que obtengas o no el resultado deseado. Se generarán las preguntas, pero la geografía es un tema amplio y quizá no obtengas lo que buscas por las siguientes razones:

- **Tema amplio**, no sabes si tratará sobre países, capitales, ríos, etcétera.
- **Formato**, ¿y si quisieras que las preguntas tuvieran un formato determinado?

Como puedes ver, hay mucho que tener en cuenta al crear prompts.

Hasta ahora, hemos visto un ejemplo sencillo de prompt, pero la IA generativa es capaz de mucho más para ayudar a personas de diversos cargos e industrias. A continuación, exploremos algunas técnicas básicas.

### Técnicas de prompting

Primero, debemos entender que el prompting es una _propiedad emergente_ de un LLM; esto significa que no es una función integrada en el modelo, sino algo que descubrimos al usarlo.

Hay algunas técnicas básicas que podemos usar para crear prompts para un LLM. Exploremos algunas.

- **Prompting de cero ejemplos**, es la forma más básica de prompting. Consiste en un único prompt que solicita una respuesta al LLM basándose únicamente en sus datos de entrenamiento.
- **Prompting de pocos ejemplos**, este tipo de prompting guía al LLM al proporcionarle uno o más ejemplos que puede usar para generar su respuesta.
- **Cadena de razonamiento**, este tipo de prompting le indica al LLM cómo dividir un problema en pasos.
- **Conocimiento generado**, para mejorar la respuesta a un prompt, puedes añadirle hechos o conocimientos generados.
- **De lo simple a lo complejo**, al igual que la cadena de razonamiento, esta técnica consiste en dividir un problema en una serie de pasos y luego pedir que se realicen en orden.
- **Autoperfeccionamiento**, esta técnica consiste en criticar el resultado del LLM y luego pedirle que lo mejore.
- **Prompting mayéutico**. En este caso, lo que quieres es asegurarte de que la respuesta del LLM sea correcta, así que le pides que explique distintas partes de la respuesta. Es una forma de autoperfeccionamiento.

### Prompting de cero ejemplos

Este estilo de prompting es muy sencillo: consiste en un único prompt. Probablemente sea la técnica que estás usando al empezar a aprender sobre los LLM. Aquí tienes un ejemplo:

- Prompt: «¿Qué es el álgebra?»
- Respuesta: «El álgebra es una rama de las matemáticas que estudia los símbolos matemáticos y las reglas para manipularlos».

### Prompting de pocos ejemplos

Este estilo de prompting ayuda al modelo proporcionándole algunos ejemplos junto con la solicitud. Consiste en un único prompt con datos adicionales específicos de la tarea. Aquí tienes un ejemplo:

- Prompt: «Escribe un poema al estilo de Shakespeare. Aquí tienes algunos ejemplos de sonetos de Shakespeare:
  Soneto 18: “¿Podría compararte con un día de verano? Eres más hermoso y apacible...”
  Soneto 116: “No permitas que se interpongan impedimentos en la unión de dos mentes sinceras. El amor no es amor si cambia cuando encuentra cambios...”
  Soneto 132: “Amo tus ojos, y ellos, compadeciéndose de mí, sabiendo que tu corazón me atormenta con desdén...”
  Ahora, escribe un soneto sobre la belleza de la luna».
- Respuesta: «En el cielo, la luna brilla suavemente, con luz plateada que derrama su delicada gracia...»

Los ejemplos proporcionan al LLM el contexto, el formato o el estilo del resultado deseado. Ayudan al modelo a comprender la tarea específica y a generar respuestas más precisas y pertinentes.

### Cadena de razonamiento

La cadena de razonamiento es una técnica muy interesante, ya que consiste en guiar al LLM a través de una serie de pasos. La idea es darle instrucciones de tal manera que entienda cómo hacer algo. Considera el siguiente ejemplo, con cadena de razonamiento y sin ella:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

El LLM responde 5, lo cual es incorrecto. La respuesta correcta es 1 manzana, según el cálculo (5 -3 -2 + 1 = 1).

Entonces, ¿cómo podemos enseñarle al LLM a hacerlo correctamente?

Probemos con la cadena de razonamiento. Aplicarla significa:

1. Darle al LLM un ejemplo similar.
1. Mostrar el cálculo y cómo realizarlo correctamente.
1. Proporcionar el prompt original.

Así es como se hace:

- Prompt: «Lisa tiene 7 manzanas, tira 1, le da 4 manzanas a Bart y Bart le devuelve una:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice tiene 5 manzanas, tira 3, le da 2 a Bob y Bob le devuelve una. ¿Cuántas manzanas tiene Alice?»
  Respuesta: 1

Observa que redactamos prompts considerablemente más largos, con otro ejemplo, un cálculo y luego el prompt original, y llegamos a la respuesta correcta: 1.

Como puedes ver, la cadena de razonamiento es una técnica muy poderosa.

### Conocimiento generado

Muchas veces, al construir un prompt, querrás hacerlo usando los datos de tu propia empresa. Querrás que una parte del prompt provenga de la empresa y que la otra parte sea el prompt que realmente te interesa.

Por ejemplo, si trabajas en el sector de los seguros, tu prompt podría tener este aspecto:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Arriba puedes ver cómo se construye el prompt con una plantilla. En ella hay varias variables, indicadas mediante `{{variable}}`, que se reemplazarán por valores reales de una API de la empresa.

Aquí tienes un ejemplo de cómo podría quedar el prompt una vez que las variables se hayan reemplazado por contenido de tu empresa:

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

Al ejecutar este prompt en un LLM, se obtiene una respuesta como esta:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Como puedes ver, también sugiere el seguro de vida, algo que no debería hacer. Este resultado indica que debemos optimizar el prompt para dejar más claro qué puede incluir. Tras un poco de _prueba y error_, llegamos al siguiente prompt:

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

Observa que añadir _tipo_ y _coste_ y también usar la palabra clave _restringir_ ayuda al LLM a entender lo que queremos.

Ahora obtenemos la siguiente respuesta:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

La intención de este ejemplo era mostrar que, aunque utilicemos una técnica básica como el _conocimiento generado_, en la mayoría de los casos aún necesitamos optimizar el prompt para obtener el resultado deseado.

### De lo simple a lo complejo

La idea del prompting de lo simple a lo complejo es dividir un problema grande en subproblemas. De ese modo, ayudas a guiar al LLM para que «conquiste» el problema más grande. Un buen ejemplo sería la ciencia de datos, donde puedes pedirle al LLM que divida un problema de esta manera:

> Prompt: ¿Cómo se hace ciencia de datos en 5 pasos?

Y tu asistente de IA responde:

1. Recopilar datos
1. Limpiar datos
1. Analizar datos
1. Representar datos gráficamente
1. Presentar datos

### Autoperfeccionamiento: criticar los resultados

Con las IA generativas y los LLM, no puedes confiar en el resultado. Debes verificarlo. A fin de cuentas, el LLM solo te presenta lo más probable que diría a continuación, no lo que es correcto. Por eso, una buena idea es pedirle al LLM que se critique a sí mismo; así llegamos a la técnica del autoperfeccionamiento.

El proceso consiste en seguir estos pasos:

1. Prompt inicial que pide al LLM resolver un problema
1. El LLM responde
1. Criticas la respuesta y le pides a la IA que la mejore
1. El LLM vuelve a responder, esta vez teniendo en cuenta la crítica y sugiriendo soluciones que se le ocurrieron

Puedes repetir este proceso tantas veces como quieras.

Aquí tienes un ejemplo de esta técnica:

> Prompt: «Crea una API web de Python con rutas para productos y clientes»

Respuesta de la IA:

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

> Prompt: sugiere 3 mejoras para el código anterior

Respuesta de la IA:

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

Como puedes ver, la respuesta de la IA mejora el primer código sugerido gracias a la crítica de la primera respuesta.

### Prompting mayéutico

El prompting mayéutico es una técnica similar al autoperfeccionamiento, pero se centra más en pedirle al LLM que se explique. El objetivo es reducir las inconsistencias en el resultado del LLM para asegurarse de que llegue a la respuesta correcta. El proceso que hay que seguir es:

1. Pedirle al LLM que responda una pregunta
1. Para cada parte de la respuesta, pedirle al LLM que la explique con más detalle.
1. Si hay inconsistencias, descartar las partes que sean inconsistentes.

Repetir los pasos 2 y 3 hasta haber revisado todas las partes y estar satisfecho con la respuesta.

Aquí tienes un ejemplo de prompt:

> prompt: ¿Cómo puedo crear un plan de crisis para mitigar una pandemia en 5 pasos?
> Respuesta del LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Identificó 5 pasos, pero ¿podemos determinar si son correctos? Pidámosle al LLM que explique cada paso:

> prompt: Explica con más detalle el primer paso. ¿Cuáles son los riesgos concretos de una pandemia?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

En este punto, queremos asegurarnos de que el LLM tenga razón, así que le pedimos que explique con más detalle el primer riesgo y esperamos que sea coherente con la respuesta anterior:

> prompt: En una pandemia, ¿cuál es el mayor riesgo y por qué?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> ¿Cuáles son los dos mayores riesgos durante una pandemia?

```text
The two biggest risks are loss of life and loss of business.
```

En este punto, el LLM es coherente y menciona «la vida» y «los negocios» como los dos riesgos principales. Ahora podemos continuar con el siguiente paso con bastante confianza. Sin embargo, no debemos confiar ciegamente en el LLM; siempre debemos verificar el resultado.

## Varía tus resultados

Los LLM son no deterministas por naturaleza, lo que significa que obtendrás resultados distintos cada vez que ejecutes el mismo prompt. Por ejemplo, prueba el siguiente prompt:

> «Genera código para una API web de Python»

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

Al ejecutar el mismo prompt de nuevo se genera una respuesta ligeramente diferente:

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

> Entonces, ¿es un problema que los resultados varíen?

Depende de lo que quieras hacer. Si quieres una respuesta específica, sí es un problema. Si te parece bien que el resultado varíe, como en «Genera 3 preguntas cualesquiera sobre geografía», entonces no lo es.

### Usar la temperatura para variar tus resultados

Bien, hemos decidido que queremos limitar el resultado para que sea más predecible, es decir, más determinista. ¿Cómo lo hacemos?

La temperatura es un valor entre 0 y 1: 0 es lo más determinista y 1 lo más variable. El valor predeterminado es 0,7. Veamos qué ocurre en dos ejecuciones del mismo prompt con la temperatura establecida en 0,1:

> «Genera código para una API web de Python»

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

Al ejecutar el prompt de nuevo, obtenemos este resultado:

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

Solo hay una pequeña diferencia entre estos dos resultados. Hagamos lo contrario esta vez y establezcamos la temperatura en 0,9:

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

y el segundo intento con un valor de temperatura de 0,9:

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

Como puedes ver, los resultados no podrían ser más distintos.

> Ten en cuenta que hay más parámetros que puedes cambiar para variar el resultado, como top-k, top-p, penalización por repetición, penalización por longitud y penalización por diversidad, pero están fuera del alcance de este plan de estudios.

## Buenas prácticas

Hay muchas prácticas que puedes aplicar para intentar obtener lo que quieres. Encontrarás tu propio estilo a medida que uses cada vez más la ingeniería de prompts.

Además de las técnicas que hemos visto, hay algunas buenas prácticas que conviene tener en cuenta al crear prompts para un LLM.

Estas son algunas buenas prácticas que conviene tener en cuenta:

- **Especifica el contexto**. El contexto importa; cuanto más puedas especificar, como el ámbito, el tema, etc., mejor.
- Limita el resultado. Si quieres una cantidad específica de elementos o una longitud determinada, especifícalo.
- **Especifica tanto qué quieres como cómo lo quieres**. Recuerda mencionar tanto qué quieres como cómo lo quieres; por ejemplo: «Crea una API web en Python con las rutas products y customers y divídela en 3 archivos».
- **Usa plantillas**. A menudo, querrás enriquecer tus prompts con datos de tu empresa. Usa plantillas para hacerlo. Las plantillas pueden tener variables que sustituyes por datos reales.
- **Escribe correctamente**. Los LLM pueden darte una respuesta correcta, pero si escribes correctamente, obtendrás una mejor respuesta.

## Tarea

Desde la raíz del repositorio, instala las dependencias de la tarea de Flask y de la solución de referencia.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Ejecuta el proyecto inicial desde la raíz del repositorio.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Este es un ejemplo de código en Python que muestra cómo crear una API sencilla con Flask:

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

Usa un asistente de IA como GitHub Copilot o ChatGPT y aplica la técnica «self-refine» para mejorar el código.

## Solución

Intenta resolver la tarea añadiendo prompts adecuados al código.

> [!TIP]
> Formula un prompt para pedirle que lo mejore; es buena idea limitar la cantidad de mejoras. También puedes pedirle que lo mejore de una manera determinada, por ejemplo, en cuanto a arquitectura, rendimiento, seguridad, etc.

[Solución](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Después de detener el servidor del proyecto inicial, ejecuta la solución con el mismo entorno de Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Comprobación de conocimientos

¿Por qué usaría la técnica de prompting de cadena de pensamiento? Muéstrame 1 respuesta correcta y 2 respuestas incorrectas.

1. Para enseñar al LLM cómo resolver un problema.
1. B, Para enseñar al LLM a encontrar errores en el código.
1. C, Para indicarle al LLM que proponga distintas soluciones.

A: 1, porque la cadena de pensamiento consiste en mostrarle al LLM cómo resolver un problema proporcionándole una serie de pasos, además de problemas similares y cómo se resolvieron.

## 🚀 Desafío

Acabas de usar la técnica «self-refine» en la tarea. Elige cualquier programa que hayas creado y piensa qué mejoras te gustaría aplicar. Ahora usa la técnica «self-refine» para aplicar los cambios propuestos. ¿Qué te pareció el resultado: mejor o peor?

## ¡Buen trabajo! Continúa aprendiendo

Después de completar esta lección, echa un vistazo a nuestra [colección de aprendizaje sobre IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para seguir ampliando tus conocimientos sobre IA generativa!

Ve a la Lección 6, donde aplicaremos nuestros conocimientos de ingeniería de prompts para [crear aplicaciones de generación de texto](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->