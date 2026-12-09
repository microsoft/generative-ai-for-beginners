# Strumenti del repository

## Esportare il programma didattico in PDF

Usa Node.js 22 o versioni successive. Dalla radice del repository, esegui:

```shell
npm ci
npm run pdf:install
npm run convert
```

Su Linux, Playwright potrebbe richiedere anche le dipendenze di sistema del browser. Installale
con `npx playwright install --with-deps chromium`.

Il convertitore legge, nell'ordine, i collegamenti ai capitoli Markdown in `docs/_sidebar.md`
e scrive `pdf/readme.pdf`. Modifica `docsifytopdf.js` per cambiare i file dei contenuti,
il percorso di output, i margini di stampa o la modalità dei media. I percorsi relativi delle immagini dei capitoli
vengono risolti a partire dalle rispettive directory originali. L'HTML temporaneo viene sempre rimosso, anche in caso di errore.

L'esportazione usa Markdown-it e Chromium di Playwright invece della toolchain
docsify-to-pdf, ormai dismessa. JavaScript è disabilitato nel documento renderizzato.

## Dipendenze delle lezioni TypeScript

Le app delle lezioni TypeScript richiedono Node.js 20 o 22 e versioni successive. Sovrascrivono temporaneamente
solo la dipendenza minimatch di nodemon alla versione 11.0.8 o successiva, perché
nodemon 3.1.14 richiede ancora la vulnerabile versione 10. Rimuovi la sovrascrittura quando
nodemon supporterà a monte una versione di minimatch corretta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->