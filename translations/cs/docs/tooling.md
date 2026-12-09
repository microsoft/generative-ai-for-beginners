# Nástroje repozitáře

## Export učebních osnov do PDF

Použijte Node.js 22 nebo novější. V kořenovém adresáři repozitáře spusťte:

```shell
npm ci
npm run pdf:install
npm run convert
```

V Linuxu může Playwright také vyžadovat systémové závislosti prohlížeče. Nainstalujte je
pomocí `npx playwright install --with-deps chromium`.

Převodník čte odkazy na kapitoly v Markdownu v souboru `docs/_sidebar.md` v daném pořadí
a zapisuje `pdf/readme.pdf`. Upravte `docsifytopdf.js`, chcete-li změnit soubory s obsahem,
výstupní cestu, okraje tisku nebo režim média. Cesty k obrázkům kapitol jsou relativní k jejich
původním adresářům. Dočasné HTML se vždy odstraní, i v případě selhání.

Export využívá Markdown-it a Chromium z Playwrightu namísto zastaralé sady nástrojů
docsify-to-pdf. JavaScript ve vykresleném dokumentu je zakázán.

## Závislosti lekcí TypeScriptu

Aplikace lekcí TypeScriptu vyžadují Node.js 20 nebo 22 a novější. Dočasně
přepisují pouze závislost minimatch nástroje nodemon na verzi 11.0.8 nebo novější, protože
nodemon 3.1.14 stále požaduje zranitelnou verzi 10. Přepis odeberte, až bude
nodemon v upstreamu podporovat opravenou verzi minimatch.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->