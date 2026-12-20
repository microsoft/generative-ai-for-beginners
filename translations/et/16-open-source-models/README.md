[![Avatud lähtekoodiga mudelid](../../../translated_images/et/16-lesson-banner.6b56555e8404fda1.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/CuICgfuHFSg?si=x8SpFRUsIxM9dohN)

## Sissejuhatus

Avatud lähtekoodiga LLM-ide maailm on põnev ja pidevas muutumises. Selles õppetunnis heidame põhjaliku pilgu avatud lähtekoodiga mudelitele. Kui otsite teavet selle kohta, kuidas võrrelda omanduslikke mudeleid avatud lähtekoodiga mudelitega, minge õppetundi [„Erinevate LLM-ide uurimine ja võrdlemine“](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst). Selles õppetunnis käsitleme ka peenhäälestuse teemat, kuid üksikasjalikuma selgituse leiate õppetunnist [„LLM-ide peenhäälestamine“](../18-fine-tuning/README.md?WT.mc_id=academic-105485-koreyst).

## Õpieesmärgid

- Avatud lähtekoodiga mudelite mõistmine
- Avatud lähtekoodiga mudelitega töötamise eeliste mõistmine
- Hugging Face’is ja Microsoft Foundry mudelikataloogis saadaolevate avatud mudelite uurimine

## Mis on avatud lähtekoodiga mudelid?

Avatud lähtekoodiga tarkvara on mänginud tehnoloogia arengus eri valdkondades olulist rolli. Avatud Lähtekoodi Algatus (OSI) on määratlenud [10 tarkvara kriteeriumi](https://web.archive.org/web/20241126001143/https://opensource.org/osd?WT.mc_id=academic-105485-koreyst) selleks, et tarkvara saaks pidada avatud lähtekoodiga tarkvaraks. Lähtekood peab olema avalikult kättesaadav OSI heakskiidetud litsentsi alusel.

Kuigi LLM-ide arendamisel on tarkvaraarendusega sarnaseid jooni, ei ole protsess päris samasugune. Seetõttu on kogukonnas palju arutletud selle üle, mida tähendab avatud lähtekood LLM-ide kontekstis. Selleks et mudel vastaks avatud lähtekoodi traditsioonilisele määratlusele, peaks avalikult kättesaadav olema järgmine teave:

- Mudeli treenimiseks kasutatud andmestikud.
- Mudeli täielikud kaalud treenimise osana.
- Hindamiskood.
- Peenhäälestuskood.
- Mudeli täielikud kaalud ja treeningmõõdikud.

Praegu vastavad nendele kriteeriumidele vaid mõned mudelid. Üks neist on [Allen Institute for Artificial Intelligence’i loodud OLMo mudel (AllenAI)](https://huggingface.co/allenai/OLMo-7B?WT.mc_id=academic-105485-koreyst) .

Selles õppetunnis nimetame edaspidi neid mudeleid „avatud mudeliteks“, sest kirjutamise ajal ei pruugi need eespool toodud kriteeriumidele vastata.

## Avatud mudelite eelised

**Väga kohandatavad** – Kuna avatud mudelid avaldatakse koos üksikasjaliku teabega nende treenimise kohta, saavad teadlased ja arendajad muuta mudeli sisemust. Nii saab luua väga spetsialiseeritud mudeleid, mis on peenhäälestatud konkreetse ülesande või uurimisvaldkonna jaoks. Näiteks võib tuua koodi genereerimise, matemaatilised tehted ja bioloogia.

**Maksumus** – Nende mudelite kasutamise ja juurutamise hind tokeni kohta on väiksem kui omanduslike mudelite puhul. Generatiivse tehisintellekti rakenduste loomisel tuleks nende mudelitega töötades hinnata jõudluse ja hinna suhet just teie kasutusjuhtumi puhul.

![Mudeli maksumus](../../../translated_images/et/model-price.3f5a3e4d32ae00b4.webp?WT.mc_id=academic-105485-koreyst)
Allikas: Artificial Analysis

**Paindlikkus** – Avatud mudelitega töötamine võimaldab teil olla paindlik ja kasutada eri mudeleid või neid kombineerida. Selle näiteks on [HuggingChat Assistants ](https://huggingface.co/chat?WT.mc_id=academic-105485-koreyst) , kus kasutaja saab otse kasutajaliideses valida kasutatava mudeli:

![Mudeli valimine](../../../translated_images/et/choose-model.f095d15bbac92214.webp?WT.mc_id=academic-105485-koreyst)

## Erinevate avatud mudelite uurimine

### Llama 2

[Llama2](https://huggingface.co/meta-llama?WT.mc_id=academic-105485-koreyst), mille töötas välja Meta, on vestluspõhiste rakenduste jaoks optimeeritud avatud mudel. Selle põhjuseks on peenhäälestusmeetod, mille käigus kasutati suurt hulka dialooge ja inimeste tagasisidet. Tänu sellele meetodile annab mudel rohkem tulemusi, mis vastavad inimeste ootustele, ning pakub paremat kasutajakogemust.

Mõned Llama peenhäälestatud versioonid on näiteks [Jaapani Llama](https://huggingface.co/elyza/ELYZA-japanese-Llama-2-7b?WT.mc_id=academic-105485-koreyst), mis on spetsialiseerunud jaapani keelele, ja [Llama Pro](https://huggingface.co/TencentARC/LLaMA-Pro-8B?WT.mc_id=academic-105485-koreyst), mis on baasmudeli täiustatud versioon.

### Mistral

[Mistral](https://huggingface.co/mistralai?WT.mc_id=academic-105485-koreyst) on avatud mudel, mille puhul pööratakse erilist tähelepanu suurele jõudlusele ja tõhususele. See kasutab ekspertide segu (Mixture-of-Experts) lähenemist, mis ühendab mitu spetsialiseerunud ekspertmudelit üheks süsteemiks. Olenevalt sisendist valitakse kasutamiseks teatud mudelid. Nii on arvutus tõhusam, sest mudelid töötlevad ainult sisendeid, millele nad on spetsialiseerunud.

Mistrali peenhäälestatud versioonidest võib näiteks tuua [BioMistral](https://huggingface.co/BioMistral/BioMistral-7B?text=Mon+nom+est+Thomas+et+mon+principal?WT.mc_id=academic-105485-koreyst), mis on suunatud meditsiinivaldkonnale, ja [OpenMath Mistral](https://huggingface.co/nvidia/OpenMath-Mistral-7B-v0.1-hf?WT.mc_id=academic-105485-koreyst), mis teeb matemaatilisi arvutusi.

### Falcon

[Falcon](https://huggingface.co/tiiuae?WT.mc_id=academic-105485-koreyst) on LLM, mille lõi Technology Innovation Institute (**TII**). Falcon-40B treeniti 40 miljardi parameetriga ning on näidanud paremaid tulemusi kui GPT-3, kasutades samal ajal vähem arvutusressursse. Selle põhjuseks on FlashAttentioni algoritmi ja mitme päringuga tähelepanu (multiquery attention) kasutamine, mis vähendab järeldamise ajal vajalikku mälumahtu. Väiksema järeldamisaja tõttu sobib Falcon-40B vestlusrakenduste jaoks.

Mõned Falconi peenhäälestatud versioonid on näiteks [OpenAssistant](https://huggingface.co/OpenAssistant/falcon-40b-sft-top1-560?WT.mc_id=academic-105485-koreyst), avatud mudelitele tuginev assistent, ja [GPT4ALL](https://huggingface.co/nomic-ai/gpt4all-falcon?WT.mc_id=academic-105485-koreyst), mis pakub baasmudelist suuremat jõudlust.

## Kuidas valida

Avatud mudeli valimiseks pole üht kindlat vastust. Hea alguspunkt on kasutada Microsoft Foundry mudelikataloogi ülesandepõhist filtrit. See aitab mõista, milliste ülesannete jaoks mudelit treeniti. Hugging Face haldab ka LLM-ide edetabelit, kus on teatud mõõdikute põhjal näha parima jõudlusega mudelid.

Kui soovite võrrelda eri tüüpi LLM-e, on heaks abivahendiks ka [Artificial Analysis](https://artificialanalysis.ai/?WT.mc_id=academic-105485-koreyst) :

![Mudeli kvaliteet](../../../translated_images/et/model-quality.aaae1c22e00f7ee1.webp?WT.mc_id=academic-105485-koreyst)
Allikas: Artificial Analysis

Kui töötate kindla kasutusjuhtumiga, võib olla tõhus otsida selle valdkonna jaoks peenhäälestatud versioone. Hea tava on katsetada mitut avatud mudelit ja vaadata, kuidas need vastavad teie ja teie kasutajate ootustele.

## Järgmised sammud

Avatud mudelite parim külg on see, et saate nendega töötamist alustada üsna kiiresti. Vaadake [Microsoft Foundry mudelikataloogi](https://ai.azure.com?WT.mc_id=academic-105485-koreyst), kus on spetsiaalne Hugging Face’i kollektsioon siin käsitletud mudelitega.

## Õppimine ei lõpe siin – jätkake oma teekonda

Pärast selle õppetunni läbimist tutvuge meie [Generatiivse tehisintellekti õppekollektsiooniga](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) , et oma teadmisi generatiivse tehisintellekti kohta edasi täiendada!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->