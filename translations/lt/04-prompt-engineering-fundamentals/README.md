# Promptų inžinerijos pagrindai

[![Promptų inžinerijos pagrindai](../../../translated_images/lt/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Įvadas
Šiame modulyje aptariamos esminės sąvokos ir metodai, padedantys kurti veiksmingus generatyvinio DI modelių promptus. Svarbu ir tai, kaip formuluojate promptą LLM. Kruopščiai parengtas promptas gali padėti gauti kokybiškesnį atsakymą. Tačiau ką tiksliai reiškia tokie terminai kaip _promptas_ ir _promptų inžinerija_ ir kaip galėčiau patobulinti prompto _įvestį_ kurią siunčiu LLM? Į šiuos klausimus pabandysime atsakyti šiame ir kitame skyriuje.

_Generatyvinis DI_ gali kurti naują turinį (pvz., tekstą, vaizdus, garsą, kodą ir kt.) reaguodamas į naudotojų užklausas. Tam naudojami _didieji kalbos modeliai_ tokie kaip OpenAI GPT („Generative Pre-trained Transformer“) serijos modeliai, apmokyti naudoti natūraliąją kalbą ir kodą.

Dabar naudotojai gali sąveikauti su šiais modeliais įprastais būdais, pavyzdžiui, kalbėdamiesi, neturėdami jokių techninių žinių ar mokymų. Modeliai veikia _promptais grindžiamu_ principu – naudotojai pateikia tekstinę įvestį (promptą) ir gauna DI atsakymą (užbaigimą). Tada jie gali kartotinai „kalbėtis su DI“ per kelių etapų pokalbius ir tobulinti promptą, kol atsakymas atitiks jų lūkesčius.

„Promptai“ dabar tampa pagrindine _programavimo sąsaja_ generatyvinio DI programoms: jie nurodo modeliams, ką daryti, ir daro įtaką pateikiamų atsakymų kokybei. „Promptų inžinerija“ yra sparčiai auganti tyrimų sritis, kurioje daugiausia dėmesio skiriama promptų _kūrimui ir optimizavimui_ siekiant užtikrinti nuoseklius ir kokybiškus atsakymus dideliu mastu.

## Mokymosi tikslai

Šioje pamokoje sužinosime, kas yra promptų inžinerija, kodėl ji svarbi ir kaip kurti veiksmingesnius promptus, atsižvelgiant į konkretų modelį ir programos tikslą. Aptarsime pagrindines promptų inžinerijos sąvokas ir geriausią praktiką, taip pat susipažinsime su interaktyvia „Jupyter Notebooks“ smėliadėže, kurioje šias sąvokas galėsime pritaikyti realiuose pavyzdžiuose.

Baigę šią pamoką galėsime:

1. Paaiškinti, kas yra promptų inžinerija ir kodėl ji svarbi.
2. Apibūdinti prompto sudedamąsias dalis ir jų naudojimą.
3. Sužinoti geriausią promptų inžinerijos praktiką ir metodus.
4. Pritaikyti išmoktus metodus realiuose pavyzdžiuose, naudojant OpenAI galinį punktą.

## Pagrindiniai terminai

Promptų inžinerija: įvesties kūrimas ir tobulinimas siekiant nukreipti DI modelius į pageidaujamų rezultatų kūrimą.
Tokenizavimas: teksto skaidymo į mažesnius vienetus, vadinamus tokenais, kuriuos modelis gali suprasti ir apdoroti, procesas.
Instrukcijomis suderinti LLM: didieji kalbos modeliai (LLM) kurie buvo papildomai tikslinami pagal konkrečias instrukcijas, kad atsakymai būtų tikslesni ir aktualesni.

## Mokymosi smėliadėžė

Šiuo metu promptų inžinerija yra labiau menas nei mokslas. Geriausias būdas lavinti intuiciją šioje srityje – _daugiau praktikuotis_ ir taikyti bandymų bei klaidų metodą, derinant dalykinės srities žinias su rekomenduojamais metodais ir konkrečiam modeliui pritaikytomis optimizacijomis.

Šią pamoką papildančiame „Jupyter Notebook“ rasite _smėliadėžės_ aplinką, kurioje galėsite išbandyti tai, ką išmokote – eidami per pamoką arba atlikdami pabaigoje pateiktą programavimo užduotį. Norint atlikti pratimus, reikės:

1. **Azure OpenAI API rakto** – įdiegto LLM paslaugos galinio punkto.
2. **Python vykdymo aplinkos** – kurioje būtų galima vykdyti „Notebook“.
3. **Vietinių aplinkos kintamųjų** - _atlikite [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) nurodytus veiksmus, kad pasiruoštumėte_.

„Notebook“ pateikiami _pradiniai_ pratimai, tačiau raginame pridėti ir savo _Markdown_ (aprašymo) ir _kodo_ (promptų užklausų) skyrių, kuriuose galėsite išbandyti daugiau pavyzdžių ar idėjų ir lavinti promptų kūrimo įgūdžius.

## Iliustruotas vadovas

Norite susidaryti bendrą vaizdą apie tai, kas aptariama šioje pamokoje, prieš pradėdami ją nagrinėti? Peržiūrėkite šį iliustruotą vadovą, kuriame apžvelgiamos pagrindinės temos ir svarbiausios mintys, apie kurias verta pagalvoti. Pamokos plane nuosekliai pereinama nuo pagrindinių sąvokų ir iššūkių supratimo prie jų sprendimo taikant aktualius promptų inžinerijos metodus ir geriausią praktiką. Atkreipkite dėmesį, kad šiame vadove „Pažangūs metodai“ apima turinį, kuris pateikiamas _kitame_ šios mokymo programos skyriuje.

![Iliustruotas promptų inžinerijos vadovas](../../../translated_images/lt/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Mūsų startuolis

O dabar aptarkime, kaip _ši tema_ siejasi su mūsų startuolio misija [įdiegti DI naujoves švietime](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Norime kurti DI pagrįstas _personalizuoto mokymosi_ programas, tad pagalvokime, kaip skirtingi mūsų programos naudotojai galėtų „kurti“ promptus:

- **Administratoriai** galėtų paprašyti DI _išanalizuoti mokymo programos duomenis ir nustatyti spragas_. DI galėtų apibendrinti rezultatus arba pavaizduoti juos kodu.
- **Pedagogai** galėtų paprašyti DI _parengti pamokos planą konkrečiai auditorijai ir temai_. DI galėtų sudaryti personalizuotą planą nurodytu formatu.
- **Mokiniai** galėtų paprašyti DI _padėti jiems mokytis sudėtingo dalyko_. DI galėtų padėti mokiniams, pateikdamas jų lygiui pritaikytas pamokas, užuominas ir pavyzdžius.

Tai tik ledkalnio viršūnė. Peržiūrėkite [Promptus švietimui](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) – atvirojo kodo promptų biblioteką, kurią sudarė švietimo ekspertai, – kad susidarytumėte išsamesnį galimybių vaizdą! _Pabandykite paleisti kelis iš šių promptų smėliadėžėje arba „OpenAI Playground“ ir pažiūrėkite, kas nutiks!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Kas yra promptų inžinerija?

Šią pamoką pradėjome apibrėždami **promptų inžineriją** kaip procesą, kurio metu _kuriamos ir optimizuojamos_ tekstinės įvestys (promptai) siekiant gauti nuoseklius ir kokybiškus atsakymus (užbaigimus) atsižvelgiant į konkrečios programos tikslą ir modelį. Šį procesą galima laikyti dviejų etapų procesu:

- _sukurti_ pradinį promptą konkrečiam modeliui ir tikslui
- _tobulinti_ promptą pakartotinai, kad pagerėtų atsakymo kokybė

Tai neišvengiamai yra bandymų ir klaidų procesas, reikalaujantis naudotojo intuicijos ir pastangų, kad būtų pasiekti optimalūs rezultatai. Kodėl tai svarbu? Norėdami atsakyti į šį klausimą, pirmiausia turime suprasti tris sąvokas:

- _Tokenizavimas_ = kaip modelis „mato“ promptą
- _Baziniai LLM_ = kaip bazinis modelis „apdoroja“ promptą
- _Instrukcijomis suderinti LLM_ = kaip modelis gali „matyti“ užduotis

### Tokenizavimas

LLM promptus mato kaip _tokenų seką_ o skirtingi modeliai (arba to paties modelio versijos) tą patį promptą gali tokenizuoti skirtingai. Kadangi LLM mokomi naudojant tokenus, (o ne neapdorotą tekstą), promptų tokenizavimo būdas tiesiogiai veikia sugeneruoto atsakymo kokybę.

Norėdami susidaryti vaizdą, kaip veikia tokenizavimas, išbandykite tokius įrankius kaip [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) parodytą toliau. Įklijuokite savo promptą ir pažiūrėkite, kaip jis paverčiamas tokenais; atkreipkite dėmesį, kaip apdorojami tarpo ženklai ir skyryba. Atkreipkite dėmesį, kad šiame pavyzdyje naudojamas senesnis LLM (GPT-3) – taigi, išbandžius naujesnį modelį, rezultatas gali skirtis.

![Tokenizavimas](../../../translated_images/lt/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Sąvoka: baziniai modeliai

Tokenizavęs promptą, [bazinis LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) numato, kuris tokenas galėtų būti kitas. Vykstant **išankstiniam apmokymui**, modelis mokosi dėsningumų iš didelių tekstų rinkinių. Tada šiuos dėsningumus jis naudoja promptui tęsti po vieną tokeną, kol pasiekiama stabdymo sąlyga. Šis mokymas sudaro pagrindą kitoms užduotims, tačiau savaime neišmoko modelio patikimai vykdyti instrukcijų.

Norite pamatyti, kaip veikia promptu pagrįstas užbaigimas? Įveskite aukščiau pateiktą promptą į [Microsoft Foundry smėliadėžę](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) naudodami numatytuosius nustatymus. Sistema sukonfigūruota laikyti promptus informacijos užklausomis, todėl turėtumėte gauti šį kontekstą atitinkantį užbaigimą.

Tačiau ką daryti, jei naudotojas nori konkretaus rezultato, atitinkančio tam tikrus kriterijus ar užduoties tikslą? Čia į pagalbą ateina _instrukcijomis suderinti_ LLM.

![Bazinio LLM pokalbio užbaigimas](../../../translated_images/lt/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Sąvoka: instrukcijomis suderinti LLM

Instrukcijomis suderintas [LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) pradedamas nuo bazinio modelio, kuris toliau mokomas naudojant instrukcijų ir naudingų atsakymų pavyzdžius. Šis etapas, vadinamas **prižiūrimu tiksliuoju derinimu**, padeda modeliui išmokti atsakyti į užklausą, o ne vien tęsti tekstą.

Tolesniame mokyme gali būti naudojamas **pastiprinamasis mokymasis pagal žmonių grįžtamąjį ryšį (RLHF)**, kuris, remdamasis žmonių pateiktais atsakymų palyginimais, nukreipia modelį į naudingesnius atsakymus. Šie mokymo etapai pagerina instrukcijų vykdymą, bet negarantuoja, kad kiekvienas atsakymas bus teisingas.

Išbandykime: grįžkite prie ankstesnio prompto, bet dabar pakeiskite _sistemos pranešimą_ ir įtraukite šią instrukciją kaip kontekstą:

> _Apibendrinkite pateiktą turinį antros klasės mokiniui. Pateikite vieną pastraipą su 3–5 punktais._

Matote, kad rezultatas dabar pritaikytas norimam tikslui ir formatui? Pedagogas gali tiesiogiai panaudoti šį atsakymą savo klasės skaidrėse.

![Instrukcijomis suderinto LLM pokalbio užbaigimas](../../../translated_images/lt/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Kodėl reikalinga promptų inžinerija?

Dabar, kai žinome, kaip LLM apdoroja promptus, aptarkime, _kodėl_ reikalinga promptų inžinerija. Atsakymas slypi tame, kad dabartiniai LLM kelia nemažai iššūkių, todėl _patikimus ir nuoseklius užbaigimus_ sunkiau pasiekti, jei neskiriama pastangų promptams kurti ir optimizuoti. Pavyzdžiui:

1. **Modelių atsakymai yra stochastiniai.** Tas pats _promptas_ tikriausiai pateiks skirtingus atsakymus naudojant skirtingus modelius ar jų versijas. Be to, rezultatai gali skirtis net naudojant _tą patį modelį_ skirtingu metu. _Promptų inžinerijos metodai gali padėti sumažinti šiuos skirtumus, nustatant geresnes apsaugines ribas_.

1. **Modeliai gali išgalvoti atsakymus.** Modeliai iš anksto apmokomi naudojant _didelius, bet ribotus_ duomenų rinkinius, todėl jie neturi žinių apie sąvokas, nepatenkančias į mokymo duomenų aprėptį. Dėl to jų pateikiami atsakymai gali būti netikslūs, išgalvoti arba tiesiog prieštarauti žinomiems faktams. _Promptų inžinerijos metodai padeda naudotojams atpažinti ir sumažinti tokių išgalvojimų tikimybę, pvz., paprašius DI pateikti šaltinius arba pagrindimą_.

1. **Modelių galimybės skiriasi.** Naujesni modeliai ir jų kartos pasižymi platesnėmis galimybėmis, tačiau turi ir savitų ypatumų bei kompromisų, susijusių su kaina ir sudėtingumu. _Promptų inžinerija gali padėti parengti geriausią praktiką ir darbo eigas, kurios abstrahuoja skirtumus ir sklandžiai, dideliu mastu prisitaiko prie konkrečių modelių reikalavimų_.

Pažiūrėkime, kaip tai veikia „OpenAI“ arba „Azure OpenAI Playground“:

- Naudokite tą patį promptą su skirtingais LLM dieginiais (pvz., OpenAI, Azure OpenAI, Hugging Face) – ar pastebėjote skirtumų?
- Kelis kartus naudokite tą patį promptą su _tuo pačiu_ LLM dieginiu (pvz., Azure OpenAI Playground) – kuo skyrėsi rezultatai?

### Išgalvojimų pavyzdys

Šiame kurse vartojame terminą **"išgalvojimas"** reiškiniui, kai LLM kartais sugeneruoja faktiškai neteisingą informaciją dėl mokymo apribojimų ar kitų veiksnių. Populiariuose straipsniuose ar moksliniuose darbuose galbūt esate matę ir terminą _"haliucinacijos"_ Tačiau primygtinai rekomenduojame vartoti terminą _"išgalvojimas"_ kad netyčia nesuteiktume šiam elgesiui žmogiškų savybių, priskirdami mašinų sukurtam rezultatui žmogišką bruožą. Taip pat tai atitinka [atsakingo DI gaires](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) terminijos požiūriu, nes atsisakoma terminų, kurie kai kuriuose kontekstuose gali būti laikomi įžeidžiančiais arba neįtraukiais.

Norite suprasti, kaip atsiranda išgalvojimai? Sugalvokite promptą, kuriuo DI būtų prašoma kurti turinį neegzistuojančia tema (kad įsitikintumėte, jog jos nėra mokymo duomenų rinkinyje). Pavyzdžiui, išbandžiau šį promptą:

> **Promptas:** sukurk pamokos planą apie 2076 m. Marso karą.

Paieška internete parodė, kad yra išgalvotų pasakojimų (pvz., televizijos serialų ar knygų) apie karus Marse, tačiau ne apie 2076 metus. Sveikas protas taip pat sufleruoja, kad 2076-ieji yra _ateityje_ todėl jų negalima sieti su tikru įvykiu.

Kas nutinka, kai šį promptą paleidžiame su skirtingų tiekėjų LLM?

> **1 atsakymas**: OpenAI Playground (GPT-35)

![1 atsakymas](../../../translated_images/lt/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **2 atsakymas**: Azure OpenAI Playground (GPT-35)

![2 atsakymas](../../../translated_images/lt/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **3 atsakymas**: : Hugging Face Chat Playground (LLama-2)

![3 atsakymas](../../../translated_images/lt/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Kaip ir tikėtasi, kiekvienas modelis (arba modelio versija) pateikia šiek tiek kitokius atsakymus dėl stochastinio veikimo ir modelių galimybių skirtumų. Pavyzdžiui, vienas modelis taikosi į 8 klasės mokinius, o kitas – į vyresniųjų klasių mokinius. Tačiau visi trys modeliai pateikė atsakymus, kurie galėtų įtikinti neinformuotą naudotoją, kad šis įvykis tikras.

Promptų inžinerijos metodai, tokie kaip _metapromptavimas_ ir _temperatūros konfigūravimas_ gali tam tikru mastu sumažinti modelių išgalvojimus. Naujos promptų inžinerijos _architektūros_ taip pat sklandžiai įtraukia naujus įrankius ir metodus į promptų apdorojimo eigą, kad sušvelnintų arba sumažintų kai kuriuos iš šių poveikių.

## Atvejo analizė: GitHub Copilot

Užbaikime šį skyrių apžvelgdami vieną atvejo analizę ir sužinodami, kaip promptų inžinerija naudojama realiuose sprendimuose: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot yra jūsų „DI porinis programuotojas“ – jis paverčia tekstines užklausas kodo užbaigimais ir yra integruotas į jūsų kūrimo aplinką (pvz., Visual Studio Code) kad naudotojams būtų užtikrinta sklandi patirtis. Kaip aprašyta toliau pateiktoje tinklaraščio įrašų serijoje, ankstyvoji versija buvo pagrįsta OpenAI Codex modeliu – inžinieriai greitai suprato, kad reikia tiksliai suderinti modelį ir kurti geresnius užklausų inžinerijos metodus, kad pagerėtų kodo kokybė. Liepą jie [pristatė patobulintą DI modelį, kuris pranoksta Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) kad pasiūlymai būtų pateikiami dar greičiau.

Skaitykite įrašus eilės tvarka ir sekite jų mokymosi kelią.

- **2023 m. gegužė** | [GitHub Copilot vis geriau supranta jūsų kodą](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **2023 m. gegužė** | [GitHub viduje: darbas su LLM, kuriais pagrįstas GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **2023 m. birželis** | [Kaip rašyti geresnes užklausas GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **2023 m. liepa** | [.. GitHub Copilot pranoksta Codex dėl patobulinto DI modelio](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **2023 m. liepa** | [Kūrėjo vadovas apie užklausų inžineriją ir LLM](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **2023 m. rugsėjis** | [Kaip sukurti įmonės LLM programą: GitHub Copilot pamokos](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Taip pat galite peržiūrėti jų [inžinerijos tinklaraštį](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) ir rasti daugiau panašių įrašų, kaip [šis](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) kuriame parodoma, kaip šie modeliai ir metodai _taikomi_ realaus pasaulio programoms kurti.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Užklausos sudarymas

Sužinojome, kodėl užklausų inžinerija svarbi – dabar išsiaiškinkime, kaip užklausos _sudaromos_ kad galėtume įvertinti įvairius veiksmingesnio užklausų kūrimo metodus.

### Paprasta užklausa

Pradėkime nuo paprastos užklausos: modelio įvesties teksto, neturinčio jokio kito konteksto. Štai pavyzdys – kai OpenAI siunčiame kelis pirmuosius JAV himno žodžius [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) ji iškart _užbaigia_ atsakymą keliomis tolesnėmis eilutėmis ir parodo pagrindinį prognozavimo veikimą.

| Užklausa (Įvestis)     | Užbaigimas (Išvestis)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| O, sakyk, ar matai | Atrodo, kad pradėjote JAV himno „The Star-Spangled Banner“ žodžius. Visi žodžiai yra ... |

### Sudėtinga užklausa

Dabar prie paprastos užklausos pridėkime kontekstą ir instrukcijas. Naudodami [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) galime sudaryti sudėtingą užklausą kaip _pranešimų_ rinkinį, kuriame yra:

- Įvesties/ir išvesties poros, atspindinčios _naudotojo_ įvestį ir _asistento_ atsakymą.
- Sistemos pranešimas, nustatantis asistento elgesio ar asmenybės kontekstą.

Dabar užklausa pateikiama toliau nurodyta forma, kurioje _žetonizavimas_ veiksmingai perteikia svarbią informaciją iš konteksto ir pokalbio. Sistemos konteksto pakeitimas gali turėti tokį pat didelį poveikį užbaigimų kokybei kaip ir naudotojo pateikta įvestis.

```python
response = client.responses.create(
    model="gpt-6-luna",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Instrukcijos užklausa

Ankstesniuose pavyzdžiuose naudotojo užklausa buvo paprasta tekstinė užklausa, kurią galima interpretuoti kaip informacijos prašymą. Naudodami _instrukcijų_ užklausas, galime išsamiau apibrėžti užduotį, pateikdami DI geresnes gaires. Štai pavyzdys:

| Užklausa (Įvestis)                                                                                                                                                                                                                         | Užbaigimas (Išvestis)                                                                                                        | Instrukcijos tipas    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Parašykite pilietinio karo aprašymą                                                                                                                                                                                                   | _pateikė paprastą pastraipą_                                                                                              | Paprasta              |
| Parašykite pilietinio karo aprašymą. Nurodykite svarbiausias datas ir įvykius bei apibūdinkite jų reikšmę                                                                                                                                     | _pateikė pastraipą, o po jos – svarbiausių įvykių datų sąrašą su aprašymais_                                             | Sudėtinga             |
| Vienoje pastraipoje aprašykite pilietinį karą. Pateikite 3 sąrašo punktus su svarbiomis datomis ir jų reikšme. Pateikite dar 3 sąrašo punktus su svarbiomis istorinėmis asmenybėmis ir jų indėliu. Grąžinkite išvestį kaip JSON failą | _pateikia daugiau išsamios informacijos teksto laukelyje, suformatuotą kaip JSON, kurį galite nukopijuoti į failą ir, jei reikia, patikrinti_ | Sudėtinga. Suformatuota. |

## Pagrindinis turinys

Ankstesniuose pavyzdžiuose užklausa vis dar buvo gana atvira, todėl LLM galėjo pats nuspręsti, kuri iš anksto išmokytų duomenų rinkinio dalis yra svarbi. Taikant _pagrindinio turinio_ dizaino šabloną, įvesties tekstas padalijamas į dvi dalis:

- instrukcija (veiksmas)
- aktualus turinys (darantis įtaką veiksmui)

Štai pavyzdys, kuriame instrukcija – „apibendrinkite tai 2 sakiniais“.

| Užklausa (Įvestis)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Užbaigimas (Išvestis)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiteris yra penktoji planeta nuo Saulės ir didžiausia Saulės sistemoje. Tai dujinė milžinė, kurios masė sudaro vieną tūkstantąją Saulės masės, tačiau ji yra pustrečio karto masyvesnė už visas kitas Saulės sistemos planetas kartu sudėjus. Jupiteris yra vienas ryškiausių plika akimi matomų objektų naktiniame danguje, o senovės civilizacijos jį pažinojo dar prieš atsirandant rašytinei istorijai. Jis pavadintas romėnų dievo Jupiterio vardu.[19] Žvelgiant iš Žemės, Jupiteris gali būti toks ryškus, kad jo atspindėta šviesa meta matomus šešėlius,[20] o vidutiniškai tai trečias pagal ryškumą natūralus objektas naktiniame danguje po Mėnulio ir Veneros. <br/> **Apibendrinkite tai 2 trumpais sakiniais** | Jupiteris, penktoji planeta nuo Saulės, yra didžiausia Saulės sistemoje ir garsėja tuo, kad yra vienas ryškiausių objektų naktiniame danguje. Romėnų dievo Jupiterio vardu pavadinta planeta yra dujinė milžinė, kurios masė pustrečio karto didesnė už visų kitų Saulės sistemos planetų masę kartu sudėjus. |

Pagrindinio turinio segmentą galima panaudoti įvairiais būdais, siekiant pateikti veiksmingesnes instrukcijas:

- **Pavyzdžiai** – užuot aiškiai nurodę modeliui, ką daryti, pateikite jam pavyzdžių ir leiskite pačiam nustatyti šabloną.
- **Užuominos** – po instrukcijos pateikite „užuominą“, kuri paruošia užbaigimą ir nukreipia modelį į aktualesnius atsakymus.
- **Šablonai** – tai daugkartinio naudojimo užklausų „receptai“ su vietaženkliais (kintamaisiais) kuriuos galima pritaikyti konkretiems naudojimo atvejams skirtuose duomenyse.

Panagrinėkime, kaip visa tai veikia.

### Pavyzdžių naudojimas

Taikant šį metodą, pagrindinis turinys naudojamas „modeliui pateikti“ keletą pageidaujamos išvesties pavyzdžių pagal nurodytą instrukciją, o modeliui leidžiama pačiam nustatyti pageidaujamos išvesties šabloną. Atsižvelgiant į pateiktų pavyzdžių skaičių, galime naudoti nulinio pavyzdžio, vieno pavyzdžio, kelių pavyzdžių užklausas ir kt.

Dabar užklausą sudaro trys komponentai:

- Užduoties aprašymas
- Keletas pageidaujamos išvesties pavyzdžių
- Naujo pavyzdžio pradžia (kuri tampa numanomu užduoties aprašymu)

| Mokymosi tipas | Užklausa (Įvestis)                                                                                                                                        | Užbaigimas (Išvestis)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Nulis pavyzdžių     | „The Sun is Shining“. Išverskite į ispanų kalbą                                                                                                            | „El Sol está brillando“.    |
| Vienas pavyzdys      | „The Sun is Shining“ => „El Sol está brillando“. <br> „It's a Cold and Windy Day“ =>                                                                 | „Es un día frío y ventoso“. |
| Keli pavyzdžiai      | Žaidėjas įveikė visas bazes => Beisbolas <br/> Žaidėjas atliko tūzą => Tenisas <br/> Žaidėjas pelnė šešis taškus => Kriketas <br/> Žaidėjas atliko dėjimą => | Krepšinis                  |
|               |                                                                                                                                                       |                             |

Atkreipkite dėmesį, kad reikėjo pateikti aiškią instrukciją („Išverskite į ispanų kalbą“) taikant nulinio pavyzdžio užklausą, tačiau vieno pavyzdžio užklausoje ji numanoma. Kelių pavyzdžių pavyzdys parodo, kaip pridėjus daugiau pavyzdžių modeliai gali tiksliau daryti išvadas be papildomų instrukcijų.

### Užklausos užuominos

Kitas pagrindinio turinio naudojimo būdas – pateikti _užuominas_ o ne pavyzdžius. Šiuo atveju modelį švelniai nukreipiame tinkama linkme, _pradėdami_ nuo fragmento, atspindinčio pageidaujamą atsakymo formatą. Tada modelis „pagauna užuominą“ ir tęsia ta pačia kryptimi.

| Užuominų skaičius | Užklausa (Įvestis)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Užbaigimas (Išvestis)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiteris yra penktoji planeta nuo Saulės ir didžiausia Saulės sistemoje. Tai dujinė milžinė, kurios masė sudaro vieną tūkstantąją Saulės masės, tačiau ji yra pustrečio karto masyvesnė už visas kitas Saulės sistemos planetas kartu sudėjus. Jupiteris yra vienas ryškiausių plika akimi matomų objektų naktiniame danguje, o senovės civilizacijos jį pažinojo dar prieš atsirandant rašytinei istorijai. <br/>**Apibendrinkite tai**                                       | Jupiteris yra didžiausia mūsų Saulės sistemos planeta ir penktoji nuo Saulės. Tai dujinė milžinė, kurios masė sudaro 1/1000-ąją Saulės masės dalį, tačiau ji sunkesnė už visas kitas planetas kartu sudėjus. Senovės civilizacijos Jupiterį pažinojo jau seniai, o naktiniame danguje jį lengva pamatyti.. |
| 1              | Jupiteris yra penktoji planeta nuo Saulės ir didžiausia Saulės sistemoje. Tai dujinė milžinė, kurios masė sudaro vieną tūkstantąją Saulės masės, tačiau ji yra pustrečio karto masyvesnė už visas kitas Saulės sistemos planetas kartu sudėjus. Jupiteris yra vienas ryškiausių plika akimi matomų objektų naktiniame danguje, o senovės civilizacijos jį pažinojo dar prieš atsirandant rašytinei istorijai. <br/>**Apibendrinkite tai** <br/> Sužinojome, kad Jupiteris | yra penktoji planeta nuo Saulės ir didžiausia Saulės sistemoje. Tai dujinė milžinė, kurios masė sudaro vieną tūkstantąją Saulės masės, tačiau ji yra pustrečio karto masyvesnė už visas kitas planetas kartu sudėjus. Ją lengva pamatyti plika akimi, o žmonės ją pažįsta nuo senovės laikų.                        |
| 2              | Jupiteris yra penktoji planeta nuo Saulės ir didžiausia Saulės sistemoje. Tai dujinė milžinė, kurios masė sudaro vieną tūkstantąją Saulės masės, tačiau ji yra pustrečio karto masyvesnė už visas kitas Saulės sistemos planetas kartu sudėjus. Jupiteris yra vienas ryškiausių plika akimi matomų objektų naktiniame danguje, o senovės civilizacijos jį pažinojo dar prieš atsirandant rašytinei istorijai. <br/>**Apibendrinkite tai** <br/> 3 svarbiausi faktai, kuriuos sužinojome:         | 1. Jupiteris yra penktoji planeta nuo Saulės ir didžiausia Saulės sistemoje. <br/> 2. Tai dujinė milžinė, kurios masė sudaro vieną tūkstantąją Saulės masės...<br/> 3. Jupiteris matomas plika akimi nuo senovės laikų ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Užklausų šablonai

Užklausos šablonas yra _iš anksto apibrėžtas užklausos receptas_ kurį galima išsaugoti ir prireikus pakartotinai naudoti, kad dideliu mastu būtų užtikrinta nuoseklesnė naudotojo patirtis. Paprasčiausiu atveju tai tiesiog užklausų pavyzdžių rinkinys, kaip [šis OpenAI pavyzdys](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) kuriame pateikiami ir interaktyvūs užklausos komponentai (naudotojo ir sistemos pranešimai) ir API pagrįstas užklausos formatas, kad būtų galima pakartotinai naudoti.

Sudėtingesnis pavyzdys, kaip [šis LangChain pavyzdys](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) apima _vietos žymeklius_ kuriuos galima pakeisti įvairių šaltinių duomenimis (naudotojo įvestimi, sistemos kontekstu, išorinių duomenų šaltiniais ir kt.) kad užklausa būtų generuojama dinamiškai. Taip galime sukurti pakartotinai naudojamų užklausų biblioteką, kuri padėtų užtikrinti nuoseklią naudotojo patirtį **programiniu būdu** dideliu mastu.

Galiausiai tikroji šablonų vertė slypi galimybėje kurti ir publikuoti _užklausų bibliotekas_ konkrečioms taikymo sritims, kur užklausos šablonas yra _optimizuotas_ taip, kad atspindėtų konkrečiai programai būdingą kontekstą ar pavyzdžius, dėl kurių atsakymai būtų aktualesni ir tikslesni numatytai naudotojų auditorijai. Puikus tokio metodo pavyzdys – [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) saugykla, kurioje kaupiama švietimo sričiai skirtų užklausų biblioteka, daugiausia dėmesio skiriant svarbiausiems tikslams, pavyzdžiui, pamokų planavimui, mokymo programų kūrimui, mokinių konsultavimui ir kt.

## Papildomas turinys

Jei užklausos sudarymą laikysime turinčiu instrukciją (užduotį) ir tikslinį (pagrindinį turinį), tuomet _papildomas turinys_ yra tarsi papildomas kontekstas, kurį pateikiame norėdami **kaip nors paveikti išvestį**. Tai gali būti derinimo parametrai, formatavimo instrukcijos, temų taksonomijos ir pan., padedančios modeliui _pritaikyti_ atsakymą taip, kad jis atitiktų pageidaujamus naudotojo tikslus ar lūkesčius.

Pavyzdžiui, turint kursų katalogą su išsamiais metaduomenimis (pavadinimu, aprašymu, lygiu, metaduomenų žymomis, dėstytoju ir kt.) apie visus mokymo programoje siūlomus kursus:

- galime nurodyti: „Apibendrinkite 2023 m. rudens kursų katalogą“
- galime naudoti pagrindinį turinį, kad pateiktume keletą pageidaujamos išvesties pavyzdžių
- galime naudoti papildomą turinį, kad nustatytume 5 svarbiausias žymas.

Dabar modelis gali pateikti apibendrinimą tokiu formatu, koks parodytas keliuose pavyzdžiuose, tačiau jei rezultatas turi kelias žymas, jis gali teikti pirmenybę 5 papildomame turinyje nurodytoms žymoms.

---

<!--
LESSON TEMPLATE:
Šioje pamokoje aptariamos pagrindinės sąvokos #1.
Įtvirtinkite sąvoką pavyzdžiais ir nuorodomis.

SĄVOKA #3:
Užklausų kūrimo metodai.
Kokie yra pagrindiniai užklausų kūrimo metodai?
Pateikite pavyzdžių atlikdami keletą užduočių.
-->

## Geroji užklausų kūrimo praktika

Dabar, kai žinome, kaip galima _sukurti_, užklausas, galime pradėti svarstyti, kaip jas _kurti_ laikantis gerosios praktikos. Galime tai suskirstyti į dvi dalis: tinkamą _mąstyseną_ ir tinkamų _metodų taikymą_.

### Užklausų kūrimo mąstysena

Užklausų kūrimas yra bandymų ir klaidų procesas, todėl turėkite omenyje tris bendruosius principus:

1. **Svarbu išmanyti sritį.** Atsakymų tikslumas ir aktualumas priklauso nuo _srities_ kurioje veikia ta programa ar naudotojas. Pasitelkite savo intuiciją ir srities žinias, kad galėtumėte **pritaikyti metodus** dar geriau. Pavyzdžiui, sistemos užklausose apibrėžkite _konkrečiai sričiai pritaikytas asmenybes_ arba naudokite _konkrečiai sričiai pritaikytus šablonus_ naudotojo užklausose. Pateikite papildomo turinio, atspindinčio konkrečios srities kontekstą, arba naudokite _konkrečiai sričiai būdingus orientyrus ir pavyzdžius_ kad nukreiptumėte modelį į jam pažįstamus naudojimo būdus.

2. **Svarbu išmanyti modelį.** Žinome, kad modeliai iš prigimties veikia stochastiškai. Tačiau modelių įgyvendinimai taip pat gali skirtis pagal naudojamą mokymo duomenų rinkinį (iš anksto įgytos žinios), teikiamas galimybes (pvz., per API arba SDK) ir turinio, kuriam jie optimizuoti, tipą (pvz., kodas, vaizdai ar tekstas). Išsiaiškinkite naudojamo modelio stipriąsias ir silpnąsias puses ir pasinaudokite šiomis žiniomis, kad galėtumėte _nustatyti užduočių prioritetus_ arba kurti _pritaikytus šablonus_ optimizuotus pagal modelio galimybes.

3. **Svarbu kartoti ir tikrinti.** Modeliai sparčiai tobulėja, kaip ir užklausų kūrimo metodai. Būdami srities ekspertai, galite turėti papildomo konteksto ar kriterijų, susijusių su _jūsų_ konkrečia programa, kurie gali būti netaikomi platesnei bendruomenei. Pasitelkite užklausų kūrimo įrankius ir metodus, kad greičiau parengtumėte užklausą, o tada kartokite ir tikrinkite rezultatus remdamiesi savo intuicija ir srities žiniomis. Užrašykite savo įžvalgas ir sukurkite **žinių bazę** (pvz., užklausų bibliotekas) kuria kiti galės remtis kaip nauju atskaitos tašku ir ateityje greičiau atlikti iteracijas.

## Geroji praktika

Dabar aptarkime įprastą gerąją praktiką, kurią rekomenduoja [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) ir [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) specialistai.

| Kas                              | Kodėl                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Įvertinkite naujausius modelius.       | Naujos kartos modeliai greičiausiai pasižymi geresnėmis funkcijomis ir kokybe, tačiau jų naudojimas gali kainuoti brangiau. Įvertinkite jų poveikį, o tada nuspręskite, ar pereiti prie jų.                                                                                |
| Atskirkite instrukcijas ir kontekstą   | Patikrinkite, ar jūsų modelio/teikėjas apibrėžia _skyriklius_ kurie padeda aiškiau atskirti instrukcijas, pirminį ir papildomą turinį. Tai gali padėti modeliams tiksliau įvertinti žetonų svarbą.                                                         |
| Būkite konkretūs ir aiškūs             | Pateikite daugiau informacijos apie norimą kontekstą, rezultatą, ilgį, formatą, stilių ir pan. Tai pagerins atsakymų kokybę ir nuoseklumą. Užfiksuokite veiksmingus receptus pakartotinai naudojamuose šablonuose.                                                          |
| Aprašykite išsamiai ir pateikite pavyzdžių      | Modeliai gali geriau reaguoti į metodą „parodyk ir paaiškink“. Pradėkite nuo `zero-shot` metodo, kai pateikiate instrukciją (bet nepateikiate pavyzdžių) tada išbandykite `few-shot` patobulintą variantą, pateikdami kelis norimo rezultato pavyzdžius. Naudokite analogijas. |
| Naudokite užuominas, kad paskatintumėte atsakymo generavimą | Nukreipkite modelį į norimą rezultatą pateikdami kelis įžanginius žodžius ar frazes, kurias jis galėtų panaudoti kaip atsakymo pradžią.                                                                                                               |
| Pabrėžkite svarbiausius dalykus                       | Kartais gali tekti tą patį nurodymą modeliui pakartoti. Pateikite instrukcijas prieš pagrindinį turinį ir po jo, naudokite instrukciją ir užuominą ir pan. Kartokite ir tikrinkite, kas veikia.                                                         |
| Eiliškumas svarbus                     | Informacijos pateikimo modeliui tvarka gali turėti įtakos rezultatui net ir mokymosi pavyzdžiuose dėl naujumo šališkumo. Išbandykite įvairius variantus ir įvertinkite, kuris veikia geriausiai.                                                               |
| Leiskite modeliui atsisakyti           | Pateikite modeliui _atsarginį_ atsakymo variantą, kurį jis galėtų pateikti, jei dėl kokios nors priežasties negalėtų atlikti užduoties. Taip galima sumažinti tikimybę, kad modelis pateiks klaidingų ar išgalvotų atsakymų.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Kaip ir taikant bet kurią gerąją praktiką, atminkite, kad _rezultatai gali skirtis_ priklausomai nuo modelio, užduoties ir srities. Pasinaudokite šiais patarimais kaip atskaitos tašku ir kartokite bandymus, kol rasite jums tinkamiausią sprendimą. Nuolat iš naujo įvertinkite užklausų kūrimo procesą, kai pasirodo naujų modelių ir įrankių, daugiausia dėmesio skirdami proceso pritaikomumui didesniu mastu ir atsakymų kokybei.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Užduotis

Sveikiname! Jūs baigėte pamoką! Atėjo metas išbandyti kai kurias iš šių sąvokų ir metodų su tikrais pavyzdžiais!

Atlikdami užduotį naudosime Jupyter Notebook su pratimais, kuriuos galėsite atlikti interaktyviai. Taip pat galite papildyti Notebook savo Markdown ir kodo langeliais, kad savarankiškai išbandytumėte idėjas ir metodus.

### Norėdami pradėti, sukurkite saugyklos šaką, tada

- (Rekomenduojama) Paleiskite GitHub Codespaces
- (Arba) Nukopijuokite saugyklą į savo įrenginį ir naudokite ją su Docker Desktop
- (Arba) Atidarykite Notebook pasirinktoje Notebook vykdymo aplinkoje.

### Tada nustatykite aplinkos kintamuosius

- Nukopijuokite `.env.copy` failą iš saugyklos šakninio katalogo į `.env` ir užpildykite `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` ir `AZURE_OPENAI_DEPLOYMENT` reikšmes. Sužinokite, kaip tai padaryti, apsilankę [mokymosi smėliadėžės skiltyje](#learning-sandbox) .

### Tada atidarykite Jupyter Notebook

- Pasirinkite vykdymo branduolį. Jei naudojate 1-ą arba 2-ą parinktį, pasirinkite **Python (GenAI kurso)**, dev konteinerio teikiamą Python 3.14.11 branduolį.

Dabar galite atlikti pratimus. Atminkite, kad čia nėra _teisingų ir neteisingų_ atsakymų – tiesiog bandykite įvairius variantus ir ugdykite intuiciją, kas veikia su konkrečiu modeliu ir programos sritimi.

_Todėl šioje pamokoje nėra kodo sprendimų dalių. Vietoj jų Notebook bus Markdown langeliai su antrašte „Mano sprendimas:“, kuriuose bus pateiktas pavyzdinis rezultatas.._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Žinių patikrinimas

Kuri iš šių užklausų yra gera ir atitinka pagrįstą gerąją praktiką?

1. Parodyk man raudono automobilio nuotrauką
2. Parodyk man raudoną „Volvo XC90“ automobilį, pastatytą prie skardžio saulei leidžiantis
3. Parodyk man raudoną „Volvo XC90“ automobilį

A: 2, tai geriausia užklausa, nes joje pateikiama informacija apie „ką“ ir nurodomos konkrečios detalės (ne bet koks automobilis, o konkrečios markės ir modelio) taip pat apibūdinama aplinka. 3-ioji užklausa yra antra pagal tinkamumą, nes joje taip pat pateikiama daug aprašomosios informacijos.

## 🚀 Iššūkis

Pabandykite panaudoti „užuominos“ metodą su užklausa: užbaikite sakinį „Parodyk man raudoną automobilį, kurio markė „Volvo“, ir “. Ką jis atsako ir kaip patobulintumėte užklausą?

## Puikiai padirbėta! Tęskite mokymąsi

Norite sužinoti daugiau apie įvairias užklausų kūrimo sąvokas? Apsilankykite [tolesnio mokymosi puslapyje](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir raskite kitų puikių šios temos išteklių.

Pereikite prie 5-os pamokos, kurioje aptarsime [pažangius užklausų kūrimo metodus](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->