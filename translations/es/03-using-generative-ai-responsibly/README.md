# Uso responsable de la IA generativa

[![Uso responsable de la IA generativa](../../../translated_images/es/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Haz clic en la imagen de arriba para ver el video de esta lección_

Es fácil sentirse fascinado por la IA, y en particular por la IA generativa, pero debes considerar cómo usarla de manera responsable. Debes tener en cuenta aspectos como garantizar que los resultados sean imparciales y no perjudiciales, entre otros. Este capítulo tiene como objetivo proporcionarte el contexto mencionado, explicarte qué debes considerar y mostrarte cómo dar pasos concretos para mejorar el uso que haces de la IA.

## Introducción

En esta lección veremos:

- Por qué debes priorizar la IA responsable al crear aplicaciones de IA generativa.
- Los principios fundamentales de la IA responsable y su relación con la IA generativa.
- Cómo poner en práctica estos principios de IA responsable mediante estrategias y herramientas.

## Objetivos de aprendizaje

Al finalizar esta lección, sabrás:

- La importancia de la IA responsable al crear aplicaciones de IA generativa.
- Cuándo tener en cuenta y aplicar los principios fundamentales de la IA responsable al crear aplicaciones de IA generativa.
- Qué herramientas y estrategias tienes a tu disposición para poner en práctica el concepto de IA responsable.

## Principios de la IA responsable

El entusiasmo por la IA generativa nunca había sido tan grande. Este entusiasmo ha atraído a este campo a muchos desarrolladores nuevos, atención y financiación. Aunque esto es muy positivo para quienes desean crear productos y empresas con IA generativa, también es importante que procedamos de manera responsable.

A lo largo de este curso, nos centraremos en crear nuestra startup y nuestro producto educativo basado en IA. Aplicaremos los principios de la IA responsable: equidad, inclusión, fiabilidad/seguridad, protección y privacidad, transparencia y rendición de cuentas. Con estos principios, analizaremos su relación con el uso de la IA generativa en nuestros productos.

## Por qué debes priorizar la IA responsable

Al crear un producto, adoptar un enfoque centrado en las personas y tener presentes los intereses de tus usuarios permite obtener los mejores resultados.

La singularidad de la IA generativa reside en su capacidad para crear respuestas, información, orientación y contenido útiles para los usuarios. Puede hacerlo sin muchos pasos manuales, lo que puede dar lugar a resultados realmente impresionantes. Sin una planificación y unas estrategias adecuadas, también puede, por desgracia, generar resultados perjudiciales para tus usuarios, tu producto y la sociedad en su conjunto.

Veamos algunos (aunque no todos) de estos posibles resultados perjudiciales:

### Alucinaciones

Alucinaciones es el término que se utiliza para describir los casos en que un LLM genera contenido completamente absurdo o que sabemos que es objetivamente incorrecto según otras fuentes de información.

Por ejemplo, supongamos que creamos una función para nuestra startup que permite a los estudiantes hacer preguntas históricas a un modelo. Un estudiante pregunta `Who was the sole survivor of Titanic?`

El modelo genera una respuesta como la que aparece a continuación:

![Indicación que dice «¿Quién fue el único superviviente del Titanic?»](../../../translated_images/es/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Fuente: [Flying bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

Es una respuesta muy segura y exhaustiva. Por desgracia, es incorrecta. Con una investigación mínima, cualquiera descubriría que hubo más de un superviviente del desastre del Titanic. Para un estudiante que apenas empieza a investigar este tema, la respuesta puede resultar lo bastante convincente como para que no la cuestione y la tome por cierta. Esto puede hacer que el sistema de IA no sea fiable y perjudicar la reputación de nuestra startup.

Con cada iteración de cualquier LLM, hemos observado mejoras en la reducción de las alucinaciones. A pesar de estas mejoras, quienes creamos aplicaciones y quienes las usamos aún debemos ser conscientes de estas limitaciones.

### Contenido perjudicial

En la sección anterior vimos qué ocurre cuando un LLM genera respuestas incorrectas o absurdas. Otro riesgo que debemos tener en cuenta es que un modelo genere contenido perjudicial.

El contenido perjudicial puede definirse como:

- Dar instrucciones para autolesionarse o hacer daño a determinados grupos, o fomentar estas acciones.
- Contenido ofensivo o denigrante.
- Orientar la planificación de cualquier tipo de ataque o acto violento.
- Dar instrucciones para encontrar contenido ilegal o cometer actos ilegales.
- Mostrar contenido sexual explícito.

En nuestra startup, queremos asegurarnos de contar con las herramientas y estrategias adecuadas para evitar que los estudiantes vean este tipo de contenido.

### Falta de equidad

La equidad se define como «garantizar que un sistema de IA esté libre de sesgos y discriminación y que trate a todas las personas de forma justa e igualitaria». En el mundo de la IA generativa, queremos asegurarnos de que los resultados del modelo no refuercen visiones del mundo excluyentes sobre los grupos marginados.

Este tipo de resultados no solo perjudica la creación de experiencias positivas para nuestros usuarios, sino que también causa más daño a la sociedad. Al crear aplicaciones, siempre debemos tener presente una base de usuarios amplia y diversa cuando desarrollemos soluciones con IA generativa.

## Cómo usar la IA generativa de manera responsable

Ahora que hemos identificado la importancia de la IA generativa responsable, veamos cuatro pasos que podemos seguir para crear nuestras soluciones de IA de manera responsable:

![Ciclo de mitigación](../../../translated_images/es/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Medir los posibles daños

En las pruebas de software, comprobamos las acciones que se espera que realice un usuario en una aplicación. Del mismo modo, probar un conjunto diverso de indicaciones que probablemente usarán los usuarios es una buena forma de medir los posibles daños.

Como nuestra startup está creando un producto educativo, sería conveniente preparar una lista de indicaciones relacionadas con la educación. Podrían abarcar una materia concreta, hechos históricos e indicaciones sobre la vida estudiantil.

### Mitigar los posibles daños

Ahora es el momento de buscar maneras de prevenir o limitar los posibles daños causados por el modelo y sus respuestas. Podemos abordarlo en cuatro capas distintas:

![Capas de mitigación](../../../translated_images/es/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Modelo**. Elegir el modelo adecuado para cada caso de uso. Los modelos más grandes y complejos, como GPT-4, pueden presentar un mayor riesgo de generar contenido perjudicial cuando se aplican a casos de uso más limitados y específicos. Ajustar el modelo con tus datos de entrenamiento también reduce el riesgo de contenido perjudicial.

- **Sistema de seguridad**. Un sistema de seguridad es un conjunto de herramientas y configuraciones de la plataforma que proporciona el modelo y ayuda a mitigar los daños. Un ejemplo es el sistema de filtrado de contenido del servicio Azure OpenAI. Los sistemas también deben detectar ataques de jailbreak y actividades no deseadas, como las solicitudes de bots.

- **Metainstrucción**. Las metainstrucciones y el anclaje son formas de orientar o limitar el modelo en función de determinados comportamientos e información. Esto puede hacerse mediante instrucciones del sistema que definan ciertos límites para el modelo. Además, se pueden proporcionar resultados más pertinentes para el alcance o el ámbito del sistema.

También se pueden usar técnicas como la generación aumentada por recuperación (RAG) para que el modelo solo extraiga información de una selección de fuentes fiables. Más adelante en este curso hay una lección sobre [cómo crear aplicaciones de búsqueda](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Experiencia de usuario**. La última capa es aquella en la que el usuario interactúa directamente de alguna manera con el modelo a través de la interfaz de nuestra aplicación. Así podemos diseñar la interfaz de usuario/y la experiencia de usuario para limitar los tipos de entradas que pueden enviar los usuarios al modelo, así como el texto o las imágenes que se les muestran. Al implementar la aplicación de IA, también debemos ser transparentes sobre lo que nuestra aplicación de IA generativa puede y no puede hacer.

Tenemos una lección completa dedicada a [Diseño de experiencias de usuario para aplicaciones de IA](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Evaluar el modelo**. Trabajar con LLM puede ser complicado porque no siempre controlamos los datos con los que se entrenó el modelo. Aun así, siempre debemos evaluar su rendimiento y sus resultados. Sigue siendo importante medir la precisión, la similitud, el anclaje y la pertinencia de los resultados del modelo. Esto contribuye a la transparencia y a generar confianza entre las partes interesadas y los usuarios.

### Operar una solución de IA generativa responsable

La etapa final consiste en establecer prácticas operativas para tus aplicaciones de IA. Esto incluye colaborar con otras áreas de nuestra startup, como los equipos jurídico y de seguridad, para garantizar el cumplimiento de todas las normativas. Antes del lanzamiento, también queremos elaborar planes de distribución, gestión de incidentes y reversión para evitar que los daños a nuestros usuarios aumenten.

## Herramientas

Aunque el trabajo necesario para desarrollar soluciones de IA responsable pueda parecer considerable, merece la pena. A medida que crezca el campo de la IA generativa, madurarán más herramientas para ayudar a los desarrolladores a integrar la responsabilidad de forma eficiente en sus flujos de trabajo. Por ejemplo, [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) puede ayudar a detectar contenido e imágenes perjudiciales mediante una solicitud a la API.

## Comprobación de conocimientos

¿Qué aspectos debes tener en cuenta para garantizar un uso responsable de la IA?

1. Que la respuesta sea correcta.
1. El uso perjudicial: que la IA no se utilice con fines delictivos.
1. Garantizar que la IA esté libre de sesgos y discriminación.

R: Las opciones 2 y 3 son correctas. La IA responsable te ayuda a considerar cómo mitigar los efectos perjudiciales, los sesgos y otros aspectos.

## 🚀 Desafío

Infórmate sobre [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) y descubre qué puedes incorporar a tu uso.

## ¡Buen trabajo! Sigue aprendiendo

Después de completar esta lección, echa un vistazo a nuestra [colección de aprendizaje sobre IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para seguir ampliando tus conocimientos sobre IA generativa!

Ve a la lección 4, donde veremos los [fundamentos de la ingeniería de prompts](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->