# Izdelava aplikacij z umetno inteligenco in malo kode

[![Izdelava aplikacij z umetno inteligenco in malo kode](../../../translated_images/sl/10-lesson-banner.a01ac8fe3fd86310.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/1vzq3Nd8GBA?si=h6LHWJXdmqf6mhDg)

> _(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

## Uvod

Zdaj, ko smo se naučili izdelovati aplikacije za ustvarjanje slik, se pogovorimo o razvoju z malo kode. Generativno umetno inteligenco lahko uporabimo na različnih področjih, tudi pri razvoju z malo kode. Toda kaj je razvoj z malo kode in kako mu lahko dodamo umetno inteligenco?

Izdelava aplikacij in rešitev je z uporabo platform za razvoj z malo kode postala lažja tako za tradicionalne razvijalce kot za osebe brez znanja programiranja. Platforme za razvoj z malo kode omogočajo izdelavo aplikacij in rešitev z malo kode ali celo brez nje. To dosežejo z zagotavljanjem vizualnega razvojnega okolja, ki omogoča, da komponente povlečete in spustite ter tako izdelate aplikacije in rešitve. Tako lahko aplikacije in rešitve izdelate hitreje in z manj sredstvi. V tej lekciji si bomo podrobno ogledali, kako uporabljati razvoj z malo kode in kako ga z uporabo Power Platform izboljšati z umetno inteligenco.

Power Platform organizacijam omogoča, da svoje ekipe opolnomočijo za izdelavo lastnih rešitev v intuitivnem okolju z malo kode ali brez nje. To okolje poenostavi postopek izdelave rešitev. S platformo Power Platform lahko rešitve izdelate v nekaj dneh ali tednih namesto v nekaj mesecih ali letih. Power Platform sestavlja pet ključnih izdelkov: Power Apps, Power Automate, Power BI, Power Pages in Copilot Studio.

Ta lekcija obravnava:

- Uvod v generativno umetno inteligenco v platformi Power Platform
- Uvod v Copilot in njegova uporaba
- Uporaba generativne umetne inteligence za izdelavo aplikacij in tokov v platformi Power Platform
- Razumevanje modelov umetne inteligence v platformi Power Platform z AI Builder
- Izdelava inteligentnih agentov z Microsoft Copilot Studio

## Cilji učenja

Ob koncu te lekcije boste znali:

- razumeti, kako deluje Copilot v platformi Power Platform.

- izdelati aplikacijo za spremljanje študentskih nalog za naše izobraževalno zagonsko podjetje.

- izdelati tok za obdelavo računov, ki z umetno inteligenco pridobiva podatke iz računov.

- uporabljati najboljše prakse pri modelu umetne inteligence Create Text with GPT.

- razumeti, kaj je Microsoft Copilot Studio in kako z njim izdelati inteligentne agente.

Orodja in tehnologije, ki jih boste uporabljali v tej lekciji, so:

- **Power Apps**, za aplikacijo za spremljanje študentskih nalog, ki ponuja razvojno okolje z malo kode za izdelavo aplikacij za sledenje podatkom, njihovo upravljanje in interakcijo z njimi.

- **Dataverse**, za shranjevanje podatkov aplikacije za spremljanje študentskih nalog; Dataverse zagotavlja podatkovno platformo z malo kode za shranjevanje podatkov aplikacije.

- **Power Automate**, za tok za obdelavo računov, pri katerem boste imeli na voljo razvojno okolje z malo kode za izdelavo potekov dela, ki avtomatizirajo obdelavo računov.

- **AI Builder**, za model umetne inteligence za obdelavo računov, pri katerem boste za obdelavo računov našega zagonskega podjetja uporabljali vnaprej pripravljene modele umetne inteligence.

## Generativna umetna inteligenca v platformi Power Platform

Izboljševanje razvoja z malo kode in izdelave aplikacij z generativno umetno inteligenco je eno od ključnih področij platforme Power Platform. Cilj je vsem omogočiti izdelavo aplikacij, spletnih mest in nadzornih plošč, ki jih poganja umetna inteligenca, ter avtomatizacijo procesov z umetno inteligenco, _ne da bi potrebovali strokovno znanje s področja podatkovne znanosti_. Ta cilj dosežemo z vključitvijo generativne umetne inteligence v izkušnjo razvoja z malo kode v platformi Power Platform v obliki funkcij Copilot in AI Builder.

### Kako to deluje?

Copilot je pomočnik z umetno inteligenco, ki vam omogoča izdelavo rešitev Power Platform tako, da svoje zahteve opišete v več pogovornih korakih z naravnim jezikom. Pomočniku z umetno inteligenco lahko na primer poveste, katera polja bo uporabljala vaša aplikacija, nato pa bo ustvaril aplikacijo in njen temeljni podatkovni model. Lahko pa določite, kako naj bo nastavljen tok v storitvi Power Automate.

Funkcije, ki jih poganja Copilot, lahko uporabite v zaslonih aplikacije, da uporabnikom omogočite odkrivanje vpogledov s pogovorno interakcijo.

AI Builder je zmogljivost umetne inteligence z malo kode, ki je na voljo v platformi Power Platform in vam omogoča uporabo modelov umetne inteligence za avtomatizacijo procesov ter napovedovanje rezultatov. Z AI Builder lahko umetno inteligenco vključite v aplikacije in tokove, povezane s podatki v Dataverse ali različnih virih podatkov v oblaku, kot so SharePoint, OneDrive ali Azure.

Copilot je na voljo v vseh izdelkih platforme Power Platform: Power Apps, Power Automate, Power BI, Power Pages in Copilot Studio (prej Power Virtual Agents). AI Builder je na voljo v storitvah Power Apps in Power Automate. V tej lekciji se bomo osredotočili na uporabo funkcij Copilot in AI Builder v storitvah Power Apps in Power Automate za izdelavo rešitve za naše izobraževalno zagonsko podjetje.

### Copilot v storitvi Power Apps

Storitev Power Apps je del platforme Power Platform in ponuja razvojno okolje z malo kode za izdelavo aplikacij za sledenje podatkom, njihovo upravljanje in interakcijo z njimi. Gre za zbirko storitev za razvoj aplikacij s prilagodljivo podatkovno platformo in možnostjo povezovanja s storitvami v oblaku ter podatki v krajevnem okolju. S storitvijo Power Apps lahko izdelujete aplikacije, ki delujejo v brskalnikih, tabličnih računalnikih in telefonih ter jih lahko delite s sodelavci. Power Apps uporabnikom olajša uvod v razvoj aplikacij s preprostim vmesnikom, tako da lahko poslovne aplikacije po meri izdelajo vsi poslovni uporabniki in profesionalni razvijalci. Izkušnjo razvoja aplikacij izboljšuje tudi generativna umetna inteligenca prek funkcije Copilot.

Pomočnik Copilot z umetno inteligenco v storitvi Power Apps vam omogoča, da opišete, kakšno aplikacijo potrebujete in katere podatke želite spremljati, zbirati ali prikazovati. Copilot na podlagi vašega opisa ustvari odzivno aplikacijo Canvas. Nato lahko aplikacijo prilagodite svojim potrebam. Copilot z umetno inteligenco ustvari in predlaga tudi tabelo Dataverse s polji, potrebnimi za shranjevanje podatkov, ki jih želite spremljati, ter z nekaj vzorčnimi podatki. V tej lekciji si bomo pozneje ogledali, kaj je Dataverse in kako ga lahko uporabljate v storitvi Power Apps. Tabelo lahko nato prilagodite svojim potrebam s pomočjo pomočnika Copilot z umetno inteligenco in pogovornimi koraki. Ta funkcija je takoj na voljo na začetnem zaslonu storitve Power Apps.

### Copilot v storitvi Power Automate

Storitev Power Automate je del platforme Power Platform in uporabnikom omogoča ustvarjanje avtomatiziranih potekov dela med aplikacijami in storitvami. Pomaga avtomatizirati ponavljajoče se poslovne procese, kot so komunikacija, zbiranje podatkov in odobravanje odločitev. Njen preprost vmesnik uporabnikom vseh ravni tehničnega znanja omogoča (od začetnikov do izkušenih razvijalcev) avtomatizacijo delovnih opravil. Izkušnjo razvoja potekov dela izboljšuje tudi generativna umetna inteligenca prek funkcije Copilot.

Pomočnik Copilot z umetno inteligenco v storitvi Power Automate vam omogoča, da opišete, kakšen tok potrebujete in katera dejanja želite, da tok izvede. Copilot na podlagi vašega opisa ustvari tok. Nato ga lahko prilagodite svojim potrebam. Copilot z umetno inteligenco ustvari in predlaga tudi dejanja, potrebna za izvedbo opravila, ki ga želite avtomatizirati. V tej lekciji si bomo pozneje ogledali, kaj so tokovi in kako jih lahko uporabljate v storitvi Power Automate. Dejanja lahko nato prilagodite svojim potrebam s pomočjo pomočnika Copilot z umetno inteligenco in pogovornimi koraki. Ta funkcija je takoj na voljo na začetnem zaslonu storitve Power Automate.

## Izdelava inteligentnih agentov z Microsoft Copilot Studio

[Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/fundamentals-what-is-copilot-studio?WT.mc_id=academic-105485-koreyst) (prej Power Virtual Agents) je nizkokodna rešitev platforme Power Platform za izdelavo **agentov z umetno inteligenco** — pogovornih pomočnikov Copilot, ki lahko odgovarjajo na vprašanja, izvajajo dejanja in avtomatizirajo opravila v imenu vaših uporabnikov. Tako kot v drugih delih platforme Power Platform tudi te agente izdelujete v vizualnem okolju, ki daje prednost naravnemu jeziku: opišete, kaj naj agent počne, Copilot Studio pa pomaga pripraviti njegova navodila, znanje in dejanja.

Za naše izobraževalno zagonsko podjetje bi lahko izdelali agenta, ki odgovarja na vprašanja študentov o tečajih, preverja roke za oddajo nalog in celo pošilja e-pošto predavatelju — vse to brez pisanja kode.

Copilot Studio je zmogljiv zaradi nekaterih najnovejših funkcij:

- **Generativni odgovori na podlagi vaših virov znanja**. Namesto da bi ročno ustvarili vsak pogovor, lahko povežete **vire znanja** — javna spletna mesta, SharePoint, OneDrive, Dataverse, naložene datoteke ali poslovne podatke prek povezovalnikov — agent pa na njihovi podlagi ustvari utemeljene odgovore.

- **Generativno usmerjanje**. Namesto da bi se zanašal na toga sprožilna besedila, agent z umetno inteligenco razume zahtevo in dinamično odloča, katere vire znanja, teme in dejanja združiti za njeno izpolnitev, tudi tako, da poveže več korakov.

- **Dejanja in povezovalniki**. Agenti lahko *izvajajo* dejanja, ne le klepetajo. Agentu lahko omogočite izvajanje dejanj, podprtih z več kot 1.500 vnaprej pripravljenimi povezovalniki Power Platform, tokovi Power Automate, API-ji REST po meri, pozivi ali strežniki **Model Context Protocol (MCP)** .

- **Avtonomni agenti**. Agenti niso omejeni na odgovarjanje v oknu za klepet. Izdelate lahko **avtonomne agente** ki se sprožijo ob dogodkih — na primer ob prejemu novega e-poštnega sporočila, ustvarjanju novega zapisa v Dataverse ali nalaganju datoteke — in nato v ozadju izvedejo opravilo.

- **Orkestracija več agentov**. Agenti lahko pokličejo druge agente. Agent Copilot Studio lahko opravilo preda drugim agentom ali pa ga ti razširijo, vključno z agenti, objavljenimi v storitvi Microsoft 365 Copilot, in agenti, izdelanimi v storitvi Microsoft Foundry.

- **Izbira modela**. Poleg vgrajenih modelov lahko uporabite modele iz kataloga modelov Microsoft Foundry in tako prilagodite sklepanje ter odzivanje agenta.

- **Objavljanje v poljubnem kanalu**. Ko je agent izdelan, ga lahko objavite v več kanalih — Microsoft Teams, Microsoft 365 Copilot, na spletnem mestu ali v aplikaciji po meri in drugje — varnost, preverjanje pristnosti in analitiko pa upravljate v skrbniški izkušnji platforme Power Platform.

Prvega agenta lahko začnete izdelovati na naslovu [copilotstudio.microsoft.com](https://copilotstudio.microsoft.com?WT.mc_id=academic-105485-koreyst) več informacij pa najdete v [dokumentaciji za Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/?WT.mc_id=academic-105485-koreyst).

## Naloga: upravljanje študentskih nalog in računov za naše zagonsko podjetje s Copilotom

Naše zagonsko podjetje ponuja spletne tečaje študentom. Podjetje je hitro zraslo in zdaj težko dohaja povpraševanje po svojih tečajih. Za pomoč pri izdelavi nizkokodne rešitve za upravljanje študentskih nalog in računov so vas zaposlili kot razvijalca platforme Power Platform. Rešitev naj jim omogoča sledenje študentskim nalogam in njihovo upravljanje prek aplikacije ter avtomatizacijo obdelave računov s potekom dela. Zaprosili so vas, da rešitev razvijete z uporabo generativne umetne inteligence.

Ko začnete uporabljati Copilot, si lahko pomagate z zbirko [pozivov za Copilot v platformi Power Platform](https://github.com/pnp/powerplatform-prompts?WT.mc_id=academic-109639-somelezediko) in uporabite njene pozive. Zbirka vsebuje seznam pozivov, s katerimi lahko s Copilotom izdelujete aplikacije in tokove. Pozive v zbirki lahko uporabite tudi kot pomoč pri tem, kako Copilotu opisati svoje zahteve.

### Izdelajte aplikacijo za spremljanje študentskih nalog za naše zagonsko podjetje

Predavatelji v našem zagonskem podjetju težko spremljajo študentske naloge. Doslej so jih spremljali v preglednici, vendar je to postalo težko obvladljivo, ko se je povečalo število študentov. Prosili so vas, da izdelate aplikacijo, ki jim bo pomagala spremljati in upravljati študentske naloge. Aplikacija naj jim omogoča dodajanje novih nalog, pregledovanje nalog, njihovo posodabljanje in brisanje. Predavateljem in študentom naj omogoča tudi pregled ocenjenih in še neocenjenih nalog.

Aplikacijo boste izdelali s Copilotom v storitvi Power Apps po spodnjih korakih:

1. Odprite [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) začetni zaslon.

1. V besedilno polje na začetnem zaslonu opišite aplikacijo, ki jo želite izdelati. Na primer: **_Želim izdelati aplikacijo za spremljanje in upravljanje študentskih nalog_**. Kliknite gumb **Pošlji** in poziv pošljite Copilotu z umetno inteligenco.

![Opišite aplikacijo, ki jo želite izdelati](../../../translated_images/sl/copilot-chat-prompt-powerapps.84250f341d060830.webp?WT.mc_id=academic-105485-koreyst)

1. Copilot z umetno inteligenco bo predlagal tabelo Dataverse s polji, potrebnimi za shranjevanje podatkov, ki jih želite spremljati, ter z nekaj vzorčnimi podatki. Tabelo lahko nato prilagodite svojim potrebam s pomočjo pomočnika Copilot z umetno inteligenco in pogovornimi koraki.

   > **Pomembno**: Dataverse je temeljna podatkovna platforma za Power Platform. Gre za podatkovno platformo z malo kode za shranjevanje podatkov aplikacij. To je popolnoma upravljana storitev, ki varno shranjuje podatke v Microsoftovem oblaku in je omogočena v vašem okolju Power Platform. Vključuje vgrajene zmogljivosti za upravljanje podatkov, kot so razvrščanje podatkov, podatkovno poreklo, natančen nadzor dostopa in še več. Več o storitvi Dataverse lahko preberete [tukaj](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

   ![Predlagana polja v novi tabeli](../../../translated_images/sl/copilot-dataverse-table-powerapps.f4cc07b5d5f9327b.webp?WT.mc_id=academic-105485-koreyst)

1. Predavatelji želijo študentom, ki so oddali naloge, pošiljati e-poštna sporočila in jih tako obveščati o napredku pri nalogah. S Copilotom lahko v tabelo dodate novo polje za shranjevanje študentovega e-poštnega naslova. Novo polje lahko na primer dodate z naslednjim pozivom: **_Želim dodati stolpec za shranjevanje e-poštnega naslova študenta_**. Kliknite gumb **Pošlji** in poziv pošljite Copilotu z umetno inteligenco.

![Dodajanje novega polja](../../../translated_images/sl/copilot-new-column.35e15ff21acaf274.webp?WT.mc_id=academic-105485-koreyst)

1. Copilot z umetno inteligenco bo ustvaril novo polje, ki ga lahko nato prilagodite svojim potrebam.

1. Ko končate delo s tabelo, kliknite gumb **Ustvari aplikacijo** in ustvarite aplikacijo.

1. Copilot z umetno inteligenco bo na podlagi vašega opisa ustvaril odzivno aplikacijo Canvas. Nato jo lahko prilagodite svojim potrebam.

1. Predavatelji lahko za pošiljanje e-poštnih sporočil študentom s Copilotom v aplikacijo dodajo nov zaslon. Nov zaslon lahko na primer dodate z naslednjim pozivom: **_Želim dodati zaslon za pošiljanje e-poštnih sporočil študentom_**. Kliknite gumb **Pošlji** in poziv pošljite Copilotu z umetno inteligenco.

![Dodajanje novega zaslona z navodilom v pozivu](../../../translated_images/sl/copilot-new-screen.2e0bef7132a17392.webp?WT.mc_id=academic-105485-koreyst)

1. Copilot z umetno inteligenco bo ustvaril nov zaslon, ki ga lahko nato prilagodite svojim potrebam.

1. Ko končate z aplikacijo, kliknite gumb **Shrani** , da shranite aplikacijo.

1. Če želite aplikacijo dati v skupno rabo z izobraževalci, kliknite gumb **Skupna raba** in nato znova kliknite gumb **Skupna raba** . Nato lahko aplikacijo daste v skupno rabo z izobraževalci tako, da vnesete njihove e-poštne naslove.

> **Domača naloga**: Aplikacija, ki ste jo pravkar ustvarili, je dober začetek, vendar jo je mogoče izboljšati. Z e-poštno funkcijo lahko izobraževalci učencem pošiljajo e-pošto le ročno, tako da morajo vnesti njihove e-poštne naslove. Ali lahko s Copilotom ustvarite avtomatizacijo, ki bo izobraževalcem omogočila samodejno pošiljanje e-pošte učencem, ko oddajo svoje naloge? Namig: s pravim pozivom lahko Copilot uporabite v Power Automate za izdelavo takšne avtomatizacije.

### Ustvarite tabelo s podatki o računih za naše zagonsko podjetje

Finančna ekipa našega zagonskega podjetja se težko znajde pri spremljanju računov. Za sledenje računom so uporabljali preglednico, vendar jo je zaradi vse večjega števila računov postalo težko upravljati. Prosili so vas, da ustvarite tabelo, ki jim bo pomagala shranjevati, spremljati in upravljati podatke o prejetih računih. Tabelo je treba uporabiti za izdelavo avtomatizacije, ki bo izluščila vse podatke o računih in jih shranila v tabelo. Tabela mora finančni ekipi omogočati tudi pregled plačanih in neplačanih računov.

Power Platform uporablja temeljno podatkovno platformo Dataverse, ki omogoča shranjevanje podatkov za vaše aplikacije in rešitve. Dataverse zagotavlja podatkovno platformo z malo kodiranja za shranjevanje podatkov aplikacij. Gre za popolnoma upravljano storitev, ki varno shranjuje podatke v Microsoftovem oblaku in je omogočena v vašem okolju Power Platform. Vključuje vgrajene zmogljivosti za upravljanje podatkov, kot so razvrščanje podatkov, izvor podatkov, natančno določeno upravljanje dostopa in drugo. Več o tem lahko izveste [o Dataverse tukaj](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

Zakaj naj bi za naše zagonsko podjetje uporabljali Dataverse? Standardne in prilagojene tabele v Dataverse zagotavljajo varno možnost shranjevanja podatkov v oblaku. Tabele omogočajo shranjevanje različnih vrst podatkov, podobno kot bi uporabili več delovnih listov v enem Excelovem delovnem zvezku. Tabele lahko uporabite za shranjevanje podatkov, ki so značilni za potrebe vaše organizacije ali podjetja. Nekatere prednosti uporabe Dataverse za naše zagonsko podjetje so med drugim:

- **Preprosto upravljanje**: Tako metapodatki kot podatki so shranjeni v oblaku, zato vam ni treba skrbeti za podrobnosti njihovega shranjevanja ali upravljanja. Osredotočite se lahko na izdelavo aplikacij in rešitev.

- **Varno**: Dataverse zagotavlja varno možnost shranjevanja podatkov v oblaku. Z varnostjo na podlagi vlog lahko določite, kdo ima dostop do podatkov v tabelah in kako lahko do njih dostopa.

- **Obsežni metapodatki**: Podatkovni tipi in relacije se uporabljajo neposredno v Power Apps

- **Logika in preverjanje veljavnosti**: Za uveljavljanje poslovne logike in ohranjanje točnosti podatkov lahko uporabite poslovna pravila, izračunana polja in pravila za preverjanje veljavnosti.

Zdaj, ko veste, kaj je Dataverse in zakaj ga uporabljati, si oglejmo, kako lahko s Copilotom ustvarite tabelo v Dataverse, ki bo ustrezala zahtevam naše finančne ekipe.

> **Opomba** : To tabelo boste v naslednjem razdelku uporabili za izdelavo avtomatizacije, ki bo izluščila vse podatke o računih in jih shranila v tabelo.

Če želite ustvariti tabelo v Dataverse s Copilotom, upoštevajte spodnja navodila:

1. Odprite začetni zaslon [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) .

2. V levi vrstici za krmarjenje izberite **Tabele** in nato kliknite **Opišite novo tabelo**.

![Izberite novo tabelo](../../../translated_images/sl/describe-new-table.0792373eb757281e.webp?WT.mc_id=academic-105485-koreyst)

1. Na zaslonu **Opišite novo tabelo** v besedilno polje vnesite opis tabele, ki jo želite ustvariti. Na primer: **_Ustvariti želim tabelo za shranjevanje podatkov o računih_**. Kliknite gumb **Pošlji** , da poziv pošljete umetni inteligenci Copilot.

![Opišite tabelo](../../../translated_images/sl/copilot-chat-prompt-dataverse.feb2f81e5872b9d2.webp?WT.mc_id=academic-105485-koreyst)

1. Umetna inteligenca Copilot bo predlagala tabelo Dataverse s polji, ki jih potrebujete za shranjevanje podatkov, ki jim želite slediti, in nekaj vzorčnimi podatki. Tabelo lahko nato prilagodite svojim potrebam s pomočjo funkcije pomočnika AI Copilot, ki deluje prek pogovora.

![Predlagana tabela Dataverse](../../../translated_images/sl/copilot-dataverse-table.b3bc936091324d9d.webp?WT.mc_id=academic-105485-koreyst)

1. Finančna ekipa želi dobavitelju poslati e-poštno sporočilo z obvestilom o trenutnem stanju njegovega računa. S Copilotom lahko v tabelo dodate novo polje za shranjevanje e-poštnega naslova dobavitelja. Za dodajanje novega polja v tabelo lahko na primer uporabite naslednji poziv: **_Dodati želim stolpec za shranjevanje e-poštnega naslova dobavitelja_**. Kliknite gumb **Pošlji** , da poziv pošljete umetni inteligenci Copilot.

1. Umetna inteligenca Copilot bo ustvarila novo polje, ki ga lahko nato prilagodite svojim potrebam.

1. Ko končate s tabelo, kliknite gumb **Ustvari** , da ustvarite tabelo.

## Modeli umetne inteligence v Power Platform z AI Builder

AI Builder je zmogljivost umetne inteligence z malo kodiranja, ki je na voljo v Power Platform in omogoča uporabo modelov umetne inteligence za avtomatizacijo procesov in napovedovanje rezultatov. Z AI Builder lahko umetno inteligenco dodate v aplikacije in tokove, ki se povezujejo s podatki v Dataverse ali v različnih virih podatkov v oblaku, kot so SharePoint, OneDrive ali Azure.

## Vnaprej pripravljeni modeli umetne inteligence in modeli po meri

AI Builder ponuja dve vrsti modelov umetne inteligence: vnaprej pripravljene modele in modele po meri. Vnaprej pripravljeni modeli so pripravljeni za uporabo, Microsoft jih je že naučil in so na voljo v Power Platform. Omogočajo dodajanje inteligence aplikacijam in tokovom, ne da bi morali zbirati podatke ter nato ustvarjati, učiti in objavljati lastne modele. Te modele lahko uporabite za avtomatizacijo procesov in napovedovanje rezultatov.

Nekateri vnaprej pripravljeni modeli umetne inteligence, ki so na voljo v Power Platform, so:

- **Izluščanje ključnih besednih zvez**: Ta model izlušči ključne besedne zveze iz besedila.
- **Zaznavanje jezika**: Ta model zazna jezik besedila.
- **Analiza mnenj**: Ta model zazna pozitivno, negativno, nevtralno ali mešano mnenje v besedilu.
- **Branje vizitk**: Ta model izlušči podatke z vizitk.
- **Prepoznavanje besedila**: Ta model izlušči besedilo iz slik.
- **Zaznavanje predmetov**: Ta model zazna in izlušči predmete iz slik.
- **Obdelava dokumentov**: Ta model izlušči podatke iz obrazcev.
- **Obdelava računov**: Ta model izlušči podatke iz računov.

Z modeli umetne inteligence po meri lahko v AI Builder vključite svoj model, da deluje kot kateri koli model AI Builder po meri, in ga učite z lastnimi podatki. Te modele lahko uporabite za avtomatizacijo procesov in napovedovanje rezultatov v Power Apps in Power Automate. Pri uporabi lastnega modela veljajo določene omejitve. Več o teh [omejitvah](https://learn.microsoft.com/ai-builder/byo-model#limitations?WT.mc_id=academic-105485-koreyst).

![Modeli AI Builder](../../../translated_images/sl/ai-builder-models.8069423b84cfc47f.webp?WT.mc_id=academic-105485-koreyst)

## Naloga #2 – Ustvarite tok za obdelavo računov za naše zagonsko podjetje

Finančna ekipa ima težave z obdelavo računov. Za sledenje računom so uporabljali preglednico, vendar jo je zaradi vse večjega števila računov postalo težko upravljati. Prosili so vas, da ustvarite potek dela, ki jim bo pomagal obdelovati račune z umetno inteligenco. Potek dela jim mora omogočati izluščanje podatkov iz računov in shranjevanje teh podatkov v tabelo Dataverse. Omogočati mora tudi pošiljanje e-poštnega sporočila finančni ekipi z izluščenimi podatki.

Zdaj, ko veste, kaj je AI Builder in zakaj ga uporabljati, si oglejmo, kako lahko uporabite model umetne inteligence za obdelavo računov v AI Builder, ki smo ga obravnavali prej, da ustvarite potek dela za pomoč finančni ekipi pri obdelavi računov.

Za ustvarjanje poteka dela, ki bo finančni ekipi pomagal obdelovati račune z modelom umetne inteligence za obdelavo računov v AI Builder, upoštevajte spodnja navodila:

1. Odprite začetni zaslon [Power Automate](https://make.powerautomate.com?WT.mc_id=academic-105485-koreyst) .

2. V besedilno polje na začetnem zaslonu vnesite opis poteka dela, ki ga želite ustvariti. Na primer: **_Obdelaj račun, ko prispe v moj nabiralnik_**. Kliknite gumb **Pošlji** , da poziv pošljete umetni inteligenci Copilot.

   ![Copilot v Power Automate](../../../translated_images/sl/copilot-chat-prompt-powerautomate.f377e478cc8412de.webp?WT.mc_id=academic-105485-koreyst)

3. Umetna inteligenca Copilot bo predlagala dejanja, ki jih morate izvesti za avtomatizacijo želene naloge. Kliknite gumb **Naprej** , da nadaljujete po korakih.

4. V naslednjem koraku vas bo Power Automate pozval, da nastavite povezave, potrebne za tok. Ko končate, kliknite gumb **Ustvari tok** , da ustvarite tok.

5. Umetna inteligenca Copilot bo ustvarila tok, ki ga lahko nato prilagodite svojim potrebam.

6. Posodobite sprožilec toka in nastavite možnost **Mapa** na mapo, v katero bodo shranjeni računi. Mapo lahko na primer nastavite na **Prejeto**. Kliknite **Pokaži dodatne možnosti** in nastavite možnost **Samo s prilogami** na **Da**. Tako bo tok zagnan samo, ko bo v mapo prejeto e-poštno sporočilo s prilogo.

7. Iz toka odstranite naslednja dejanja: **HTML v besedilo**, **Sestavi**, **Sestavi 2**, **Sestavi 3** in **Sestavi 4** , ker jih ne boste uporabljali.

8. Odstranite dejanje **Pogoj** iz toka, ker ga ne boste uporabljali. Videti bi moralo biti tako kot na naslednjem posnetku zaslona:

   ![Power Automate, odstranjevanje dejanj](../../../translated_images/sl/powerautomate-remove-actions.7216392fe684ceba.webp?WT.mc_id=academic-105485-koreyst)

9. Kliknite gumb **Dodaj dejanje** in poiščite **Dataverse**. Izberite dejanje **Dodaj novo vrstico** .

10. V dejanju **Izlušči podatke iz računov** posodobite polje **Datoteka računa** tako, da kaže na polje **Vsebina priloge** iz e-poštnega sporočila. Tako bo tok izluščil podatke iz priloge z računom.

11. Izberite **tabelo** , ki ste jo ustvarili prej. Izberete lahko na primer tabelo **Podatki o računu** . Za izpolnitev naslednjih polj izberite dinamično vsebino iz prejšnjega dejanja:

    - ID
    - Znesek
    - Datum
    - Ime
    - Stanje – nastavite **stanje** na **V čakanju**.
    - E-pošta dobavitelja – uporabite dinamično vsebino **Od** iz sprožilca **Ob prihodu novega e-poštnega sporočila** .

    ![Power Automate, dodajanje vrstice](../../../translated_images/sl/powerautomate-add-row.5edce45e5dd3d51e.webp?WT.mc_id=academic-105485-koreyst)

12. Ko končate s tokom, kliknite gumb **Shrani** , da shranite tok. Nato ga lahko preizkusite tako, da v mapo, ki ste jo določili v sprožilcu, pošljete e-poštno sporočilo z računom.

> **Domača naloga**: Tok, ki ste ga pravkar ustvarili, je dober začetek. Zdaj razmislite, kako bi lahko ustvarili avtomatizacijo, ki bi finančni ekipi omogočila pošiljanje e-pošte dobavitelju z obvestilom o trenutnem stanju njegovega računa. Namig: tok se mora zagnati, ko se stanje računa spremeni.

## Uporabite model umetne inteligence za ustvarjanje besedila v Power Automate

Model umetne inteligence Create Text with GPT v AI Builder omogoča ustvarjanje besedila na podlagi poziva, poganja pa ga storitev Microsoft Azure OpenAI. S to zmogljivostjo lahko v svoje aplikacije in tokove vključite tehnologijo GPT (Generative Pre-Trained Transformer) ter ustvarite različne avtomatizirane tokove in uporabne aplikacije.

Modeli GPT se obsežno učijo na ogromnih količinah podatkov, zato lahko na podlagi poziva ustvarijo besedilo, ki je zelo podobno človeškemu jeziku. Ko modele umetne inteligence, kot je GPT, vključite v avtomatizacijo potekov dela, jih lahko uporabite za poenostavitev in avtomatizacijo številnih opravil.

Ustvarite lahko na primer tokove, ki samodejno ustvarijo besedilo za različne namene, kot so osnutki e-poštnih sporočil, opisi izdelkov in drugo. Model lahko uporabite tudi za ustvarjanje besedila v različnih aplikacijah, na primer v klepetalnih robotih in aplikacijah za storitve za stranke, ki agentom omogočajo učinkovito odgovarjanje na vprašanja strank.

![ustvarjanje poziva](../../../translated_images/sl/create-prompt-gpt.69d429300c2e870a.webp?WT.mc_id=academic-105485-koreyst)

Če želite izvedeti, kako ta model umetne inteligence uporabljati v Power Automate, preglejte modul [Dodajanje inteligence z AI Builder in GPT](https://learn.microsoft.com/training/modules/ai-builder-text-generation/?WT.mc_id=academic-109639-somelezediko) .

## Odlično opravljeno! Nadaljujte z učenjem

Po končani lekciji si oglejte našo zbirko [učnih vsebin o generativni umetni inteligenci](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še naprej nadgrajujte svoje znanje o generativni umetni inteligenci!

Želite prilagoditi Copilot in iz njega izvleči več? Oglejte si [Awesome Copilot](https://github.com/github/awesome-copilot?WT.mc_id=academic-105485-koreyst) — zbirko navodil, agentov, znanj in konfiguracij, ki jih prispeva skupnost in vam pomagajo kar najbolje izkoristiti GitHub Copilot.

Nadaljujte z 11. lekcijo, v kateri bomo pogledali, kako [integrirati generativno umetno inteligenco s klicanjem funkcij](../11-integrating-with-function-calling/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->