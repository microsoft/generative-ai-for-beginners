# Hulpmiddelen voor de repository

## Het curriculum exporteren naar PDF

Gebruik Node.js 22 of hoger. Voer vanuit de hoofdmap van de repository het volgende uit:

```shell
npm ci
npm run pdf:install
npm run convert
```

Op Linux heeft Playwright mogelijk ook browser-systeemafhankelijkheden nodig. Installeer ze
met `npx playwright install --with-deps chromium`.

De converter leest de Markdown-hoofdstuklinks in `docs/_sidebar.md`, in volgorde,
en schrijft `pdf/readme.pdf`. Bewerk `docsifytopdf.js` om de inhoudsbestanden,
het uitvoerpad, de afdrukmarges of de mediamodus te wijzigen. Relatieve hoofdstukafbeeldingen worden opgehaald uit
hun oorspronkelijke mappen. Tijdelijke HTML wordt altijd verwijderd, ook als er een fout optreedt.

De export gebruikt Markdown-it en Playwrights Chromium in plaats van de verouderde
docsify-to-pdf-toolchain. JavaScript in het gerenderde document is uitgeschakeld.

## Afhankelijkheden van TypeScript-lessen

De TypeScript-lesapps vereisen Node.js 20 of 22 en hoger. Ze overschrijven tijdelijk
alleen de minimatch-afhankelijkheid van nodemon naar versie 11.0.8 of hoger, omdat
nodemon 3.1.14 nog steeds de kwetsbare versie 10 aanvraagt. Verwijder de overschrijving wanneer
nodemon upstream ondersteuning biedt voor een gepatchte versie van minimatch.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->