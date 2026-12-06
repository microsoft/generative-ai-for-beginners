# Verktøy for repositoriet

## Eksporter læreplanen til PDF

Bruk Node.js 22 eller nyere. Kjør følgende fra rotkatalogen til repositoriet:

```shell
npm ci
npm run pdf:install
npm run convert
```

På Linux kan Playwright også kreve systemavhengigheter for nettleseren. Installer dem
med `npx playwright install --with-deps chromium`.

Konvertereren leser Markdown-kapitellenkene i `docs/_sidebar.md` i rekkefølge
og skriver til `pdf/readme.pdf`. Rediger `docsifytopdf.js` for å endre innholdsfilene,
utdatafilbanen, utskriftsmargene eller mediemodusen. Relativt angitte kapittelbilder hentes fra
de opprinnelige katalogene sine. Midlertidig HTML fjernes alltid, også ved feil.

Eksporten bruker Markdown-it og Playwrights Chromium i stedet for den utgåtte
docsify-to-pdf-verktøykjeden. JavaScript i det gjengitte dokumentet er deaktivert.

## Avhengigheter for TypeScript-leksjonene

TypeScript-leksjonsappene krever Node.js 20 eller 22 og nyere. De overstyrer midlertidig
bare nodemons minimatch-avhengighet til versjon 11.0.8 eller nyere fordi
nodemon 3.1.14 fortsatt ber om den sårbare versjon 10. Fjern overstyringen når
nodemon støtter en oppdatert minimatch-versjon oppstrøms.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->