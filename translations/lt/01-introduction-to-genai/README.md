# Generatyvinio DI ir didžiųjų kalbos modelių įvadas

[![Generatyvinio DI ir didžiųjų kalbos modelių įvadas](../../../translated_images/lt/01-lesson-banner.2424cfd092f43366.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/lFXQkBvEe0o?si=6ZBcQTwLJJDpnX0K)

_(Spustelėkite aukščiau esantį vaizdą, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

Generatyvinis dirbtinis intelektas – tai dirbtinis intelektas, galintis generuoti tekstą, vaizdus ir kitokio pobūdžio turinį. Ši technologija ypatinga tuo, kad ji demokratizuoja DI: ja gali naudotis bet kas, tereikia pateikti tekstinę užklausą – sakinį, parašytą natūralia kalba. Norint nuveikti ką nors naudingo, nereikia mokytis tokios kalbos kaip Java ar SQL. Tereikia išreikšti mintį savo kalba, nurodyti, ko norite, ir DI modelis pateiks pasiūlymą. Šios technologijos taikymo galimybės ir poveikis yra didžiuliai: per kelias sekundes galite rašyti ar suprasti ataskaitas, kurti programas ir dar daugiau.

Šioje mokymo programoje nagrinėsime, kaip mūsų startuolis pasitelkia generatyvinį DI ir atveria naujas galimybes švietimo srityje, taip pat kaip sprendžiame neišvengiamus iššūkius, susijusius su socialinėmis šios technologijos taikymo pasekmėmis ir jos ribotumu.

## Įvadas

Šioje pamokoje aptarsime:

- Verslo scenarijaus įvadą: mūsų startuolio idėją ir misiją.
- Generatyvinį DI ir tai, kaip susiklostė dabartinė technologijų aplinka.
- Didžiojo kalbos modelio veikimo principus.
- Pagrindines didžiųjų kalbos modelių galimybes ir praktinius jų taikymo atvejus.

## Mokymosi tikslai

Baigę šią pamoką suprasite:

- Kas yra generatyvinis DI ir kaip veikia didieji kalbos modeliai.
- Kaip galite pasitelkti didžiuosius kalbos modelius įvairiems atvejams, daugiausia dėmesio skirdami švietimui.

## Scenarijus: mūsų švietimo startuolis

Generatyvinis dirbtinis intelektas (DI) yra pažangiausia DI technologija, praplečianti tai, kas kadaise atrodė neįmanoma, ribas. Generatyvinio DI modeliai turi įvairių galimybių ir gali būti taikomi įvairiai, tačiau šioje mokymo programoje aptarsime, kaip jie keičia švietimą, pasitelkdami išgalvotą startuolį. Šį startuolį vadinsime _mūsų startuoliu_. Mūsų startuolis veikia švietimo srityje, o jo ambicinga misija –

> _didinti mokymosi prieinamumą visame pasaulyje, užtikrinti lygias galimybes įgyti išsilavinimą ir teikti kiekvienam besimokančiajam individualizuotą, jo poreikius atitinkančią mokymosi patirtį_.

Mūsų startuolio komanda supranta, kad šio tikslo nepasieks nepasitelkusi vieno galingiausių šiuolaikinių įrankių – didžiųjų kalbos modelių (DKM).

Tikimasi, kad generatyvinis DI iš esmės pakeis tai, kaip šiandien mokomės ir mokome: mokiniai galės visą parą naudotis virtualiais mokytojais, teikiančiais gausybę informacijos ir pavyzdžių, o mokytojai – pasitelkti novatoriškus įrankius mokinių pažangai vertinti ir grįžtamajam ryšiui teikti.

![Penki jauni mokiniai žiūri į monitorių – DALLE2 sukurtas vaizdas](../../../translated_images/lt/students-by-DALLE2.b70fddaced1042ee.webp?WT.mc_id=academic-105485-koreyst)

Pradėkime nuo kelių pagrindinių sąvokų ir terminų, kuriuos vartosime visoje mokymo programoje.

## Kaip atsirado generatyvinis DI?

Nepaisant nepaprasto _susižavėjimo_ pastaruoju metu paskelbus apie generatyvinio DI modelius, ši technologija kuriama jau dešimtmečius – pirmieji tyrimai pradėti dar septintajame dešimtmetyje. Dabar DI jau pasižymi žmogaus pažintiniais gebėjimais, pavyzdžiui, geba palaikyti pokalbį, kaip tai daro [OpenAI ChatGPT](https://openai.com/chatgpt) arba [Microsoft Copilot](https://copilot.microsoft.com/?WT.mc_id=academic-105485-koreyst), kuris taip pat naudoja GPT modelį pokalbių funkciją turinčiai paieškai žiniatinklyje.

Šiek tiek grįžkime į praeitį: pirmieji DI prototipai buvo tekstu bendraujantys pokalbių robotai. Jie rėmėsi ekspertų grupės parengta žinių baze, kuri buvo perkelta į kompiuterį. Atsakymai iš žinių bazės būdavo parenkami pagal įvesties tekste esančius raktinius žodžius.
Tačiau netrukus paaiškėjo, kad toks tekstu bendraujančių pokalbių robotų metodas nėra lengvai pritaikomas didesniu mastu.

### Statistinis požiūris į DI: mašininis mokymasis

Lūžis įvyko dešimtajame dešimtmetyje, kai tekstų analizei pradėtas taikyti statistinis metodas. Taip buvo sukurti nauji algoritmai, vadinami mašininio mokymosi algoritmais, gebantys iš duomenų išmokti šablonus be aiškaus programavimo. Šis metodas leidžia mašinoms imituoti žmogaus gebėjimą suprasti kalbą: statistinis modelis mokomas naudojant teksto ir etikečių poras, todėl gali priskirti nežinomam įvesties tekstui iš anksto apibrėžtą etiketę, nurodančią pranešimo tikslą.

### Neuroniniai tinklai ir šiuolaikiniai virtualieji asistentai

Pastaraisiais metais tobulėjanti aparatinė įranga, galinti apdoroti vis didesnius duomenų kiekius ir atlikti sudėtingesnius skaičiavimus, paskatino DI tyrimus ir pažangių mašininio mokymosi algoritmų, vadinamų neuroniniais tinklais arba giluminio mokymosi algoritmais, kūrimą.

Neuroniniai tinklai (o ypač pasikartojantieji neuroniniai tinklai – RNN) gerokai patobulino natūraliosios kalbos apdorojimą ir leido prasmingiau perteikti teksto reikšmę, atsižvelgiant į žodžio kontekstą sakinyje.

Ši technologija buvo naudojama virtualiuosiuose asistentuose, atsiradusiuose pirmąjį naujojo amžiaus dešimtmetį. Jie puikiai gebėjo suprasti žmogaus kalbą, atpažinti poreikį ir atlikti veiksmą jam patenkinti – pavyzdžiui, pateikti iš anksto parengtą atsakymą arba pasinaudoti trečiosios šalies paslauga.

### Generatyvinis DI šiandien

Taip atėjome iki šiandienos generatyvinio DI, kurį galima laikyti giluminio mokymosi poaibiu.

![DI, mašininis mokymasis, giluminis mokymasis ir generatyvinis DI](../../../translated_images/lt/AI-diagram.c391fa518451a40d.webp?WT.mc_id=academic-105485-koreyst)

Po dešimtmečius trukusių DI srities tyrimų atsirado nauja modelio architektūra, vadinama _Transformer_ – ji įveikė RNN apribojimus, nes gali apdoroti daug ilgesnes tekstų sekas. Transformeriai pagrįsti dėmesio mechanizmu, leidžiančiu modeliui skirtingai įvertinti gaunamus duomenis ir „skirti daugiau dėmesio“ ten, kur sutelkta svarbiausia informacija, neatsižvelgiant į jos vietą teksto sekoje.

Dauguma naujausių generatyvinio DI modelių, dar vadinamų didžiaisiais kalbos modeliais (DKM), nes jie apdoroja tekstinę įvestį ir generuoja tekstinę išvestį, iš tiesų pagrįsti šia architektūra. Įdomu tai, kad šie modeliai, mokomi naudojant didžiulius kiekius nepažymėtų duomenų iš įvairių šaltinių, pavyzdžiui, knygų, straipsnių ir svetainių, gali būti pritaikomi įvairiausioms užduotims ir generuoti gramatiškai taisyklingą, kūrybiškumo įspūdį darantį tekstą. Taigi jie ne tik nepaprastai pagerino mašinos gebėjimą „suprasti“ įvesties tekstą, bet ir suteikė jai galimybę kurti originalius atsakymus žmonių kalba.

## Kaip veikia didieji kalbos modeliai?

Kitame skyriuje aptarsime įvairių tipų generatyvinio DI modelius, o dabar panagrinėkime, kaip veikia didieji kalbos modeliai, daugiausia dėmesio skirdami OpenAI GPT (generatyvinių iš anksto apmokytų transformerių) modeliams.

- **Tokenizatorius: teksto pavertimas skaičiais**: Didieji kalbos modeliai gauna tekstą kaip įvestį ir generuoja tekstą kaip išvestį. Tačiau būdami statistiniai modeliai, jie daug geriau apdoroja skaičius nei tekstų sekas. Todėl prieš perduodant bet kokią įvestį pagrindiniam modeliui, ją apdoroja tokenizatorius. Tokenas – tai teksto dalis, sudaryta iš kintamo simbolių skaičiaus, todėl pagrindinė tokenizatoriaus užduotis yra suskaidyti įvestį į tokenų masyvą. Tada kiekvienas tokenas susiejamas su tokeno indeksu – sveikuoju skaičiumi, koduojančiu pradinę teksto dalį.

![Tokenizavimo pavyzdys](../../../translated_images/lt/tokenizer-example.80a5c151ee7d1bd4.webp?WT.mc_id=academic-105485-koreyst)

- **Išvesties tokenų numatymas**: Gavęs n tokenų kaip įvestį (didžiausia n reikšmė skiriasi priklausomai nuo modelio), modelis gali numatyti vieną išvesties tokeną. Tada šis tokenas įtraukiamas į kitos iteracijos įvestį. Taip nuolat plečiamas konteksto langas, o naudotojo patirtis gerėja, nes atsakymas pateikiamas po vieną (arba kelis) sakinius. Todėl, jei kada nors naudojotės ChatGPT, galbūt pastebėjote, kad kartais atrodo, jog jis sustoja sakinio viduryje.

- **Atrankos procesas ir tikimybių pasiskirstymas**: Išvesties tokeną modelis parenka pagal tikimybę, kad jis bus pateiktas po esamos teksto sekos. Taip yra todėl, kad, remdamasis mokymu, modelis apskaičiuoja visų galimų „kitų tokenų“ tikimybių pasiskirstymą. Tačiau parenkamas ne visada didžiausią tikimybę turintis tokenas. Atrankai suteikiama tam tikra atsitiktinumo dalis, todėl modelis veikia nedeterminuotai – gavę tą pačią įvestį, ne visada gausime visiškai tokią pačią išvestį. Šis atsitiktinumas įtraukiamas siekiant imituoti kūrybinį mąstymą, o jį galima reguliuoti modelio parametru, vadinamu temperatūra.

## Kaip mūsų startuolis gali pasitelkti didžiuosius kalbos modelius?

Dabar, kai geriau suprantame, kaip veikia didysis kalbos modelis, aptarkime keletą praktinių pavyzdžių ir dažniausių užduočių, kurias šie modeliai atlieka gana gerai, atsižvelgdami į mūsų verslo scenarijų.
Minėjome, kad pagrindinė didžiojo kalbos modelio galimybė yra _generuoti tekstą nuo nulio, pradedant natūralia kalba parašyta tekstine įvestimi_.

Tačiau kokia gali būti tekstinė įvestis ir išvestis?
Didžiojo kalbos modelio įvestis vadinama užklausa, o išvestis – tęsinys. Šis terminas apibūdina modelio veikimo principą: generuoti kitą tokeną, kad būtų pratęsta esama įvestis. Išsamiai aptarsime, kas yra užklausa ir kaip ją sukurti, kad modelį panaudotume kuo veiksmingiau. O kol kas pasakykime, kad užklausoje gali būti:

- nurodymas, **instrukcija,** apibrėžianti, kokio tipo išvesties tikimės iš modelio. Kartais instrukcijoje gali būti pateikta pavyzdžių arba papildomų duomenų.

  1. Straipsnio, knygos ar produktų apžvalgų santrauka ir kita, taip pat nestruktūruotų duomenų įžvalgų ištraukimas.
    
    ![Apibendrinimo pavyzdys](../../../translated_images/lt/summarization-example.7b7ff97147b3d790.webp?WT.mc_id=academic-105485-koreyst)
  
  2. Kūrybinės idėjos ir straipsnio, esė, užduoties ar kito teksto kūrimas.
      
     ![Kūrybinio rašymo pavyzdys](../../../translated_images/lt/creative-writing-example.e24a685b5a543ad1.webp?WT.mc_id=academic-105485-koreyst)

- klausimas, **klausimas,**, pateiktas agentui pokalbio forma.
  
  ![Pokalbio pavyzdys](../../../translated_images/lt/conversation-example.60c2afc0f595fa59.webp?WT.mc_id=academic-105485-koreyst)

- teksto dalis, **kurią reikia pratęsti,**, netiesiogiai prašanti pagalbos rašant.
  
  ![Teksto pratęsimo pavyzdys](../../../translated_images/lt/text-completion-example.cbb0f28403d42752.webp?WT.mc_id=academic-105485-koreyst)

- kodo **kodo** dalis, kurią prašoma paaiškinti ir dokumentuoti, arba komentaras, kuriuo prašoma sugeneruoti konkrečią užduotį atliekantį kodo fragmentą.
  
  ![Programavimo pavyzdys](../../../translated_images/lt/coding-example.50ebabe8a6afff20.webp?WT.mc_id=academic-105485-koreyst)

Pirmiau pateikti pavyzdžiai yra gana paprasti ir jais nesiekiama išsamiai pademonstruoti visų didžiųjų kalbos modelių galimybių. Jais norima parodyti generatyvinio DI naudojimo potencialą, ypač, bet ne tik, švietimo srityje.

Be to, generatyvinio DI modelio išvestis nėra tobula, o kartais modelio kūrybiškumas gali pakenkti rezultatui: žmogus gali interpretuoti sugeneruotą žodžių derinį kaip tikrovės iškraipymą arba jis gali būti įžeidus. Generatyvinis DI nėra protingas – bent jau pagal platesnę intelekto sampratą, apimančią kritinį ir kūrybinį mąstymą bei emocinį intelektą. Jis veikia nedeterminuotai ir nėra patikimas, nes išgalvota informacija, pavyzdžiui, klaidingos nuorodos, turinys ir teiginiai, gali būti pateikta kartu su teisinga informacija įtikinamai ir užtikrintai. Tolesnėse pamokose aptarsime visus šiuos apribojimus ir sužinosime, kaip galime sumažinti jų poveikį.

## Užduotis

Jūsų užduotis – daugiau paskaityti apie [generatyvinį DI](https://en.wikipedia.org/wiki/Generative_artificial_intelligence?WT.mc_id=academic-105485-koreyst) ir pabandyti nustatyti sritį, kurioje šiandien, jūsų manymu, būtų naudinga taikyti generatyvinį DI, nors jis ten dar nenaudojamas. Kuo skirtųsi jo poveikis, palyginti su senuoju metodu? Ar galėtumėte nuveikti tai, ko anksčiau negalėjote, o gal tiesiog greičiau? Parašykite 300 žodžių santrauką apie tai, kaip atrodytų jūsų svajonių DI startuolis. Įtraukite tokias antraštes kaip „Problema“, „Kaip naudočiau DI“, „Poveikis“ ir, jei norite, verslo planą.

Jei atlikote šią užduotį, galbūt jau esate pasirengę teikti paraišką į Microsoft inkubatorių [Microsoft for Startups Founders Hub](https://www.microsoft.com/startups?WT.mc_id=academic-105485-koreyst) – siūlome Azure ir OpenAI kreditų, mentorystės ir dar daugiau. Sužinokite plačiau!

## Žinių patikrinimas

Kuris teiginys apie didžiuosius kalbos modelius yra teisingas?

1. Kiekvieną kartą gaunate lygiai tokį patį atsakymą.
1. Jie viską atlieka nepriekaištingai: puikiai sudeda skaičius, sukuria veikiantį kodą ir pan.
1. Atsakymas gali skirtis net naudojant tą pačią užklausą. Modelis taip pat puikiai tinka pirmam teksto ar kodo juodraščiui parengti. Tačiau rezultatą reikia tobulinti.

A: 3. DKM veikia nedeterminuotai, todėl atsakymai skiriasi, tačiau jų kintamumą galite valdyti temperatūros nustatymu. Taip pat nereikėtų tikėtis, kad modelis viską atliks nepriekaištingai. Jis skirtas atlikti didžiąją dalį darbo, todėl dažnai gausite gerą pirmąjį variantą, kurį reikės palaipsniui tobulinti.

## Puikiai padirbėta! Tęskite kelionę

Baigę šią pamoką, peržiūrėkite mūsų [Generatyvinio DI mokymosi medžiagos rinkinį](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir toliau gilinkite žinias apie generatyvinį DI!

Pereikite prie 2 pamokos, kurioje aptarsime, kaip [išnagrinėti ir palyginti skirtingus DKM tipus](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->