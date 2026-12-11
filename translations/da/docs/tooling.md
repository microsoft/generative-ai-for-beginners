# Værktøjer til repositoryet

## Eksportér pensum til PDF

Brug Node.js 22 eller nyere. Kør følgende fra repositoryets rod:

```shell
npm ci
npm run pdf:install
npm run convert
```

På Linux kan Playwright også kræve browserens systemafhængigheder. Installer dem
med `npx playwright install --with-deps chromium`.

Konverteringsværktøjet læser Markdown-kapitellinkene i `docs/_sidebar.md`, i rækkefølge,
og skriver `pdf/readme.pdf`. Rediger `docsifytopdf.js` for at ændre indholdsfilerne,
outputstien, udskriftsmargenerne eller medietilstanden. Relative kapitelbilleder indlæses fra
deres oprindelige mapper. Midlertidig HTML fjernes altid, også hvis der opstår en fejl.

Eksporten bruger Markdown-it og Playwrights Chromium i stedet for den udfasede
docsify-to-pdf-værktøjskæde. JavaScript i det renderede dokument er deaktiveret.

## TypeScript-lektionernes afhængigheder

TypeScript-lektionernes apps kræver Node.js 20 eller 22 og nyere versioner. De tilsidesætter midlertidigt
kun nodemons minimatch-afhængighed med version 11, fordi nodemon 3.1.14
stadig anmoder om version 10. Sørg for, at alle låste kopier af minimatch er version 11.0.10 eller
nyere, inklusive den transitive afhængighed til glob, som nodemon-tilsidesættelsen ikke
omfatter. Version 11.0.6 til og med 11.0.9 er berørt af
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Fjern tilsidesættelsen, når nodemon understøtter en rettet version af minimatch upstream.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->