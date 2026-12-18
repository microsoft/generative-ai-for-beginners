# Prispievanie

Tento projekt víta príspevky a návrhy. Na väčšinu príspevkov je potrebné
súhlasiť s licenčnou zmluvou pre prispievateľov (CLA) čím vyhlasujete, že máte právo
a skutočne nám udeľujete práva na použitie vášho príspevku. Podrobnosti nájdete na stránke
<https://cla.microsoft.com>.

> Dôležité: pri preklade textu v tomto repozitári nepoužívajte strojový preklad. Preklady budeme overovať prostredníctvom komunity, preto sa hláste iba na preklady do jazykov, ktoré dobre ovládate.

Po odoslaní žiadosti o začlenenie zmien bot CLA automaticky určí, či musíte
poskytnúť CLA, a náležite označí žiadosť o začlenenie zmien (napr. štítkom alebo komentárom). Stačí postupovať podľa
pokynov od bota. Tento krok stačí vykonať iba raz vo všetkých repozitároch, ktoré používajú našu CLA.

## Kódex správania

Tento projekt prijal [Kódex správania pre open source od spoločnosti Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Ďalšie informácie nájdete v [často kladených otázkach ku Kódexu správania](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) alebo sa obráťte na [opencode@microsoft.com](mailto:opencode@microsoft.com) v prípade ďalších otázok alebo pripomienok.

## Otázka alebo problém?

Neotvárajte problémy na GitHube so všeobecnými otázkami podpory, pretože zoznam na GitHube slúži na návrhy funkcií a hlásenia chýb. Takto môžeme jednoduchšie sledovať skutočné problémy alebo chyby v kóde a oddeliť všeobecnú diskusiu od samotného kódu.

## Preklepy, problémy, chyby a príspevky

Pri každom odosielaní zmien do repozitára Generative AI for Beginners sa riaďte týmito odporúčaniami.

* Pred vykonaním zmien vždy vytvorte fork repozitára vo svojom vlastnom účte
* Nespájajte viacero zmien do jednej žiadosti o začlenenie zmien. Napríklad opravu chyby a aktualizácie dokumentácie odošlite v samostatných žiadostiach o začlenenie zmien
* Ak sa v žiadosti o začlenenie zmien zobrazujú konflikty pri zlúčení, pred vykonaním zmien aktualizujte svoju lokálnu vetvu main tak, aby zodpovedala vetve main v hlavnom repozitári
* Ak odosielate preklad, vytvorte jednu žiadosť o začlenenie zmien pre všetky preložené súbory, pretože čiastočné preklady obsahu neprijímame
* Ak nahlasujete preklep alebo opravu dokumentácie, v prípade vhodnosti môžete zmeny spojiť do jednej žiadosti o začlenenie zmien

## Redakčný rozsah a produkty tretích strán

Tento učebný plán sa zameriava na technológie spoločnosti Microsoft a otvorené štandardy nezávislé od dodávateľov. Príspevky by mali mať jasný vzdelávací účel a ich hlavným zámerom nesmie byť predstavenie ani propagácia komerčného produktu tretej strany, hosťovanej služby, smerovača modelov, súpravy SDK, servera MCP ani inej ponuky konkrétneho dodávateľa.

Softvér s otvoreným zdrojovým kódom a závislosti tretích strán možno uvádzať, ak sú potrebné na vysvetlenie otvoreného štandardu alebo scenára interoperability, sú prezentované nestranne a nezameriavajú sa na produkt alebo hosťovaný koncový bod konkrétneho dodávateľa. Ak váš navrhovaný príspevok zahŕňa produkt alebo službu konkrétneho dodávateľa, pred odoslaním žiadosti o začlenenie zmien otvorte problém a získajte súhlas správcov repozitára.

Prispievatelia musia uviesť všetky relevantné pracovné, vlastnícke, sponzorské alebo iné väzby na produkt či službu spomenutú v ich príspevku. Neuvádzajte nepodložené tvrdenia o cenách, výkone, zabezpečení, ochrane súkromia ani porovnania. Spustiteľné príklady nesmú predvolene odosielať údaje študentov ani vykonávať verejné akcie prostredníctvom externej služby tretej strany.

## Všeobecné pokyny na písanie

- Zaistite, aby boli všetky adresy URL uzavreté v hranatých zátvorkách, za ktorými nasledujú okrúhle zátvorky, bez medzier okolo nich ani v nich `[]()`.
- Zaistite, aby každý relatívny odkaz (t. j. odkazy na iné súbory a priečinky v repozitári) začínal znakom `./` označujúcim súbor alebo priečinok v aktuálnom pracovnom priečinku alebo `../` označujúcim súbor alebo priečinok v nadradenom pracovnom priečinku.
- Zaistite, aby každý relatívny odkaz (t. j. odkazy na iné súbory a priečinky v repozitári) obsahoval identifikátor sledovania (t. j. `?` alebo `&` potom `wt.mc_id=` alebo `WT.mc_id=`) na konci. Odkazy do vygenerovaného `translations/` priečinka nemusia obsahovať identifikátory sledovania, musia však stále smerovať na existujúce súbory.
- Zaistite, aby každá adresa URL z nasledujúcich domén _github.com, microsoft.com, visualstudio.com, aka.ms a azure.com_ obsahovala identifikátor sledovania (t. j. `?` alebo `&` potom `wt.mc_id=` alebo `WT.mc_id=`) na konci.
- Zaistite, aby odkazy neobsahovali miestne nastavenie špecifické pre krajinu (t. j. `/en-us/` alebo `/en/`).
- Zaistite, aby boli všetky obrázky uložené v priečinku `./images` .
- Zaistite, aby mali obrázky výstižné názvy zložené z anglických znakov, číslic a pomlčiek.

## Pracovné postupy GitHubu

Informácie o nastavení exportu do PDF a údržbe závislostí TypeScriptu nájdete v časti
[Nástroje repozitára](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Po odoslaní žiadosti o začlenenie zmien sa na overenie predchádzajúcich pravidiel spustia štyri rôzne pracovné postupy.
Ak chcete prejsť kontrolami pracovných postupov, jednoducho postupujte podľa pokynov uvedených tu.

- [Kontrola nefunkčných relatívnych ciest](#check-broken-relative-paths)
- [Kontrola prítomnosti identifikátora sledovania v cestách](#check-paths-have-tracking)
- [Kontrola prítomnosti identifikátora sledovania v adresách URL](#check-urls-have-tracking)
- [Kontrola neprítomnosti miestneho nastavenia v adresách URL](#check-urls-dont-have-locale)

### Kontrola nefunkčných relatívnych ciest

Tento pracovný postup overuje, či každá relatívna cesta v súboroch funguje.
Tento repozitár je nasadený na stránkach GitHub Pages, preto pri zadávaní odkazov, ktoré všetko prepájajú, buďte veľmi opatrní, aby ste nikoho nenasmerovali na nesprávne miesto.

Ak sa chcete uistiť, že odkazy fungujú správne, jednoducho ich skontrolujte pomocou VS Code.

Keď napríklad podržíte kurzor nad ľubovoľným odkazom v súboroch, zobrazí sa výzva na jeho otvorenie stlačením klávesov **ctrl + kliknutie**

![Snímka obrazovky otvorenia odkazu vo VS Code](../../translated_images/sk/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Ak kliknete na odkaz a lokálne nefunguje, pracovný postup sa určite spustí a odkaz nebude fungovať ani na GitHube.

Ak chcete tento problém vyriešiť, skúste zadať odkaz pomocou VS Code.

Keď zadáte `./` alebo `../` VS Code vám ponúkne výber z dostupných možností podľa toho, čo ste zadali.

![Snímka obrazovky výberu relatívnej cesty vo VS Code](../../translated_images/sk/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Kliknutím na požadovaný súbor alebo priečinok pokračujte po ceste a uistite sa, že cesta nie je nefunkčná.

Po pridaní správnej relatívnej cesty uložte zmeny a odošlite ich. Pracovný postup sa znova spustí a overí vaše zmeny.
Ak kontrolou prejdete, všetko je v poriadku.

### Kontrola prítomnosti identifikátora sledovania v cestách

Tento pracovný postup overuje, či relatívne cesty obsahujú identifikátory sledovania, okrem odkazov do vygenerovaného `translations/` priečinka. Kontrola nefunkčných ciest napriek tomu overuje tieto ciele prekladov.
Tento repozitár je nasadený na stránkach GitHub Pages, preto musíme sledovať presuny medzi rôznymi súbormi a priečinkami.

Ak sa chcete uistiť, že relatívne cesty obsahujú identifikátor sledovania, skontrolujte, či sa na ich konci nachádza nasledujúci text `?wt.mc_id=` na konci cesty.
Ak je pripojený k vašim relatívnym cestám, touto kontrolou prejdete.

V opačnom prípade sa môže zobraziť nasledujúca chyba.

![Snímka obrazovky komentára GitHubu s upozornením na chýbajúci identifikátor sledovania v cestách](../../translated_images/sk/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Ak chcete tento problém vyriešiť, otvorte cestu k súboru, na ktorú upozornil pracovný postup, a na koniec relatívnych ciest pridajte identifikátor sledovania.

Po pridaní identifikátora sledovania uložte zmeny a odošlite ich. Pracovný postup sa znova spustí a overí vaše zmeny.
Ak kontrolou prejdete, všetko je v poriadku.

### Kontrola prítomnosti identifikátora sledovania v adresách URL

Tento pracovný postup overuje, či webové adresy URL obsahujú identifikátor sledovania.
Tento repozitár je dostupný všetkým, preto je potrebné sledovať prístupy a zistiť, odkiaľ prichádza návštevnosť.

Ak sa chcete uistiť, že adresy URL obsahujú identifikátor sledovania, skontrolujte, či sa v nich nachádza nasledujúci text `?wt.mc_id=` na konci adresy URL.
Ak je pripojený k vašim adresám URL, touto kontrolou prejdete.

V opačnom prípade sa môže zobraziť nasledujúca chyba.

![Snímka obrazovky komentára GitHubu s upozornením na chýbajúci identifikátor sledovania v adresách URL](../../translated_images/sk/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Ak chcete tento problém vyriešiť, otvorte cestu k súboru, na ktorú upozornil pracovný postup, a na koniec adries URL pridajte identifikátor sledovania.

Po pridaní identifikátora sledovania uložte zmeny a odošlite ich. Pracovný postup sa znova spustí a overí vaše zmeny.
Ak kontrolou prejdete, všetko je v poriadku.

### Kontrola neprítomnosti miestneho nastavenia v adresách URL

Tento pracovný postup overuje, či webové adresy URL neobsahujú miestne nastavenie špecifické pre krajinu.
Tento repozitár je dostupný ľuďom na celom svete, preto do adries URL nezahŕňajte miestne nastavenie svojej krajiny.

Ak sa chcete uistiť, že adresy URL neobsahujú miestne nastavenie krajiny, skontrolujte, či obsahujú nasledujúci text `/en-us/` alebo `/en/` alebo akékoľvek iné miestne nastavenie jazyka kdekoľvek v adrese URL.
Ak sa vo vašich adresách URL nenachádza, touto kontrolou prejdete.

V opačnom prípade sa môže zobraziť nasledujúca chyba.

![Snímka obrazovky komentára GitHubu s upozornením na miestne nastavenie krajiny](../../translated_images/sk/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Ak chcete tento problém vyriešiť, otvorte cestu k súboru, na ktorú upozornil pracovný postup, a z adries URL odstráňte miestne nastavenie krajiny.

Po odstránení miestneho nastavenia krajiny uložte zmeny a odošlite ich. Pracovný postup sa znova spustí a overí vaše zmeny.
Ak kontrolou prejdete, všetko je v poriadku.

Gratulujeme! Čo najskôr vám odpovieme so spätnou väzbou k vášmu príspevku.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->