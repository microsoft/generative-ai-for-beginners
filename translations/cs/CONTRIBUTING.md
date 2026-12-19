# Přispívání

Tento projekt vítá příspěvky a návrhy. Většina příspěvků vyžaduje, abyste
souhlasili s licenční smlouvou pro přispěvatele (CLA) a prohlásili, že máte právo
a skutečně nám udělujete práva k použití svého příspěvku. Podrobnosti najdete na
<https://cla.microsoft.com>.

> Důležité: při překladu textu v tomto úložišti nepoužívejte strojový překlad. Překlady ověříme prostřednictvím komunity, proto se prosím hlaste pouze k překladům do jazyků, které dobře ovládáte.

Když odešlete pull request, bot CLA automaticky určí, zda potřebujete
poskytnout CLA, a odpovídajícím způsobem označí PR (např. štítek, komentář). Jednoduše postupujte podle
pokynů od bota. To budete muset udělat pouze jednou napříč všemi úložišti, která používají naše CLA.

## Kodex chování

Tento projekt přijal [Kodex chování pro open source od Microsoftu](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Další informace najdete v [často kladených otázkách ke Kodexu chování](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) nebo se obraťte na [opencode@microsoft.com](mailto:opencode@microsoft.com) s dalšími dotazy nebo připomínkami.

## Dotaz nebo problém?

Nezakládejte na GitHubu žádosti o obecnou podporu, protože seznam GitHubu slouží k podávání žádostí o nové funkce a hlášení chyb. Díky tomu můžeme snáze sledovat skutečné problémy a chyby v kódu a oddělit obecnou diskusi od diskuse o samotném kódu.

## Překlepy, problémy, chyby a příspěvky

Při odesílání jakýchkoli změn do úložiště Generative AI for Beginners se řiďte těmito doporučeními.

* Než provedete změny, vždy si vytvořte fork úložiště ve svém vlastním účtu
* Neslučujte více změn do jednoho pull requestu. Například opravu chyby a aktualizace dokumentace odešlete v samostatných PR
* Pokud se v pull requestu zobrazují konflikty při slučování, před provedením změn zajistěte, aby vaše místní větev main odpovídala větvi main v hlavním úložišti
* Pokud odesíláte překlad, vytvořte jeden PR se všemi přeloženými soubory, protože částečné překlady obsahu nepřijímáme
* Pokud odesíláte opravu překlepu nebo dokumentace, můžete podle potřeby sloučit změny do jednoho PR

## Redakční zaměření a produkty třetích stran

Tento vzdělávací program se zaměřuje na technologie Microsoftu a otevřené standardy nezávislé na dodavatelích. Příspěvky by měly mít jasný vzdělávací účel a nesmějí být zaměřené především na představení nebo propagaci komerčního produktu třetí strany, hostované služby, směrovače modelů, sady SDK, serveru MCP ani jiné nabídky specifické pro konkrétního dodavatele.

Na open source software a závislosti třetích stran lze odkazovat, pokud jsou potřebné k vysvětlení otevřeného standardu nebo scénáře interoperability, jsou prezentovány nestranně a nezaměřují se na produkt dodavatele ani jeho hostovaný koncový bod. Pokud váš navrhovaný příspěvek zahrnuje produkt nebo službu konkrétního dodavatele, založte issue a před odesláním pull requestu si vyžádejte souhlas správců projektu.

Přispěvatelé musí uvést veškeré relevantní pracovní, vlastnické, sponzorské či jiné vazby na produkt nebo službu zmíněné v jejich příspěvku. Neuvádějte nepodložená tvrzení o cenách, výkonu, zabezpečení, ochraně soukromí ani srovnání. Spustitelné příklady nesmějí ve výchozím nastavení odesílat data účastníků ani provádět veřejné akce prostřednictvím externí služby třetí strany.

## Obecné pokyny k psaní

- Zajistěte, aby všechny adresy URL byly uzavřeny do hranatých závorek, za nimiž následuje kulatá závorka, a aby kolem nich ani uvnitř nich nebyly žádné mezery `[]()`.
- Zajistěte, aby každý relativní odkaz (tj. odkazy na jiné soubory a složky v úložišti) začínal znakem `./` označujícím soubor nebo složku v aktuálním pracovním adresáři nebo `../` označujícím soubor nebo složku v nadřazeném pracovním adresáři.
- Zajistěte, aby každý relativní odkaz (tj. odkazy na jiné soubory a složky v úložišti) obsahoval sledovací ID (tj. `?` nebo `&` a pak `wt.mc_id=` nebo `WT.mc_id=`) na konci. Odkazy do vygenerovaného adresáře jsou od požadavku na sledovací ID osvobozeny, ale stále musí odkazovat na existující soubory. `translations/` adresáře jsou od požadavku na sledovací ID osvobozeny, ale stále musí odkazovat na existující soubory.
- Zajistěte, aby každá adresa URL z následujících domén _github.com, microsoft.com, visualstudio.com, aka.ms a azure.com_ obsahovala sledovací ID (tj. `?` nebo `&` a pak `wt.mc_id=` nebo `WT.mc_id=`) na konci.
- Zajistěte, aby odkazy neobsahovaly místní nastavení pro konkrétní zemi (tj. `/en-us/` nebo `/en/`).
- Zajistěte, aby byly všechny obrázky uloženy ve složce `./images` .
- Zajistěte, aby názvy obrázků byly výstižné a používaly anglické znaky, číslice a pomlčky.

## Pracovní postupy GitHubu

Informace o nastavení exportu do PDF a údržbě závislostí TypeScriptu najdete v části
[Nástroje úložiště](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Po odeslání pull requestu se spustí čtyři různé pracovní postupy, které ověří dodržení výše uvedených pravidel.
Postupujte podle zde uvedených pokynů, abyste úspěšně prošli kontrolami pracovních postupů.

- [Kontrola nefunkčních relativních cest](#check-broken-relative-paths)
- [Kontrola sledování cest](#check-paths-have-tracking)
- [Kontrola sledování adres URL](#check-urls-have-tracking)
- [Kontrola místního nastavení v adresách URL](#check-urls-dont-have-locale)

### Kontrola nefunkčních relativních cest

Tento pracovní postup ověřuje, zda fungují relativní cesty ve vašich souborech.
Toto úložiště je nasazeno na GitHub Pages, proto při zadávání odkazů, které vše propojují, dbejte na to, abyste nikoho nepřesměrovali na nesprávné místo.

Správné fungování odkazů můžete snadno ověřit ve VS Code.

Když například najedete kurzorem na libovolný odkaz v souborech, zobrazí se výzva k otevření odkazu stisknutím kláves **Ctrl + kliknutí**

![Snímek obrazovky s otevřením odkazu ve VS Code](../../translated_images/cs/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Pokud na odkaz kliknete a místně nefunguje, pracovní postup jej určitě označí jako chybný a nebude fungovat ani na GitHubu.

Chcete-li tento problém vyřešit, zkuste odkaz zadat pomocí VS Code.

Když zadáte `./` nebo `../` VS Code vám nabídne výběr z dostupných možností podle toho, co jste zadali.

![Snímek obrazovky s výběrem relativní cesty ve VS Code](../../translated_images/cs/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Kliknutím na požadovaný soubor nebo složku přejděte na příslušnou cestu a budete mít jistotu, že cesta není nefunkční.

Po zadání správné relativní cesty změny uložte a odešlete. Znovu se spustí pracovní postup, který vaše změny ověří.
Pokud kontrolou projdete, máte hotovo.

### Kontrola sledování cest

Tento pracovní postup ověřuje, zda relativní cesty obsahují sledovací ID, s výjimkou odkazů do vygenerovaného `translations/` adresáře. Kontrola nefunkčních cest stále ověřuje cíle těchto překladů.
Toto úložiště je nasazeno na GitHub Pages, proto musíme sledovat pohyb mezi jednotlivými soubory a složkami.

Zda relativní cesty obsahují sledování, snadno ověříte kontrolou následujícího textu `?wt.mc_id=` na konci cesty.
Pokud je tento text připojen k relativním cestám, kontrolou projdete.

V opačném případě se může zobrazit následující chyba.

![Snímek obrazovky s komentářem kontroly GitHubu o chybějícím sledování cest](../../translated_images/cs/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Chcete-li tento problém vyřešit, otevřete cestu k souboru označenou pracovním postupem a na konec relativních cest přidejte sledovací ID.

Po přidání sledovacího ID změny uložte a odešlete. Znovu se spustí pracovní postup, který vaše změny ověří.
Pokud kontrolou projdete, máte hotovo.

### Kontrola sledování adres URL

Tento pracovní postup ověřuje, zda webové adresy URL obsahují sledovací údaje.
Toto úložiště je dostupné všem, proto je třeba sledovat přístupy, abychom věděli, odkud návštěvnost přichází.

Zda adresy URL obsahují sledovací údaje, snadno ověříte kontrolou následujícího textu `?wt.mc_id=` na konci adresy URL.
Pokud je tento text připojen k adresám URL, kontrolou projdete.

V opačném případě se může zobrazit následující chyba.

![Snímek obrazovky s komentářem kontroly GitHubu o chybějícím sledování adres URL](../../translated_images/cs/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Chcete-li tento problém vyřešit, otevřete cestu k souboru označenou pracovním postupem a na konec adres URL přidejte sledovací ID.

Po přidání sledovacího ID změny uložte a odešlete. Znovu se spustí pracovní postup, který vaše změny ověří.
Pokud kontrolou projdete, máte hotovo.

### Kontrola místního nastavení v adresách URL

Tento pracovní postup ověřuje, zda webové adresy URL neobsahují místní nastavení pro konkrétní zemi.
Toto úložiště je dostupné lidem po celém světě, proto do adres URL nezahrnujte místní nastavení pro svou zemi.

Zda adresy URL neobsahují místní nastavení země, snadno ověříte kontrolou následujícího textu `/en-us/` nebo `/en/` ani jiné místní nastavení jazyka kdekoli v adrese URL.
Pokud se tento text v adresách URL nevyskytuje, kontrolou projdete.

V opačném případě se může zobrazit následující chyba.

![Snímek obrazovky s komentářem kontroly GitHubu o místním nastavení země](../../translated_images/cs/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Chcete-li tento problém vyřešit, otevřete cestu k souboru označenou pracovním postupem a z adres URL odstraňte místní nastavení země.

Po odstranění místního nastavení země změny uložte a odešlete. Znovu se spustí pracovní postup, který vaše změny ověří.
Pokud kontrolou projdete, máte hotovo.

Gratulujeme! Co nejdříve se vám ozveme se zpětnou vazbou k vašemu příspěvku.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->