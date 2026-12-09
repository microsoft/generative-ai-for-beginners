# Contribuyendo

Este proyecto acepta contribuciones y sugerencias. La mayoría de las contribuciones requieren que usted
acepte un Acuerdo de Licencia de Contribuidor (CLA) declarando que tiene el derecho de,
y realmente otorga, los derechos para que usemos su contribución. Para más detalles, visite
<https://cla.microsoft.com>.

> Importante: al traducir texto en este repositorio, asegúrese de no usar traducción automática. Verificaremos las traducciones mediante la comunidad, así que por favor ofrezca traducciones solo en idiomas que domine.

Cuando envíe un pull request, un bot de CLA determinará automáticamente si necesita
proporcionar un CLA y decorará el PR adecuadamente (por ejemplo, con etiqueta o comentario). Simplemente siga las
instrucciones proporcionadas por el bot. Solo necesitará hacer esto una vez para todos los repositorios que usan nuestro CLA.

## Código de Conducta

Este proyecto ha adoptado el [Código de Conducta de Código Abierto de Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Para más información lea el [FAQ del Código de Conducta](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) o contacte a [opencode@microsoft.com](mailto:opencode@microsoft.com) con cualquier pregunta o comentario adicional.

## ¿Pregunta o problema?

Por favor, no abra issues en GitHub para preguntas generales de soporte ya que la lista de GitHub debe usarse para solicitudes de funciones y reportes de errores. Así podemos rastrear más fácilmente problemas reales o errores en el código y mantener la discusión general separada del código mismo.

## Errores tipográficos, problemas, bugs y contribuciones

Siempre que envíe algún cambio al repositorio de Generative AI for Beginners, siga estas recomendaciones.

* Siempre bifurque el repositorio a su propia cuenta antes de hacer modificaciones
* No combine múltiples cambios en un solo pull request. Por ejemplo, envíe correcciones de bugs y actualizaciones de documentación en PRs separados
* Si su pull request muestra conflictos de fusión, asegúrese de actualizar su main local para que sea un espejo del main del repositorio antes de hacer modificaciones
* Si envía una traducción, cree un solo PR para todos los archivos traducidos ya que no aceptamos traducciones parciales del contenido
* Si envía correcciones tipográficas o de documentación, puede combinar modificaciones en un solo PR cuando sea adecuado

## Alcance editorial y productos de terceros

Este currículo se centra en tecnologías de Microsoft y estándares abiertos neutrales. Las contribuciones deben servir un propósito educativo claro y no deben tener como principal intención introducir o promover un producto comercial de terceros, servicio hospedado, router de modelos, SDK, servidor MCP u otra oferta específica de un proveedor.

El software de código abierto y las dependencias de terceros pueden ser referenciados cuando sean necesarios para explicar un estándar abierto o un escenario de interoperabilidad, se presenten de manera neutral y no estén centrados en un producto o punto final hospedado de un proveedor. Si su contribución propuesta incluye un producto o servicio específico de un proveedor, abra un issue y obtenga aprobación del mantenedor antes de enviar un pull request.

Los contribuyentes deben revelar cualquier relación relevante de empleo, propiedad, patrocinio u otra afiliación con productos o servicios referenciados en su contribución. No incluya afirmaciones no respaldadas sobre precios, rendimiento, seguridad, privacidad o comparativas. Los ejemplos ejecutables no deben transmitir datos de los aprendices ni realizar acciones públicas mediante un servicio externo de terceros por defecto.

## Guía general para escribir

- Asegúrese de que todas sus URLs estén entre corchetes seguidos por paréntesis sin espacios extras alrededor o dentro `[]()`.
- Asegúrese de que cualquier enlace relativo (es decir, enlaces a otros archivos y carpetas en el repositorio) comience con un `./` refiriéndose a un archivo o carpeta en el directorio de trabajo actual o un `../` refiriéndose a un archivo o carpeta en un directorio padre.
- Asegúrese de que cualquier enlace relativo (es decir, enlaces a otros archivos y carpetas en el repositorio) tenga un ID de seguimiento (es decir, `?` o `&` luego `wt.mc_id=` o `WT.mc_id=`) al final.
- Asegúrese de que cualquier URL de los siguientes dominios _github.com, microsoft.com, visualstudio.com, aka.ms, y azure.com_ tenga un ID de seguimiento (es decir, `?` o `&` luego `wt.mc_id=` o `WT.mc_id=`) al final.
- Asegúrese de que sus enlaces no tengan locales específicos de país (es decir, `/en-us/` o `/en/`).
- Asegúrese de que todas las imágenes estén almacenadas en la carpeta `./images`.
- Asegúrese de que las imágenes tengan nombres descriptivos usando caracteres en inglés, números y guiones en el nombre de su imagen.

## Workflows de GitHub

Para configuración de exportación a PDF y mantenimiento de dependencias TypeScript, vea
[Herramientas del repositorio](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Cuando envíe un pull request, se activarán cuatro workflows diferentes para validar las reglas anteriores.
Simplemente siga las instrucciones listadas aquí para pasar las verificaciones del workflow.

- [Verificar rutas relativas rotas](#check-broken-relative-paths)
- [Verificar que rutas tengan seguimiento](#check-paths-have-tracking)
- [Verificar que URLs tengan seguimiento](#check-urls-have-tracking)
- [Verificar que URLs no tengan locales](#check-urls-dont-have-locale)

### Verificar rutas relativas rotas

Este workflow asegura que cualquier ruta relativa en sus archivos funcione.
Este repositorio se despliega en GitHub Pages, por lo que debe tener mucho cuidado al escribir los enlaces que unen todo para no dirigir a nadie al lugar equivocado.

Para asegurarse de que sus enlaces funcionen correctamente, simplemente use VS Code para comprobarlo.

Por ejemplo, al pasar el cursor sobre cualquier enlace en sus archivos se le sugerirá seguir el enlace presionando **ctrl + click**

![Captura de pantalla de VS Code siguiendo enlaces](../../translated_images/es/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Captura de VS Code con sugerencia para seguir un enlace al pasar el cursor sobre uno.")

Si hace clic en un enlace y no funciona localmente, seguramente activará el workflow y no funcionará en GitHub.

Para solucionar este problema, intente escribir el enlace con la ayuda de VS Code.

Cuando escriba `./` o `../` VS Code le sugerirá opciones disponibles conforme a lo que escribió.

![Captura de pantalla de VS Code seleccionando ruta relativa](../../translated_images/es/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Captura de VS Code mostrando la selección de ruta relativa desde una lista emergente.")

Siga la ruta haciendo clic en el archivo o carpeta deseados y se asegurará que su ruta no esté rota.

Una vez que añada la ruta relativa correcta, guarde y haga push a sus cambios, el workflow se activará nuevamente para verificar sus cambios.
Si pasa la verificación, está listo para continuar.

### Verificar que rutas tengan seguimiento

Este workflow asegura que cualquier ruta relativa tenga seguimiento.
Este repositorio se despliega en GitHub Pages, por lo que necesitamos rastrear el movimiento entre los diferentes archivos y carpetas.

Para asegurarse de que sus rutas relativas tengan seguimiento, simplemente verifique que al final de la ruta tenga el siguiente texto `?wt.mc_id=`.
Si está agregado a sus rutas relativas pasará esta verificación.

Si no, puede obtener el siguiente error.

![Captura de comentario de GitHub por seguimiento faltante en rutas](../../translated_images/es/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Captura de comentario de GitHub que muestra seguimiento faltante en rutas relativas")

Para solucionar este problema, abra la ruta de archivo que el workflow señaló y agregue el ID de seguimiento al final de las rutas relativas.

Una vez que agregue el ID de seguimiento, guarde y haga push a sus cambios, el workflow se activará nuevamente para verificar sus cambios.
Si pasa la verificación, está listo para continuar.

### Verificar que URLs tengan seguimiento

Este workflow asegura que cualquier URL web tenga seguimiento.
Este repositorio está disponible para todos, por lo que debe asegurarse de rastrear el acceso para saber de dónde viene el tráfico.

Para asegurarse de que sus URLs tengan seguimiento, simplemente verifique que al final de la URL tenga el siguiente texto `?wt.mc_id=`.
Si está agregado a sus URLs pasará esta verificación.

Si no, puede obtener el siguiente error.

![Captura de comentario de GitHub por seguimiento faltante en URLs](../../translated_images/es/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Captura de comentario de GitHub que muestra seguimiento faltante en URLs")

Para solucionar este problema, abra la ruta de archivo que el workflow señaló y agregue el ID de seguimiento al final de las URLs.

Una vez que agregue el ID de seguimiento, guarde y haga push a sus cambios, el workflow se activará nuevamente para verificar sus cambios.
Si pasa la verificación, está listo para continuar.

### Verificar que URLs no tengan locales

Este workflow asegura que ninguna URL web tenga un local específico de país.
Este repositorio está disponible para todo el mundo, por lo que debe asegurarse de no incluir locales de su país en las URLs.

Para asegurarse de que sus URLs no tengan locales de país, simplemente verifique que no contengan el texto `/en-us/` o `/en/` o cualquier otro local de idioma en cualquier parte de la URL.
Si no está presente en sus URLs pasará esta verificación.

Si no, puede obtener el siguiente error.

![Captura de comentario de GitHub por local de país en URLs](../../translated_images/es/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Captura de comentario de GitHub que muestra local de país añadido a URLs")

Para solucionar este problema, abra la ruta de archivo que el workflow señaló y elimine el local de país de las URLs.

Una vez que quite el local de país, guarde y haga push a sus cambios, el workflow se activará nuevamente para verificar sus cambios.
Si pasa la verificación, está listo para continuar.

¡Felicidades! Nos pondremos en contacto con usted lo antes posible con comentarios sobre su contribución.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->