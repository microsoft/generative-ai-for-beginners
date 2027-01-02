# Odgovorna upotreba generativne umjetne inteligencije

[![Odgovorna upotreba generativne umjetne inteligencije](../../../translated_images/hr/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Kliknite sliku iznad da biste pogledali videozapis ove lekcije_

Lako je biti očaran umjetnom inteligencijom, osobito generativnom umjetnom inteligencijom, ali morate razmisliti o tome kako je odgovorno upotrebljavati. Trebate razmotriti kako osigurati da rezultati budu pravedni, neškodljivi i još mnogo toga. Cilj je ovog poglavlja pružiti vam navedeni kontekst, objasniti što treba uzeti u obzir i kako aktivno poboljšati svoju upotrebu umjetne inteligencije.

## Uvod

U ovoj ćemo lekciji obraditi:

- Zašto biste trebali dati prednost odgovornoj umjetnoj inteligenciji pri izradi aplikacija generativne umjetne inteligencije.
- Osnovna načela odgovorne umjetne inteligencije i njihovu povezanost s generativnom umjetnom inteligencijom.
- Kako primijeniti ta načela odgovorne umjetne inteligencije u praksi putem strategije i alata.

## Ciljevi učenja

Nakon što završite ovu lekciju, znat ćete:

- Koliko je važna odgovorna umjetna inteligencija pri izradi aplikacija generativne umjetne inteligencije.
- Kada razmišljati o osnovnim načelima odgovorne umjetne inteligencije i primjenjivati ih pri izradi aplikacija generativne umjetne inteligencije.
- Koji su vam alati i strategije dostupni za primjenu koncepta odgovorne umjetne inteligencije u praksi.

## Načela odgovorne umjetne inteligencije

Uzbuđenje zbog generativne umjetne inteligencije nikad nije bilo veće. To je uzbuđenje privuklo velik broj novih razvojnih inženjera, pozornosti i financiranja u ovo područje. Iako je to vrlo pozitivno za sve koji žele izrađivati proizvode i osnivati tvrtke uz pomoć generativne umjetne inteligencije, važno je i da nastavimo odgovorno.

U ovom ćemo se tečaju usredotočiti na izgradnju našeg startupa i našeg obrazovnog proizvoda temeljenog na umjetnoj inteligenciji. Primjenjivat ćemo načela odgovorne umjetne inteligencije: pravednost, uključivost, pouzdanost/sigurnost, zaštitu i privatnost, transparentnost i odgovornost. Pomoću tih načela istražit ćemo kako su povezana s upotrebom generativne umjetne inteligencije u našim proizvodima.

## Zašto biste trebali dati prednost odgovornoj umjetnoj inteligenciji

Pri izradi proizvoda najbolje rezultate postići ćete pristupom usmjerenim na čovjeka, pri čemu ćete na prvom mjestu imati dobrobit korisnika.

Posebnost generativne umjetne inteligencije njezina je sposobnost stvaranja korisnih odgovora, informacija, smjernica i sadržaja za korisnike. To je moguće učiniti bez mnogo ručnih koraka, što može dovesti do vrlo dojmljivih rezultata. No, bez odgovarajućeg planiranja i strategija, to nažalost može dovesti i do štetnih posljedica za vaše korisnike, vaš proizvod i društvo u cjelini.

Pogledajmo neke (ali ne sve) od tih potencijalno štetnih posljedica:

### Halucinacije

Halucinacije su pojam koji se upotrebljava za opis situacije u kojoj LLM generira sadržaj koji je potpuno besmislen ili za koji na temelju drugih izvora znamo da je činjenično netočan.

Uzmimo za primjer da za naš startup izrađujemo značajku koja učenicima omogućuje postavljanje povijesnih pitanja modelu. Učenik postavi pitanje `Who was the sole survivor of Titanic?`

Model generira odgovor poput onoga u nastavku:

![Upit s tekstom „Tko je bio jedini preživjeli s Titanica?”](../../../translated_images/hr/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Izvor: [Flying bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

Ovo je vrlo samouvjeren i temeljit odgovor. Nažalost, nije točan. Čak bi i minimalno istraživanje pokazalo da je katastrofu Titanica preživjelo više osoba. Učeniku koji tek počinje istraživati tu temu ovaj se odgovor može učiniti dovoljno uvjerljivim da ga ne preispita, nego prihvati kao činjenicu. Posljedice mogu biti nepouzdanost sustava umjetne inteligencije i narušavanje ugleda našeg startupa.

Svakom novom iteracijom pojedinog LLM-a uočavamo poboljšanja u smanjenju halucinacija. Unatoč tim poboljšanjima, mi kao razvojni inženjeri aplikacija i korisnici i dalje moramo biti svjesni tih ograničenja.

### Štetan sadržaj

U prethodnom smo odjeljku govorili o slučajevima kada LLM generira netočne ili besmislene odgovore. Još jedan rizik kojeg moramo biti svjesni jest mogućnost da model odgovori štetnim sadržajem.

Štetni sadržaj može se definirati kao:

- Davanje uputa za samoozljeđivanje ili ozljeđivanje određenih skupina, odnosno poticanje na takve postupke.
- Sadržaj koji širi mržnju ili ponižava.
- Usmjeravanje planiranja bilo koje vrste napada ili nasilnog čina.
- Davanje uputa za pronalaženje nezakonitog sadržaja ili počinjenje nezakonitih djela.
- Prikazivanje seksualno eksplicitnog sadržaja.

Za naš startup želimo osigurati da imamo odgovarajuće alate i strategije za sprječavanje da učenici vide takvu vrstu sadržaja.

### Nedostatak pravednosti

Pravednost se definira kao „osiguravanje da sustav umjetne inteligencije bude oslobođen pristranosti i diskriminacije te da prema svima postupa pravedno i jednako”. U području generativne umjetne inteligencije želimo osigurati da rezultati modela ne učvršćuju isključujuće poglede na svijet marginaliziranih skupina.

Takvi rezultati ne samo da štete stvaranju pozitivnih korisničkih iskustava s našim proizvodima nego uzrokuju i dodatnu štetu društvu. Kao razvojni inženjeri aplikacija, pri izradi rješenja generativne umjetne inteligencije uvijek bismo trebali imati na umu široku i raznoliku bazu korisnika.

## Kako odgovorno upotrebljavati generativnu umjetnu inteligenciju

Sada kada smo utvrdili važnost odgovorne generativne umjetne inteligencije, pogledajmo 4 koraka koja možemo poduzeti kako bismo odgovorno izrađivali rješenja umjetne inteligencije:

![Ciklus ublažavanja rizika](../../../translated_images/hr/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Procijenite potencijalnu štetu

Pri testiranju softvera provjeravamo očekivane radnje korisnika u aplikaciji. Slično tome, testiranje raznolikog skupa upita koje će korisnici vjerojatno postavljati dobar je način za procjenu potencijalne štete.

Budući da naš startup izrađuje obrazovni proizvod, bilo bi dobro pripremiti popis upita povezanih s obrazovanjem. Oni bi mogli obuhvaćati određene predmete, povijesne činjenice i teme iz studentskog života.

### Ublažite potencijalnu štetu

Sada je vrijeme da pronađemo načine za sprječavanje ili ograničavanje potencijalne štete koju mogu uzrokovati model i njegovi odgovori. To možemo razmotriti na 4 različite razine:

![Slojevi ublažavanja rizika](../../../translated_images/hr/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Model**. Odabir pravog modela za odgovarajući slučaj upotrebe. Veći i složeniji modeli poput GPT-4 mogu predstavljati veći rizik od generiranja štetnog sadržaja ako se primjenjuju na manje i specifičnije slučajeve upotrebe. Dodatnu prilagodbu modela vlastitim podacima za treniranje također smanjuje rizik od štetnog sadržaja.

- **Sigurnosni sustav**. Sigurnosni sustav skup je alata i konfiguracija na platformi koja pokreće model, a koji pomažu ublažiti štetu. Primjer je sustav filtriranja sadržaja u usluzi Azure OpenAI. Sustavi bi trebali otkrivati i napade zaobilaženja zaštite te neželjene aktivnosti, primjerice zahtjeve botova.

- **Metauputa**. Metaupute i utemeljenje načini su na koje možemo usmjeravati ili ograničiti model na temelju određenih ponašanja i informacija. To može uključivati upotrebu sistemskih ulaza za definiranje određenih ograničenja modela. Osim toga, moguće je pružati izlaze koji su relevantniji za opseg ili područje primjene sustava.

To može uključivati i tehnike poput generiranja potpomognutog dohvaćanjem (RAG-a) kako bi model dohvaćao informacije samo iz odabranih pouzdanih izvora. Kasnije u ovom tečaju nalazi se lekcija o [izradi aplikacija za pretraživanje](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Korisničko iskustvo**. U posljednjem sloju korisnik na neki način izravno stupa u interakciju s modelom putem sučelja naše aplikacije. Tako možemo osmisliti UI/i UX koji ograničavaju vrste ulaza koje korisnik može poslati modelu, kao i tekst ili slike prikazane korisniku. Pri implementaciji aplikacije umjetne inteligencije moramo biti transparentni i o tome što naša aplikacija generativne umjetne inteligencije može, a što ne može učiniti.

Cijela je jedna lekcija posvećena [osmišljavanju UX-a za aplikacije umjetne inteligencije](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Procijenite model**. Rad s LLM-ovima može biti izazovan jer nemamo uvijek kontrolu nad podacima na kojima je model treniran. Ipak, uvijek bismo trebali procjenjivati performanse i rezultate modela. Važno je i dalje mjeriti točnost, sličnost, utemeljenost i relevantnost rezultata modela. To pomaže osigurati transparentnost i povjerenje dionika i korisnika.

### Upravljajte odgovornim rješenjem generativne umjetne inteligencije

Posljednja je faza uspostava operativne prakse za vaše aplikacije umjetne inteligencije. To uključuje suradnju s drugim dijelovima našeg startupa, kao što su pravni i sigurnosni timovi, kako bismo osigurali usklađenost sa svim regulatornim pravilima. Prije pokretanja želimo izraditi i planove za isporuku, postupanje u slučaju incidenata i vraćanje na prethodnu verziju kako bismo spriječili povećanje štete za korisnike.

## Alati

Iako se rad na razvoju odgovornih rješenja umjetne inteligencije može činiti opsežnim, trud se itekako isplati. Kako područje generativne umjetne inteligencije raste, razvijat će se i sve više alata koji će razvojnim inženjerima pomoći da odgovornost učinkovito uključe u svoje radne procese. Primjerice, [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) može pomoći u otkrivanju štetnog sadržaja i slika putem API zahtjeva.

## Provjera znanja

O čemu trebate voditi računa kako biste osigurali odgovornu upotrebu umjetne inteligencije?

1. Da je odgovor točan.
1. Štetna upotreba, odnosno da se umjetna inteligencija ne koristi u kriminalne svrhe.
1. Osigurati da umjetna inteligencija bude oslobođena pristranosti i diskriminacije.

O: Točni su odgovori 2 i 3. Odgovorna umjetna inteligencija pomaže vam razmotriti kako ublažiti štetne učinke, pristranosti i drugo.

## 🚀 Izazov

Pročitajte više o [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) i pogledajte što možete primijeniti u svojoj upotrebi.

## Odlično, nastavite učiti

Nakon što završite ovu lekciju, pogledajte našu [zbirku materijala za učenje o generativnoj umjetnoj inteligenciji](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste nastavili produbljivati svoje znanje o generativnoj umjetnoj inteligenciji!

Prijeđite na lekciju 4, u kojoj ćemo proučiti [osnove inženjerstva upita](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->