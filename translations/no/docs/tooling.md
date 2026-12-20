# Verktøy for repositoriet

## Eksporter læreplanen til PDF

Bruk Node.js 22 eller nyere. Kjør følgende fra roten av repositoriet:

```shell
npm ci
npm run pdf:install
npm run convert
```

På Linux kan Playwright også kreve systemavhengigheter for nettleseren. Installer dem
med `npx playwright install --with-deps chromium`.

Konverteren leser Markdown-lenkene til kapitlene i `docs/_sidebar.md`, i rekkefølge,
og skriver `pdf/readme.pdf`. Rediger `docsifytopdf.js` for å endre innholdsfilene,
utdatabanen, utskriftsmargene eller mediemodusen. Relative kapittelbilder løses fra
de opprinnelige katalogene. Midlertidig HTML fjernes alltid, også ved feil.

Eksporten bruker Markdown-it og Playwrights Chromium i stedet for den utgåtte
docsify-to-pdf-verktøykjeden. JavaScript i det gjengitte dokumentet er deaktivert.

## Avhengigheter for TypeScript-leksjonene

TypeScript-leksjonsappene krever Node.js 20 eller 22 og nyere. De overstyrer midlertidig
bare minimatch-avhengigheten til nodemon til versjon 11, fordi nodemon 3.1.14
fortsatt ber om versjon 10. Sørg for at alle låste kopier av minimatch er versjon 11.0.10 eller
nyere, inkludert globs transitive avhengighet, som overstyringen for nodemon ikke
dekker. Versjonene 11.0.6 til og med 11.0.9 er berørt av
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Fjern overstyringen når nodemon støtter en oppdatert minimatch-versjon oppstrøms.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->