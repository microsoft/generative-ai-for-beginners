# Herramientas del repositorio

## Exportar el plan de estudios a PDF

Usa Node.js 22 o posterior. Desde la raíz del repositorio, ejecuta:

```shell
npm ci
npm run pdf:install
npm run convert
```

En Linux, Playwright también puede requerir dependencias del sistema para los navegadores. Instálalas
con `npx playwright install --with-deps chromium`.

El convertidor lee los enlaces de capítulos en Markdown en `docs/_sidebar.md`, en orden,
y escribe `pdf/readme.pdf`. Edita `docsifytopdf.js` para cambiar los archivos de contenido,
la ruta de salida, los márgenes de impresión o el modo media. Las imágenes relativas de capítulos se resuelven desde
sus directorios originales. El HTML temporal siempre se elimina, incluso en caso de error.

La exportación usa Markdown-it y Chromium de Playwright en lugar de la cadena de herramientas retirada
docsify-to-pdf. El JavaScript en el documento renderizado está deshabilitado.

## Dependencias de la lección de TypeScript

Las aplicaciones de la lección de TypeScript requieren Node.js 20 o 22 y posteriores. Temporalmente
sobreescriben solamente la dependencia minimatch de nodemon a la versión 11.0.8 o posterior porque
nodemon 3.1.14 todavía solicita la versión vulnerable 10. Elimina la sobreescritura cuando
nodemon soporte una versión parchada de minimatch en upstream.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->