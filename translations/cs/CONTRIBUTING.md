# Přispívání

Tento projekt vítá příspěvky a návrhy. Většina příspěvků vyžaduje, abyste
souhlasili se smlouvou Contributor License Agreement (CLA), která potvrzuje, že máte právo nám
udělit oprávnění k použití svého příspěvku a že nám toto oprávnění skutečně udělujete. Podrobnosti najdete na
<https://cla.microsoft.com>.

> Důležité: při překladu textu v tomto repozitáři nepoužívejte strojový překlad. Překlady budeme ověřovat prostřednictvím komunity, proto se prosím hlaste pouze k překladům do jazyků, které dobře ovládáte.

Když odešlete žádost o přijetí změn (pull request), bot CLA automaticky určí, zda potřebujete
poskytnout CLA, a podle toho označí PR (například štítkem nebo komentářem). Jednoduše postupujte podle
pokynů od bota. Tento postup stačí absolvovat pouze jednou pro všechna úložiště, která používají naši CLA.

## Kodex chování

Tento projekt přijal [Kodex chování pro open source projekty Microsoftu](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Další informace najdete v [častých otázkách ke kodexu chování](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst), případně se s dalšími otázkami či komentáři obraťte na [opencode@microsoft.com](mailto:opencode@microsoft.com).

## Máte dotaz nebo problém?

Nezakládejte prosím na GitHubu problémy s obecnými dotazy na podporu, protože seznam GitHub issues slouží k podávání žádostí o nové funkce a hlášení chyb. Díky tomu můžeme snadněji sledovat skutečné problémy a chyby v kódu a oddělit obecnou diskusi od samotného kódu.

## Překlepy, potíže, chyby a příspěvky

Kdykoli odesíláte změny do repozitáře Generative AI for Beginners, řiďte se prosím těmito doporučeními.

* Než provedete úpravy, vždy si repozitář forkněte do svého účtu
* Neslučujte více změn do jedné žádosti o přijetí změn. Opravu chyby a aktualizace dokumentace například odešlete v samostatných PR
* Pokud se v žádosti o přijetí změn objeví konflikty při slučování, před provedením úprav aktualizujte svou místní větev main tak, aby odpovídala větvi main v hlavním repozitáři
* Pokud odesíláte překlad, vytvořte jeden PR se všemi přeloženými soubory, protože nepřijímáme pouze částečné překlady obsahu
* Pokud odesíláte opravu překlepu nebo dokumentace, můžete vhodné úpravy spojit do jednoho PR

## Redakční záběr a produkty třetích stran

Tyto studijní materiály se zaměřují na technologie Microsoftu a otevřené standardy nezávislé na dodavatelích. Příspěvky by měly mít jasný vzdělávací účel a nesmí primárně sloužit k představení nebo propagaci komerčního produktu třetí strany, hostované služby, směrovače modelů, sady SDK, serveru MCP ani jiné nabídky konkrétního dodavatele.

Na software s otevřeným zdrojovým kódem a závislosti třetích stran lze odkazovat, pokud jsou nezbytné k vysvětlení otevřeného standardu nebo scénáře interoperability, jsou prezentovány nezaujatě a nezaměřují se na produkt či hostovaný koncový bod konkrétního dodavatele. Pokud váš navrhovaný příspěvek zahrnuje produkt nebo službu konkrétního dodavatele, založte issue a před odesláním žádosti o přijetí změn si vyžádejte souhlas správců projektu.

Přispěvatelé musí uvést veškeré relevantní pracovní, vlastnické, sponzorské či jiné vazby na produkt nebo službu, které se jejich příspěvek týká. Neuvádějte nepodložená tvrzení o cenách, výkonu, zabezpečení, ochraně soukromí ani srovnání. Spustitelné příklady nesmí ve výchozím nastavení odesílat údaje účastníků kurzu ani provádět veřejné akce prostřednictvím externí služby třetí strany.

## Obecné pokyny k psaní

- Ujistěte se, že všechny adresy URL jsou uzavřené v hranatých závorkách, za nimiž následují kulaté závorky, bez mezer navíc kolem nich nebo uvnitř nich `[]()`.
- Ujistěte se, že každý relativní odkaz (tj. odkaz na jiné soubory a složky v repozitáři) začíná na `./` odkazujícím na soubor nebo složku v aktuálním pracovním adresáři, případně na `../` odkazujícím na soubor nebo složku v nadřazeném pracovním adresáři.
- Ujistěte se, že každý relativní odkaz (tj. odkaz na jiné soubory a složky v repozitáři) má na konci sledovací ID (tj. `?` nebo `&` a poté `wt.mc_id=` nebo `WT.mc_id=`).
- Ujistěte se, že každá adresa URL z následujících domén _github.com, microsoft.com, visualstudio.com, aka.ms a azure.com_ má na konci sledovací ID (tj. `?` nebo `&` a poté `wt.mc_id=` nebo `WT.mc_id=`).
- Ujistěte se, že vaše odkazy neobsahují lokalizaci pro konkrétní zemi (tj. `/en-us/` nebo `/en/`).
- Ujistěte se, že jsou všechny obrázky uložené ve složce `./images`.
- Ujistěte se, že mají obrázky popisné názvy, které obsahují anglické znaky, čísla a pomlčky.

## Pracovní postupy GitHubu

Informace o nastavení exportu do PDF a údržbě závislostí TypeScriptu najdete v části
[Nástroje repozitáře](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Po odeslání žádosti o přijetí změn se spustí čtyři různé pracovní postupy, které ověří dodržení výše uvedených pravidel.
Chcete-li úspěšně projít kontrolami pracovních postupů, jednoduše postupujte podle zde uvedených pokynů.

- [Kontrola nefunkčních relativních cest](#check-broken-relative-paths)
- [Kontrola sledovacích ID v cestách](#check-paths-have-tracking)
- [Kontrola sledovacích ID v adresách URL](#check-urls-have-tracking)
- [Kontrola lokalizace v adresách URL](#check-urls-dont-have-locale)

### Kontrola nefunkčních relativních cest

Tento pracovní postup ověřuje, že všechny relativní cesty v souborech fungují.
Tento repozitář je nasazen na GitHub Pages, proto musíte při zadávání odkazů, které vše propojují, dávat velký pozor, abyste nikoho nepřesměrovali na nesprávné místo.

Správnou funkčnost odkazů snadno ověříte pomocí VS Code.

Když například najedete na jakýkoli odkaz v souborech, zobrazí se možnost přejít na něj stisknutím **ctrl + kliknutí**

![Snímek obrazovky VS Code s možností otevřít odkaz](../../translated_images/cs/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Snímek obrazovky výzvy VS Code k otevření odkazu po najetí na odkaz.")

Pokud na odkaz kliknete a místně nefunguje, pracovní postup se určitě spustí a odkaz nebude fungovat ani na GitHubu.

Tento problém zkuste vyřešit zadáním odkazu pomocí VS Code.

Když zadáte `./` nebo `../`, VS Code vám nabídne dostupné možnosti podle toho, co jste zadali.

![Snímek obrazovky VS Code s výběrem relativní cesty](../../translated_images/cs/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Snímek obrazovky vyskakovacího seznamu VS Code pro výběr relativní cesty.")

Cestu vyberete kliknutím na požadovaný soubor nebo složku a budete mít jistotu, že není nefunkční.

Jakmile přidáte správnou relativní cestu, uložíte změny a odešlete je, pracovní postup se znovu spustí a ověří vaše změny.
Pokud kontrolou projdete, můžete pokračovat.

### Kontrola sledovacích ID v cestách

Tento pracovní postup ověřuje, že každá relativní cesta obsahuje sledovací ID.
Tento repozitář je nasazen na GitHub Pages, proto musíme sledovat pohyb mezi jednotlivými soubory a složkami.

Sledovací ID v relativních cestách ověříte tak, že na konci cesty vyhledáte následující text `?wt.mc_id=`.
Pokud je připojený k vašim relativním cestám, kontrolou projdete.

Jinak se může zobrazit následující chyba.

![Snímek obrazovky komentáře GitHubu s upozorněním na chybějící sledovací ID v cestách](../../translated_images/cs/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Snímek obrazovky komentáře GitHubu upozorňujícího na chybějící sledovací ID v relativních cestách")

Tento problém vyřešíte tak, že otevřete cestu k souboru, na kterou upozornil pracovní postup, a na konec relativních cest přidáte sledovací ID.

Jakmile přidáte sledovací ID, uložíte změny a odešlete je, pracovní postup se znovu spustí a ověří vaše změny.
Pokud kontrolou projdete, můžete pokračovat.

### Kontrola sledovacích ID v adresách URL

Tento pracovní postup ověřuje, že každá webová adresa URL obsahuje sledovací ID.
Tento repozitář je dostupný všem, proto je potřeba sledovat přístupy, abychom věděli, odkud návštěvnost přichází.

Sledovací ID v adresách URL ověříte tak, že na konci adresy URL vyhledáte následující text `?wt.mc_id=`.
Pokud je připojený k vašim adresám URL, kontrolou projdete.

Jinak se může zobrazit následující chyba.

![Snímek obrazovky komentáře GitHubu s upozorněním na chybějící sledovací ID v adresách URL](../../translated_images/cs/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Snímek obrazovky komentáře GitHubu upozorňujícího na chybějící sledovací ID v adresách URL")

Tento problém vyřešíte tak, že otevřete cestu k souboru, na kterou upozornil pracovní postup, a na konec adres URL přidáte sledovací ID.

Jakmile přidáte sledovací ID, uložíte změny a odešlete je, pracovní postup se znovu spustí a ověří vaše změny.
Pokud kontrolou projdete, můžete pokračovat.

### Kontrola lokalizace v adresách URL

Tento pracovní postup ověřuje, že webové adresy URL neobsahují lokalizaci pro konkrétní zemi.
Tento repozitář je dostupný lidem z celého světa, proto do adres URL nezahrnujte lokalizaci své země.

Zda adresy URL neobsahují lokalizaci země, ověříte tak, že v nich vyhledáte následující text `/en-us/` nebo `/en/` či lokalizaci pro jakýkoli jiný jazyk.
Pokud se ve vašich adresách URL nenachází, kontrolou projdete.

Jinak se může zobrazit následující chyba.

![Snímek obrazovky komentáře GitHubu s upozorněním na lokalizaci země](../../translated_images/cs/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Snímek obrazovky komentáře GitHubu upozorňujícího na lokalizaci země v adresách URL")

Tento problém vyřešíte tak, že otevřete cestu k souboru, na kterou upozornil pracovní postup, a z adres URL odstraníte lokalizaci země.

Jakmile odstraníte lokalizaci země, uložíte změny a odešlete je, pracovní postup se znovu spustí a ověří vaše změny.
Pokud kontrolou projdete, můžete pokračovat.

Gratulujeme! Co nejdříve se vám ozveme se zpětnou vazbou k vašemu příspěvku.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->