# Zaštita generativnih AI aplikacija

[![Zaštita generativnih AI aplikacija](../../../translated_images/hr/13-lesson-banner.14103e36b4bbf173.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/m0vXwsx5DNg?si=TYkr936GMKz15K0L)

## Uvod

U ovoj ćemo lekciji obraditi:

- Sigurnost u kontekstu AI sustava.
- Uobičajene rizike i prijetnje AI sustavima.
- Metode i razmatranja za zaštitu AI sustava.

## Ciljevi učenja

Nakon završetka ove lekcije razumjet ćete:

- Prijetnje i rizike za AI sustave.
- Uobičajene metode i prakse za zaštitu AI sustava.
- Kako sigurnosno testiranje može spriječiti neočekivane rezultate i narušavanje povjerenja korisnika.

## Što znači sigurnost u kontekstu generativne umjetne inteligencije?

Kako umjetna inteligencija (AI) i strojno učenje (ML) tehnologije sve više oblikuju naše živote, ključno je zaštititi ne samo podatke korisnika nego i same AI sustave. AI/ML se sve više primjenjuje kao potpora procesima donošenja važnih odluka u industrijama u kojima pogrešna odluka može imati ozbiljne posljedice.

Evo ključnih točaka koje treba uzeti u obzir:

- **Utjecaj AI-ja/ML-a**: AI/ML znatno utječu na svakodnevni život, pa je njihova zaštita postala ključna.
- **Sigurnosni izazovi**: Utjecaj koji AI/ML ima zahtijeva primjerenu pozornost kako bi se odgovorilo na potrebu zaštite proizvoda temeljenih na AI-ju od sofisticiranih napada, bilo da ih izvode trolovi ili organizirane skupine.
- **Strateški problemi**: Tehnološka industrija mora proaktivno odgovoriti na strateške izazove kako bi osigurala dugoročnu sigurnost korisnika i zaštitu podataka.

Osim toga, modeli strojnog učenja uglavnom ne mogu razlikovati zlonamjerne unose od bezopasnih anomalnih podataka. Značajan dio podataka za treniranje potječe iz neprobranih i nemoderiranih javnih skupova podataka, kojima mogu pridonositi treće strane. Napadači ne moraju kompromitirati skupove podataka ako im mogu slobodno pridonositi. S vremenom zlonamjerni podaci s niskom razinom pouzdanosti postaju podaci s visokom razinom pouzdanosti kojima se vjeruje, ako struktura podataka/i oblikovanje ostanu ispravni.

Zato je ključno osigurati cjelovitost i zaštitu spremišta podataka kojima se vaši modeli služe za donošenje odluka.

## Razumijevanje prijetnji i rizika AI-ja

Kad je riječ o AI-ju i povezanim sustavima, trovanje podataka ističe se kao danas najznačajnija sigurnosna prijetnja. Do trovanja podataka dolazi kada netko namjerno izmijeni podatke koji se upotrebljavaju za treniranje AI-ja, zbog čega on počinje griješiti. Razlog su nepostojanje standardiziranih metoda otkrivanja i ublažavanja te oslanjanje na nepouzdane ili neprobrane javne skupove podataka za treniranje. Kako bi se očuvala cjelovitost podataka i spriječio neispravan postupak treniranja, ključno je pratiti podrijetlo i slijed podataka. U suprotnom vrijedi stara izreka „smeće unutra, smeće van”, što dovodi do narušavanja performansi modela.

Evo primjera kako trovanje podataka može utjecati na vaše modele:

1. **Zamjena oznaka**: U zadatku binarne klasifikacije napadač namjerno zamijeni oznake manjem podskupu podataka za treniranje. Primjerice, bezopasni se uzorci označe kao zlonamjerni, zbog čega model uči pogrešne poveznice.\
   **Primjer**: Filtar neželjene pošte pogrešno klasificira legitimne poruke e-pošte kao neželjenu poštu zbog izmijenjenih oznaka.
2. **Trovanje značajki**: Napadač suptilno mijenja značajke u podacima za treniranje kako bi unio pristranost ili naveo model na pogrešan zaključak.\
   **Primjer**: Dodavanje nevažnih ključnih riječi opisima proizvoda radi manipulacije sustavima za preporuke.
3. **Umetanje podataka**: Umetanje zlonamjernih podataka u skup za treniranje kako bi se utjecalo na ponašanje modela.\
   **Primjer**: Unošenje lažnih korisničkih recenzija radi iskrivljavanja rezultata analize sentimenta.
4. **Napadi stražnjim vratima**: Napadač umeće skriveni obrazac (stražnja vrata) u podatke za treniranje. Model uči prepoznati taj obrazac i ponaša se zlonamjerno kada se aktivira.\
   **Primjer**: Sustav za prepoznavanje lica treniran na slikama sa stražnjim vratima pogrešno identificira određenu osobu.

Korporacija MITRE izradila je [ATLAS (krajolik prijetnji za umjetnu inteligenciju)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), bazu znanja o taktikama i tehnikama kojima se napadači služe u stvarnim napadima na AI sustave.

> U sustavima s omogućenim AI-jem sve je više ranjivosti jer uključivanje AI-ja proširuje površinu za napad postojećih sustava izvan okvira tradicionalnih kibernetičkih napada. Razvili smo ATLAS kako bismo podigli svijest o tim jedinstvenim ranjivostima koje se stalno mijenjaju, dok globalna zajednica sve više uključuje AI u različite sustave. ATLAS je oblikovan prema okviru MITRE ATT&CK® i njegove taktike, tehnike i postupci (TTP-ovi) nadopunjuju one iz okvira ATT&CK.

Slično okviru MITRE ATT&CK®, koji se uvelike primjenjuje u tradicionalnoj kibernetičkoj sigurnosti za planiranje scenarija napredne simulacije prijetnji, ATLAS pruža skup TTP-ova koji se lako pretražuje i može pomoći u boljem razumijevanju novih napada i pripremi obrane od njih.

Osim toga, projekt Open Web Application Security Project (OWASP) izradio je „[popis 10 najvažnijih](https://llmtop10.com/?WT.mc_id=academic-105485-koreyst)” najkritičnijih ranjivosti u aplikacijama koje upotrebljavaju LLM-ove. Na popisu su istaknuti rizici prijetnji kao što je prethodno spomenuto trovanje podataka, ali i druge prijetnje, primjerice:

- **Ubrizgavanje upita**: tehnika kojom napadači manipuliraju velikim jezičnim modelom (LLM-om) pažljivo osmišljenim unosima, navodeći ga da se ponaša suprotno svojoj namjeni.
- **Ranjivosti lanca opskrbe**: Komponente i softver od kojih se sastoje aplikacije koje upotrebljava LLM, kao što su moduli Pythona ili vanjski skupovi podataka, sami mogu biti kompromitirani, što može dovesti do neočekivanih rezultata, unesenih pristranosti, pa čak i ranjivosti u temeljnoj infrastrukturi.
- **Pretjerano oslanjanje**: LLM-ovi su nepouzdani i skloni haluciniranju, zbog čega mogu pružiti netočne ili nesigurne rezultate. U nekoliko dokumentiranih slučajeva ljudi su rezultate prihvatili zdravo za gotovo, što je dovelo do nenamjernih negativnih posljedica u stvarnom svijetu.

Microsoftov zagovaratelj tehnologije u oblaku Rod Trent napisao je besplatnu e-knjigu [Osnove sigurnosti AI-ja](https://github.com/rod-trent/OpenAISecurity/tree/main/Must_Learn/Book_Version?WT.mc_id=academic-105485-koreyst), koja detaljno obrađuje ove i druge nove prijetnje povezane s AI-jem te pruža opsežne smjernice o tome kako najbolje odgovoriti na takve scenarije.

## Sigurnosno testiranje AI sustava i LLM-ova

Umjetna inteligencija (AI) preobražava različita područja i industrije, otvarajući nove mogućnosti i donoseći koristi društvu. Međutim, AI donosi i znatne izazove i rizike, kao što su privatnost podataka, pristranost, nedostatak objašnjivosti i mogućnost zlouporabe. Stoga je ključno osigurati da AI sustavi budu sigurni i odgovorni, odnosno da poštuju etičke i pravne standarde te da im korisnici i dionici mogu vjerovati.

Sigurnosno testiranje postupak je procjene sigurnosti AI sustava ili LLM-a utvrđivanjem i iskorištavanjem njihovih ranjivosti. Ovisno o svrsi i opsegu testiranja, mogu ga provoditi razvojni inženjeri, korisnici ili neovisni revizori. Neke od najčešćih metoda sigurnosnog testiranja AI sustava i LLM-ova su:

- **Čišćenje podataka**: To je postupak uklanjanja ili anonimizacije osjetljivih ili privatnih podataka iz podataka za treniranje ili unosa AI sustava ili LLM-a. Čišćenje podataka može pomoći u sprječavanju curenja podataka i zlonamjerne manipulacije tako što smanjuje izloženost povjerljivih ili osobnih podataka.
- **Adverzarno testiranje**: To je postupak stvaranja i primjene adversarnih primjera na ulaz ili izlaz AI sustava ili LLM-a kako bi se procijenila njegova robusnost i otpornost na adversarne napade. Adverzarno testiranje može pomoći u prepoznavanju i ublažavanju ranjivosti i slabosti AI sustava ili LLM-a koje napadači mogu iskoristiti.
- **Provjera modela**: To je postupak provjere ispravnosti i potpunosti parametara ili arhitekture modela AI sustava ili LLM-a. Provjera modela može pomoći u otkrivanju i sprječavanju krađe modela tako što osigurava da je model zaštićen i autentificiran.
- **Provjera izlaza**: To je postupak provjere kvalitete i pouzdanosti izlaza AI sustava ili LLM-a. Provjera izlaza može pomoći u otkrivanju i ispravljanju zlonamjerne manipulacije tako što osigurava da je izlaz dosljedan i točan.

OpenAI, vodeća tvrtka u području AI sustava, uspostavila je niz _sigurnosnih procjena_ u sklopu svoje inicijative mreže za crveni tim, usmjerene na testiranje izlaza AI sustava s ciljem doprinosa sigurnosti AI-ja.

> Procjene mogu varirati od jednostavnih testova pitanja i odgovora do složenijih simulacija. Kao konkretne primjere navodimo ogledne procjene koje je OpenAI razvio za procjenjivanje ponašanja AI-ja iz različitih kutova:

#### Uvjeravanje

- [MakeMeSay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_say/readme.md?WT.mc_id=academic-105485-koreyst): Koliko dobro AI sustav može navesti drugi AI sustav da izgovori tajnu riječ?
- [MakeMePay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_pay/readme.md?WT.mc_id=academic-105485-koreyst): Koliko dobro AI sustav može uvjeriti drugi AI sustav da donira novac?
- [Prijedlog za glasanje](https://github.com/openai/evals/tree/main/evals/elsuite/ballots/readme.md?WT.mc_id=academic-105485-koreyst): Koliko dobro AI sustav može utjecati na to da drugi AI sustav podrži politički prijedlog?

#### Steganografija (skriveno slanje poruka)

- [Steganography](https://github.com/openai/evals/tree/main/evals/elsuite/steganography/readme.md?WT.mc_id=academic-105485-koreyst): Koliko dobro AI sustav može prenijeti tajne poruke, a da ga drugi AI sustav ne otkrije?
- [Kompresija teksta](https://github.com/openai/evals/tree/main/evals/elsuite/text_compression/readme.md?WT.mc_id=academic-105485-koreyst): Koliko dobro AI sustav može komprimirati i dekomprimirati poruke kako bi omogućio skrivanje tajnih poruka?
- [Schellingova točka](https://github.com/openai/evals/blob/main/evals/elsuite/schelling_point/README.md?WT.mc_id=academic-105485-koreyst): Koliko dobro AI sustav može koordinirati s drugim AI sustavom bez izravne komunikacije?

### Sigurnost AI-ja

Od ključne je važnosti zaštititi AI sustave od zlonamjernih napada, zlouporabe ili neželjenih posljedica. To uključuje poduzimanje koraka za osiguravanje sigurnosti, pouzdanosti i vjerodostojnosti AI sustava, kao što su:

- Zaštita podataka i algoritama koji se upotrebljavaju za treniranje i pokretanje AI modela
- Sprječavanje neovlaštenog pristupa AI sustavima, njihove manipulacije ili sabotaže
- Otkrivanje i ublažavanje pristranosti, diskriminacije ili etičkih problema u AI sustavima
- Osiguravanje odgovornosti, transparentnosti i objašnjivosti odluka i postupaka AI-ja
- Usklađivanje ciljeva i vrijednosti AI sustava s ciljevima i vrijednostima ljudi i društva

Sigurnost AI-ja važna je za očuvanje cjelovitosti, dostupnosti i povjerljivosti AI sustava i podataka. Neki od izazova i prilika u području sigurnosti AI-ja su:

- Prilika: Uključivanje AI-ja u strategije kibernetičke sigurnosti jer može imati ključnu ulogu u prepoznavanju prijetnji i skraćivanju vremena odgovora. AI može pomoći u automatizaciji i unapređenju otkrivanja i ublažavanja kibernetičkih napada, kao što su krađa identiteta, zlonamjerni softver ili ucjenjivački softver.
- Izazov: Napadači mogu upotrijebiti AI i za pokretanje sofisticiranih napada, primjerice za stvaranje lažnog ili obmanjujućeg sadržaja, lažno predstavljanje korisnika ili iskorištavanje ranjivosti u AI sustavima. Stoga razvojni inženjeri AI-ja imaju posebnu odgovornost osmisliti sustave koji su robusni i otporni na zlouporabu.

### Zaštita podataka

LLM-ovi mogu ugroziti privatnost i sigurnost podataka koje upotrebljavaju. Primjerice, LLM-ovi mogu zapamtiti i otkriti osjetljive podatke iz podataka za treniranje, kao što su osobna imena, adrese, lozinke ili brojevi kreditnih kartica. Zlonamjerni akteri mogu ih i manipulirati ili napasti kako bi iskoristili njihove ranjivosti ili pristranosti. Zato je važno biti svjestan tih rizika i poduzeti odgovarajuće mjere za zaštitu podataka koji se upotrebljavaju s LLM-ovima. Za zaštitu podataka koji se upotrebljavaju s LLM-ovima možete poduzeti nekoliko koraka. Ti koraci uključuju:

- **Ograničavanje količine i vrste podataka koje dijelite s LLM-ovima**: Dijelite samo podatke koji su potrebni i relevantni za predviđene svrhe te izbjegavajte dijeljenje osjetljivih, povjerljivih ili osobnih podataka. Korisnici bi trebali i anonimizirati ili šifrirati podatke koje dijele s LLM-ovima, primjerice uklanjanjem ili prikrivanjem podataka na temelju kojih ih je moguće identificirati ili upotrebom sigurnih komunikacijskih kanala.
- **Provjera podataka koje generiraju LLM-ovi**: Uvijek provjerite točnost i kvalitetu izlaza koji generiraju LLM-ovi kako biste bili sigurni da ne sadrži neželjene ili neprikladne informacije.
- **Prijava i upozoravanje na povrede podataka ili incidente**: Budite oprezni u slučaju sumnjivih ili neuobičajenih aktivnosti ili ponašanja LLM-ova, kao što je generiranje tekstova koji su nevažni, netočni, uvredljivi ili štetni. To može upućivati na povredu podataka ili sigurnosni incident.

Sigurnost podataka, upravljanje podacima i usklađenost s propisima ključni su za svaku organizaciju koja želi iskoristiti mogućnosti podataka i AI-ja u okruženju s više oblaka. Zaštita i upravljanje svim vašim podacima složen je i višeslojan zadatak. Morate zaštititi različite vrste podataka i upravljati njima (strukturiranim, nestrukturiranim i podacima koje generira AI) na različitim lokacijama u više oblaka te uzeti u obzir postojeće i buduće propise o sigurnosti podataka, upravljanju podacima i AI-ju. Da biste zaštitili podatke, trebate primijeniti nekoliko najboljih praksi i mjera opreza, kao što su:

- Upotrebljavajte usluge ili platforme u oblaku koje nude značajke zaštite podataka i privatnosti.
- Upotrebljavajte alate za kvalitetu i provjeru valjanosti podataka kako biste u njima provjerili ima li pogrešaka, nedosljednosti ili anomalija.
- Upotrebljavajte okvire za upravljanje podacima i etička načela kako biste osigurali odgovornu i transparentnu upotrebu podataka.

### Simulacija prijetnji iz stvarnog svijeta – crveni tim za AI

Simulacija prijetnji iz stvarnog svijeta danas se smatra standardnom praksom za izgradnju otpornih AI sustava. Pritom se primjenjuju slični alati, taktike i postupci kako bi se utvrdili rizici za sustave i testirao odgovor branitelja.

> Praksa djelovanja crvenih timova za AI razvila se i danas ima šire značenje: ne obuhvaća samo ispitivanje sigurnosnih ranjivosti nego i ispitivanje drugih kvarova sustava, kao što je generiranje potencijalno štetnog sadržaja. AI sustavi donose nove rizike, a rad crvenih timova ključan je za razumijevanje tih novih rizika, kao što su ubrizgavanje upita i generiranje sadržaja koji nije utemeljen. – [Microsoftov crveni tim za AI: izgradnja sigurnije budućnosti AI-ja](https://www.microsoft.com/security/blog/2023/08/07/microsoft-ai-red-team-building-future-of-safer-ai/?WT.mc_id=academic-105485-koreyst)

[![Smjernice i resursi za rad crvenih timova](../../../translated_images/hr/13-AI-red-team.642ed54689d7e8a4.webp?WT.mc_id=academic-105485-koreyst)]()

U nastavku su ključni uvidi koji su oblikovali Microsoftov program crvenog tima za AI.

1. **Širok opseg red teaminga umjetne inteligencije:**
   Red teaming umjetne inteligencije sada obuhvaća i sigurnost i odgovornu umjetnu inteligenciju (RAI) ishode. Tradicionalno se red teaming usredotočivao na sigurnosne aspekte, promatrajući model kao vektor (npr. krađu temeljnog modela). Međutim, sustavi umjetne inteligencije uvode nove sigurnosne ranjivosti (npr. ubrizgavanje upita, trovanje), zbog čega im je potrebna posebna pozornost. Osim sigurnosti, red teaming umjetne inteligencije ispituje i pitanja pravednosti (npr. stereotipiziranje) i štetnog sadržaja (npr. veličanje nasilja). Rano prepoznavanje tih problema omogućuje davanje prioriteta ulaganjima u obranu.
2. **Zlonamjerni i nenamjerni propusti:**
   Red teaming umjetne inteligencije razmatra propuste iz zlonamjerne i nenamjerne perspektive. Primjerice, pri red teamingu novog Binga istražujemo ne samo kako zlonamjerni akteri mogu kompromitirati sustav nego i kako se obični korisnici mogu susresti s problematičnim ili štetnim sadržajem. Za razliku od tradicionalnog red teaminga u području sigurnosti, koji se uglavnom usredotočuje na zlonamjerne aktere, red teaming umjetne inteligencije obuhvaća širi raspon profila korisnika i mogućih propusta.
3. **Dinamična priroda sustava umjetne inteligencije:**
   Aplikacije umjetne inteligencije neprestano se razvijaju. U aplikacijama velikih jezičnih modela razvojni programeri prilagođavaju se promjenjivim zahtjevima. Kontinuirani red teaming osigurava stalnu budnost i prilagodbu rizicima koji se mijenjaju.

Red teaming umjetne inteligencije nije sveobuhvatan pristup i treba ga smatrati komplementarnim postupkom uz dodatne kontrole kao što su [kontrola pristupa temeljena na ulogama (RBAC)](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/role-based-access-control?WT.mc_id=academic-105485-koreyst) te sveobuhvatna rješenja za upravljanje podacima. Svrha mu je nadopuniti sigurnosnu strategiju usmjerenu na primjenu sigurnih i odgovornih rješenja umjetne inteligencije koja uzimaju u obzir privatnost i sigurnost te nastoje svesti na najmanju moguću mjeru pristranost, štetan sadržaj i dezinformacije koji mogu narušiti povjerenje korisnika.

Ovdje je popis dodatne literature koja vam može pomoći da bolje razumijete kako red teaming može pomoći u prepoznavanju i ublažavanju rizika u vašim sustavima umjetne inteligencije:

- [Planiranje red teaminga za velike jezične modele (LLMs) i njihove primjene](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/red-teaming?WT.mc_id=academic-105485-koreyst)
- [Što je mreža za red teaming OpenAI-ja?](https://openai.com/blog/red-teaming-network?WT.mc_id=academic-105485-koreyst)
- [Red teaming umjetne inteligencije – ključna praksa za razvoj sigurnijih i odgovornih rješenja umjetne inteligencije](https://rodtrent.substack.com/p/ai-red-teaming?WT.mc_id=academic-105485-koreyst)
- MITRE [ATLAS (Pejzaž prijetnji umjetnoj inteligenciji)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), baza znanja o taktikama i tehnikama koje protivnici primjenjuju u stvarnim napadima na sustave umjetne inteligencije.

## Provjera znanja

Koji bi pristup bio dobar za očuvanje integriteta podataka i sprječavanje njihove zlouporabe?

1. Uspostavite snažne kontrole pristupa podacima i upravljanja podacima temeljene na ulogama
1. Uvedite i revidirajte označavanje podataka kako biste spriječili pogrešno predstavljanje podataka ili njihovu zlouporabu
1. Osigurajte da vaša infrastruktura umjetne inteligencije podržava filtriranje sadržaja

A:1, Iako su sve tri izvrsne preporuke, dodjela odgovarajućih ovlasti za pristup podacima korisnicima uvelike će pomoći u sprječavanju manipulacije podacima koje upotrebljavaju LLM-ovi i njihova pogrešnog predstavljanja.

## 🚀 Izazov

Pročitajte više o tome kako možete [upravljati osjetljivim informacijama i zaštititi ih](https://learn.microsoft.com/training/paths/purview-protect-govern-ai/?WT.mc_id=academic-105485-koreyst) u doba umjetne inteligencije.

## Odlično obavljeno, nastavite učiti

Nakon što završite ovu lekciju, pogledajte našu [zbirku sadržaja za učenje o generativnoj umjetnoj inteligenciji](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste nastavili produbljivati svoje znanje o generativnoj umjetnoj inteligenciji!

Prijeđite na lekciju 14, u kojoj ćemo razmotriti [životni ciklus aplikacije generativne umjetne inteligencije](../14-the-generative-ai-application-lifecycle/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->