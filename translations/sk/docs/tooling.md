# Nástroje repozitára

## Export učebných materiálov do PDF

Použite Node.js 22 alebo novší. V koreňovom adresári repozitára spustite:

```shell
npm ci
npm run pdf:install
npm run convert
```

V systéme Linux môže Playwright vyžadovať aj systémové závislosti prehliadača. Nainštalujte ich
pomocou `npx playwright install --with-deps chromium`.

Konvertor číta odkazy na kapitoly v Markdown formáte v súbore `docs/_sidebar.md`, v poradí,
a zapisuje výsledok do súboru `pdf/readme.pdf`. Upravte `docsifytopdf.js` ak chcete zmeniť súbory s obsahom,
výstupnú cestu, okraje pri tlači alebo režim médií. Relatívne obrázky kapitol sa načítavajú z
ich pôvodných adresárov. Dočasný súbor HTML sa vždy odstráni, aj v prípade zlyhania.

Export používa Markdown-it a prehliadač Chromium z Playwrightu namiesto zastaraného nástroja
docsify-to-pdf. JavaScript vo vykreslenom dokumente je vypnutý.

## Závislosti lekcií TypeScriptu

Aplikácie lekcií TypeScriptu vyžadujú Node.js 20 alebo 22 a novší. Dočasne
prepisujú iba závislosť minimatch nástroja nodemon na verziu 11, pretože nodemon 3.1.14
stále požaduje verziu 10. Každú uzamknutú kópiu minimatch udržujte vo verzii 11.0.10 alebo
novšej vrátane tranzitívnej závislosti balíka glob, na ktorú sa prepis v nodemone
nevzťahuje. Verzie 11.0.6 až 11.0.9 sú postihnuté chybou
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Prepis odstráňte, keď bude nodemon podporovať opravenú verziu minimatch v upstream projekte.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->