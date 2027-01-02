# Doprinos

Ovaj projekt pozdravlja doprinose i prijedloge. Za većinu doprinosa potrebno je
pristati na Ugovor o licenci za doprinositelje (CLA) kojim izjavljujete da imate pravo,
i doista nam dodjeljujete prava na upotrebu svojeg doprinosa. Pojedinosti potražite na
<https://cla.microsoft.com>.

> Važno: pri prevođenju teksta u ovom repozitoriju nemojte upotrebljavati strojno prevođenje. Prijevode ćemo provjeravati u zajednici, stoga se prijavite samo za prevođenje na jezike koje dobro poznajete.

Kada pošaljete zahtjev za povlačenje, CLA-bot automatski će utvrditi trebate li
dostaviti CLA i primjereno označiti PR (npr. oznaka, komentar). Jednostavno slijedite
upute koje je dao bot. To ćete trebati učiniti samo jednom za sve repozitorije koji upotrebljavaju naš CLA.

## Kodeks ponašanja

Ovaj je projekt prihvatio [Microsoftov kodeks ponašanja za otvoreni kod](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Za više informacija pročitajte [Česta pitanja o Kodeksu ponašanja](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) ili se obratite na [opencode@microsoft.com](mailto:opencode@microsoft.com) ako imate dodatnih pitanja ili komentara.

## Pitanje ili problem?

Nemojte otvarati GitHub probleme za opća pitanja o podršci jer se GitHub popis treba upotrebljavati za zahtjeve za značajke i prijave programskih pogrešaka. Tako ćemo lakše pratiti stvarne probleme ili pogreške u kodu i odvojiti opću raspravu od rasprave o samom kodu.

## Tipfeleri, problemi, pogreške i doprinosi

Kad god šaljete promjene u repozitorij Generative AI for Beginners, slijedite ove preporuke.

* Prije izmjena uvijek račvajte repozitorij na vlastiti račun
* Nemojte objedinjavati više promjena u jedan zahtjev za povlačenje. Primjerice, ispravke programskih pogrešaka i ažuriranja dokumentacije pošaljite u zasebnim PR-ovima
* Ako se u vašem zahtjevu za povlačenje prikazuju sukobi pri spajanju, prije izmjena ažurirajte svoju lokalnu granu main tako da bude zrcalna kopija grane main u glavnom repozitoriju
* Ako šaljete prijevod, izradite jedan PR za sve prevedene datoteke jer ne prihvaćamo djelomične prijevode sadržaja
* Ako šaljete ispravak tipfelera ili dokumentacije, možete objediniti izmjene u jedan PR ako je to primjereno

## Urednički opseg i proizvodi trećih strana

Ovaj se kurikulum usredotočuje na Microsoftove tehnologije i otvorene standarde neovisne o dobavljačima. Doprinosi trebaju imati jasnu obrazovnu svrhu i ne smiju prvenstveno biti namijenjeni uvođenju ili promicanju komercijalnog proizvoda treće strane, hostane usluge, usmjerivača modela, SDK-a, MCP poslužitelja ili druge ponude specifične za dobavljača.

Softver otvorenog koda i ovisnosti trećih strana mogu se spominjati kada su potrebni za objašnjenje otvorenog standarda ili scenarija interoperabilnosti, kada su predstavljeni na neutralan način i kada nije naglasak na proizvodu ili hostanoj krajnjoj točki nekog dobavljača. Ako vaš predloženi doprinos uključuje proizvod ili uslugu specifičnu za dobavljača, otvorite problem i zatražite odobrenje održavatelja prije slanja zahtjeva za povlačenje.

Doprinositelji moraju otkriti sve relevantne radne odnose, vlasništvo, sponzorstva ili druge veze s proizvodom ili uslugom spomenutima u njihovu doprinosu. Nemojte iznositi nepotkrijepljene tvrdnje o cijeni, performansama, sigurnosti, privatnosti ili usporedbama. Primjeri koji se mogu pokrenuti ne smiju prema zadanim postavkama slati podatke polaznika ni izvršavati javne radnje putem vanjske usluge treće strane.

## Opće smjernice za pisanje

- Provjerite jesu li sve vaše URL adrese obuhvaćene uglatim zagradama iza kojih slijede zagrade, bez dodatnih razmaka oko njih ili unutar njih `[]()`.
- Provjerite je li svaka relativna poveznica (tj. poveznica na druge datoteke i mape u repozitoriju) započinje s `./` koja upućuje na datoteku ili mapu u trenutačnom radnom direktoriju ili `../` koja upućuje na datoteku ili mapu u nadređenom radnom direktoriju.
- Provjerite ima li svaka relativna poveznica (tj. poveznica na druge datoteke i mape u repozitoriju) ID za praćenje (tj. `?` ili `&` zatim `wt.mc_id=` ili `WT.mc_id=`) na kraju. Poveznice u generirani `translations/` direktorij izuzete su od zahtjeva za ID-om za praćenje, ali i dalje moraju voditi do postojećih datoteka.
- Provjerite ima li svaki URL iz sljedećih domena _github.com, microsoft.com, visualstudio.com, aka.ms i azure.com_ ID za praćenje (tj. `?` ili `&` zatim `wt.mc_id=` ili `WT.mc_id=`) na kraju.
- Provjerite ne sadrže li vaše poveznice lokalizaciju za određenu državu (tj. `/en-us/` ili `/en/`).
- Provjerite jesu li sve slike pohranjene u `./images` mapi.
- Provjerite imaju li slike opisne nazive sastavljene od engleskih slova, brojeva i crtica.

## GitHub tijekovi rada

Za postavljanje izvoza u PDF i održavanje ovisnosti za TypeScript pogledajte
[Alati repozitorija](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Kada pošaljete zahtjev za povlačenje, pokrenut će se četiri različita tijeka rada radi provjere prethodno navedenih pravila.
Slijedite ovdje navedene upute da biste prošli provjere tijekova rada.

- [Provjera neispravnih relativnih putanja](#check-broken-relative-paths)
- [Provjera imaju li putanje ID za praćenje](#check-paths-have-tracking)
- [Provjera imaju li URL-ovi ID za praćenje](#check-urls-have-tracking)
- [Provjera sadrže li URL-ovi lokalizaciju](#check-urls-dont-have-locale)

### Provjera neispravnih relativnih putanja

Ovaj tijek rada provjerava funkcionira li svaka relativna putanja u vašim datotekama.
Ovaj se repozitorij objavljuje na GitHub Pagesu, stoga morate biti vrlo oprezni pri upisivanju poveznica koje povezuju sve dijelove kako nikoga ne biste usmjerili na pogrešno mjesto.

Da biste provjerili funkcioniraju li vaše poveznice ispravno, jednostavno provjerite to u VS Codeu.

Primjerice, kada postavite pokazivač iznad bilo koje poveznice u datotekama, pojavit će se upit za otvaranje poveznice pritiskom na **ctrl + klik**

![Snimka zaslona otvaranja poveznica u VS Codeu](../../translated_images/hr/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Ako kliknete poveznicu i ona ne funkcionira lokalno, zasigurno će pokrenuti tijek rada i neće funkcionirati ni na GitHubu.

Da biste riješili taj problem, pokušajte upisati poveznicu uz pomoć VS Codea.

Kada upišete `./` ili `../` VS Code će zatražiti da odaberete jednu od dostupnih mogućnosti u skladu s onim što ste upisali.

![Snimka zaslona odabira relativne putanje u VS Codeu](../../translated_images/hr/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Slijedite putanju klikom na željenu datoteku ili mapu i tako ćete biti sigurni da putanja nije neispravna.

Nakon što dodate ispravnu relativnu putanju, spremite i pošaljite svoje promjene. Tijek rada ponovno će se pokrenuti kako bi ih provjerio.
Ako prođete provjeru, sve je u redu.

### Provjera imaju li putanje ID za praćenje

Ovaj tijek rada provjerava imaju li relativne putanje ID-ove za praćenje, osim poveznica u generirani `translations/` direktorij. Provjera neispravnih putanja i dalje potvrđuje valjanost tih ciljeva prijevoda.
Ovaj se repozitorij objavljuje na GitHub Pagesu, stoga moramo pratiti kretanje između različitih datoteka i mapa.

Da biste provjerili sadrže li vaše relativne putanje podatke za praćenje, provjerite pojavljuje li se sljedeći tekst `?wt.mc_id=` na kraju putanje.
Ako se taj tekst nalazi na kraju vaših relativnih putanja, proći ćete ovu provjeru.

U suprotnom se može prikazati sljedeća pogreška.

![Snimka zaslona komentara GitHuba o putanjama bez ID-a za praćenje](../../translated_images/hr/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Da biste riješili taj problem, pokušajte otvoriti putanju datoteke koju je istaknuo tijek rada i dodati ID za praćenje na kraj relativnih putanja.

Nakon što dodate ID za praćenje, spremite i pošaljite svoje promjene. Tijek rada ponovno će se pokrenuti kako bi ih provjerio.
Ako prođete provjeru, sve je u redu.

### Provjera imaju li URL-ovi ID za praćenje

Ovaj tijek rada provjerava sadrži li svaki web-URL podatke za praćenje.
Ovaj je repozitorij dostupan svima, stoga morate pratiti pristupe kako biste znali odakle dolazi promet.

Da biste provjerili sadrže li vaši URL-ovi podatke za praćenje, provjerite pojavljuje li se sljedeći tekst `?wt.mc_id=` na kraju URL-a.
Ako se taj tekst nalazi na kraju vaših URL-ova, proći ćete ovu provjeru.

U suprotnom se može prikazati sljedeća pogreška.

![Snimka zaslona komentara GitHuba o URL-ovima bez ID-a za praćenje](../../translated_images/hr/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Da biste riješili taj problem, pokušajte otvoriti putanju datoteke koju je istaknuo tijek rada i dodati ID za praćenje na kraj URL-ova.

Nakon što dodate ID za praćenje, spremite i pošaljite svoje promjene. Tijek rada ponovno će se pokrenuti kako bi ih provjerio.
Ako prođete provjeru, sve je u redu.

### Provjera da URL-ovi ne sadrže lokalizaciju

Ovaj tijek rada provjerava sadrži li neki web-URL lokalizaciju za određenu državu.
Ovaj je repozitorij dostupan svima diljem svijeta, stoga u URL-ove nemojte uključivati lokalizaciju za svoju državu.

Da biste provjerili ne sadrže li vaši URL-ovi lokalizaciju za neku državu, jednostavno provjerite pojavljuje li se sljedeći tekst `/en-us/` ili `/en/` ili bilo koja druga lokalizacija jezika u URL-u.
Ako se taj tekst ne nalazi u vašim URL-ovima, proći ćete ovu provjeru.

U suprotnom se može prikazati sljedeća pogreška.

![Snimka zaslona komentara GitHuba o lokalizaciji za određenu državu](../../translated_images/hr/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Da biste riješili taj problem, pokušajte otvoriti putanju datoteke koju je istaknuo tijek rada i ukloniti lokalizaciju za određenu državu iz URL-ova.

Nakon što uklonite lokalizaciju za određenu državu, spremite i pošaljite svoje promjene. Tijek rada ponovno će se pokrenuti kako bi ih provjerio.
Ako prođete provjeru, sve je u redu.

Čestitamo! Javit ćemo vam se što je prije moguće s povratnim informacijama o vašem doprinosu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->