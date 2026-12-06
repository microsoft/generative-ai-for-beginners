# Izdelava iskalne aplikacije

[![Uvod v generativno umetno inteligenco in velike jezikovne modele](../../../translated_images/sl/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Kliknite zgornjo sliko za ogled videoposnetka te lekcije_

Veliki jezikovni modeli (LLM) omogočajo več kot le klepetalne robote in generiranje besedila. Z vdelavami je mogoče izdelati tudi iskalne aplikacije. Vdelave so numerične predstavitve podatkov, znane tudi kot vektorji, ki jih lahko uporabimo za semantično iskanje podatkov.

V tej lekciji boste izdelali iskalno aplikacijo za naše izobraževalno zagonsko podjetje. Naše zagonsko podjetje je neprofitna organizacija, ki učencem v državah v razvoju zagotavlja brezplačno izobraževanje. Ima veliko videoposnetkov na YouTubu, s katerimi se lahko učenci učijo o umetni inteligenci. Želi izdelati iskalno aplikacijo, ki učencem omogoča iskanje videoposnetkov na YouTubu z vnosom vprašanja.

Učenec lahko na primer vnese 'Kaj so Jupyter Notebooks?' ali 'Kaj je Azure ML' in iskalna aplikacija bo vrnila seznam videoposnetkov na YouTubu, ki ustrezajo vprašanju. Še bolje pa je, da bo vrnila tudi povezavo do mesta v videoposnetku, kjer je odgovor na vprašanje.

## Uvod

V tej lekciji bomo obravnavali:

- Semantično iskanje in iskanje po ključnih besedah.
- Kaj so besedilne vdelave.
- Ustvarjanje indeksa besedilnih vdelav.
- Iskanje po indeksu besedilnih vdelav.

## Učni cilji

Po zaključku te lekcije boste znali:

- Razlikovati med semantičnim iskanjem in iskanjem po ključnih besedah.
- Pojasniti, kaj so besedilne vdelave.
- Ustvariti aplikacijo, ki za iskanje podatkov uporablja vdelave.

## Zakaj izdelati iskalno aplikacijo?

Izdelava iskalne aplikacije vam bo pomagala razumeti, kako uporabiti vdelave za iskanje podatkov. Naučili se boste tudi izdelati iskalno aplikacijo, s katero lahko učenci hitro najdejo informacije.

Lekcija vključuje indeks vdelav prepisov videoposnetkov z Microsoftovega kanala [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) na YouTubu. AI Show je kanal na YouTubu, ki uči o umetni inteligenci in strojnem učenju. Indeks vdelav vsebuje vdelave vseh prepisov videoposnetkov na YouTubu do oktobra 2023. Indeks vdelav boste uporabili za izdelavo iskalne aplikacije za naše zagonsko podjetje. Iskalna aplikacija vrne povezavo do mesta v videoposnetku, kjer je odgovor na vprašanje. Tako lahko učenci hitro najdejo informacije, ki jih potrebujejo.

V nadaljevanju je primer semantične poizvedbe za vprašanje 'ali lahko uporabljate rstudio z azure ml?'. Oglejte si naslov URL videoposnetka na YouTubu. Videli boste, da vsebuje časovni žig, ki vas pripelje do mesta v videoposnetku, kjer je odgovor na vprašanje.

![Semantična poizvedba za vprašanje "ali lahko uporabljate rstudio z Azure ML"](../../../translated_images/sl/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Kaj je semantično iskanje?

Morda se zdaj sprašujete, kaj je semantično iskanje. Semantično iskanje je iskalna tehnika, ki za vračanje ustreznih rezultatov uporablja semantiko oziroma pomen besed v poizvedbi.

Oglejmo si primer semantičnega iskanja. Recimo, da želite kupiti avto in iščete 'avto mojih sanj'. Semantično iskanje razume, da o avtu ne `dreaming`, temveč želite kupiti `ideal` avto. Razume vaš namen in vrne ustrezne rezultate. Druga možnost je `keyword search`, ki bi dobesedno iskalo sanje o avtomobilih in pogosto vrnilo neustrezne rezultate.

## Kaj so besedilne vdelave?

[Besedilne vdelave](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) so tehnika predstavitve besedila, ki se uporablja pri [obdelavi naravnega jezika](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). So semantične numerične predstavitve besedila. Vdelave se uporabljajo za predstavitev podatkov na način, ki ga stroj zlahka razume. Obstaja veliko modelov za izdelavo besedilnih vdelav, v tej lekciji pa se bomo osredotočili na generiranje vdelav z modelom OpenAI Embedding.

Oglejmo si primer. Predstavljajte si, da je naslednje besedilo v prepisu ene od epizod na kanalu AI Show na YouTubu:

```text
Today we are going to learn about Azure Machine Learning.
```

Besedilo bi posredovali vmesniku OpenAI Embedding API, ki bi vrnil naslednjo vdelavo, sestavljeno iz 1536 števil, imenovano tudi vektor. Vsako število v vektorju predstavlja drugačen vidik besedila. Zaradi kratkosti je prikazanih prvih 10 števil v vektorju.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Kako je ustvarjen indeks vdelav?

Indeks vdelav za to lekcijo je bil ustvarjen z nizom skript v Pythonu. Skripte skupaj z navodili najdete v datoteki [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) v mapi 'scripts` za to lekcijo. Za dokončanje lekcije vam teh skript ni treba zagnati, saj je indeks vdelav že na voljo.

Skripte izvedejo naslednje operacije:

1. Prenese se prepis vsakega videoposnetka na YouTubu s seznama predvajanja [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1).
2. Z uporabo [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst) se iz prvih 3 minut prepisa videoposnetka na YouTubu poskusi izluščiti ime govorca. Ime govorca za vsak videoposnetek se shrani v indeks vdelav z imenom `embedding_index_3m.json`.
3. Besedilo prepisa se nato razdeli na **3 minute dolge besedilne segmente**. Segment vključuje približno 20 besed, ki se prekrivajo z naslednjim segmentom, da se vdelava segmenta ne bi prekinila in da bi zagotovili boljši kontekst za iskanje.
4. Vsak besedilni segment se nato posreduje vmesniku OpenAI Chat API, ki besedilo povzame v 60 besedah. Povzetek se prav tako shrani v indeks vdelav `embedding_index_3m.json`.
5. Nazadnje se besedilo segmenta posreduje vmesniku OpenAI Embedding API. Ta vrne vektor s 1536 števili, ki predstavljajo semantični pomen segmenta. Segment se skupaj z vektorjem vdelave OpenAI shrani v indeks vdelav `embedding_index_3m.json`.

### Vektorske podatkovne zbirke

Zaradi preprostosti lekcije je indeks vdelav shranjen v datoteki JSON z imenom `embedding_index_3m.json` in naložen v Pandas DataFrame. V produkcijskem okolju pa bi bil indeks vdelav shranjen v vektorski podatkovni zbirki, kot so na primer [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst) ali [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst).

## Razumevanje kosinusne podobnosti

Spoznali smo besedilne vdelave. Naslednji korak je, da se naučimo, kako jih uporabiti za iskanje podatkov in zlasti kako s kosinusno podobnostjo poiskati vdelave, ki so najbolj podobne dani poizvedbi.

### Kaj je kosinusna podobnost?

Kosinusna podobnost je mera podobnosti med dvema vektorjema, zanjo pa se uporablja tudi izraz `nearest neighbor search`. Za iskanje s kosinusno podobnostjo morate najprej _vektorizirati_ besedilo _poizvedbe_ z vmesnikom OpenAI Embedding API. Nato izračunate _kosinusno podobnost_ med vektorjem poizvedbe in vsakim vektorjem v indeksu vdelav. Ne pozabite, da indeks vdelav vsebuje vektor za vsak besedilni segment prepisa videoposnetka na YouTubu. Nazadnje rezultate razvrstite po kosinusni podobnosti. Besedilni segmenti z najvišjo kosinusno podobnostjo so najbolj podobni poizvedbi.

Z matematičnega vidika kosinusna podobnost meri kosinus kota med dvema vektorjema, projiciranima v večdimenzionalni prostor. Ta mera je uporabna, ker imata lahko dokumenta, ki sta zaradi velikosti po evklidski razdalji daleč narazen, še vedno manjši kot med seboj in zato večjo kosinusno podobnost. Za več informacij o enačbah kosinusne podobnosti glejte [Kosinusna podobnost](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Izdelava prve iskalne aplikacije

Nato se bomo naučili izdelati iskalno aplikacijo z vdelavami. Aplikacija bo učencem omogočala iskanje videoposnetkov z vnosom vprašanja. Vrnila bo seznam videoposnetkov, ki ustrezajo vprašanju, in povezavo do mesta v videoposnetku, kjer je odgovor na vprašanje.

Ta rešitev je bila izdelana in preizkušena v sistemih Windows 11, macOS in Ubuntu 22.04 z uporabo Pythona 3.10 ali novejšega. Python lahko prenesete s spletnega mesta [python.org](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst).

## Naloga - izdelava iskalne aplikacije za učence

Na začetku lekcije smo predstavili naše zagonsko podjetje. Zdaj je čas, da učencem omogočimo izdelavo iskalne aplikacije za njihovo preverjanje znanja.

V tej nalogi boste ustvarili storitve Azure OpenAI Services, ki jih boste uporabili za izdelavo iskalne aplikacije. Ustvarili boste naslednje storitve Azure OpenAI Services. Za dokončanje naloge boste potrebovali naročnino Azure.

### Zagon lupine Azure Cloud Shell

1. Prijavite se v [portal Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Izberite ikono Cloud Shell v zgornjem desnem kotu portala Azure.
3. Za vrsto okolja izberite **Bash**.

#### Ustvarjanje skupine virov

> V teh navodilih uporabljamo skupino virov z imenom "semantic-video-search" v regiji East US.
> Ime skupine virov lahko spremenite, vendar pri spreminjanju lokacije virov
> preverite [tabelo razpoložljivosti modelov](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Ustvarjanje vira Azure OpenAI Service

V lupini Azure Cloud Shell zaženite naslednji ukaz za ustvarjanje vira Azure OpenAI Service.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Pridobivanje končne točke in ključev za uporabo v tej aplikaciji

V lupini Azure Cloud Shell zaženite naslednje ukaze za pridobitev končne točke in ključev za vir Azure OpenAI Service.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Uvajanje modela OpenAI Embedding

V lupini Azure Cloud Shell zaženite naslednji ukaz za uvedbo modela OpenAI Embedding.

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

Odprite [zvezek z rešitvijo](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) v GitHub Codespaces in sledite navodilom v zvezku Jupyter Notebook.

Ko zaženete zvezek, boste pozvani k vnosu poizvedbe. Vnosno polje bo videti takole:

![Vnosno polje, v katerega uporabnik vnese poizvedbo](../../../translated_images/sl/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Odlično opravljeno! Nadaljujte z učenjem

Po zaključku te lekcije si oglejte našo [zbirko za učenje o generativni umetni inteligenci](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še naprej nadgrajujte svoje znanje!

Nadaljujte z lekcijo 9, v kateri si bomo ogledali, kako [izdelati aplikacije za generiranje slik](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->