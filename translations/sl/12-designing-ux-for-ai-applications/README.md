# Oblikovanje uporabniške izkušnje za aplikacije UI

[![Oblikovanje uporabniške izkušnje za aplikacije UI](../../../translated_images/sl/12-lesson-banner.c53c3c7c802e8f56.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/VKbCejSICA8?si=MKj7GQYHfXRZyWW6)

> _(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

Uporabniška izkušnja je zelo pomemben vidik razvoja aplikacij. Uporabniki morajo imeti možnost učinkovito uporabljati vašo aplikacijo za opravljanje nalog. Učinkovitost je pomembna, vendar morate aplikacije oblikovati tudi tako, da jih lahko uporabljajo vsi, in jih s tem narediti _dostopne_. To poglavje se bo osredotočilo na to področje, da boste, upajmo, na koncu zasnovali aplikacijo, ki jo ljudje lahko in želijo uporabljati.

## Uvod

Uporabniška izkušnja je način, kako uporabnik komunicira z določenim izdelkom ali storitvijo in ju uporablja, naj gre za sistem, orodje ali zasnovo. Pri razvoju aplikacij umetne inteligence se razvijalci ne osredotočajo le na zagotavljanje učinkovite uporabniške izkušnje, temveč tudi na etičnost. V tej lekciji bomo obravnavali, kako razvijati aplikacije (UI) ki zadovoljujejo potrebe uporabnikov.

Lekcija bo obravnavala naslednja področja:

- Uvod v uporabniško izkušnjo in razumevanje potreb uporabnikov
- Oblikovanje aplikacij UI za zaupanje in preglednost
- Oblikovanje aplikacij UI za sodelovanje in povratne informacije

## Učni cilji

Po tej lekciji boste znali:

- Razumeti, kako razviti aplikacije UI, ki ustrezajo potrebam uporabnikov.
- Oblikovati aplikacije UI, ki spodbujajo zaupanje in sodelovanje.

### Predpogoj

Vzemite si nekaj časa in preberite več o [uporabniški izkušnji in oblikovalskem razmišljanju.](https://learn.microsoft.com/training/modules/ux-design?WT.mc_id=academic-105485-koreyst)

## Uvod v uporabniško izkušnjo in razumevanje potreb uporabnikov

V našem izmišljenem izobraževalnem zagonskem podjetju imamo dve glavni skupini uporabnikov: učitelje in učence. Vsaka od teh skupin ima svoje posebne potrebe. Zasnova, osredotočena na uporabnika, daje prednost uporabniku ter zagotavlja, da so izdelki ustrezni in koristni za tiste, ki jim bodo namenjeni.

Aplikacija bi morala biti **uporabna, zanesljiva, dostopna in prijetna** za zagotavljanje dobre uporabniške izkušnje.

### Uporabnost

Uporabna aplikacija ponuja funkcionalnosti, ki ustrezajo njenemu namenu, na primer avtomatizacijo ocenjevanja ali ustvarjanje kartic za ponavljanje. Aplikacija, ki avtomatizira ocenjevanje, bi morala znati natančno in učinkovito oceniti delo učencev na podlagi vnaprej določenih meril. Podobno bi morala aplikacija za ustvarjanje kartic za ponavljanje na podlagi svojih podatkov ustvarjati ustrezna in raznolika vprašanja.

### Zanesljivost

Zanesljiva aplikacija lahko svojo nalogo opravlja dosledno in brez napak. Vendar umetna inteligenca, tako kot ljudje, ni popolna in lahko dela napake. Aplikacije lahko naletijo na napake ali nepredvidene okoliščine, ki zahtevajo človeško posredovanje ali popravek. Kako obravnavate napake? V zadnjem delu te lekcije bomo obravnavali, kako so sistemi in aplikacije UI zasnovani za sodelovanje in povratne informacije.

### Dostopnost

Dostopna aplikacija omogoča dobro uporabniško izkušnjo tudi uporabnikom z različnimi zmožnostmi, vključno z osebami z invalidnostmi, ter zagotavlja, da nihče ni izključen. Z upoštevanjem smernic in načel dostopnosti postanejo rešitve UI bolj vključujoče, uporabne in koristne za vse uporabnike.

### Prijetnost

Prijetna aplikacija je taka, ki jo je užitek uporabljati. Privlačna uporabniška izkušnja lahko pozitivno vpliva na uporabnika, ga spodbudi, da se vrne k aplikaciji, in poveča prihodke podjetja.

![Slika prikazuje vidike uporabniške izkušnje pri UI](../../../translated_images/sl/uxinai.d5b4ed690f5cefff.webp?WT.mc_id=academic-105485-koreyst)

Vsakega izziva ni mogoče rešiti z UI. UI izboljša uporabniško izkušnjo, na primer z avtomatizacijo ročnih opravil ali prilagajanjem uporabniške izkušnje posamezniku.

## Oblikovanje aplikacij UI za zaupanje in preglednost

Zaupanje je pri oblikovanju aplikacij UI ključnega pomena. Uporabnik, ki zaupa aplikaciji, je prepričan, da bo opravila delo, dosledno zagotavljala rezultate in da bodo ti ustrezali njegovim potrebam. Na tem področju obstajata tveganji nezaupanja in pretiranega zaupanja. Do nezaupanja pride, ko uporabnik sistemu UI zaupa malo ali sploh ne; zaradi tega lahko aplikacijo zavrne. Do pretiranega zaupanja pride, ko uporabnik preceni zmogljivosti sistema UI in mu zato preveč zaupa. Če bi na primer pri avtomatiziranem ocenjevanju prišlo do pretiranega zaupanja, učitelj morda ne bi preveril nekaterih nalog, da bi se prepričal, ali sistem za ocenjevanje deluje pravilno. Posledica bi bile lahko nepoštene ali netočne ocene za učence oziroma zamujene priložnosti za povratne informacije in izboljšave.

Dva načina, kako zaupanje postaviti v samo središče zasnove, sta pojasnljivost in nadzor.

### Pojasnljivost

Kadar UI pomaga pri odločanju, na primer pri posredovanju znanja prihodnjim generacijam, je ključnega pomena, da učitelji in starši razumejo, kako se sprejemajo odločitve UI. To je pojasnljivost – razumevanje, kako aplikacije UI sprejemajo odločitve. Zasnova, ki upošteva pojasnljivost, vključuje dodajanje podrobnosti, ki pojasnjujejo, kako je UI prišla do rezultata. Uporabniki morajo vedeti, da je rezultat ustvarila UI in ne človek. Namesto »Začnite klepetati s svojim tutorjem« na primer recite »Uporabite tutorja z UI, ki se prilagaja vašim potrebam in vam pomaga pri učenju v vašem tempu.«

![Začetna stran aplikacije z jasno ponazoritvijo pojasnljivosti v aplikacijah UI](../../../translated_images/sl/explanability-in-ai.134426a96b498fbf.webp?WT.mc_id=academic-105485-koreyst)

Drug primer je uporaba uporabniških in osebnih podatkov v UI. Uporabnik s profilom učenca ima lahko na primer omejitve, ki izhajajo iz njegovega profila. UI morda ne bo mogla razkriti odgovorov na vprašanja, lahko pa uporabnika usmerja pri razmisleku o tem, kako rešiti težavo.

![UI odgovarja na vprašanja glede na profil uporabnika](../../../translated_images/sl/solving-questions.b7dea1604de0cbd2.webp?WT.mc_id=academic-105485-koreyst)

Še en ključni del pojasnljivosti je poenostavitev razlag. Učenci in učitelji morda niso strokovnjaki za UI, zato morajo biti razlage o tem, kaj aplikacija zmore in česa ne, poenostavljene in lahko razumljive.

![Poenostavljene razlage zmogljivosti UI](../../../translated_images/sl/simplified-explanations.4679508a406c3621.webp?WT.mc_id=academic-105485-koreyst)

### Nadzor

Generativna UI omogoča sodelovanje med UI in uporabnikom; uporabnik lahko na primer prilagodi pozive, da dobi različne rezultate. Poleg tega bi morali uporabniki po ustvarjanju rezultata imeti možnost, da ga spremenijo, s čimer pridobijo občutek nadzora. Pri uporabi Microsoft Copilota (prej Bing Chat)lahko poziv prilagodite glede na obliko, ton in dolžino. Poleg tega lahko spremenite svoj poziv in prilagodite rezultat, kot je prikazano spodaj:

![Rezultati iskanja Bing z možnostmi za spreminjanje poziva in rezultata](../../../translated_images/sl/bing1.293ae8527dbe2789.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

Druga funkcija Microsoft Copilota, ki uporabniku omogoča nadzor nad aplikacijo, je možnost, da dovoli ali zavrne uporabo podatkov, ki jih uporablja UI. Učenec bi na primer pri šolski aplikaciji morda želel uporabiti svoje zapiske in gradiva učiteljev za ponavljanje.

![Rezultati iskanja Bing z možnostmi za spreminjanje poziva in rezultata](../../../translated_images/sl/bing2.309f4845528a88c2.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

> Pri oblikovanju aplikacij UI je ključnega pomena premišljena zasnova, ki uporabnikom preprečuje pretirano zaupanje in ustvarjanje nerealnih pričakovanj glede zmogljivosti aplikacije. To lahko dosežemo tako, da med pozive in rezultate vnesemo določeno trenje. Uporabnika opomnimo, da gre za UI in ne za sočloveka.

## Oblikovanje aplikacij UI za sodelovanje in povratne informacije

Kot smo že omenili, generativna UI omogoča sodelovanje med uporabnikom in UI. Večina interakcij poteka tako, da uporabnik vnese poziv, UI pa ustvari rezultat. Kaj pa, če je rezultat napačen? Kako aplikacija obravnava morebitne napake? Ali UI za napako krivi uporabnika ali si vzame čas in jo pojasni?

Aplikacije UI bi morale biti zasnovane tako, da sprejemajo in podajajo povratne informacije. To ne pomaga le izboljšati sistema UI, temveč tudi krepi zaupanje uporabnikov. Zasnova bi morala vključevati povratno zanko; primer je preprost gumb za pozitivno ali negativno oceno rezultata.

To lahko obravnavamo tudi tako, da jasno sporočimo zmogljivosti in omejitve sistema. Če uporabnik naredi napako in zahteva nekaj, kar presega zmogljivosti UI, bi moral obstajati tudi način za obravnavo tega, kot je prikazano spodaj.

![Podajanje povratnih informacij in obravnavanje napak](../../../translated_images/sl/feedback-loops.7955c134429a9466.webp?WT.mc_id=academic-105485-koreyst)

Sistemske napake so pri aplikacijah pogoste. Uporabnik bo morda potreboval pomoč pri informacijah zunaj področja delovanja UI ali pa bo aplikacija omejevala število vprašanj/ali predmetov, za katere lahko uporabnik ustvari povzetke. Aplikacija UI, usposobljena na podatkih o omejenem številu predmetov, na primer zgodovini in matematiki, morda ne bo znala odgovoriti na vprašanja o geografiji. Da bi to preprečili, se lahko sistem UI odzove na primer tako: »Žal je bil naš izdelek usposobljen na podatkih iz naslednjih predmetov: … Na vaše vprašanje ne morem odgovoriti.«

Aplikacije UI niso popolne, zato bodo delale napake. Pri oblikovanju aplikacij poskrbite, da bodo uporabniki lahko podali povratne informacije in da bodo napake obravnavane na preprost in razumljiv način.

## Naloga

Vzemite katero koli aplikacijo UI, ki ste jo doslej ustvarili, in razmislite o uvedbi naslednjih korakov:

- **Prijetnost:** Razmislite, kako lahko svojo aplikacijo naredite prijetnejšo. Ali povsod dodajate razlage? Ali spodbujate uporabnike k raziskovanju? Kako oblikujete sporočila o napakah?

- **Uporabnost:** Izdelava spletne aplikacije: poskrbite, da bo po njej mogoče krmariti z miško in tipkovnico.

- **Zaupanje in preglednost:** Ne zaupajte v celoti UI in njenim rezultatom; razmislite, kako bi v postopek vključili človeka, ki bi preveril rezultat. Razmislite tudi o drugih načinih za vzpostavitev zaupanja in preglednosti ter jih uvedite.

- **Nadzor:** Uporabniku omogočite nadzor nad podatki, ki jih posreduje aplikaciji. V aplikaciji UI uvedite možnost, da uporabnik dovoli ali zavrne zbiranje podatkov.

<!-- ## [Post-lecture quiz](../../../12-designing-ux-for-ai-applications/quiz-url) -->

## Nadaljujte z učenjem!

Po zaključku te lekcije si oglejte našo zbirko [gradiv za učenje o generativni UI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še naprej poglabljajte svoje znanje o generativni UI!

Pojdite na 13. lekcijo, kjer si bomo ogledali, kako [zavarovati aplikacije UI](../13-securing-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->