# Väikeste keelemudelite tutvustus generatiivsel tehisintellektil algajatele
Generatiivne tehisintellekt on põnev tehisintellekti valdkond, mis keskendub süsteemide loomisele, mis suudavad genereerida uut sisu. See sisu võib ulatuda tekstist ja piltidest kuni muusika ja isegi tervete virtuaalsete keskkondadeni. Üks kõige põnevamaid generatiivse tehisintellekti rakendusi on keelemudelite valdkonnas.

## Mis on väikesed keelemudelid?

Väike keelemudel (SLM) on suures keelemudelis (LLM) põhinev vähendatud versioon, mis kasutab paljusid LLM-ide arhitektuurilisi põhimõtteid ja tehnikaid, samal ajal näidates märgatavalt väiksemat arvutuskoormust.

SLM-id on keelemudelite alamkategooria, mis on loodud inimlaadse teksti genereerimiseks. Erinevalt suurematest vastemetest nagu GPT-4 on SLM-id kompaktsemad ja tõhusamad, muutes need ideaalseks rakendusteks, kus arvutusressursid on piiratud. Vaatamata oma väiksemale suurusele suudavad nad siiski täita mitmesuguseid ülesandeid. Tavaliselt ehitatakse SLM-e, tihendades või destilleerides LLM-e, püüdes säilitada olulist osa originaalse mudeli funktsionaalsusest ja keelelistest võimetest. See mudeli suuruse vähendamine vähendab üldist keerukust, muutes SLM-id mälu kasutuse ja arvutuslike nõudmiste poolest tõhusamaks. Hoolimata neist optimeerimistest suudavad SLM-id siiski täita laia valikut loomuliku keele töötlemise (NLP) ülesandeid:

- Teksti genereerimine: järjekindlate ja kontekstuaalselt asjakohaste lause või lõikude loomine.
- Teksti lõpetamine: lausete ennustamine ja lõpetamine antud vihje põhjal.
- Tõlkimine: teksti teisendamine ühest keelest teise.
- Kokkuvõtete tegemine: pikkade tekstide kokkuvõtmine lühemateks ja paremini seeditavateks kokkuvõteteks.

Kuigi mõningate kompromissidega sooritusvõime või arusaamise sügavuse osas võrreldes suuremate mudelitega.

## Kuidas väiksed keelemudelid töötavad?
SLM-e treenitakse tohutul hulgal tekstandmetel. Treeningu käigus õpivad nad keele mustrid ja struktuurid, mis võimaldab neil genereerida teksti, mis on nii grammatilises kui kontekstuaalses mõttes sobiv. Treeninguprotsess hõlmab:

- Andmete kogumine: suurte tekstandmekogumite kogumine erinevatest allikatest.
- Eeltöötlus: andmete puhastamine ja organiseerimine, et muuta need treeninguks sobivaks.
- Treening: masinõppe algoritmide kasutamine mudeli õpetamiseks teksti mõistmisel ja genereerimisel.
- Täpsustamine: mudeli kohandamine, et parandada selle sooritust konkreetsetel ülesannetel.

SLM-ide areng on kooskõlas kasvava vajadusega mudelite järele, mida saab kasutada ressursipiirangutega keskkondades, nagu mobiilseadmed või servaarvutuse platvormid, kus täielikud LLM-id võivad olla nende suurte ressursinõudmiste tõttu ebapraktilised. Keskendudes tõhususele, tasakaalustavad SLM-id soorituse ja ligipääsetavuse, võimaldades laiemat rakendust erinevates valdkondades.

