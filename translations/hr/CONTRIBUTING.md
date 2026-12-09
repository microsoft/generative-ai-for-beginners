# Doprinos

Ovaj projekt pozdravlja doprinose i prijedloge. Za većinu doprinosa potrebno je
pristati na Ugovor o licenci za doprinositelje (CLA) kojim izjavljujete da imate pravo
dati nam prava za korištenje vašeg doprinosa te da nam ih doista dajete. Pojedinosti potražite na
<https://cla.microsoft.com>.

> Važno: prilikom prevođenja teksta u ovom repozitoriju nemojte koristiti strojno prevođenje. Prijevode ćemo provjeriti putem zajednice, stoga se prijavite za prevođenje samo na jezike koje dobro poznajete.

Kada pošaljete zahtjev za povlačenje, CLA-bot automatski će utvrditi trebate li
dostaviti CLA te će na odgovarajući način označiti PR (npr. oznakom ili komentarom). Jednostavno slijedite
upute koje je dostavio bot. To ćete trebati učiniti samo jednom za sve repozitorije koji koriste naš CLA.

## Kodeks ponašanja

Ovaj je projekt usvojio [Microsoftov kodeks ponašanja za otvoreni kod](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Za više informacija pročitajte [Česta pitanja o Kodeksu ponašanja](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) ili se obratite na [opencode@microsoft.com](mailto:opencode@microsoft.com) ako imate dodatnih pitanja ili komentara.

## Pitanje ili problem?

Nemojte otvarati GitHub probleme za općenita pitanja o podršci jer bi se popis GitHub problema trebao koristiti za zahtjeve za značajke i prijave pogrešaka. Tako ćemo lakše pratiti stvarne probleme ili pogreške u kodu i odvojiti opću raspravu od rasprave o samom kodu.

## Pogreške u pisanju, problemi, bugovi i doprinosi

Kad god šaljete bilo kakve izmjene u repozitorij Generative AI for Beginners, slijedite ove preporuke.

* Prije unošenja izmjena uvijek izradite fork repozitorija na vlastitom računu
* Nemojte objedinjavati više izmjena u jednom zahtjevu za povlačenje. Primjerice, ispravke bugova i ažuriranja dokumentacije pošaljite u zasebnim PR-ovima
* Ako vaš zahtjev za povlačenje prikazuje sukobe pri spajanju, prije unošenja izmjena ažurirajte lokalnu granu main tako da odgovara sadržaju grane main u glavnom repozitoriju
* Ako šaljete prijevod, izradite jedan PR za sve prevedene datoteke jer ne prihvaćamo djelomične prijevode sadržaja
* Ako šaljete ispravak pogreške u pisanju ili dokumentaciji, možete objediniti izmjene u jednom PR-u kada je to prikladno

## Urednički opseg i proizvodi trećih strana

Ovaj je kurikulum usmjeren na Microsoftove tehnologije i otvorene standarde neovisne o dobavljaču. Doprinosi trebaju imati jasnu obrazovnu svrhu i ne smiju prvenstveno biti namijenjeni predstavljanju ili promicanju komercijalnog proizvoda treće strane, usluge ugošćene na poslužitelju, usmjerivača modela, SDK-a, MCP poslužitelja ili druge ponude specifične za dobavljača.

Na softver otvorenog koda i ovisnosti trećih strana može se upućivati kada su potrebni za objašnjenje otvorenog standarda ili scenarija interoperabilnosti, kada su predstavljeni neutralno i kada nisu usredotočeni na proizvod dobavljača ili krajnju točku koju on ugošćuje. Ako vaš predloženi doprinos uključuje proizvod ili uslugu specifičnu za dobavljača, otvorite problem i zatražite odobrenje održavatelja prije slanja zahtjeva za povlačenje.

Doprinositelji moraju objaviti svaki relevantan radni odnos, vlasništvo, sponzorstvo ili drugu povezanost s proizvodom ili uslugom spomenutom u njihovu doprinosu. Nemojte iznositi nepotkrijepljene tvrdnje o cijenama, performansama, sigurnosti, privatnosti ili usporedbama. Izvršivi primjeri prema zadanim postavkama ne smiju slati podatke polaznika niti izvršavati javne radnje putem vanjske usluge treće strane.

## Opće smjernice za pisanje

- Provjerite jesu li svi URL-ovi omeđeni uglatim zagradama, nakon kojih slijede zagrade, bez dodatnih razmaka oko njih ili unutar njih `[]()`.
- Provjerite počinje li svaka relativna poveznica (tj. poveznica na druge datoteke i mape u repozitoriju) s `./` koji upućuje na datoteku ili mapu u trenutačnom radnom direktoriju ili s `../` koji upućuje na datoteku ili mapu u nadređenom radnom direktoriju.
- Provjerite ima li svaka relativna poveznica (tj. poveznica na druge datoteke i mape u repozitoriju) ID za praćenje (tj. `?` ili `&`, a zatim `wt.mc_id=` ili `WT.mc_id=`) na kraju.
- Provjerite ima li svaki URL iz sljedećih domena _github.com, microsoft.com, visualstudio.com, aka.ms i azure.com_ ID za praćenje (tj. `?` ili `&`, a zatim `wt.mc_id=` ili `WT.mc_id=`) na kraju.
- Provjerite da vaše poveznice ne sadrže lokalizaciju specifičnu za pojedinu državu (tj. `/en-us/` ili `/en/`).
- Provjerite jesu li sve slike pohranjene u mapi `./images`.
- Provjerite imaju li slike opisne nazive koji se sastoje od engleskih znakova, brojeva i crtica.

## Tijekovi rada GitHuba

Informacije o postavljanju izvoza u PDF i održavanju ovisnosti TypeScripta potražite u odjeljku
[Alati repozitorija](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Kada pošaljete zahtjev za povlačenje, pokrenut će se četiri različita tijeka rada radi provjere prethodno navedenih pravila.
Jednostavno slijedite ovdje navedene upute da biste prošli provjere tijekova rada.

- [Provjera neispravnih relativnih putanja](#check-broken-relative-paths)
- [Provjera imaju li putanje podatke za praćenje](#check-paths-have-tracking)
- [Provjera imaju li URL-ovi podatke za praćenje](#check-urls-have-tracking)
- [Provjera ne sadrže li URL-ovi lokalizaciju](#check-urls-dont-have-locale)

### Provjera neispravnih relativnih putanja

Ovaj tijek rada provjerava funkcionira li svaka relativna putanja u vašim datotekama.
Ovaj je repozitorij objavljen na GitHub Pagesu, stoga morate biti vrlo oprezni prilikom upisivanja poveznica koje sve povezuju kako nikoga ne biste usmjerili na pogrešno mjesto.

Da biste provjerili funkcioniraju li vaše poveznice ispravno, upotrijebite VS Code.

Primjerice, kada zadržite pokazivač iznad bilo koje poveznice u datotekama, prikazat će vam se uputa da otvorite poveznicu pritiskom na **ctrl + klik**

![snimka zaslona otvaranja poveznica u VS Codeu](../../translated_images/hr/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Snimka zaslona upute u VS Codeu za otvaranje poveznice koja se prikazuje kada zadržite pokazivač iznad poveznice.")

Ako kliknete poveznicu i ona ne funkcionira lokalno, sigurno će pokrenuti tijek rada i neće funkcionirati na GitHubu.

Da biste riješili taj problem, pokušajte upisati poveznicu pomoću VS Codea.

Kada upišete `./` ili `../`, VS Code prikazat će vam dostupne mogućnosti na temelju onoga što ste upisali.

![snimka zaslona odabira relativne putanje u VS Codeu](../../translated_images/hr/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Snimka zaslona skočnog popisa u VS Codeu za odabir relativne putanje.")

Slijedite putanju tako da kliknete željenu datoteku ili mapu i tako ćete biti sigurni da vaša putanja nije neispravna.

Kada dodate ispravnu relativnu putanju, spremite i pošaljite izmjene, a tijek rada ponovno će se pokrenuti da bi ih provjerio.
Ako prođete provjeru, sve je spremno.

### Provjera imaju li putanje podatke za praćenje

Ovaj tijek rada provjerava sadrži li svaka relativna putanja podatke za praćenje.
Ovaj je repozitorij objavljen na GitHub Pagesu, stoga moramo pratiti kretanje između različitih datoteka i mapa.

Da biste provjerili sadrže li vaše relativne putanje podatke za praćenje, provjerite nalazi li se sljedeći tekst `?wt.mc_id=` na kraju putanje.
Ako je dodan vašim relativnim putanjama, proći ćete ovu provjeru.

U suprotnom biste mogli dobiti sljedeću pogrešku.

![snimka zaslona komentara GitHubove provjere putanja bez podataka za praćenje](../../translated_images/hr/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Snimka zaslona GitHubova komentara koji prikazuje nedostatak podataka za praćenje u relativnim putanjama")

Da biste riješili taj problem, pokušajte otvoriti putanju datoteke koju je istaknuo tijek rada i dodati ID za praćenje na kraj relativnih putanja.

Kada dodate ID za praćenje, spremite i pošaljite izmjene, a tijek rada ponovno će se pokrenuti da bi ih provjerio.
Ako prođete provjeru, sve je spremno.

### Provjera imaju li URL-ovi podatke za praćenje

Ovaj tijek rada provjerava sadrži li svaki web-URL podatke za praćenje.
Ovaj je repozitorij dostupan svima, stoga morate osigurati praćenje pristupa kako biste znali odakle dolazi promet.

Da biste provjerili sadrže li vaši URL-ovi podatke za praćenje, provjerite nalazi li se sljedeći tekst `?wt.mc_id=` na kraju URL-a.
Ako je dodan vašim URL-ovima, proći ćete ovu provjeru.

U suprotnom biste mogli dobiti sljedeću pogrešku.

![snimka zaslona komentara GitHubove provjere URL-ova bez podataka za praćenje](../../translated_images/hr/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Snimka zaslona GitHubova komentara koji prikazuje nedostatak podataka za praćenje u URL-ovima")

Da biste riješili taj problem, pokušajte otvoriti putanju datoteke koju je istaknuo tijek rada i dodati ID za praćenje na kraj URL-ova.

Kada dodate ID za praćenje, spremite i pošaljite izmjene, a tijek rada ponovno će se pokrenuti da bi ih provjerio.
Ako prođete provjeru, sve je spremno.

### Provjera ne sadrže li URL-ovi lokalizaciju

Ovaj tijek rada provjerava sadrži li neki web-URL lokalizaciju specifičnu za pojedinu državu.
Ovaj je repozitorij dostupan svima diljem svijeta, stoga pazite da u URL-ove ne uključujete lokalizaciju svoje države.

Da biste provjerili ne sadrže li vaši URL-ovi lokalizaciju države, provjerite pojavljuje li se sljedeći tekst `/en-us/` ili `/en/` ili bilo koja druga jezična lokalizacija bilo gdje u URL-u.
Ako se ne pojavljuje u vašim URL-ovima, proći ćete ovu provjeru.

U suprotnom biste mogli dobiti sljedeću pogrešku.

![snimka zaslona komentara GitHubove provjere lokalizacije države](../../translated_images/hr/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Snimka zaslona GitHubova komentara koji prikazuje dodanu lokalizaciju države u URL-ove")

Da biste riješili taj problem, pokušajte otvoriti putanju datoteke koju je istaknuo tijek rada i ukloniti lokalizaciju države iz URL-ova.

Kada uklonite lokalizaciju države, spremite i pošaljite izmjene, a tijek rada ponovno će se pokrenuti da bi ih provjerio.
Ako prođete provjeru, sve je spremno.

Čestitamo! Javit ćemo vam se s povratnim informacijama o vašem doprinosu čim budemo mogli.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->