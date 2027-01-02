# LLM-i teenusepakkuja valimine ja seadistamine 🔑

Ülesandeid **võib** seadistada töötama ka ühe või mitme suure keelemudeli (LLM-i) juurutusega toetatud teenusepakkuja kaudu, näiteks OpenAI, Azure või Hugging Face. Need pakuvad _majutatud lõpp-punkti_ (API) millele pääseme sobivate mandaatandmetega programmiliselt juurde (API-võtme või loa). Sellel kursusel käsitleme järgmisi teenusepakkujaid:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) mitmekesise mudelivalikuga, sealhulgas GPT põhisarjaga.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) OpenAI mudelite jaoks, keskendudes ettevõtete vajadustele
 - [Microsoft Foundry mudelid](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistrali, Cohere’i, Microsofti ja teiste mudelite jaoks; olenevalt lõpp-punkti toest kasutatakse Microsoft Entra ID-d või ressursi API-võtmega autentimist
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) avatud lähtekoodiga mudelite ja järelduste serveri jaoks
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) või [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) seadmes järelduste tegemiseks pärast esmast allalaadimist; mudeli/käitusaja toe tuleb eraldi kontrollida

**Nende harjutuste tegemiseks peate kasutama oma kontosid**. Ülesanded on valikulised, nii et võite oma huvide järgi seadistada ühe, kõik või mitte ühegi teenusepakkuja. Registreerumiseks mõned juhised:

