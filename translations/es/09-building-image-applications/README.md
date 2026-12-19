# Construyendo aplicaciones de generación de imágenes

[![Construyendo aplicaciones de generación de imágenes](../../../translated_images/es/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

Hay más en los LLM que la generación de texto. También puedes generar imágenes a partir de descripciones de texto. Las imágenes como modalidad son útiles en MedTech, arquitectura, turismo, desarrollo de juegos, marketing y más. En esta lección revisamos los modelos actuales de **GPT Image** y construimos una aplicación de generación de imágenes.

## Introducción

La generación de imágenes te permite convertir un comando en lenguaje natural en una imagen. En esta lección trabajamos con la familia de modelos **`gpt-image`** de OpenAI, la generación actual de modelos de imagen disponible en **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** y la plataforma OpenAI. Estos modelos reemplazan a los antiguos modelos DALL·E (DALL·E 2/3 son legado).

A lo largo de la lección usamos una startup ficticia, **Edu4All**, que construye herramientas de aprendizaje. El equipo quiere generar ilustraciones para tareas y materiales de estudio.

## Objetivos de aprendizaje

Al final de esta lección podrás:

- Explicar qué es la generación de imágenes y dónde es útil.
- Entender la familia de modelos `gpt-image` y cómo difiere de los modelos heredados DALL·E.
- Construir una aplicación de generación de imágenes en Python (y TypeScript / .NET).
- Editar imágenes y aplicar medidas de seguridad con metaprompts.

## ¿Qué es la generación de imágenes?

Los modelos de generación de imágenes crean imágenes a partir de un comando de texto. Los modelos modernos como `gpt-image` se basan en técnicas de transformadores + difusión: el modelo aprende la relación entre texto e imágenes durante el entrenamiento y luego, dado un comando, iterativamente "limpia el ruido" aleatorio para formar una imagen que coincide con la descripción.

Dos familias bien conocidas de modelos de imagen son:

- **`gpt-image` (OpenAI)** - la generación actual, usada en esta lección. Soporta generación de texto a imagen y edición de imágenes (pintura con máscara).
- **Midjourney** - un modelo popular de terceros con su propio servicio y flujo de trabajo basado en Discord.

> Los modelos de imagen más antiguos de OpenAI - **DALL·E 2** y **DALL·E 3** - son legado. DALL·E 3 ya no está disponible para nuevas implementaciones, y características como `create_variation` solo existían en DALL·E 2. Usa los modelos `gpt-image` para aplicaciones nuevas.

### ¿Qué modelo `gpt-image` debería usar?

**Revisión del ciclo de vida, 11 de diciembre de 2026:** Los ejemplos de Python y TypeScript ahora usan **`gpt-image-2.5-flare`**, con los formatos de solicitud de generación y edición que se describen a continuación. Flare es la opción de imágenes rápida para el uso diario; usamos calidad media en lugar de la configuración máxima, más costosa. Esta migración elimina la dependencia directa de OpenAI `gpt-image-2` cierre, pero **no garantiza que no haya obsolescencia hasta el 11 de junio de 2027**. Azure y OpenAI directamente tienen calendarios diferentes.

| Modelo | Notas |
| --- | --- |
| **`gpt-image-2.5-flare`** | Nueva opción de muestra. El calendario general de Azure indica que la versión `2026-09-09`, con disponibilidad general, se retira el 9 de septiembre de 2027; la referencia de la API Images indica la instantánea `2026-09-08`. Comprueba la versión de implementación y el SKU exactos en lugar de tratar esas fechas como intercambiables. OpenAI directo usa la instantánea `gpt-image-2.5-flare-2026-09-08`, sin ningún cierre anunciado en el calendario consultado; eso no es una garantía de seis meses. |
| `gpt-image-2` | Opción de muestra anterior. La versión de Azure `2026-04-21` se retira el 21 de octubre de 2027. OpenAI directo la ha marcado como obsoleta y la cierra el 10 de febrero de 2027. |
| `gpt-image-2.5-sunburst` | Otra opción de Azure con disponibilidad general en el calendario. No es necesaria para este ejercicio; evalúa su costo y calidad antes de cambiar. |
| `gpt-image-1.5` | La retirada de Azure el 16 de junio de 2027 deja solo cinco días después de la fecha límite, no garantiza que no se marque como obsoleta. OpenAI directo la cerró el 1 de diciembre de 2026. |
| `gpt-image-1-mini` | Azure la retira el 7 de abril de 2027; OpenAI directo la cerró el 1 de diciembre de 2026. No es un reemplazo para este período. |
| `gpt-image-1` | La oferta de vista previa de Azure se retiró el 28 de octubre de 2026. No la implementes. |

Azure documenta Flare en el endpoint v1 de [generación](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) y [endpoint de edición](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Ambos aceptan `1024x1024`, `quality="medium"` y `output_format="png"` y devuelven datos de imagen en base64. No envíe el parámetro heredado `response_format` parámetro. El [ficha del modelo de OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) confirma la generación, la edición y el inpainting para la instantánea directa de OpenAI.

Antes de aprovisionar, completa la [revisión del ciclo de vida del proveedor](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), incluidas las fechas de desuso para nuevos clientes, la disponibilidad regional y el costo. Los formatos de API se comprobaron con la documentación y pruebas sin conexión, no mediante una implementación de imagen en vivo.

**El laboratorio en vivo sigue bloqueado durante este período de revisión.** No se devolvió ninguna entrada de Flare
en el catálogo regional del recurso de prueba consultado, y no se
implementó ningún modelo de imagen. La política de imágenes de Direct OpenAI establece un aviso mínimo de retiro de tres meses,
no de seis meses. Las instrucciones siguientes conservan el ejercicio de generación y
edición para una implementación aprobada por separado; ni los bytes de PNG simulados
ni la generación de texto de Foundry Local verifican este laboratorio de imágenes.

> **Importante:** los modelos `gpt-image` devuelven la imagen generada en **base64** (`b64_json`), no en una URL. Tu código decodifica la cadena base64 a bytes y la guarda; no hay URL de imagen para descargar.

## Configuración

Puedes ejecutar los ejemplos contra **Azure OpenAI en Microsoft Foundry** (los ejemplos `aoai-*`) o la **plataforma OpenAI** (los ejemplos `oai-*`).

### 1. Crear y desplegar un modelo

Para Azure, selecciona una `gpt-image-2.5-flare` implementación después de comprobar la versión exacta, la región y el ciclo de vida indicados arriba. Usa el [crear una guía de recursos](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) si aún no tienes un recurso compatible. Para OpenAI directo, confirma que tienes acceso a `gpt-image-2.5-flare-2026-09-08`. Las solicitudes de imágenes generan cargos; el script de OpenAI directo realiza una solicitud de generación y una solicitud de edición.

### 2. Configura tu `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Encuentra estos valores en la **Implementaciones** página de tu recurso en el [portal de Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Mantén la implementación de imagen separada de `AZURE_OPENAI_DEPLOYMENT`, que otras lecciones usan para texto. Los scripts independientes de Azure y la aplicación de TypeScript siguen aceptando la variable antigua como alternativa para las configuraciones existentes que solo usan imágenes.

Para usar OpenAI directamente, establece `OPENAI_API_KEY`. El script usa de forma predeterminada la instantánea fechada de Flare; establece `OPENAI_IMAGE_MODEL` solo cuando quieras elegir intencionalmente otro modelo de imagen compatible y revisado en cuanto a su ciclo de vida.

### 3. Instala las librerías

Crea un `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Luego crea y activa un entorno virtual e instala:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Construye la aplicación

Crea `app.py` con el siguiente código. Genera una imagen y la guarda como PNG.

```python
import os
import base64
from openai import OpenAI
from PIL import Image
import dotenv

dotenv.load_dotenv()

# Point the client at your Azure OpenAI (Microsoft Foundry) resource.
# The v1 Images API does not need a dated api-version parameter.
client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

deployment = os.environ["AZURE_OPENAI_IMAGE_DEPLOYMENT"]

result = client.images.generate(
    model=deployment,
    prompt='Bunny on a horse, holding a lollipop, on a foggy meadow where it grows daffodils',
    size="1024x1024",   # also 1536x1024 (landscape), 1024x1536 (portrait), or "auto"
    quality="medium",
    output_format="png",
    n=1,
)

# gpt-image models return base64 (b64_json), not a URL - decode it to bytes.
image_bytes = base64.b64decode(result.data[0].b64_json)

os.makedirs("images", exist_ok=True)
image_path = os.path.join("images", "generated-image.png")
with open(image_path, "wb") as f:
    f.write(image_bytes)

Image.open(image_path).show()
```

Ejecútalo con `python app.py`. Obtendrás un PNG guardado en `images/`.

> Cada llamada a `images.generate` produce una imagen diferente para el mismo comando – los modelos de imagen no tienen un parámetro `temperature` (ese es un control de generación de texto). Para obtener variedad, simplemente llama a la API de nuevo; para reducir variedad, haz tu comando más específico.

## Editando imágenes

`gpt-image` los modelos pueden **editar** una imagen existente: proporciona la imagen, una **máscara** (que marca el área que se cambiará), y una indicación que describa el cambio. Al igual que las generaciones, las ediciones se devuelven como datos en base64. Una máscara debe ser un PNG de menos de 4 MB, tener las mismas dimensiones que la imagen de entrada y usar píxeles transparentes para el área que se cambiará.

Ejecuta este ejemplo desde el directorio de la lección para usar la imagen del salón y la máscara correspondiente en `images/`. Usa el mismo cliente y la misma implementación que el ejemplo de generación. Usa `images.edit`, no la obsoleta DALL-E `images.create_variation` operación.

```python
with open("images/sunlit_lounge.png", "rb") as source, open("images/mask.png", "rb") as mask:
    result = client.images.edit(
        model=deployment,
        image=source,
        mask=mask,
        prompt="A sunlit indoor lounge area with a pool containing a flamingo",
        size="1024x1024",
        quality="medium",
        output_format="png",
        n=1,
    )
image_bytes = base64.b64decode(result.data[0].b64_json)
with open("images/edited-image.png", "wb") as f:
    f.write(image_bytes)
```

<div style="display: flex; justify-content: space-between; align-items: center; margin: 20px 0;">
  <img src="../../../translated_images/es/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/es/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/es/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Estableciendo límites con metaprompts

Cuando puedas generar imágenes, necesitas medidas para que tu app no produzca contenido inseguro o fuera de la marca. Un **metaprompt** es un texto que antepones al comando del usuario para limitar la salida del modelo.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# pasar `prompt` a client.images.generate(...)
```

Cada imagen ahora se genera dentro de los límites establecidos por el metaprompt. Combina esto con los filtros de contenido integrados en Microsoft Foundry para una defensa en profundidad.

## Tarea - habilitemos a los estudiantes

Los estudiantes de Edu4All necesitan imágenes para sus evaluaciones. Construye una app que genere imágenes de **monumentos** (qué monumentos eliges es decisión tuya) colocados en diferentes contextos creativos, por ejemplo, un lugar famoso al atardecer con un niño observando.

Pruébalo tú mismo y luego compara con las soluciones de referencia:

- **Python (Azure) solución:** Compara tu trabajo con [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) aplicación:** Explora el ejemplo completo de generación en [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) aplicación:** Consulta el ejemplo directo de OpenAI en [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) aplicación:** Explora [el proyecto de generación de imágenes](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) cuaderno:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) conserva su ruta de SDK anterior. El contrato de solicitud de Flare y el tiempo de ejecución aún necesitan validación; para esta migración, usa el ejemplo v1 de Python o TypeScript.

Para practicar con orientación, trabaja con los cuadernos de [la carpeta de Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` para Azure o `oai-assignment.ipynb` para OpenAI.

## ¡Buen trabajo! Continúa aprendiendo

Después de completar esta lección, revisa nuestra [colección de aprendizaje de IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para seguir mejorando tus conocimientos en IA generativa.

Dirígete a la lección 10 para seguir aprendiendo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->