# Ustvarjanje iskalnih aplikacij

[![Uvod v generativno umetno inteligenco in velike jezikovne modele](../../../translated_images/sl/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Kliknite zgornjo sliko, da si ogledate videoposnetek te lekcije_

Veliki jezikovni modeli niso namenjeni le klepetalnim robotom in ustvarjanju besedil. Z vdelavami lahko ustvarimo tudi iskalne aplikacije. Vdelave so številske predstavitve podatkov, znane tudi kot vektorji, ki jih lahko uporabimo za semantično iskanje po podatkih.

V tej lekciji boste ustvarili iskalno aplikacijo za naše izobraževalno zagonsko podjetje. Naše zagonsko podjetje je neprofitna organizacija, ki učencem v državah v razvoju zagotavlja brezplačno izobraževanje. Imamo veliko YouTubovih videoposnetkov, ki jih učenci lahko uporabijo za učenje o umetni inteligenci. Želimo ustvariti iskalno aplikacijo, ki učencem omogoča iskanje YouTubovega videoposnetka tako, da vnesejo vprašanje.

Učenec bi lahko na primer vnesel »Kaj so Jupyterjevi zvezki?« ali »Kaj je Azure ML?«, iskalna aplikacija pa bi vrnila seznam YouTubovih videoposnetkov, ki so povezani z vprašanjem. Še bolje, vrnila bi povezavo do mesta v videoposnetku, kjer je odgovor na vprašanje.

## Uvod

V tej lekciji bomo obravnavali:

- Semantično iskanje in iskanje po ključnih besedah.
- Kaj so besedilne vdelave.
- Ustvarjanje indeksa besedilnih vdelav.
- Iskanje po indeksu besedilnih vdelav.

## Cilji učenja

Po zaključku te lekcije boste znali:

- Razlikovati med semantičnim iskanjem in iskanjem po ključnih besedah.
- Pojasniti, kaj so besedilne vdelave.
- Ustvariti aplikacijo, ki za iskanje podatkov uporablja vdelave.

## Zakaj ustvariti iskalno aplikacijo?

Z ustvarjanjem iskalne aplikacije boste spoznali, kako z vdelavami iskati po podatkih. Naučili se boste tudi ustvariti iskalno aplikacijo, s katero lahko učenci hitro najdejo informacije.

Lekcija vključuje indeks vdelav prepisov YouTubovega kanala Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) . AI Show je YouTubov kanal, na katerem se učite o umetni inteligenci in strojnem učenju. Indeks vdelav vsebuje vdelave za vsak prepis YouTuba do oktobra 2023. Z indeksom vdelav boste ustvarili iskalno aplikacijo za naše zagonsko podjetje. Iskalna aplikacija vrne povezavo do mesta v videoposnetku, kjer je odgovor na vprašanje. Tako lahko učenci hitro najdejo potrebne informacije.

Spodaj je primer semantične poizvedbe za vprašanje »Ali lahko uporabljate RStudio z Azure ML?«. Oglejte si YouTubov URL; vsebuje časovni žig, ki vas popelje do mesta v videoposnetku, kjer je odgovor na vprašanje.

![Semantična poizvedba za vprašanje »Ali lahko uporabljate RStudio z Azure ML?«](../../../translated_images/sl/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Kaj je semantično iskanje?

Morda se zdaj sprašujete, kaj je semantično iskanje. Semantično iskanje je tehnika iskanja, ki za prikaz ustreznih rezultatov upošteva semantiko oziroma pomen besed v poizvedbi.

Tukaj je primer semantičnega iskanja. Recimo, da želite kupiti avto. Morda bi iskali »moj sanjski avto«; semantično iskanje razume, da ne iščete `dreaming` avtomobila, temveč želite kupiti svoj `ideal` avto. Semantično iskanje razume vaš namen in vrne ustrezne rezultate. Druga možnost je `keyword search` ki bi dobesedno iskalo sanje o avtomobilih in pogosto vrnilo neustrezne rezultate.

## Kaj so besedilne vdelave?

[Besedilne vdelave](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) so tehnika predstavitve besedila, ki se uporablja pri [obdelavi naravnega jezika](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Besedilne vdelave so semantične številske predstavitve besedila. Uporabljajo se za predstavitev podatkov na način, ki ga stroj zlahka razume. Za ustvarjanje besedilnih vdelav je na voljo veliko modelov; v tej lekciji se bomo osredotočili na ustvarjanje vdelav z vdelavnim modelom OpenAI.

Predstavljajte si, da je naslednje besedilo del prepisa ene od epizod na YouTubovem kanalu AI Show:

```text
Today we are going to learn about Azure Machine Learning.
```

Besedilo bi posredovali API-ju OpenAI Embedding, ki bi vrnil naslednjo vdelavo, sestavljeno iz 1536 števil, oziroma vektor. Vsako število v vektorju predstavlja drug vidik besedila. Zaradi jedrnatosti je tukaj prikazanih prvih 10 števil v vektorju.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Kako je ustvarjen indeks vdelav?

Indeks vdelav za to lekcijo je bil ustvarjen z nizom skript Python. Skripte in navodila najdete v datoteki [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) v mapi 'scripts` za to lekcijo. Za dokončanje lekcije vam teh skriptov ni treba zagnati, saj je indeks vdelav že pripravljen.

Skripti izvajajo naslednje postopke:

1. Prenese se prepis vsakega YouTubovega videoposnetka s seznama predvajanja [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) .
2. Z uporabo [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst)se poskusi iz prvih 3 minut prepisa YouTubovega videoposnetka pridobiti ime govorca. Ime govorca za vsak videoposnetek se shrani v indeks vdelav z imenom `embedding_index_3m.json`.
3. Besedilo prepisa se nato razdeli na **3-minutne besedilne odseke**. . Odsek vključuje približno 20 besed, ki se prekrivajo z naslednjim odsekom, da se vdelava odseka ne bi prekinila in da bi bilo na voljo več konteksta za iskanje.
4. Vsak besedilni odsek se nato posreduje API-ju OpenAI Chat, ki besedilo povzame v 60 besedah. Povzetek se prav tako shrani v indeks vdelav. `embedding_index_3m.json`.
5. Nazadnje se besedilo odseka posreduje API-ju OpenAI Embedding. API Embedding vrne vektor s 1536 števili, ki predstavljajo semantični pomen odseka. Odsek in vektor vdelave OpenAI se shranita v indeks vdelav. `embedding_index_3m.json`.

### Vektorske podatkovne zbirke

Zaradi enostavnosti je indeks vdelav shranjen v datoteki JSON z imenom `embedding_index_3m.json` in naložen v Pandasov DataFrame. V produkcijskem okolju pa bi bil indeks vdelav shranjen v vektorski podatkovni zbirki, kot je [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), če naštejemo le nekatere.

## Razumevanje kosinusne podobnosti

Spoznali smo besedilne vdelave; naslednji korak je, da se naučimo, kako jih uporabiti za iskanje po podatkih, predvsem pa za iskanje vdelav, ki so najbolj podobne dani poizvedbi, s pomočjo kosinusne podobnosti.

### Kaj je kosinusna podobnost?

Kosinusna podobnost je merilo podobnosti med dvema vektorjema; slišali boste tudi izraz `nearest neighbor search`. Za iskanje po kosinusni podobnosti morate _pretvoriti v vektor_ za _poizvedbo_ besedilo z API-jem OpenAI Embedding. Nato izračunajte _kosinusno podobnost_ med vektorjem poizvedbe in vsakim vektorjem v indeksu vdelav. Ne pozabite, da indeks vdelav vsebuje vektor za vsak besedilni odsek prepisa YouTuba. Na koncu rezultate razvrstite po kosinusni podobnosti; besedilni odseki z največjo kosinusno podobnostjo so najbolj podobni poizvedbi.

Z matematičnega vidika kosinusna podobnost meri kosinus kota med dvema vektorjema, projiciranima v večdimenzionalni prostor. Ta mera je uporabna, saj imata lahko dva dokumenta zaradi velikosti manjši kot med seboj in s tem večjo kosinusno podobnost, tudi če sta po evklidski razdalji daleč narazen. Več informacij o enačbah za kosinusno podobnost najdete tukaj: [Kosinusna podobnost](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Ustvarite svojo prvo iskalno aplikacijo

Nato se bomo naučili ustvariti iskalno aplikacijo z uporabo vdelav. Učenci bodo lahko poiskali videoposnetek tako, da vnesejo vprašanje. Aplikacija bo vrnila seznam videoposnetkov, ki so povezani z vprašanjem. Vrnila bo tudi povezavo do mesta v videoposnetku, kjer je odgovor na vprašanje.

Za to rešitev uporabite Python 3.12 ali novejšo različico; za novo okolje priporočamo Python 3.14.11. Upoštevajte [navodila za lokalno nastavitev](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) za Windows, macOS ali Linux ter namestite zahteve za to lekcijo v ločeno okolje.

## Naloga – ustvarjanje iskalne aplikacije za učence

Na začetku te lekcije smo predstavili naše zagonsko podjetje. Zdaj je čas, da učencem omogočimo ustvariti iskalno aplikacijo za svoje ocenjevanje.

V tej nalogi boste ustvarili storitve Azure OpenAI, ki bodo uporabljene za izdelavo iskalne aplikacije. Ustvarili boste naslednje storitve Azure OpenAI. Za dokončanje te naloge potrebujete naročnino na Azure.

### Zaženite Azure Cloud Shell

1. Prijavite se v [portal Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. V zgornjem desnem kotu portala Azure izberite ikono Cloud Shell.
3. Izberite **Bash** kot vrsto okolja.

#### Ustvarite skupino virov

> V teh navodilih uporabljamo skupino virov z imenom »semantic-video-search« v regiji East US.
> Ime skupine virov lahko spremenite, vendar pri spreminjanju lokacije virov
> preverite [tabelo razpoložljivosti modelov](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Ustvarite vir Azure OpenAI Service

V storitvi Azure Cloud Shell zaženite naslednji ukaz, da ustvarite vir Azure OpenAI Service.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Pridobite končno točko in ključe za uporabo v tej aplikaciji

V storitvi Azure Cloud Shell zaženite naslednje ukaze, da pridobite končno točko in ključe za vir Azure OpenAI Service.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Namestite model OpenAI Embedding

V storitvi Azure Cloud Shell zaženite naslednji ukaz, da namestite model OpenAI Embedding.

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

## Rešitev

Odprite [zvezek z rešitvijo](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) v GitHub Codespaces in upoštevajte navodila v Jupyterjevem zvezku.

Ko zaženete zvezek, boste pozvani, da vnesete poizvedbo. Vnosno polje bo videti takole:

![Vnosno polje, v katerega uporabnik vnese poizvedbo](../../../translated_images/sl/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Odlično opravljeno! Nadaljujte z učenjem

Po zaključku te lekcije si oglejte našo zbirko [Gradiva za učenje generativne umetne inteligence](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še poglobite svoje znanje o generativni umetni inteligenci!

Nadaljujte z 9. lekcijo, v kateri bomo obravnavali, kako [ustvarjati aplikacije za generiranje slik](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->