# Odabir i konfiguriranje pružatelja LLM-a 🔑

Zadaci **mogu se** postaviti i za rad s jednim ili više modela velikih jezičnih modela (LLM) implementiranih putem podržanog pružatelja usluge kao što su OpenAI, Azure ili Hugging Face. Oni nude _hostiranu krajnju točku_ (API-ja) kojoj možemo programski pristupiti uz odgovarajuće vjerodajnice (API ključ ili token). U ovom kolegiju obrađujemo sljedeće pružatelje:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) s raznim modelima, uključujući osnovnu seriju GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) za modele OpenAI-ja, s naglaskom na spremnost za poduzeća
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) za modele tvrtki OpenAI, Meta, Mistral, Cohere, Microsoft i drugih, uz provjeru autentičnosti putem Microsoft Entra ID-ja ili API ključa resursa, ovisno o tome što krajnja točka podržava
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) za modele otvorenog koda i poslužitelj zaključivanja
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ili [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) za zaključivanje na uređaju nakon početnog preuzimanja, uz zasebne provjere podrške za/izvršno okruženje modela

**Za ove vježbe morat ćete upotrijebiti vlastite račune**. Zadaci nisu obavezni, pa možete odabrati konfiguriranje jednog, svih ili nijednog pružatelja, ovisno o svojim interesima. Nekoliko smjernica za registraciju:

