# Generatyviniu DI paremtų pokalbių programų kūrimas

[![Generatyviniu DI paremtų pokalbių programų kūrimas](../../../translated_images/lt/07-lesson-banner.a279b937f2843833.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/R9V0ZY1BEQo?si=IHuU-fS9YWT8s4sA)

> _(Spustelėkite pirmiau esantį vaizdą, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

Dabar, kai jau matėme, kaip kurti tekstą generuojančias programas, panagrinėkime pokalbių programas.

Pokalbių programos tapo mūsų kasdienio gyvenimo dalimi ir atlieka daugiau funkcijų nei vien padeda palaikyti neįpareigojantį pokalbį. Jos yra neatsiejama klientų aptarnavimo, techninės pagalbos ir net pažangių konsultavimo sistemų dalis. Tikėtina, kad visai neseniai esate gavę pagalbos iš pokalbių programos. Į šias platformas integruojant vis pažangesnes technologijas, pavyzdžiui, generatyvinį DI, didėja ir jų sudėtingumas, o kartu daugėja iššūkių.

Turime atsakyti į kelis klausimus:

- **Programos kūrimas**. Kaip veiksmingai kurti ir sklandžiai integruoti šias DI pagrįstas programas konkretiems naudojimo atvejams?
- **Stebėsena**. Kaip, įdiegę programas, galime stebėti jų veikimą ir užtikrinti aukščiausią kokybę tiek funkcionalumo, tiek atitikties [šešiems atsakingo DI principams](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst)?

Vis labiau įžengdami į automatizavimo ir sklandžios žmogaus bei mašinos sąveikos amžių, turime suprasti, kaip generatyvinis DI keičia pokalbių programų apimtį, gilumą ir pritaikomumą. Šioje pamokoje nagrinėsime architektūros aspektus, palaikančius šias sudėtingas sistemas, aptarsime jų pritaikymo konkrečios srities užduotims metodus ir įvertinsime metrikas bei aspektus, svarbius siekiant užtikrinti atsakingą DI diegimą.

## Įvadas

Šioje pamokoje aptariama:

- Veiksmingo pokalbių programų kūrimo ir integravimo būdai.
- Kaip pritaikyti programas ir jas tiksliai suderinti.
- Pokalbių programų veiksmingos stebėsenos strategijos ir aspektai.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Apibūdinti aspektus, į kuriuos reikia atsižvelgti kuriant pokalbių programas ir integruojant jas į esamas sistemas.
- Pritaikyti pokalbių programas konkretiems naudojimo atvejams.
- Nustatyti pagrindines metrikas ir aspektus, padedančius veiksmingai stebėti ir palaikyti DI pagrįstų pokalbių programų kokybę.
- Užtikrinti, kad pokalbių programose DI būtų naudojamas atsakingai.

## Generatyvinio DI integravimas į pokalbių programas

Generatyvinis DI padeda pokalbių programoms tobulėti ne vien dėl didesnio jų išmanumo – svarbu optimizuoti jų architektūrą, našumą ir naudotojo sąsają, kad naudotojams būtų suteikta kokybiška patirtis. Tam reikia nagrinėti architektūros pagrindus, API integravimą ir naudotojo sąsajos aspektus. Šiame skyriuje pateikiamas išsamus vadovas, padėsiantis susigaudyti šiose sudėtingose srityse, nesvarbu, ar integruojate programas į esamas sistemas, ar kuriate jas kaip atskiras platformas.

Baigę šį skyrių turėsite reikiamų žinių, kad galėtumėte veiksmingai kurti ir integruoti pokalbių programas.

### Pokalbių robotas ar pokalbių programa?

Prieš pradėdami kurti pokalbių programas, palyginkime „pokalbių robotus“ ir „DI pagrįstas pokalbių programas“, kurių paskirtis ir funkcijos skiriasi. Pagrindinė pokalbių roboto paskirtis – automatizuoti konkrečias pokalbio užduotis, pavyzdžiui, atsakyti į dažnai užduodamus klausimus arba sekti siuntą. Paprastai jo veikimą lemia taisyklėmis pagrįsta logika arba sudėtingi DI algoritmai. O DI pagrįsta pokalbių programa yra kur kas platesnė aplinka, skirta įvairiems skaitmeninio bendravimo būdams, pavyzdžiui, žmonių tekstiniams, balso ir vaizdo pokalbiams. Išskirtinis jos bruožas – integruotas generatyvinio DI modelis, imituojantis niuansuotus, į žmogaus panašius pokalbius ir generuojantis atsakymus pagal įvairius įvesties duomenis bei kontekstinius signalus. Generatyviniu DI pagrįsta pokalbių programa gali dalyvauti atviro temų spektro diskusijose, prisitaikyti prie kintančio pokalbio konteksto ir net kurti kūrybiškus ar sudėtingus dialogus.

Toliau pateiktoje lentelėje apibendrinami pagrindiniai skirtumai ir panašumai, padėsiantys suprasti unikalią šių priemonių paskirtį skaitmeninėje komunikacijoje.

| Pokalbių robotas                               | Generatyviniu DI pagrįsta pokalbių programa |
| ------------------------------------- | -------------------------------------- |
| Orientuotas į užduotis, pagrįstas taisyklėmis           | Atsižvelgia į kontekstą                          |
| Dažnai integruojamas į didesnes sistemas  | Gali apimti vieną ar kelis pokalbių robotus      |
| Apribotas užprogramuotomis funkcijomis       | Naudoja generatyvinio DI modelius      |
| Specializuotos ir struktūruotos sąveikos | Gali dalyvauti įvairių temų diskusijose     |

### Iš anksto sukurtų funkcijų naudojimas su SDK ir API

Kuriant pokalbių programą, pirmiausia verta įvertinti, kas jau yra sukurta. SDK ir API naudojimas pokalbių programoms kurti yra naudinga strategija dėl įvairių priežasčių. Integruodami gerai dokumentuotus SDK ir API, sudarote palankias sąlygas ilgalaikei programos sėkmei ir sprendžiate mastelio keitimo bei priežiūros klausimus.

- **Paspartina kūrimo procesą ir sumažina papildomas sąnaudas**: Naudodami iš anksto sukurtas funkcijas, užuot patys ėmęsi brangaus jų kūrimo, galėsite skirti dėmesio kitiems, galbūt svarbesniems programos aspektams, pavyzdžiui, verslo logikai.
- **Geresnis našumas**: Kurdami funkcijas nuo nulio, anksčiau ar vėliau savęs paklausite: „Kaip tai plečiasi? Ar ši programa pajėgi atlaikyti staigų naudotojų antplūdį?“ Gerai prižiūrimi SDK ir API dažnai turi integruotų šių problemų sprendimų.
- **Paprastesnė priežiūra**: Atnaujinimus ir patobulinimus lengviau valdyti, nes išleidus naujesnę versiją dažniausiai tereikia atnaujinti API arba SDK biblioteką.
- **Prieiga prie pažangiausių technologijų**: Naudodami modelius, kurie buvo tiksliai suderinti ir apmokyti su dideliais duomenų rinkiniais, suteikiate programai natūralios kalbos apdorojimo galimybių.

Norint naudotis SDK ar API funkcijomis, paprastai reikia gauti leidimą naudotis teikiamomis paslaugomis. Dažniausiai tam naudojamas unikalus raktas arba autentifikavimo prieigos raktas. Panagrinėkime tai naudodami OpenAI Python biblioteką. Taip pat galite patys išbandyti šios pamokos [OpenAI bloknotą](./python/oai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) arba [Azure OpenAI Services bloknotą](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreys) pamokoje.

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

Pirmiau pateiktame pavyzdyje užklausai įvykdyti naudojamas modelis GPT-5 mini ir Responses API, tačiau atkreipkite dėmesį, kad prieš tai nustatomas API raktas. Jei rakto nenustatytumėte, gautumėte klaidos pranešimą.

## Naudotojo patirtis (UX)

Pokalbių programoms taikomi bendrieji UX principai, tačiau dėl jose naudojamų mašininio mokymosi komponentų ypač svarbūs ir keli papildomi aspektai.

- **Neaiškumų išaiškinimo būdas**: Generatyvinio DI modeliai kartais pateikia dviprasmiškus atsakymus. Jei naudotojai susidurtų su tokia problema, būtų naudinga suteikti jiems galimybę paprašyti paaiškinimo.
- **Konteksto išsaugojimas**: Pažangūs generatyvinio DI modeliai geba įsiminti pokalbio kontekstą, o tai gali būti svarbu naudotojo patirčiai. Suteikus naudotojams galimybę valdyti kontekstą, jų patirtis pagerėja, tačiau kyla rizika išsaugoti jautrią naudotojų informaciją. Sprendžiant, kiek laiko ši informacija saugoma, pavyzdžiui, nustatant saugojimo politiką, galima suderinti konteksto poreikį ir privatumą.
- **Personalizavimas**: Gebėdami mokytis ir prisitaikyti, DI modeliai gali suteikti naudotojui individualizuotą patirtį. Pritaikius naudotojo patirtį, pavyzdžiui, naudojant naudotojų profilius, ne tik sukuriamas supratimo jausmas, bet ir padedama rasti konkrečius atsakymus, todėl sąveika tampa veiksmingesnė ir malonesnė.

Vienas iš personalizavimo pavyzdžių – „Custom instructions“ nustatymai OpenAI ChatGPT. Jie leidžia pateikti informaciją apie save, kuri gali būti svarbus jūsų užklausų kontekstas. Štai tinkintų instrukcijų pavyzdys.

![ChatGPT tinkintų instrukcijų nustatymai](../../../translated_images/lt/custom-instructions.b96f59aa69356fcf.webp?WT.mc_id=academic-105485-koreyst)

Šis „profilis“ nurodo ChatGPT parengti pamokos planą apie susietuosius sąrašus. Atkreipkite dėmesį, kad ChatGPT atsižvelgia į tai, jog naudotoja, remdamasi savo patirtimi, gali pageidauti išsamesnio pamokos plano.

![ChatGPT užklausa parengti pamokos planą apie susietuosius sąrašus](../../../translated_images/lt/lesson-plan-prompt.cc47c488cf1343df.webp?WT.mc_id=academic-105485-koreyst)

### Microsoft didelių kalbos modelių sistemos pranešimų sistema

[Microsoft pateikė rekomendacijas](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/system-message#define-the-models-output-format?WT.mc_id=academic-105485-koreyst) kaip rašyti veiksmingus sistemos pranešimus, generuojant LLM atsakymus. Rekomendacijos suskirstytos į 4 sritis:

1. Apibrėžti, kam skirtas modelis, taip pat jo galimybes ir apribojimus.
2. Apibrėžti modelio išvesties formatą.
3. Pateikti konkrečių pavyzdžių, parodančių numatytą modelio elgseną.
4. Nustatyti papildomas elgsenos apsaugos priemones.

### Prieinamumas

Gerai sukurta pokalbių programa turi būti tinkama visiems naudotojams, įskaitant turinčius regos, klausos, judėjimo ar kognityvinių sutrikimų. Toliau išvardytos konkrečios funkcijos, skirtos įvairių sutrikimų turinčių žmonių prieinamumui pagerinti.

- **Funkcijos regos sutrikimų turintiems žmonėms**: Didelio kontrasto temos ir keičiamo dydžio tekstas, suderinamumas su ekrano skaitytuvais.
- **Funkcijos klausos sutrikimų turintiems žmonėms**: Teksto vertimo į kalbą ir kalbos vertimo į tekstą funkcijos, vaizdiniai garso pranešimų signalai.
- **Funkcijos judėjimo sutrikimų turintiems žmonėms**: Klaviatūros naršymo palaikymas, valdymas balsu.
- **Funkcijos kognityvinių sutrikimų turintiems žmonėms**: Supaprastintos kalbos parinktys.

## Konkrečios srities kalbos modelių pritaikymas ir tikslus suderinimas

Įsivaizduokite pokalbių programą, kuri supranta jūsų įmonės žargoną ir numato dažniausiai naudotojams kylančius konkrečius klausimus. Verta paminėti du būdus:

- **Konkrečios srities kalbos modelių naudojimas**. DSL reiškia konkrečios srities kalbą. Galite naudoti konkrečiai sričiai apmokytą DSL modelį, kad jis suprastų tos srities sąvokas ir scenarijus.
- **Taikyti tikslų suderinimą**. Tikslus suderinimas – tai papildomas modelio apmokymas naudojant konkrečius duomenis.

## Pritaikymas: DSL naudojimas

Konkrečios srities kalbos modelių naudojimas (DSL modeliai) gali padidinti naudotojų įsitraukimą, nes užtikrina specializuotą, kontekstui aktualią sąveiką. Tai modelis, apmokytas arba tiksliai suderintas taip, kad suprastų ir generuotų tekstą, susijusį su konkrečia sritimi, pramonės šaka ar tema. DSL modelį galima naudoti įvairiai: nuo jo apmokymo nuo nulio iki jau sukurtų modelių naudojimo pasitelkiant SDK ir API. Kitas būdas – tikslus suderinimas, kai esamas iš anksto apmokytas modelis pritaikomas konkrečiai sričiai.

## Pritaikymas: taikyti tikslų suderinimą

Tikslus suderinimas dažnai taikomas, kai iš anksto apmokytas modelis nepakankamai gerai veikia specializuotoje srityje arba atlikdamas konkrečią užduotį.

Pavyzdžiui, medicininiai klausimai yra sudėtingi ir jiems atsakyti reikia daug konteksto. Diagnozuodamas pacientą medicinos specialistas atsižvelgia į įvairius veiksnius, pavyzdžiui, gyvenimo būdą ar esamas ligas, ir net gali remtis naujausiais medicinos žurnalų straipsniais, kad patvirtintų diagnozę. Tokiais niuansų kupinais atvejais bendrosios paskirties DI pokalbių programa negali būti patikimas informacijos šaltinis.

### Scenarijus: medicininė programa

Įsivaizduokite pokalbių programą, skirtą padėti medicinos specialistams greitai rasti gydymo rekomendacijas, informaciją apie vaistų sąveiką ar naujausius tyrimų rezultatus.

Bendrosios paskirties modelio gali pakakti atsakant į paprastus medicininius klausimus ar teikiant bendro pobūdžio patarimus, tačiau jis gali susidurti su sunkumais šiais atvejais:

- **Labai konkretūs arba sudėtingi atvejai**. Pavyzdžiui, neurologas gali paklausti programos: „Kokia šiuo metu geriausia praktika gydant vaistams atsparią vaikų epilepsiją?“
- **Naujausių pasiekimų trūkumas**. Bendrosios paskirties modeliui gali būti sunku pateikti aktualų atsakymą, kuriame būtų atsižvelgta į naujausius neurologijos ir farmakologijos pasiekimus.

Tokiais atvejais tiksliai suderinus modelį su specializuotu medicininių duomenų rinkiniu, galima gerokai pagerinti jo gebėjimą tiksliau ir patikimiau atsakyti į sudėtingus medicininius klausimus. Tam reikia turėti didelį, aktualų duomenų rinkinį, atspindintį konkrečiai sričiai būdingus iššūkius ir klausimus, į kuriuos reikia atsakyti.

## Kokybiškos DI pagrįstos pokalbių patirties aspektai

Šiame skyriuje apibrėžiami kokybiškų pokalbių programų kriterijai: renkami praktiškai panaudojami rodikliai ir laikomasi sistemos, padedančios atsakingai naudoti DI technologiją.

### Pagrindinės metrikos

Norint palaikyti aukštą programos veikimo kokybę, būtina stebėti pagrindines metrikas ir atsižvelgti į svarbius aspektus. Šie matavimai padeda įvertinti ne tik programos funkcionalumą, bet ir DI modelio bei naudotojo patirties kokybę. Toliau pateiktas sąrašas apima pagrindines, DI ir naudotojo patirties metrikas, į kurias reikėtų atsižvelgti.

| Metrika                        | Apibrėžtis                                                                                                             | Aspektai pokalbių programos kūrėjui                                         |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| **Veikimo laikas**                    | Laikas, kurį programa veikia ir yra prieinama naudotojams.                                              | Kaip sumažinsite prastovų trukmę?                                           |
| **Atsako laikas**             | Laikas, per kurį programa atsako į naudotojo užklausą.                                                          | Kaip optimizuosite užklausų apdorojimą, kad atsakymo laikas sutrumpėtų?           |
| **Tikslumas**                 | Tikrai teigiamų prognozių ir visų teigiamų prognozių santykis                                     | Kaip patikrinsite savo modelio tikslumą?                        |
| **Išsamumas (Jautrumas)**      | Tikrai teigiamų prognozių ir faktinio teigiamų atvejų skaičiaus santykis                                               | Kaip matuosite ir didinsite išsamumą?                                  |
| **F1 įvertis**                  | Tikslumo ir išsamumo harmoninis vidurkis, subalansuojantis šių dviejų rodiklių kompromisą.                                   | Koks jūsų tikslinis F1 įvertis? Kaip suderinsite tikslumą ir išsamumą?  |
| **Sutrikumo matas**                | Matuoja, kaip gerai modelio prognozuojamas tikimybių pasiskirstymas atitinka faktinį duomenų pasiskirstymą. | Kaip sumažinsite sutrikumo matą?                                         |
| **Naudotojų pasitenkinimo metrikos** | Matuoja, kaip naudotojai vertina programą. Dažnai šis rodiklis nustatomas apklausomis.                                     | Kaip dažnai rinksitės naudotojų atsiliepimus? Kaip pagal juos koreguosite programą? |
| **Klaidų dažnis**                | Dažnis, kuriuo modelis klaidingai supranta įvestį arba pateikia klaidingą išvestį.                                                 | Kokių strategijų taikysite klaidų dažniui sumažinti?               |
| **Pakartotinio apmokymo ciklai**         | Dažnis, kuriuo modelis atnaujinamas įtraukiant naujus duomenis ir įžvalgas.                                    | Kaip dažnai iš naujo apmokysite modelį? Kas paskatins pradėti pakartotinio apmokymo ciklą?   |
| **Anomalijų aptikimas**         | Įrankiai ir metodai, skirti neįprastiems, numatytos elgsenos neatitinkantiems dėsningumams nustatyti.                        | Kaip reaguosite į anomalijas?                                        |

### Atsakingo DI taikymo principų įgyvendinimas pokalbių programose

Microsoft atsakingo DI strategijoje išskirti šeši principai, kuriais turėtų būti vadovaujamasi kuriant ir naudojant DI. Toliau pateikiami šie principai, jų apibrėžtys ir aspektai, į kuriuos turėtų atsižvelgti pokalbių programų kūrėjai, taip pat paaiškinama, kodėl į juos svarbu rimtai žiūrėti.

| Principai             | Microsoft apibrėžtis                                | Aspektai pokalbių programos kūrėjui                                      | Kodėl tai svarbu                                                                     |
| ---------------------- | ----------------------------------------------------- | ---------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| Sąžiningumas               | DI sistemos turėtų vienodai sąžiningai elgtis su visais žmonėmis.            | Užtikrinkite, kad pokalbių programa nediskriminuotų pagal naudotojų duomenis.  | Tai padeda kurti pasitikėjimą ir įtrauktį tarp naudotojų bei išvengti teisinių pasekmių.                |
| Patikimumas ir sauga | DI sistemos turėtų veikti patikimai ir saugiai.        | Atlikite bandymus ir įdiekite apsaugos nuo gedimų priemones, kad sumažintumėte klaidų ir rizikų tikimybę.         | Tai užtikrina naudotojų pasitenkinimą ir padeda išvengti galimos žalos.                                 |
| Privatumas ir saugumas   | DI sistemos turėtų būti saugios ir gerbti privatumą.      | Taikykite patikimą šifravimą ir duomenų apsaugos priemones.              | Siekiant apsaugoti jautrius naudotojų duomenis ir laikytis privatumo įstatymų.                         |
| Įtrauktis          | DI sistemos turėtų suteikti galimybių visiems ir įtraukti žmones. | Sukurkite UI/UX, kuris būtų prieinamas ir lengvai naudojamas įvairioms auditorijoms. | Tai užtikrina, kad programa galėtų veiksmingai naudotis įvairesni žmonės.                   |
| Skaidrumas           | DI sistemos turėtų būti suprantamos.                  | Pateikite aiškią dokumentaciją ir paaiškinimus apie DI atsakymus.            | Naudotojai labiau pasitiki sistema, jei supranta, kaip priimami sprendimai. |
| Atskaitomybė         | Žmonės turėtų būti atsakingi už DI sistemas.          | Nustatykite aiškią DI sprendimų audito ir tobulinimo tvarką.     | Tai leidžia nuolat tobulinti sistemą ir imtis taisomųjų veiksmų padarius klaidų.               |

## Užduotis

Peržiūrėkite [užduotį](../../../07-building-chat-applications/python?WT.mc_id=academic-105485-koreyst). Joje atliksite įvairias užduotis: nuo pirmųjų pokalbių užklausų vykdymo iki teksto klasifikavimo, apibendrinimo ir kitų veiklų. Atkreipkite dėmesį, kad užduotys pateikiamos įvairiomis programavimo kalbomis!

## Puikus darbas! Tęskite kelionę

Baigę šią pamoką, peržiūrėkite mūsų [generatyvinio DI mokymosi rinkinį](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir toliau gilinkite savo generatyvinio DI žinias!

Pereikite prie 8 pamokos ir sužinokite, kaip galite pradėti [kurti paieškos programas](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->