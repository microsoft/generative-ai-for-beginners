# Værktøjer til repository

## Eksportér pensum til PDF

Brug Node.js 22 eller nyere. Kør følgende fra repository-roden:

```shell
npm ci
npm run pdf:install
npm run convert
```

På Linux kan Playwright også kræve systemafhængigheder for browseren. Installér dem
med `npx playwright install --with-deps chromium`.

Konverteren læser Markdown-linksene til kapitlerne i `docs/_sidebar.md`, i rækkefølge,
og skriver `pdf/readme.pdf`. Redigér `docsifytopdf.js` for at ændre indholdsfilerne,
outputstien, udskriftsmargenerne eller medietilstanden. Relative billeder til kapitlerne hentes fra
deres oprindelige mapper. Midlertidig HTML fjernes altid, også ved fejl.

Eksporten bruger Markdown-it og Playwrights Chromium i stedet for den udfasede
værktøjskæde docsify-to-pdf. JavaScript i det gengivne dokument er deaktiveret.

## TypeScript-lektionernes afhængigheder

TypeScript-lektionsappsene kræver Node.js 20 eller 22 og nyere. De tilsidesætter midlertidigt
kun nodemons minimatch-afhængighed til version 11, fordi nodemon 3.1.14
stadig anmoder om version 10. Behold alle låste kopier af minimatch på version 11.0.10 eller
nyere, inklusive globs transitive afhængighed, som nodemon-tilsidesættelsen ikke
omfatter. Versionerne 11.0.6 til og med 11.0.9 er berørt af
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Fjern tilsidesættelsen, når nodemon upstream understøtter en rettet version af minimatch.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->