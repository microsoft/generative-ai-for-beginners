# Creación de aplicaciones de generación de texto

[![Creación de aplicaciones de generación de texto](../../../translated_images/es/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Haz clic en la imagen de arriba para ver el video de esta lección)_

Hasta ahora, en este plan de estudios, has visto que hay conceptos fundamentales como los prompts e incluso toda una disciplina llamada «ingeniería de prompts». Muchas herramientas con las que puedes interactuar, como ChatGPT, Office 365, Microsoft Power Platform y otras, permiten usar prompts para lograr algo.

Para añadir una experiencia así a una aplicación, debes entender conceptos como los prompts y las respuestas, y elegir una biblioteca con la que trabajar. Eso es exactamente lo que aprenderás en este capítulo.

## Introducción

En este capítulo, harás lo siguiente:

- Aprender sobre la biblioteca openai y sus conceptos fundamentales.
- Crear una aplicación de generación de texto con openai.
- Entender cómo usar conceptos como prompt, temperature y tokens para crear una aplicación de generación de texto.

## Objetivos de aprendizaje

Al final de esta lección, podrás:

- Explicar qué es una aplicación de generación de texto.
- Crear una aplicación de generación de texto con openai.
- Configurar la aplicación para usar más o menos tokens y también cambiar la temperatura para obtener resultados variados.

## ¿Qué es una aplicación de generación de texto?

Normalmente, al crear una aplicación, tiene algún tipo de interfaz como la siguiente:

- Basadas en comandos. Las aplicaciones de consola son aplicaciones típicas en las que escribes un comando y este realiza una tarea. Por ejemplo, `git` es una aplicación basada en comandos.
- Interfaz de usuario (IU). Algunas aplicaciones tienen interfaces gráficas de usuario (IGU) en las que haces clic en botones, introduces texto, seleccionas opciones y mucho más.

### Las aplicaciones de consola y de IU tienen limitaciones

Compáralas con una aplicación basada en comandos en la que escribes un comando:

- **Tiene limitaciones**. No puedes escribir cualquier comando, solo los que admite la aplicación.
- **Específicas de un idioma**. Algunas aplicaciones admiten muchos idiomas, pero, de forma predeterminada, están creadas para un idioma específico, aunque se pueda añadir compatibilidad con otros idiomas.

### Ventajas de las aplicaciones de generación de texto

Entonces, ¿en qué se diferencia una aplicación de generación de texto?

En una aplicación de generación de texto, tienes más flexibilidad: no estás limitado a un conjunto de comandos ni a un idioma de entrada específico. En su lugar, puedes usar lenguaje natural para interactuar con la aplicación. Otra ventaja es que ya estás interactuando con una fuente de datos entrenada con un vasto corpus de información, mientras que una aplicación tradicional podría limitarse a lo que contiene una base de datos.

### ¿Qué puedo crear con una aplicación de generación de texto?

Puedes crear muchas cosas. Por ejemplo:

- **Un chatbot**. Un chatbot que responda preguntas sobre temas como tu empresa y sus productos podría ser una buena opción.
- **Asistente**. Los LLM son excelentes para tareas como resumir textos, obtener información de ellos, producir textos como currículums y mucho más.
- **Asistente de código**. Según el modelo de lenguaje que uses, puedes crear un asistente de código que te ayude a escribir código. Por ejemplo, puedes usar un producto como GitHub Copilot, además de ChatGPT, para que te ayude a escribir código.

## ¿Cómo puedo empezar?

Bueno, tienes que encontrar una forma de integrarte con un LLM, lo que suele implicar los dos enfoques siguientes:

- Usar una API. Aquí construyes solicitudes web con tu prompt y recibes el texto generado.
- Usar una biblioteca. Las bibliotecas encapsulan las llamadas a la API y facilitan su uso.

Para Microsoft Foundry, sigue la [configuración del proveedor y del ciclo de vida](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
antes de la implementación. El [ejemplo de receta independiente de Python](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
admite una clave de recurso permitida o la [autenticación sin clave de Microsoft Entra ID](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Ese cambio de autenticación se aplica únicamente a este script; los notebooks y
los ejemplos de TypeScript mantienen la configuración basada en claves que tienen documentada.

## Bibliotecas/SDK

Hay algunas bibliotecas conocidas para trabajar con LLM, como:

- **openai**, esta biblioteca facilita la conexión con el modelo y el envío de prompts.

También hay bibliotecas que funcionan en un nivel más alto, como:

- **Langchain**. Langchain es conocida y es compatible con Python.
- **Semantic Kernel**. Semantic Kernel es una biblioteca de Microsoft compatible con los lenguajes C#, Python y Java.

## Primera aplicación con openai

Veamos cómo crear nuestra primera aplicación, qué bibliotecas necesitamos, cuánto se requiere y demás.

### Instalar openai

Hay muchas bibliotecas para interactuar con OpenAI o Azure OpenAI. También es posible usar numerosos lenguajes de programación, como C#, Python, JavaScript, Java y otros. Hemos elegido usar la `openai` biblioteca de Python, así que la usaremos `pip` para instalarla.

```bash
pip install openai
```

### Crear un recurso

Debes seguir estos pasos:

- Crear una cuenta de Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Obtener acceso a Azure OpenAI. Ve a [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) y solicita acceso.

  > [!NOTE]
  > Al momento de escribir esto, debes solicitar acceso a Azure OpenAI.

- Instalar Python <https://www.python.org/>
- Haber creado un recurso de Azure OpenAI Service. Consulta esta guía para saber cómo [crear un recurso](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Localizar la clave de API y el punto de conexión

En este punto, debes indicarle a la `openai` biblioteca qué clave de API debe usar. Para encontrarla, ve a la sección «Keys and Endpoint» de tu recurso de Azure OpenAI y copia el valor de «Key 1».

![Panel de recursos Keys and Endpoint en Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Ahora que copiaste esta información, indiquémosle a las bibliotecas que la usen.

> [!NOTE]
> Conviene separar la clave de API del código. Puedes hacerlo mediante variables de entorno.
>
> - Establece la variable de entorno `OPENAI_API_KEY` con el valor de tu clave de API.
>   `export OPENAI_API_KEY='sk-...'`

### Configurar Azure

Si usas Azure OpenAI, (ahora parte de Microsoft Foundry,)a continuación se explica cómo configurar la conexión. Usamos el estándar `OpenAI` cliente que apunta al punto de conexión de Azure OpenAI `/openai/v1/` , que funciona con la API Responses y no necesita `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Arriba configuramos lo siguiente:

- `api_key`, que es tu clave de API, disponible en Azure Portal o en el portal de Microsoft Foundry.
- `base_url`, que es el punto de conexión de tu recurso de Foundry, con `/openai/v1/` añadido. El punto de conexión estable v1 funciona con OpenAI y Azure OpenAI sin necesidad de `api_version` administración.

> [!NOTE] > `os.environ` lee las variables de entorno. Puedes usarlo para leer variables de entorno como `AZURE_OPENAI_API_KEY` y `AZURE_OPENAI_ENDPOINT`. Establece estas variables de entorno en la terminal o con una biblioteca como `dotenv`.

## Generar texto

Para generar texto, usa la API Responses mediante el `responses.create` método. Aquí tienes un ejemplo:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

En el código anterior, creamos una respuesta y le pasamos el modelo que queremos usar y el prompt. Luego imprimimos el texto generado mediante `response.output_text`.

### Conversaciones de varios turnos

La API Responses es ideal tanto para la generación de texto de un solo turno como para los chatbots de varios turnos: se proporciona una lista de mensajes en `input` para construir una conversación:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Veremos más sobre esta funcionalidad en un capítulo próximo.

## Ejercicio: tu primera aplicación de generación de texto

Ahora que aprendimos a configurar openai, es hora de crear nuestra primera aplicación de generación de texto. Sigue estos pasos para crearla:

1. Crea un entorno virtual e instala openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Si usas Windows, escribe `venv\Scripts\activate` en lugar de `source venv/bin/activate`.

   > [!NOTE]
   > Localiza tu clave de Azure OpenAI en [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) y busca `Open AI` y selecciona `Open AI resource` y luego selecciona `Keys and Endpoint` y copia el valor de `Key 1` .

1. Crea un archivo _app.py_ y escribe el código siguiente:

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > Si usas OpenAI directamente (y no Azure,)usa `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (no `base_url`) y pasa un nombre de modelo como `gpt-6-luna` en lugar de un nombre de implementación. Consulta la [revisión del ciclo de vida específica del proveedor](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure y OpenAI directo tienen calendarios distintos.

   Deberías ver un resultado como el siguiente:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Distintos tipos de prompts para distintas tareas

Ahora ya viste cómo generar texto mediante un prompt. Incluso tienes un programa en funcionamiento que puedes modificar y cambiar para generar distintos tipos de texto.

Los prompts se pueden usar para todo tipo de tareas. Por ejemplo:

- **Generar un tipo de texto**. Por ejemplo, puedes generar un poema, preguntas para un cuestionario, etc.
- **Buscar información**. Puedes usar prompts para buscar información, como en el siguiente ejemplo: «¿Qué significa CORS en el desarrollo web?».
- **Generar código**. Puedes usar prompts para generar código; por ejemplo, desarrollar una expresión regular para validar correos electrónicos o incluso generar un programa completo, como una aplicación web.

## Un caso de uso más práctico: un generador de recetas

Imagina que tienes ingredientes en casa y quieres cocinar algo. Para eso, necesitas una receta. Una forma de encontrar recetas es usar un motor de búsqueda, o podrías usar un LLM.

Podrías escribir un prompt como este:

> «Muéstrame 5 recetas de un plato con los siguientes ingredientes: pollo, papas y zanahorias. Para cada receta, enumera todos los ingredientes que se usan»

Con el prompt anterior, podrías obtener una respuesta similar a esta:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

Este resultado es excelente: ya sé qué cocinar. En este punto, algunas mejoras útiles podrían ser:

- Excluir los ingredientes que no me gustan o a los que soy alérgico.
- Crear una lista de compras, por si no tengo todos los ingredientes en casa.

Para los casos anteriores, añadamos otro prompt:

> «Por favor, elimina las recetas con ajo porque soy alérgico y reemplázalo por otra cosa. Además, crea una lista de compras para las recetas, teniendo en cuenta que ya tengo pollo, papas y zanahorias en casa».

Ahora tienes un nuevo resultado, a saber:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

Estas son tus cinco recetas, sin mencionar el ajo, y también tienes una lista de compras que tiene en cuenta lo que ya tienes en casa.

## Ejercicio: crear un generador de recetas

Ahora que vimos un escenario en acción, escribamos código para reproducirlo. Para ello, sigue estos pasos:

1. Usa el archivo _app.py_ existente como punto de partida
1. Localiza la variable `prompt` y cambia su código por lo siguiente:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Si ejecutas el código ahora, deberías ver un resultado similar a este:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > NOTA: tu LLM es no determinista, por lo que podrías obtener resultados diferentes cada vez que ejecutes el programa.

   Muy bien, veamos cómo mejorar las cosas. Para ello, queremos que el código sea flexible, de modo que se puedan ajustar y cambiar los ingredientes y la cantidad de recetas.

1. Cambiemos el código de la siguiente manera:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Al probar el código, el resultado podría verse así:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Mejorar añadiendo un filtro y una lista de compras

Ahora tenemos una aplicación funcional capaz de producir recetas y flexible, ya que se basa en las entradas del usuario, tanto en cuanto a la cantidad de recetas como a los ingredientes que se usan.

Para mejorarla aún más, queremos añadir lo siguiente:

- **Excluir ingredientes**. Queremos poder excluir ingredientes que no nos gustan o a los que somos alérgicos. Para hacer este cambio, podemos editar el prompt existente y añadir al final una condición de filtro, así:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Arriba, añadimos `{filter}` al final del prompt y también capturamos el valor del filtro del usuario.

  Un ejemplo de entrada al ejecutar el programa podría verse así:

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  Como puedes ver, se excluyeron todas las recetas que contienen leche. Sin embargo, si eres intolerante a la lactosa, quizá también quieras excluir las recetas con queso, así que es necesario especificarlo claramente.

- **Crear una lista de compras**. Queremos crear una lista de compras que tenga en cuenta lo que ya tenemos en casa.

  Para esta funcionalidad, podríamos intentar resolverlo todo en un solo prompt o dividirlo en dos. Probemos este último enfoque. Aquí proponemos añadir otro prompt, pero para que funcione, debemos añadir el resultado del primer prompt como contexto para el segundo.

  Localiza la parte del código que imprime el resultado del primer prompt y añade el siguiente código debajo:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Ten en cuenta lo siguiente:

  1. Estamos creando un nuevo prompt añadiendo el resultado del primer prompt al nuevo prompt:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Hacemos una nueva solicitud, pero también tenemos en cuenta la cantidad de tokens que solicitamos en el primer prompt, así que esta vez decimos `max_output_tokens` es 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Al poner a prueba este código, ahora obtenemos el siguiente resultado:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Mejora tu configuración

Hasta ahora tenemos código que funciona, pero hay algunos ajustes que deberíamos hacer para mejorar aún más las cosas. Algunas cosas que deberíamos hacer son:

- **Separar los secretos del código**, como la clave de API. Los secretos no deben estar en el código y deben almacenarse en un lugar seguro. Para separar los secretos del código, podemos usar variables de entorno y bibliotecas como `python-dotenv` para cargarlos desde un archivo. Así se vería en el código:

  1. Crea un archivo `.env` con el siguiente contenido:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Ten en cuenta que, para Azure OpenAI en Microsoft Foundry, debes configurar las siguientes variables de entorno:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     En el código, cargarías las variables de entorno así:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Una nota sobre la longitud de los tokens**. Debemos tener en cuenta cuántos tokens necesitamos para generar el texto que queremos. Los tokens cuestan dinero, así que, cuando sea posible, debemos intentar economizar la cantidad de tokens que usamos. Por ejemplo, ¿podemos formular el prompt de modo que usemos menos tokens?

  Para cambiar los tokens utilizados, puedes usar el parámetro `max_output_tokens` . Por ejemplo, si quieres usar 100 tokens, harías lo siguiente:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Experimentar con la temperatura**. La temperatura es algo que no hemos mencionado hasta ahora, pero es un factor importante para el rendimiento de nuestro programa. Cuanto mayor sea el valor de temperatura, más aleatorio será el resultado. Por el contrario, cuanto menor sea el valor de temperatura, más predecible será el resultado. Piensa si quieres que el resultado tenga variaciones o no.

  Para modificar la temperatura, puedes usar el parámetro `temperature` . Por ejemplo, si quieres usar una temperatura de 0,5, harías lo siguiente:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Ten en cuenta que cuanto más se acerque a 1,0, más variado será el resultado.

- **El muestreo depende del modelo y de la configuración de razonamiento**. Estos ejemplos usan `gpt-6-luna` con el razonamiento desactivado. Los cuadernos sobre temperatura y el ejemplo de JavaScript usan Chat Completions, así que configuran `githubmodels-*` y `reasoning_effort="none"` en su lugar. Mantén esa configuración al comparar temperaturas. Las muestras anteriores `max_completion_tokens` no admitían estos controles de muestreo, y la opción alojada de Llama anterior se retirará antes de nuestra fecha límite de revisión. Para un modelo que funcione con el razonamiento activado, usa: `gpt-5-mini` Ingeniería de prompts
  - **- instrucciones claras, ejemplos y salida estructurada** consulta la lección (04 - Ingeniería de prompts [hacen el trabajo que antes realizaban los controles de muestreo.](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) Controles de razonamiento
  - **- parámetros como el esfuerzo de razonamiento** y la verbosidad equilibran la profundidad del razonamiento con la latencia y el costo./Consulta las

  directrices sobre los parámetros de GPT-6 [y la](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) compatibilidad con el razonamiento de Azure [antes de cambiar de modelo. Un modelo compatible con el razonamiento no acepta automáticamente los controles de muestreo. Un límite bajo de tokens también incluye los tokens de razonamiento, así que estos ejercicios breves desactivan el razonamiento para dejar espacio a una salida visible.](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) Tarea

## Para esta tarea, puedes elegir qué crear.

Aquí tienes algunas sugerencias:

Modifica la aplicación generadora de recetas para mejorarla aún más. Prueba distintos valores de temperatura y prompts para ver qué se te ocurre.

- Crea un «compañero de estudio». Esta aplicación debería poder responder preguntas sobre un tema, por ejemplo, Python. Podrías usar prompts como «¿Qué es cierto tema de Python?» o uno que diga «muéstrame código sobre cierto tema», etc.
- Bot de historia: haz que la historia cobre vida, indica al bot que interprete a cierto personaje histórico y hazle preguntas sobre su vida y su época.
- Solución

## Compañero de estudio

### A continuación encontrarás un prompt inicial. Mira cómo puedes usarlo y adaptarlo a tu gusto.

Bot de historia

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Aquí tienes algunos prompts que podrías usar:

Comprobación de conocimientos

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## ¿Qué hace el concepto de temperatura?

Controla cuán aleatorio es el resultado.

1. Controla el tamaño de la respuesta.
1. Controla cuántos tokens se utilizan.
1. 🚀 Desafío

## Al trabajar en la tarea, intenta variar la temperatura: prueba con 0, 0,5 y 1. Recuerda que 0 es el valor con menos variación y 1, el que tiene más. ¿Qué valor funciona mejor para tu aplicación?

¡Buen trabajo!

## Continúa aprendiendo! Después de completar esta lección, echa un vistazo a nuestra

colección de aprendizaje sobre IA generativa [para seguir ampliando tus conocimientos sobre IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) Ve a la lección 7, donde veremos cómo!

crear aplicaciones de chat [crear aplicaciones de chat](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->