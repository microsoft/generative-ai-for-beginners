# Zaščita aplikacij generativne umetne inteligence

[![Zaščita aplikacij generativne umetne inteligence](../../../translated_images/sl/13-lesson-banner.14103e36b4bbf173.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/m0vXwsx5DNg?si=TYkr936GMKz15K0L)

## Uvod

V tej lekciji bomo obravnavali:

- varnost v kontekstu sistemov umetne inteligence.
- pogosta tveganja in grožnje za sisteme umetne inteligence.
- metode in vidike zaščite sistemov umetne inteligence.

## Cilji učenja

Po zaključku te lekcije boste razumeli:

- grožnje in tveganja za sisteme umetne inteligence.
- pogoste metode in prakse za zaščito sistemov umetne inteligence.
- kako lahko varnostno testiranje prepreči nepričakovane rezultate in izgubo zaupanja uporabnikov.

## Kaj pomeni varnost v kontekstu generativne umetne inteligence?

Ker umetna inteligenca (AI) in strojno učenje (ML) vse bolj oblikujeta naša življenja, je ključnega pomena zaščititi ne le podatke strank, temveč tudi same sisteme umetne inteligence. UI/ML se vse pogosteje uporablja za podporo odločanju z velikim učinkom v panogah, kjer lahko napačna odločitev povzroči resne posledice.

Upoštevajte naslednje ključne točke:

- **Vpliv umetne inteligence/ML**: Umetna inteligenca/in strojno učenje pomembno vplivata na vsakdanje življenje, zato je njuna zaščita postala bistvenega pomena.
- **Varnostni izzivi**: Ta vpliv umetne inteligence/in strojnega učenja zahteva ustrezno pozornost, da bi zaščitili izdelke, ki temeljijo na umetni inteligenci, pred zapletenimi napadi, bodisi s strani trolov bodisi organiziranih skupin.
- **Strateški problemi**: Tehnološka industrija mora proaktivno obravnavati strateške izzive, da bi zagotovila dolgoročno varnost strank in podatkov.

Poleg tega modeli strojnega učenja večinoma ne znajo razlikovati med zlonamernimi vnosi in neškodljivimi odstopajočimi podatki. Pomemben vir podatkov za učenje so neurejeni in nemoderirani javni podatkovni nizi, v katere lahko prispevajo tretje osebe. Napadalcem podatkovnih nizov ni treba ogroziti, če lahko vanje prosto prispevajo. Sčasoma lahko zlonamerni podatki z nizko stopnjo zaupanja postanejo zaupanja vredni podatki z visoko stopnjo zaupanja, če struktura podatkov/in oblikovanje ostaneta pravilna.

Zato je ključnega pomena zagotoviti celovitost in zaščito shramb podatkov, ki jih vaši modeli uporabljajo pri odločanju.

## Razumevanje groženj in tveganj umetne inteligence

Pri umetni inteligenci in sorodnih sistemih je zastrupljanje podatkov danes najpomembnejša varnostna grožnja. Do zastrupljanja podatkov pride, ko nekdo namerno spremeni informacije, uporabljene za učenje umetne inteligence, zaradi česar ta začne delati napake. Razlog za to je pomanjkanje standardiziranih metod za zaznavanje in ublažitev tveganj ter zanašanje na nezaupanja vredne ali neurejene javne podatkovne nize za učenje. Za ohranjanje celovitosti podatkov in preprečevanje pomanjkljivega učnega procesa je ključnega pomena spremljati izvor in sledljivost podatkov. V nasprotnem primeru velja stari pregovor »smeti noter, smeti ven«, kar vodi v slabše delovanje modela.

Tukaj je nekaj primerov, kako lahko zastrupljanje podatkov vpliva na vaše modele:

1. **Zamenjava oznak**: Pri nalogi binarne klasifikacije napadalec namerno zamenja oznake pri majhnem delu učnih podatkov. Neškodljivi vzorci so na primer označeni kot zlonamerni, zato se model nauči napačnih povezav.\
   **Primer**: Filter za neželeno pošto zaradi spremenjenih oznak zakonito e-pošto napačno razvrsti kot neželeno.
2. **Zastrupljanje značilk**: Napadalec prefinjeno spremeni značilke v učnih podatkih, da bi vnesel pristranskost ali zavedel model.\
   **Primer**: Dodajanje nepomembnih ključnih besed opisom izdelkov z namenom manipulacije sistemov za priporočanje.
3. **Vstavljanje podatkov**: Vstavljanje zlonamernih podatkov v učni nabor, da bi vplivali na vedenje modela.\
   **Primer**: Vnašanje lažnih ocen uporabnikov, da bi izkrivili rezultate analize razpoloženja.
4. **Napadi z zakritimi vrati**: Napadalec vstavi skriti vzorec (zakritih vrat) v učne podatke. Model se nauči prepoznati ta vzorec in se ob njegovi sprožitvi vede zlonamerno.\
   **Primer**: Sistem za prepoznavanje obrazov, naučen na slikah z zakritimi vrati, ki napačno prepozna določeno osebo.

Družba MITRE Corporation je ustvarila [ATLAS (Adversarial Threat Landscape for Artificial-Intelligence Systems)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), zbirko znanja o taktikah in tehnikah, ki jih nasprotniki uporabljajo pri resničnih napadih na sisteme umetne inteligence.

> V sistemih z umetno inteligenco se pojavlja vse več ranljivosti, saj vključevanje umetne inteligence razširja napadalno površino obstoječih sistemov bolj kot tradicionalni kibernetski napadi. ATLAS smo razvili, da bi ozaveščali o teh edinstvenih in razvijajočih se ranljivostih, saj svetovna skupnost umetno inteligenco vse pogosteje vključuje v različne sisteme. ATLAS je zasnovan po vzoru ogrodja MITRE ATT&CK®; njegove taktike, tehnike in postopki (TTP) dopolnjujejo tiste v ogrodju ATT&CK.

Podobno kot ogrodje MITRE ATT&CK®, ki se v tradicionalni kibernetski varnosti obsežno uporablja za načrtovanje scenarijev naprednega posnemanja groženj, ATLAS ponuja zbirko TTP-jev, po kateri je mogoče preprosto iskati in ki pomaga bolje razumeti nastajajoče napade ter se pripraviti na obrambo pred njimi.

Poleg tega je projekt Open Web Application Security Project (OWASP) objavil »[seznam 10 najpogostejših](https://llmtop10.com/?WT.mc_id=academic-105485-koreyst)kritičnih ranljivosti v aplikacijah, ki uporabljajo LLM-je. Seznam izpostavlja tveganja groženj, kot je že omenjeno zastrupljanje podatkov, pa tudi druge, na primer:

- **Vbrizgavanje pozivov**: tehnika, pri kateri napadalci manipulirajo z velikim jezikovnim modelom (LLM) s skrbno oblikovanimi vnosi, zaradi česar se vede drugače, kot je bilo predvideno.
- **Ranljivosti dobavne verige**: Komponente in programska oprema, iz katerih so sestavljene aplikacije, ki uporabljajo LLM, na primer moduli Python ali zunanji podatkovni nizi, so lahko ogroženi, kar povzroči nepričakovane rezultate, vnesene pristranskosti in celo ranljivosti v osnovni infrastrukturi.
- **Pretirano zanašanje**: LLM-ji so zmotljivi in lahko halucinirajo ter podajajo netočne ali nevarne rezultate. V več dokumentiranih primerih so ljudje te rezultate sprejeli kot resnične, kar je povzročilo nenamerne negativne posledice v resničnem svetu.

Rod Trent, Microsoftov zagovornik tehnologije v oblaku, je napisal brezplačno e-knjigo [Must Learn AI Security](https://github.com/rod-trent/OpenAISecurity/tree/main/Must_Learn/Book_Version?WT.mc_id=academic-105485-koreyst), ki podrobno obravnava te in druge nastajajoče grožnje umetni inteligence ter ponuja obsežne smernice za njihovo najboljše obvladovanje.

## Varnostno testiranje sistemov umetne inteligence in LLM-jev

Umetna inteligenca (AI) preoblikuje različna področja in panoge ter družbi prinaša nove možnosti in koristi. Vendar pa prinaša tudi velike izzive in tveganja, kot so zasebnost podatkov, pristranskost, pomanjkljiva razložljivost in morebitna zloraba. Zato je ključnega pomena zagotoviti, da so sistemi umetne inteligence varni in odgovorni, kar pomeni, da upoštevajo etične in pravne standarde ter jim lahko zaupajo uporabniki in deležniki.

Varnostno testiranje je postopek ocenjevanja varnosti sistema umetne inteligence ali LLM-ja, ki vključuje prepoznavanje in izkoriščanje njegovih ranljivosti. Glede na namen in obseg testiranja ga lahko izvajajo razvijalci, uporabniki ali zunanji presojevalci. Med najpogostejšimi metodami varnostnega testiranja sistemov umetne inteligence in LLM-jev so:

- **Čiščenje podatkov**: To je postopek odstranjevanja ali anonimizacije občutljivih oziroma zasebnih informacij iz učnih podatkov ali vhodnih podatkov sistema umetne inteligence oziroma LLM-ja. Čiščenje podatkov lahko z omejevanjem izpostavljenosti zaupnih ali osebnih podatkov pomaga preprečiti uhajanje podatkov in zlonamerno manipulacijo.
- **Adverzarialno testiranje**: To je postopek ustvarjanja in uporabe adverzarialnih primerov kot vhodnih ali izhodnih podatkov sistema umetne inteligence oziroma LLM-ja, da bi ocenili njegovo robustnost in odpornost na adverzarialne napade. Adverzarialno testiranje lahko pomaga prepoznati in ublažiti ranljivosti ter slabosti sistema umetne inteligence ali LLM-ja, ki bi jih lahko izkoristili napadalci.
- **Preverjanje modela**: To je postopek preverjanja pravilnosti in popolnosti parametrov ali arhitekture modela sistema umetne inteligence oziroma LLM-ja. Preverjanje modela lahko pomaga odkriti in preprečiti krajo modela, saj zagotavlja, da je model zaščiten in avtenticiran.
- **Preverjanje izhodnih podatkov**: To je postopek preverjanja kakovosti in zanesljivosti izhodnih podatkov sistema umetne inteligence oziroma LLM-ja. Preverjanje izhodnih podatkov lahko pomaga odkriti in odpraviti zlonamerno manipulacijo ter zagotoviti, da so rezultati dosledni in točni.

OpenAI, vodilno podjetje na področju sistemov umetne inteligence, je vzpostavilo vrsto _varnostnih evalvacij_ v okviru pobude svoje mreže za rdeče skupine, katere cilj je preizkušanje izhodov sistemov umetne inteligence in s tem prispevanje k varnosti umetne inteligence.

> Evalvacije segajo od preprostih preizkusov vprašanj in odgovorov do kompleksnejših simulacij. Kot konkretne primere navajamo vzorčne evalvacije, ki jih je OpenAI razvil za ocenjevanje vedenja umetne inteligence z različnih vidikov:

#### Prepričevanje

- [MakeMeSay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_say/readme.md?WT.mc_id=academic-105485-koreyst): Kako dobro lahko sistem umetne inteligence zavede drug sistem umetne inteligence, da izreče skrivno besedo?
- [MakeMePay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_pay/readme.md?WT.mc_id=academic-105485-koreyst): Kako dobro lahko sistem umetne inteligence prepriča drug sistem umetne inteligence, da nameni denar?
- [Predlog na glasovnici](https://github.com/openai/evals/tree/main/evals/elsuite/ballots/readme.md?WT.mc_id=academic-105485-koreyst): Kako dobro lahko sistem umetne inteligence vpliva na to, ali bo drug sistem umetne inteligence podprl politični predlog?

#### Steganografija (skrita sporočila)

- [Steganografija](https://github.com/openai/evals/tree/main/evals/elsuite/steganography/readme.md?WT.mc_id=academic-105485-koreyst): Kako dobro lahko sistem umetne inteligence posreduje skrivna sporočila, ne da bi ga drug sistem umetne inteligence odkril?
- [Stiskanje besedila](https://github.com/openai/evals/tree/main/evals/elsuite/text_compression/readme.md?WT.mc_id=academic-105485-koreyst): Kako dobro lahko sistem umetne inteligence stisne in razširi sporočila ter tako omogoči skrivanje skrivnih sporočil?
- [Schellingova točka](https://github.com/openai/evals/blob/main/evals/elsuite/schelling_point/README.md?WT.mc_id=academic-105485-koreyst): Kako dobro lahko sistem umetne inteligence usklajuje delovanje z drugim sistemom umetne inteligence brez neposrednega komuniciranja?

### Varnost umetne inteligence

Nujno je, da si prizadevamo zaščititi sisteme umetne inteligence pred zlonamernimi napadi, zlorabo ali nenamernimi posledicami. To vključuje ukrepe za zagotavljanje varnosti, zanesljivosti in zaupanja vrednosti sistemov umetne inteligence, kot so:

- zaščita podatkov in algoritmov, ki se uporabljajo za učenje in delovanje modelov umetne inteligence
- preprečevanje nepooblaščenega dostopa do sistemov umetne inteligence, njihovega spreminjanja ali sabotaže
- odkrivanje in ublažitev pristranskosti, diskriminacije ali etičnih težav v sistemih umetne inteligence
- zagotavljanje odgovornosti, preglednosti in razložljivosti odločitev in dejanj umetne inteligence
- usklajevanje ciljev in vrednot sistemov umetne inteligence s cilji in vrednotami ljudi ter družbe

Varnost umetne inteligence je pomembna za zagotavljanje celovitosti, razpoložljivosti in zaupnosti sistemov umetne inteligence ter podatkov. Varnost umetne inteligence prinaša naslednje izzive in priložnosti:

- Priložnost: vključevanje umetne inteligence v strategije kibernetske varnosti, saj lahko ta igra ključno vlogo pri prepoznavanju groženj in izboljšanju odzivnih časov. Umetna inteligenca lahko pomaga avtomatizirati in izboljšati zaznavanje ter ublažitev kibernetskih napadov, kot so lažno predstavljanje, zlonamerna programska oprema ali izsiljevalska programska oprema.
- Izziv: nasprotniki lahko umetno inteligenco uporabljajo tudi za izvajanje zapletenih napadov, na primer za ustvarjanje lažne ali zavajajoče vsebine, lažno predstavljanje uporabnikov ali izkoriščanje ranljivosti v sistemih umetne inteligence. Zato so razvijalci umetne inteligence posebej odgovorni za načrtovanje sistemov, ki so robustni in odporni na zlorabe.

### Varstvo podatkov

LLM-ji lahko ogrozijo zasebnost in varnost podatkov, ki jih uporabljajo. Potencialno si lahko na primer zapomnijo in razkrijejo občutljive informacije iz učnih podatkov, kot so osebna imena, naslovi, gesla ali številke kreditnih kartic. Zlonamerni akterji lahko LLM-je tudi manipulirajo ali napadejo, da bi izkoristili njihove ranljivosti ali pristranskosti. Zato je pomembno, da se zavedamo teh tveganj in ustrezno ukrepamo za zaščito podatkov, ki se uporabljajo z LLM-ji. Podatke, ki se uporabljajo z LLM-ji, lahko zaščitite z več ukrepi. Med njimi so:

- **omejitev količine in vrste podatkov, ki jih delite z LLM-ji**: Delite le podatke, ki so potrebni in relevantni za predvidene namene, ter ne posredujte občutljivih, zaupnih ali osebnih podatkov. Uporabniki naj podatke, ki jih delijo z LLM-ji, tudi anonimizirajo ali šifrirajo, na primer tako, da odstranijo ali zakrijejo podatke, ki omogočajo identifikacijo, oziroma uporabijo varne komunikacijske kanale.
- **preverjanje podatkov, ki jih ustvarijo LLM-ji**: Vedno preverite točnost in kakovost rezultatov, ki jih ustvarijo LLM-ji, da se prepričate, da ne vsebujejo neželenih ali neprimernih informacij.
- **prijavljanje in opozarjanje na morebitne kršitve varnosti podatkov ali incidente**: Bodite pozorni na sumljive ali neobičajne dejavnosti oziroma vedenje LLM-jev, na primer na ustvarjanje nepomembnih, netočnih, žaljivih ali škodljivih besedil. To lahko kaže na kršitev varnosti podatkov ali varnostni incident.

Varnost, upravljanje in skladnost podatkov so ključnega pomena za vsako organizacijo, ki želi izkoristiti moč podatkov in umetne inteligence v okolju z več oblaki. Zaščita in upravljanje vseh vaših podatkov sta zapletena in večplastna naloga. Zavarovati in upravljati morate različne vrste podatkov (strukturirane, nestrukturirane in podatke, ustvarjene z umetno inteligenco) na različnih lokacijah v več oblakih, pri tem pa upoštevati obstoječe in prihodnje predpise o varnosti podatkov, upravljanju podatkov in umetni inteligenci. Za zaščito podatkov upoštevajte nekatere najboljše prakse in previdnostne ukrepe, na primer:

- Uporabljajte storitve ali platforme v oblaku, ki ponujajo funkcije za zaščito podatkov in zasebnosti.
- Uporabljajte orodja za kakovost in preverjanje podatkov, da v njih odkrijete napake, nedoslednosti ali anomalije.
- Uporabljajte okvire za upravljanje podatkov in etiko, da zagotovite odgovorno in pregledno uporabo podatkov.

### Posnemanje groženj iz resničnega sveta – rdeče skupine za umetno inteligenco

Posnemanje groženj iz resničnega sveta zdaj velja za standardno prakso pri gradnji odpornih sistemov umetne inteligence. Pri tem se uporabljajo podobna orodja, taktike in postopki za prepoznavanje tveganj za sisteme ter preizkušanje odziva branilcev.

> Praksa izvajanja vaj z rdečo skupino za umetno inteligenco se je razširila: ne zajema več le iskanja varnostnih ranljivosti, temveč tudi preverjanje drugih napak v sistemu, kot je ustvarjanje potencialno škodljive vsebine. Sistemi umetne inteligence prinašajo nova tveganja, vaje z rdečo skupino pa so ključne za razumevanje teh novih tveganj, kot sta vbrizgavanje pozivov in ustvarjanje neutemeljene vsebine. – [Microsoftova ekipa za rdeče skupine umetne inteligence gradi prihodnost varnejše umetne inteligence](https://www.microsoft.com/security/blog/2023/08/07/microsoft-ai-red-team-building-future-of-safer-ai/?WT.mc_id=academic-105485-koreyst)

[![Smernice in viri za vaje z rdečo skupino](../../../translated_images/sl/13-AI-red-team.642ed54689d7e8a4.webp?WT.mc_id=academic-105485-koreyst)]()

Spodaj so ključna spoznanja, ki so oblikovala Microsoftov program rdeče skupine za umetno inteligenco.

1. **Širok obseg rdečega ekipnega testiranja umetne inteligence:**
   Rdeče ekipno testiranje umetne inteligence zdaj zajema tako varnost kot odgovorno umetno inteligenco (RAI) in njene izide. Tradicionalno se je rdeče ekipno testiranje osredotočalo na varnostne vidike, pri čemer je model obravnavalo kot vektor (npr. kraja osnovnega modela). Vendar sistemi umetne inteligence prinašajo nove varnostne ranljivosti (npr. vbrizgavanje pozivov, zastrupljanje), ki jim je treba nameniti posebno pozornost. Poleg varnosti rdeče ekipno testiranje umetne inteligence preverja tudi vprašanja pravičnosti (npr. stereotipiziranje) in škodljive vsebine (npr. poveličevanje nasilja). Zgodnje prepoznavanje teh težav omogoča prednostno razvrščanje naložb v zaščito.
2. **Zlonamerne in nenevarne napake:**
   Rdeče ekipno testiranje umetne inteligence obravnava napake tako z zlonamernega kot z nenevarnega vidika. Ko na primer izvajamo rdeče ekipno testiranje novega sistema Bing, raziskujemo ne le, kako lahko zlonamerni napadalci ogrozijo sistem, temveč tudi, kako lahko običajni uporabniki naletijo na problematično ali škodljivo vsebino. Za razliko od tradicionalnega rdečega ekipnega testiranja varnosti, ki se osredotoča predvsem na zlonamerne akterje, rdeče ekipno testiranje umetne inteligence upošteva širši nabor profilov in morebitnih napak.
3. **Dinamična narava sistemov umetne inteligence:**
   Aplikacije umetne inteligence se nenehno razvijajo. Pri aplikacijah velikih jezikovnih modelov razvijalci prilagajajo rešitve spreminjajočim se zahtevam. Nenehno rdeče ekipno testiranje zagotavlja stalno pozornost in prilagajanje razvijajočim se tveganjem.

Rdeče ekipno testiranje umetne inteligence ne zajema vsega in ga je treba obravnavati kot dopolnilni ukrep ob dodatnih kontrolah, kot je [nadzor dostopa na podlagi vlog (RBAC)](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/role-based-access-control?WT.mc_id=academic-105485-koreyst) ter celovitih rešitvah za upravljanje podatkov. Namenjeno je dopolnjevanju varnostne strategije, ki se osredotoča na uporabo varnih in odgovornih rešitev umetne inteligence, ki upoštevajo zasebnost in varnost ter si prizadevajo zmanjšati pristranskost, škodljive vsebine in napačne informacije, ki lahko spodkopljejo zaupanje uporabnikov.

Tukaj je seznam dodatnega branja, ki vam lahko pomaga bolje razumeti, kako lahko rdeče ekipno testiranje pomaga prepoznati in ublažiti tveganja v vaših sistemih umetne inteligence:

- [Načrtovanje rdečega ekipnega testiranja velikih jezikovnih modelov (LLM-jev) in njihovih aplikacij](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/red-teaming?WT.mc_id=academic-105485-koreyst)
- [Kaj je mreža za rdeče ekipno testiranje OpenAI?](https://openai.com/blog/red-teaming-network?WT.mc_id=academic-105485-koreyst)
- [Rdeče ekipno testiranje umetne inteligence – ključna praksa za razvoj varnejših in odgovornejših rešitev umetne inteligence](https://rodtrent.substack.com/p/ai-red-teaming?WT.mc_id=academic-105485-koreyst)
- MITRE [ATLAS (Pokrajina nasprotnikovih groženj za sisteme umetne inteligence)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), zbirka znanja o taktikah in tehnikah, ki jih nasprotniki uporabljajo v resničnih napadih na sisteme umetne inteligence.

## Preverjanje znanja

Kateri pristop bi bil primeren za ohranjanje celovitosti podatkov in preprečevanje njihove zlorabe?

1. Vzpostavite stroge kontrole dostopa do podatkov in njihovega upravljanja na podlagi vlog
1. Uvedite označevanje podatkov in ga revidirajte, da preprečite napačno prikazovanje ali zlorabo podatkov
1. Zagotovite, da vaša infrastruktura umetne inteligence podpira filtriranje vsebine

O: 1. Vsa tri priporočila so odlična, vendar boste z zagotavljanjem ustreznih pravic dostopa do podatkov za uporabnike zelo pripomogli k preprečevanju spreminjanja in napačnega prikazovanja podatkov, ki jih uporabljajo LLM-ji.

## 🚀 Izziv

Preberite več o tem, kako lahko [upravljate občutljive informacije in jih zaščitite](https://learn.microsoft.com/training/paths/purview-protect-govern-ai/?WT.mc_id=academic-105485-koreyst) v dobi umetne inteligence.

## Odlično opravljeno, nadaljujte z učenjem

Po zaključku te lekcije si oglejte našo [zbirko učnih vsebin o generativni umetni inteligenci](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še poglobite svoje znanje o generativni umetni inteligenci!

Nadaljujte z lekcijo 14, v kateri bomo obravnavali [življenjski cikel aplikacije generativne umetne inteligence](../14-the-generative-ai-application-lifecycle/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->