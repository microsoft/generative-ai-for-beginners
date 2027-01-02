# Dizajniranje korisničkog iskustva za AI aplikacije

[![Dizajniranje korisničkog iskustva za AI aplikacije](../../../translated_images/hr/12-lesson-banner.c53c3c7c802e8f56.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/VKbCejSICA8?si=MKj7GQYHfXRZyWW6)

> _(Kliknite sliku iznad da biste pogledali videozapis ove lekcije)_

Korisničko iskustvo vrlo je važan aspekt izrade aplikacija. Korisnici bi trebali moći učinkovito upotrebljavati vašu aplikaciju za obavljanje zadataka. Učinkovitost je važna, ali aplikacije morate osmisliti i tako da ih mogu upotrebljavati svi, kako bi bile _pristupačne_. Ovo će se poglavlje usredotočiti na to područje kako biste, nadamo se, na kraju osmislili aplikaciju koju ljudi mogu i žele upotrebljavati.

## Uvod

Korisničko iskustvo opisuje način na koji korisnik stupa u interakciju s određenim proizvodom ili uslugom i upotrebljava ih, bilo da je riječ o sustavu, alatu ili dizajnu. Pri razvoju aplikacija umjetne inteligencije programeri se ne usredotočuju samo na osiguravanje učinkovitog korisničkog iskustva, nego i na etičnost. U ovoj ćemo lekciji obraditi kako izraditi aplikacije umjetne inteligencije (AI-ja) koje odgovaraju potrebama korisnika.

Lekcija će obuhvatiti sljedeća područja:

- Uvod u korisničko iskustvo i razumijevanje potreba korisnika
- Dizajniranje AI aplikacija koje potiču povjerenje i transparentnost
- Dizajniranje AI aplikacija koje potiču suradnju i povratne informacije

## Ciljevi učenja

Nakon ove lekcije moći ćete:

- Razumjeti kako izraditi AI aplikacije koje odgovaraju potrebama korisnika.
- Dizajnirati AI aplikacije koje potiču povjerenje i suradnju.

### Preduvjet

Odvojite malo vremena i pročitajte više o [korisničkom iskustvu i dizajnerskom razmišljanju.](https://learn.microsoft.com/training/modules/ux-design?WT.mc_id=academic-105485-koreyst)

## Uvod u korisničko iskustvo i razumijevanje potreba korisnika

U našem izmišljenom obrazovnom startupu postoje dvije glavne skupine korisnika: nastavnici i učenici. Svaka od tih skupina ima jedinstvene potrebe. Dizajn usmjeren na korisnika daje prednost korisniku i osigurava da su proizvodi relevantni i korisni onima kojima su namijenjeni.

Aplikacija bi trebala biti **korisna, pouzdana, pristupačna i ugodna** kako bi pružila dobro korisničko iskustvo.

### Upotrebljivost

Korisnost znači da aplikacija ima funkcionalnosti koje odgovaraju njezinoj namjeni, primjerice automatizaciju ocjenjivanja ili generiranje kartica za ponavljanje gradiva. Aplikacija koja automatizira ocjenjivanje trebala bi moći točno i učinkovito dodjeljivati bodove učeničkim radovima na temelju unaprijed zadanih kriterija. Slično tome, aplikacija koja generira kartice za ponavljanje trebala bi moći stvarati relevantna i raznolika pitanja na temelju svojih podataka.

### Pouzdanost

Pouzdanost znači da aplikacija može dosljedno i bez pogrešaka obavljati svoj zadatak. Međutim, AI, baš kao i ljudi, nije savršen i može pogriješiti. Aplikacije mogu naići na pogreške ili neočekivane situacije koje zahtijevaju ljudsku intervenciju ili ispravak. Kako ćete postupati s pogreškama? U posljednjem ćemo dijelu ove lekcije obraditi kako se AI sustavi i aplikacije osmišljavaju tako da omogućuju suradnju i povratne informacije.

### Pristupačnost

Pristupačnost znači prilagoditi korisničko iskustvo korisnicima različitih sposobnosti, uključujući osobe s invaliditetom, kako nitko ne bi bio izostavljen. Pridržavanjem smjernica i načela pristupačnosti AI rješenja postaju uključivija, jednostavnija za upotrebu i korisnija svim korisnicima.

### Ugodnost

Ugodnost znači da je upotreba aplikacije zadovoljstvo. Privlačno korisničko iskustvo može pozitivno utjecati na korisnika, potaknuti ga da se vrati aplikaciji i povećati poslovne prihode.

![slika koja prikazuje čimbenike korisničkog iskustva u AI-ju](../../../translated_images/hr/uxinai.d5b4ed690f5cefff.webp?WT.mc_id=academic-105485-koreyst)

Ne može se svaki izazov riješiti AI-jem. AI nadopunjuje vaše korisničko iskustvo, bilo automatizacijom ručnih zadataka ili personalizacijom korisničkih iskustava.

## Dizajniranje AI aplikacija koje potiču povjerenje i transparentnost

Izgradnja povjerenja ključna je pri dizajniranju AI aplikacija. Povjerenje korisniku daje sigurnost da će aplikacija obaviti posao, dosljedno isporučivati rezultate i da će ti rezultati odgovarati njegovim potrebama. Rizici u ovom području uključuju nepovjerenje i pretjerano povjerenje. Nepovjerenje nastaje kada korisnik ima malo ili nimalo povjerenja u AI sustav, što ga može navesti da odbaci vašu aplikaciju. Pretjerano povjerenje nastaje kada korisnik precjenjuje sposobnosti AI sustava, pa mu previše vjeruje. Primjerice, u slučaju pretjeranog povjerenja, automatizirani sustav za ocjenjivanje mogao bi navesti nastavnika da ne provjeri neke radove kako bi se uvjerio da sustav ispravno ocjenjuje. To bi moglo dovesti do nepravednih ili netočnih ocjena za učenike ili do propuštenih prilika za povratne informacije i napredak.

Dva su načina da povjerenje postane temelj dizajna: objašnjivost i kontrola.

### Objašnjivost

Kada AI pomaže u donošenju odluka, primjerice u prenošenju znanja budućim generacijama, ključno je da nastavnici i roditelji razumiju kako se donose odluke AI-ja. To je objašnjivost – razumijevanje načina na koji AI aplikacije donose odluke. Dizajniranje uz objašnjivost uključuje dodavanje pojedinosti koje pojašnjavaju kako je AI došao do rezultata. Korisnicima mora biti jasno da je rezultat generirao AI, a ne čovjek. Primjerice, umjesto „Sada počnite razgovarati sa svojim instruktorom” recite „Upotrijebite AI instruktora koji se prilagođava vašim potrebama i pomaže vam učiti vlastitim tempom.”

![početna stranica aplikacije s jasnim prikazom objašnjivosti u AI aplikacijama](../../../translated_images/hr/explanability-in-ai.134426a96b498fbf.webp?WT.mc_id=academic-105485-koreyst)

Drugi je primjer način na koji AI upotrebljava korisničke i osobne podatke. Primjerice, korisnik s ulogom učenika može imati određena ograničenja. AI možda neće moći otkriti odgovore na pitanja, ali može pomoći korisniku da razmisli o tome kako riješiti problem.

![AI odgovara na pitanja na temelju uloge korisnika](../../../translated_images/hr/solving-questions.b7dea1604de0cbd2.webp?WT.mc_id=academic-105485-koreyst)

Posljednji ključni dio objašnjivosti jest pojednostavnjivanje objašnjenja. Učenici i nastavnici možda nisu stručnjaci za AI, stoga objašnjenja onoga što aplikacija može ili ne može učiniti trebaju biti jednostavna i lako razumljiva.

![pojednostavnjena objašnjenja mogućnosti AI-ja](../../../translated_images/hr/simplified-explanations.4679508a406c3621.webp?WT.mc_id=academic-105485-koreyst)

### Kontrola

Generativni AI omogućuje suradnju između AI-ja i korisnika. Primjerice, korisnik može izmijeniti upite kako bi dobio drukčije rezultate. Osim toga, nakon generiranja rezultata korisnici bi ga trebali moći izmijeniti kako bi imali osjećaj kontrole. Primjerice, kada upotrebljavate Microsoft Copilot (ranije Bing Chat), upit možete prilagoditi formatu, tonu i duljini. Osim toga, možete unijeti izmjene u rezultat i prilagoditi ga, kao što je prikazano u nastavku:

![Rezultati pretraživanja na Bingu s mogućnostima izmjene upita i rezultata](../../../translated_images/hr/bing1.293ae8527dbe2789.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

Još jedna značajka Microsoft Copilota koja korisniku omogućuje kontrolu nad aplikacijom jest mogućnost uključivanja i isključivanja upotrebe podataka u AI-ju. U školskoj bi aplikaciji učenik možda želio upotrebljavati svoje bilješke, kao i nastavne materijale, za ponavljanje gradiva.

![Rezultati pretraživanja na Bingu s mogućnostima izmjene upita i rezultata](../../../translated_images/hr/bing2.309f4845528a88c2.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

> Pri dizajniranju AI aplikacija ključno je promišljeno postupati kako korisnici ne bi imali pretjerano povjerenje i nerealna očekivanja o mogućnostima aplikacije. Jedan je način da se to postigne uvođenje koraka između upita i rezultata. Podsjetite korisnika da je riječ o AI-ju, a ne o drugom čovjeku.

## Dizajniranje AI aplikacija koje potiču suradnju i povratne informacije

Kao što je već spomenuto, generativni AI omogućuje suradnju između korisnika i AI-ja. U većini interakcija korisnik unese upit, a AI generira rezultat. Što ako je rezultat netočan? Kako aplikacija postupa s pogreškama ako do njih dođe? Okrivljuje li AI korisnika ili odvaja vrijeme da objasni pogrešku?

AI aplikacije treba izraditi tako da mogu primati i pružati povratne informacije. To ne samo da pomaže poboljšati AI sustav nego i gradi povjerenje korisnika. Dizajn bi trebao obuhvaćati petlju povratnih informacija; primjerice, korisnik bi mogao jednostavno označiti rezultat palcem gore ili dolje.

Drugi način rješavanja toga jest jasno komuniciranje mogućnosti i ograničenja sustava. Kada korisnik pogriješi i zatraži nešto izvan mogućnosti AI-ja, trebao bi postojati i način za rješavanje takve situacije, kao što je prikazano u nastavku.

![Davanje povratnih informacija i obrada pogrešaka](../../../translated_images/hr/feedback-loops.7955c134429a9466.webp?WT.mc_id=academic-105485-koreyst)

Pogreške sustava česte su u aplikacijama, a korisniku će možda trebati pomoć s informacijama izvan opsega AI-ja ili aplikacija može ograničavati broj pitanja/o temama za koje korisnik može generirati sažetke. Primjerice, AI aplikacija trenirana na podacima iz ograničenog broja područja, kao što su povijest i matematika, možda neće moći odgovoriti na pitanja iz geografije. Kako bi se to ublažilo, AI sustav može odgovoriti ovako: „Žao nam je, naš je proizvod treniran na podacima iz sljedećih predmeta....., ne mogu odgovoriti na vaše pitanje.”

AI aplikacije nisu savršene i zato će sigurno griješiti. Pri dizajniranju aplikacija trebali biste predvidjeti mogućnost primanja povratnih informacija od korisnika i obrade pogrešaka na jednostavan i lako objašnjiv način.

## Zadatak

Odaberite bilo koju AI aplikaciju koju ste dosad izradili i razmotrite primjenu sljedećih koraka:

- **Ugodnost:** Razmislite kako svoju aplikaciju možete učiniti ugodnijom. Dodajete li objašnjenja posvuda? Potičete li korisnike na istraživanje? Kako oblikujete poruke o pogreškama?

- **Upotrebljivost:** Izrađujete web-aplikaciju? Pobrinite se da se njome može upravljati i mišem i tipkovnicom.

- **Povjerenje i transparentnost:** Nemojte potpuno vjerovati AI-ju i njegovim rezultatima; razmislite kako biste u proces uključili čovjeka koji bi provjerio rezultat. Razmotrite i primijenite druge načine za postizanje povjerenja i transparentnosti.

- **Kontrola:** Omogućite korisniku kontrolu nad podacima koje daje aplikaciji. U AI aplikaciji implementirajte mogućnost uključivanja i isključivanja prikupljanja podataka.

<!-- ## [Post-lecture quiz](../../../12-designing-ux-for-ai-applications/quiz-url) -->

## Nastavite učiti!

Nakon što završite ovu lekciju, pogledajte našu zbirku [materijala za učenje o generativnom AI-ju](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste nastavili širiti svoje znanje o generativnom AI-ju!

Prijeđite na 13. lekciju, u kojoj ćemo pogledati kako [zaštititi AI aplikacije](../13-securing-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->