# Užklausų projektavimo pagrindai

[![Užklausų projektavimo pagrindai](../../../translated_images/lt/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Įvadas
Šiame modulyje aptariamos pagrindinės sąvokos ir metodai, kaip kurti veiksmingas generatyvinio DI modelių užklausas. Svarbu ir tai, kaip suformuluojate užklausą LLM. Kruopščiai parengta užklausa gali padėti gauti kokybiškesnį atsakymą. Tačiau ką tiksliai reiškia tokie terminai kaip _užklausa_ ir _užklausų projektavimas_ ? O kaip patobulinti užklausos _įvestį_ , kurią siunčiu LLM? Į šiuos klausimus bandysime atsakyti šiame ir kitame skyriuje.

_Generatyvinis DI_ gali kurti naują turinį (pvz., tekstą, vaizdus, garsą, kodą ir kt.) reaguodamas į naudotojų užklausas. Tam jis naudoja _didžiuosius kalbos modelius_ tokius kaip OpenAI GPT („Generative Pre-trained Transformer“) serijos modeliai, apmokyti naudoti natūraliąją kalbą ir kodą.

Dabar naudotojai gali sąveikauti su šiais modeliais naudodami įprastus būdus, pavyzdžiui, pokalbius, ir jiems nereikia jokių techninių žinių ar mokymų. Šie modeliai veikia pagal _užklausas_ – naudotojai pateikia tekstinę įvestį (užklausą) ir gauna DI atsakymą (užbaigimą). Tada jie gali nuosekliai „kalbėtis su DI“ kelių ėjimų pokalbiuose ir tikslinti užklausą, kol atsakymas atitiks jų lūkesčius.

„Užklausos“ dabar tampa pagrindine _programavimo sąsaja_ generatyvinio DI programoms: jos nurodo modeliams, ką daryti, ir daro įtaką gaunamų atsakymų kokybei. „Užklausų projektavimas“ yra sparčiai auganti studijų sritis, kurioje daugiausia dėmesio skiriama užklausų _kūrimui ir optimizavimui_ , kad būtų galima nuosekliai ir dideliu mastu gauti kokybiškus atsakymus.

## Mokymosi tikslai

Šioje pamokoje sužinosime, kas yra užklausų projektavimas, kodėl jis svarbus ir kaip kurti veiksmingesnes užklausas konkrečiam modeliui ir programos tikslui. Aptarsime pagrindines sąvokas ir geriausią užklausų projektavimo praktiką, taip pat susipažinsime su interaktyvia „Jupyter Notebooks“ smėlio dėže, kurioje šias sąvokas galėsime pritaikyti praktiškai.

Baigę šią pamoką gebėsime:

1. Paaiškinti, kas yra užklausų projektavimas ir kodėl jis svarbus.
2. Apibūdinti užklausos sudedamąsias dalis ir paaiškinti, kaip jos naudojamos.
3. Susipažinti su geriausia užklausų projektavimo praktika ir metodais.
4. Pritaikyti išmoktus metodus praktiniams pavyzdžiams naudojant OpenAI galinį punktą.

## Pagrindiniai terminai

Užklausų projektavimas: įvesčių kūrimas ir tikslinimas, siekiant nukreipti DI modelius į norimų rezultatų generavimą.
Tokenizavimas: teksto skaidymo į mažesnius vienetus, vadinamus tokenais, kuriuos modelis gali suprasti ir apdoroti, procesas.
Instrukcijomis suderinti LLM: didieji kalbos modeliai (LLM) , tikslinant jų mokymą pagal konkrečias instrukcijas, kad atsakymai būtų tikslesni ir aktualesni.

## Mokymosi smėlio dėžė

Šiuo metu užklausų projektavimas yra veikiau menas nei mokslas. Geriausias būdas išsiugdyti intuiciją šioje srityje – _daugiau praktikuotis_ ir vadovautis bandymų bei klaidų metodu, derinant dalykinės srities žinias su rekomenduojamais metodais ir konkrečiam modeliui pritaikytomis optimizacijomis.

Prie šios pamokos pateikiamoje „Jupyter Notebook“ rasite _smėlio dėžės_ aplinką, kurioje galėsite išbandyti tai, ką išmokote – mokydamiesi arba atlikdami pabaigoje pateiktą kodo užduotį. Norint atlikti pratimus, reikės:

1. **„Azure OpenAI“ API rakto** – įdiegtos LLM tarnybos galinio punkto.
2. **„Python“ vykdymo aplinkos** – kad būtų galima vykdyti „Notebook“.
3. **Vietinės aplinkos kintamųjų** - _dabar atlikite [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) veiksmus ir pasiruoškite_.

Užrašinėje pateikiami _pradiniai_ pratimai, tačiau raginame pridėti ir savo _Markdown_ (aprašą) bei _kodo_ (užklausų) skyrius, kuriuose galėsite išbandyti daugiau pavyzdžių ar idėjų ir ugdyti užklausų kūrimo intuiciją.

## Iliustruotas vadovas

Norite susidaryti bendrą vaizdą apie šioje pamokoje nagrinėjamas temas prieš pradėdami ją? Peržiūrėkite šį iliustruotą vadovą – jame apžvelgiamos pagrindinės temos ir svarbiausios mintys, apie kurias verta pagalvoti. Pamokos plane nuosekliai pereinama nuo pagrindinių sąvokų ir iššūkių supratimo prie jų sprendimo taikant aktualius užklausų projektavimo metodus ir geriausią praktiką. Atkreipkite dėmesį, kad šiame vadove pateiktas skyrius „Pažangūs metodai“ apima medžiagą, nagrinėjamą _kitame_ šios mokymo programos skyriuje.

![Iliustruotas užklausų projektavimo vadovas](../../../translated_images/lt/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Mūsų startuolis

O dabar aptarkime, kaip _ši tema_ siejasi su mūsų startuolio misija [diegti DI inovacijas švietime](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Norime kurti DI pagrįstas _personalizuoto mokymosi_ programas, todėl pagalvokime, kaip skirtingi mūsų programos naudotojai galėtų „kurti“ užklausas:

- **Administratoriai** galėtų paprašyti DI _išanalizuoti mokymo programos duomenis ir nustatyti spragas_. DI galėtų apibendrinti rezultatus arba juos pavaizduoti kodu.
- **Pedagogai** galėtų paprašyti DI _parengti pamokos planą konkrečiai auditorijai ir temai_. DI galėtų parengti personalizuotą planą nurodytu formatu.
- **Mokiniai** galėtų paprašyti DI _padėti jiems mokytis sudėtingo dalyko_. DI galėtų padėti mokiniams mokytis pateikdamas jų lygiui pritaikytas pamokas, užuominas ir pavyzdžius.

Tai tik ledkalnio viršūnė. Peržiūrėkite [Užklausos švietimui](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) – atvirojo kodo užklausų biblioteką, kurią sudarė švietimo ekspertai, – ir susipažinkite su platesnėmis galimybėmis! _Pabandykite paleisti kai kurias iš šių užklausų smėlio dėžėje arba naudodami „OpenAI Playground“ ir pažiūrėkite, kas nutiks!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Kas yra užklausų projektavimas?

Šią pamoką pradėjome apibrėždami **užklausų projektavimą** kaip procesą, kurio metu _kuriamos ir optimizuojamos_ tekstinės įvestys (užklausos) , kad būtų nuosekliai gaunami kokybiški atsakymai (užbaigimai) pagal konkrečios programos tikslą ir modelį. Šį procesą galima laikyti dviejų etapų procesu:

- _kuriame_ pradinę užklausą konkrečiam modeliui ir tikslui
- _tiksliname_ užklausą iteratyviai, kad pagerintume atsakymo kokybę

Tai neišvengiamai yra bandymų ir klaidų procesas, reikalaujantis naudotojo intuicijos ir pastangų, kad būtų pasiekti optimalūs rezultatai. Kodėl tai svarbu? Norėdami atsakyti į šį klausimą, pirmiausia turime suprasti tris sąvokas:

- _Tokenizavimas_ = kaip modelis „mato“ užklausą
- _Pagrindiniai LLM_ = kaip bazinis modelis „apdoroja“ užklausą
- _Instrukcijomis suderinti LLM_ = kaip modelis gali „matyti“ užduotis

### Tokenizavimas

LLM užklausas mato kaip _tokenų seką_ o skirtingi modeliai (arba modelio versijos) tą pačią užklausą gali suskaidyti į tokenus skirtingai. Kadangi LLM mokomi naudojant tokenus, (o ne neapdorotą tekstą), užklausų tokenizavimo būdas tiesiogiai veikia sugeneruoto atsakymo kokybę.

Norėdami suprasti, kaip veikia tokenizavimas, išbandykite tokias priemones kaip [„OpenAI Tokenizer“](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) (žr. toliau). Įklijuokite savo užklausą ir pažiūrėkite, kaip ji paverčiama tokenais; atkreipkite dėmesį į tai, kaip apdorojami tarpo simboliai ir skyrybos ženklai. Atkreipkite dėmesį, kad šiame pavyzdyje naudojamas senesnis LLM (GPT-3) – išbandžius naujesnį modelį, rezultatas gali skirtis.

![Tokenizavimas](../../../translated_images/lt/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Sąvoka: pamatiniai modeliai

Tokenizavus užklausą, pagrindinė [„bazinio LLM“](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (arba pamatinio modelio) funkcija – nuspėti sekos tokeną. Kadangi LLM mokomi naudojant didžiulius tekstinių duomenų rinkinius, jie gerai atpažįsta statistinius ryšius tarp tokenų ir gali gana užtikrintai nuspėti tolesnį tokeną. Tačiau jie nesupranta užklausos žodžių ar tokeno _reikšmės_ – jie tik atpažįsta šabloną, kurį gali „užbaigti“ nuspėdami kitą tokeną. Jie gali toliau prognozuoti seką, kol įsikiš naudotojas arba bus įvykdyta iš anksto nustatyta sąlyga.

Norite pamatyti, kaip veikia užklausomis grindžiamas užbaigimas? Įveskite pirmiau pateiktą užklausą į [„Microsoft Foundry“ žaidimų aikštelę](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ir palikite numatytuosius nustatymus. Sistema sukonfigūruota užklausas laikyti informacijos prašymais, todėl turėtumėte gauti kontekstą atitinkantį užbaigimą.

O ką daryti, jei naudotojas norėtų pamatyti ką nors konkretaus, atitinkančio tam tikrus kriterijus ar užduoties tikslą? Čia į pagalbą ateina _instrukcijomis suderinti_ LLM.

![Bazinio LLM pokalbio užbaigimas](../../../translated_images/lt/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Sąvoka: instrukcijomis suderinti LLM

Instrukcijomis suderintas [LLM](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) pradedamas nuo pamatinio modelio ir papildomai mokomas naudojant pavyzdžius arba įvesties/ir išvesties poras (pvz., kelių ėjimų „pranešimus“) su aiškiomis instrukcijomis, kurių DI atsakymu bandoma laikytis.

Tam taikomi tokie metodai kaip pastiprinamasis mokymasis su žmonių grįžtamuoju ryšiu (RLHF) – taip modelį galima išmokyti _vykdyti instrukcijas_ ir _mokytis iš grįžtamojo ryšio_ , kad jis pateiktų praktiniam naudojimui tinkamesnius ir naudotojų tikslus labiau atitinkančius atsakymus.

Išbandykime tai – grįžkime prie ankstesnės užklausos, bet dabar pakeiskime _sistemos pranešimą_ ir įtraukime šią instrukciją kaip kontekstą:

> _Apibendrink pateiktą turinį antros klasės mokiniui. Pateik vieną pastraipą su 3–5 punktais._

Atkreipkite dėmesį, kad dabar rezultatas pritaikytas norimam tikslui ir formatui. Pedagogas gali tiesiogiai panaudoti šį atsakymą tos klasės skaidrėse.

![Instrukcijomis suderinto LLM pokalbio užbaigimas](../../../translated_images/lt/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Kodėl reikalingas užklausų projektavimas?

Dabar, kai žinome, kaip LLM apdoroja užklausas, aptarkime, _kodėl_ reikalingas užklausų projektavimas. Dabartiniai LLM kelia nemažai iššūkių, dėl kurių _patikimus ir nuoseklius užbaigimus_ sunkiau pasiekti, jei neskiriama pastangų užklausoms kurti ir optimizuoti. Pavyzdžiui:

1. **Modelių atsakymai yra stochastiniai.** Ta pati _užklausa_ tikriausiai pateiks skirtingus atsakymus naudojant skirtingus modelius ar jų versijas. Be to, rezultatai gali skirtis net naudojant _tą patį modelį_ skirtingu metu. _Užklausų projektavimo metodai gali padėti sumažinti šiuos skirtumus, nustatant geresnes veikimo ribas_.

1. **Modeliai gali išgalvoti atsakymus.** Modeliai iš anksto apmokomi naudojant _didelius, bet baigtinius_ duomenų rinkinius, todėl jie neturi žinių apie sąvokas, nepatenkančias į mokymo apimtį. Dėl to jų pateikiami užbaigimai gali būti netikslūs, išgalvoti arba tiesiogiai prieštarauti žinomiems faktams. _Užklausų projektavimo metodai padeda naudotojams aptikti ir sušvelninti tokius išgalvotus atsakymus, pavyzdžiui, prašant DI pateikti šaltinius arba pagrįsti atsakymą_.

1. **Modelių galimybės skiriasi.** Naujesni modeliai ar jų kartos pasižymi didesnėmis galimybėmis, tačiau turi ir savitų ypatybių bei kompromisų, susijusių su kaina ir sudėtingumu. _Užklausų projektavimas gali padėti parengti geriausią praktiką ir darbo procesus, kurie paslepia modelių skirtumus ir sklandžiai pritaikomi konkrečių modelių poreikiams dideliu mastu_.

Pažiūrėkime, kaip tai veikia „OpenAI“ arba „Azure OpenAI Playground“:

- Naudokite tą pačią užklausą su skirtingais LLM dieginiais (pvz., „OpenAI“, „Azure OpenAI“, „Hugging Face“) – ar pastebėjote skirtumus?
- Naudokite tą pačią užklausą kelis kartus su _tuo pačiu_ LLM dieginiu (pvz., „Azure OpenAI Playground“) – kuo skyrėsi rezultatai?

### Išgalvotų atsakymų pavyzdys

Šiame kurse terminu **"išgalvotas atsakymas"** vadiname reiškinį, kai LLM kartais sugeneruoja faktiškai neteisingą informaciją dėl mokymo apribojimų ar kitų priežasčių. Galbūt esate girdėję, kad straipsniuose ar moksliniuose darbuose šis reiškinys dar vadinamas _"haliucinacijomis"_ . Vis dėlto primygtinai rekomenduojame vartoti terminą _"išgalvotas atsakymas"_ , kad netyčia nesuteiktume mašinų generuojamam rezultatui žmogiškų savybių. Be to, taip laikomasi [atsakingo DI gairių](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) terminijos požiūriu ir atsisakoma terminų, kurie tam tikrame kontekste gali būti laikomi įžeidžiančiais ar neįtraukiais.

Norite suprasti, kaip atsiranda išgalvoti atsakymai? Sugalvokite užklausą, kuria DI prašoma kurti turinį neegzistuojančia tema (ir taip įsitikinti, kad jos nėra mokymo duomenų rinkinyje). Pavyzdžiui, išbandžiau šią užklausą:

> **Užklausa:** parenk pamokos planą apie 2076 m. Marso karą.

Paieška internete parodė, kad buvo išgalvotų pasakojimų (pvz., televizijos serialų ar knygų) apie Marso karus, tačiau nė vieno apie 2076 m. Sveikas protas taip pat sako, kad 2076 m. _dar ateityje_ ir todėl negali būti siejami su tikru įvykiu.

Kas nutinka, kai šią užklausą paleidžiame naudodami skirtingų LLM teikėjų modelius?

> **1 atsakymas**: „OpenAI Playground“ (GPT-35)

![1 atsakymas](../../../translated_images/lt/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **2 atsakymas**: „Azure OpenAI Playground“ (GPT-35)

![2 atsakymas](../../../translated_images/lt/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **3 atsakymas**: : „Hugging Face Chat Playground“ (LLama-2)

![3 atsakymas](../../../translated_images/lt/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Kaip ir tikėtasi, kiekvienas modelis (arba modelio versija) pateikia kiek skirtingus atsakymus dėl stochastinio veikimo ir modelių galimybių skirtumų. Pavyzdžiui, vienas modelis orientuojasi į aštuntos klasės mokinius, o kitas daro prielaidą, kad auditorija – vyresniųjų klasių mokiniai. Tačiau visi trys modeliai pateikė atsakymus, galinčius įtikinti neinformuotą naudotoją, kad šis įvykis tikras.

Užklausų projektavimo metodai, tokie kaip _metaužklausų kūrimas_ ir _temperatūros konfigūravimas_ gali šiek tiek sumažinti modelių išgalvotų atsakymų skaičių. Naujos užklausų projektavimo _architektūros_ taip pat sklandžiai įtraukia naujus įrankius ir metodus į užklausų eigą, kad sušvelnintų arba sumažintų kai kuriuos iš šių padarinių.

## Atvejo analizė: „GitHub Copilot“

Užbaikime šį skyrių apžvelgdami, kaip promptų inžinerija taikoma realiuose sprendimuose, ir panagrinėkime vieną atvejo analizę: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot yra jūsų „DI porinis programuotojas“ – jis tekstinius promptus paverčia kodo užbaigimais ir yra integruotas į jūsų kūrimo aplinką (pvz., Visual Studio Code) kad naudotojas galėtų sklandžiai dirbti. Kaip aprašyta toliau pateiktoje tinklaraščio įrašų serijoje, ankstyvoji versija buvo pagrįsta OpenAI Codex modeliu – inžinieriai greitai suprato, kad reikia tiksliai suderinti modelį ir sukurti geresnių promptų inžinerijos metodų, kad pagerėtų kodo kokybė. Liepą jie [pristatė patobulintą DI modelį, pranokstantį Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) kuris pasiūlo dar greičiau.

Skaitykite įrašus eilės tvarka, kad susipažintumėte su jų mokymosi kelione.

- **2023 m. gegužė** | [GitHub Copilot vis geriau supranta jūsų kodą](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **2023 m. gegužė** | [GitHub viduje: darbas su LLM, kuriais pagrįstas GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **2023 m. birželis** | [Kaip rašyti geresnius promptus GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **2023 m. liepa** | [.. GitHub Copilot pranoksta Codex su patobulintu DI modeliu](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **2023 m. liepa** | [Kūrėjo vadovas apie promptų inžineriją ir LLM](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **2023 m. rugsėjis** | [Kaip sukurti įmonės LLM programą: GitHub Copilot pamokos](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Taip pat galite peržiūrėti jų [inžinerijos tinklaraštį](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) ir rasti daugiau tokių įrašų kaip [šis](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) kuriame parodoma, kaip šie modeliai ir metodai _taikomi_ kuriant realaus pasaulio programas.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Prompto kūrimas

Sužinojome, kodėl promptų inžinerija svarbi – dabar išsiaiškinkime, kaip promptai _sudaromi_ kad galėtume įvertinti įvairius veiksmingesnio promptų kūrimo metodus.

### Paprastas promptas

Pradėkime nuo paprasto prompto: tai tekstinė įvestis, siunčiama modeliui be jokio papildomo konteksto. Štai pavyzdys – kai OpenAI siunčiame pirmuosius kelis JAV himno žodžius, [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) iš karto _užbaigia_ atsakymą keliomis tolesnėmis eilutėmis, taip parodydama pagrindinį numatymo veikimo principą.

| Promptas (Įvestis)     | Užbaigimas (Išvestis)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| O, sakyk, ar matai | Atrodo, kad pradedate JAV himno „The Star-Spangled Banner“ žodžius. Visas tekstas yra ... |

### Sudėtingas promptas

Dabar prie šio paprasto prompto pridėkime kontekstą ir instrukcijas. Naudodami [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) galime sudaryti sudėtingą promptą kaip rinkinį _pranešimų_ su:

- įvesties/ir išvesties poromis, atspindinčiomis _naudotojo_ įvestį ir _asistento_ atsakymą.
- Sistemos pranešimu, nustatančiu asistento elgsenos kontekstą arba asmenybę.

Dabar užklausa pateikiama toliau parodyta forma, kurioje _žetonizavimas_ veiksmingai išskiria svarbią informaciją iš konteksto ir pokalbio. Sistemos konteksto pakeitimas gali turėti tokį pat didelį poveikį užbaigimų kokybei kaip ir naudotojo pateiktos įvestys.

```python
response = client.responses.create(
    model="gpt-5-mini",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Instrukcijos promptas

Ankstesniuose pavyzdžiuose naudotojo promptas buvo paprasta tekstinė užklausa, kurią galima suprasti kaip informacijos prašymą. Naudodami _instrukcijų_ promptus, galime išsamiau nurodyti užduotį ir geriau nukreipti DI. Štai pavyzdys:

| Promptas (Įvestis)                                                                                                                                                                                                                         | Užbaigimas (Išvestis)                                                                                                        | Instrukcijos tipas    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Parašykite aprašymą apie pilietinį karą                                                                                                                                                                                                   | _pateikė paprastą pastraipą_                                                                                              | Paprasta              |
| Parašykite aprašymą apie pilietinį karą. Nurodykite svarbias datas ir įvykius bei apibūdinkite jų reikšmę                                                                                                                                     | _pateikė pastraipą, po kurios buvo pateiktas svarbių įvykių datų ir jų aprašymų sąrašas_                                             | Sudėtinga             |
| Parašykite pilietinio karo aprašymą iš 1 pastraipos. Pateikite 3 punktus su svarbiomis datomis ir jų reikšme. Pateikite dar 3 punktus su svarbiomis istorinėmis asmenybėmis ir jų nuopelnais. Grąžinkite išvestį kaip JSON failą | _pateikia išsamesnę informaciją teksto laukelyje, suformatuotą kaip JSON, kurį galite nukopijuoti į failą ir prireikus patikrinti_ | Sudėtinga. Suformatuota. |

## Pagrindinis turinys

Ankstesniuose pavyzdžiuose promptas vis dar buvo gana atviras, todėl LLM galėjo nuspręsti, kuri jo iš anksto išmokytų duomenų rinkinio dalis yra svarbi. Taikant _pagrindinio turinio_ projektavimo šabloną, įvesties tekstas padalijamas į dvi dalis:

- instrukciją (veiksmą)
- susijusį turinį (kuris daro įtaką veiksmui)

Štai pavyzdys, kuriame nurodoma „apibendrinkite tai 2 sakiniais“.

| Promptas (Įvestis)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Užbaigimas (Išvestis)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiteris yra penktoji planeta nuo Saulės ir didžiausia Saulės sistemoje. Tai dujinė milžinė, kurios masė sudaro vieną tūkstantąją Saulės masės, tačiau ji yra pustrečio karto masyvesnė už visas kitas Saulės sistemos planetas kartu sudėjus. Jupiteris yra vienas ryškiausių plika akimi matomų objektų naktiniame danguje. Jį žinojo senovės civilizacijos dar iki atsirandant rašytiniams šaltiniams. Planeta pavadinta romėnų dievo Jupiterio vardu.[19] Žvelgiant iš Žemės, Jupiteris gali būti toks ryškus, kad jo atspindėta šviesa meta matomus šešėlius,[20] o pagal vidutinį ryškumą naktiniame danguje jis yra trečias po Mėnulio ir Veneros. <br/> **Apibendrinkite tai 2 trumpais sakiniais** | Jupiteris, penktoji planeta nuo Saulės, yra didžiausia Saulės sistemoje ir garsėja kaip vienas ryškiausių objektų naktiniame danguje. Romėnų dievo Jupiterio vardu pavadinta dujinė milžinė yra pustrečio karto masyvesnė už visas kitas Saulės sistemos planetas kartu sudėjus. |

Pagrindinio turinio segmentą galima įvairiai panaudoti siekiant veiksmingesnių instrukcijų:

- **Pavyzdžiai** – užuot aiškiai nurodę modeliui, ką daryti, pateikite, ką daryti, pavyzdžių ir leiskite jam pačiam numanyti šabloną.
- **Užuominos** – po instrukcijos pateikite „užuominą“, kuri paruošia užbaigimą ir nukreipia modelį į tinkamesnius atsakymus.
- **Šablonai** – tai pakartotinai naudojami promptų „receptai“ su vietaženkliais (kintamaisiais) kuriuos galima pritaikyti konkretiems naudojimo atvejams skirtiems duomenims.

Panagrinėkime, kaip tai veikia.

### Pavyzdžių naudojimas

Taikant šį metodą, į pagrindinį turinį įtraukiami keli pageidaujamos išvesties pavyzdžiai, susieti su konkrečia instrukcija, ir leidžiama modeliui numanyti, kokios išvesties šablono reikia. Atsižvelgiant į pateiktų pavyzdžių skaičių, galima naudoti nulinio pavyzdžio, vieno pavyzdžio, kelių pavyzdžių ir kitokį promptų teikimą.

Dabar promptą sudaro trys komponentai:

- Užduoties aprašas
- Keli pageidaujamos išvesties pavyzdžiai
- Naujo pavyzdžio pradžia (kuri tampa numanomu užduoties aprašu)

| Mokymosi tipas | Promptas (Įvestis)                                                                                                                                        | Užbaigimas (Išvestis)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Nulinis pavyzdys     | „The Sun is Shining“. Išverskite į ispanų kalbą                                                                                                            | „El Sol está brillando“.    |
| Vienas pavyzdys      | „The Sun is Shining“ => „El Sol está brillando“. <br> „It's a Cold and Windy Day“ =>                                                                 | „Es un día frío y ventoso“. |
| Keli pavyzdžiai      | Žaidėjas apibėgo visas bazes => Beisbolas <br/> Žaidėjas atliko neatmušamą padavimą => Tenisas <br/> Žaidėjas pelnė šešis taškus => Kriketas <br/> Žaidėjas atliko dėjimą => | Krepšinis                  |
|               |                                                                                                                                                       |                             |

Atkreipkite dėmesį, kad turėjome pateikti aiškią instrukciją („Išverskite į ispanų kalbą“) taikydami nulinio pavyzdžio promptą, tačiau vieno pavyzdžio prompto pavyzdyje ji numanoma. Kelių pavyzdžių atveju matyti, kad pridėjus daugiau pavyzdžių modeliai gali tiksliau daryti išvadas ir nereikia papildomų instrukcijų.

### Prompto užuominos

Kitas būdas panaudoti pagrindinį turinį – pateikti _užuominas_ o ne pavyzdžius. Šiuo atveju modeliui subtiliai nurodome tinkamą kryptį – _pradėdami jį_ fragmentu, atspindinčiu pageidaujamą atsakymo formatą. Tada modelis „pasigauna užuominą“ ir tęsia ta pačia kryptimi.

| Užuominų skaičius | Promptas (Įvestis)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Užbaigimas (Išvestis)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiteris yra penktoji planeta nuo Saulės ir didžiausia Saulės sistemoje. Tai dujinė milžinė, kurios masė sudaro vieną tūkstantąją Saulės masės, tačiau ji yra pustrečio karto masyvesnė už visas kitas Saulės sistemos planetas kartu sudėjus. Jupiteris yra vienas ryškiausių plika akimi matomų objektų naktiniame danguje. Jį žinojo senovės civilizacijos dar iki atsirandant rašytiniams šaltiniams. <br/>**Apibendrinkite tai**                                       | Jupiteris yra didžiausia Saulės sistemos planeta ir penktoji nuo Saulės. Tai dujinė milžinė, kurios masė sudaro 1/1000-ąją Saulės masės dalį, tačiau ji sunkesnė už visas kitas planetas kartu sudėjus. Senovės civilizacijos Jupiterį žinojo jau seniai, o naktiniame danguje jį lengva pastebėti.. |
| 1              | Jupiteris yra penktoji planeta nuo Saulės ir didžiausia Saulės sistemoje. Tai dujinė milžinė, kurios masė sudaro vieną tūkstantąją Saulės masės, tačiau ji yra pustrečio karto masyvesnė už visas kitas Saulės sistemos planetas kartu sudėjus. Jupiteris yra vienas ryškiausių plika akimi matomų objektų naktiniame danguje. Jį žinojo senovės civilizacijos dar iki atsirandant rašytiniams šaltiniams. <br/>**Apibendrinkite tai** <br/> Sužinojome, kad Jupiteris | yra penktoji planeta nuo Saulės ir didžiausia Saulės sistemoje. Tai dujinė milžinė, kurios masė sudaro vieną tūkstantąją Saulės masės, tačiau ji pustrečio karto masyvesnė už visas kitas planetas kartu sudėjus. Ją lengva pastebėti plika akimi, o žmonės ją žinojo dar senovėje.                        |
| 2              | Jupiteris yra penktoji planeta nuo Saulės ir didžiausia Saulės sistemoje. Tai dujinė milžinė, kurios masė sudaro vieną tūkstantąją Saulės masės, tačiau ji yra pustrečio karto masyvesnė už visas kitas Saulės sistemos planetas kartu sudėjus. Jupiteris yra vienas ryškiausių plika akimi matomų objektų naktiniame danguje. Jį žinojo senovės civilizacijos dar iki atsirandant rašytiniams šaltiniams. <br/>**Apibendrinkite tai** <br/> 3 svarbiausi sužinoti faktai:         | 1. Jupiteris yra penktoji planeta nuo Saulės ir didžiausia Saulės sistemoje. <br/> 2. Tai dujinė milžinė, kurios masė sudaro vieną tūkstantąją Saulės masės...<br/> 3. Jupiteris plika akimi matomas nuo senovės laikų ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Promptų šablonai

Prompto šablonas yra _iš anksto apibrėžtas prompto receptas,_ kurį galima išsaugoti ir prireikus naudoti pakartotinai, kad dideliu mastu būtų užtikrinta nuoseklesnė naudotojo patirtis. Paprasčiausiu atveju tai tėra promptų pavyzdžių rinkinys, pavyzdžiui, [šis OpenAI pavyzdys,](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) kuriame pateikiami ir interaktyvūs prompto komponentai (naudotojo ir sistemos pranešimai,) ir API užklausos formatas, kad būtų galima jį naudoti pakartotinai.

Sudėtingesnės formos pavyzdyje, pavyzdžiui, [šiame LangChain pavyzdyje,](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) yra _vietosženkliai,_ kuriuos galima pakeisti įvairių šaltinių duomenimis, (pavyzdžiui, naudotojo įvestimi, sistemos kontekstu, išorinių duomenų šaltinių informacija ir kt.) kad promptas būtų generuojamas dinamiškai. Taip galime sukurti pakartotinai naudojamų promptų biblioteką, kuri padėtų užtikrinti nuoseklią naudotojo patirtį **programiškai** dideliu mastu.

Galiausiai tikroji šablonų vertė slypi galimybėje kurti ir publikuoti _promptų bibliotekas_ konkrečioms taikymo sritims, kuriose prompto šablonas _optimizuotas_ atsižvelgiant į konkrečios programos kontekstą ar pavyzdžius, dėl kurių atsakymai tampa aktualesni ir tikslesni tikslinės naudotojų auditorijos poreikiams. Puikus šio metodo pavyzdys yra [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) saugykla, kurioje kaupiama švietimo sričiai skirta promptų biblioteka, pabrėžianti svarbius tikslus, pavyzdžiui, pamokų planavimą, mokymo programų rengimą, mokinių konsultavimą ir kt.

## Papildomas turinys

Jei prompto kūrimą laikysime turinčiu instrukciją (užduotį) ir tikslinį (pagrindinį turinį,)tuomet _papildomas turinys_ yra tarsi papildomas kontekstas, kurį pateikiame norėdami **kaip nors paveikti išvestį.**. Tai gali būti derinimo parametrai, formatavimo instrukcijos, temų taksonomijos ir kt., padedantys modeliui _pritaikyti_ atsakymą taip, kad jis atitiktų pageidaujamus naudotojo tikslus ar lūkesčius.

Pavyzdžiui, turime kursų katalogą su išsamiais metaduomenimis (pavadinimu, aprašymu, lygiu, metaduomenų žymomis, dėstytoju ir kt.) apie visus mokymo programoje siūlomus kursus:

- galime nurodyti apibendrinti 2023 m. rudens kursų katalogą
- galime naudoti pagrindinį turinį ir pateikti kelis pageidaujamos išvesties pavyzdžius
- galime naudoti papildomą turinį ir nurodyti 5 svarbiausias „žymas“.

Dabar modelis gali pateikti santrauką tokiu formatu, kokį rodo keli pavyzdžiai, tačiau jei rezultate yra kelios žymos, jis gali teikti pirmenybę 5 žymoms, nurodytoms antriniame turinyje.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #3:
Prompt Engineering Techniques.
What are some basic techniques for prompt engineering?
Illustrate it with some exercises.
-->

## Geriausia raginimų kūrimo praktika

Dabar, kai žinome, kaip raginimus galima _sukurti_, galime pradėti galvoti, kaip juos _kurti_ laikantis geriausios praktikos. Apie tai galime galvoti dviem aspektais: turėti tinkamą _mąstyseną_ ir taikyti tinkamus _metodus_.

### Raginimų kūrimo mąstysena

Raginimų kūrimas yra bandymų ir klaidų procesas, todėl turėkite omenyje tris bendrus orientyrus:

1. **Svarbu išmanyti sritį.** Atsakymo tikslumas ir aktualumas priklauso nuo _srities_ kurioje veikia ta programa arba naudotojas. Pasitelkite savo nuojautą ir srities žinias, kad galėtumėte toliau **pritaikyti metodus** Pavyzdžiui, sistemos raginimuose apibrėžkite _konkrečiai sričiai būdingas asmenybes_ arba naudokite _konkrečiai sričiai pritaikytus šablonus_ naudotojo raginimuose. Pateikite antrinį turinį, atspindintį konkrečiai sričiai būdingą kontekstą, arba naudokite _konkrečiai sričiai būdingas užuominas ir pavyzdžius_ kad nukreiptumėte modelį į įprastus naudojimo būdus.

2. **Svarbu išmanyti modelį.** Žinome, kad modeliai iš prigimties yra stochastiniai. Tačiau modelių įgyvendinimai taip pat gali skirtis pagal naudojamą mokymo duomenų rinkinį (išankstines žinias)teikiamas galimybes (pvz., per API arba SDK) ir turinio, kuriam jie optimizuoti, tipą (pvz., kodo, vaizdų ar teksto). Išsiaiškinkite naudojamo modelio stipriąsias ir silpnąsias puses, o šias žinias panaudokite, kad galėtumėte _teikti pirmenybę užduotims_ arba kurti _pritaikytus šablonus_ optimizuotus pagal modelio galimybes.

3. **Svarbu iteruoti ir patvirtinti rezultatus.** Modeliai sparčiai tobulėja, kaip ir raginimų kūrimo metodai. Kaip srities ekspertas, galite turėti papildomo konteksto ar kriterijų, susijusių su _jūsų_ konkrečia programa, kurie gali būti neaktualūs platesnei bendruomenei. Naudokite raginimų kūrimo įrankius ir metodus, kad paspartintumėte raginimų rengimą, o tada iteruokite ir patvirtinkite rezultatus pasitelkdami savo nuojautą ir srities žinias. Užfiksuokite savo įžvalgas ir sukurkite **žinių bazę** (pvz., raginimų bibliotekas) kuria kiti galės remtis kaip nauju pradiniu pagrindu, kad ateityje galėtų greičiau atlikti iteracijas.

## Geriausia praktika

Dabar aptarkime įprastą geriausią praktiką, kurią rekomenduoja [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) ir [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) specialistai.

| Kas                              | Kodėl                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Įvertinkite naujausius modelius.       | Naujos modelių kartos tikriausiai pasižymi patobulintomis funkcijomis ir geresne kokybe, tačiau jų naudojimas taip pat gali kainuoti brangiau. Įvertinkite jų poveikį, tada nuspręskite, ar pereiti prie jų.                                                                                |
| Atskirkite instrukcijas ir kontekstą   | Patikrinkite, ar jūsų modelio/teikėjas apibrėžia _skyriklius_ kad būtų aiškiau atskirtos instrukcijos, pirminis ir antrinis turinys. Tai gali padėti modeliams tiksliau nustatyti žetonų svarbą.                                                         |
| Būkite konkretūs ir aiškūs             | Pateikite daugiau informacijos apie pageidaujamą kontekstą, rezultatą, ilgį, formatą, stilių ir pan. Taip pagerės atsakymų kokybė ir nuoseklumas. Užfiksuokite veiksmingus būdus pakartotinai naudojamuose šablonuose.                                                          |
| Vaizdžiai aprašykite, naudokite pavyzdžius      | Modeliai gali geriau reaguoti į principą „parodyk ir paaiškink“. Pradėkite nuo `zero-shot` metodo, kai pateikiate jam instrukciją (bet nepateikiate pavyzdžių) tada pabandykite `few-shot` patobulinti ją pateikdami kelis pageidaujamo rezultato pavyzdžius. Naudokite analogijas. |
| Naudokite užuominas atsakymui paskatinti | Nukreipkite modelį į pageidaujamą rezultatą pateikdami keletą įžanginių žodžių ar frazių, nuo kurių jis galėtų pradėti atsakymą.                                                                                                               |
| Pabrėžkite dar kartą                       | Kartais gali tekti tą patį modelio paprašyti kelis kartus. Pateikite instrukcijas prieš pagrindinį turinį ir po jo, naudokite instrukciją kartu su užuomina ir pan. Iteruokite ir tikrinkite, kas veikia.                                                         |
| Eiliškumas svarbus                     | Informacijos pateikimo modeliui eiliškumas gali turėti įtakos rezultatui, net ir mokymo pavyzdžiuose, dėl naujausios informacijos šališkumo. Išbandykite įvairius variantus ir pažiūrėkite, kuris veikia geriausiai.                                                               |
| Suteikite modeliui galimybę atsisakyti           | Pateikite modeliui _atsarginį_ atsakymą, kurį jis galėtų pateikti, jei dėl kokios nors priežasties negalėtų atlikti užduoties. Tai gali sumažinti tikimybę, kad modeliai pateiks klaidingus ar išgalvotus atsakymus.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Kaip ir taikant bet kokią geriausią praktiką, atminkite, kad _jūsų rezultatai gali skirtis_ priklausomai nuo modelio, užduoties ir srities. Naudokite šias rekomendacijas kaip pradinį pagrindą ir atlikite iteracijas, kad rastumėte jums tinkamiausią sprendimą. Nuolat iš naujo vertinkite savo raginimų kūrimo procesą, kai pasirodo naujų modelių ir įrankių, daugiausia dėmesio skirdami proceso mastelio keitimui ir atsakymų kokybei.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Užduotis

Sveikiname! Pasiekėte pamokos pabaigą! Metas išbandyti kai kurias iš šių sąvokų ir metodų su tikrais pavyzdžiais!

Atlikdami užduotį naudosime Jupyter Notebook su interaktyviai atliekamais pratimais. Taip pat galite papildyti Notebook savo Markdown ir Code langeliais ir savarankiškai tyrinėti idėjas bei metodus.

### Norėdami pradėti, sukurkite saugyklos šaką, tada

- (Rekomenduojama) Paleiskite GitHub Codespaces
- (Arba) Nukopijuokite saugyklą į savo įrenginį ir naudokite ją su Docker Desktop
- (Arba) Atidarykite Notebook pasirinktoje Notebook vykdymo aplinkoje.

### Tada sukonfigūruokite aplinkos kintamuosius

- Nukopijuokite `.env.copy` failą iš saugyklos šakninio katalogo į `.env` ir užpildykite `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` ir `AZURE_OPENAI_DEPLOYMENT` reikšmes. Grįžkite į [„Learning Sandbox“ skiltį](#learning-sandbox) ir sužinokite, kaip tai padaryti.

### Tada atidarykite Jupyter Notebook

- Pasirinkite vykdymo branduolį. Jei naudojate 1 arba 2 parinktį, pasirinkite **Python („GenAI“ kursas)**, dev konteinerio pateiktą Python 3.14.11 branduolį.

Dabar galite atlikti pratimus. Atkreipkite dėmesį, kad čia nėra _teisingų ir neteisingų_ atsakymų – tik galimybių tyrinėjimas bandymų ir klaidų būdu bei intuicijos apie tai, kas veikia su konkrečiu modeliu ir taikymo sritimi, ugdymas.

_Todėl šioje pamokoje nėra „Code Solution“ skilčių. Vietoj jų Notebook bus Markdown langeliai su pavadinimu „My Solution:“, kuriuose pateikiamas vienas galimo rezultato pavyzdys.._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Žinių patikrinimas

Kuris iš šių raginimų yra geras ir atitinka pagrįstą geriausią praktiką?

1. Parodyk man raudono automobilio vaizdą
2. Parodyk man raudono „Volvo“ XC90 automobilio vaizdą, kuriame automobilis stovi prie uolos saulei leidžiantis
3. Parodyk man raudono „Volvo“ XC90 automobilio vaizdą

A: 2 – tai geriausias raginimas, nes jame pateikiama informacija apie „ką“ ir nurodomos konkrečios detalės (ne bet koks automobilis, o konkretus gamintojas ir modelis) taip pat aprašoma aplinka. 3 variantas yra kitas geriausias, nes jame taip pat daug aprašomųjų detalių.

## 🚀 Iššūkis

Pabandykite panaudoti „užuominos“ metodą su raginimu: užbaikite sakinį „Parodyk man raudono „Volvo“ automobilio vaizdą ir “. Ką jis atsako ir kaip patobulintumėte raginimą?

## Puikiai padirbėta! Tęskite mokymąsi

Norite sužinoti daugiau apie įvairias raginimų kūrimo sąvokas? Apsilankykite [tolesnio mokymosi puslapyje](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir raskite kitų puikių šios temos išteklių.

Pereikite prie 5 pamokos, kurioje aptarsime [pažangius raginimų kūrimo metodus](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->