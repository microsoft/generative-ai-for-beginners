# Izdelava iskalnih aplikacij

[![Uvod v generativno umetno inteligenco in velike jezikovne modele](../../../translated_images/sl/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Kliknite zgornjo sliko za ogled videoposnetka te lekcije_

Veliki jezikovni modeli niso uporabni samo za klepetalne robote in ustvarjanje besedil. Z uporabo vdelav je mogoče izdelati tudi iskalne aplikacije. Vdelave so številske predstavitve podatkov, znane tudi kot vektorji, in jih je mogoče uporabiti za semantično iskanje po podatkih.

V tej lekciji boste izdelali iskalno aplikacijo za naše izobraževalno zagonsko podjetje. Naše zagonsko podjetje je neprofitna organizacija, ki učencem v državah v razvoju zagotavlja brezplačno izobraževanje. Naše zagonsko podjetje ima veliko videoposnetkov na YouTubu, s katerimi se učenci lahko učijo o umetni inteligenci. Želi izdelati iskalno aplikacijo, ki učencem omogoča iskanje videoposnetka v YouTubu tako, da vnesejo vprašanje.

Učenec bi lahko na primer vnesel »Kaj so zvezki Jupyter?« ali »Kaj je Azure ML?«, iskalna aplikacija pa bi vrnila seznam videoposnetkov v YouTubu, ki so povezani z vprašanjem. Še bolje, vrnila bi povezavo do mesta v videoposnetku, kjer je odgovor na vprašanje.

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

## Zakaj izdelati iskalno aplikacijo?

Z izdelavo iskalne aplikacije boste razumeli, kako z vdelavami iskati po podatkih. Naučili se boste tudi izdelati iskalno aplikacijo, ki jo bodo učenci lahko uporabljali za hitro iskanje informacij.

Lekcija vključuje indeks vdelav s prepisi videoposnetkov v YouTubu s kanala Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) na YouTubu. AI Show je kanal v YouTubu, ki vas uči o umetni inteligenci in strojnem učenju. Indeks vdelav vsebuje vdelave za vsak prepis videoposnetkov v YouTubu do oktobra 2023. Z indeksom vdelav boste izdelali iskalno aplikacijo za naše zagonsko podjetje. Iskalna aplikacija vrne povezavo do mesta v videoposnetku, kjer je odgovor na vprašanje. Tako lahko učenci hitro najdejo potrebne informacije.

Spodaj je primer semantične poizvedbe za vprašanje »Ali lahko uporabljate RStudio z Azure ML?«. Oglejte si URL YouTuba: videli boste, da vsebuje časovni žig, ki vas popelje do mesta v videoposnetku, kjer je odgovor na vprašanje.

![Semantična poizvedba za vprašanje »Ali lahko uporabljate RStudio z Azure ML?«](../../../translated_images/sl/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Kaj je semantično iskanje?

Morda se zdaj sprašujete, kaj je semantično iskanje. Semantično iskanje je tehnika iskanja, ki za prikaz ustreznih rezultatov uporablja semantiko oziroma pomen besed v poizvedbi.

Tukaj je primer semantičnega iskanja. Recimo, da želite kupiti avtomobil. Morda bi iskali »moj sanjski avtomobil«; semantično iskanje razume, da ne iščete `dreaming` o avtomobilu, temveč želite kupiti svoj `ideal` avtomobil. Semantično iskanje razume vaš namen in prikaže ustrezne rezultate. Druga možnost je `keyword search` ki bi dobesedno iskala sanje o avtomobilih in pogosto prikazala neustrezne rezultate.

## Kaj so besedilne vdelave?

[Besedilne vdelave](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) so tehnika predstavitve besedila, ki se uporablja pri [obdelavi naravnega jezika](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Besedilne vdelave so semantične številske predstavitve besedila. Z njimi podatke predstavimo tako, da jih stroj zlahka razume. Obstaja veliko modelov za ustvarjanje besedilnih vdelav; v tej lekciji se bomo osredotočili na ustvarjanje vdelav z modelom za vdelave OpenAI.

Na primer, predstavljajte si, da je naslednje besedilo del prepisa ene od epizod kanala AI Show na YouTubu:

```text
Today we are going to learn about Azure Machine Learning.
```

Besedilo bi posredovali v API za vdelave OpenAI, ki bi vrnil naslednjo vdelavo, sestavljeno iz 1536 števil, imenovano tudi vektor. Vsako število v vektorju predstavlja drug vidik besedila. Zaradi jedrnatosti je tukaj prikazanih prvih 10 števil v vektorju.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Kako je ustvarjen indeks vdelav?

Indeks vdelav za to lekcijo je bil ustvarjen z nizom skriptov Python. Skripte in navodila najdete v datoteki [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) v mapi »scripts` za to lekcijo. Za dokončanje lekcije vam teh skriptov ni treba zagnati, saj je indeks vdelav že na voljo.

Skripti izvajajo naslednje postopke:

1. Prenese se prepis vsakega videoposnetka v YouTubu na seznamu predvajanja [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) .
2. Z uporabo [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst)se poskuša iz prvih treh minut prepisa videoposnetka v YouTubu izluščiti ime govorca. Ime govorca za vsak videoposnetek se shrani v indeks vdelav z imenom `embedding_index_3m.json`.
3. Besedilo prepisa se nato razdeli na **3-minutne besedilne odseke**. . Odsek vključuje približno 20 besed, ki se prekrivajo z naslednjim odsekom, da se vdelava odseka ne bi prekinila in da bi bilo na voljo več konteksta za iskanje.
4. Vsak besedilni odsek se nato posreduje v API za klepet OpenAI, ki besedilo povzame v 60 besedah. Povzetek se prav tako shrani v indeks vdelav. `embedding_index_3m.json`.
5. Na koncu se besedilo odseka posreduje v API za vdelave OpenAI. API vrne vektor s 1536 števili, ki predstavljajo semantični pomen odseka. Odsek in vektor vdelave OpenAI se shranita v indeks vdelav. `embedding_index_3m.json`.

### Vektorske zbirke podatkov

Za poenostavitev lekcije je indeks vdelav shranjen v datoteki JSON z imenom `embedding_index_3m.json` in naložen v podatkovni okvir Pandas. V produkcijskem okolju pa bi bil indeks vdelav shranjen v vektorski zbirki podatkov, kot so [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), če jih naštejemo le nekaj.

## Razumevanje kosinusne podobnosti

Spoznali smo besedilne vdelave; naslednji korak je, da se naučimo, kako z njimi iskati po podatkih, zlasti pa, kako s kosinusno podobnostjo poiskati vdelave, ki so najbolj podobne dani poizvedbi.

### Kaj je kosinusna podobnost?

Kosinusna podobnost je merilo podobnosti med dvema vektorjema; slišali boste tudi izraz `nearest neighbor search`. Za iskanje s kosinusno podobnostjo morate _za_ poizvedbo _besedilo vektorizirati z uporabo API-ja za vdelave OpenAI. Nato izračunajte_ kosinusno podobnost _med vektorjem poizvedbe in vsakim vektorjem v indeksu vdelav. Ne pozabite, da indeks vdelav vsebuje vektor za vsak besedilni odsek prepisa videoposnetka v YouTubu. Na koncu razvrstite rezultate po kosinusni podobnosti; besedilni odseki z največjo kosinusno podobnostjo so najbolj podobni poizvedbi._ Z matematičnega vidika kosinusna podobnost meri kosinus kota med dvema vektorjema, projiciranima v večdimenzionalnem prostoru. Ta mera je uporabna, ker sta lahko dokumenta zaradi velikosti zelo oddaljena po evklidski razdalji, vendar je kot med njima še vedno manjši in je zato kosinusna podobnost večja. Več informacij o enačbah za kosinusno podobnost najdete tukaj:

Kosinusna podobnost [.](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Izdelava prve iskalne aplikacije

Nato se bomo naučili izdelati iskalno aplikacijo z uporabo vdelav. Učenci bodo lahko z aplikacijo iskali videoposnetke tako, da vnesejo vprašanje. Aplikacija bo vrnila seznam videoposnetkov, ki so povezani z vprašanjem. Vrnila bo tudi povezavo do mesta v videoposnetku, kjer je odgovor na vprašanje.

Za to rešitev uporabite Python 3.12 ali novejšo različico; za novo okolje priporočamo Python 3.14.11. Upoštevajte [navodila za lokalno nastavitev](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) v sistemu Windows, macOS ali Linux in v ločenem okolju namestite zahteve za to lekcijo.

## Naloga – izdelava iskalne aplikacije za pomoč učencem

Na začetku te lekcije smo predstavili naše zagonsko podjetje. Zdaj je čas, da učencem omogočimo izdelavo iskalne aplikacije za njihove preverjanja znanja.

V tej nalogi boste ustvarili storitve Azure OpenAI, ki bodo uporabljene za izdelavo iskalne aplikacije. Ustvarili boste naslednje storitve Azure OpenAI. Za dokončanje naloge potrebujete naročnino Azure.

### Zaženite Azure Cloud Shell

1. Prijavite se v [portal Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. V zgornjem desnem kotu portala Azure izberite ikono Cloud Shell.
3. Za vrsto okolja izberite **Bash** .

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

#### Namestite model za vdelave OpenAI

V storitvi Azure Cloud Shell zaženite naslednji ukaz, da namestite model za vdelave OpenAI.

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

Odprite [zvezek z rešitvijo](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) v GitHub Codespaces in upoštevajte navodila v zvezku Jupyter.

Ko zaženete zvezek, boste pozvani, da vnesete poizvedbo. Vnosno polje bo videti tako:

![Vnosno polje, v katerega uporabnik vnese poizvedbo](../../../translated_images/sl/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Odlično opravljeno! Nadaljujte z učenjem

Po zaključku te lekcije si oglejte našo zbirko [učenja o generativni umetni inteligenci](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) , da še izboljšate svoje znanje o generativni umetni inteligenci!

Nadaljujte z 9. lekcijo, v kateri bomo pogledali, kako [izdelati aplikacije za ustvarjanje slik](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->