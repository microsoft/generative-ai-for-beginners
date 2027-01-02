# LLM teikėjo pasirinkimas ir konfigūravimas 🔑

Užduotis **galima** taip pat sukonfigūruoti darbui su vienu ar keliais didžiųjų kalbos modelių (LLM) diegimais per palaikomą paslaugų teikėją, pvz., OpenAI, Azure ar Hugging Face. Jie suteikia _prieglobos galinį punktą_ (API) kurį galime pasiekti programiškai, turėdami tinkamus prisijungimo duomenis (API raktą arba prieigos raktą). Šiame kurse aptariame šiuos teikėjus:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) su įvairiais modeliais, įskaitant pagrindinę GPT seriją.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) OpenAI modeliams, daugiausia dėmesio skiriant parengčiai įmonėms
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft ir kitų modeliams; autentifikavimas Microsoft Entra ID arba ištekliaus API raktu, jei tai palaiko galinis punktas
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) atvirojo kodo modeliams ir išvadų serveriui
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) arba [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) išvadoms įrenginyje atlikti po pradinio atsisiuntimo, atskirai patikrinant modelio/vykdymo aplinkos palaikymą

**Šiems pratimams reikės naudoti savo paskyras**. Užduotys neprivalomos, todėl galite pasirinkti konfigūruoti vieną, visus arba nė vieno teikėjo, atsižvelgdami į savo interesus. Šiek tiek informacijos apie registraciją:

