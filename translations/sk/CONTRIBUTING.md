# Príspevky

Tento projekt vítá príspevky a návrhy. Väčšina príspevkov vyžaduje, aby ste
súhlasili s Dohodou o licencii prispievateľa (CLA), v ktorej deklarujete, že máte právo,
a skutočne udeľujete nám práva používať váš príspevok. Pre viac detailov navštívte
<https://cla.microsoft.com>.

> Dôležité: pri preklade textov v tomto repozitári sa prosím uistite, že nepoužívate strojový preklad. Preklady budú overované komunitou, preto prosím prekladajte len do jazykov, v ktorých ste zdatní.

Keď odošlete pull request, CLA-bot automaticky určí, či je potrebné poskytnúť CLA a vhodne označí PR (napr. štítkom, komentárom). Stačí, ak dodržíte
pokyny od bota. Budete to musieť urobiť iba raz pre všetky repozitáre používajúce našu CLA.


## Kódex správania

Tento projekt prijal [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Pre viac informácií si prečítajte [Code of Conduct FAQ](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) alebo kontaktujte [opencode@microsoft.com](mailto:opencode@microsoft.com) s ďalšími otázkami či pripomienkami.

## Otázka alebo problém?

Prosím, neotvárajte GitHub issues pre všeobecné podporovacie otázky, nakoľko zoznam na GitHub je určený pre požiadavky na funkcie a hlásenia chýb. Takto môžeme jednoduchšie sledovať skutočné problémy alebo chyby v kóde a oddeliť všeobecnú diskusiu od samotného kódu.

## Preklepy, problémy, chyby a príspevky

Keď odosielate akékoľvek zmeny do repozitára Generative AI for Beginners, riaďte sa týmito odporúčaniami.

* Vždy forkujte repozitár do svojho účtu pred tým, než vykonáte úpravy
* Nekombinujte viaceré zmeny do jedného pull requestu. Napríklad, každú opravu chyby a aktualizácie dokumentácie odosielajte cez samostatné PR
* Ak váš pull request ukazuje konflikty pri mergovaní, uistite sa, že máte aktualizovaný lokálny branch main, ktorý je zrkadlom hlavného repozitára pred úpravami
* Ak odosielate preklad, vytvorte jednu PR pre všetky preložené súbory, pretože neakceptujeme čiastočné preklady obsahu
* Ak pridávate opravu preklepov alebo dokumentácie, môžete vhodne spojiť zmeny do jednej PR

## Redakčný zámer a produkty tretích strán

Tento vzdelávací materiál sa zameriava na technológie Microsoft a nezávislé otvorené štandardy. Príspevky by mali mať jasný vzdelávací účel a nesmú primárne slúžiť na zavádzanie alebo propagovanie komerčných produktov tretích strán, hostených služieb, modelových smerovačov, SDK, MCP serverov alebo iných ponúk viazaných na konkrétneho dodávateľa.

Open-source softvér a závislosti tretích strán môžu byť uvedené, ak sú potrebné na vysvetlenie otvoreného štandardu alebo scénara interoperabilty, sú prezentované neutrálne a nie sú zamerané na produkt alebo hostený endpoint dodávateľa. Ak váš navrhovaný príspevok obsahuje produkt alebo službu viazanú na dodávateľa, otvorte issue a získajte schválenie udržiavateľa pred odoslaním pull requestu.

Prispievatelia musia zverejniť akékoľvek relevantné zamestnanie, vlastníctvo, sponzorstvo alebo iné väzby na produkt alebo službu uvedenú vo svojom príspevku. Neuvádzajte nepodložené tvrdenia o cenách, výkonnosti, bezpečnosti, ochrane súkromia alebo porovnaniach. Spustiteľné príklady nesmú predvolene prenášať údaje používateľov ani vykonávať verejné akcie cez externú službu tretích strán.

## Všeobecné odporúčania pre písanie

- Uistite sa, že všetky vaše URL sú vložené do hranatých zátvoriek, nasledovaných zátvorkou, bez medzier okolo alebo vo vnútri `[]()`.
- Uistite sa, že akýkoľvek relatívny odkaz (t.j. odkazy na iné súbory a priečinky v repozitári) začína `./` odkazujúcim na súbor alebo priečinok v aktuálnom pracovnom adresári alebo `../` odkazujúcim na súbor alebo priečinok v nadradenom pracovnom adresári.
- Uistite sa, že akýkoľvek relatívny odkaz (t.j. odkazy na iné súbory a priečinky v repozitári) má sledovací identifikátor (t.j. `?` alebo `&` a potom `wt.mc_id=` alebo `WT.mc_id=`) na jeho konci.
- Uistite sa, že akýkoľvek URL z nasledujúcich domén _github.com, microsoft.com, visualstudio.com, aka.ms a azure.com_ má sledovací identifikátor (t.j. `?` alebo `&` a potom `wt.mc_id=` alebo `WT.mc_id=`) na konci.
- Uistite sa, že vaše odkazy neobsahujú lokálnu špecifickú krajinu (t.j. `/en-us/` alebo `/en/`).
- Uistite sa, že všetky obrázky sú uložené v priečinku `./images`.
- Uistite sa, že obrázky majú popisné názvy s použitím anglických znakov, čísiel a pomlčiek v názve obrázka.

## GitHub pracovné toky

Pre nastavenie exportu do PDF a údržbu závislostí TypeScriptu si pozrite
[Repository tooling](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Keď odošlete pull request, spustia sa štyri rôzne pracovné toky na overenie vyššie uvedených pravidiel.
Stačí dodržiavať pokyny uvedené tu, aby ste prešli kontrolou workflow.

- [Check Broken Relative Paths](#check-broken-relative-paths)
- [Check Paths Have Tracking](#check-paths-have-tracking)
- [Check URLs Have Tracking](#check-urls-have-tracking)
- [Check URLs Don't Have Locale](#check-urls-dont-have-locale)

### Kontrola nefunkčných relatívnych ciest

Tento pracovný tok zabezpečuje, že akákoľvek relatívna cesta vo vašich súboroch funguje.
Tento repozitár je nasadený na GitHub pages, takže musíte byť veľmi opatrní pri zadávaní odkazov, ktoré všetko spájajú, aby nikto nebol nasmerovaný na zlé miesto.

Pre istotu, že vaše odkazy fungujú správne, jednoducho použite VS kód na kontrolu.

Napríklad, keď nad akýkoľvek odkaz vo vašich súboroch prejdete myšou, budete vyzvaní stlačiť **ctrl + klik** pre nasledovanie odkazu

![VS code follow links screenshot](../../translated_images/sk/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Ak kliknete na odkaz a lokálne nefunguje, určite to spustí workflow a nebude fungovať ani na GitHub.

Na opravu tohto problému sa skúste spoľahnúť na zadanie odkazu pomocou VS kódu.

Keď zadáte `./` alebo `../`, VS kód vás vyzve na výber z dostupných možností podľa toho, čo ste napísali.

![VS code select relative path screenshot](../../translated_images/sk/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Sledujte cestu kliknutím na požadovaný súbor alebo priečinok a budete mať istotu, že cesta nie je prerušená.

Keď pridáte správnu relatívnu cestu, uložte a pošlite zmeny, workflow sa spustí znovu, aby overil vaše zmeny.
Ak kontrolou prejdete, môžete pokračovať ďalej.

### Kontrola či majú cesty sledovanie

Tento pracovný tok zabezpečuje, že každá relatívna cesta obsahuje sledovanie.
Tento repozitár je nasadený na GitHub pages, takže musíme sledovať pohyb medzi rôznymi súbormi a priečinkami.

Pre istotu, že vaše relatívne cesty majú sledovanie, jednoducho skontrolujte, či na konci cesty je text `?wt.mc_id=`.
Ak je to pripojené k vašim relatívnym cestám, kontrolu prejdete.

Ak nie, môžete dostať nasledujúcu chybu.

![GitHub check paths missing tracking comment screenshot](../../translated_images/sk/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Na opravu problému otvorte cestu k súboru, ktorú workflow označil a pridajte sledovací identifikátor na koniec relatívnych ciest.

Keď pridáte sledovací identifikátor, uložte a pošlite zmeny, workflow sa spustí znovu na overenie zmien.
Ak kontrolou prejdete, môžete pokračovať ďalej.

### Kontrola či URL majú sledovanie

Tento pracovný tok zabezpečuje, že každá webová URL obsahuje sledovanie.
Tento repozitár je dostupný pre všetkých, takže musíte zabezpečiť sledovanie prístupov, aby bolo jasné, odkiaľ prichádza návštevnosť.

Pre istotu, že vaše URL majú sledovanie, jednoducho skontrolujte, či na konci URL je text `?wt.mc_id=`.
Ak je to pripojené k vašim URL, kontrolu prejdete.

Ak nie, môžete dostať nasledujúcu chybu.

![GitHub check urls missing tracking comment screenshot](../../translated_images/sk/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Na opravu problému otvorte cestu k súboru, ktorú workflow označil, a pridajte sledovací identifikátor na koniec URL.

Keď pridáte sledovací identifikátor, uložte a pošlite zmeny, workflow sa spustí znovu, aby overil zmeny.
Ak kontrolou prejdete, môžete pokračovať ďalej.

### Kontrola či URL neobsahujú lokalizáciu

Tento pracovný tok zabezpečuje, že žiadna URL neobsahuje lokalizáciu konkrétnej krajiny.
Tento repozitár je dostupný pre všetkých po celom svete, preto musíte zabezpečiť, že v URL nebude lokalizácia vašej krajiny.

Pre istotu, že vaše URL neobsahujú lokalizáciu krajiny, skontrolujte, či URL nikde neobsahuje text `/en-us/` alebo `/en/` alebo akúkoľvek inú jazykovú lokalizáciu.
Ak v URL nie je táto lokalizácia, kontrolu prejdete.

Ak nie, môžete dostať nasledujúcu chybu.

![GitHub check country locale comment screenshot](../../translated_images/sk/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Na opravu problému otvorte cestu k súboru, ktorú workflow označil, a odstráňte lokalizáciu krajiny z URL.

Keď lokalizáciu krajiny odstránite, uložte a pošlite zmeny, workflow sa spustí znovu na overenie zmien.
Ak kontrolou prejdete, môžete pokračovať ďalej.

Gratulujeme! Čoskoro sa vám ozveme s spätnou väzbou k vášmu príspevku.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->