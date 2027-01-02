# Repositorytools

## Het curriculum exporteren naar PDF

Gebruik Node.js 22 of hoger. Voer vanuit de hoofdmap van de repository het volgende uit:

```shell
npm ci
npm run pdf:install
npm run convert
```

Op Linux heeft Playwright mogelijk ook systeemafhankelijkheden voor de browser nodig. Installeer deze
met `npx playwright install --with-deps chromium`.

De converter leest de Markdown-hoofdstuklinks in `docs/_sidebar.md`, op volgorde,
en schrijft `pdf/readme.pdf`. Bewerk `docsifytopdf.js` om de inhoudsbestanden,
het uitvoerpad, de afdrukmarges of de mediamodus te wijzigen. Relatieve hoofdstukafbeeldingen worden opgezocht vanuit
hun oorspronkelijke mappen. Tijdelijke HTML wordt altijd verwijderd, ook bij fouten.

De export gebruikt Markdown-it en Playwrights Chromium in plaats van de verouderde
docsify-to-pdf-toolchain. JavaScript in het gerenderde document is uitgeschakeld.

## TypeScript-lesafhankelijkheden

De TypeScript-lesapps vereisen Node.js 20 of 22 en hoger. Ze overschrijven tijdelijk
alleen de minimatch-afhankelijkheid van nodemon naar versie 11, omdat nodemon 3.1.14
nog steeds versie 10 vereist. Houd elke vastgezette kopie van minimatch op versie 11.0.10 of
hoger, inclusief de transitieve afhankelijkheid van glob, die niet wordt gedekt door de override van nodemon
. Versies 11.0.6 tot en met 11.0.9 zijn getroffen door
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Verwijder de override zodra nodemon upstream een gepatchte versie van minimatch ondersteunt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->