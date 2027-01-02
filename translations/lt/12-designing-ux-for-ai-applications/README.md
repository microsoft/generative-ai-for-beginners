# DI programų UX projektavimas

[![DI programų UX projektavimas](../../../translated_images/lt/12-lesson-banner.c53c3c7c802e8f56.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/VKbCejSICA8?si=MKj7GQYHfXRZyWW6)

> _(Spustelėkite aukščiau esantį paveikslėlį, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

Naudotojo patirtis yra labai svarbus programėlių kūrimo aspektas. Naudotojai turi galėti efektyviai naudotis jūsų programėle, kad atliktų užduotis. Efektyvumas yra svarbus, tačiau taip pat reikia kurti programėles, kuriomis galėtų naudotis visi, kad jos būtų _prieinamos_. Šiame skyriuje daugiausia dėmesio skirsime šiai sričiai, kad galiausiai sukurtumėte programėlę, kuria žmonės galėtų ir norėtų naudotis.

## Įvadas

Naudotojo patirtis – tai, kaip naudotojas sąveikauja su konkrečiu produktu ar paslauga ir jais naudojasi, nesvarbu, ar tai būtų sistema, įrankis, ar dizainas. Kurdami dirbtinio intelekto (AI) programas, kūrėjai rūpinasi ne tik veiksminga naudotojo patirtimi, bet ir etika. Šioje pamokoje aptarsime, kaip kurti dirbtinio intelekto programas, atitinkančias naudotojų poreikius.

Pamokoje aptarsime šias sritis:

- Įvadas į naudotojo patirtį ir naudotojų poreikių supratimas
- Patikimų ir skaidrių DI programų kūrimas
- Bendradarbiavimą ir grįžtamąjį ryšį skatinančių DI programų kūrimas

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Suprasti, kaip kurti naudotojų poreikius atitinkančias DI programas.
- Kurti pasitikėjimą ir bendradarbiavimą skatinančias DI programas.

### Būtinosios žinios

Skirkite laiko ir daugiau paskaitykite apie [naudotojo patirtį ir dizaino mąstyseną.](https://learn.microsoft.com/training/modules/ux-design?WT.mc_id=academic-105485-koreyst)

## Įvadas į naudotojo patirtį ir naudotojų poreikių supratimas

Mūsų išgalvotame švietimo startuolyje turime dvi pagrindines naudotojų grupes – mokytojus ir mokinius. Kiekviena iš jų turi savitų poreikių. Į naudotoją orientuotas dizainas teikia pirmenybę naudotojui ir užtikrina, kad produktai būtų aktualūs bei naudingi tiems, kam jie skirti.

Kad naudotojo patirtis būtų gera, programa turi būti **naudinga, patikima, prieinama ir maloni** naudoti.

### Naudojimo patogumas

Naudingumas reiškia, kad programos funkcijos atitinka jos paskirtį, pavyzdžiui, automatizuoja darbų vertinimą arba kuria korteles, skirtas kartotis. Darbų vertinimą automatizuojanti programa turėtų gebėti tiksliai ir veiksmingai įvertinti mokinių darbus pagal iš anksto nustatytus kriterijus. Panašiai, kartojimuisi skirtas korteles kurianti programa turėtų, remdamasi turimais duomenimis, sudaryti aktualius ir įvairius klausimus.

### Patikimumas

Patikimumas reiškia, kad programa gali nuosekliai ir be klaidų atlikti savo užduotį. Tačiau DI, kaip ir žmonės, nėra tobulas ir gali klysti. Programose gali pasitaikyti klaidų ar netikėtų situacijų, kurioms ištaisyti ar išspręsti reikia žmogaus įsikišimo. Kaip sprendžiate klaidas? Paskutiniame šios pamokos skyriuje aptarsime, kaip kuriamos bendradarbiavimą ir grįžtamąjį ryšį palaikančios DI sistemos bei programos.

### Prieinamumas

Prieinamumas reiškia, kad naudotojo patirtis pritaikoma įvairių gebėjimų naudotojams, įskaitant žmones su negalia, ir niekas nepaliekamas nuošalyje. Laikantis prieinamumo gairių ir principų, DI sprendimai tampa įtraukesni, patogesni naudoti ir naudingesni visiems.

### Malonumas naudotis

Malonumas naudotis reiškia, kad programa teikia džiaugsmą. Patraukli naudotojo patirtis gali teigiamai paveikti naudotoją, paskatinti jį vėl naudotis programa ir padidinti įmonės pajamas.

![paveikslėlis, iliustruojantis DI naudotojo patirties aspektus](../../../translated_images/lt/uxinai.d5b4ed690f5cefff.webp?WT.mc_id=academic-105485-koreyst)

Ne kiekvieną iššūkį galima išspręsti pasitelkus DI. DI papildo naudotojo patirtį, pavyzdžiui, automatizuoja rankines užduotis arba pritaiko patirtį konkrečiam naudotojui.

## Patikimų ir skaidrių DI programų kūrimas

Kuriant DI programas labai svarbu pelnyti pasitikėjimą. Pasitikėjimas užtikrina, kad naudotojas tikėtųsi, jog programa atliks darbą, nuosekliai pateiks rezultatus ir kad šie rezultatai atitiks jo poreikius. Šioje srityje kyla nepasitikėjimo ir pernelyg didelio pasitikėjimo rizika. Nepasitikėjimas kyla tuomet, kai naudotojas mažai pasitiki DI sistema arba ja visai nepasitiki, todėl atmeta jūsų programą. Pernelyg didelis pasitikėjimas kyla tuomet, kai naudotojas pervertina DI sistemos galimybes ir pernelyg ja pasikliauja. Pavyzdžiui, jei automatizuota vertinimo sistema pernelyg pasitikima, mokytojas gali nepatikrinti dalies darbų ir neįsitikinti, ar sistema tinkamai juos įvertino. Dėl to mokiniai gali gauti neteisingus ar netikslius įvertinimus arba prarasti galimybę gauti grįžtamąjį ryšį ir tobulėti.

Du būdai užtikrinti, kad pasitikėjimas būtų neatsiejama dizaino dalis, yra paaiškinamumas ir kontrolė.

### Paaiškinamumas

Kai DI padeda priimti sprendimus, pavyzdžiui, perduodant žinias ateities kartoms, labai svarbu, kad mokytojai ir tėvai suprastų, kaip priimami DI sprendimai. Tai ir yra paaiškinamumas – supratimas, kaip DI programos priima sprendimus. Kuriant paaiškinamas programas, pateikiama išsami informacija, parodanti, kaip DI gavo rezultatą. Naudotojai turi žinoti, kad rezultatą sugeneravo DI, o ne žmogus. Pavyzdžiui, užuot sakę „Pradėkite pokalbį su savo mokytoju dabar“, sakykite „Naudokitės DI mokytoju, kuris prisitaiko prie jūsų poreikių ir padeda mokytis jums tinkamu tempu“.

![programėlės pradinis puslapis su aiškia DI programų paaiškinamumo iliustracija](../../../translated_images/lt/explanability-in-ai.134426a96b498fbf.webp?WT.mc_id=academic-105485-koreyst)

Kitas pavyzdys – tai, kaip DI naudoja naudotojų ir asmens duomenis. Pavyzdžiui, naudotojo, kurio vaidmuo yra mokinys, galimybės gali būti ribojamos atsižvelgiant į jo vaidmenį. DI gali neatskleisti atsakymų į klausimus, bet gali padėti naudotojui pačiam apgalvoti, kaip išspręsti užduotį.

![DI atsako į klausimus atsižvelgdamas į naudotojo vaidmenį](../../../translated_images/lt/solving-questions.b7dea1604de0cbd2.webp?WT.mc_id=academic-105485-koreyst)

Dar viena svarbi paaiškinamumo dalis – paaiškinimų supaprastinimas. Mokiniai ir mokytojai gali nebūti DI ekspertai, todėl paaiškinimai apie tai, ką programa gali arba ko negali, turėtų būti paprasti ir lengvai suprantami.

![supaprastinti paaiškinimai apie DI galimybes](../../../translated_images/lt/simplified-explanations.4679508a406c3621.webp?WT.mc_id=academic-105485-koreyst)

### Kontrolė

Generatyvusis DI leidžia naudotojui bendradarbiauti su DI: pavyzdžiui, naudotojas gali keisti užklausas ir gauti skirtingus rezultatus. Be to, sugeneravus rezultatą, naudotojai turėtų galėti jį pakeisti ir taip jausti, kad kontroliuoja procesą. Pavyzdžiui, naudodamiesi „Microsoft Copilot“ ((anksčiau „Bing Chat“)), galite pritaikyti užklausą pagal formatą, toną ir ilgį. Taip pat galite keisti rezultatą, kaip parodyta toliau:

![„Bing“ paieškos rezultatai su užklausos ir rezultato keitimo parinktimis](../../../translated_images/lt/bing1.293ae8527dbe2789.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

Dar viena „Microsoft Copilot“ funkcija, suteikianti naudotojui programos kontrolę, yra galimybė pasirinkti, ar leisti DI naudoti duomenis. Naudodamasis mokyklos programa, mokinys gali norėti kartojimuisi naudoti savo užrašus ir mokytojų medžiagą.

![„Bing“ paieškos rezultatai su užklausos ir rezultato keitimo parinktimis](../../../translated_images/lt/bing2.309f4845528a88c2.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

> Kuriant DI programas svarbu veikti apgalvotai, kad naudotojai pernelyg nepasitikėtų sistema ir nesusikurtų nerealių lūkesčių dėl jos galimybių. Vienas iš būdų tai užtikrinti – sukurti tam tikrą atotrūkį tarp užklausų ir rezultatų. Priminkite naudotojui, kad tai yra DI, o ne kitas žmogus

## Bendradarbiavimą ir grįžtamąjį ryšį skatinančių DI programų kūrimas

Kaip jau minėta, generatyvusis DI leidžia naudotojui bendradarbiauti su DI. Dažniausiai naudotojas pateikia užklausą, o DI sugeneruoja rezultatą. O kas, jei rezultatas neteisingas? Kaip programa sprendžia pasitaikančias klaidas? Ar DI kaltina naudotoją, ar skiria laiko klaidai paaiškinti?

DI programos turėtų būti kuriamos taip, kad galėtų priimti grįžtamąjį ryšį ir pačios jį teikti. Tai ne tik padeda tobulinti DI sistemą, bet ir stiprina naudotojų pasitikėjimą. Kuriant programą reikėtų numatyti grįžtamojo ryšio galimybę, pavyzdžiui, paprastą teigiamą arba neigiamą įvertinimą.

Kitas būdas tai spręsti – aiškiai nurodyti sistemos galimybes ir apribojimus. Jei naudotojas suklysta ir paprašo to, ko DI negali atlikti, taip pat turėtų būti numatytas būdas į tai reaguoti, kaip parodyta toliau.

![Grįžtamojo ryšio teikimas ir klaidų sprendimas](../../../translated_images/lt/feedback-loops.7955c134429a9466.webp?WT.mc_id=academic-105485-koreyst)

Sistemos klaidos yra dažnos programose, kuriose naudotojui gali prireikti pagalbos dėl informacijos, nepatenkančios į DI kompetencijos sritį, arba kuriose gali būti ribojamas klausimų/ar temų, kurių santraukas naudotojas gali generuoti, skaičius. Pavyzdžiui, DI programa, išmokyta naudojant ribotų temų, pavyzdžiui, istorijos ir matematikos, duomenis, gali nesugebėti atsakyti į geografijos klausimus. Norint to išvengti, DI sistema gali atsakyti taip: „Atsiprašome, mūsų produktas buvo išmokytas naudojant šių dalykų duomenis: .... Todėl negaliu atsakyti į jūsų klausimą.“

DI programos nėra tobulos, todėl jose neišvengiamai pasitaiko klaidų. Kurdami programas, turėtumėte sudaryti sąlygas naudotojams pateikti grįžtamąjį ryšį ir užtikrinti paprastą, lengvai paaiškinamą klaidų tvarkymą.

## Užduotis

Pasirinkite bet kurią iki šiol sukurtą DI programėlę ir apsvarstykite, kaip joje įgyvendinti šiuos veiksmus:

- **Malonumas naudotis:** Pagalvokite, kaip galėtumėte padaryti programėlę malonesnę naudoti. Ar visur pateikiate paaiškinimus? Ar skatinate naudotoją tyrinėti? Kaip formuluojate klaidų pranešimus?

- **Naudojimo patogumas:** Kuriate žiniatinklio programėlę? Pasirūpinkite, kad joje būtų galima naršyti ir pele, ir klaviatūra.

- **Pasitikėjimas ir skaidrumas:** Visiškai nepasitikėkite DI ir jo rezultatais – apsvarstykite, kaip įtraukti žmogų, kuris patikrintų rezultatą. Taip pat pagalvokite apie kitus būdus pasitikėjimui ir skaidrumui užtikrinti ir juos įgyvendinkite.

- **Kontrolė:** Suteikite naudotojui galimybę valdyti programai teikiamus duomenis. DI programoje įdiekite galimybę pasirinkti, ar dalyvauti renkant duomenis.

<!-- ## [Post-lecture quiz](../../../12-designing-ux-for-ai-applications/quiz-url) -->

## Tęskite mokymąsi!

Baigę šią pamoką, peržiūrėkite mūsų [generatyviojo DI mokymosi rinkinį](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir toliau gilinkite žinias apie generatyvųjį DI!

Pereikite prie 13-osios pamokos, kurioje aptarsime, kaip [apsaugoti DI programas](../13-securing-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->