| Registreerumine | Maksumus | API-võti | Mänguväljak | Märkused |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Hinnad](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Projektipõhine](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Koodita, veeb](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Saadaval on mitu mudelit |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Hinnad](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK kiirkäivitus](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio kiirkäivitus](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Juurdepääsu saamiseks tuleb eelnevalt taotlus esitada](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Hinnad](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Projekti seadistamine](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry mänguväljak](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Vajalik Azure’i tellimus; kontrollige mudeli/tööriistade tasusid, prooviperioodi sobivust ja kvoote |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Hinnad](https://huggingface.co/pricing) | [Juurdepääsuloa märgid](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chatis on piiratud mudelivalik](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Töötab teie seadmes; vajalik on riistvara ja/salvestusruum | Pole vajalik | [Kohalik CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Eelversioon; pärast allalaadimist saab järeldusi teha võrguühenduseta, kuid pilve API-ga võrdväärset tuge pole |
| | | | | |

Järgige allolevaid juhiseid, et _seadistada_ see hoidla eri teenusepakkujatega kasutamiseks. Konkreetset teenusepakkujat nõudvatel ülesannetel on failinimes üks järgmistest siltidest:

- `aoai` - vajab Azure OpenAI lõpp-punkti ja võtit
- `oai` - vajab OpenAI lõpp-punkti ja võtit
- `hf` - vajab Hugging Face’i luba
- `githubmodels` - pärandatud failinime eesliide; need näited kasutavad Microsoft Foundry mudeleid. Enamiku jaoks on vaja võtit; eraldiseisev õppetunni 06 Pythoni retseptiskript toetab ka Entra ID-d.

Saate seadistada ühegi, ühe või kõik teenusepakkujad. Seotud ülesanded annavad puuduva mandaadi korral lihtsalt vea.

## Mudeli elutsükli ülevaade

Enne juurutamist kontrollige, kas valitud mudel on teie jaoks vajalikul ajal saadaval. **Kasutuselt kõrvaldamine** võib takistada uutel õppijatel mudeli juurutamist isegi siis, kui olemasolevad juurutused veel töötavad; **kasutuselt eemaldamine** peatab järelduste tegemise. Seda ülevaadet kontrolliti kuupäeval **11. detsember 2026** õppeperioodi jaoks, mis lõpeb kuupäeval **11. juuni 2027**.

Alltoodud valikud põhinevad praegu avaldatud teabel, mitte lubadusel, et teenusepakkujad uusi teateid ei avalda. Azure’il ja otse OpenAI-l on erinevad ajakavad. Kontrollige täpset mudeli **versiooni,**, majutusteenust, piirkonda ja juurutuse tüüpi (seda, kuidas Azure teie mudelit teenindab ja selle eest arveldab), mitte ainult mudeli nime.

| Näidistee | Valik või olemasolev piirang | Ülevaatuse tulemus |
| --- | --- | --- |
| Azure/Foundry tekst, Responses API | `gpt-6-luna`, versioon `2026-09-22` | **Tavapärase poliitika elutsükliaken on toetatud; piiratud ulatusega reaalajas tekstikontrollid läbitud.** Selle kinnitatud üldise kättesaadavuse (GA) alguskuupäev **22. september 2026** koos Azure’i 12-kuulise poliitikaga annab **poliitikast tuletatud kasutuselt kõrvaldamise piirkuupäevaks 22. septembri 2027**. Eraldi on kavandatud kasutuselt eemaldamise kuupäev **11. märts 2028**, ajakava ja Models API kinnitavad seda. Mõlemad kuupäevad jäävad ülevaatuse lõppkuupäevast hilisemaks; elutsükli kuupäevad ei kinnita kogu labori toimimist. Vt allpool suitsutesti ulatust. |
| Temperatuuri harjutused, õppetund 04/06 | `gpt-6-luna` kuni Chat Completionsi kaudu | Määrake `reasoning_effort="none"` ja kasutage `max_completion_tokens`. Valimi võtmise juhtelemendid on harjutuse osa; see pole üldreegel kõigi arutlusmudelite kohta. |
| Otse OpenAI tekst, Responses API | `gpt-6-luna` | Kontrollitud ajakavas aktiivne, sulgemisest pole teatatud; see üksi **ei taga kuue kuu pikkust kasutuselt kõrvaldamiseta perioodi**. Otse OpenAI `gpt-5-mini` suletakse kuupäeval **11. detsember 2026**, erinevalt Azure’i ajakavast. |
| Azure’i manused, sealhulgas õppetund 20 | `text-embedding-3-small`, versioon `1` | Praegu üldiselt saadaval; kavandatud kasutuselt eemaldamine **9. veebruar 2028** toetab järelduste tegemise ajavahemikku tellimuste puhul, mis juurutavad mudeli ajal, mil see on saadaval. **Saadavus uutele tellimustele kogu õppeperioodi vältel on kontrollimata.** Kasutuselt eemaldamise hilisem kuupäev ei pikenda uute klientide juurdepääsu. Kasutage dokumentide ja päringute jaoks ühte juurutust ning samu mõõtmeid; mudeli vahetamisel looge kõik salvestatud vektorid ja indeksid uuesti. |
| Piltide genereerimine, õppetund 09 | Python/TypeScript: `gpt-image-2.5-flare` v1 Images API kaudu | **Range elutsükliakna puhul blokeeritud; võrguühenduseta üleviimine on ainus võimalus.** Azure’i ajakavas on loetletud versioon `2026-09-09` ja kasutuselt eemaldamise kuupäev **9. september 2027**, samas kui API viites on loetletud hetktõmmis `2026-09-08`; need pole omavahel asendatavad. Kontrollitud ressursi piirkondlikust kataloogist ei leitud Flare’i kirjet. Otse OpenAI loetleb hetktõmmise `gpt-image-2.5-flare-2026-09-08` ilma teatatud sulgemiskuupäevata, kuid pildimudelite puhul kehtib kasutuselt eemaldamisest teatamisel vaid kolme kuu miinimumtähtaeg. .NET SDK tee on endiselt valideerimata. |
| SFT-treening, õppetund 18 | Olemasolev `gpt-4.1-mini` harjutus | **Blokeeritud.** OpenAI iseteeninduslik peenhäälestus suletakse kuupäeval **15. detsember 2026**. Azure’i andmetel ei toimu treeningu kasutuselt eemaldamine enne kuupäeva **14. aprill 2027** (olemasolevatele klientidele) ning peenhäälestatud juurutuse kasutuselt eemaldamise kuupäev on **14. oktoober 2027**; need on erinevad garantiid. Ainult järelduste tegemiseks mõeldud mudel ei asenda SFT-d. |
| Mistrali tekstigenereerimine, õppetund 20 | Olemasolev Mistral Smalli/ja Large’i harjutus | **Blokeeritud.** `mistral-small-2503` on kasutuselt kõrvaldatud ja eemaldatakse kasutuselt kuupäeval **15. veebruar 2027**. `Mistral-Large-3` on eelversioon ning sellel pole avaldatud kasutuselt eemaldamise kuupäeva. Soovitatud Smalli asendus kasutab hallatud arvutusressursse ega ole kontrollitud vahetu asendus. |
| Meta majutatud järeldusteenus, õppetund 21 | Olemasoleva Llama 3.3/4 pakkumist | **Blokeeritud.** Nende majutatud pakkumiste kasutuselt eemaldamise kuupäev on **3. veebruar 2027**. Meta asendamine mõne teise väljaandja mudeliga muudaks õppetunni eesmärki. |
| Muud majutatud kataloogi näited | Phi-4 perekond; Cohere v3 manused | **Selle ajavahemiku jaoks pole need alternatiivid.** Majutatud Phi-4 pakkumiste kasutuselt eemaldamise kuupäev on **17. jaanuar 2027**; Cohere v3 manuste pakkumiste kasutuselt eemaldamise kuupäev on **15. veebruar 2027**. Need kuupäevad ei kehti kohalikult allalaaditud kaalude kohta. |
| Allalaaditud mudelid/tokeniseerijad, õppetund 19 ja õppetunni 20 kohalikud osad/21 | Kohalikud kaalud ja tokeniseerija failid | Majutatud pakkumise kasutuselt eemaldamine ei **eemalda** neid allalaaditud faile. Kontrollige litsentsi, riistvara ja kohalikku käituskeskkonda eraldi; siin ei kinnitata allalaadimise jätkuvat saadavust. |
| Foundry Local, õppetunni 19 diagnostika | CLI `0.14.0`, vahemällu salvestatud `Phi-4-mini-instruct-generic-cpu:5` | CLI ja OpenAI SDK tekstipäringud tagastasid mittetühjad vastused. **Kuuekuuline tugikinnitus on endiselt blokeeritud:** CLI/REST API on eelversioon ning dokumentatsioon lubab ette teatamata muudatusi. See tõendab tänase tekstitee toimimist, mitte elutsükli garantiid ega kogu õppetunni valideeritust. |

Võrdluseks: Azure’i `gpt-5-mini` versioon `2025-08-07` on praegu üldiselt saadaval ja sellel on
kavandatud järeldusteenuse kasutuselt eemaldamise kuupäev **13. juuli 2027**. See kuupäev jääb lõppkuupäevast hilisemaks,
kuid ei selgita, millal algab uute klientide jaoks kasutuselt kõrvaldamine. Otse OpenAI
teatas versiooni kasutuselt kõrvaldamisest `gpt-5-mini` / `gpt-5-mini-2025-08-07` kuupäeval **11. juuni 2026**
ja loetleb sulgemiskuupäevana **11. detsembri 2026**. Ühe ajakava järgi ei saa asendada
teist. OpenAI aktiivsetel üldotstarbelistel mudelitel on vähemalt kuuekuuline
kasutuselt eemaldamise etteteatamisaeg, välja arvatud ohutuse ja/nõuetele vastavusega seotud erandid; see ei tähenda lubadust,
et kasutuselt kõrvaldamisest ei teatata.

Esialgne kirjutuskaitstud kontroll ei leidnud ühtegi mudelijuurutust. Pärast eraldi heakskiidu saamist
**läbisid piiratud reaalajas kontrollid seitse tekstipäringut ja neli manusepäringut** ajutiste
Azure’i `gpt-6-luna` ja `text-embedding-3-small` juurutuste abil. Üks **suitsutest** on
väike, ajaliselt piiratud valitud käitumise test, mitte kogu õppetunni läbimine. Mõlemad
ajutised juurutused kustutati pärast testimist.

Kontrollides katsetati võtmeta õppetunni 06 retsepti, valitud õppetunni 04
abifunktsioone, õppetunni 08 manuste võrdlust ja väikeseid vestluse/funktsioonide API-sonde.
Need **ei** valideeri kõiki näite kasutusviise, terveid märkmikke, TypeScripti
näiteid ega kogu kursust. Märkmiku abifunktsioonide kontrollimisel kasutati testikäitaja antud Entra ID klienti,
mitte nende võtmel põhinevaid seadistuse lahtreid. Võtmel põhinevad seadistused
ei ühildu ressurssidega, kus API-võtmed on keelatud, kui neid eraldi
ei kohandata. Tulemuste jagamisel hoidke päris konto, ressursi ja lõpp-punkti andmed
privaatsena.

Kasutage koos nii [Foundry kasutuselt eemaldamise ajakava](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [elutsükli poliitikat](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst), kui ka [OpenAI otsepakutavate mudelite kasutuselt kõrvaldamise teavet](https://developers.openai.com/api/docs/deprecations) . Azure’i tavapoliitika järgi algab kasutuselt kõrvaldamine 12 kuu ja kasutuselt eemaldamine 18 kuu järel, välja arvatud väljaandjapõhised erandid. Ärge arvutage täpset kasutuselt kõrvaldamise kuupäeva mudeliversiooni stringi põhjal ega eeldage, et hilisem kasutuselt eemaldamise kuupäev pikendab uute klientide juurdepääsu.

Azure Luna puhul [ametlik GA väljalasketeade](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) kinnitab kuupäeva **22. september 2026** versioonistringist sõltumatult. Poliitika 12 kuu lisamine annab kuupäevaks **22. september 2027**. See on poliitikast tuletatud piirkuupäev, mitte eraldi avaldatud mudelipõhine kasutuselt kõrvaldamise kuupäev. Hoidke kavandatud kasutuselt eemaldamise kuupäev **11. märts 2028** sellest eraldi, mitte ärge arvutage seda uuesti. Tavapoliitika kohustused annavad selle ülevaate jaoks piisavalt tõendeid planeerimiseks; need ei kaota piirkondliku võimsuse piiranguid ega erandlikke turvalisusest tingitud kasutuselt eemaldamisi.

Azure määratleb olemasoleva kliendi **tellimuse ja täpse mudeliversiooni** tasemel: see tellimus peab olema versiooni varem juurutanud. Samas rentnikus loodud uus tellimus ei päri juurdepääsu. See on oluline manuste puhul: parajasti sobiva versiooni juurutamine võimaldab seda kasutada kavandatud kasutuselt eemaldamiseni, kuid ei selgita, millal saab tulevase õppija uus tellimus selle esimest korda juurutada.

• **Kontrollige oma juurutust**: Vaadake üle `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` ja iga SKU `deprecationDate` kirjed [Models API-st](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst). [Elutsükli kogu poliitika API-vastendus](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) määratleb selgesõnaliselt `GenerallyAvailable` oleku üldiselt saadaval, `Deprecating` oleku kasutuselt kõrvaldatuna, kuid olemasolevatele klientidele jätkuvalt teenindatavana, ning `Deprecated` oleku kasutuselt eemaldatuna. Vaadake olekut ja kuupäevi koos: `deprecation.inference` on järeldusteenuse kasutuselt eemaldamise piirkuupäev, mitte uute klientide jaoks kasutuselt kõrvaldamise algus. Võrrelge seda kehtiva ajakavaga ning eristage avaldatud kuupäevi, poliitikast tuletatud piirkuupäevi ja lahendamata kuupäevi.
• **Kontrollige päringut**: Veenduge, et [Responses toetab](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [arutlus- ja valimi võtmise parameetreid](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst), ning tutvuge [GPT-6-le ülemineku juhistega](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra). Meie lühikestes tokenipiiranguga näidetes lülitatakse arutlus välja, et väike limiit võimaldaks nähtava teksti genereerimist. Ärge asendage `max_tokens` seda väärtusega `max_output_tokens`.
• **Proovige väikest näidet**: Enne terve õppetunni käivitamist kontrollige oma juurutuses esinduslikke viipasid, funktsioonikutseid, manuseid ja pilditulemusi. Kohaliku süntaksi või võltsitud päringute testid ei tõenda teenuse saadavust, vastuste kvaliteeti ega maksumust. Kaart [GPT-6 Luna mudelikaart](https://developers.openai.com/api/docs/models/gpt-6-luna) kirjeldab seda kulutõhusa valikuna; kontrollige oma teenusepakkuja tegelikke hindu ja kvoote.
• **Hoidke konfiguratsiooniandmed privaatsena**: Lisage päris võtmed ja lõpp-punktid ainult ignoreeritavasse `.env`faili. Jagage lähtekoodis, ekraanipiltidel ja märkmike väljundites kohatäitjaid. Kontrollige elutsükli kuupäevi enne iga kursuse läbimist uuesti ja jälgige teenusepakkuja teateid.

## Looge `.env` fail

Eeldame, et olete juba ülaltoodud juhised läbi lugenud, registreerunud vastava teenusepakkuja juures ja hankinud vajalikud autentimisandmed (API_KEY või loa). Azure OpenAI korral eeldame, et teil on ka Azure OpenAI Service’is kehtiv juurutus (lõpp-punkt) milles on vestluse lõpetamiseks juurutatud vähemalt üks GPT-mudel.

Järgmiseks tuleb seadistada oma **kohalikud keskkonnamuutujad** järgmiselt:

1. Otsige juurkaustast faili `.env.copy` mille sisu peaks välja nägema umbes selline:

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

2. Kopeerige see fail käsuga `.env` alltoodud käsu abil. See fail on _gitignore’iga välistatud_, et saladused oleksid kaitstud.

   ```bash
   cp .env.copy .env
   ```

3. Täitke väärtused (asendades parempoolsed kohatäited failis `=`) järgmises jaotises kirjeldatud viisil.

4. (Valik) Kui kasutate GitHub Codespacesi, saate keskkonnamuutujad salvestada _Codespacesi saladustena_ mis on selle hoidlaga seotud. Sel juhul ei pea te kohalikku .env-faili seadistama. **Pange siiski tähele, et see võimalus töötab ainult GitHub Codespacesi kasutamisel.** Kui kasutate selle asemel Docker Desktopi, peate .env-faili siiski seadistama.

## Täitke `.env` fail

Vaatame muutujate nimesid kiiresti, et mõista, mida need tähistavad:

| Muutuja  | Kirjeldus  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | See on kasutaja juurdepääsuluba, mille seadistasite oma profiilis |
| OPENAI_API_KEY | See on autoriseerimisvõti teenuse kasutamiseks muude kui Azure OpenAI lõpp-punktide puhul |
| OPENAI_IMAGE_MODEL | Valikuline pildihetktõmmise asendus otse OpenAI skripti jaoks; vaadake selle elutsüklit Azure’ist eraldi |
| AZURE_OPENAI_API_KEY | See on selle teenuse kasutamise autoriseerimisvõti |
| AZURE_OPENAI_ENDPOINT | See on Azure OpenAI ressursi juurutatud lõpp-punkt |
| AZURE_OPENAI_DEPLOYMENT | See on _teksti genereerimise_ mudeli juurutuse lõpp-punkt |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | See on _teksti vektoriseerimise_ mudeli juurutuse lõpp-punkt |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | See on eraldi _piltide genereerimise_ juurutuse nimi, mida kasutab õppetund 09 |
| AZURE_INFERENCE_ENDPOINT | See on Microsoft Foundry ressursi baasaadress (nt `https://<resource-name>.services.ai.azure.com`), mida kasutatakse Microsoft Foundry mudelite puhul. Näidetes lisatakse sellele `/openai/v1/` juurde |
| AZURE_INFERENCE_CREDENTIAL | Ressursi API-võti Microsoft Foundry näidete jaoks, kus kasutatakse võtmega autentimist, ainult juhul, kui see on lubatud |
| AZURE_INFERENCE_AUTH | Seda valikulist lülitit loeb ainult eraldiseisev õppetunni 06 Pythoni näidis: `key` (vaikimisi) või `entra`. See ei muuda teisi märkmikke ega rakendusi. |
| AZURE_INFERENCE_CHAT_MODEL | Temperatuuriharjutuste ja eraldiseisva õppetunni 06 retseptiskripti juurutuse nimi, milles kasutatakse `gpt-6-luna` ilma arutlusvõimeta |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Juurutuse nimi õppetunni 20 vektoriseerimiseks; kasutage dokumentide ja päringute jaoks sama mudelit |
| | |

Märkus. Azure OpenAI juurutusmuutujad hoiavad teksti-, vektoriseerimis- ja pildimudelid eraldi. Muutujate seadistamisel järgige iga ülesande mudeli- ja elutsüklijuhiseid; tekstimudel ei saa pilte luua.

## Azure OpenAI seadistamine: portaali kaudu

> **Märkus:** Azure OpenAI Service kuulub nüüd [Microsoft Foundry juurde](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Ressursid ja juurutused on Azure’i portaalis endiselt nähtavad, kuid igapäevane mudelite haldamine (juurutused, mänguväljak ja seire) toimub nüüd vanast eraldiseisvast „Azure OpenAI Studio“ keskkonnast erinevalt Foundry portaalis.

Azure OpenAI lõpp-punkti ja võtme väärtused leiate [Azure’i portaalist](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) seega alustame sealt.

1. Minge [Azure’i portaali](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Klõpsake vasakul külgribal valikul **Keys and Endpoint** külgriba valikul (vasakpoolses menüüs).
1. Klõpsake valikul **Show Keys** – näete järgmisi väärtusi: KEY 1, KEY 2 ja Endpoint.
1. Kasutage väärtuse AZURE_OPENAI_API_KEY jaoks KEY 1 väärtust AZURE_OPENAI_API_KEY
1. Kasutage väärtuse AZURE_OPENAI_ENDPOINT jaoks Endpointi väärtust AZURE_OPENAI_ENDPOINT

Järgmisena vajame juurutatud konkreetsete mudelite lõpp-punkte.

1. Klõpsake valikul **Model deployments** külgriba valikul (vasakpoolses menüüs) Azure OpenAI ressursi jaoks.
1. Järgmisel lehel klõpsake valikul **Go to Microsoft Foundry portal** (või **Manage Deployments**, olenevalt ressursi tüübist)

See viib teid Microsoft Foundry portaali, kust leiame allpool kirjeldatud ülejäänud väärtused.

## Azure OpenAI seadistamine: Microsoft Foundry portaali kaudu

1. Liikuge [Microsoft Foundry portaali](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **oma ressursi kaudu** nagu eespool kirjeldatud.
1. Klõpsake vahekaardil **Deployments** vahekaardil (vasakpoolses külgribas) et vaadata praegu juurutatud mudeleid.
1. Kui soovitud mudel pole juurutatud, kasutage selleks valikut **Deploy model** ja juurutage mudel [mudelikataloogist](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Teil on vaja _teksti genereerimise_ mudelit – kasutage versiooni **gpt-6-luna**, versiooni **2026-09-22**, pärast ülaltoodud elutsükli kontrollide tegemist.
1. Teil on vaja _teksti vektoriseerimise_ mudelit – soovitame mudelit **text-embedding-3-small**

Nüüd värskendage keskkonnamuutujaid, et need kajastaksid kasutatud _juurutuse nime_ . Tavaliselt on see sama mis mudeli nimi, kui te pole seda selgesõnaliselt muutnud. Näiteks võib teil olla:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Ärge unustage pärast lõpetamist .env-faili salvestada**. Nüüd võite faili sulgeda ja naasta märkmiku käivitamise juhiste juurde.

## OpenAI seadistamine: profiili kaudu

Oma OpenAI API-võtme leiate oma [OpenAI kontolt](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Kui teil kontot pole, saate registreeruda ja luua API-võtme. Kui võti on olemas, saate selle abil täita faili `OPENAI_API_KEY` muutuja `.env` failis.

## Hugging Face’i seadistamine: profiili kaudu

Oma Hugging Face’i loa leiate profiilist jaotisest [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Ärge avaldage ega jagage neid. Selle asemel looge selle projekti jaoks uus luba ja kopeerige see `.env` faili, muutuja `HUGGING_FACE_API_KEY` alla. _Märkus:_ Tehniliselt pole see API-võti, kuid seda kasutatakse autentimiseks, seega jätame järjepidevuse huvides kasutusele selle nimetuse.

## Microsoft Foundry mudelite seadistamine: portaali kaudu

> **Märkus:** Microsoft Foundry Models pakub mitme teenusepakkujaga mudelikataloogi. Kasutamine ei pruugi olla tasuta: kontrollige tellimuse arveldamist, mudelite hindu ja kvoote. Kursuse olemasolevad näited kasutavad ressursi `/openai/v1/` lõpp-punkti kaudu standardset OpenAI SDK-d.

1. Minge [Microsoft Foundrysse](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ja looge (või avage) Foundry projekt.
1. Sirvige [mudelikataloogi](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ja juurutage `gpt-6-luna` versioon `2026-09-22` toetatud piirkonnas ja juurutustüübis.
1. Kopeerige **ressursi baasaadress** muutuja jaoks `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, ilma `/models` või `/api/projects/...`.
1. Võtmega autentimist kasutava näite jaoks hankige ressursi võti ainult siis, kui teie organisatsioon lubab kohalikku/võtmega autentimist, ja seadistage muutuja `AZURE_INFERENCE_CREDENTIAL`. Kui võtmed on keelatud, kasutage allpool olevat võtmeta näidet, selle asemel et ressursi turbesätteid muuta. Näidetes lisatakse `/openai/v1/`; igal mudelil peab endiselt olema oma juurutus ja ühilduvus tuleb kontrollida.

### Õppetund 06: võtmeta teksti genereerimine

Eraldiseisev [retseptinäide](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
toetab **Microsoft Entra ID-d**, mis kasutab salvestatud mudelivõtme asemel teie sisselogitud identiteeti. Nii saab retseptiharjutust jätkata ressursiga, kus võtmed
on keelatud. Teised
näited nõuavad endiselt neis dokumenteeritud võtmeid; `githubmodels-*` see lüliti ei vii neid märkamatult üle.
Kasutage identiteeti, millel on mudeli käivitamiseks vajalik õigus, näiteks

Cognitive Services **OpenAI User
sobiva ressursi ulatuse juures, ning järgige** võtmeta päringu näidet
[Vajaduse korral logige sisse käsuga](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
ja valige oma tellimus. Administraator `az login` peab lahendama puuduva juurdepääsu; see näide ei loo rolle, ressursse ega
juurutusi.
Hoidla ignoreeritavas failis

, seadistage: `.env`Esimene väärtus valib autentimise. Teine on ressursi aadress, mitte

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

projekti aadress. Kolmas on
olemasoleva juurutuse nimi **mis võib erineda**, kataloogi mudeli nimest.
jäetakse Entra režiimis tähelepanuta. `AZURE_INFERENCE_CREDENTIAL` Looge kohalikus seadistusjuhendis kirjeldatud eraldi õppetunni 06 Pythoni keskkond

ja käivitage seejärel hoidla juurkaustast järgmised käsud:
Näide kasutab

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

ja värskendatava loa pakkujat `AzureCliCredential` ulatuse jaoks. See teeb ühe tasulise
`https://cognitiveservices.azure.com/.default` piiratud väljundieelarvega Responses-päringu. Olemasoleva lubatud võtmesätte kasutamisel jätke võtmega autentimise vaikeseade alles.
Sobimatu autentimisvaliku korral kuvatakse selgesõnaline tõrge
teisele identiteedile üle minemata.
Õppetund 17: võtmeta agendi seadistamine

### Õppetund 17

[kasutab](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) projekti **lõpp-punkti
mitte eespool olevat ressursi baasaadressi. See nõuab Pythonit 3.12+**, või .NET 8 (SDK-d
, mudeli juurutust ja Entra identiteeti, millel on roll)Foundry User **roll** varem
(Azure AI User **sobivas**) ulatuses. Ressursi
juurutuse loomine nõuab lisalubasid./Järgige
Foundry ressursi kiirjuhendit [Käivitage käsk](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

, valige oma tellimus ja kopeerige seejärel õppetunni 17 `az login`väärtus
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) selles õppetunni kataloogis asuvasse `.env` faili:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Paigaldage õppetunnis fikseeritud versioonidega nõuded, selle asemel et lisada Agent Framework kursuseülesesse keskkonda. Näited kasutavad
Pythonis ja `AzureCliCredential` .NET-is. Juurutatud rakenduste puhul seadistage hallatav
`DefaultAzureCredential` identiteet selgesõnaliselt. Mudeli API-võtit ega GitHubi mandaati pole vaja.
Võrguühenduseta

## kohalikud pakkujad / Seadmesisene järeldamine tähendab, et mudel töötleb viipa teie arvutis

selle asemel, et saata see pilveressursile. See võib olla kasulik väikeste
keelemudelite katsetamiseks, kuid kohaliku käituskeskkonna installimine ei muuda iga kursuse
ülesannet sellega ühilduvaks.
Alustage

õppetunni 19 teksti diagnostikaga [oma arvutis. Foundry Local vajab algseks mudelite ja käitusaja pakkujate allalaadimiseks internetiühendust. Selle](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
CLI
ja [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
on endiselt eelvaates; kuuekuulist toe kestust pole kinnitatud. [Kursuse eesmärk](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
Foundry Locali seis selle ülevaate põhjal

| Lihtne teksti genereerimine ja lihtne viip | Vahemällu salvestatud Phi teksti diagnostika läbis CLI ja OpenAI Chat Completionsi kaudu; valikuline eelvaatefunktsioon. |
| --- | --- |
| Temperatuuri võrdlemine õppetundides 04 | Üks kohalik vastus pole võrdlusharjutus ega mudeli kvaliteedi valideerimine. Pilve GPT-6 proovivõtutee on eraldi. |
| Vektoriseerimine ja RAG õppetundides 07/06 | Kohalikult valideerimata. Kontrollige tegelikku vektoriseerimismudelit ja looge kõik salvestatud vektorid uuesti; teksti genereerimise tugi pole piisav. |
| Piltide genereerimine/08/15/20 | ja redigeerimine õppetunnis 09 |
| Samaväärset kohalikku piltide genereerimise laborit pole valideeritud. Pildi sisend nägemismudelile pole sama mis pildi väljund./Funktsioonitööriistad ja hostitud agendid õppetundides 11 | Kohalikult valideerimata. Kataloogi |
| lipp ei tõesta, et tööriistakutsed toimivad. Selles ülevaates oli/17 | selle lipuga, kuid Foundry Local tagastas serveritõrke, kui päringus pakuti funktsioonitööriista. Ükski kohalik tööriistatsükkel, hostitud teenus ega olekuhalduse test ei läbinud. `supportsToolCalling` SFT õppetunnis 18 `mistral-nemo-12b-instruct-generic-cpu:1` Kohalik teksti diagnostika seda ei paku; ärge asendage treenimist järeldamisega. |
| Mistrali genereerimine õppetunnis 20 | Allalaaditud |
| variant | suurusega umbes 7 GB `mistral-nemo-12b-instruct-generic-cpu:1` vastas ühele lühikesele viibale ja ühele hispaaniakeelsele tõlkele. Selle funktsioonitööriista päring nurjus. Need kontrollid ei tõesta Large (Smalli võrdluse ega RAG-harjutuse sobivust.) Meta tööriistad/nägemine õppetunnis 21 |
| Kontrollitud kohalik kataloog ei tagastanud Meta/Llama kirjet. Foundry Locali asendust ei väideta. | Ollama/on eraldi kohalik |

[käituskeskkond, mida käsitletakse õppetunnis 19. Selle mudelitugi ja elutsükkel vajavad eraldi](https://ollama.com/?WT.mc_id=academic-105485-koreyst) kontrolle; see pole automaatselt heakskiidetud varuvariant blokeeritud Foundry laborite jaoks.
Kohalik
kontroll

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->