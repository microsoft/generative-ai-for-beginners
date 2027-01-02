# Otsingurakenduse loomine

[![Sissejuhatus generatiivsesse tehisintellekti ja suurtesse keelemudelitesse](../../../translated_images/et/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Selle õppetunni video vaatamiseks klõpsake ülaloleval pildil_

Suurte keelemudelite võimalused ei piirdu vestlusrobotite ja teksti genereerimisega. Vektorrepresentatsioonide abil saab luua ka otsingurakendusi. Vektorrepresentatsioonid ehk vektorid on andmete arvulised esitused, mida saab kasutada andmete semantiliseks otsinguks.

Selles õppetunnis loote meie haridusvaldkonna iduettevõttele otsingurakenduse. Meie iduettevõte on mittetulundusühing, mis pakub arengumaade õpilastele tasuta haridust. Meil on suur hulk YouTube'i videoid, mille abil õpilased saavad tehisintellekti kohta õppida. Soovime luua otsingurakenduse, mis võimaldab õpilastel YouTube'i videoid küsimusi sisestades otsida.

Näiteks võib õpilane sisestada „Mis on Jupyteri märkmikud?” või „Mis on Azure ML?” ning otsingurakendus tagastab küsimusega seotud YouTube'i videote loendi. Veelgi parem – otsingurakendus viib lingi kaudu videos selle kohani, kus küsimusele vastatakse.

## Sissejuhatus

Selles õppetunnis käsitleme järgmist:

- Semantiline ja märksõnaotsing.
- Mis on teksti vektorrepresentatsioonid?
- Teksti vektorrepresentatsioonide indeksi loomine.
- Teksti vektorrepresentatsioonide indeksist otsimine.

## Õpieesmärgid

Pärast selle õppetunni läbimist oskate:

- eristada semantilist otsingut märksõnaotsingust.
- selgitada, mis on teksti vektorrepresentatsioonid.
- luua rakenduse, mis kasutab andmete otsimiseks vektorrepresentatsioone.

## Miks luua otsingurakendus?

Otsingurakenduse loomine aitab teil mõista, kuidas kasutada vektorrepresentatsioone andmete otsimiseks. Samuti õpite looma otsingurakendust, mille abil õpilased leiavad teavet kiiresti.

Õppetund sisaldab Microsofti YouTube'i kanalil [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) avaldatud videote transkriptide vektorindeksit. AI Show on YouTube'i kanal, kus õpetatakse tehisintellekti ja masinõppe kohta. Vektorindeks sisaldab iga YouTube'i video transkripti vektorrepresentatsioone kuni 2023. aasta oktoobrini. Kasutate vektorindeksit meie iduettevõtte otsingurakenduse loomiseks. Otsingurakendus tagastab lingi videos selle kohani, kus küsimusele vastatakse. Nii leiavad õpilased vajaliku teabe kiiresti.

Järgmine on semantilise päringu näide küsimusele „kas Azure ML-iga saab kasutada rstudiosid?”. Vaadake YouTube'i URL-i: näete, et see sisaldab ajatemplit, mis viib videos kohani, kus küsimusele vastatakse.

![Semantiline päring küsimusele „kas Azure ML-iga saab kasutada rstudiosid?”](../../../translated_images/et/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Mis on semantiline otsing?

Võib-olla mõtlete nüüd, mis on semantiline otsing. Semantiline otsing on otsingumeetod, mis kasutab asjakohaste tulemuste leidmiseks päringus olevate sõnade semantikat ehk tähendust.

Siin on semantilise otsingu näide. Oletame, et soovite autot osta. Võite otsida fraasi „minu unistuste auto” järgi. Semantiline otsing mõistab, et te ei otsi `dreaming` autoga seotud teavet, vaid soovite osta oma `ideal` autot. Semantiline otsing mõistab teie kavatsust ja tagastab asjakohased tulemused. Alternatiiviks on `keyword search` märksõnaotsing, mis otsiks sõna-sõnalt autodega seotud unenägusid ja tagastaks sageli ebaolulisi tulemusi.

## Mis on teksti vektorrepresentatsioonid?

[Teksti vektorrepresentatsioonid](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) on teksti esitamise meetod, mida kasutatakse [loomuliku keele töötluses](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Teksti vektorrepresentatsioonid on teksti semantilised arvulised esitused. Nende abil esitatakse andmeid masinale hõlpsasti arusaadaval kujul. Teksti vektorrepresentatsioonide loomiseks on palju mudeleid; selles õppetunnis keskendume vektorite loomisele OpenAI vektorrepresentatsioonide mudeliga.

Siin on näide. Kujutage ette, et järgmine tekst pärineb ühest AI Show YouTube'i kanali episoodi transkriptist:

```text
Today we are going to learn about Azure Machine Learning.
```

Edastaksime teksti OpenAI vektorrepresentatsioonide API-le ja see tagastaks järgmise vektorrepresentatsiooni, mis koosneb 1536 arvust ehk vektorist. Iga arv vektoris esindab teksti eri aspekti. Lühiduse huvides on siin toodud vektori esimesed 10 arvu.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Kuidas vektorindeks luuakse?

Selle õppetunni vektorindeks loodi Pythoni skriptide abil. Skriptid ja juhised leiate [README-failist](./scripts/README.md?WT.mc_id=academic-105485-koreyst) selle õppetunni kaustast „scripts` ”. Õppetunni läbimiseks pole vaja neid skripte käivitada, sest vektorindeks on teile ette antud.

Skriptid teevad järgmist:

1. Iga YouTube'i video transkript [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) esitusloendis laaditakse alla.
2. Kasutades [OpenAI funktsioone](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), püütakse YouTube'i transkripti esimese kolme minuti põhjal kõneleja nimi tuvastada. Iga video kõneleja nimi salvestatakse vektorindeksisse nimega `embedding_index_3m.json`.
3. Seejärel jaotatakse transkripti tekst lõikudeks, mis on **kolmeminutilised tekstiosad**. Iga osa sisaldab järgmisest osast umbes 20 kattuvat sõna, et osa vektorrepresentatsioon ei katkeks ning otsingu kontekst oleks parem.
4. Seejärel saadetakse iga tekstiosa OpenAI vestlus-API-le, et võtta tekst kokku 60 sõnaga. Kokkuvõte salvestatakse samuti vektorindeksisse `embedding_index_3m.json`.
5. Lõpuks saadetakse osa tekst OpenAI vektorrepresentatsioonide API-le. API tagastab 1536 arvust koosneva vektori, mis esitab selle osa semantilist tähendust. Osa koos OpenAI vektoriga salvestatakse vektorindeksisse `embedding_index_3m.json`.

### Vektorandmebaasid

Lihtsuse huvides salvestatakse vektorindeks JSON-faili nimega `embedding_index_3m.json` ja laaditakse Pandase DataFrame'i. Tootmiskeskkonnas salvestataks vektorindeks aga vektorandmebaasi, näiteks [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst)ja veel mitmesse teise.

## Kosinus-sarnasuse mõistmine

Oleme õppinud tundma teksti vektorrepresentatsioone. Järgmise sammuna õpime, kuidas neid andmete otsimiseks kasutada, eelkõige seda, kuidas leida etteantud päringule kõige sarnasemad vektorrepresentatsioonid kosinus-sarnasuse abil.

### Mis on kosinus-sarnasus?

Kosinus-sarnasus mõõdab kahe vektori sarnasust; seda nimetatakse ka `nearest neighbor search`. Kosinus-sarnasuse alusel otsimiseks tuleb _vektoriseerida_ OpenAI vektorrepresentatsioonide API abil _päringu_ tekst. Seejärel arvutage _kosinus-sarnasus_ päringuvektori ja vektorindeksi iga vektori vahel. Pidage meeles, et vektorindeksis on vektor iga YouTube'i transkripti tekstiosa kohta. Lõpuks sortige tulemused kosinus-sarnasuse järgi: kõige suurema kosinus-sarnasusega tekstiosad on päringule kõige sarnasemad.

Matemaatilisest vaatenurgast mõõdab kosinus-sarnasus mitmemõõtmelises ruumis projitseeritud kahe vektori vahelise nurga koosinust. See mõõdik on kasulik, sest kaks dokumenti võivad eukleidilise kauguse järgi olla suuruse tõttu teineteisest kaugel, kuid nendevaheline nurk võib siiski olla väike ja seega kosinus-sarnasus suurem. Lisateavet kosinus-sarnasuse valemite kohta leiate teemast [Kosinus-sarnasus](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Oma esimese otsingurakenduse loomine

Järgmisena õpime vektorrepresentatsioonide abil otsingurakendust looma. Rakendus võimaldab õpilastel videoid küsimusi sisestades otsida. Otsingurakendus tagastab küsimusega seotud videote loendi ning lingi videos selle kohani, kus küsimusele vastatakse.

Kasutage selle lahenduse jaoks Python 3.12 või uuemat versiooni; uue keskkonna jaoks soovitame Python 3.14.11. Järgige [kohaliku häälestamise juhendit](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) Windowsis, macOS-is või Linuxis ning installige selle õppetunni sõltuvused eraldi keskkonda.

## Ülesanne – õpilastele otsingurakenduse loomine

Tutvustasime selle õppetunni alguses oma iduettevõtet. Nüüd on aeg aidata õpilastel luua hindamistööde jaoks otsingurakendus.

Selles ülesandes loote Azure OpenAI teenused, mida otsingurakenduse ehitamiseks kasutatakse. Loote järgmised Azure OpenAI teenused. Ülesande täitmiseks on vaja Azure'i tellimust.

### Azure Cloud Shelli käivitamine

1. Logige sisse [Azure'i portaali](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Valige Azure'i portaali paremas ülanurgas Cloud Shelli ikoon.
3. Valige keskkonna tüübiks **Bash** .

#### Ressursirühma loomine

> Nendes juhistes kasutame USA idaosa piirkonnas ressursirühma nimega „semantic-video-search”.
> Võite ressursirühma nime muuta, kuid ressursside asukoha muutmisel
> kontrollige [mudelite saadavuse tabelit](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Azure OpenAI teenuse ressursi loomine

Käivitage Azure Cloud Shellis järgmine käsk Azure OpenAI teenuse ressursi loomiseks.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Selle rakenduse jaoks lõpp-punkti ja võtmete hankimine

Käivitage Azure Cloud Shellis järgmised käsud, et hankida Azure OpenAI teenuse ressursi lõpp-punkt ja võtmed.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### OpenAI vektorrepresentatsioonide mudeli juurutamine

Käivitage Azure Cloud Shellis järgmine käsk OpenAI vektorrepresentatsioonide mudeli juurutamiseks.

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

Avage [lahenduse märkmik](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) GitHub Codespacesis ja järgige Jupyteri märkmikus olevaid juhiseid.

Märkmiku käivitamisel palutakse teil päring sisestada. Sisestuskast näeb välja selline:

![Sisestuskast, kuhu kasutaja saab päringu sisestada](../../../translated_images/et/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Tubli töö! Jätkake õppimist

Pärast selle õppetunni läbimist vaadake meie [generatiivse tehisintellekti õppekogumikku](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) et oma teadmisi generatiivsest tehisintellektist veelgi täiendada!

Järgmisena tutvuge 9. õppetunniga, kus vaatame, kuidas [luua piltide genereerimise rakendusi](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->