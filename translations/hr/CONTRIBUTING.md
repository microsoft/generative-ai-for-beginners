# Doprinos

Ovaj projekt pozdravlja doprinose i prijedloge. Za većinu doprinosa potrebno je
prihvatiti Ugovor o licenci za doprinositelje (CLA) kojim izjavljujete da imate pravo
i da nam doista dodjeljujete prava na korištenje vašeg doprinosa. Pojedinosti potražite na
<https://cla.microsoft.com>.

> Važno: pri prevođenju teksta u ovom repozitoriju nemojte upotrebljavati strojno prevođenje. Prijevode ćemo provjeriti uz pomoć zajednice, stoga se prijavite za prevođenje samo na jezike kojima se dobro služite.

Kada pošaljete zahtjev za povlačenjem promjena, bot za CLA automatski će utvrditi trebate li
dostaviti CLA i na odgovarajući način označiti PR (npr. oznakom ili komentarom). Samo slijedite
upute koje je dao bot. To ćete trebati učiniti samo jednom za sve repozitorije koji upotrebljavaju naš CLA.

## Kodeks ponašanja

Ovaj je projekt usvojio [Microsoftov kodeks ponašanja za otvoreni kod](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Dodatne informacije potražite u [čestim pitanjima o Kodeksu ponašanja](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) ili se obratite na [opencode@microsoft.com](mailto:opencode@microsoft.com) ako imate dodatnih pitanja ili komentara.

## Pitanje ili problem?

Nemojte otvarati GitHub probleme za opća pitanja podrške jer se GitHub popis treba upotrebljavati za zahtjeve za značajkama i prijave pogrešaka. Tako možemo lakše pratiti stvarne probleme ili pogreške u kodu i odvojiti opću raspravu od rasprave o samom kodu.

## Pogreške pri tipkanju, problemi, bugovi i doprinosi

Kad god šaljete promjene u repozitorij Generative AI for Beginners, slijedite ove preporuke.

* Uvijek izradite račvanje repozitorija na svom računu prije izmjena
* Nemojte objedinjavati više promjena u jednom zahtjevu za povlačenjem promjena. Primjerice, ispravke bugova i ažuriranja dokumentacije pošaljite u zasebnim PR-ovima
* Ako vaš zahtjev za povlačenjem promjena prikazuje sukobe pri spajanju, ažurirajte lokalnu granu main tako da bude zrcalna kopija sadržaja grane main u glavnom repozitoriju prije nego što napravite izmjene
* Ako šaljete prijevod, izradite jedan PR za sve prevedene datoteke jer ne prihvaćamo djelomične prijevode sadržaja
* Ako prijavljujete pogrešku pri tipkanju ili ispravak dokumentacije, po potrebi možete objediniti izmjene u jednom PR-u

## Urednički opseg i proizvodi trećih strana

Ovaj se nastavni plan i program usredotočuje na Microsoftove tehnologije i otvorene standarde neovisne o dobavljačima. Doprinosi trebaju imati jasnu obrazovnu svrhu i ne smiju prvenstveno biti namijenjeni predstavljanju ili promicanju komercijalnog proizvoda treće strane, hostane usluge, usmjerivača modela, SDK-a, MCP poslužitelja ili druge ponude specifične za dobavljača.

Softver otvorenog koda i ovisnosti trećih strana mogu se spominjati kada su nužni za objašnjenje otvorenog standarda ili scenarija interoperabilnosti, kada su predstavljeni neutralno i nisu usredotočeni na proizvod ili hostanu krajnju točku nekog dobavljača. Ako vaš predloženi doprinos uključuje proizvod ili uslugu specifičnu za dobavljača, otvorite problem i zatražite odobrenje održavatelja prije slanja zahtjeva za povlačenjem promjena.

Doprinositelji moraju otkriti sve relevantne radne odnose, vlasništvo, sponzorstva ili druge povezanosti s proizvodom ili uslugom spomenutima u njihovu doprinosu. Nemojte uključivati nepotkrijepljene tvrdnje o cijenama, performansama, sigurnosti, privatnosti ili usporedbama. Primjeri koji se mogu pokrenuti prema zadanim postavkama ne smiju slati podatke polaznika niti izvršavati javne radnje putem vanjske usluge treće strane.

## Opće smjernice za pisanje

- Provjerite jesu li sve vaše URL adrese omeđene uglatim zagradama iza kojih slijede zagrade, bez dodatnih razmaka oko njih ili unutar njih `[]()`.
- Provjerite počinje li svaka relativna poveznica (odnosno poveznica na druge datoteke i mape u repozitoriju) s `./` koji upućuje na datoteku ili mapu u trenutačnom radnom direktoriju ili s `../` koji upućuje na datoteku ili mapu u nadređenom radnom direktoriju.
- Provjerite ima li svaka relativna poveznica (odnosno poveznica na druge datoteke i mape u repozitoriju) ID za praćenje (odnosno `?` ili `&` zatim `wt.mc_id=` ili `WT.mc_id=`) na kraju. Poveznice unutar generiranog `translations/` direktorija izuzete su od obveze dodavanja ID-jeva za praćenje, ali svejedno moraju upućivati na postojeće datoteke.
- Provjerite ima li svaki URL sa sljedećih domena _github.com, microsoft.com, visualstudio.com, aka.ms i azure.com_ ID za praćenje (odnosno `?` ili `&` zatim `wt.mc_id=` ili `WT.mc_id=`) na kraju.
- Provjerite da vaše poveznice ne sadrže lokalizaciju specifičnu za određenu državu (odnosno `/en-us/` ili `/en/`).
- Provjerite jesu li sve slike pohranjene u mapi `./images` .
- Provjerite imaju li slike opisne nazive sastavljene od engleskih slova, brojki i crtica.

## GitHubovi tijekovi rada

Upute za postavljanje izvoza u PDF i održavanje ovisnosti za TypeScript potražite u odjeljku
[Alati repozitorija](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Kada pošaljete zahtjev za povlačenjem promjena, pokrenut će se četiri različita tijeka rada radi provjere prethodno navedenih pravila.
Samo slijedite ovdje navedene upute da biste prošli provjere tijekova rada.

- [Provjera neispravnih relativnih putanja](#check-broken-relative-paths)
- [Provjera imaju li putanje ID-jeve za praćenje](#check-paths-have-tracking)
- [Provjera imaju li URL-ovi ID-jeve za praćenje](#check-urls-have-tracking)
- [Provjera da URL-ovi ne sadrže lokalizaciju](#check-urls-dont-have-locale)

### Provjera neispravnih relativnih putanja

Ovaj tijek rada provjerava funkcionira li svaka relativna putanja u vašim datotekama.
Ovaj se repozitorij objavljuje na GitHub Pagesu, stoga pri upisivanju poveznica koje povezuju sve dijelove morate biti vrlo pažljivi kako nikoga ne biste usmjerili na pogrešno mjesto.

Da biste provjerili funkcioniraju li vaše poveznice ispravno, jednostavno ih provjerite u VS Codeu.

Primjerice, kada zadržite pokazivač iznad bilo koje poveznice u datotekama, prikazat će vam se upit da je otvorite pritiskom na **Ctrl + klik**

![Snimka zaslona poveznica u VS Codeu](../../translated_images/hr/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Ako kliknete poveznicu i ona ne funkcionira lokalno, sigurno će se pokrenuti tijek rada i poveznica neće funkcionirati ni na GitHubu.

Da biste riješili taj problem, pokušajte upisati poveznicu uz pomoć VS Codea.

Kada upišete `./` ili `../` VS Code ponudit će vam dostupne mogućnosti u skladu s onime što ste upisali.

![Snimka zaslona odabira relativne putanje u VS Codeu](../../translated_images/hr/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Slijedite putanju klikom na željenu datoteku ili mapu i tako ćete biti sigurni da putanja nije neispravna.

Nakon što dodate ispravnu relativnu putanju, spremite i pošaljite svoje promjene; tijek rada ponovno će se pokrenuti i provjeriti ih.
Ako prođete provjeru, sve je spremno.

### Provjera imaju li putanje ID-jeve za praćenje

Ovaj tijek rada provjerava sadrže li relativne putanje ID-jeve za praćenje, osim poveznica unutar generiranog `translations/` direktorija. Provjera neispravnih putanja i dalje provjerava te ciljeve prijevoda.
Ovaj se repozitorij objavljuje na GitHub Pagesu, stoga moramo pratiti premještanje između različitih datoteka i mapa.

Da biste provjerili sadrže li vaše relativne putanje podatke za praćenje, potražite sljedeći tekst `?wt.mc_id=` na kraju putanje.
Ako je dodan na kraj relativnih putanja, proći ćete ovu provjeru.

U suprotnom se može prikazati sljedeća pogreška.

![Snimka zaslona komentara GitHuba o nedostajućem praćenju u putanjama](../../translated_images/hr/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Da biste riješili taj problem, otvorite putanju datoteke koju je istaknuo tijek rada i dodajte ID za praćenje na kraj relativnih putanja.

Nakon što dodate ID za praćenje, spremite i pošaljite svoje promjene; tijek rada ponovno će se pokrenuti i provjeriti ih.
Ako prođete provjeru, sve je spremno.

### Provjera imaju li URL-ovi ID-jeve za praćenje

Ovaj tijek rada provjerava sadrži li svaki web-URL podatke za praćenje.
Ovaj je repozitorij dostupan svima, stoga morate pratiti pristupe kako biste znali odakle dolazi promet.

Da biste provjerili sadrže li vaši URL-ovi podatke za praćenje, potražite sljedeći tekst `?wt.mc_id=` na kraju URL-a.
Ako je dodan na kraj vaših URL-ova, proći ćete ovu provjeru.

U suprotnom se može prikazati sljedeća pogreška.

![Snimka zaslona komentara GitHuba o nedostajućem praćenju u URL-ovima](../../translated_images/hr/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Da biste riješili taj problem, otvorite putanju datoteke koju je istaknuo tijek rada i dodajte ID za praćenje na kraj URL-ova.

Nakon što dodate ID za praćenje, spremite i pošaljite svoje promjene; tijek rada ponovno će se pokrenuti i provjeriti ih.
Ako prođete provjeru, sve je spremno.

### Provjera da URL-ovi ne sadrže lokalizaciju

Ovaj tijek rada provjerava sadrži li neki web-URL lokalizaciju specifičnu za određenu državu.
Ovaj je repozitorij dostupan svima diljem svijeta, stoga pazite da u URL-ove ne uključujete lokalizaciju svoje države.

Da biste provjerili sadrže li vaši URL-ovi lokalizaciju države, potražite sljedeći tekst `/en-us/` ili `/en/` ili bilo koju drugu jezičnu lokalizaciju u URL-u.
Ako je nema u vašim URL-ovima, proći ćete ovu provjeru.

U suprotnom se može prikazati sljedeća pogreška.

![Snimka zaslona komentara GitHuba o lokalizaciji države](../../translated_images/hr/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Da biste riješili taj problem, otvorite putanju datoteke koju je istaknuo tijek rada i uklonite lokalizaciju države iz URL-ova.

Nakon što uklonite lokalizaciju države, spremite i pošaljite svoje promjene; tijek rada ponovno će se pokrenuti i provjeriti ih.
Ako prođete provjeru, sve je spremno.

Čestitamo! Javit ćemo vam se što je prije moguće s povratnim informacijama o vašem doprinosu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->