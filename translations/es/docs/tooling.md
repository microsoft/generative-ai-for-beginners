# Herramientas del repositorio

## Exportar el currículo a PDF

Use Node.js 22 o posterior. Desde la raíz del repositorio, ejecute:

```shell
npm ci
npm run pdf:install
npm run convert
```

En Linux, es posible que Playwright también requiera dependencias del sistema para el navegador. Instálelas
con `npx playwright install --with-deps chromium`.

El convertidor lee los enlaces a capítulos de Markdown en `docs/_sidebar.md`, en orden,
y escribe `pdf/readme.pdf`. Edite `docsifytopdf.js` para cambiar los archivos de contenido,
la ruta de salida, los márgenes de impresión o el modo de medios. Las imágenes relativas de los capítulos se resuelven desde
sus directorios originales. El HTML temporal siempre se elimina, incluso si ocurre un error.

La exportación usa Markdown-it y Chromium de Playwright en lugar de la cadena de herramientas obsoleta
docsify-to-pdf. JavaScript en el documento renderizado está deshabilitado.

## Dependencias de las lecciones de TypeScript

Las aplicaciones de las lecciones de TypeScript requieren Node.js 20 o 22 y versiones posteriores. Temporalmente
reemplazan solo la dependencia minimatch de nodemon por la versión 11 porque nodemon 3.1.14
todavía solicita la versión 10. Mantenga todas las copias bloqueadas de minimatch en la versión 11.0.10 o
posterior, incluida la dependencia transitiva de glob, que la sustitución de nodemon no
cubre. Las versiones 11.0.6 a 11.0.9 están afectadas por
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Elimine la sustitución cuando nodemon admita una versión corregida de minimatch en origen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->