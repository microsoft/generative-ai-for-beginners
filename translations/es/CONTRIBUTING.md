# Contribuir

Este proyecto agradece las contribuciones y sugerencias. La mayoría de las contribuciones requieren que
acepte un Acuerdo de licencia de contribuidor (CLA) declarando que tiene derecho a
y que, de hecho, nos concede los derechos para usar su contribución. Para obtener más información, visite
<https://cla.microsoft.com>.

> Importante: al traducir texto en este repositorio, asegúrese de no usar traducción automática. Verificaremos las traducciones a través de la comunidad, así que ofrézcase como voluntario únicamente para traducir a idiomas que domine.

Cuando envíe una solicitud de incorporación de cambios, un bot de CLA determinará automáticamente si necesita
proporcionar un CLA y etiquetará la solicitud de incorporación de cambios como corresponda (por ejemplo, con una etiqueta o un comentario). Solo tiene que seguir las
instrucciones que proporciona el bot. Solo tendrá que hacerlo una vez en todos los repositorios que usan nuestro CLA.

## Código de conducta

Este proyecto ha adoptado el [Código de conducta de código abierto de Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Para obtener más información, lea las [preguntas frecuentes sobre el Código de conducta](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) o escriba a [opencode@microsoft.com](mailto:opencode@microsoft.com) si tiene alguna otra pregunta o comentario.

## ¿Tiene una pregunta o un problema?

No abra incidencias de GitHub para preguntas generales de soporte, ya que la lista de GitHub debe usarse para solicitudes de funciones e informes de errores. De esta manera, podemos hacer un seguimiento más sencillo de los problemas o errores reales del código y mantener separadas las conversaciones generales del código en sí.

## Erratas, problemas, errores y contribuciones

Siempre que envíe cambios al repositorio Generative AI for Beginners, siga estas recomendaciones.

* Bifurque siempre el repositorio en su propia cuenta antes de realizar modificaciones
* No combine varios cambios en una sola solicitud de incorporación de cambios. Por ejemplo, envíe las correcciones de errores y las actualizaciones de documentación en solicitudes de incorporación de cambios separadas
* Si su solicitud de incorporación de cambios muestra conflictos de fusión, asegúrese de actualizar su copia local de main para que refleje la rama main del repositorio principal antes de realizar modificaciones
* Si va a enviar una traducción, cree una sola solicitud de incorporación de cambios para todos los archivos traducidos, ya que no aceptamos traducciones parciales del contenido
* Si va a corregir una errata o un problema de documentación, puede combinar las modificaciones en una sola solicitud de incorporación de cambios cuando corresponda

## Alcance editorial y productos de terceros

Este plan de estudios se centra en las tecnologías de Microsoft y en los estándares abiertos independientes de proveedores. Las contribuciones deben tener un propósito educativo claro y no deben estar destinadas principalmente a introducir o promocionar un producto comercial de terceros, un servicio hospedado, un enrutador de modelos, un SDK, un servidor MCP u otra oferta específica de un proveedor.

Se puede hacer referencia a software de código abierto y dependencias de terceros cuando sean necesarias para explicar un estándar abierto o un escenario de interoperabilidad, se presenten de manera neutral y no se centren en el producto o punto de conexión hospedado de un proveedor. Si su contribución propuesta incluye un producto o servicio específico de un proveedor, abra una incidencia y obtenga la aprobación de los responsables del mantenimiento antes de enviar una solicitud de incorporación de cambios.

Los colaboradores deben declarar cualquier relación pertinente de empleo, propiedad, patrocinio u otra afiliación con un producto o servicio mencionado en su contribución. No incluya afirmaciones no fundamentadas sobre precios, rendimiento, seguridad, privacidad o comparativas. Los ejemplos ejecutables no deben transmitir datos de los alumnos ni realizar acciones públicas a través de un servicio externo de terceros de forma predeterminada.

## Pautas generales de redacción

- Asegúrese de que todas las URL estén entre corchetes cuadrados seguidos de paréntesis, sin espacios adicionales alrededor ni dentro de ellos `[]()`.
- Asegúrese de que cualquier enlace relativo (es decir, enlaces a otros archivos y carpetas del repositorio) comience con un `./` que haga referencia a un archivo o carpeta ubicados en el directorio de trabajo actual, o con un `../` que haga referencia a un archivo o carpeta ubicados en un directorio de trabajo superior.
- Asegúrese de que cualquier enlace relativo (es decir, enlaces a otros archivos y carpetas del repositorio) tenga un ID de seguimiento (es decir, `?` o `&` luego `wt.mc_id=` o `WT.mc_id=`) al final. Los enlaces al directorio generado `translations/` están exentos de los ID de seguimiento, pero deben apuntar a archivos existentes.
- Asegúrese de que cualquier URL de los siguientes dominios _github.com, microsoft.com, visualstudio.com, aka.ms y azure.com_ tenga un ID de seguimiento (es decir, `?` o `&` luego `wt.mc_id=` o `WT.mc_id=`) al final.
- Asegúrese de que sus enlaces no incluyan una configuración regional específica de un país (es decir, `/en-us/` o `/en/`).
- Asegúrese de que todas las imágenes estén guardadas en la carpeta `./images` .
- Asegúrese de que las imágenes tengan nombres descriptivos que usen caracteres ingleses, números y guiones.

## Flujos de trabajo de GitHub

Para obtener información sobre la configuración de la exportación a PDF y el mantenimiento de dependencias de TypeScript, consulte
[Herramientas del repositorio](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Al enviar una solicitud de incorporación de cambios, se activarán cuatro flujos de trabajo diferentes para validar las reglas anteriores.
Solo tiene que seguir las instrucciones que se indican aquí para superar las comprobaciones de los flujos de trabajo.

- [Comprobar rutas relativas rotas](#check-broken-relative-paths)
- [Comprobar que las rutas tengan seguimiento](#check-paths-have-tracking)
- [Comprobar que las URL tengan seguimiento](#check-urls-have-tracking)
- [Comprobar que las URL no tengan configuración regional](#check-urls-dont-have-locale)

### Comprobar rutas relativas rotas

Este flujo de trabajo comprueba que todas las rutas relativas de sus archivos funcionen.
Este repositorio se implementa en GitHub Pages, así que debe tener mucho cuidado al escribir los enlaces que conectan todo para no dirigir a nadie al lugar equivocado.

Para asegurarse de que sus enlaces funcionen correctamente, simplemente use VS Code para comprobarlo.

Por ejemplo, al pasar el cursor sobre cualquier enlace de sus archivos, se le indicará que puede seguirlo presionando **Ctrl + clic**

![Captura de pantalla de VS Code con la opción para seguir enlaces](../../translated_images/es/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Si hace clic en un enlace y no funciona localmente, seguramente activará el flujo de trabajo y tampoco funcionará en GitHub.

Para solucionar este problema, intente escribir el enlace con la ayuda de VS Code.

Al escribir `./` o `../` VS Code le indicará que elija entre las opciones disponibles según lo que haya escrito.

![Captura de pantalla de VS Code para seleccionar una ruta relativa](../../translated_images/es/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Siga la ruta haciendo clic en el archivo o la carpeta que desee y así se asegurará de que no esté rota.

Una vez que agregue la ruta relativa correcta, guarde e inserte los cambios para que el flujo de trabajo se vuelva a activar y los verifique.
Si supera la comprobación, todo estará listo.

### Comprobar que las rutas tengan seguimiento

Este flujo de trabajo comprueba que las rutas relativas tengan ID de seguimiento, excepto los enlaces al directorio generado `translations/` . La comprobación de rutas rotas sigue validando esos destinos de traducción.
Este repositorio se implementa en GitHub Pages, por lo que necesitamos hacer un seguimiento de los movimientos entre los distintos archivos y carpetas.

Para asegurarse de que sus rutas relativas tengan seguimiento, compruebe que incluyan el siguiente texto `?wt.mc_id=` al final de la ruta.
Si lo añade a sus rutas relativas, superará esta comprobación.

De lo contrario, puede que aparezca el siguiente error.

![Captura de pantalla del comentario de GitHub que muestra rutas sin ID de seguimiento](../../translated_images/es/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Para solucionar este problema, intente abrir la ruta del archivo que señaló el flujo de trabajo y agregar el ID de seguimiento al final de las rutas relativas.

Una vez que agregue el ID de seguimiento, guarde e inserte los cambios para que el flujo de trabajo se vuelva a activar y los verifique.
Si supera la comprobación, todo estará listo.

### Comprobar que las URL tengan seguimiento

Este flujo de trabajo comprueba que todas las URL web tengan seguimiento.
Este repositorio está disponible para todos, así que debe asegurarse de hacer un seguimiento del acceso para saber de dónde proviene el tráfico.

Para asegurarse de que sus URL tengan seguimiento, compruebe que incluyan el siguiente texto `?wt.mc_id=` al final de la URL.
Si lo añade a sus URL, superará esta comprobación.

De lo contrario, puede que aparezca el siguiente error.

![Captura de pantalla del comentario de GitHub que muestra URL sin ID de seguimiento](../../translated_images/es/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Para solucionar este problema, intente abrir la ruta del archivo que señaló el flujo de trabajo y agregar el ID de seguimiento al final de las URL.

Una vez que agregue el ID de seguimiento, guarde e inserte los cambios para que el flujo de trabajo se vuelva a activar y los verifique.
Si supera la comprobación, todo estará listo.

### Comprobar que las URL no tengan configuración regional

Este flujo de trabajo comprueba que ninguna URL web incluya una configuración regional específica de un país.
Este repositorio está disponible para personas de todo el mundo, así que asegúrese de no incluir la configuración regional de su país en las URL.

Para asegurarse de que sus URL no incluyan la configuración regional de un país, compruebe que no tengan el siguiente texto `/en-us/` ni `/en/` ni ninguna otra configuración regional de idioma en ninguna parte de la URL.
Si no aparece en sus URL, superará esta comprobación.

De lo contrario, puede que aparezca el siguiente error.

![Captura de pantalla del comentario de GitHub que muestra la configuración regional del país añadida a las URL](../../translated_images/es/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Para solucionar este problema, intente abrir la ruta del archivo que señaló el flujo de trabajo y quitar la configuración regional del país de las URL.

Una vez que quite la configuración regional del país, guarde e inserte los cambios para que el flujo de trabajo se vuelva a activar y los verifique.
Si supera la comprobación, todo estará listo.

¡Enhorabuena!! Nos pondremos en contacto con usted lo antes posible para darle comentarios sobre su contribución.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->