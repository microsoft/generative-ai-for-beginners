# Nástroje repozitára

## Export učebného plánu do PDF

Použite Node.js 22 alebo novší. Zo základného adresára repozitára spustite:

```shell
npm ci
npm run pdf:install
npm run convert
```

Na Linuxe môže Playwright tiež vyžadovať systémové závislosti pre prehliadač. Nainštalujte ich
pomocou `npx playwright install --with-deps chromium`.

Konvertor číta odkazy kapitol v Markdown v `docs/_sidebar.md`, postupne,
a zapisuje `pdf/readme.pdf`. Upravte `docsifytopdf.js` na zmenu súborov obsahu,
cesty výstupu, okraje tlače alebo režim média. Relatívne obrázky kapitol sa riešia z
ich pôvodných adresárov. Dočasný HTML sa vždy odstráni, vrátane pri zlyhaní.

Export používa Markdown-it a Chromium od Playwright namiesto vyradeného
nástroja docsify-to-pdf. JavaScript v renderovanom dokumente je vypnutý.

## Závislosti lekcie TypeScript

Aplikácie lekcie TypeScript vyžadujú Node.js 20 alebo 22 a novší. Dočasne
prepíšu iba závislosť minimatch v nodemon na verziu 11.0.8 alebo novšiu, pretože
nodemon 3.1.14 stále požaduje zraniteľnú verziu 10. Odstráňte túto úpravu, keď
nodemon bude podporovať opravenú verziu minimatch v upstream.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->