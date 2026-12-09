# Værktøjer til repository

## Eksportér pensum til PDF

Brug Node.js 22 eller nyere. Kør følgende fra repositoryets rodmappe:

```shell
npm ci
npm run pdf:install
npm run convert
```

På Linux kan Playwright også kræve systemafhængigheder til browseren. Installér dem
med `npx playwright install --with-deps chromium`.

Konverteren læser Markdown-kapitellinkene i `docs/_sidebar.md` i rækkefølge
og skriver til `pdf/readme.pdf`. Redigér `docsifytopdf.js` for at ændre indholdsfilerne,
outputstien, udskriftsmargenerne eller medietilstanden. Relative kapitelbilleder findes ud fra
deres oprindelige mapper. Midlertidig HTML fjernes altid, også ved fejl.

Eksporten bruger Markdown-it og Playwrights Chromium i stedet for den udfasede
docsify-to-pdf-værktøjskæde. JavaScript i det gengivne dokument er deaktiveret.

## TypeScript-lektionsafhængigheder

TypeScript-lektionsappsene kræver Node.js 20 eller 22 og nyere. De tilsidesætter midlertidigt
kun nodemons minimatch-afhængighed til version 11.0.8 eller nyere, fordi
nodemon 3.1.14 stadig anmoder om den sårbare version 10. Fjern tilsidesættelsen, når
nodemon understøtter en opdateret minimatch-version upstream.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->