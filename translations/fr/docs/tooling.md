# Outils du dépôt

## Exporter le programme en PDF

Utilisez Node.js 22 ou une version ultérieure. Depuis la racine du dépôt, exécutez :

```shell
npm ci
npm run pdf:install
npm run convert
```

Sous Linux, Playwright peut également nécessiter des dépendances système pour le navigateur. Installez-les
avec `npx playwright install --with-deps chromium`.

Le convertisseur lit les liens des chapitres Markdown dans `docs/_sidebar.md`, dans l’ordre,
et écrit `pdf/readme.pdf`. Modifiez `docsifytopdf.js` pour changer les fichiers de contenu,
le chemin de sortie, les marges d’impression ou le mode média. Les images des chapitres utilisant des chemins relatifs sont résolues depuis
leurs répertoires d’origine. Les fichiers HTML temporaires sont toujours supprimés, même en cas d’échec.

L’export utilise Markdown-it et Chromium de Playwright plutôt que l’ancienne chaîne d’outils
docsify-to-pdf. Le JavaScript est désactivé dans le document rendu.

## Dépendances des leçons TypeScript

Les applications des leçons TypeScript nécessitent Node.js 20 ou 22 et une version ultérieure. Elles remplacent temporairement
uniquement la dépendance minimatch de nodemon par la version 11, car nodemon 3.1.14
demande encore la version 10. Conservez toutes les copies verrouillées de minimatch à la version 11.0.10 ou
ultérieure, y compris la dépendance transitive de glob, que la surcharge de nodemon ne
couvre pas. Les versions 11.0.6 à 11.0.9 sont concernées par
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Supprimez la surcharge lorsque nodemon prendra en charge en amont une version corrigée de minimatch.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->