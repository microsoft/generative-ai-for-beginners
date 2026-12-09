# Otsingu rakenduste loomine

[![Sissejuhatus generatiivsesse tehisintellekti ja suurtesse keelemudelitesse](../../../translated_images/et/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Vajuta ülalolevale pildile, et vaadata selle õppetunni videot_

Suuremad keelemudelid (LLMid) ei ole pelgalt vestlusrobotid ja tekstigeneraatorid. On võimalik ehitada ka otsingu rakendusi, kasutades embedimisi. Embedimised on andmete numbrilised esindused ehk vektorid, mida saab kasutada andmete semantilises otsingus.

Selles õppetunnis ehitad otsingu rakenduse meie haridusettevõttele. Meie ettevõte on mittetulundusühing, mis pakub tasuta haridust arengumaade õpilastele. Meil on suur hulk YouTube'i videoid, mida õpilased saavad kasutada tehisintellekti õppimiseks. Meie ettevõte soovib ehitada otsingu rakenduse, mis võimaldab õpilastel otsida YouTube'i videot, sisestades küsimuse.

Näiteks võib õpilane sisestada „Mis on Jupyter Notebookid?“ või „Mis on Azure ML“ ja otsingu rakendus tagastab nimekirja YouTube'i videotest, mis on küsimusega seotud, ning veelgi parem – otsingu rakendus tagastab lingi video kohta, kus küsimuse vastus asub.

## Sissejuhatus

Selles õppetunnis käsitleme:

- Semantilist ja märksõnapõhist otsingut.
- Mis on tekstipõhised embedimised.
- Tekstipõhise embedimiste indeksi loomist.
- Tekstipõhise embedimiste indeksi otsimist.

## Õpieesmärgid

Pärast selle õppetunni läbimist saad:

- Erinevust semantilise ja märksõnapõhise otsingu vahel seletada.
- Selgitada, mis on tekstipõhised embedimised.
- Luua rakenduse embedimiste abil andmete otsimiseks.

## Miks ehitada otsingu rakendus?

Otsingu rakenduse loomine aitab sul mõista, kuidas kasutada embedimisi andmete otsimiseks. Samuti õpid, kuidas luua otsingu rakendust, mida õpilased saavad kasutada info kiireks leidmiseks.

Õppetund sisaldab Microsofti [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) YouTube'i kanali videode transkriptsioonide embedimise indeksit. AI Show on YouTube'i kanal, mis õpetab tehisintellekti ja masinõppe kohta. Embedding Index sisaldab embedimisi kõigi YouTube'i transkriptsioonide jaoks kuni 2023. aasta oktoobrini. Kasutad seda indeksit meie ettevõttele otsingu rakenduse loomiseks. Otsingu rakendus tagastab lingi video juurde, kus küsimuse vastus asub. See on suurepärane viis õpilastele vajaliku info kiireks leidmiseks.

Järgmine on näide semantilisest päringust küsimusele „kas saad rstudio-d kasutada Azure ML-iga?“. Vaata YouTube'i URL-i, seal on ajahaldus, mis viib sind kohta videos, kus küsimuse vastus asub.

![Semantiline päring küsimusele “kas saad RStudio-d kasutada Azure ML-iga”](../../../translated_images/et/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Mis on semantiline otsing?

Võid mõelda, mis on semantiline otsing? Semantiline otsing on otsingu meetod, mis kasutab päringus olevate sõnade tähendust ehk semantikat, et tagastada asjakohased tulemused.

Siin on näide semantilisest otsingust. Oletame, et soovite autot osta, võiksite otsida "minu unistuste autot", semantiline otsing mõistab, et te ei `dreaming` autot, vaid otsite oma `ideal` autot. Semantiline otsing mõistab teie kavatsust ja tagastab asjakohased tulemused. Alternatiiviks on `keyword search`, mis otsiks sõna-sõnalt unenägusid autodest ja tagastaks sageli ebaolulisi tulemusi.

## Mis on tekstipõhised manused?

[Tekstipõhised manused](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) on tekstiesituse tehnika, mida kasutatakse [loomuliku keele töötluses](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Tekstipõhised manused on teksti semantilised numbrilised esitlused. Manuseid kasutatakse andmete esindamiseks viisil, mida masin saab hõlpsasti mõista. Tekstipõhiste manuste koostamiseks on palju mudeleid, selles õppetükis keskendume manuste genereerimisele OpenAI manustamismudeli abil.

Siin on näide, kujutage ette, et järgmine tekst on transkriptsioon ühest AI Show YouTube'i kanali episoodist:

```text
Today we are going to learn about Azure Machine Learning.
```

Edastaksime teksti OpenAI Embedding API-le ja see tagastaks järgmise manuse, mis koosneb 1536 numbrist ehk vektorist. Iga vektori number esindab teksti erinevat aspekti. Lühiduse huvides on siin vektori esimesed 10 numbrit.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Kuidas luuakse manuse indeks?

Selle õppetüki manuse indeks loodi mitme Python skripti abil. Leiate skriptid koos juhistega selle õppetüki 'scripts' kaustast faili [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst). Neid skripte ei ole vaja käivitada, et õppetüki lõpetada, kuna manuse indeks on teile juba ette valmistatud.

Skriptid teostavad järgmisi tegevusi:

1. Iga YouTube'i video transkriptsioon [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) esitusloendist laaditakse alla.
2. Kasutades [OpenAI funktsioone](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), püüab skript esimese 3 minuti jooksul transkriptsioonist esineja nime eraldada. Iga video esineja nimi salvestatakse manuse indeksisse nimega `embedding_index_3m.json`.
3. Seejärel jagatakse transkriptsiooni tekst **3-minutilisteks tekstilõikudeks**. Lõigu lõpus on umbes 20 sõna kattuv osa järgmise lõiguga, et tagada lõigu manuse terviklikkus ja pakkuda paremat otsingukonteksti.
4. Iga tekstilõik saadetakse seejärel OpenAI Chat API-le, et kokku võtta tekst umbes 60 sõnaga. Kokkuvõte salvestatakse samuti manuse indeksisse `embedding_index_3m.json`.
5. Lõpuks saadetakse lõigu tekst OpenAI Embedding API-le. Embedding API tagastab 1536 numbrist koosneva vektori, mis esindab lõigu semantilist tähendust. Lõik koos OpenAI manuse vektoriga salvestatakse manuse indeksisse `embedding_index_3m.json`.

### Vektori andmebaasid

Õppetunni lihtsustamiseks salvestatakse sissekastide indeks faili nimega `embedding_index_3m.json` ja laaditakse Pandas DataFrame'i. Kuid tootmiskeskkonnas salvestatakse sissekastide indeks vektorandmebaasi, näiteks [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), et nimetada vaid mõnda.

## Kosinuse sarnasuse mõistmine

Oleme õppinud tekstisisendite kohta, järgmine samm on õppida, kuidas kasutada tekstisisendeid andmete otsimiseks ja eriti leida antud päringule kõige sarnasemad sisendid kosinuse sarnasuse abil.

### Mis on kosinuse sarnasus?

Kosinuse sarnasus on kahe vektori sarnasuse mõõt, seda nimetatakse ka `nearest neighbor search`. Kosinuse sarnasuse otsingu tegemiseks peate kasutama OpenAI Embedding API-d _päringu_ teksti _vektoriseerimiseks_. Seejärel arvutage päringu vektori ja iga vektori vahel Embedding Indeksis _kosinuse sarnasus_. Pidage meeles, et Embedding Indeksis on vektor iga YouTube'i transkriptsiooni tekstitüki jaoks. Lõpuks sorteerige tulemused kosinuse sarnasuse järgi ja tekstiosad, mille kosinuse sarnasus on kõrgeim, on päringuga kõige sarnasemad.

Matemaatilisest vaatenurgast mõõdab kosinuse sarnasus kahe mitmemõõtmelisse ruumi projitseeritud vektori vahelist nurka. See mõõde on kasulik, sest kui kaks dokumenti on euclidese kauguse poolest suurte erinevuste tõttu kaugel, võivad neil siiski olla väiksem nurk ja seega suurem kosinuse sarnasus. Lisateavet kosinuse sarnasuse valemite kohta leiate [Cosine similarity](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Esimese otsingurakenduse loomine

Järgmise sammuna õpime, kuidas luua otsingurakendus, kasutades Embeddings-tehnoloogiat. Otsingurakendus võimaldab õpilastel otsida videot, sisestades küsimuse. Otsingurakendus tagastab nimekirja videotest, mis on küsimusega seotud. Otsingurakendus annab ka lingi video kohta, kus küsimuse vastus asub.

See lahendus ehitati ja testiti Windows 11, macOS ja Ubuntu 22.04 platvormidel, kasutades Python 3.10 või uuemat versiooni. Python’i saab alla laadida aadressilt [python.org](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst).

## Ülesanne – otsingurakenduse loomine õpilastele

Tutvustasime oma idufirmat selle õppetunni alguses. Nüüd on aeg lubada õpilastel ehitada otsingurakendus oma ülesannete jaoks.

Selles ülesandes loote Azure OpenAI teenused, mida kasutatakse otsingu rakenduse loomiseks. Loote järgmised Azure OpenAI teenused. Selle ülesande täitmiseks on vaja Azure tellimust.

### Käivitage Azure Cloud Shell

1. Logige sisse [Azure portaali](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Valige Azure portaali paremas ülanurgas ikoon Cloud Shell.
3. Valige keskkonnatüübiks **Bash**.

#### Looge ressursirühm

> Nende juhiste jaoks kasutame ressursirühma nimega "semantic-video-search" piirkonnas East US.
> Ressursirühma nime saate muuta, kuid kui muudate ressursside asukohta,
> vaadake [mudelite kättesaadavuse tabelit](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Looge Azure OpenAI Service ressurss

Azure Cloud Shellist käivitage järgmine käsklus, et luua Azure OpenAI Servicei ressurss.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Hankige selle rakenduse kasutamiseks lõpp-punkt ja võtmed

Azure Cloud Shellist käivitage järgmised käsud, et saada Azure OpenAI Servicei ressursi lõpp-punkt ja võtmed.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Käivitage OpenAI Embedding mudel

Azure Cloud Shellist käivitage järgmine käsklus, et käivitada OpenAI Embedding mudel.

```shell
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --sku-capacity 100 --sku-name "Standard"
```

## Lahendus

Avage GitHub Codespacesis [lahenduse märkmik](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) ja järgige juhiseid Jupyter märkmikus.

Kui käivitate märkmiku, küsitakse teilt päringut. Sisestusväli näeb välja selline:

![Kasutaja päringu sisestamise väli](../../../translated_images/et/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Suurepärane töö! Jätkake õppimist

Pärast selle õppetüki lõpetamist vaadake meie [Generatiivse tehisintellekti õppimise kollektsiooni](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), et oma generatiivse AI teadmisi edasi arendada!

Minge 9. õppetükki, kus vaatleme, kuidas [ehitada pildigeneratsiooni rakendusi](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->