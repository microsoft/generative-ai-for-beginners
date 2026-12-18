# Otsingurakenduste loomine

[![Sissejuhatus generatiivsesse tehisintellekti ja suurtesse keelemudelitesse](../../../translated_images/et/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Selle õppetunni video vaatamiseks klõpsake ülaloleval pildil_

Suured keelemudelid ei piirdu vestlusrobotite ja teksti genereerimisega. Manustatud vektorite abil saab luua ka otsingurakendusi. Manustatud vektorid on andmete arvulised esitused ehk vektorid, mida saab kasutada andmete semantiliseks otsinguks.

Selles õppetunnis loote otsingurakenduse meie haridusvaldkonna idufirmale. Meie idufirma on mittetulundusühing, mis pakub arengumaade õpilastele tasuta haridust. Meil on suur hulk YouTube’i videoid, mille abil saavad õpilased tehisintellekti kohta õppida. Soovime luua otsingurakenduse, mis võimaldab õpilastel YouTube’i videot küsimuse sisestamise abil otsida.

Näiteks võib õpilane sisestada „Mis on Jupyteri märkmikud?” või „Mis on Azure ML?” ning otsingurakendus tagastab küsimusega seotud YouTube’i videote loendi. Veelgi parem: otsingurakendus tagastab lingi videos olevale kohale, kus asub vastus küsimusele.

## Sissejuhatus

Selles õppetunnis käsitleme järgmist:

- Semantiline otsing ja märksõnaotsing.
- Mis on tekstivektorid.
- Tekstivektorite indeksi loomine.
- Tekstivektorite indeksist otsimine.

## Õpieesmärgid

Pärast selle õppetunni läbimist oskate:

- Teha vahet semantilisel otsingul ja märksõnaotsingul.
- Selgitada, mis on tekstivektorid.
- Luua andmete otsimiseks manustatud vektoreid kasutava rakenduse.

## Miks luua otsingurakendus?

Otsingurakenduse loomine aitab teil mõista, kuidas kasutada manustatud vektoreid andmete otsimiseks. Samuti õpite looma otsingurakendust, mille abil õpilased saavad teavet kiiresti leida.

Õppetund sisaldab Microsofti [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) YouTube’i kanali videote transkriptsioonide vektorindeksit. AI Show on YouTube’i kanal, kus õpetatakse tehisintellekti ja masinõpet. Vektorindeks sisaldab kõigi YouTube’i transkriptsioonide vektoreid kuni 2023. aasta oktoobrini. Kasutate vektorindeksit meie idufirmale otsingurakenduse loomiseks. Otsingurakendus tagastab lingi videos olevale kohale, kus asub vastus küsimusele. See on suurepärane viis aidata õpilastel vajalikku teavet kiiresti leida.

Järgmine näide kujutab semantilist päringut küsimusele „Kas Azure ML-iga saab kasutada RStudiosid?”. Vaadake YouTube’i URL-i: näete, et see sisaldab ajatemplit, mis viib videos olevale kohale, kus asub vastus küsimusele.

![Semantiline päring küsimusele „Kas Azure ML-iga saab kasutada RStudiosid?”](../../../translated_images/et/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Mis on semantiline otsing?

Võib-olla mõtlete nüüd, mis on semantiline otsing. Semantiline otsing on otsingutehnika, mis kasutab asjakohaste tulemuste tagastamiseks päringus olevate sõnade semantikat ehk tähendust.

Siin on semantilise otsingu näide. Oletame, et soovite autot osta. Võiksite otsida fraasi „minu unistuste auto”; semantiline otsing mõistab, et te ei `dreaming` otsi autot, vaid soovite osta oma `ideal` autot. Semantiline otsing mõistab teie kavatsust ja tagastab asjakohased tulemused. Alternatiiv on `keyword search` mis otsiks sõna-sõnalt autodega seotud unenägusid ja tagastaks sageli ebaolulisi tulemusi.

## Mis on tekstivektorid?

[Tekstivektorid](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) on teksti esitamise tehnika, mida kasutatakse [loomuliku keele töötlemises](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Tekstivektorid on teksti semantilised arvulised esitused. Vektoreid kasutatakse andmete esitamiseks viisil, millest masinal on lihtne aru saada. Tekstivektorite loomiseks on palju mudeleid; selles õppetunnis keskendume vektorite genereerimisele OpenAI Embedding Modeli abil.

Näiteks kujutage ette, et järgmine tekst on pärit ühe AI Show YouTube’i kanali saate transkriptsioonist:

```text
Today we are going to learn about Azure Machine Learning.
```

Edastaksime teksti OpenAI Embedding API-le, mis tagastaks järgmise manustatud vektori, mis koosneb 1536 arvust ehk vektorist. Vektori iga arv esindab teksti eri aspekti. Lühiduse huvides on siin vektori esimesed 10 arvu.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Kuidas vektorindeks luuakse?

Selle õppetunni vektorindeks loodi mitme Pythoni skripti abil. Skriptid ja juhised leiate [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) failist kaustas „scripts` selle õppetunni jaoks. Õppetunni läbimiseks pole vaja neid skripte käivitada, sest vektorindeks on teile juba ette antud.

Skriptid teevad järgmist:

1. Iga YouTube’i video transkriptsioon [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) esitusloendist laaditakse alla.
2. Kasutades [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst)proovitakse YouTube’i transkriptsiooni esimese kolme minuti põhjal esineja nimi tuvastada. Iga video esineja nimi salvestatakse vektorindeksisse, mille nimi on `embedding_index_3m.json`.
3. Seejärel jagatakse transkriptsiooni tekst osadeks, mis on **3-minutilised tekstilõigud**. Lõik sisaldab umbes 20 sõna järgmisest lõigust, et lõigu vektor ei katkeks ning otsingu kontekst oleks parem.
4. Seejärel edastatakse iga tekstilõik OpenAI Chat API-le, mis võtab teksti kokku 60 sõnaga. Kokkuvõte salvestatakse samuti vektorindeksisse `embedding_index_3m.json`.
5. Lõpuks edastatakse lõigu tekst OpenAI Embedding API-le. Embedding API tagastab 1536 arvust koosneva vektori, mis esitab lõigu semantilist tähendust. Lõik koos OpenAI manustatud vektoriga salvestatakse vektorindeksisse `embedding_index_3m.json`.

### Vektorandmebaasid

Õppetunni lihtsuse huvides salvestatakse vektorindeks JSON-faili nimega `embedding_index_3m.json` ja laaditakse Pandas DataFrame’i. Tootmiskeskkonnas salvestataks vektorindeks aga vektorandmebaasi, näiteks [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), kui nimetada vaid mõnda.

## Koosinussarnasuse mõistmine

Oleme õppinud tekstivektorite kohta; järgmise sammuna õpime tekstivektoreid andmete otsimiseks kasutama ja eelkõige leidma koosinussarnasuse abil päringule kõige sarnasemad vektorid.

### Mis on koosinussarnasus?

Koosinussarnasus mõõdab kahe vektori sarnasust; selle kohta kasutatakse ka nimetust `nearest neighbor search`. Koosinussarnasuse põhjal otsimiseks tuleb _vektoriks teisendada_ oma _päringu_ tekst OpenAI Embedding API abil. Seejärel arvutada _koosinussarnasus_ päringuvektori ja vektorindeksi iga vektori vahel. Tuletage meelde, et vektorindeks sisaldab iga YouTube’i transkriptsiooni tekstilõigu kohta üht vektorit. Lõpuks järjestage tulemused koosinussarnasuse järgi: kõige suurema koosinussarnasusega tekstilõigud on päringuga kõige sarnasemad.

Matemaatilisest vaatenurgast mõõdab koosinussarnasus mitmemõõtmelises ruumis projitseeritud kahe vektori vahelise nurga koosinust. See mõõt on kasulik, sest kaks dokumenti võivad suuruse tõttu olla eukleidilise kauguse järgi teineteisest kaugel, kuid nendevaheline nurk võib siiski olla väiksem ja seega koosinussarnasus suurem. Lisateavet koosinussarnasuse valemite kohta leiate siit: [Koosinussarnasus](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Esimese otsingurakenduse loomine

Järgmisena õpime looma manustatud vektoreid kasutavat otsingurakendust. Otsingurakendus võimaldab õpilastel videot küsimuse sisestamise abil otsida. Rakendus tagastab küsimusega seotud videote loendi ning lingi videos olevale kohale, kus asub vastus küsimusele.

Kasutage selle lahenduse jaoks Python 3.12 või uuemat versiooni; uue keskkonna puhul soovitame Python 3.14.11. Järgige [kohaliku seadistamise juhendit](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) Windowsis, macOS-is või Linuxis ning installige selle õppetunni nõuded eraldi keskkonda.

## Ülesanne – õpilastele otsingurakenduse loomine

Tutvustasime selle õppetunni alguses oma idufirmat. Nüüd on aeg võimaldada õpilastel oma hindamiste jaoks otsingurakendus luua.

Selles ülesandes loote otsingurakenduse jaoks vajalikud Azure OpenAI teenused. Loote järgmised Azure OpenAI teenused. Ülesande täitmiseks vajate Azure’i tellimust.

### Azure Cloud Shelli käivitamine

1. Logige sisse [Azure’i portaali](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Valige Azure’i portaali paremas ülanurgas Cloud Shelli ikoon.
3. Valige keskkonna tüübiks **Bash** .

#### Ressursirühma loomine

> Nendes juhistes kasutame USA idaosa asukohas ressursirühma nimega „semantic-video-search”.
> Võite ressursirühma nime muuta, kuid ressursside asukoha muutmisel
> kontrollige [mudelite saadavuse tabelit](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Azure OpenAI Service’i ressursi loomine

Käivitage Azure Cloud Shellis järgmine käsk, et luua Azure OpenAI Service’i ressurss.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Rakenduses kasutamiseks lõpp-punkti ja võtmete hankimine

Käivitage Azure Cloud Shellis järgmised käsud, et hankida Azure OpenAI Service’i ressursi lõpp-punkt ja võtmed.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### OpenAI manustatud vektorite mudeli juurutamine

Käivitage Azure Cloud Shellis järgmine käsk, et juurutada OpenAI manustatud vektorite mudel.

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

Märkmiku käivitamisel palutakse teil sisestada päring. Sisestuskast näeb välja selline:

![Kasutaja päringu sisestuskast](../../../translated_images/et/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Tubli töö! Jätka õppimist

Pärast selle õppetunni läbimist vaadake meie [generatiivse tehisintellekti õppematerjalide kogu](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ja jätkake oma teadmiste täiendamist generatiivse tehisintellekti vallas!

Jätkake 9. õppetunniga, kus vaatame, kuidas [luua piltide genereerimise rakendusi](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->