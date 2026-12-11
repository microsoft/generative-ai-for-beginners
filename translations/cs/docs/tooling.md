# Nástroje pro práci s repozitářem

## Export kurikula do PDF

Použijte Node.js 22 nebo novější. V kořenovém adresáři repozitáře spusťte:

```shell
npm ci
npm run pdf:install
npm run convert
```

V Linuxu může Playwright vyžadovat také systémové závislosti prohlížeče. Nainstalujte je
pomocí `npx playwright install --with-deps chromium`.

Převaděč čte odkazy na kapitoly Markdownu uvedené v `docs/_sidebar.md`, v daném pořadí,
a zapisuje `pdf/readme.pdf`. Upravte `docsifytopdf.js` a změňte soubory s obsahem,
cestu výstupu, okraje tisku nebo režim média. Relativní obrázky kapitol se hledají v
jejich původních adresářích. Dočasné HTML se vždy odstraní, i v případě selhání.

Export používá Markdown-it a Chromium v Playwrightu namísto již vyřazeného
nástrojového řetězce docsify-to-pdf. JavaScript v renderovaném dokumentu je zakázán.

## Závislosti lekcí TypeScriptu

Aplikace lekcí TypeScriptu vyžadují Node.js 20 nebo 22 a novější. Dočasně
přepisují pouze závislost minimatch nástroje nodemon na verzi 11, protože nodemon 3.1.14
stále požaduje verzi 10. Udržujte každou uzamčenou kopii minimatch na verzi 11.0.10 nebo
novější, včetně tranzitivní závislosti glob, na kterou se přepsání nodemon nevztahuje
Verze 11.0.6 až 11.0.9 jsou postiženy chybou
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Přepis odstraňte, až nodemon začne upstream podporovat opravenou verzi minimatch.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->