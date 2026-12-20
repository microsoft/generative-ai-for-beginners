# Uvod v generativno umetno inteligenco in velike jezikovne modele

[![Uvod v generativno umetno inteligenco in velike jezikovne modele](../../../translated_images/sl/01-lesson-banner.2424cfd092f43366.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/lFXQkBvEe0o?si=6ZBcQTwLJJDpnX0K)

_(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

Generativna umetna inteligenca je umetna inteligenca, ki lahko ustvarja besedilo, slike in druge vrste vsebin. Zaradi česar je ta tehnologija izjemna, je to, da umetno inteligenco približa vsem: uporablja jo lahko vsak, že z besedilnim pozivom, torej stavkom, zapisanim v naravnem jeziku. Za doseganje koristnih rezultatov se vam ni treba naučiti jezika, kot sta Java ali SQL. Vse, kar morate storiti, je uporabiti svoj jezik, povedati, kaj želite, in model umetne inteligence vam bo ponudil predlog. Možnosti uporabe in vpliv te tehnologije so ogromni: v nekaj sekundah lahko napišete ali razumete poročila, ustvarite aplikacije in še veliko več.

V tem učnem načrtu bomo raziskali, kako naše zagonsko podjetje uporablja generativno umetno inteligenco za odpiranje novih možnosti v izobraževanju ter kako se spoprijemamo z neizogibnimi izzivi, povezanimi z družbenimi posledicami njene uporabe in omejitvami tehnologije.

## Uvod

V tej lekciji bomo obravnavali:

- Uvod v poslovni scenarij: zamisel in poslanstvo našega zagonskega podjetja.
- Generativno umetno inteligenco in razvoj tehnologije do njene današnje podobe.
- Delovanje velikega jezikovnega modela.
- Glavne zmogljivosti in praktične uporabe velikih jezikovnih modelov.

## Cilji učenja

Po zaključku te lekcije boste razumeli:

- Kaj je generativna umetna inteligenca in kako delujejo veliki jezikovni modeli.
- Kako lahko velike jezikovne modele uporabite za različne namene, zlasti v izobraževanju.

## Scenarij: naše zagonsko podjetje na področju izobraževanja

Generativna umetna inteligenca (AI) predstavlja vrhunec tehnologije umetne inteligence in premika meje tistega, kar se je nekoč zdelo nemogoče. Generativni modeli umetne inteligence imajo številne zmogljivosti in možnosti uporabe, v tem učnem načrtu pa bomo raziskali, kako spreminjajo izobraževanje, in sicer na primeru izmišljenega zagonskega podjetja. To podjetje bomo imenovali _naše zagonsko podjetje_. Naše zagonsko podjetje deluje na področju izobraževanja, njegovo ambiciozno poslanstvo pa je

> _izboljšati dostopnost učenja po vsem svetu, zagotoviti enakopraven dostop do izobraževanja in vsakemu učencu ponuditi prilagojene učne izkušnje glede na njegove potrebe_.

Naša ekipa se zaveda, da tega cilja ne bomo mogli doseči brez uporabe enega najmočnejših orodij sodobnega časa – velikih jezikovnih modelov (LLM).

Pričakuje se, da bo generativna umetna inteligenca korenito spremenila današnje načine učenja in poučevanja. Učenci bodo imeli na voljo virtualne učitelje, ki bodo 24 ur na dan zagotavljali obsežne informacije in primere, učitelji pa bodo lahko uporabljali inovativna orodja za ocenjevanje učencev in podajanje povratnih informacij.

![Pet mladih učencev gleda v zaslon – slika, ustvarjena z DALLE2](../../../translated_images/sl/students-by-DALLE2.b70fddaced1042ee.webp?WT.mc_id=academic-105485-koreyst)

Za začetek opredelimo nekaj osnovnih pojmov in izrazov, ki jih bomo uporabljali v tem učnem načrtu.

## Kako smo prišli do generativne umetne inteligence?

Kljub izjemnemu _navdušenju_ ki so ga v zadnjem času povzročile objave generativnih modelov umetne inteligence, se ta tehnologija razvija že desetletja; prve raziskave segajo v 60. leta prejšnjega stoletja. Umetna inteligenca je zdaj dosegla raven človeških kognitivnih sposobnosti, kot je pogovor, na primer z uporabo [OpenAI ChatGPT](https://openai.com/chatgpt) ali [Microsoft Copilot](https://copilot.microsoft.com/?WT.mc_id=academic-105485-koreyst), ki za pogovorno iskanje po spletu prav tako uporablja model GPT.

Če se vrnemo nekoliko nazaj, so bili prvi prototipi umetne inteligence v resnici tipkani klepetalni roboti, ki so se zanašali na bazo znanja, zbrano od skupine strokovnjakov in zapisano v računalnik. Odgovore iz baze znanja so sprožile ključne besede v vhodnem besedilu.
Vendar se je kmalu izkazalo, da tak pristop, ki temelji na tipkanih klepetalnih robotih, ni dobro razširljiv.

### Statistični pristop k umetni inteligenci: strojno učenje

Prelomnica je nastopila v 90. letih, ko so pri analizi besedil začeli uporabljati statistični pristop. To je privedlo do razvoja novih algoritmov, znanih kot strojno učenje, ki se lahko učijo vzorcev iz podatkov, ne da bi jih za to izrecno programirali. Ta pristop omogoča strojem posnemanje človeškega razumevanja jezika: statistični model se uči na primerih, sestavljenih iz besedila in oznake, zato lahko neznano vhodno besedilo razvrsti pod vnaprej določeno oznako, ki predstavlja namen sporočila.

### Nevronske mreže in sodobni virtualni pomočniki

V zadnjih letih je tehnološki razvoj strojne opreme, ki omogoča obdelavo večjih količin podatkov in zahtevnejše izračune, spodbudil raziskave na področju umetne inteligence. Te so privedle do razvoja naprednih algoritmov strojnega učenja, znanih kot nevronske mreže oziroma algoritmi globokega učenja.

Nevronske mreže (zlasti pa ponavljajoče se nevronske mreže – RNN) so znatno izboljšale obdelavo naravnega jezika in omogočile bolj smiselno predstavitev pomena besedila, pri čemer upoštevajo kontekst posamezne besede v stavku.

Ta tehnologija je poganjala virtualne pomočnike, ki so se pojavili v prvem desetletju tega stoletja. Ti so bili zelo uspešni pri razumevanju človeškega jezika, prepoznavanju potreb in izvajanju dejanj za njihovo izpolnitev – na primer pri podajanju vnaprej določenega odgovora ali uporabi storitve tretje osebe.

### Generativna umetna inteligenca danes

Tako smo prišli do današnje generativne umetne inteligence, ki jo lahko razumemo kot podmnožico globokega učenja.

![UI, strojno učenje, globoko učenje in generativna umetna inteligenca](../../../translated_images/sl/AI-diagram.c391fa518451a40d.webp?WT.mc_id=academic-105485-koreyst)

Po desetletjih raziskav na področju umetne inteligence je nova arhitektura modela – imenovana _Transformer_ – presegla omejitve RNN in omogočila obdelavo veliko daljših besedilnih zaporedij. Transformerji temeljijo na mehanizmu pozornosti, ki modelu omogoča, da vhodnim podatkom pripiše različne uteži in »nameni več pozornosti« tistim, kjer je zbranih največ pomembnih informacij, ne glede na njihov vrstni red v besedilnem zaporedju.

Večina nedavnih generativnih modelov – znanih tudi kot veliki jezikovni modeli (LLM), saj delujejo z besedilnimi vhodi in izhodi – temelji prav na tej arhitekturi. Zanimivo pri teh modelih, ki so se učili na ogromnih količinah neoznačenih podatkov iz različnih virov, kot so knjige, članki in spletna mesta, je, da jih je mogoče prilagoditi širokemu naboru nalog in da ustvarjajo slovnično pravilno besedilo z nekaj ustvarjalnega pridiha. Ti modeli niso zgolj izjemno izboljšali zmožnosti stroja, da »razume« vhodno besedilo, temveč so mu omogočili tudi ustvarjanje izvirnih odgovorov v človeškem jeziku.

## Kako delujejo veliki jezikovni modeli?

V naslednjem poglavju bomo raziskali različne vrste generativnih modelov umetne inteligence. Za zdaj pa si oglejmo, kako delujejo veliki jezikovni modeli, zlasti OpenAI GPT (Generative Pre-trained Transformer) modeli.

- **Razčlenjevalnik na žetone: od besedila do števil**: Veliki jezikovni modeli kot vhod prejmejo besedilo in ustvarijo besedilo kot izhod. Ker pa gre za statistične modele, delujejo veliko bolje s števili kot z besedilnimi zaporedji. Zato vsak vhod pred uporabo v osrednjem modelu obdela razčlenjevalnik na žetone. Žeton je del besedila, sestavljen iz spremenljivega števila znakov, zato je glavna naloga razčlenjevalnika, da vhod razdeli na polje žetonov. Nato se vsakemu žetonu dodeli indeks, to je celoštevilski zapis prvotnega dela besedila.

![Primer razčlenitve na žetone](../../../translated_images/sl/tokenizer-example.80a5c151ee7d1bd4.webp?WT.mc_id=academic-105485-koreyst)

- **Napovedovanje izhodnih žetonov**: Če kot vhod podamo n žetonov (pri čemer se največja vrednost n razlikuje med modeli), lahko model kot izhod napove en žeton. Ta žeton se nato vključi v vhod naslednje ponovitve, pri čemer se vhodno okno postopoma povečuje. To izboljša uporabniško izkušnjo, saj uporabnik prejme en (ali več) stavkov kot odgovor. Zato ste morda opazili, da se ChatGPT včasih ustavi sredi stavka.

- **Izbiranje z uporabo porazdelitve verjetnosti**: Model izhodni žeton izbere glede na verjetnost, da se bo pojavil za trenutnim besedilnim zaporedjem. Model namreč na podlagi učenja izračuna porazdelitev verjetnosti za vse možne »naslednje žetone«. Vendar iz dobljene porazdelitve ni vedno izbran žeton z največjo verjetnostjo. Pri izbiri je prisotna tudi določena mera naključnosti, zato se model ne obnaša deterministično – za isti vhod ne dobimo vedno povsem enakega izhoda. Ta naključnost posnema ustvarjalno razmišljanje, njeno stopnjo pa je mogoče nastaviti s parametrom modela, imenovanim temperatura.

## Kako lahko naše zagonsko podjetje uporabi velike jezikovne modele?

Zdaj, ko bolje razumemo delovanje velikega jezikovnega modela, si oglejmo nekaj praktičnih primerov najpogostejših nalog, ki jih dobro opravlja, pri čemer imejmo v mislih naš poslovni scenarij.
Povedali smo, da je glavna zmožnost velikega jezikovnega modela _ustvarjanje besedila od začetka na podlagi besedilnega vnosa v naravnem jeziku_.

Kakšen pa je lahko besedilni vhod in izhod?
Vhod velikega jezikovnega modela imenujemo poziv, izhod pa dopolnitev. Ta izraz opisuje mehanizem, s katerim model ustvari naslednji žeton in dopolni trenutni vhod. Podrobno bomo raziskali, kaj je poziv in kako ga oblikovati, da bomo iz modela dobili kar največ. Za zdaj pa povejmo le, da poziv lahko vključuje:

- Eno **navodilo** ki določa vrsto izhoda, ki ga pričakujemo od modela. Navodilo lahko včasih vključuje primere ali dodatne podatke.

  1. Povzetek članka, knjige, mnenj o izdelku in drugega ter pridobivanje vpogledov iz nestrukturiranih podatkov.
    
    ![Primer povzemanja](../../../translated_images/sl/summarization-example.7b7ff97147b3d790.webp?WT.mc_id=academic-105485-koreyst)
  
  2. Ustvarjalno snovanje zamisli in oblikovanje članka, eseja, naloge ali česa drugega.
      
     ![Primer ustvarjalnega pisanja](../../../translated_images/sl/creative-writing-example.e24a685b5a543ad1.webp?WT.mc_id=academic-105485-koreyst)

- Eno **vprašanje**, zastavljeno v obliki pogovora z agentom.
  
  ![Primer pogovora](../../../translated_images/sl/conversation-example.60c2afc0f595fa59.webp?WT.mc_id=academic-105485-koreyst)

- Delček **besedila za dopolnitev**, ki posredno pomeni prošnjo za pomoč pri pisanju.
  
  ![Primer dopolnjevanja besedila](../../../translated_images/sl/text-completion-example.cbb0f28403d42752.webp?WT.mc_id=academic-105485-koreyst)

- Delček **kode** skupaj s prošnjo, naj jo model pojasni in dokumentira, ali komentar, ki ga prosi, naj ustvari del kode za določeno nalogo.
  
  ![Primer programiranja](../../../translated_images/sl/coding-example.50ebabe8a6afff20.webp?WT.mc_id=academic-105485-koreyst)

Zgornji primeri so precej preprosti in ne prikazujejo vseh zmožnosti velikih jezikovnih modelov. Njihov namen je pokazati možnosti uporabe generativne umetne inteligence, zlasti, a ne samo, v izobraževalnem okolju.

Poleg tega izhod generativnega modela umetne inteligence ni popoln, ustvarjalnost modela pa lahko včasih deluje v njegovo škodo. Rezultat je lahko kombinacija besed, ki jo človek razume kot popačeno resničnost, ali pa žaljiva vsebina. Generativna umetna inteligenca ni inteligentna – vsaj ne v širšem pomenu inteligence, ki vključuje kritično in ustvarjalno sklepanje ali čustveno inteligenco. Ni deterministična in ji ne gre zaupati, saj lahko izmišljene navedbe, vsebine in trditve združuje s pravilnimi informacijami ter jih podaja prepričljivo in samozavestno. V naslednjih lekcijah bomo obravnavali vse te omejitve in si ogledali, kako jih lahko ublažimo.

## Naloga

Vaša naloga je, da več preberete o [generativni umetni inteligenci](https://en.wikipedia.org/wiki/Generative_artificial_intelligence?WT.mc_id=academic-105485-koreyst) in poskusite najti področje, na katerem bi jo uvedli, čeprav je tam danes še ni. V čem bi se njen vpliv razlikoval od dosedanjega načina dela? Bi lahko z njo naredili kaj, česar prej niste mogli, ali bi bili hitrejši? Napišite 300-besedni povzetek o tem, kako bi bilo videti vaše sanjsko zagonsko podjetje na področju umetne inteligence. Vključite naslove, kot so »Težava«, »Kako bi uporabil/-a UI«, »Vpliv« in po želji tudi poslovni načrt.

Če ste opravili to nalogo, ste morda celo pripravljeni, da se prijavite v Microsoftov inkubator, [Microsoft for Startups Founders Hub](https://www.microsoft.com/startups?WT.mc_id=academic-105485-koreyst) ponujamo dobroimetje za Azure in OpenAI, mentorstvo ter še veliko več – oglejte si ponudbo!

## Preverjanje znanja

Kaj drži za velike jezikovne modele?

1. Vsakič dobite povsem enak odgovor.
1. Vse opravijo brezhibno, odlično seštevajo, ustvarjajo delujočo kodo itd.
1. Odgovor se lahko razlikuje, tudi če uporabite isti poziv. Model je odličen tudi za pripravo prve različice besedila ali kode, vendar morate rezultate še izboljšati.

A: 3. Veliki jezikovni model ni determinističen, zato se odgovori razlikujejo. Vendar lahko odstopanja nadzorujete z nastavitvijo temperature. Prav tako ne pričakujte, da bo vse opravil brezhibno. Njegova naloga je prevzeti večino dela, kar pogosto pomeni, da dobite dober prvi osnutek, ki ga morate postopoma izboljševati.

## Odlično opravljeno! Nadaljujte svojo pot

Po zaključku te lekcije si oglejte našo zbirko [učnih vsebin o generativni umetni inteligenci](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še poglobite svoje znanje o generativni umetni inteligenci!

Pojdite na 2. lekcijo, v kateri si bomo ogledali, kako [raziskati in primerjati različne vrste velikih jezikovnih modelov](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->