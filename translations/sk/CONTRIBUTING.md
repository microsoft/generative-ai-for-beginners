# Prispievanie

Tento projekt víta príspevky a návrhy. Väčšina príspevkov vyžaduje, aby ste
súhlasili s licenčnou zmluvou pre prispievateľov (CLA) a vyhlásili, že máte právo
udeliť nám práva na použitie svojho príspevku a že nám ich skutočne udeľujete. Podrobnosti nájdete na stránke
<https://cla.microsoft.com>.

> Dôležité: Pri preklade textu v tomto repozitári nepoužívajte strojový preklad. Preklady budeme overovať prostredníctvom komunity, preto sa hláste iba k prekladom do jazykov, ktoré dobre ovládate.

Keď odošlete žiadosť o stiahnutie zmien, bot CLA automaticky určí, či musíte
poskytnúť CLA, a podľa toho žiadosť o stiahnutie zmien označí (napr. štítkom alebo komentárom). Stačí postupovať podľa
pokynov bota. Tento úkon budete musieť vykonať iba raz pre všetky repozitáre, ktoré používajú našu CLA.

## Kódex správania

Tento projekt prijal [Kódex správania pre open source od spoločnosti Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Ďalšie informácie nájdete v [často kladených otázkach ku Kódexu správania](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) alebo sa obráťte na [opencode@microsoft.com](mailto:opencode@microsoft.com) v prípade ďalších otázok alebo pripomienok.

## Otázka alebo problém?

Neotvárajte problémy na GitHube so všeobecnými otázkami týkajúcimi sa podpory. Zoznam GitHubu slúži na požiadavky na nové funkcie a hlásenia chýb. Vďaka tomu môžeme jednoduchšie sledovať skutočné problémy alebo chyby v kóde a oddeliť všeobecnú diskusiu od samotného kódu.

## Preklepy, problémy, chyby a príspevky

Pri odosielaní akýchkoľvek zmien do repozitára Generative AI for Beginners dodržiavajte nasledujúce odporúčania.

* Pred vykonaním úprav vždy vytvorte fork repozitára vo svojom účte
* Nekombinujte viacero zmien v jednej žiadosti o stiahnutie zmien. Napríklad opravy chýb a aktualizácie dokumentácie odosielajte v samostatných žiadostiach o stiahnutie zmien
* Ak sa v žiadosti o stiahnutie zmien zobrazujú konflikty pri zlučovaní, pred vykonaním úprav aktualizujte svoju lokálnu vetvu main tak, aby zodpovedala vetve main v hlavnom repozitári
* Ak odosielate preklad, vytvorte jednu žiadosť o stiahnutie zmien so všetkými preloženými súbormi, pretože čiastočné preklady obsahu neprijímame
* Ak nahlasujete preklep alebo opravu dokumentácie, podľa potreby môžete zmeny spojiť do jednej žiadosti o stiahnutie zmien

## Redakčný rozsah a produkty tretích strán

Tento učebný plán sa zameriava na technológie Microsoftu a otvorené štandardy nezávislé od dodávateľov. Príspevky by mali mať jasný vzdelávací účel a ich hlavným zámerom nesmie byť predstavenie ani propagácia komerčného produktu tretej strany, hostovanej služby, smerovača modelov, súpravy SDK, servera MCP ani inej ponuky špecifickej pre konkrétneho dodávateľa.

Na softvér s otvoreným zdrojovým kódom a závislosti tretích strán možno odkazovať, ak sú potrebné na vysvetlenie otvoreného štandardu alebo scenára interoperability, sú prezentované neutrálne a nezameriavajú sa na produkt ani hostovaný koncový bod konkrétneho dodávateľa. Ak váš navrhovaný príspevok zahŕňa produkt alebo službu konkrétneho dodávateľa, pred odoslaním žiadosti o stiahnutie zmien otvorte problém a získajte súhlas správcov repozitára.

Prispievatelia musia uviesť všetky relevantné pracovné, vlastnícke, sponzorské alebo iné vzťahy s produktom či službou, na ktoré sa v príspevku odkazuje. Neuvádzajte nepodložené tvrdenia o cenách, výkone, zabezpečení, ochrane súkromia ani porovnaní. Spustiteľné príklady nesmú predvolene odosielať údaje študentov ani vykonávať verejné akcie prostredníctvom externej služby tretej strany.

## Všeobecné pokyny na písanie

- Všetky adresy URL uzatvárajte do hranatých zátvoriek, za ktorými nasledujú okrúhle zátvorky, a nevkladajte okolo nich ani dovnútra medzery `[]()`.
- Každý relatívny odkaz musí (t. j. odkaz na iné súbory a priečinky v repozitári) začínať na `./` a odkazovať na súbor alebo priečinok v aktuálnom pracovnom adresári, prípadne na `../` a odkazovať na súbor alebo priečinok v nadradenom pracovnom adresári.
- Každý relatívny odkaz musí (t. j. odkaz na iné súbory a priečinky v repozitári) obsahovať identifikátor sledovania (t. j. `?` alebo `&` potom `wt.mc_id=` alebo `WT.mc_id=`) na svojom konci. Odkazy do generovaného `translations/` adresára sú z požiadavky na identifikátory sledovania vyňaté, stále však musia smerovať na existujúce súbory.
- Každá adresa URL z nasledujúcich domén _github.com, microsoft.com, visualstudio.com, aka.ms a azure.com_ musí obsahovať identifikátor sledovania (t. j. `?` alebo `&` potom `wt.mc_id=` alebo `WT.mc_id=`) na svojom konci.
- Zabezpečte, aby odkazy neobsahovali lokalitu špecifickú pre danú krajinu (t. j. `/en-us/` alebo `/en/`).
- Všetky obrázky ukladajte do priečinka `./images` .
- Obrázky pomenujte výstižne a v názvoch používajte anglické znaky, čísla a pomlčky.

## Pracovné postupy GitHubu

Informácie o nastavení exportu do PDF a údržbe závislostí TypeScriptu nájdete v časti
[Nástroje repozitára](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Po odoslaní žiadosti o stiahnutie zmien sa spustia štyri rôzne pracovné postupy, ktoré overia dodržiavanie predchádzajúcich pravidiel.
Ak chcete úspešne prejsť kontrolami pracovných postupov, postupujte podľa pokynov uvedených tu.

- [Kontrola nefunkčných relatívnych ciest](#check-broken-relative-paths)
- [Kontrola prítomnosti identifikátorov sledovania v cestách](#check-paths-have-tracking)
- [Kontrola prítomnosti identifikátorov sledovania v adresách URL](#check-urls-have-tracking)
- [Kontrola, či adresy URL neobsahujú lokalitu](#check-urls-dont-have-locale)

### Kontrola nefunkčných relatívnych ciest

Tento pracovný postup overuje, či všetky relatívne cesty vo vašich súboroch fungujú.
Tento repozitár je nasadený na stránkach GitHub Pages, preto pri zadávaní odkazov, ktoré všetko prepájajú, postupujte veľmi opatrne, aby ste nikoho neposlali na nesprávne miesto.

Ak sa chcete uistiť, že odkazy fungujú správne, jednoducho ich skontrolujte vo VS Code.

Keď napríklad v súboroch podržíte kurzor nad ľubovoľným odkazom, zobrazí sa výzva na jeho otvorenie stlačením **klávesu Ctrl a kliknutím**

![Snímka obrazovky s otvorením odkazu vo VS Code](../../translated_images/sk/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Ak na odkaz kliknete a lokálne nefunguje, pracovný postup sa určite spustí a odkaz nebude fungovať ani na GitHube.

Ak chcete tento problém vyriešiť, skúste cestu zadať pomocou VS Code.

Keď zadáte `./` alebo `../` VS Code vám ponúkne možnosti, ktoré zodpovedajú zadanému textu.

![Snímka obrazovky s výberom relatívnej cesty vo VS Code](../../translated_images/sk/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Kliknutím vyberte požadovaný súbor alebo priečinok a budete mať istotu, že cesta je správna.

Po pridaní správnej relatívnej cesty uložte a odošlite zmeny. Pracovný postup sa znova spustí a overí ich.
Ak kontrolou prejdete, všetko je v poriadku.

### Kontrola prítomnosti identifikátorov sledovania v cestách

Tento pracovný postup overuje, či relatívne cesty obsahujú identifikátory sledovania, okrem odkazov do generovaného `translations/` adresára. Kontrola nefunkčných ciest aj naďalej overuje tieto ciele prekladov.
Tento repozitár je nasadený na stránkach GitHub Pages, preto musíme sledovať navigáciu medzi rôznymi súbormi a priečinkami.

Ak chcete overiť, či relatívne cesty obsahujú identifikátor sledovania, skontrolujte, či sa na ich konci nachádza `?wt.mc_id=` nasledujúci text.
Ak je tento text pripojený k vašim relatívnym cestám, kontrolou prejdete.

V opačnom prípade sa môže zobraziť nasledujúca chyba.

![Snímka obrazovky komentára kontroly GitHubu o chýbajúcich identifikátoroch sledovania v cestách](../../translated_images/sk/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Ak chcete tento problém vyriešiť, otvorte cestu k súboru, na ktorú upozornil pracovný postup, a pridajte identifikátor sledovania na koniec relatívnych ciest.

Po pridaní identifikátora sledovania uložte a odošlite zmeny. Pracovný postup sa znova spustí a overí ich.
Ak kontrolou prejdete, všetko je v poriadku.

### Kontrola prítomnosti identifikátorov sledovania v adresách URL

Tento pracovný postup overuje, či webové adresy URL obsahujú identifikátor sledovania.
Tento repozitár je dostupný všetkým, preto je potrebné sledovať prístupy, aby ste zistili, odkiaľ prichádza návštevnosť.

Ak chcete overiť, či adresy URL obsahujú identifikátor sledovania, skontrolujte, či sa na ich konci nachádza `?wt.mc_id=` nasledujúci text.
Ak je tento text pripojený k vašim adresám URL, kontrolou prejdete.

V opačnom prípade sa môže zobraziť nasledujúca chyba.

![Snímka obrazovky komentára kontroly GitHubu o chýbajúcich identifikátoroch sledovania v adresách URL](../../translated_images/sk/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Ak chcete tento problém vyriešiť, otvorte cestu k súboru, na ktorú upozornil pracovný postup, a pridajte identifikátor sledovania na koniec adries URL.

Po pridaní identifikátora sledovania uložte a odošlite zmeny. Pracovný postup sa znova spustí a overí ich.
Ak kontrolou prejdete, všetko je v poriadku.

### Kontrola, či adresy URL neobsahujú lokalitu

Tento pracovný postup overuje, či webové adresy URL neobsahujú lokalitu špecifickú pre danú krajinu.
Tento repozitár je dostupný ľuďom na celom svete, preto do adries URL nezahŕňajte lokalitu svojej krajiny.

Ak chcete overiť, či adresy URL neobsahujú lokalitu vašej krajiny, skontrolujte, či sa v nich nenachádza `/en-us/` ani `/en/` žiadna lokalita iného jazyka.
Ak sa vo vašich adresách URL nenachádza, kontrolou prejdete.

V opačnom prípade sa môže zobraziť nasledujúca chyba.

![Snímka obrazovky komentára kontroly GitHubu o lokalite krajiny](../../translated_images/sk/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Ak chcete tento problém vyriešiť, otvorte cestu k súboru, na ktorú upozornil pracovný postup, a z adries URL odstráňte lokalitu krajiny.

Po odstránení lokality krajiny uložte a odošlite zmeny. Pracovný postup sa znova spustí a overí ich.
Ak kontrolou prejdete, všetko je v poriadku.

Blahoželáme! Čo najskôr vám pošleme spätnú väzbu k vášmu príspevku.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->