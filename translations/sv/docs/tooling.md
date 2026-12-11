# Verktyg för kodförrådet

## Exportera kursplanen till PDF

Använd Node.js 22 eller senare. Kör följande från kodförrådets rot:

```shell
npm ci
npm run pdf:install
npm run convert
```

På Linux kan Playwright också kräva systemberoenden för webbläsaren. Installera dem
med `npx playwright install --with-deps chromium`.

Konverteraren läser Markdown-länkarna till kapitel i `docs/_sidebar.md`, i ordning,
och skriver `pdf/readme.pdf`. `docsifytopdf.js` Redigera
för att ändra innehållsfilerna, utdata­sökvägen, utskriftsmarginalerna eller medieläget. Relativa kapitelbilder hämtas från
sina ursprungliga kataloger. Tillfällig HTML tas alltid bort, även vid fel.

Exporten använder Markdown-it och Playwrights Chromium i stället för den avvecklade
docsify-to-pdf-verktygskedjan. JavaScript i det renderade dokumentet är inaktiverat.

## TypeScript-lektionernas beroenden

TypeScript-lektionsapparna kräver Node.js 20 eller senare (inklusive 22). De
åsidosätter tillfälligt endast nodemons minimatch-beroende till version 11, eftersom nodemon 3.1.14
fortfarande begär version 10. Behåll alla låsta minimatch-kopior på version 11.0.10 eller
senare, även globs transitiva beroende, som inte omfattas av nodemon-åsidosättningen.
Versionerna 11.0.6 till 11.0.9 påverkas av
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Ta bort åsidosättningen när nodemon har stöd för en korrigerad version av minimatch i uppströmsprojektet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->