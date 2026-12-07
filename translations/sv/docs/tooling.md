# Verktyg för kodförrådet

## Exportera kursplanen till PDF

Använd Node.js 22 eller senare. Kör följande från kodförrådets rot:

```shell
npm ci
npm run pdf:install
npm run convert
```

På Linux kan Playwright också behöva systemberoenden för webbläsaren. Installera dem
med `npx playwright install --with-deps chromium`.

Konverteraren läser Markdown-länkarna till kapitel i `docs/_sidebar.md`, i ordning,
och skriver `pdf/readme.pdf`. Redigera `docsifytopdf.js` för att ändra innehållsfiler,
utdatasökväg, utskriftsmarginaler eller medialäge. Relativa kapitelbilder hämtas från
sina ursprungliga kataloger. Tillfällig HTML tas alltid bort, även vid fel.

Exporten använder Markdown-it och Playwrights Chromium i stället för den utfasade
docsify-to-pdf-verktygskedjan. JavaScript i det renderade dokumentet är inaktiverat.

## Beroenden för TypeScript-lektioner

TypeScript-lektionsapparna kräver Node.js 20 eller 22 och senare. De åsidosätter tillfälligt
endast nodemons minimatch-beroende till version 11.0.8 eller senare eftersom
nodemon 3.1.14 fortfarande begär den sårbara version 10. Ta bort åsidosättningen när
nodemon uppströms stöder en korrigerad version av minimatch.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->