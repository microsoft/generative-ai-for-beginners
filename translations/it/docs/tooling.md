# Strumenti del repository

## Esportare il programma del corso in PDF

Usa Node.js 22 o versioni successive. Dalla directory principale del repository, esegui:

```shell
npm ci
npm run pdf:install
npm run convert
```

Su Linux, Playwright potrebbe richiedere anche le dipendenze di sistema del browser. Installale
con `npx playwright install --with-deps chromium`.

Il convertitore legge i collegamenti ai capitoli in Markdown in `docs/_sidebar.md`, nell’ordine,
e scrive `pdf/readme.pdf`. Modifica `docsifytopdf.js` per cambiare i file di contenuto,
il percorso di output, i margini di stampa o la modalità multimediale. Le immagini dei capitoli con percorsi relativi vengono risolte rispetto
alle directory originali. L’HTML temporaneo viene sempre rimosso, anche in caso di errore.

L’esportazione usa Markdown-it e Chromium di Playwright anziché la toolchain
docsify-to-pdf, ormai dismessa. JavaScript nel documento visualizzato è disabilitato.

## Dipendenze delle lezioni TypeScript

Le app delle lezioni TypeScript richiedono Node.js 20 o 22 e versioni successive. Sovrascrivono temporaneamente
solo la dipendenza minimatch di nodemon, impostandola alla versione 11, perché nodemon 3.1.14
richiede ancora la versione 10. Mantieni ogni copia di minimatch bloccata alla versione 11.0.10 o
successiva, inclusa la dipendenza transitiva di glob, che la sovrascrittura di nodemon non
copre. Le versioni dalla 11.0.6 alla 11.0.9 sono interessate da
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Rimuovi la sovrascrittura quando nodemon supporterà a monte una versione di minimatch con la correzione.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->