| Registracija | Trošak | API ključ | Igraonica | Komentari |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Cijene](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Na temelju projekta](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Bez koda, web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Dostupno je više modela |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Cijene](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Brzi početak za SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Brzi početak za Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Pristup treba zatražiti unaprijed](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Cijene](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Postavljanje projekta](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Potrebna je pretplata na Azure; provjerite naknade za/upotrebu alata, ispunjavate li uvjete za probno razdoblje i kvote |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Cijene](https://huggingface.co/pricing) | [Pristupni tokeni](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat ima ograničen izbor modela](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Pokreće se na vašem uređaju; potreban je prostor za pohranu na/hardveru | Nije potrebno | [Lokalni CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Pretpregled; zaključivanje izvan mreže nakon preuzimanja, bez potpune podudarnosti s API-jem u oblaku |
| | | | | |

Slijedite upute u nastavku da biste _konfigurirali_ ovo spremište za rad s različitim pružateljima. Zadaci za koje je potreban određeni pružatelj imat će jednu od ovih oznaka u nazivu datoteke:

- `aoai` - potreban je krajnji URL i ključ za Azure OpenAI
- `oai` - potreban je krajnji URL i ključ za OpenAI
- `hf` - potreban je token za Hugging Face
- `githubmodels` - naslijeđeni prefiks naziva datoteke; ovi primjeri upotrebljavaju Microsoft Foundry Models. Za većinu je potreban ključ; samostalna skripta s receptom za Python iz lekcije 06 podržava i Entra ID.

Možete konfigurirati jednog, nijednog ili sve pružatelje. Povezani zadaci jednostavno će javiti pogrešku ako nedostaju vjerodajnice.

## Pregled životnog ciklusa modela

Prije implementacije provjerite hoće li odabrani model ostati dostupan onoliko dugo koliko vam je potreban. **Zastarijevanje** može spriječiti nove polaznike da implementiraju model čak i dok postojeće implementacije i dalje rade; **povlačenjem** se zaustavlja zaključivanje. Ova je provjera obavljena **11. prosinca 2026.** za razdoblje učenja koje završava **11. lipnja 2027.**.

U nastavku navedene mogućnosti temelje se na trenutačno objavljenim informacijama, a ne na obećanju da pružatelji neće objaviti nove obavijesti. Azure i izravni OpenAI imaju različite rasporede. Provjerite točnu **verziju**, uslugu hostiranja, regiju i vrstu implementacije (način na koji Azure poslužuje i naplaćuje vaš model), umjesto da se oslanjate samo na naziv modela.

| Primjer putanje | Odabir ili postojeće ograničenje | Rezultat provjere |
| --- | --- | --- |
| Azure/Foundry, tekstni API Responses | `gpt-6-luna`, verzija `2026-09-22` | **Podržan je životni ciklus u okviru uobičajenih pravila; ograničene provjere teksta uživo uspješno su prošle.** Njegovo potvrđeno opće izdanje (GA) od **22. rujna 2026.** uz Azureovo pravilo od dvanaest mjeseci daje **datum zastarijevanja prema pravilima: 22. rujna 2027.**. Zasebno je zakazano povlačenje **11. ožujka 2028.**, što potvrđuju raspored i API za modele. Oba su datuma nakon krajnjeg datuma provjere; datumi životnog ciklusa ne potvrđuju ispravnost cijele vježbe. U nastavku pogledajte opseg provjere rada. |
| Vježbe s temperaturom, lekcije 04/06 | `gpt-6-luna` putem API-ja Chat Completions | Postavite `reasoning_effort="none"` i upotrijebite `max_completion_tokens`. Kontrole uzorkovanja i dalje su dio vježbe; to nije opće pravilo za sve modele zaključivanja. |
| Izravni OpenAI, tekstni API Responses | `gpt-6-luna` | Aktivan, bez najavljenog isključivanja u provjerenom rasporedu; to samo po sebi **ne potvrđuje da neće zastarjeti tijekom šest mjeseci**. Izravni OpenAI `gpt-5-mini` isključuje se **11. prosinca 2026.**, za razliku od rasporeda za Azure. |
| Azureovi ugrađivački modeli, uključujući lekciju 20 | `text-embedding-3-small`, verzija `1` | Trenutačno je opće dostupan (GA); zakazano povlačenje **9. veljače 2028.** podržava razdoblje zaključivanja za pretplate koje implementiraju model dok ispunjavaju uvjete. **Nije potvrđena dostupnost za nove pretplate tijekom cijelog razdoblja učenja.** Kasniji datum povlačenja ne produljuje pristup za nove korisnike. Upotrijebite jednu implementaciju i usklađene dimenzije za dokumente i upite; pri promjeni modela ponovno izgradite sve pohranjene vektore i indeks. |
| Generiranje slika, lekcija 09 | Python/TypeScript: `gpt-image-2.5-flare` putem API-ja Images v1 | **Blokirano za stroge uvjete životnog ciklusa; moguća je samo izvanmrežna migracija.** Azureov raspored navodi verziju `2026-09-09` i datum povlačenja **9. rujna 2027.**, dok se u referenci za API navodi snimka `2026-09-08`; to nije isto. U provjerenom regionalnom katalogu resursa nije pronađen unos za Flare. Izravni OpenAI navodi snimku `gpt-image-2.5-flare-2026-09-08` bez najavljenog isključivanja, ali za modele slika potrebno je najaviti povlačenje najmanje tri mjeseca unaprijed. Put za .NET SDK nije potvrđen. |
| Treniranje SFT-a, lekcija 18 | Postojeća `gpt-4.1-mini` vježba | **Blokirano.** Samoposlužno fino ugađanje na izravnom OpenAI-ju zatvara se **15. prosinca 2026.**. Azure navodi da treniranje neće biti povučeno prije **14. travnja 2027.** (postojećih korisnika) a povlačenje implementacija fino ugađenih modela zakazano je za **14. listopada 2027.**; riječ je o različitim jamstvima. Model namijenjen samo zaključivanju nije zamjena za SFT. |
| Generiranje uz Mistral, lekcija 20 | Postojeće vježbe za Mistral Small/i Large | **Blokirano.** `mistral-small-2503` je zastario i povlači se **15. veljače 2027.**. `Mistral-Large-3` u pretpregledu je, bez objavljenog datuma povlačenja. Predložena zamjena Small upotrebljava upravljano računalstvo i nije potvrđena kao izravna zamjena. |
| Hostirano zaključivanje Meta modela, lekcija 21 | Postojeće ponude za Llama 3.3/4 | **Blokirano.** Te hostirane ponude povlače se **3. veljače 2027.**. Zamjena modela Meta modelom drugog izdavača promijenila bi cilj lekcije. |
| Ostali primjeri hostiranih modela iz kataloga | obitelj Phi-4; ugrađivački modeli Cohere v3 | **Nisu zamjene za ovo razdoblje.** Hostirane ponude za Phi-4 povlače se **17. siječnja 2027.**; Hostirane ponude za ugrađivačke modele Cohere v3 povlače se **15. veljače 2027.**. Ti se datumi ne odnose na lokalno preuzete težine modela. |
| Preuzeti modeli/tokenizatori, lekcija 19 i lokalni dijelovi lekcije 20/21 | Lokalne datoteke težina modela i tokenizatora | Povlačenje hostirane ponude ne znači da se **povlače** ova preuzimanja. Zasebno provjerite licencu, hardver i lokalno izvršno okruženje; ovdje se ne potvrđuje daljnja dostupnost za preuzimanje. |
| Dijagnostika za Foundry Local, lekcija 19 | CLI `0.14.0`, predmemorirani `Phi-4-mini-instruct-generic-cpu:5` | zahtjevi za tekst putem CLI-ja i OpenAI SDK-a vratili su neprazne odgovore. **Odobrenje podrške za šest mjeseci i dalje je blokirano:** CLI/REST API je u pretpregledu, a njegova dokumentacija dopušta izmjene koje nisu kompatibilne sa starijim verzijama bez najave. To potvrđuje današnji put za tekst, ali ne jamči životni ciklus niti potvrđuje ispravnost cijele lekcije. |

Usporedbe radi, Azure `gpt-5-mini` verzija `2025-08-07` trenutačno je opće dostupna (GA), a
zakazano je povlačenje zaključivanja **13. srpnja 2027.**. Taj je datum nakon krajnjeg roka,
ali ne određuje kada počinje zastarijevanje za nove korisnike. Izravni OpenAI
najavio je zastarijevanje `gpt-5-mini` / `gpt-5-mini-2025-08-07` dana **11. lipnja 2026.**
i navodi isključivanje **11. prosinca 2026.**. Ti se rasporedi ne mogu zamijeniti
jedan za drugi. Za aktivne modele OpenAI-ja opće namjene vrijedi najmanje šest mjeseci
obavijesti o povlačenju, uz iznimke povezane sa sigurnošću i usklađenošću; to nije obećanje/da zastarijevanje neće biti najavljeno.
Početna provjera samo za čitanje nije pronašla implementirane modele. Nakon zasebnog odobrenja,

7 zahtjeva za tekst i 4 za ugrađivačke modele uspješno su obrađena
**u ograničenim provjerama uživo, upotrebom privremenih** Azureovih
i `gpt-6-luna` implementacija. Provjera `text-embedding-3-small` rada **mali je** test određenih značajki u ograničenom vremenu, a ne potpuna izvedba lekcije. Obje
privremene implementacije izbrisane su nakon testiranja.
Ove su provjere obuhvatile recept iz lekcije 06 bez ključa, odabrane pomoćne funkcije iz lekcije 04, usporedbu ugrađivačkih modela iz lekcije 08 i nekoliko probnih poziva API-ja chat

function.
Ne/potvrđuju sve putanje u primjeru, cijele bilježnice,
primjere **TypeScripta** niti cijeli kolegij. Provjere pomoćnih funkcija u bilježnici koristile su klijenta Entra ID koji je dostavio pokretač testova, a ne ćelije za postavljanje s ključem. Postavke temeljene na ključu
i dalje nisu kompatibilne s resursima u kojima su API ključevi onemogućeni, osim ako se zasebno
ne prilagode. Pri dijeljenju
rezultata
stvarne podatke o računu, resursu i krajnjoj točki čuvajte kao privatne.
Zajedno upotrijebite

raspored povlačenja Foundryja [pravila životnog ciklusa](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [te](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)obavijesti o zastarijevanju izravnog OpenAI-ja [. Azureova standardna pravila predviđaju početak zastarijevanja nakon 12 mjeseci, a povlačenje nakon 18 mjeseci, uz iznimke specifične za izdavača. Nemojte izračunavati točan datum zastarijevanja iz niza verzije modela niti pretpostavljati da kasniji datum povlačenja produljuje pristup za nove korisnike.](https://developers.openai.com/api/docs/deprecations) Za Azure Luna,

službena najava općeg izdanja (GA) [potvrđuje](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) 22. rujna 2026. **neovisno o nizu verzije. Dodavanjem dvanaest mjeseci prema pravilima dobiva se** 22. rujna 2027. **To je datum izveden iz pravila, a ne zasebno objavljen datum zastarijevanja za određeni model. Zakazani datum povlačenja**. 11. ožujka 2028. **zadržite zasebno, umjesto da ga ponovno izračunavate. Obveze u okviru uobičajenih pravila pružaju dovoljno dokaza za planiranje u ovoj provjeri; ne uklanjaju ograničenja regionalnog kapaciteta ni izvanredna povlačenja zbog sigurnosti.** Azure definira postojećeg korisnika na razini

pretplate i točne verzije modela: **ta je pretplata morala implementirati verziju prije određenog datuma. Nova pretplata u istom klijentu ne nasljeđuje pristup. To je važno za ugrađivačke modele: implementacija verzije koja je trenutačno dostupna ispunjava uvjete za nastavak upotrebe do zakazanog povlačenja, ali ne određuje kada će je novi polaznik moći prvi put implementirati u novoj pretplati.** Provjerite svoju implementaciju

• **Pregledajte**: i SKU-ove u API-ju `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` za modele `deprecationDate` . [API za modele](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst)Potpuno mapiranje API-ja u pravilima životnog ciklusa [izričito definira](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) kao opće dostupan (GA), `GenerallyAvailable` kao zastario, ali još uvijek dostupan postojećim korisnicima, a `Deprecating` kao povučen. Razmatrajte status i datume zajedno: `Deprecated` označava krajnji datum za zaključivanje, a ne početak zastarijevanja za nove korisnike. Usporedite s trenutačnim rasporedom i razlikujte objavljene datume, datume izvedene iz pravila i datume koji još nisu utvrđeni. `deprecation.inference` Provjerite zahtjev
• **Potvrdite**: podršku za Responses [parametre zaključivanja i uzorkovanja](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [, kao i](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)upute za migraciju na GPT-6 [. U našim kratkim primjerima s ograničenim brojem tokena isključeno je zaključivanje kako bi se uz mali proračun mogao prikazati tekst. Nemojte zamijeniti](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra)s `max_tokens` Isprobajte mali primjer `max_output_tokens`.
• **Prije pokretanja cijele lekcije provjerite reprezentativne upite, pozive funkcija, ugrađivačke modele i izlaze slika u vlastitoj implementaciji. Lokalni testovi sintakse ili simuliranih zahtjeva ne mogu dokazati dostupnost usluge, kvalitetu odgovora ni cijenu. Na**: kartici modela GPT-6 Luna [opisan je kao isplativa mogućnost; provjerite stvarne cijene i kvote svojeg pružatelja.](https://developers.openai.com/api/docs/models/gpt-6-luna) Konfiguraciju čuvajte kao privatnu
• **Stvarne ključeve i krajnje točke stavljajte samo u datoteke koje su izuzete**: iz praćenja. U izvornom kodu, snimkama zaslona i izlazima bilježnica dijelite zamjenske vrijednosti. Prije svakog izvođenja kolegija ponovno provjerite datume životnog ciklusa i pratite obavijesti pružatelja. `.env`Stvorite

## datoteku `.env` .

Pretpostavljamo da ste već pročitali gornje upute, registrirali se kod odgovarajućeg pružatelja usluge i pribavili potrebne vjerodajnice za provjeru autentičnosti (API_KEY ili token). U slučaju Azure OpenAI pretpostavljamo i da imate valjanu implementaciju servisa Azure OpenAI (krajnju točku) s najmanje jednim implementiranim GPT modelom za dovršavanje razgovora.

Sljedeći je korak konfiguriranje vaših **lokalnih varijabli okruženja** na sljedeći način:

1. U korijenskoj mapi potražite `.env.copy` datoteku koja bi trebala sadržavati nešto poput ovoga:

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

2. Kopirajte tu datoteku u `.env` pomoću naredbe u nastavku. Ta je datoteka _isključena iz Gita_, kako bi tajne ostale zaštićene.

   ```bash
   cp .env.copy .env
   ```

3. Ispunite vrijednosti (zamijenite rezervirana mjesta s desne strane `=`) kako je opisano u sljedećem odjeljku.

4. (Mogućnost) Ako koristite GitHub Codespaces, možete spremiti varijable okruženja kao _tajne za Codespaces_ povezane s ovim repozitorijem. U tom slučaju nećete morati postaviti lokalnu datoteku .env. **Međutim, imajte na umu da ova mogućnost funkcionira samo ako koristite GitHub Codespaces.** Ako umjesto toga koristite Docker Desktop, i dalje ćete morati postaviti datoteku .env.

## Popunite `.env` datoteku

Ukratko pogledajmo nazive varijabli kako bismo razumjeli što predstavljaju:

| Varijabla  | Opis  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Ovo je korisnički pristupni token koji ste postavili u svom profilu |
| OPENAI_API_KEY | Ovo je autorizacijski ključ za korištenje usluge za krajnje točke koje ne koriste Azure OpenAI |
| OPENAI_IMAGE_MODEL | Neobavezna zamjena slike za izravnu skriptu OpenAI; pregledajte njezin životni ciklus zasebno od Azurea |
| AZURE_OPENAI_API_KEY | Ovo je autorizacijski ključ za korištenje te usluge |
| AZURE_OPENAI_ENDPOINT | Ovo je implementirana krajnja točka resursa Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Ovo je _generiranja teksta_ krajnja točka implementacije modela |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Ovo je _ugradnji teksta_ krajnja točka implementacije modela |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Ovo je zasebni _generiranja slika_ naziv implementacije koji koristi lekcija 09 |
| AZURE_INFERENCE_ENDPOINT | Ovo je osnovna krajnja točka vašeg resursa Microsoft Foundry (npr. `https://<resource-name>.services.ai.azure.com`), koja se koristi za modele Microsoft Foundry. Primjeri joj dodaju `/openai/v1/` na kraj |
| AZURE_INFERENCE_CREDENTIAL | API ključ resursa za primjere Microsoft Foundryja koji koriste ključ, samo ondje gdje je to dopušteno |
| AZURE_INFERENCE_AUTH | Samo samostalni Python primjer iz lekcije 06 čita ovu neobaveznu sklopku: `key` (zadano) ili `entra`. To ne mijenja druge bilježnice ni aplikacije. |
| AZURE_INFERENCE_CHAT_MODEL | Naziv implementacije za vježbe s temperaturom i samostalnu skriptu s receptom iz lekcije 06 koja koristi `gpt-6-luna` uz onemogućeno zaključivanje |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Naziv implementacije za ugradnje u lekciji 20; koristite isti model za dokumente i upite |
| | |

Napomena: Varijable implementacije Azure OpenAI odvajaju modele za tekst, ugradnje i slike. Pri njihovu postavljanju slijedite upute za model i njegov životni ciklus iz svake zadaće; implementacija za tekst ne može generirati slike.

## Konfiguriranje Azure OpenAI: putem portala

> **Napomena:** Azure OpenAI Service sada je dio usluge [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Resursi i implementacije i dalje su vidljivi na portalu Azure, no svakodnevno upravljanje modelima (implementacije, igralište i nadzor) sada se odvija na portalu Foundry, a ne u starom samostalnom okruženju „Azure OpenAI Studio”.

Vrijednosti krajnje točke i ključa za Azure OpenAI pronaći ćete na [portalu Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) pa krenimo odande.

1. Otvorite [portal Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Kliknite mogućnost **Ključevi i krajnja točka** na bočnoj traci (izbornika slijeva).
1. Kliknite **Prikaži ključeve** – trebali biste vidjeti sljedeće: KEY 1, KEY 2 i Endpoint.
1. Za vrijednost AZURE_OPENAI_API_KEY upotrijebite vrijednost KEY 1 AZURE_OPENAI_API_KEY
1. Za vrijednost AZURE_OPENAI_ENDPOINT upotrijebite vrijednost Endpoint AZURE_OPENAI_ENDPOINT

Zatim nam trebaju krajnje točke za određene modele koje smo implementirali.

1. Kliknite mogućnost **Implementacije modela** na bočnoj traci (lijevog izbornika) za resurs Azure OpenAI.
1. Na odredišnoj stranici kliknite **Idi na portal Microsoft Foundry** (ili **Upravljaj implementacijama**, ovisno o vrsti resursa)

Otvorit će se portal Microsoft Foundry, gdje ćemo pronaći ostale vrijednosti opisane u nastavku.

## Konfiguriranje Azure OpenAI: putem portala Microsoft Foundry

1. Otvorite [portal Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **za svoj resurs** kako je gore opisano.
1. Kliknite karticu **Implementacije** na (bočnoj traci slijeva) da biste vidjeli trenutačno implementirane modele.
1. Ako željeni model nije implementiran, upotrijebite **Implementiraj model** da biste ga implementirali iz [kataloga modela](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Trebat će vam model za _generiranje teksta_ – upotrijebite **gpt-6-luna**, verziju **2026-09-22**, nakon što dovršite prethodne provjere životnog ciklusa.
1. Trebat će vam model za _ugradnje teksta_ – preporučujemo **text-embedding-3-small**

Sada ažurirajte varijable okruženja tako da odražavaju _naziv implementacije_ koji se koristi. Obično je isti kao naziv modela, osim ako ga niste izričito promijenili. Primjerice, mogli biste imati:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Kad završite, ne zaboravite spremiti datoteku .env**. Sada možete zatvoriti datoteku i vratiti se upute za pokretanje bilježnice.

## Konfiguriranje OpenAI: putem profila

API ključ OpenAI možete pronaći na svojem [računu OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Ako ga nemate, možete otvoriti račun i izraditi API ključ. Kad dobijete ključ, možete ga upotrijebiti za popunjavanje `OPENAI_API_KEY` varijable u `.env` datoteci.

## Konfiguriranje Hugging Facea: putem profila

Token Hugging Face možete pronaći u svom profilu, u odjeljku [Pristupni tokeni](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Nemojte ih javno objavljivati ni dijeliti. Umjesto toga izradite novi token za ovaj projekt i kopirajte ga u `.env` datoteku, u varijablu `HUGGING_FACE_API_KEY` . _Napomena:_ Tehnički gledano, ovo nije API ključ, nego se koristi za provjeru autentičnosti, pa radi dosljednosti zadržavamo tu konvenciju imenovanja.

## Konfiguriranje modela Microsoft Foundry: putem portala

> **Napomena:** Microsoft Foundry Models nudi katalog modela više pružatelja usluga. Korištenje nije nužno besplatno: provjerite naplatu pretplate, cijene modela i kvote. Postojeći primjeri u tečaju koriste standardni OpenAI SDK putem resursa `/openai/v1/` krajnju točku.

1. Otvorite [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) i izradite (ili otvorite) projekt Foundry.
1. Pregledajte [katalog modela](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) i implementirajte `gpt-6-luna` verziju `2026-09-22` u podržanoj regiji i vrsti implementacije.
1. Kopirajte **osnovni URL resursa** za `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, bez `/models` ili `/api/projects/...`.
1. Za primjer koji koristi ključ pribavite ključ resursa samo ako vaša organizacija dopušta lokalnu provjeru autentičnosti/ključem i postavite `AZURE_INFERENCE_CREDENTIAL`. Ako su ključevi onemogućeni, umjesto mijenjanja sigurnosnih postavki resursa upotrijebite primjer u nastavku koji ne koristi ključ. Primjeri dodaju `/openai/v1/`; svaki model i dalje treba vlastitu implementaciju i provjeru kompatibilnosti.

### Lekcija 06: generiranje teksta bez ključa

Samostalni primjer [s receptom](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
podržava **Microsoft Entra ID**, koji koristi vaš identitet nakon prijave umjesto
pohranjenog ključa modela. Tako vježba s receptom ostaje moguća na resursu na kojem su ključevi
onemogućeni. Drugi `githubmodels-*` primjeri i dalje zahtijevaju dokumentirane ključeve;
ova sklopka ih ne prebacuje neprimjetno.

Upotrijebite identitet s dopuštenjem za pozivanje modela, primjerice **Korisnik usluge Cognitive Services
OpenAI** na odgovarajućem opsegu resursa i slijedite
[primjer zahtjeva bez ključa](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Prijavite se pomoću `az login` ako je potrebno i odaberite svoju pretplatu. Administrator
mora riješiti nedostatak pristupa; ovaj primjer ne stvara uloge, resurse ni
implementacije.

U zanemarenoj datoteci `.env`u repozitoriju postavite:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

Prva vrijednost odabire način provjere autentičnosti. Druga je adresa resursa, a ne
adresa projekta. Treća je naziv **postojeće implementacije**, koji se može razlikovati
od naziva modela u katalogu. `AZURE_INFERENCE_CREDENTIAL` zanemaruje se u načinu Entra.

Izradite zasebno Python okruženje za lekciju 06, kako je opisano u vodiču za lokalno postavljanje,
a zatim pokrenite ove naredbe iz korijenske mape repozitorija:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

Primjer koristi `AzureCliCredential` i pružatelja tokena koji se može osvježiti za opseg
`https://cognitiveservices.azure.com/.default` . Upućuje jedan naplativi zahtjev
Responses s ograničenim proračunom izlaza. Zadržite zadani način koji koristi ključ ako
upotrebljavate postojeću dopuštenu postavku ključa. Nevaljani odabiri provjere autentičnosti
izričito ne uspijevaju, umjesto da se prijeđe na drugi identitet.

### Lekcija 17: postavljanje agenta bez ključa

[Lekcija 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) koristi **projektnu
krajnju točku**, a ne gore navedeni osnovni URL resursa. Potrebni su Python 3.12+ (ili .NET 8
SDK), implementacija modela i identitet Entra s ulogom **Foundry User** na
(prethodno **Azure AI User**) na
odgovarajućem opsegu. Za stvaranje resursa i/implementacija potrebna su dodatna dopuštenja.
Slijedite vodič za brzi početak resursa [Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Pokrenite `az login`, odaberite svoju pretplatu, a zatim kopirajte vrijednost za lekciju 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) u `.env` u direktoriju te lekcije:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Instalirajte fiksne verzije ovisnosti za lekciju umjesto da Agent Framework dodate u
okruženje cijelog tečaja. Primjeri koriste `AzureCliCredential` u Pythonu i
`DefaultAzureCredential` u .NET-u. Za implementirane aplikacije izričito konfigurirajte upravljani
identitet. Nisu potrebni API ključ modela ni vjerodajnice za GitHub.

## Izvanmrežni / lokalni pružatelji usluga

Lokalno izvođenje zaključivanja znači da model obrađuje upit na vašem računalu, umjesto
da ga šalje resursu u oblaku. To može biti korisno za istraživanje malih
jezičnih modela, no instalacija lokalnog okruženja za izvođenje ne znači da je svaka zadaća tečaja
kompatibilna s njim.

Započnite s [dijagnostikom teksta iz lekcije 19](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
na svom računalu. Za početno preuzimanje modela i pružatelja izvođenja usluge Foundry Local potreban je pristup internetu. Njezini
sučelje naredbenog retka [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
i [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
još su u pretpregledu; nije utvrđeno šestomjesečno razdoblje podrške.

| Cilj tečaja | Status usluge Foundry Local u ovoj provjeri |
| --- | --- |
| Osnovno generiranje teksta i jednostavan upit | Dijagnostika teksta s predmemoriranim Phi modelom uspješno je prošla putem CLI-ja i OpenAI Chat Completions; neobavezna je i dostupna samo u pretpregledu. |
| Usporedbe temperature u lekcijama 04/06 | Jedan lokalni odgovor nije usporedna vježba ni provjera kvalitete modela. Put uzorkovanja GPT-6 u oblaku ostaje zaseban. |
| Ugradnje i RAG u lekcijama 07/08/15/20 | Nije lokalno provjereno. Provjerite stvarni model za ugradnje i ponovno generirajte sve pohranjene vektore; podrška za generiranje teksta nije dovoljna. |
| Generiranje slika/i uređivanje u lekciji 09 | Nije provjerena odgovarajuća lokalna vježba za generiranje slika. Ulazna slika na modelu s računalnim vidom nije isto što i izlazna slika. |
| Funkcijski alati i hostirani agenti u lekcijama 11/17 | Nije lokalno provjereno. Oznaka u katalogu `supportsToolCalling` ne dokazuje da pozivi alata funkcioniraju. U ovoj provjeri `mistral-nemo-12b-instruct-generic-cpu:1` imao je tu oznaku, ali je Foundry Local vratio pogrešku poslužitelja kada je zahtjev sadržavao funkcijski alat. Nije prošao nijedan test lokalne petlje alata, hostirane usluge ni upravljanja stanjem. |
| SFT u lekciji 18 | Nije obuhvaćeno lokalnom dijagnostikom teksta; nemojte zamijeniti treniranje zaključivanjem. |
| Generiranje s Mistralom u lekciji 20 | Preuzeta varijanta `mistral-nemo-12b-instruct-generic-cpu:1` od (oko 7 GB) odgovorila je na jedan kratak upit i jedan zahtjev za prijevod na španjolski. Njezin zahtjev za funkcijskim alatom nije uspio. Te provjere ne mogu potvrditi vježbu usporedbe Large/Small ni vježbu RAG. |
| Alati Meta/Vision u lekciji 21 | U provjerenom lokalnom katalogu nije pronađen unos za Meta/Llama. Ne tvrdimo da Foundry Local predstavlja zamjenu. |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) zasebno je lokalno okruženje za izvođenje
o kojem se govori u lekciji 19. Podrštu za modele i životni ciklus treba zasebno
provjeriti; nije automatski odobrena zamjena za laboratorijske vježbe Foundryja koje su blokirane.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->