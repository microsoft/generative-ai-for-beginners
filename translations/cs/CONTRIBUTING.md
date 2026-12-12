# Přispívání

Tento projekt vítá příspěvky a návrhy. U většiny příspěvků je nutné
souhlasit se smlouvou o licenci přispěvatele (CLA) která potvrzuje, že máte právo
a skutečně nám udělujete práva k použití vašeho příspěvku. Podrobnosti najdete na
<https://cla.microsoft.com>.

> Důležité: Při překládání textu v tomto repozitáři nepoužívejte strojový překlad. Překlady ověříme prostřednictvím komunity, proto se prosím hlaste pouze k překladům do jazyků, které dobře ovládáte.

Když odešlete pull request, CLA-bot automaticky určí, zda potřebujete
poskytnout CLA, a PR náležitě označí (např. štítkem nebo komentářem). Jednoduše postupujte podle
pokynů bota. Ve všech repozitářích, které používají naši CLA, to budete muset udělat pouze jednou.

## Kodex chování

Tento projekt přijal [Kodex chování Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Další informace najdete v [často kladených otázkách ke Kodexu chování](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) nebo se obraťte na [opencode@microsoft.com](mailto:opencode@microsoft.com) s dalšími dotazy nebo připomínkami.

## Dotaz nebo problém?

Nezakládejte prosím na GitHubu žádosti o obecnou podporu. Seznam GitHubu slouží k požadavkům na funkce a hlášení chyb. Díky tomu můžeme snáze sledovat skutečné problémy a chyby v kódu a oddělit obecnou diskuzi od samotného kódu.

## Překlepy, problémy, chyby a příspěvky

Při odesílání jakýchkoli změn do repozitáře Generative AI for Beginners se prosím řiďte těmito doporučeními.

* Před provedením změn vždy vytvořte fork repozitáře ve svém účtu
* Neslučujte více změn do jednoho pull requestu. Například opravy chyb a aktualizace dokumentace odesílejte v samostatných PR
* Pokud se v pull requestu zobrazují konflikty při slučování, před provedením změn aktualizujte místní větev main tak, aby odpovídala větvi main v hlavním repozitáři
* Pokud odesíláte překlad, vytvořte jeden PR se všemi přeloženými soubory, protože částečné překlady obsahu nepřijímáme
* Pokud odesíláte opravu překlepu nebo dokumentace, můžete podle potřeby spojit změny do jednoho PR

## Rozsah redakčních úprav a produkty třetích stran

Tento studijní program se zaměřuje na technologie Microsoftu a otevřené standardy nezávislé na dodavateli. Příspěvky by měly mít jasný vzdělávací účel a nesmějí primárně sloužit k představení nebo propagaci komerčního produktu třetí strany, hostované služby, směrovače modelů, SDK, serveru MCP ani jiné nabídky specifické pro dodavatele.

Na open source software a závislosti třetích stran lze odkazovat, pokud jsou nezbytné k vysvětlení otevřeného standardu nebo scénáře interoperability, jsou prezentovány neutrálně a nejsou zaměřeny na produkt či hostovaný koncový bod konkrétního dodavatele. Pokud váš navrhovaný příspěvek zahrnuje produkt nebo službu konkrétního dodavatele, založte problém a před odesláním pull requestu si vyžádejte souhlas správce.

Přispěvatelé musí uvést veškeré relevantní pracovní, vlastnické, sponzorské nebo jiné vazby na produkt či službu zmíněnou v jejich příspěvku. Neuvádějte nepodložená tvrzení o cenách, výkonu, zabezpečení, ochraně soukromí ani srovnání. Spustitelné příklady nesmějí ve výchozím nastavení odesílat data studentů ani provádět veřejné akce prostřednictvím externí služby třetí strany.

## Obecné pokyny pro psaní

- Ujistěte se, že všechny adresy URL jsou uzavřeny do hranatých závorek následovaných závorkami, a to bez mezer navíc kolem nich ani uvnitř nich `[]()`.
- Ujistěte se, že každý relativní odkaz (tj. odkazy na jiné soubory a složky v repozitáři) začíná znakem `./` označujícím soubor nebo složku v aktuálním pracovním adresáři, nebo znakem `../` označujícím soubor nebo složku v nadřazeném pracovním adresáři.
- Ujistěte se, že každý relativní odkaz (tj. odkazy na jiné soubory a složky v repozitáři) obsahuje ID sledování (tj. `?` nebo `&` pak `wt.mc_id=` nebo `WT.mc_id=`) na konci. Odkazy do vygenerovaného `translations/` adresáře ID sledování nepotřebují, ale přesto musí odkazovat na existující soubory.
- Ujistěte se, že každá adresa URL z následujících domén _github.com, microsoft.com, visualstudio.com, aka.ms a azure.com_ obsahuje ID sledování (tj. `?` nebo `&` pak `wt.mc_id=` nebo `WT.mc_id=`) na konci.
- Ujistěte se, že odkazy neobsahují lokalizaci pro konkrétní zemi (tj. `/en-us/` nebo `/en/`).
- Ujistěte se, že všechny obrázky jsou uloženy ve složce `./images` .
- Ujistěte se, že názvy obrázků jsou výstižné a používají anglické znaky, číslice a pomlčky.

## Pracovní postupy GitHubu

Informace o nastavení exportu do PDF a správě závislostí TypeScriptu najdete v části
[Nástroje repozitáře](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Po odeslání pull requestu se spustí čtyři různé pracovní postupy, které ověří dodržení výše uvedených pravidel.
Při úspěšném absolvování kontrol pracovních postupů jednoduše postupujte podle zde uvedených pokynů.

- [Kontrola nefunkčních relativních cest](#check-broken-relative-paths)
- [Kontrola přítomnosti ID sledování v cestách](#check-paths-have-tracking)
- [Kontrola přítomnosti ID sledování v adresách URL](#check-urls-have-tracking)
- [Kontrola, zda adresy URL neobsahují lokalizaci](#check-urls-dont-have-locale)

### Kontrola nefunkčních relativních cest

Tento pracovní postup ověřuje, že všechny relativní cesty ve vašich souborech fungují.
Tento repozitář je nasazen na GitHub Pages, proto při zadávání odkazů, které vše propojují, dávejte velký pozor, abyste nikoho nepřesměrovali na nesprávné místo.

Chcete-li ověřit, že odkazy fungují správně, jednoduše je zkontrolujte ve VS Code.

Když například najedete kurzorem na libovolný odkaz v souborech, zobrazí se výzva k otevření odkazu stisknutím **ctrl + kliknutí**

![Snímek obrazovky s otevřením odkazu ve VS Code](../../translated_images/cs/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Pokud na odkaz kliknete a místně nefunguje, pracovní postup se jistě spustí a odkaz nebude fungovat ani na GitHubu.

Opravíte to tak, že odkaz zadáte s pomocí VS Code.

Když zadáte `./` nebo `../` VS Code vám nabídne výběr z dostupných možností podle toho, co jste zadali.

![Snímek obrazovky s výběrem relativní cesty ve VS Code](../../translated_images/cs/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Kliknutím na požadovaný soubor nebo složku cestu otevřete a budete mít jistotu, že není nefunkční.

Jakmile přidáte správnou relativní cestu, uložte změny a odešlete je. Pracovní postup se znovu spustí a ověří vaše změny.
Pokud kontrolou projdete, je vše v pořádku.

### Kontrola přítomnosti ID sledování v cestách

Tento pracovní postup ověřuje, zda relativní cesty obsahují ID sledování, s výjimkou odkazů do vygenerovaného `translations/` adresáře. Kontrola nefunkčních cest přesto ověřuje cíle těchto překladů.
Tento repozitář je nasazen na GitHub Pages, proto musíme sledovat přesuny mezi jednotlivými soubory a složkami.

Chcete-li ověřit, že relativní cesty obsahují ID sledování, zkontrolujte, zda na jejich konci najdete následující text `?wt.mc_id=` na konci cesty.
Pokud je připojen k relativním cestám, touto kontrolou projdete.

Jinak se může zobrazit následující chyba.

![Snímek obrazovky komentáře GitHubu o chybějícím ID sledování v cestách](../../translated_images/cs/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Problém opravíte tak, že otevřete cestu k souboru označenému pracovním postupem a na konec relativních cest přidáte ID sledování.

Po přidání ID sledování změny uložte a odešlete. Pracovní postup se znovu spustí a vaše změny ověří.
Pokud kontrolou projdete, je vše v pořádku.

### Kontrola přítomnosti ID sledování v adresách URL

Tento pracovní postup ověřuje, zda všechny webové adresy URL obsahují ID sledování.
Tento repozitář je dostupný všem, proto je třeba sledovat přístupy, abyste zjistili, odkud návštěvnost přichází.

Chcete-li ověřit, že adresy URL obsahují ID sledování, zkontrolujte, zda na jejich konci najdete následující text `?wt.mc_id=` na konci adresy URL.
Pokud je připojen k adresám URL, touto kontrolou projdete.

Jinak se může zobrazit následující chyba.

![Snímek obrazovky komentáře GitHubu o chybějícím ID sledování v adresách URL](../../translated_images/cs/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Problém opravíte tak, že otevřete cestu k souboru označenému pracovním postupem a na konec adres URL přidáte ID sledování.

Po přidání ID sledování změny uložte a odešlete. Pracovní postup se znovu spustí a vaše změny ověří.
Pokud kontrolou projdete, je vše v pořádku.

### Kontrola, zda adresy URL neobsahují lokalizaci

Tento pracovní postup ověřuje, že žádná webová adresa URL neobsahuje lokalizaci pro konkrétní zemi.
Tento repozitář je dostupný všem lidem na světě, proto do adres URL nezahrnujte lokalizaci své země.

Chcete-li ověřit, že adresy URL neobsahují lokalizaci země, zkontrolujte, zda v nich nenajdete následující text `/en-us/` nebo `/en/` ani jinou lokalizaci jazyka kdekoli v adrese URL.
Pokud se v adresách URL nevyskytuje, touto kontrolou projdete.

Jinak se může zobrazit následující chyba.

![Snímek obrazovky komentáře GitHubu o lokalizaci země v adrese URL](../../translated_images/cs/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Problém opravíte tak, že otevřete cestu k souboru označenému pracovním postupem a z adres URL odstraníte lokalizaci země.

Po odstranění lokalizace země změny uložte a odešlete. Pracovní postup se znovu spustí a vaše změny ověří.
Pokud kontrolou projdete, je vše v pořádku.

Gratulujeme! Co nejdříve se vám ozveme se zpětnou vazbou k vašemu příspěvku.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->