| Registracija | Kaina | API raktas | Žaidimų aikštelė | Pastabos |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Kainodara](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Pagal projektą](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Be kodo, žiniatinklis](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Galimi keli modeliai |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Kainodara](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK greitoji pradžia](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio greitoji pradžia](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Prieiga suteikiama tik pateikus paraišką iš anksto](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Kainodara](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Projekto sąranka](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry žaidimų aikštelė](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Reikalinga Azure prenumerata; patikrinkite modelio/įrankio mokesčius, bandomojo laikotarpio tinkamumą ir kvotas |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Kainodara](https://huggingface.co/pricing) | [Prieigos žetonai](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat modelių pasirinkimas ribotas](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Veikia jūsų įrenginyje; reikalinga aparatinė įranga ir/vietos saugykloje | Nereikalinga | [Vietinė CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Peržiūros versija; po atsisiuntimo galima atlikti išvadas neprisijungus, tačiau funkcijos neprilygsta debesijos API |
| | | | | |

Vadovaudamiesi toliau pateiktomis instrukcijomis _sukonfigūruokite_ šią saugyklą, kad galėtumėte naudoti skirtingus teikėjus. Užduočių, kurioms reikia konkretaus teikėjo, failų pavadinimuose bus viena iš šių žymų:

- `aoai` - reikalingas Azure OpenAI galinis punktas ir raktas
- `oai` - reikalingas OpenAI galinis punktas ir raktas
- `hf` - reikalingas Hugging Face prieigos raktas
- `githubmodels` - senasis failo pavadinimo prefiksas; šiuose pavyzdžiuose naudojami Microsoft Foundry Models. Daugumai reikia rakto; atskiras Lesson 06 Python recepto scenarijus taip pat palaiko Entra ID.

Galite sukonfigūruoti vieną, nė vieno arba visus teikėjus. Susijusios užduotys tiesiog pateiks klaidą, jei trūks prisijungimo duomenų.

## Modelio gyvavimo ciklo peržiūra

Prieš diegdami patikrinkite, ar pasirinktas modelis bus prieinamas tiek laiko, kiek jums reikia. **Nebenaudojimo paskelbimas** gali neleisti naujiems besimokantiesiems diegti modelio, net jei esami diegimai tebeveikia; **eksploatavimo nutraukimas** sustabdo išvadų vykdymą. Ši peržiūra patikrinta **2026 m. gruodžio 11 d.** mokymosi laikotarpiui, kuris baigiasi **2027 m. birželio 11 d.**.

Toliau pateikti pasirinkimai pagrįsti šiuo metu paskelbta informacija, o ne pažadu, kad teikėjai nepaskelbs nieko naujo. Azure ir tiesioginis OpenAI taiko skirtingus grafikus. Patikrinkite tikslią modelio **versiją**, prieglobos paslaugą, regioną ir diegimo tipą (tai, kaip Azure teikia modelį ir skaičiuoja jo kainą), o ne pasikliaukite vien modelio pavadinimu.

| Pavyzdžio eiga | Pasirinkimas arba esamas apribojimas | Peržiūros rezultatas |
| --- | --- | --- |
| Azure/Foundry tekstas, Responses API | `gpt-6-luna`, versija `2026-09-22` | **Atitinka įprastos politikos gyvavimo ciklo laikotarpį; riboti tiesioginiai teksto patikrinimai sėkmingi.** Patvirtinta bendrojo prieinamumo (GA) paleidimo data – **2026 m. rugsėjo 22 d.** ir pagal Azure dvylikos mėnesių politiką gaunama **pagal politiką nustatyta nebenaudojimo data – 2027 m. rugsėjo 22 d.**. Atskirai numatytas eksploatavimo nutraukimas **2028 m. kovo 11 d.**, patvirtintas grafiku ir Models API. Abi datos vėlesnės už peržiūros ribinę datą; gyvavimo ciklo datos nepatvirtina visos laboratorinės užduoties. Toliau žr. patikros apimtį. |
| Temperatūros pratimai, 04 pamoka/06 | `gpt-6-luna` naudojant Chat Completions | Nustatykite `reasoning_effort="none"` ir naudokite `max_completion_tokens`. Atrankos valdikliai lieka pratimo dalimi; tai nėra bendra taisyklė visiems samprotavimo modeliams. |
| Tiesioginis OpenAI tekstas, Responses API | `gpt-6-luna` | Aktyvus, o patikrintame grafike apie išjungimą nepranešta; vien tai **nepatvirtina, kad šešis mėnesius nebus paskelbtas nebenaudojimas**. Tiesioginis OpenAI `gpt-5-mini` išjungiamas **2026 m. gruodžio 11 d.**, kitaip nei Azure grafike. |
| Azure įterpiniai, įskaitant 20 pamoką | `text-embedding-3-small`, versija `1` | Šiuo metu GA; numatytas eksploatavimo nutraukimas **2028 m. vasario 9 d.** palaiko išvadų vykdymo laikotarpį prenumeratoms, kurios modelį įdiegia, kol jis tinkamas naudoti. **Nepatikrinta, ar mokymosi laikotarpiu modelis bus prieinamas naujoms prenumeratoms.** Vėlesnė eksploatavimo nutraukimo data nepailgina prieigos naujiems klientams. Dokumentams ir užklausoms naudokite vieną diegimą ir atitinkamus matmenis; pakeitę modelį iš naujo sukurkite visus saugomus vektorius ir indeksą. |
| Vaizdų generavimas, 09 pamoka | Python/TypeScript: `gpt-image-2.5-flare` naudojant v1 Images API | **Neatitinka griežto gyvavimo ciklo laikotarpio; galima tik migruoti neprisijungus.** Azure grafike nurodyta versija `2026-09-09` ir eksploatavimo nutraukimas **2027 m. rugsėjo 9 d.**, o API nuorodoje nurodyta momentinė versija `2026-09-08`; tai nėra tapatūs dalykai. Patikrinto ištekliaus regioniniame kataloge Flare įrašo nerasta. Tiesioginis OpenAI nurodo momentinę versiją `gpt-image-2.5-flare-2026-09-08` apie kurios išjungimą nepranešta, tačiau vaizdų modeliams taikomas tik trijų mėnesių minimalus įspėjimo laikotarpis iki eksploatavimo nutraukimo. .NET SDK kelias dar nepatikrintas. |
| SFT mokymas, 18 pamoka | Esamas `gpt-4.1-mini` pratimas | **Blokuojama.** Tiesioginio OpenAI savitarnos tikslinimas uždaromas **2026 m. gruodžio 15 d.**. Azure nurodo, kad mokymo eksploatavimas bus nutrauktas ne anksčiau kaip **2027 m. balandžio 14 d.** (esamiems klientams) o tiksliai suderintų diegimų eksploatavimas bus nutrauktas **2027 m. spalio 14 d.**; tai skirtingos garantijos. Tik išvadoms skirtas modelis nepakeičia SFT. |
| Mistral generavimas, 20 pamoka | Esami Mistral Small/ir Large pratimai | **Blokuojama.** `mistral-small-2503` nebenaudojamas, o jo eksploatavimas nutraukiamas **2027 m. vasario 15 d.**. `Mistral-Large-3` yra peržiūros versija, kurios eksploatavimo nutraukimo data nepaskelbta. Siūlomam Small pakaitalui naudojami valdomi skaičiavimo ištekliai; nepatvirtinta, kad jis veikia kaip tiesioginis pakaitalas. |
| Meta prieglobos išvadų vykdymas, 21 pamoka | Esami Llama 3.3/4 pasiūlymai | **Blokuojama.** Šių prieglobos pasiūlymų eksploatavimas nutraukiamas **2027 m. vasario 3 d.**. Meta pakeitus kito leidėjo modeliu, pasikeistų pamokos tikslas. |
| Kiti prieglobos katalogo pavyzdžiai | Phi-4 šeima; Cohere v3 įterpiniai | **Šiam laikotarpiui netinka kaip alternatyvos.** Prieglobos Phi-4 pasiūlymų eksploatavimas nutraukiamas **2027 m. sausio 17 d.**; Cohere v3 įterpinių pasiūlymų eksploatavimas nutraukiamas **2027 m. vasario 15 d.**. Šios datos netaikomos vietoje atsisiųstiems svoriams. |
| Atsisiųsti modeliai/tokenizatoriai, 19 pamoka ir vietinės 20 pamokos dalys/21 | Vietiniai svoriai ir tokenizatorių failai | Prieglobos pasiūlymo eksploatavimo nutraukimas **ne** nutraukia šių atsisiųstų failų naudojimą. Atskirai patikrinkite licenciją, aparatinę įrangą ir vietinę vykdymo aplinką; šiame dokumente nepatvirtinama, kad failus ir toliau bus galima atsisiųsti. |
| Foundry Local, 19 pamokos diagnostika | CLI `0.14.0`, iš talpyklos gautos `Phi-4-mini-instruct-generic-cpu:5` | CLI ir OpenAI SDK teksto užklausos grąžino netuščius atsakymus. **Šešių mėnesių palaikymo patvirtinimas vis dar blokuojamas:** CLI/REST API yra peržiūros versija, o dokumentuose leidžiami pakeitimai, apie kuriuos galima iš anksto nepranešti. Tai įrodo, kad šiandien teksto užklausų kelias veikia, bet negarantuoja gyvavimo ciklo ir nepatvirtina visos pamokos. |

Palyginimui, Azure `gpt-5-mini` versija `2025-08-07` šiuo metu yra GA, o
numatytas išvadų vykdymo eksploatavimo nutraukimas – **2027 m. liepos 13 d.**. Ši data vėlesnė už ribinę datą,
tačiau neparodo, kada pradedama paskelbti apie nebenaudojimą naujiems klientams. Tiesioginis OpenAI
paskelbė apie nebenaudojimą `gpt-5-mini` / `gpt-5-mini-2025-08-07` dieną **2026 m. birželio 11 d.**
ir nurodo, kad išjungimas numatytas **2026 m. gruodžio 11 d.**. Vieno grafiko negalima pakeisti kitu
grafiku. Aktyviems bendrosios paskirties OpenAI modeliams taikomas mažiausiai šešių mėnesių
įspėjimo apie eksploatavimo nutraukimą laikotarpis, išskyrus atvejus, kai dėl saugos/ar atitikties reikalavimų taikomos išimtys; tai nėra pažadas,
kad apie nebenaudojimą nebus pranešta.

Pirminės tik skaitymui skirtos patikros metu modelių diegimų nerasta. Gavus atskirą leidimą,
**ribotų tiesioginių patikrų metu sėkmingai įvykdytos 7 teksto ir 4 įterpinių užklausos** naudojant laikinus
Azure `gpt-6-luna` ir `text-embedding-3-small` diegimus. Tai buvo **trumpa patikra** –
nedidelis, ribotos trukmės pasirinkto veikimo bandymas, o ne visas pamokos vykdymas. Abu
laikinieji diegimai po bandymo buvo panaikinti.

Šių patikrų metu išbandytas Lesson 06 receptas be rakto, pasirinkti Lesson 04
pagalbiniai įrankiai, Lesson 08 įterpinių palyginimas ir nedidelės pokalbių/funkcijų API patikros.
Jos **ne** patvirtina visų pavyzdžio kelių, ištisų bloknotų, TypeScript
pavyzdžių ar viso kurso. Bloknoto pagalbinių įrankių patikroms naudotas bandymų vykdytojo pateiktas Entra ID klientas,
o ne jų sąrankos langeliai su raktais. Sąrankos naudojant raktus
lieka nesuderinamos su ištekliais, kuriuose API raktai išjungti, nebent jos būtų atskirai
pritaikytos. Dalydamiesi
rezultatais, neskelbkite tikros paskyros, ištekliaus ir galinio punkto informacijos.

Naudokite [Foundry eksploatavimo nutraukimo grafiką](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [gyvavimo ciklo politiką](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst), taip pat [tiesioginio OpenAI pranešimus apie nebenaudojimą](https://developers.openai.com/api/docs/deprecations) kartu. Pagal standartinę Azure politiką apie nebenaudojimą pranešama likus 12 mėnesių, o eksploatavimas nutraukiamas po 18 mėnesių; leidėjams gali būti taikomos išimtys. Neskaičiuokite tikslios nebenaudojimo datos pagal modelio versijos eilutę ir nemanykite, kad vėlesnė eksploatavimo nutraukimo data suteikia prieigą naujiems klientams.

Azure Luna atveju [oficialus GA paleidimo pranešimas](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) patvirtina datą **2026 m. rugsėjo 22 d.** nepriklausomai nuo versijos eilutės. Pridėjus politikoje numatytus dvylika mėnesių gaunama **2027 m. rugsėjo 22 d.**. Tai pagal politiką nustatyta riba, o ne atskirai paskelbta konkretaus modelio nebenaudojimo data. Numatyta eksploatavimo nutraukimo data **2028 m. kovo 11 d.** lieka atskira ir jos nereikėtų perskaičiuoti. Šiai peržiūrai planuoti pakanka įprastos politikos įsipareigojimų; jie nepanaikina regioninių pajėgumų apribojimų ar išimtinių, dėl saugumo taikomų eksploatavimo nutraukimų.

Azure esamą klientą apibrėžia **prenumeratos ir tikslios modelio versijos** lygmeniu: toje prenumeratoje versija turi būti įdiegta anksčiau. Nauja prenumerata tame pačiame nuomotojuje prieigos nepaveldi. Tai svarbu įterpiniams: dabar tinkamos versijos įdiegimas leidžia ją naudoti iki numatyto eksploatavimo nutraukimo, tačiau neparodo, kada būsimas besimokantysis galės ją pirmą kartą įdiegti naujoje prenumeratoje.

• **Patikrinkite savo diegimą**: Peržiūrėkite `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` ir kiekvieno SKU `deprecationDate` naudodami [Models API](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst). [Viso gyvavimo ciklo politikos API atvaizdavimo lentelėje](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) aiškiai apibrėžiama: `GenerallyAvailable` kaip GA, `Deprecating` kaip nebenaudojamas, bet vis dar teikiamas esamiems klientams, o `Deprecated` kaip nutrauktas. Vertinkite būseną kartu su datomis: `deprecation.inference` tai išvadų vykdymo nutraukimo riba, o ne nebenaudojimo naujiems klientams pradžia. Palyginkite su dabartiniu grafiku ir atskirkite paskelbtas datas, pagal politiką nustatytas ribas bei neišspręstus klausimus.
• **Patikrinkite užklausą**: Įsitikinkite, kad [Responses palaiko](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [samprotavimo ir atrankos parametrus](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst), taip pat peržiūrėkite [GPT-6 perkėlimo gaires](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra). Mūsų trumpuose, žetonų skaičiumi apribotuose pavyzdžiuose samprotavimas išjungtas, kad ir esant mažam limitui būtų galima gauti matomą tekstą. Nepakeiskite `max_tokens` į `max_output_tokens`.
• **Išbandykite nedidelį pavyzdį**: Prieš vykdydami visą pamoką, savo diegime patikrinkite reprezentatyvias užklausas, funkcijų iškvietimus, įterpinius ir vaizdų rezultatus. Vietinės sintaksės arba imituotų užklausų testai neįrodo paslaugos prieinamumo, atsakymų kokybės ar kainos. [GPT-6 Luna modelio kortelėje](https://developers.openai.com/api/docs/models/gpt-6-luna) jis apibūdinamas kaip ekonomiškas pasirinkimas; patikrinkite tikrąsias savo teikėjo kainas ir kvotas.
• **Konfigūraciją laikykite privačią**: Tikrus raktus ir galinius punktus įrašykite tik į ignoruojamą `.env`. Šaltinio kode, ekrano kopijose ir bloknoto išvestyje naudokite vietaženklius. Prieš kiekvieną kurso vykdymą dar kartą patikrinkite gyvavimo ciklo datas ir sekite teikėjo pranešimus.

## Sukurkite `.env` failą

Darome prielaidą, kad jau perskaitėte pirmiau pateiktas gaires, užsiregistravote pas atitinkamą teikėją ir gavote reikiamus autentifikavimo duomenis (API_KEY arba prieigos raktą). Jei naudojate „Azure OpenAI“, darome prielaidą, kad turite ir galiojantį „Azure OpenAI Service“ diegimą (galinį punktą) su bent vienu pokalbių užbaigimui skirtu GPT modeliu.

Kitas žingsnis – sukonfigūruoti **vietinės aplinkos kintamuosius** taip:

1. Pagrindiniame aplanke raskite `.env.copy` failą, kurio turinys turėtų atrodyti maždaug taip:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Nukopijuokite šį failą į `.env` naudodami toliau pateiktą komandą. Šis failas yra _įtrauktas į gitignore_, taip apsaugant paslaptis.

   ```bash
   cp .env.copy .env
   ```

3. Užpildykite reikšmes (dešinėje pusėje esančius vietaženklius pakeiskite `=`) kaip aprašyta kitame skyriuje.

4. (Parinktis) Jei naudojate „GitHub Codespaces“, aplinkos kintamuosius galite išsaugoti kaip _„Codespaces“ paslaptis_ susietas su šia saugykla. Tokiu atveju vietinio .env failo nustatyti nereikės. **Tačiau atminkite, kad ši parinktis veikia tik naudojant „GitHub Codespaces“..** Jei vietoj to naudojate „Docker Desktop“, .env failą vis tiek reikės nustatyti.

## Užpildykite `.env` failą

Trumpai apžvelkime kintamųjų pavadinimus ir išsiaiškinkime, ką jie reiškia:

| Kintamasis  | Aprašymas  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Tai jūsų naudotojo prieigos raktas, kurį nustatėte savo profilyje |
| OPENAI_API_KEY | Tai autorizavimo raktas, skirtas naudotis paslauga ne „Azure OpenAI“ galiniams punktams |
| OPENAI_IMAGE_MODEL | Pasirenkamas tiesioginio „OpenAI“ scenarijaus vaizdo momentinės kopijos perrašymo nustatymas; jo gyvavimo ciklą tvarkykite atskirai nuo „Azure“ |
| AZURE_OPENAI_API_KEY | Tai autorizavimo raktas, skirtas naudotis šia paslauga |
| AZURE_OPENAI_ENDPOINT | Tai įdiegtas „Azure OpenAI“ ištekliaus galinis punktas |
| AZURE_OPENAI_DEPLOYMENT | Tai _teksto generavimo_ modelio diegimo galinis punktas |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Tai _teksto įterpinių_ modelio diegimo galinis punktas |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Tai atskiras _vaizdų generavimo_ diegimo pavadinimas, naudojamas 09 pamokoje |
| AZURE_INFERENCE_ENDPOINT | Tai bazinis jūsų „Microsoft Foundry“ ištekliaus galinis punktas (pvz. `https://<resource-name>.services.ai.azure.com`), naudojamas su „Microsoft Foundry Models“. Pavyzdžiuose prie jo pridedama `/openai/v1/` prie jo |
| AZURE_INFERENCE_CREDENTIAL | Ištekliaus API raktas „Microsoft Foundry“ pavyzdžiams, kuriuose naudojamas raktas, tik tais atvejais, kai tai leidžiama |
| AZURE_INFERENCE_AUTH | Šį pasirenkamą jungiklį naudoja tik atskiras 06 pamokos „Python“ pavyzdys: `key` (numatytasis) arba `entra`. Jis nekeičia kitų bloknotų ar programų. |
| AZURE_INFERENCE_CHAT_MODEL | Diegimo pavadinimas temperatūros pratimams ir atskiram 06 pamokos recepto scenarijui, naudojančiam `gpt-6-luna` išjungus samprotavimo funkciją |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Diegimo pavadinimas įterpiniams 20 pamokoje; dokumentams ir užklausoms naudokite tą patį modelį |
| | |

Pastaba: „Azure OpenAI“ diegimo kintamieji atskiria teksto, įterpinių ir vaizdų modelius. Nustatydami juos vadovaukitės kiekvienos užduoties modelio ir jo gyvavimo ciklo gairėmis; teksto modelio diegimas negali generuoti vaizdų.

## „Azure OpenAI“ konfigūravimas: portale

> **Pastaba:** „Azure OpenAI Service“ dabar yra „ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)“ dalis. Ištekliai ir diegimai vis dar rodomi „Azure“ portale, tačiau kasdienis modelių valdymas (diegimai, žaidimų aikštelė, stebėsena) dabar vyksta „Foundry“ portale, o ne ankstesnėje atskiroje „Azure OpenAI Studio“.

„Azure OpenAI“ galinio punkto ir rakto reikšmes rasite [„Azure“ portale](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) taigi pradėkime nuo jo.

1. Eikite į [„Azure“ portalą](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Spustelėkite **„Keys and Endpoint“** parinktį šoninėje juostoje (kairiajame meniu).
1. Spustelėkite **„Show Keys“** – turėtumėte matyti KEY 1, KEY 2 ir Endpoint.
1. Reikšmei naudokite KEY 1 AZURE_OPENAI_API_KEY
1. Reikšmei naudokite Endpoint AZURE_OPENAI_ENDPOINT

Toliau reikia rasti konkrečių įdiegtų modelių galinius punktus.

1. Spustelėkite **„Model deployments“** parinktį šoninėje juostoje (kairiajame meniu) „Azure OpenAI“ ištekliui.
1. Paskirties puslapyje spustelėkite **„Go to Microsoft Foundry portal“** (arba **„Manage Deployments“**, atsižvelgdami į ištekliaus tipą)

Taip pateksite į „Microsoft Foundry“ portalą, kuriame rasime kitas toliau aprašytas reikšmes.

## „Azure OpenAI“ konfigūravimas: „Microsoft Foundry“ portale

1. Eikite į [„Microsoft Foundry“ portalą](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **iš savo ištekliaus** kaip aprašyta pirmiau.
1. Spustelėkite **„Deployments“** skirtuką (šoninėje juostoje, kairėje) kad peržiūrėtumėte šiuo metu įdiegtus modelius.
1. Jei norimo modelio dar nėra, naudokite **„Deploy model“** ir įdiekite jį iš [modelių katalogo](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Jums reikės _teksto generavimo_ modelio – naudokite **gpt-6-luna**, versiją **2026-09-22**, atlikę pirmiau nurodytus gyvavimo ciklo patikrinimus.
1. Jums reikės _teksto įterpinių_ modelio – rekomenduojame **text-embedding-3-small**

Dabar atnaujinkite aplinkos kintamuosius, kad jie atitiktų naudojamą _diegimo pavadinimą_ . Paprastai jis sutampa su modelio pavadinimu, nebent jį aiškiai pakeitėte. Pavyzdžiui, galite turėti:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Baigę nepamirškite išsaugoti .env failo**. Dabar galite užverti failą ir grįžti prie bloknoto vykdymo instrukcijų.

## „OpenAI“ konfigūravimas: profilyje

„OpenAI“ API raktą rasite savo [„OpenAI“ paskyroje](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Jei paskyros neturite, galite užsiregistruoti ir sukurti API raktą. Gavę raktą, jį galite įrašyti į `OPENAI_API_KEY` kintamąjį `.env` faile.

## „Hugging Face“ konfigūravimas: profilyje

„Hugging Face“ prieigos raktą rasite savo profilio skiltyje [„Access Tokens“](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Neskelbkite ir niekam neperduokite šių duomenų. Vietoj to sukurkite naują šiam projektui skirtą prieigos raktą ir nukopijuokite jį į `.env` failo `HUGGING_FACE_API_KEY` kintamąjį. _Pastaba:_ Techniškai tai nėra API raktas, tačiau naudojamas autentifikavimui, todėl nuoseklumo sumetimais išlaikome šį pavadinimą.

## „Microsoft Foundry Models“ konfigūravimas: portale

> **Pastaba:** „Microsoft Foundry Models“ siūlo kelių teikėjų modelių katalogą. Naudojimas nebūtinai nemokamas: patikrinkite prenumeratos apmokestinimą, modelių kainas ir kvotas. Esamuose kurso pavyzdžiuose per ištekliaus `/openai/v1/` galinį punktą naudojamas standartinis „OpenAI“ SDK.

1. Eikite į [„Microsoft Foundry“](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ir sukurkite (arba atverkite) „Foundry“ projektą.
1. Peržiūrėkite [modelių katalogą](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ir įdiekite `gpt-6-luna` versiją `2026-09-22` palaikomame regione ir diegimo tipe.
1. Nukopijuokite **ištekliaus bazinį URL** skirtą `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, be `/models` arba `/api/projects/...`.
1. Jei pavyzdyje naudojamas raktas, gaukite ištekliaus raktą tik tuo atveju, jei jūsų organizacija leidžia vietinį/autentifikavimą raktu, ir nustatykite `AZURE_INFERENCE_CREDENTIAL`. Jei raktai išjungti, naudokite toliau pateiktą pavyzdį be rakto, o ne keiskite ištekliaus saugos nustatymus. Pavyzdžiuose pridedama `/openai/v1/`; kiekvienam modeliui vis tiek reikia atskiro diegimo ir suderinamumo patikros.

### 06 pamoka: teksto generavimas be rakto

Šis [atskiras recepto pavyzdys](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
palaiko **„Microsoft Entra ID“**, kuris naudoja jūsų prisijungusio naudotojo tapatybę, o ne
išsaugotą modelio raktą. Taip recepto užduotį galima atlikti ir ištekliuje, kuriame raktai
išjungti. Kiti `githubmodels-*` pavyzdžiai vis dar reikalauja juose nurodytų raktų;
šis jungiklis jų automatiškai neperkelia.

Naudokite tapatybę, kuriai suteikta teisė iškviesti modelį, pvz., **„Cognitive Services
OpenAI User“** atitinkamoje ištekliaus aprėpties srityje, ir vadovaukitės
[užklausos be rakto pavyzdžiu](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Jei reikia, prisijunkite naudodami `az login` ir pasirinkite prenumeratą. Administratorius
turi suteikti trūkstamą prieigą; šis pavyzdys nesukuria vaidmenų, išteklių ar
diegimų.

Saugyklos ignoruojamame faile `.env`, nustatykite:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

Pirmoji reikšmė parenka autentifikavimo būdą. Antroji yra ištekliaus adresas, o ne
projekto adresas. Trečioji – **esamo diegimo pavadinimas**, kuris gali skirtis
nuo modelio pavadinimo kataloge. `AZURE_INFERENCE_CREDENTIAL` „Entra“ režimu ignoruojamas.

Sukurkite atskirą 06 pamokos „Python“ aplinką, aprašytą vietinės sąrankos
vadove, tada vykdykite šias komandas iš saugyklos šakninio aplanko:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

Pavyzdyje naudojamas `AzureCliCredential` ir atnaujinamų prieigos raktų teikėjas, skirtas
`https://cognitiveservices.azure.com/.default` aprėpties sričiai. Jis pateikia vieną apmokestinamą
„Responses“ užklausą su apribotu išvesties biudžetu. Jei naudojate jau nustatytą ir leidžiamą raktą, palikite numatytąjį variantą su raktu. Netinkamai pasirinkus autentifikavimą, apie tai aiškiai pranešama, o ne bandoma naudoti kitą tapatybę.
Netinkamai pasirinkus autentifikavimą, apie tai aiškiai pranešama, o ne bandoma naudoti kitą tapatybę.
Netinkamai pasirinkus autentifikavimą, apie tai aiškiai pranešama, o ne bandoma naudoti kitą tapatybę.

### 17 pamoka: agento sąranka be rakto

[17 pamokoje](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) naudojamas **projekto
galinis punktas**, , o ne pirmiau nurodytas ištekliaus bazinis URL. Reikalinga „Python“ 3.12+ (arba „.NET“ 8
SDK), modelio diegimas ir „Entra“ tapatybė su **„Foundry User“** vaidmeniu
(anksčiau vadintu **„Azure AI User“**) atitinkamoje
aprėpties srityje. Ištekliaus/diegimui sukurti reikia papildomų teisių.
Vadovaukitės [„Foundry“ ištekliaus greitojo paleidimo vadovu](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Paleiskite `az login`, pasirinkite prenumeratą, tada nukopijuokite 17 pamokos
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) į `.env` tos pamokos aplanką:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Įdiekite konkrečiai pamokai skirtas užfiksuotas priklausomybes, o ne įtraukite „Agent Framework“ į viso kurso aplinką. Pavyzdžiuose naudojamas
„Python“ kalboje ir `AzureCliCredential` „.NET“ kalboje. Įdiegtoms programoms aiškiai sukonfigūruokite valdomą
`DefaultAzureCredential` tapatybę. Nereikia nei modelio API rakto, nei „GitHub“ prisijungimo duomenų.
tapatybę. Nereikia nei modelio API rakto, nei „GitHub“ prisijungimo duomenų.

## Darbas neprisijungus / su vietiniais teikėjais

Vietinis išvedimas reiškia, kad modelis apdoroja užklausą jūsų kompiuteryje, o ne siunčia ją į debesijos išteklių.
Tai gali būti naudinga tyrinėjant mažus kalbos modelius, tačiau įdiegus vietinę vykdymo aplinką ne visos kurso
užduotys tampa su ja suderinamos.
užduotys tampa su ja suderinamos.

Pradėkite nuo [19 pamokos teksto diagnostikos](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
savo kompiuteryje. „Foundry Local“ reikalinga interneto prieiga, kad būtų galima pirmą kartą atsisiųsti modelius ir
vykdymo teikėjus. Jos [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
ir [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
vis dar yra peržiūros versijos; šešių mėnesių palaikymo laikotarpis nenustatytas.

| Kurso tikslas | „Foundry Local“ būsena šios peržiūros metu |
| --- | --- |
| Pagrindinis teksto generavimas ir paprasta užklausa | Talpykloje saugoma „Phi“ teksto diagnostika sėkmingai atlikta naudojant CLI ir „OpenAI Chat Completions“; pasirenkamas tik peržiūros kelias. |
| Temperatūros palyginimai 04 pamokose/06 | Vienas vietinis atsakymas nėra palyginimo užduotis ir nepatvirtina modelio kokybės. Debesijos GPT-6 ėminių ėmimo kelias lieka atskiras. |
| Įterpiniai ir RAG 07 pamokose/08/15/20 | Vietoje nepatvirtinta. Patikrinkite tikrą įterpinių modelį ir iš naujo sugeneruokite visus išsaugotus vektorius; vien teksto generavimo palaikymo nepakanka. |
| Vaizdų generavimas/ir redagavimas 09 pamokoje | Lygiavertė vietinė vaizdų generavimo laboratorinė užduotis nepatvirtinta. Vaizdo įvestis regos modelyje nėra vaizdo išvestis. |
| Funkcijų įrankiai ir nuotoliniu būdu teikiami agentai 11 pamokose/17 | Vietoje nepatvirtinta. Katalogo `supportsToolCalling` žymė neįrodo, kad iškviečiami įrankiai veikia. Šios peržiūros metu `mistral-nemo-12b-instruct-generic-cpu:1` ši žymė buvo, tačiau „Foundry Local“ pateikė serverio klaidą, kai užklausoje buvo siūlomas funkcijos įrankis. Vietinio įrankių ciklo, nuotoliniu būdu teikiamos paslaugos ar būsenos valdymo bandymai nebuvo sėkmingi. |
| SFT 18 pamokoje | Vietinė teksto diagnostika to neteikia; nepakeiskite mokymo išvedimu. |
| „Mistral“ generavimas 20 pamokoje | Atsisiųstas `mistral-nemo-12b-instruct-generic-cpu:1` variantas (maždaug 7 GB) atsakė į vieną trumpą užklausą ir vieną vertimo į ispanų kalbą užklausą. Funkcijos įrankio užklausa nepavyko. Šie patikrinimai nepatvirtina „Large“/ir „Small“ palyginimo ar RAG užduoties. |
| „Meta“ įrankiai/ir rega 21 pamokoje | „Meta“/„Llama“ įrašo patikrintame vietiniame kataloge nebuvo. Netvirtinama, kad „Foundry Local“ yra jo pakaitalas. |

[„Ollama“](https://ollama.com/?WT.mc_id=academic-105485-koreyst) yra atskira vietinė
vykdymo aplinka, aptariama 19 pamokoje. Jos modelių palaikymą ir gyvavimo ciklą reikia
tikrinti atskirai; ji nėra automatiškai patvirtintas atsarginis variantas užblokuotoms „Foundry“ laboratorinėms užduotims.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->