# Izdelava klepetalnih aplikacij z generativno umetno inteligenco

[![Izdelava klepetalnih aplikacij z generativno umetno inteligenco](../../../translated_images/sl/07-lesson-banner.a279b937f2843833.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/R9V0ZY1BEQo?si=IHuU-fS9YWT8s4sA)

> _(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

Zdaj, ko smo videli, kako lahko izdelamo aplikacije za generiranje besedila, si oglejmo klepetalne aplikacije.

Klepetalne aplikacije so postale del našega vsakdanjega življenja in ponujajo več kot le način za neformalen pogovor. So sestavni del storitev za stranke, tehnične podpore in celo naprednih svetovalnih sistemov. Verjetno ste pred kratkim že dobili pomoč od klepetalne aplikacije. Z vključevanjem naprednejših tehnologij, kot je generativna umetna inteligenca, v te platforme se povečuje njihova kompleksnost, s tem pa tudi izzivi.

Odgovoriti moramo na nekaj vprašanj:

- **Izdelava aplikacije**. Kako lahko učinkovito izdelamo in nemoteno vključimo te aplikacije z umetno inteligenco za posebne primere uporabe?
- **Spremljanje**. Kako lahko po uvedbi spremljamo aplikacije in zagotovimo, da delujejo na najvišji ravni kakovosti, tako glede funkcionalnosti kot skladnosti z [šestimi načeli odgovorne umetne inteligence](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst)?

Ko vstopamo v obdobje, ki ga zaznamujeta avtomatizacija in nemoteno sodelovanje med človekom in strojem, postaja razumevanje, kako generativna umetna inteligenca spreminja obseg, globino in prilagodljivost klepetalnih aplikacij, bistvenega pomena. V tej lekciji bomo preučili arhitekturne vidike, ki podpirajo te zapletene sisteme, raziskali metode za njihovo prilagajanje nalogam za določena področja ter ocenili metrike in vidike, pomembne za zagotavljanje odgovorne uporabe umetne inteligence.

## Uvod

V tej lekciji bomo obravnavali:

- Tehnike za učinkovito izdelavo in vključevanje klepetalnih aplikacij.
- Kako prilagoditi aplikacije in jih dodatno učiti.
- Strategije in vidike za učinkovito spremljanje klepetalnih aplikacij.

## Cilji učenja

Ob koncu te lekcije boste znali:

- Opisati vidike izdelave klepetalnih aplikacij in njihovega vključevanja v obstoječe sisteme.
- Prilagoditi klepetalne aplikacije za specifične primere uporabe.
- Prepoznati ključne metrike in vidike za učinkovito spremljanje in ohranjanje kakovosti klepetalnih aplikacij z umetno inteligenco.
- Zagotoviti odgovorno uporabo umetne inteligence v klepetalnih aplikacijah.

## Vključevanje generativne umetne inteligence v klepetalne aplikacije

Izboljševanje klepetalnih aplikacij z generativno umetno inteligenco ne pomeni le, da jih naredimo pametnejše; gre za optimizacijo njihove arhitekture, zmogljivosti in uporabniškega vmesnika, da bi zagotovili kakovostno uporabniško izkušnjo. To vključuje raziskovanje arhitekturnih temeljev, integracij API-jev in vidikov uporabniškega vmesnika. Namen tega razdelka je ponuditi celovit načrt za krmarjenje po teh zapletenih področjih, ne glede na to, ali jih vključujete v obstoječe sisteme ali gradite kot samostojne platforme.

Ob koncu tega razdelka boste pridobili potrebno znanje za učinkovito izdelavo in vključevanje klepetalnih aplikacij.

### Klepetalni robot ali klepetalna aplikacija?

Preden se lotimo izdelave klepetalnih aplikacij, primerjajmo »klepetalne robote« z »aplikacijami za klepet z umetno inteligenco«, ki imajo različne vloge in funkcije. Glavni namen klepetalnega robota je avtomatizirati določena pogovorna opravila, kot sta odgovarjanje na pogosto zastavljena vprašanja ali sledenje paketu. Običajno ga upravlja logika, ki temelji na pravilih, ali zapleteni algoritmi umetne inteligence. Nasprotno pa je aplikacija za klepet z umetno inteligenco precej širše okolje, zasnovano za omogočanje različnih oblik digitalne komunikacije, kot so besedilni, glasovni in video klepeti med uporabniki. Njena značilnost je vključitev modela generativne umetne inteligence, ki posnema niansirane pogovore, podobne človeškim, in ustvarja odgovore na podlagi najrazličnejših vhodnih podatkov in kontekstnih namigov. Aplikacija za klepet z generativno umetno inteligenco lahko sodeluje v odprtih razpravah, se prilagaja spreminjajočemu se pogovornemu kontekstu in celo ustvarja ustvarjalne ali zapletene dialoge.

Spodnja tabela prikazuje ključne razlike in podobnosti, da bi lažje razumeli njihove edinstvene vloge v digitalni komunikaciji.

| Klepetalni robot                               | Klepetalna aplikacija z generativno umetno inteligenco |
| ------------------------------------- | -------------------------------------- |
| Osredotočen na naloge in temelji na pravilih           | Upošteva kontekst                          |
| Pogosto je vključen v večje sisteme  | Lahko vključuje enega ali več klepetalnih robotov      |
| Omejen na programirane funkcije       | Vključuje modele generativne umetne inteligence      |
| Specializirane in strukturirane interakcije | Zmožnost odprtih razprav     |

### Uporaba vnaprej izdelanih funkcij z SDK-ji in API-ji

Pri izdelavi klepetalne aplikacije je dobro najprej preveriti, kaj je že na voljo. Uporaba SDK-jev in API-jev za izdelavo klepetalnih aplikacij je koristna strategija iz več razlogov. Z vključitvijo dobro dokumentiranih SDK-jev in API-jev boste svojo aplikacijo strateško pripravili na dolgoročni uspeh ter naslovili pomisleke glede razširljivosti in vzdrževanja.

- **Pospešijo razvojni proces in zmanjšajo obremenitve**: Če se namesto drage izdelave funkcij od začetka zanesete na vnaprej pripravljene funkcije, se lahko osredotočite na druge vidike aplikacije, ki se vam zdijo pomembnejši, na primer na poslovno logiko.
- **Boljša zmogljivost**: Ko funkcionalnost izdelujete od začetka, se boste prej ali slej vprašali: »Kako se bo ta rešitev razširjala? Ali lahko aplikacija prenese nenaden porast števila uporabnikov?« Dobro vzdrževani SDK-ji in API-ji pogosto že vključujejo rešitve za te izzive.
- **Enostavnejše vzdrževanje**: Posodobitve in izboljšave je lažje upravljati, saj pri večini API-jev in SDK-jev zadošča posodobitev knjižnice, ko izide novejša različica.
- **Dostop do najsodobnejše tehnologije**: Z uporabo modelov, ki so bili dodatno učeni in usposobljeni na obsežnih naborih podatkov, svoji aplikaciji zagotovite zmožnosti obdelave naravnega jezika.

Za dostop do funkcionalnosti SDK-ja ali API-ja je običajno treba pridobiti dovoljenje za uporabo ponujenih storitev, kar pogosto poteka z uporabo edinstvenega ključa ali žetona za preverjanje pristnosti. Oglejmo si, kako to deluje, z uporabo knjižnice OpenAI Python. Preizkusite jo lahko tudi sami v naslednjem [zvezku za OpenAI](./python/oai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) ali [zvezku za Azure OpenAI Services](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreys) za to lekcijo.

```python
import os
from openai import OpenAI

API_KEY = os.getenv("OPENAI_API_KEY","")

client = OpenAI(
    api_key=API_KEY
    )

response = client.responses.create(model="gpt-6-luna", input="Suggest two titles for an instructional lesson on chat applications for generative AI.", store=False)
print(response.output_text)
```

Zgornji primer za izpolnitev poziva uporablja model GPT-5 mini z API-jem Responses, vendar bodite pozorni, da je ključ API nastavljen pred tem. Če ključa ne bi nastavili, bi prejeli napako.

## Uporabniška izkušnja (UX)

Za klepetalne aplikacije veljajo splošna načela UX, vendar je zaradi vključenih komponent strojnega učenja pomembnih še nekaj dodatnih vidikov.

- **Mehanizem za razreševanje dvoumnosti**: Modeli generativne umetne inteligence včasih ustvarijo dvoumne odgovore. Uporabna je lahko funkcija, ki uporabnikom omogoča, da prosijo za pojasnilo, če naletijo na takšno težavo.
- **Ohranjanje konteksta**: Napredni modeli generativne umetne inteligence si lahko zapomnijo kontekst pogovora, kar je lahko pomembno za uporabniško izkušnjo. Če uporabnikom omogočite nadzor nad kontekstom in njegovo upravljanje, se uporabniška izkušnja izboljša, vendar se s tem poveča tveganje, da se ohranijo občutljivi podatki o uporabnikih. Razmislek o tem, kako dolgo se ti podatki hranijo, na primer z uvedbo pravilnika o hrambi, lahko uravnoteži potrebo po kontekstu in zasebnost.
- **Prilagajanje uporabniku**: Modeli umetne inteligence se lahko učijo in prilagajajo ter tako uporabnikom ponudijo prilagojeno izkušnjo. Prilagajanje uporabniške izkušnje s funkcijami, kot so uporabniški profili, uporabniku ne daje le občutka, da ga razumemo, temveč mu pomaga tudi pri iskanju konkretnih odgovorov ter ustvarja učinkovitejšo in prijetnejšo interakcijo.

Primer personalizacije so nastavitve »Navodila po meri« v OpenAI ChatGPT. Omogočajo vam, da navedete informacije o sebi, ki so lahko pomemben kontekst za vaše pozive. Tukaj je primer navodil po meri.

![Nastavitve navodil po meri v ChatGPT](../../../translated_images/sl/custom-instructions.b96f59aa69356fcf.webp?WT.mc_id=academic-105485-koreyst)

Ta »profil« usmeri ChatGPT, da pripravi učni načrt o povezanih seznamih. Upoštevajte, da ChatGPT upošteva možnost, da si uporabnica glede na svoje izkušnje želi podrobnejši učni načrt.

![Poziv v ChatGPT za pripravo učnega načrta o povezanih seznamih](../../../translated_images/sl/lesson-plan-prompt.cc47c488cf1343df.webp?WT.mc_id=academic-105485-koreyst)

### Microsoftov okvir sistemskih sporočil za velike jezikovne modele

[Microsoft je pripravil smernice](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/system-message#define-the-models-output-format?WT.mc_id=academic-105485-koreyst) za pisanje učinkovitih sistemskih sporočil za ustvarjanje odgovorov iz LLM-jev, razdeljene na štiri področja:

1. Opredelitev, komu je model namenjen, ter njegovih zmogljivosti in omejitev.
2. Opredelitev izhodnega formata modela.
3. Navedba konkretnih primerov, ki ponazarjajo pričakovano vedenje modela.
4. Dodajanje dodatnih varoval za vedenje.

### Dostopnost

Ne glede na to, ali ima uporabnik okvaro vida, sluha, gibanja ali kognitivnih sposobnosti, mora biti dobro zasnovana klepetalna aplikacija dostopna vsem. Spodnji seznam prikazuje konkretne funkcije za izboljšanje dostopnosti za uporabnike z različnimi oviranostmi.

- **Funkcije za slabovidne uporabnike**: Visokokontrastne teme in prilagodljiva velikost besedila, združljivost z bralniki zaslona.
- **Funkcije za uporabnike z okvaro sluha**: Funkcije pretvorbe besedila v govor in govora v besedilo, vizualni namigi za zvočna obvestila.
- **Funkcije za uporabnike z gibalnimi ovirami**: Podpora za krmarjenje s tipkovnico, glasovni ukazi.
- **Funkcije za uporabnike s kognitivnimi ovirami**: Možnost uporabe poenostavljenega jezika.

## Prilagajanje in dodatno učenje jezikovnih modelov za posamezna področja

Predstavljajte si klepetalno aplikacijo, ki razume žargon vašega podjetja in predvidi vprašanja, ki jih uporabniki običajno zastavljajo. Omeniti velja nekaj pristopov:

- **Uporaba modelov DSL**. DSL je kratica za domensko specifični jezik. Uporabite lahko tako imenovani model DSL, ki je bil naučen na določenem področju, da bi razumel njegove koncepte in primere uporabe.
- **Uporaba dodatnega učenja**. Dodatno učenje je postopek nadaljnjega usposabljanja modela z določenimi podatki.

## Prilagajanje: uporaba DSL-ja

Uporaba domenskih jezikovnih modelov (Modeli DSL) lahko povečajo vključenost uporabnikov s specializiranimi interakcijami, ki upoštevajo kontekst. Gre za model, ki je naučen ali dodatno učen tako, da razume in ustvarja besedilo, povezano z določenim področjem, panogo ali temo. Možnosti uporabe modela DSL segajo od učenja modela od začetka do uporabe že obstoječih modelov prek SDK-jev in API-jev. Druga možnost je dodatno učenje, pri katerem vzamemo obstoječi vnaprej naučeni model in ga prilagodimo za določeno področje.

## Prilagajanje: dodatno učenje

O dodatnem učenju pogosto razmišljamo, kadar vnaprej naučeni model ni dovolj učinkovit na specializiranem področju ali pri določeni nalogi.

Medicinska vprašanja so na primer zapletena in zahtevajo veliko konteksta. Ko zdravstveni delavec postavi diagnozo, jo utemelji na različnih dejavnikih, kot so življenjski slog ali že obstoječa zdravstvena stanja, pri preverjanju diagnoze pa se lahko opre celo na nedavno objavljene medicinske revije. V tako niansiranih primerih splošnonamenska aplikacija za klepet z umetno inteligenco ne more biti zanesljiv vir.

### Scenarij: medicinska aplikacija

Predstavljajte si klepetalno aplikacijo, zasnovano za pomoč zdravstvenim delavcem, ki jim zagotavlja hiter dostop do smernic za zdravljenje, informacij o medsebojnem delovanju zdravil ali izsledkov nedavnih raziskav.

Splošnonamenski model bi lahko zadostoval za odgovarjanje na osnovna medicinska vprašanja ali podajanje splošnih nasvetov, vendar bi se lahko težje spoprijel z naslednjim:

- **Zelo specifični ali zapleteni primeri**. Nevrolog bi lahko aplikacijo na primer vprašal: »Katere so trenutno najboljše prakse za obravnavo epilepsije pri otrocih, odporne na zdravila?«
- **Pomanjkanje najnovejših dognanj**. Splošnonamenski model bi morda težko podal aktualen odgovor, ki bi upošteval najnovejša dognanja s področja nevrologije in farmakologije.

V takšnih primerih lahko dodatno učenje modela s specializiranim medicinskim naborom podatkov znatno izboljša njegovo zmožnost natančnejše in zanesljivejše obravnave teh zapletenih medicinskih vprašanj. Za to je potreben dostop do velikega in ustreznega nabora podatkov, ki odraža izzive in vprašanja, značilna za področje, na katera je treba odgovoriti.

## Vidiki za zagotavljanje kakovostne izkušnje klepeta z umetno inteligenco

Ta razdelek opisuje merila za »kakovostne« klepetalne aplikacije, ki vključujejo zbiranje uporabnih metrik in upoštevanje okvira za odgovorno uporabo tehnologije umetne inteligence.

### Ključne metrike

Za ohranjanje visoke kakovosti delovanja aplikacije je bistveno spremljanje ključnih metrik in upoštevanje pomembnih vidikov. Te meritve ne zagotavljajo le pravilnega delovanja aplikacije, temveč ocenjujejo tudi kakovost modela umetne inteligence in uporabniško izkušnjo. Spodaj je seznam osnovnih metrik, metrik umetne inteligence in metrik uporabniške izkušnje, ki jih je treba upoštevati.

| Metrika                        | Opredelitev                                                                                                             | Vidiki za razvijalca klepeta                                         |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| **Čas delovanja**                    | Meri čas, ko aplikacija deluje in je dostopna uporabnikom.                                              | Kako boste skrajšali čas nedelovanja?                                           |
| **Odzivni čas**             | Čas, ki ga aplikacija potrebuje za odgovor na uporabnikovo poizvedbo.                                                          | Kako lahko optimizirate obdelavo poizvedb in tako izboljšate odzivni čas?           |
| **Natančnost**                 | Delež pravilno napovedanih pozitivnih primerov glede na skupno število vseh napovedanih pozitivnih primerov                                     | Kako boste preverili natančnost svojega modela?                        |
| **Odzivnost (Občutljivost)**      | Delež pravilno napovedanih pozitivnih primerov glede na dejansko število pozitivnih primerov                                               | Kako boste merili in izboljšali odzivnost?                                  |
| **Ocena F1**                  | Harmonično povprečje natančnosti in odzivnosti, ki uravnoteži kompromis med njima.                                   | Kakšna je vaša ciljna ocena F1? Kako boste uravnotežili natančnost in odzivnost?  |
| **Perpleksnost**                | Meri, kako dobro se porazdelitev verjetnosti, ki jo napove model, ujema z dejansko porazdelitvijo podatkov. | Kako boste zmanjšali perpleksnost?                                         |
| **Metrike zadovoljstva uporabnikov** | Merijo, kako uporabnik dojema aplikacijo. Pogosto jih zbiramo z anketami.                                     | Kako pogosto boste zbirali povratne informacije uporabnikov? Kako se boste na njihovi podlagi prilagajali? |
| **Stopnja napak**                | Delež primerov, v katerih model napačno razume vhodne podatke ali ustvari napačen izhod.                                                 | Katere strategije boste uporabili za zmanjšanje stopnje napak?               |
| **Cikli ponovnega učenja**         | Pogostost posodabljanja modela, da se vključijo novi podatki in spoznanja.                                    | Kako pogosto boste model ponovno učili? Kaj sproži cikel ponovnega učenja?   |
| **Zaznavanje anomalij**         | Orodja in tehnike za prepoznavanje neobičajnih vzorcev, ki odstopajo od pričakovanega vedenja.                        | Kako se boste odzvali na anomalije?                                        |

### Uvajanje odgovornih praks umetne inteligence v klepetalne aplikacije

Microsoftov pristop k odgovorni umetni inteligenci opredeljuje šest načel, ki bi morala usmerjati razvoj in uporabo umetne inteligence. Spodaj so navedena načela, njihove opredelitve ter vidiki, ki jih mora upoštevati razvijalec klepeta, in razlogi, zakaj jih je treba jemati resno.

| Načela             | Microsoftova opredelitev                                | Vidiki za razvijalca klepeta                                      | Zakaj je to pomembno                                                                     |
| ---------------------- | ----------------------------------------------------- | ---------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| Pravičnost               | Sistemi umetne inteligence bi morali vse ljudi obravnavati pravično.            | Poskrbite, da aplikacija za klepet ne bo diskriminirala na podlagi uporabniških podatkov.  | Za krepitev zaupanja in vključujočnosti med uporabniki ter preprečevanje pravnih posledic.                |
| Zanesljivost in varnost | Sistemi umetne inteligence bi morali delovati zanesljivo in varno.        | Izvajajte preizkušanje in uvedite varovalne mehanizme, da zmanjšate število napak in tveganj.         | Zagotavlja zadovoljstvo uporabnikov in preprečuje morebitno škodo.                                 |
| Zasebnost in varnost   | Sistemi umetne inteligence bi morali biti varni in spoštovati zasebnost.      | Uvedite močno šifriranje in ukrepe za varstvo podatkov.              | Za zaščito občutljivih uporabniških podatkov in zagotavljanje skladnosti z zakoni o zasebnosti.                         |
| Vključujočnost          | Sistemi umetne inteligence bi morali opolnomočiti vse in spodbujati sodelovanje ljudi. | Oblikujte uporabniški vmesnik/ter uporabniško izkušnjo, ki je dostopna in preprosta za uporabo različnim skupinam ljudi. | Zagotavlja, da lahko aplikacijo učinkovito uporablja širši krog ljudi.                   |
| Preglednost           | Sistemi umetne inteligence bi morali biti razumljivi.                  | Zagotovite jasno dokumentacijo in utemeljitve odgovorov umetne inteligence.            | Uporabniki bodo sistemu verjetneje zaupali, če bodo razumeli, kako se sprejemajo odločitve. |
| Odgovornost         | Ljudje bi morali prevzeti odgovornost za sisteme umetne inteligence.          | Vzpostavite jasen postopek za preverjanje in izboljševanje odločitev umetne inteligence.     | Omogoča nenehne izboljšave in uvedbo popravnih ukrepov v primeru napak.               |

## Naloga

Oglejte si [nalogo](../../../07-building-chat-applications/python?WT.mc_id=academic-105485-koreyst). Popeljala vas bo skozi vrsto vaj, od izvedbe prvih pozivov za klepet do razvrščanja in povzemanja besedil ter še več. Upoštevajte, da so naloge na voljo v različnih programskih jezikih!

## Odlično delo! Nadaljujte pot

Po zaključku te lekcije si oglejte našo [zbirko učnih vsebin o generativni umetni inteligenci](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še nadgradite svoje znanje o generativni umetni inteligenci!

Obiščite lekcijo 8 in si oglejte, kako lahko začnete [izdelovati iskalne aplikacije](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->