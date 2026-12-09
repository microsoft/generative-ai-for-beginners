# Creación de aplicaciones de generación de texto

[![Creación de aplicaciones de generación de texto](../../../translated_images/es/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Haz clic en la imagen de arriba para ver el video de esta lección)_

Hasta ahora, en este programa, has visto que hay conceptos fundamentales como los prompts e incluso toda una disciplina llamada «ingeniería de prompts». Muchas herramientas con las que puedes interactuar, como ChatGPT, Office 365, Microsoft Power Platform y otras, permiten usar prompts para lograr algo.

Para añadir una experiencia así a una aplicación, necesitas comprender conceptos como los prompts y las respuestas, y elegir una biblioteca con la que trabajar. Eso es exactamente lo que aprenderás en este capítulo.

## Introducción

En este capítulo, harás lo siguiente:

- Conocerás la biblioteca openai y sus conceptos fundamentales.
- Crearás una aplicación de generación de texto con openai.
- Aprenderás a usar conceptos como prompt, temperatura y tokens para crear una aplicación de generación de texto.

## Objetivos de aprendizaje

Al final de esta lección, podrás:

- Explicar qué es una aplicación de generación de texto.
- Crear una aplicación de generación de texto con openai.
- Configurar la aplicación para usar más o menos tokens y también cambiar la temperatura para obtener resultados variados.

## ¿Qué es una aplicación de generación de texto?

Por lo general, al crear una aplicación, esta tiene algún tipo de interfaz como las siguientes:

- Basadas en comandos. Las aplicaciones de consola son aplicaciones típicas en las que escribes un comando y se realiza una tarea. Por ejemplo, `git` es una aplicación basada en comandos.
- Interfaz de usuario (IU). Algunas aplicaciones tienen interfaces gráficas de usuario (IGU) en las que haces clic en botones, escribes texto, seleccionas opciones y mucho más.

### Las aplicaciones de consola y de IU tienen limitaciones

Compáralas con una aplicación basada en comandos en la que escribes un comando:

- **Tiene limitaciones**. No puedes escribir cualquier comando, solo los que admite la aplicación.
- **Específica del idioma**. Algunas aplicaciones admiten muchos idiomas, pero, de forma predeterminada, la aplicación se crea para un idioma específico, aunque se pueda añadir compatibilidad con otros idiomas.

### Ventajas de las aplicaciones de generación de texto

Entonces, ¿en qué se diferencia una aplicación de generación de texto?

En una aplicación de generación de texto, tienes más flexibilidad: no estás limitado a un conjunto de comandos ni a un idioma de entrada específico. En su lugar, puedes usar lenguaje natural para interactuar con la aplicación. Otra ventaja es que ya estás interactuando con una fuente de datos que se ha entrenado con un enorme corpus de información, mientras que una aplicación tradicional podría estar limitada a lo que hay en una base de datos.

### ¿Qué puedo crear con una aplicación de generación de texto?

Puedes crear muchas cosas. Por ejemplo:

- **Un chatbot**. Un chatbot que responda preguntas sobre temas como tu empresa y sus productos podría ser una buena opción.
- **Asistente**. Los LLM son excelentes para tareas como resumir texto, obtener información a partir de texto, redactar textos como currículums y mucho más.
- **Asistente de código**. Según el modelo de lenguaje que uses, puedes crear un asistente de código que te ayude a escribir código. Por ejemplo, puedes usar un producto como GitHub Copilot, además de ChatGPT, para ayudarte a escribir código.

## ¿Cómo puedo empezar?

Bueno, necesitas encontrar una forma de integrar un LLM, lo que suele implicar los dos enfoques siguientes:

- Usar una API. En este caso, construyes solicitudes web con tu prompt y recibes el texto generado.
- Usar una biblioteca. Las bibliotecas encapsulan las llamadas a la API y facilitan su uso.

## Bibliotecas/SDK

Hay algunas bibliotecas conocidas para trabajar con LLM, como:

- **openai**, esta biblioteca facilita la conexión con tu modelo y el envío de prompts.

También hay bibliotecas que operan a un nivel superior, como:

- **Langchain**. Langchain es conocida y admite Python.
- **Semantic Kernel**. Semantic Kernel es una biblioteca de Microsoft que admite los lenguajes C#, Python y Java.

## Primera aplicación con openai

Veamos cómo crear nuestra primera aplicación, qué bibliotecas necesitamos, cuánto se requiere, etc.

### Instalar openai

Hay muchas bibliotecas para interactuar con OpenAI o Azure OpenAI. También es posible usar numerosos lenguajes de programación, como C#, Python, JavaScript, Java y otros. Elegimos usar la `openai` biblioteca de Python, así que usaremos `pip` para instalarla.

```bash
pip install openai
```

### Crear un recurso

Debes seguir estos pasos:

- Crear una cuenta en Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Obtener acceso a Azure OpenAI. Ve a [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) y solicita acceso.

  > [!NOTE]
  > Al momento de escribir esto, debes solicitar acceso a Azure OpenAI.

- Instalar Python <https://www.python.org/>
- Crear un recurso de Azure OpenAI Service. Consulta esta guía para saber cómo [crear un recurso](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Buscar la clave de API y el punto de conexión

En este punto, debes indicarle a tu `openai` biblioteca qué clave de API debe usar. Para encontrarla, ve a la sección «Claves y punto de conexión» de tu recurso de Azure OpenAI y copia el valor de «Clave 1».

![Panel «Claves y punto de conexión» del recurso en Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Ahora que has copiado esta información, indiquemos a las bibliotecas que la usen.

> [!NOTE]
> Conviene separar la clave de API del código. Puedes hacerlo mediante variables de entorno.
>
> - Asigna la variable de entorno `OPENAI_API_KEY` a tu clave de API.
>   `export OPENAI_API_KEY='sk-...'`

### Configurar Azure

Si usas Azure OpenAI (ahora parte de Microsoft Foundry), aquí te explicamos cómo configurar todo. Usamos el cliente estándar `OpenAI` dirigido al punto de conexión de Azure OpenAI `/openai/v1/` , que funciona con la API Responses y no requiere `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

En el código anterior, configuramos lo siguiente:

- `api_key`, esta es tu clave de API, que puedes encontrar en Azure Portal o en el portal de Microsoft Foundry.
- `base_url`, este es el punto de conexión de tu recurso de Foundry, con `/openai/v1/` añadido. El punto de conexión estable v1 funciona tanto con OpenAI como con Azure OpenAI, sin necesidad de `api_version` administración.

> [!NOTE] > `os.environ` lee las variables de entorno. Puedes usarlo para leer variables de entorno como `AZURE_OPENAI_API_KEY` y `AZURE_OPENAI_ENDPOINT`. Configura estas variables de entorno en el terminal o mediante una biblioteca como `dotenv`.

## Generar texto

Para generar texto, se usa la API Responses mediante el método `responses.create` . Aquí tienes un ejemplo:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

En el código anterior, creamos una respuesta y pasamos el modelo que queremos usar y el prompt. Después, imprimimos el texto generado mediante `response.output_text`.

### Conversaciones con varios turnos

La API Responses es adecuada tanto para generar texto en un solo turno como para crear chatbots con varios turnos: se proporciona una lista de mensajes en `input` para crear una conversación:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

En un próximo capítulo encontrarás más información sobre esta funcionalidad.

## Ejercicio: tu primera aplicación de generación de texto

Ahora que hemos aprendido a configurar openai, es hora de crear tu primera aplicación de generación de texto. Sigue estos pasos para crearla:

1. Crea un entorno virtual e instala openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Si usas Windows, escribe `venv\Scripts\activate` en lugar de `source venv/bin/activate`.

   > [!NOTE]
   > Busca tu clave de Azure OpenAI; para ello, ve a [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) y busca `Open AI` y selecciona `Open AI resource` y, después, selecciona `Keys and Endpoint` y copia el valor de `Key 1` .

1. Crea un archivo _app.py_ y añádele el siguiente código:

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
   > Si usas OpenAI sin Azure (no Azure), usa `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (sin `base_url`) y pasa un nombre de modelo como `gpt-5-mini` en lugar de un nombre de implementación.

   Deberías ver un resultado parecido al siguiente:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Diferentes tipos de prompts para diferentes tareas

Ahora ya has visto cómo generar texto usando un prompt. Incluso tienes un programa en funcionamiento que puedes modificar para generar diferentes tipos de texto.

Los prompts se pueden usar para todo tipo de tareas. Por ejemplo:

- **Generar un tipo de texto**. Por ejemplo, puedes generar un poema, preguntas para un cuestionario, etc.
- **Buscar información**. Puedes usar prompts para buscar información, como en el siguiente ejemplo: «¿Qué significa CORS en el desarrollo web?».
- **Generar código**. Puedes usar prompts para generar código; por ejemplo, para crear una expresión regular que se use para validar correos electrónicos o, incluso, para generar un programa completo, como una aplicación web.

## Un caso de uso más práctico: un generador de recetas

Imagina que tienes ingredientes en casa y quieres cocinar algo. Para eso, necesitas una receta. Puedes encontrar recetas usando un motor de búsqueda o recurrir a un LLM.

Podrías escribir un prompt como este:

> «Muéstrame 5 recetas de platos con los siguientes ingredientes: pollo, papas y zanahorias. Enumera todos los ingredientes usados en cada receta»

Con el prompt anterior, podrías obtener una respuesta parecida a esta:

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

Este resultado es excelente: ya sé qué cocinar. En este punto, podrían ser útiles las siguientes mejoras:

- Excluir los ingredientes que no me gustan o a los que soy alérgico.
- Crear una lista de compras por si no tengo todos los ingredientes en casa.

Para estos casos, añadamos otro prompt:

> «Por favor, elimina las recetas con ajo porque soy alérgico y sustitúyelo por otra cosa. Además, crea una lista de compras para las recetas, teniendo en cuenta que ya tengo pollo, papas y zanahorias en casa.»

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

Esas son tus cinco recetas, ninguna incluye ajo y también tienes una lista de compras que tiene en cuenta lo que ya tienes en casa.

## Ejercicio: crear un generador de recetas

Ahora que hemos puesto en práctica un escenario, escribamos código para replicarlo. Para ello, sigue estos pasos:

1. Usa el archivo existente _app.py_ como punto de partida
1. Busca la variable `prompt` y cambia su código por lo siguiente:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Si ahora ejecutas el código, deberías ver un resultado parecido a este:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > NOTA: tu LLM es no determinista, así que podrías obtener resultados diferentes cada vez que ejecutes el programa.

   Genial, veamos cómo podemos mejorarlo. Para ello, queremos que el código sea flexible, de modo que se puedan ajustar y cambiar los ingredientes y el número de recetas.

1. Cambiemos el código de la siguiente manera:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Al ejecutar el código para probarlo, podrías obtener algo como esto:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Mejorar el programa añadiendo un filtro y una lista de compras

Ahora tenemos una aplicación funcional capaz de crear recetas y flexible, ya que depende de los datos que introduce el usuario, tanto para el número de recetas como para los ingredientes utilizados.

Para mejorarla aún más, queremos añadir lo siguiente:

- **Excluir ingredientes**. Queremos poder excluir los ingredientes que no nos gustan o a los que somos alérgicos. Para ello, podemos editar el prompt existente y añadirle una condición de filtro al final, como esta:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Arriba, añadimos `{filter}` al final del prompt y también capturamos el valor del filtro que introduce el usuario.

  Un ejemplo de entrada al ejecutar el programa podría ser el siguiente:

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

  Como puedes ver, se han excluido todas las recetas que contienen leche. Pero si tienes intolerancia a la lactosa, quizá también quieras excluir las recetas que contienen queso; por eso es necesario ser específico.

- **Crear una lista de compras**. Queremos crear una lista de compras teniendo en cuenta lo que ya tenemos en casa.

  Para esta funcionalidad, podríamos intentar resolverlo todo con un solo prompt o dividirlo en dos. Probemos la segunda opción. En este caso, sugerimos añadir otro prompt, pero para que funcione, debemos añadir el resultado del primer prompt como contexto del segundo.

  Busca la parte del código que imprime el resultado del primer prompt y añade debajo el siguiente código:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Ten en cuenta lo siguiente:

  1. Creamos un nuevo prompt añadiendo al nuevo prompt el resultado del primero:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Hacemos una nueva solicitud y también tenemos en cuenta el número de tokens que solicitamos en el primer prompt; por eso, esta vez indicamos que `max_output_tokens` es 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     Al probar este código, obtenemos el siguiente resultado:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Mejorar la configuración

Lo que tenemos hasta ahora es código que funciona, pero hay algunos ajustes que deberíamos hacer para mejorarlo aún más. Algunas cosas que deberíamos hacer son:

- **Separar los secretos del código**, como la clave de API. Los secretos no deben estar en el código y deben almacenarse en un lugar seguro. Para separar los secretos del código, podemos usar variables de entorno y bibliotecas como `python-dotenv` para cargarlas desde un archivo. Así se vería en el código:

  1. Crea un archivo `.env` con el siguiente contenido:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Nota: para Azure OpenAI en Microsoft Foundry, debes establecer las siguientes variables de entorno:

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

- **Una palabra sobre la longitud de los tokens**. Debemos considerar cuántos tokens necesitamos para generar el texto que queremos. Los tokens cuestan dinero, así que, siempre que sea posible, deberíamos intentar ser económicos con la cantidad de tokens que usamos. Por ejemplo, ¿podemos formular el prompt de manera que usemos menos tokens?

  Para cambiar la cantidad de tokens usados, puedes usar el parámetro `max_output_tokens`. Por ejemplo, si quieres usar 100 tokens, harías lo siguiente:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Experimentar con la temperatura**. Hasta ahora no hemos mencionado la temperatura, pero es un contexto importante para el rendimiento de nuestro programa. Cuanto mayor sea el valor de la temperatura, más aleatoria será la salida. Por el contrario, cuanto menor sea el valor de la temperatura, más predecible será la salida. Considera si quieres variación en la salida o no.

  Para cambiar la temperatura, puedes usar el parámetro `temperature`. Por ejemplo, si quieres usar una temperatura de 0.5, harías lo siguiente:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Nota: cuanto más se acerque a 1.0, más variada será la salida.

- **Los modelos de razonamiento no usan `temperature`**. Este es un cambio importante en 2026. Los modelos actuales, no obsoletos, de Microsoft Foundry son **modelos de razonamiento** (la familia GPT-5 y la serie o), y **no admiten `temperature` ni `top_p`** (ni `max_tokens`; usa `max_output_tokens`). Si envías `temperature` a `gpt-5-mini`, recibirás un error de «parámetro no admitido». Así que, para probar el ejemplo anterior sobre la temperatura, usa un modelo que aún admita controles de muestreo; por ejemplo, un modelo abierto de **Llama**, como `Llama-3.3-70B-Instruct` del [catálogo de modelos de Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), mediante el endpoint Foundry Models / Azure AI Inference (de la misma manera que los ejemplos de `githubmodels-*`). Para los modelos de razonamiento como GPT-5, se dirige la salida de otra manera:
  - **Ingeniería de prompts**: las instrucciones claras, los ejemplos y la salida estructurada (consulta la lección [04 - Ingeniería de prompts](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) hacen el trabajo que antes hacían los controles de muestreo.
  - **Controles de razonamiento**: parámetros como el esfuerzo de razonamiento y la verbosidad permiten equilibrar la profundidad del razonamiento con la latencia y el costo.

  En resumen: `temperature`/`top_p` siguen siendo válidos en muchos modelos (Llama, Mistral, Phi y la familia GPT-4.x, aunque GPT-4.x está quedando obsoleta), pero la tendencia para los modelos de razonamiento como GPT-5 es usar ingeniería de prompts y controles de razonamiento.

## Tarea

Para esta tarea, puedes elegir qué crear.

Aquí tienes algunas sugerencias:

- Ajusta la aplicación generadora de recetas para mejorarla aún más. Experimenta con los valores de temperatura y los prompts para ver qué se te ocurre.
- Crea un «compañero de estudio». Esta aplicación debería poder responder preguntas sobre un tema, por ejemplo, Python. Podrías usar prompts como «¿Qué es cierto tema de Python?» o un prompt que diga: «Muéstrame código sobre cierto tema», etc.
- Bot de historia: haz que la historia cobre vida; indica al bot que interprete a cierto personaje histórico y hazle preguntas sobre su vida y su época.

## Solución

### Compañero de estudio

A continuación se muestra un prompt inicial; mira cómo puedes usarlo y adaptarlo a tu gusto.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Bot de historia

Aquí tienes algunos prompts que podrías usar:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Comprobación de conocimientos

¿Qué hace el concepto de temperatura?

1. Controla qué tan aleatoria es la salida.
1. Controla qué tan larga es la respuesta.
1. Controla cuántos tokens se usan.

## 🚀 Desafío

Al trabajar en la tarea, intenta variar la temperatura; prueba a establecerla en 0, 0.5 y 1. Recuerda que 0 es el valor con menos variación y 1 el de más variación. ¿Qué valor funciona mejor para tu aplicación?

## ¡Buen trabajo! Continúa aprendiendo

Después de completar esta lección, consulta nuestra [colección de aprendizaje sobre IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para seguir ampliando tus conocimientos sobre IA generativa.

Ve a la lección 7, donde veremos cómo [crear aplicaciones de chat](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->