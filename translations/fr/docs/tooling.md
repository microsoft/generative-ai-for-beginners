# Outils du dépôt

## Exporter le curriculum en PDF

Utilisez Node.js 22 ou une version ultérieure. Depuis la racine du dépôt, exécutez :

```shell
npm ci
npm run pdf:install
npm run convert
```

Sur Linux, Playwright peut également nécessiter des dépendances système pour les navigateurs. Installez-les
avec `npx playwright install --with-deps chromium`.

Le convertisseur lit les liens des chapitres Markdown dans `docs/_sidebar.md`, dans l'ordre,
et écrit `pdf/readme.pdf`. Modifiez `docsifytopdf.js` pour changer les fichiers de contenu,
le chemin de sortie, les marges d'impression ou le mode média. Les images relatives des chapitres sont résolues depuis
leurs répertoires d'origine. Le HTML temporaire est toujours supprimé, même en cas d'échec.

L'export utilise Markdown-it et Chromium de Playwright au lieu de la chaîne d'outils docsify-to-pdf obsolète. Le JavaScript dans le document rendu est désactivé.


## Dépendances des leçons TypeScript

Les applications des leçons TypeScript nécessitent Node.js 20, 22 ou versions ultérieures. Elles remplacent temporairement
uniquement la dépendance minimatch de nodemon par la version 11.0.8 ou supérieure car
nodemon 3.1.14 demande toujours la version vulnérable 10. Supprimez ce remplacement lorsque
nodemon prendra en charge une version patchée de minimatch en amont.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->