![slm](../../../translated_images/et/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Õpieesmärgid

Selles õppetükis loodame tutvustada teadmisi SLM-ist ja kombineerida neid Microsoft Phi-3-ga, et õppida erinevaid stsenaariume teksti sisu, nägemise ja MoE valdkonnas.

Selle õppetüki lõpuks peaksid suutma vastata järgmistele küsimustele:

- Mis on SLM?
- Mis vahe on SLM-il ja LLM-il?
- Mis on Microsoft Phi-3/3.5 perekond?
- Kuidas käivitada järeldusi Microsoft Phi-3/3.5 perekonnaga?

Valmis? Alustame.

## Suure keelemudeli (LLM) ja väikese keelemudeli (SLM) erinevused

Nii LLM-id kui SLM-id põhinevad tõenäosuspõhistel masinõppe põhimõtetel, järgides sarnaseid lähenemisviise arhitektuurilises disainis, treeningmetoodikates, andmete genereerimise protsessides ja mudelite hindamistehnikates. Kuid mitmed põhilised tegurid eristavad neid kahte mudelite tüüpi.

## Väikeste keelemudelite rakendused

SLM-idel on mitmekesine rakendusala, sealhulgas:

- Vestlusrobotid: klienditoe pakkumine ja kasutajatega vestluslik suhtlemine.
- Sisu loomine: kirjutajate abistamine ideede genereerimisel või isegi tervete artiklite koostamisel.
- Haridus: õpilaste abistamine kirjutamisülesannete või uute keelte õppimisel.
- Juurdepääsetavus: tööriistade loomine erivajadustega inimestele, näiteks tekstist kõneks süsteemid.

**Suurus**
  
Peamine erinevus LLM-ide ja SLM-ide vahel on mudelite skaala. LLM-id, nagu ChatGPT (GPT-4), võivad sisaldada hinnanguliselt 1,76 triljonit parameetrit, samas kui avatud lähtekoodiga SLM-id nagu Mistral 7B on kavandatud märgatavalt vähemate parameetritega—umbes 7 miljardit. See erinevus tuleneb peamiselt mudeli arhitektuuri ja treeningprotsesside erinevustest. Näiteks kasutab ChatGPT enda tähelepanumehhanismi kodeerija-dekodeerija raamistikus, samas kui Mistral 7B kasutab libiseva akna tähelepanu, mis võimaldab tõhusamat treeningut ainult dekodeerijal põhinevas mudelis. See arhitektuuriline erinevus mõjutab oluliselt nende mudelite keerukust ja sooritust.

**Mõistmine**

SLM-id on tavaliselt optimeeritud toimima hästi kindlates valdkondades, muutes nad väga spetsialiseerituks, kuid potentsiaalselt piiratud võimega pakkuda laiaulatuslikku kontekstuaalset mõistmist erinevates teadmiste valdkondades. Seevastu LLM-id püüavad simuleerida inimlaadset intelligentsust laiemal tasemel. Treenitud tohututel ja mitmekesistel andmekogudel, on LLM-id kavandatud hästi toimima mitmes valdkonnas, pakkudes suuremat mitmekülgsust ja kohanemisvõimet. Seetõttu sobivad LLM-id paremini laiematele järeltöötluse ülesannetele, nagu loomuliku keele töötlemine ja programmeerimine.

**Arvutusvõimsus**

LLM-ide treening ja kasutuselevõtt on ressursimahukad protsessid, mis sageli nõuavad olulist arvutusinfrastruktuuri, sealhulgas suurte GPU-klastrite kasutamist. Näiteks võib mudeli nagu ChatGPT tõrgeteta treenimine nullist vajada tuhandeid GPU-sid pikki ajaperioode. Seevastu SLM-id, oma väiksema parameetrite arvuga, on ressursside poolest ligipääsetavamad. Mudelid nagu Mistral 7B saab treenida ja kasutada kohalikus masinas, kus on mõõduka võimsusega GPU, kuigi treenimine nõuab ikka veel mitut tundi mitme GPU kasutamisel.

**Eelarvamus**

Eelarvamus on tuntud probleem LLM-ides, mis tuleneb peamiselt treeningandmete olemusest. Need mudelid kasutavad sageli internetist saadavaid tooreid ja avatud andmeid, mis võivad alahinnata või moonutada teatud gruppe, põhjustada vale märgendamist või peegeldada dialekti, geograafiliste erinevuste ja grammatiliste reeglite mõjutatud keelelisi eelarvamusi. Lisaks võib LLM-ide keerukas arhitektuur eelarvamust tahtmatult süvendada, mis võib jääda märkamata ilma hoolika täpsustamiseta. Teisalt on SLM-id, kuna nad treenitakse kitsamates, spetsiifilistes valdkondades, loomulikult vähem vastuvõtlikud sellistele eelarvamustele, kuigi nad pole nendest täiesti vabad.

**Järelduskiirus**

SLM-ide väiksem suurus annab neile olulise eelise järelduskiiruse osas, võimaldades neil väljundeid tõhusalt genereerida kohalikul riistvaral ilma ulatusliku paralleeltöötluseta. Seevastu LLM-id, oma suuruse ja keerukuse tõttu, vajavad sageli märkimisväärseid paralleelseid arvutusressursse sobivate järeldusaegade saavutamiseks. Mitme samaaegse kasutaja olemasolu aeglustab LLM-ide reageerimisaegu veelgi, eriti kui neid kasutatakse laiemas mahus.

Kokkuvõttes, kuigi nii LLM-id kui SLM-id jagavad masinõppe vundamendi, erinevad nad oluliselt mudeli suuruse, ressursinõudmiste, kontekstuaalse arusaamise, eelarvamustele vastuvõtlikkuse ja järelduskiiruse poolest. Need erinevused peegeldavad nende sobivust erinevateks kasutusjuhtudeks, LLM-id on paindlikumad, kuid ressursimahukamad, samas kui SLM-id pakuvad spetsiifilisemat tõhusust vähendatud arvutusnõuetega.

***Märkus: Selles õppetükis tutvustame SLM-i näitena Microsoft Phi-3 / 3.5 kasutades.***

## Phi-3 / Phi-3.5 perekonna tutvustus

Phi-3 / 3.5 perekond on peamiselt suunatud teksti, nägemise ja Agendi (MoE) rakendusstsenaariumitele:

### Phi-3 / 3.5 juhend

Peamiselt teksti genereerimiseks, vestluse lõpetamiseks ja sisuteabe väljavõtmiseks jms.

**Phi-3-mini**

3.8B keelemudel on saadaval Microsoft Foundryl, Hugging Face'il ja Ollamal. Phi-3 mudelid ületavad märkimisväärselt sama ja suuremaid keelemudeleid võtmetähtsusega võrdlustestides (vt allpool võrdlustes numbreid, kõrgemad on paremad). Phi-3-mini on paremuselt üle kahekordse suurusega mudelitest, samas kui Phi-3-small ja Phi-3-medium ületavad suuremaid mudeleid, sealhulgas GPT-3.5.

**Phi-3-small & medium**

Phi-3-small, oma vaid 7B parameetriga, ületab GPT-3.5T mitmetes keele, arutluse, kodeerimise ja matemaatika võrdlustes.

Phi-3-medium 14B parameetriga jätkab seda trendi ja ületab Gemini 1.0 Pro mudelit.

**Phi-3.5-mini**

Seda võib võtta kui Phi-3-mini uuendust. Kuigi parameetrid jäävad samaks, parandab see mitmekeelse toe (toetab 20+ keelt: araabia, hiina, tšehhi, taani, hollandi, inglise, soome, prantsuse, saksa, heebrea, ungari, itaalia, jaapani, korea, norra, poola, portugali, vene, hispaania, rootsi, tai, türgi, ukraina) ning suurendab tuge pika konteksti jaoks.

Phi-3.5-mini 3.8B parameetriga ületab sama suurusega keelemudeleid ja on võrdväärne kahekordse suurusega mudelitega.

### Phi-3 / 3.5 nägemine

Võime mõista Phi-3/3.5 juhendmudelit kui Phi võimet mõista ja nägemist kui seda, mis annab Phil silmad maailma mõistmiseks.


**Phi-3-Vision**

Phi-3-vision, ainult 4.2B parameetriga, jätkab seda trendi ja ületab suuremaid mudeleid nagu Claude-3 Haiku ja Gemini 1.0 Pro V üldistel visuaalse arutluse ülesannetel, OCR-is ning tabelite ja diagrammide mõistmisel.


**Phi-3.5-Vision**

Phi-3.5-Vision on samuti Phi-3-Visioni uuendus, lisades toe mitmele pildile. Seda võib mõelda kui nägemise paranemist: sa ei näe mitte ainult pilte, vaid ka videoid.

Phi-3.5-vision on paremuselt üle suurematest mudelitest nagu Claude-3.5 Sonnet ja Gemini 1.5 Flash OCR-i, tabelite ja graafikute mõistmisel ning on võrdne üldistel visuaalsete teadmiste arutluse ülesannetel. Toetab mitme raami sisendit, st suudab arutleda mitme sisendpildi üle.


### Phi-3.5-MoE

***Ekspertide segud (MoE)*** võimaldavad mudelitel eeltreenimist palju vähemate arvutusressurssidega, mis tähendab, et saate malli või andmekogumi suurust oluliselt suurendada sama arvutus eelarvega kui tihedal mudelil. Eriti peaks MoE mudel saavutama sama kvaliteedi oma tiheda vastega palju kiiremini eeltreeningu käigus.

Phi-3.5-MoE koosneb 16x3.8B eksperdimoodulist. Phi-3.5-MoE, millel on ainult 6.6B aktiivset parameetrit, saavutab sarnase taseme arutluses, keele mõistmises ja matemaatikas nagu palju suuremad mudelid.

Phi-3/3.5 perekonna mudeleid saab kasutada erinevates stsenaariumides. Erinevalt LLM-ist saab Phi-3/3.5-mini või Phi-3/3.5-Visioni juurutada servaseadmetes.


## Kuidas kasutada Phi-3/3.5 perekonna mudeleid

Loodame kasutada Phi-3/3.5 erinevates stsenaariumides. Järgnevalt kasutame Phi-3/3.5 erinevates stsenaariumides.

![phi3](../../../translated_images/et/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Järelduste tegemine pilve API-de kaudu

**Microsoft Foundry mudelid**

> **Märkus:** GitHubi mudelid suleti 2026. aasta juuli lõpus. [Microsoft Foundry mudelid](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) on otsene asendus.

> **Märkus:** Kogu Phi-3/3.5 perekond (Instruct, Vision ja MoE variandid) eemaldati Microsoft Foundry mudelite kataloogist 2025-08-30. Kasutage seal `Phi-4` (Instruct) või `Phi-4-mini-instruct` asemel — allpool olevad Phi-3/3.5 näited töötavad endiselt Hugging Face'i, Ollama, ONNX Runtime'i ja NVIDIA NIM-i kaudu.

Microsoft Foundry mudelid pakuvad nüüd Phi-4 järeltulijaid. Kasutage `Phi-4` või `Phi-4-mini-instruct` asemel pensionile jäänud Phi-3/3.5 mudeleid, kui järgite pilve API näiteid.

- Demo: Phi-3-mini ja Phi-3.5-mini mõju võrdlus hiina stsenaariumites

![phi3](../../../translated_images/et/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/et/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Kui soovite kasutada nägemis(multimodaalseid) mudeleid pilves, kasutage praegu saadaval olevaid `Phi-4-multimodal-instruct` Microsoft Foundry kaudu, mitte pensionile jäänud Phi-3/3.5 Vision mudeleid; tekstülesannete jaoks kasutage `Phi-4` või `Phi-4-mini-instruct`. Phi-3.5 MoE mudel on Microsoft Foundryst pensionile jäänud, nii et kui soovite seda proovida, kasutage teisi selles õppetükis kirjeldatud võimalusi (näiteks Hugging Face). Kui olete huvitatud, saate lugeda Phi kokaraamatut, kuidas kutsuda Phi mudeleid Microsoft Foundry kaudu [Klõpsake seda linki](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Pilvepõhise Microsoft Foundry Models kataloogi kõrval saate seotud API-kõnede tegemiseks kasutada ka [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst). NVIDIA NIM-i kaudu saate teha Phi-3/3.5 pere API-kõnesid. NVIDIA NIM (NVIDIA Inference Microservices) on kogum kiirendatud järeldusteenuseid, mis on loodud aitama arendajatel AI-mudeleid tõhusalt erinevates keskkondades, sealhulgas pilvedes, andmekeskustes ja tööjaamades, juurutada.

Siin on mõned NVIDIA NIM-i põhifunktsioonid:

- **Lihtne juurutamine:** NIM võimaldab tehisintellekti mudelite juurutamist ühe käsuga, muutes selle lihtsaks olemasolevates töövoogudes integreerimiseks.
- **Optimeeritud jõudlus:** See kasutab NVIDIA eeloptimeeritud inferentsi mootorit nagu TensorRT ja TensorRT-LLM, tagamaks madala latentsuse ja suure läbilaskevõime.
- **Skaalautuvus:** NIM toetab automaatset skaleerimist Kubernetesis, võimaldades tõhusalt hallata erinevaid töökoormusi.
- **Turvalisus ja kontroll:** Organisatsioonid saavad säilitada kontrolli oma andmete ja rakenduste üle, hostides NIM mikroteenuseid oma hallataval infrastruktuuril.
- **Standardiseeritud API-d:** NIM pakub tööstusharu standarditele vastavaid API-sid, muutes AI-rakenduste, nagu vestlusrobotid ja AI-abilised, ehitamise ja integreerimise lihtsaks.

NIM on osa NVIDIA AI Enterprise’ist, mille eesmärk on lihtsustada tehisintellekti mudelite juurutamist ja operatsioonide teostamist, tagades nende efektiivse töö NVIDIA GPU-del.

- Demo: Kasutades NVIDIA NIM-i Phi-3.5-Vision-API kutsumiseks [[Klõpsake sellel lingil](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Phi-3/3.5 käitamine lokaalselt
Inferents Phi-3 või mis tahes keelemudeli, nagu GPT-3, puhul viitab protsessile, kus genereeritakse vastuseid või prognoose antud sisendi põhjal. Kui esitate Phi-3-le viite või küsimuse, kasutab see oma treenitud närvivõrku, et tuletada kõige tõenäolisem ja asjakohasem vastus, analüüsides mustreid ja seoseid treeningandmetes.

**Hugging Face Transformer**
Hugging Face Transformers on võimas teek, mis on loodud loodusliku keele töötlemise (NLP) ja teiste masinõppe ülesannete jaoks. Siin on mõned peamised punktid selle kohta:

1. **Eeltreenitud mudelid:** See pakub tuhandeid eeltreenitud mudeleid, mida saab kasutada erinevate ülesannete jaoks, näiteks teksti klassifitseerimine, nimetatud üksuste tuvastamine, küsimustele vastamine, kokkuvõtte tegemine, tõlkimine ja teksti genereerimine.

2. **Raamistiku ühilduvus:** Teek toetab mitmeid süvaõppe raamistikke, sealhulgas PyTorch, TensorFlow ja JAX. See võimaldab mudelit treenida ühes raamistikus ja kasutada teises.

3. **Mitmemodaalne võimekus:** Lisaks NLP-le toetab Hugging Face Transformers ülesandeid ka arvutinägemises (nt pildi klassifitseerimine, objekti tuvastamine) ja helitöötluses (nt kõnetuvastus, heliklassifitseerimine).

4. **Lihtsus:** Teek pakub API-sid ja tööriistu mudelite lihtsaks allalaadimiseks ja peenhäälestamiseks, muutes selle ligipääsetavaks nii algajatele kui ka ekspertidele.

5. **Kogukond ja ressursid:** Hugging Facel on elav kogukond ja ulatuslik dokumentatsioon, õpetused ja juhendid, mis aitavad kasutajatel alustada ja teeki maksimaalselt ära kasutada.
[ametlik dokumentatsioon](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) või nende [GitHubi hoidla](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

See on kõige levinum meetod, kuid see nõuab ka GPU kiirendust. Lõppude lõpuks nõuavad sellised stsenaariumid nagu Vision ja MoE palju arvutusi, mis on CPU-l väga aeglased, kui neid ei kvantiseerita.


- Demo: Kasutades Transformerit Phi-3.5-Instruct kutsumiseks [Klõpsake sellel lingil](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Kasutades Transformerit Phi-3.5-Vision kutsumiseks [Klõpsake sellel lingil](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Kasutades Transformerit Phi-3.5-MoE kutsumiseks [Klõpsake sellel lingil](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) on platvorm, mis on loodud suurte keelemudelite (LLM-ide) lihtsamaks käivitamiseks lokaalselt teie masinas. See toetab erinevaid mudeleid nagu Llama 3.1, Phi 3, Mistral ja Gemma 2 jm. Platvorm lihtsustab protsessi, pakkides mudeli kaalu, konfiguratsiooni ja andmed üheks paketiks, muutes selle kasutajatele lihtsamaks kohandamiseks ja oma mudelite loomiseks. Ollama on saadaval macOS, Linuxi ja Windowsi jaoks. See on suurepärane tööriist, kui soovite eksperimenteerida või juurutada LLM-e ilma pilveteenuseid kasutamata. Ollama on kõige otsesem viis, vajate ainult järgmist käsku täita.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) on Microsofti võrguühenduseta, seadmel töötab jooksutuskeskkond, et käivitada mudelid nagu Phi täiesti teie enda riistvaral – pole vaja Azure tellimust, API võtit ega võrguühendust. See valib automaatselt parima käituse pakkuja (NPU, GPU või CPU) ja pakub OpenAI-ga ühilduvat lõpp-punkti, nii et olemasolev `openai`/Azure AI Inference SDK kood saab sellele viidata minimaalsete muudatustega. Alustamiseks vaadake [Foundry Local dokumentatsiooni](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Või kasutage otse SDK-d Pythonis:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime generatiivse AI jaoks**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) on platvormideülene inference ja treeninguks mõeldud masinõppe kiirendi. ONNX Runtime generatiivse AI (GENAI) jaoks on võimas tööriist, mis aitab teil genereerivaid tehisintellekti mudeleid tõhusalt käivitada erinevatel platvormidel.

## Mis on ONNX Runtime?
ONNX Runtime on avatud lähtekoodiga projekt, mis võimaldab kõrgjõudlusega masinõppemudelite inferentsi. See toetab Open Neural Network Exchange (ONNX) formaadis mudeleid, mis on masinõppemudelite esindamise standard. ONNX Runtime inferents võimaldab kiirendada kliendikogemust ja vähendada kulusid, toetades mudeleid süvaõppe raamistikest nagu PyTorch ja TensorFlow/Keras ning klassikalistest masinõppe teekidest nagu scikit-learn, LightGBM, XGBoost jne. ONNX Runtime on ühilduv erineva riistvara, draiverite ja operatsioonisüsteemidega ning tagab parima jõudluse, kasutades riistvarakiirendeid koos graafi optimeerimise ja teisendustega.

## Mis on generatiivne AI?
Generatiivne AI viitab tehisintellekti süsteemidele, mis suudavad luua uut sisu, nagu tekst, pildid või muusika, põhinedes treeningandmetel. Näideteks on keelemudelid nagu GPT-3 ja pildigeneratsiooni mudelid nagu Stable Diffusion. ONNX Runtime generatiivse AI teek pakub generatiivse AI tsüklit ONNX mudelite jaoks, sealhulgas inferents ONNX Runtime’iga, logits-protsessimine, otsing ja valik ning KV vahemälu haldamine.

## ONNX Runtime GENAI jaoks
ONNX Runtime GENAI jaoks laiendab ONNX Runtime võimekusi, et toetada generatiivseid AI mudeleid. Mõned peamised omadused on:

- **Lai platvormi tugi:** Töötleb mitmetel platvormidel, sealhulgas Windows, Linux, macOS, Android ja iOS.
- **Mudelitugi:** Toetab paljusid populaarseid generatiivseid AI mudeleid, nagu LLaMA, GPT-Neo, BLOOM ja teised.
- **Jõudluse optimeerimine:** Hõlmab optimeeringuid erinevatele riistvarakiirenditele, nagu NVIDIA GPU-d, AMD GPU-d ja teised.
- **Lihtne kasutada:** Pakub API-sid lihtsaks integreerimiseks rakendustesse, võimaldades teil genereerida teksti, pilte ja muud sisu minimaalse koodiga.
- Kasutajad saavad kutsuda kõrgetasemelist generate() meetodit või käivitada modelleerimise iga iteratsiooni tsüklis, genereerides ükshaaval tokeneid ja vajadusel uuendades tsükli sees genereerimise parameetreid.
- ONNX runtime toetab ka ahne/kiirotsi otsingut ja TopP, TopK proovimist tokenite järjestuste genereerimiseks ning sisseehitatud logits-protsessimist nagu korduvussanktsioonid. Samuti on lihtne lisada kohandatud hindamist.

## Algusjuhend
ONNX Runtime GENAI-ga alustamiseks võite järgida järgmisi samme:

### Paigaldage ONNX Runtime:
```Python
pip install onnxruntime
```
### Paigaldage generatiivse AI laiendused:
```Python
pip install onnxruntime-genai
```

### Käivitage mudel: siin on lihtne näide Pythonis:
```Python
import onnxruntime_genai as og

model = og.Model('path_to_your_model.onnx')

tokenizer = og.Tokenizer(model)

input_text = "Hello, how are you?"

input_tokens = tokenizer.encode(input_text)

output_tokens = model.generate(input_tokens)

output_text = tokenizer.decode(output_tokens)

print(output_text) 
```
### Demo: Kasutades ONNX Runtime GenAI Phi-3.5-Vision kutsumiseks


```python

import onnxruntime_genai as og

model_path = './Your Phi-3.5-vision-instruct ONNX Path'

img_path = './Your Image Path'

model = og.Model(model_path)

processor = model.create_multimodal_processor()

tokenizer_stream = processor.create_stream()

text = "Your Prompt"

prompt = "<|user|>\n"

prompt += "<|image_1|>\n"

prompt += f"{text}<|end|>\n"

prompt += "<|assistant|>\n"

image = og.Images.open(img_path)

inputs = processor(prompt, images=image)

params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=3072)

generator = og.Generator(model, params)

while not generator.is_done():

    generator.compute_logits()
    
    generator.generate_next_token()

    new_token = generator.get_next_tokens()[0]
    
    output = tokenizer_stream.decode(new_token)
    
    print(tokenizer_stream.decode(new_token), end='', flush=True)

```


**Muud**

Lisaks ONNX Runtime’ile, Ollamale ja Foundry Locali viidemeetoditele võime lõpetada kvantitatiivsete mudelite viite ka erinevate tootjate pakutud modelleerimisviiside põhjal. Näiteks Apple MLX raamistik Apple Metali kaudu, Qualcomm QNN NPU-ga, Intel OpenVINO CPU/GPU-ga jne. Rohkem sisu leiate ka [Phi-3 Köögiraamatust](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Rohkem

Oleme õppinud Phi-3/3.5 perekonna põhialuseid, kuid SLM kohta lisateadmiste saamiseks on vaja rohkem infot. Vastuseid leiate Phi-3 Köögiraamatust. Kui soovite rohkem teada, külastage [Phi-3 Köögiraamatut](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->