# Istraživanje i usporedba različitih LLM-ova

[![Istraživanje i usporedba različitih LLM-ova](../../../translated_images/hr/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Kliknite gornju sliku da biste pogledali videozapis ove lekcije_

U prethodnoj smo lekciji vidjeli kako generativna umjetna inteligencija mijenja tehnološki krajolik, kako funkcioniraju veliki jezični modeli (LLM-ovi) i kako ih tvrtka — poput našeg startupa — može primijeniti u svojim slučajevima upotrebe i rasti! U ovom poglavlju želimo usporediti različite vrste velikih jezičnih modela (LLM-ova) kako bismo razumjeli njihove prednosti i nedostatke.

Sljedeći je korak na putu našeg startupa istraživanje trenutačnog krajolika LLM-ova i razumijevanje koji su prikladni za naš slučaj upotrebe.

## Uvod

Ova lekcija obuhvaća:

- Različite vrste LLM-ova u trenutačnom krajoliku.
- Testiranje, iterativno poboljšavanje i usporedbu različitih modela za vaš slučaj upotrebe u Azureu.
- Kako implementirati LLM.

## Ciljevi učenja

Nakon završetka ove lekcije moći ćete:

- Odabrati odgovarajući model za svoj slučaj upotrebe.
- Razumjeti kako testirati, iterativno poboljšavati i unaprijediti performanse svojeg modela.
- Znati kako tvrtke implementiraju modele.

## Razumijevanje različitih vrsta LLM-ova

LLM-ovi se mogu kategorizirati na više načina na temelju svoje arhitekture, podataka za treniranje i slučaja upotrebe. Razumijevanje tih razlika pomoći će našem startupu da odabere odgovarajući model za određeni scenarij te da razumije kako testirati, iterativno poboljšavati i unaprijediti performanse.

Postoji mnogo različitih vrsta LLM modela, a vaš izbor ovisi o tome za što ih namjeravate upotrebljavati, koje podatke imate, koliko ste spremni platiti i još mnogo toga.

Ovisno o tome namjeravate li modele upotrebljavati za tekst, zvuk, videozapis, generiranje slika i slično, možda ćete se odlučiti za drugu vrstu modela.

- **Prepoznavanje zvuka i govora**. Modeli nalik modelu Whisper i dalje su korisni modeli opće namjene za prepoznavanje govora, no produkcijska rješenja danas uključuju i novije modele za pretvorbu govora u tekst, kao što su `gpt-4o-transcribe`, `gpt-4o-mini-transcribe` i inačice s diarizacijom. Za svoj scenarij procijenite podršku za jezike, diarizaciju, podršku za obradu u stvarnom vremenu, latenciju i trošak. Saznajte više u [dokumentaciji OpenAI-ja o pretvorbi govora u tekst](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Generiranje slika**. DALL-E i Midjourney poznate su mogućnosti za generiranje slika, no trenutačni OpenAI-jevi API-ji za slike temelje se na modelima GPT Image kao što je `gpt-image-2`, dok su Stable Diffusion, Imagen, Flux i druge obitelji modela također čest izbor. Usporedite vjernost praćenja upita, podršku za uređivanje, kontrolu stila, sigurnosne zahtjeve i licenciranje. Saznajte više u [vodiču za generiranje slika OpenAI-ja](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) i 9. poglavlju ovog kurikuluma.

- **Generiranje teksta**. Tekstualni modeli danas obuhvaćaju najnaprednije modele, modele za zaključivanje, manje modele s niskom latencijom i modele otvorenih težina. Aktualni primjeri uključuju modele OpenAI GPT-5.x, modele Anthropic Claude 4.x, modele Google Gemini 3.x, modele Meta Llama 4 i modele Mistral. Nemojte birati isključivo prema datumu izdavanja ili cijeni; usporedite kvalitetu za zadatak, latenciju, veličinu kontekstnog prozora, upotrebu alata, sigurnosno ponašanje, regionalnu dostupnost i ukupni trošak. [Katalog modela Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) dobro je mjesto za usporedbu modela dostupnih na Azureu.

- **Višemodalnost**. Mnogi današnji modeli mogu obrađivati više od samog teksta. Neki prihvaćaju slike, zvuk ili videozapise kao ulaz; neki mogu pozivati alate; a specijalizirani modeli mogu generirati slike, zvuk ili videozapise. Primjerice, aktualni modeli OpenAI-ja podržavaju tekstualni i slikovni ulaz, modeli Gemini mogu podržavati tekstualni, kodni, slikovni, zvučni i video ulaz, ovisno o varijanti, a Llama 4 Scout i Maverick višemodalni su modeli otvorenih težina od samog početka. Prije izrade tijeka rada koji se oslanja na određeni model uvijek provjerite njegovu karticu modela kako biste saznali koje načine ulaza i izlaza podržava.

Odabirom modela dobivate određene osnovne mogućnosti, no one možda neće biti dovoljne. Često imate podatke specifične za svoju tvrtku o kojima nekako morate obavijestiti LLM. Postoji nekoliko različitih načina za to, a više o njima slijedi u narednim odjeljcima.

### Temeljni modeli nasuprot LLM-ovima

Pojam temeljni model [skovali su istraživači sa Stanforda](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst), a definirali su ga kao model umjetne inteligencije koji ispunjava određene kriterije, kao što su:

- **Treniraju se nenadziranim ili samonadziranim učenjem**, što znači da se treniraju na neoznačenim višemodalnim podacima i da za proces treniranja ne zahtijevaju ljudsko označavanje podataka.
- **Riječ je o vrlo velikim modelima**, koji se temelje na vrlo dubokim neuronskim mrežama treniranima na milijardama parametara.
- **Obično su namijenjeni tome da služe kao „temelj” za druge modele**, što znači da se mogu upotrijebiti kao polazišna točka za izradu drugih modela koji se nadograđuju na njih, što se može postići finim podešavanjem.

![Temeljni modeli nasuprot LLM-ovima](../../../translated_images/hr/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Izvor slike: [Osnovni vodič za temeljne modele i velike jezične modele | autor Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Da bismo dodatno pojasnili tu razliku, uzmimo ChatGPT kao povijesni primjer. Rane inačice ChatGPT-ja upotrebljavale su GPT-3.5 kao temeljni model. OpenAI je zatim upotrijebio podatke specifične za razgovore i tehnike usklađivanja kako bi stvorio prilagođenu inačicu koja je bolje funkcionirala u razgovornim scenarijima, primjerice u chatbotovima. Moderne usluge umjetne inteligencije često preusmjeravaju zahtjeve između nekoliko inačica modela, stoga naziv usluge i naziv temeljnog modela nisu uvijek isto.

![Temeljni model](../../../translated_images/hr/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Izvor slike: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Modeli otvorenih težina/otvorenog koda nasuprot vlasničkim modelima

LLM-ove je moguće kategorizirati i prema tome jesu li otvorenih težina, otvorenog koda ili vlasnički.

Modeli otvorenog koda i otvorenih težina omogućuju pregled, preuzimanje ili prilagodbu modelskih artefakata, no njihove se licence razlikuju. Neki su u potpunosti otvorenog koda, dok su drugi modeli otvorenih težina s ograničenjima upotrebe. Mogu biti korisni kada tvrtka treba veću kontrolu nad implementacijom, lokalitetom podataka, troškom ili prilagodbom. Međutim, timovi prije njihove upotrebe u produkciji i dalje moraju proučiti uvjete licence, troškove posluživanja, održavanje, sigurnosna ažuriranja i kvalitetu evaluacije. Primjeri uključuju [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), neke [modele Mistral](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst) i mnoge modele dostupne na platformi [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Vlasnički modeli u vlasništvu su pružatelja usluga i oni ih ugošćuju. Ti su modeli često optimizirani za upravljanu upotrebu u produkciji te mogu nuditi snažnu podršku, sigurnosne sustave, integraciju alata i skalabilnost. Međutim, korisnici obično ne mogu pregledati ni mijenjati težine modela, a uvjete pružatelja moraju proučiti s obzirom na privatnost, zadržavanje podataka, usklađenost i prihvatljivu upotrebu. Primjeri uključuju [modele OpenAI-ja](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst) i [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Ugradnje nasuprot generiranju slika, teksta i koda

LLM-ove je moguće kategorizirati i prema izlazu koji generiraju.

Ugradnje su skup modela koji mogu pretvoriti tekst u numerički oblik, koji se naziva ugradnja i predstavlja numerički prikaz ulaznog teksta. Ugradnje strojevima olakšavaju razumijevanje odnosa između riječi ili rečenica, a drugi ih modeli mogu upotrebljavati kao ulaz, primjerice modeli za klasifikaciju ili modeli za grupiranje koji postižu bolje rezultate na numeričkim podacima. Modeli za ugradnje često se upotrebljavaju za prijenosno učenje, pri kojem se model izrađuje za zamjenski zadatak za koji postoji obilje podataka, a zatim se težine modela (ugradnje) ponovno upotrebljavaju za druge nizvodne zadatke. Primjer ove kategorije su [ugradnje OpenAI-ja](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Ugradnja](../../../translated_images/hr/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Modeli za generiranje slika generiraju slike. Ti se modeli često upotrebljavaju za uređivanje, sintezu i pretvorbu slika. Često se treniraju na velikim skupovima podataka slika, kao što je [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), te se mogu upotrebljavati za generiranje novih slika ili uređivanje postojećih tehnikama kao što su popunjavanje, povećanje razlučivosti i kolorizacija. Primjeri uključuju [modele GPT Image](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [modele Stable Diffusion](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst) i modele Imagen.

![Generiranje slika](../../../translated_images/hr/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Modeli za generiranje teksta i koda generiraju tekst ili kod. Ti se modeli često upotrebljavaju za sažimanje teksta, prevođenje i odgovaranje na pitanja. Modeli za generiranje teksta često se treniraju na velikim skupovima tekstualnih podataka, kao što je [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), te se mogu upotrebljavati za generiranje novog teksta ili odgovaranje na pitanja. Modeli za generiranje koda, kao što je [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), često se treniraju na velikim skupovima podataka koda, primjerice s GitHuba, te se mogu upotrebljavati za generiranje novog koda ili ispravljanje grešaka u postojećem kodu.

![Generiranje teksta i koda](../../../translated_images/hr/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Enkoder-dekoder nasuprot samo dekoderu

Da bismo govorili o različitim vrstama arhitektura LLM-ova, poslužit ćemo se analogijom.

Zamislite da vam je voditelj dao zadatak da napišete kviz za učenike. Imate dva kolege; jedan je zadužen za izradu sadržaja, a drugi za njegov pregled.

Autor sadržaja nalik je modelu koji koristi samo dekoder: može pogledati temu, vidjeti što ste već napisali i zatim nastaviti generirati sadržaj na temelju tog konteksta. Vrlo je dobar u pisanju zanimljivog i informativnog sadržaja, no nije uvijek najbolji izbor kada je zadatak samo klasificirati, dohvatiti ili kodirati informacije. Primjeri obitelji modela koji koriste samo dekoder uključuju modele GPT i Llama.

Recenzent je nalik modelu koji koristi samo enkoder: pregledava napisani tečaj i odgovore, uočava odnos između njih i razumije kontekst, ali nije dobar u generiranju sadržaja. Primjer modela koji koristi samo enkoder jest BERT.

Zamislite da postoji i netko tko može izraditi i pregledati kviz; to je model enkoder-dekoder. Neki su primjeri BART i T5.

### Usluga nasuprot modelu

Sada razgovarajmo o razlici između usluge i modela. Usluga je proizvod koji nudi pružatelj usluga u oblaku i često predstavlja kombinaciju modela, podataka i drugih komponenti. Model je ključna komponenta usluge i često je riječ o temeljnom modelu, kao što je LLM.

Usluge su često optimizirane za produkcijsku upotrebu i putem grafičkog korisničkog sučelja obično ih je jednostavnije upotrebljavati od modela. Međutim, usluge nisu uvijek besplatne i za njihovu upotrebu može biti potrebna pretplata ili plaćanje, čime se dobiva pristup opremi i resursima vlasnika usluge, uz optimizaciju troškova i jednostavno skaliranje. Primjer usluge je [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), koja nudi tarifni plan plaćanja po potrošnji, što znači da se korisnicima naplaćuje razmjerno količini upotrebe usluge. Azure OpenAI Service uz mogućnosti modela nudi i sigurnost poslovne razine te okvir za odgovornu umjetnu inteligenciju.

Modeli su artefakti neuronskih mreža: parametri, težine, arhitektura, tokenizator i pripadajuća konfiguracija. Za lokalno pokretanje modela ili pokretanje u privatnom okruženju potrebni su odgovarajući hardver, infrastruktura za posluživanje, nadzor te kompatibilna licenca otvorenog koda/otvorenih težina ili komercijalna licenca. Modeli otvorenih težina kao što su Llama 4 ili modeli Mistral mogu se samostalno ugošćivati, no i dalje zahtijevaju računalnu snagu i operativno znanje.

## Testiranje i iterativno poboljšavanje performansi različitih modela na Azureu

Nakon što naš tim istraži trenutačni krajolik LLM-ova i pronađe nekoliko dobrih kandidata za svoje scenarije, sljedeći je korak njihovo testiranje na vlastitim podacima i radnim opterećenjima. Riječ je o iterativnom procesu koji se provodi eksperimentima i mjerenjima.
Većina modela koje smo spomenuli u prethodnim odlomcima (modeli OpenAI-ja, modeli otvorenih težina kao što su Llama 4 i Mistral te modeli s platforme Hugging Face) dostupni su u usluzi [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), prije poznat kao Azure AI Studio/Azure AI Foundry, jedinstvena je platforma na Azureu za izradu aplikacija i agenata umjetne inteligencije. Razvojnim inženjerima pomaže u upravljanju životnim ciklusom, od eksperimentiranja i evaluacije do implementacije, nadzora i upravljanja. Katalog modela u usluzi Microsoft Foundry korisniku omogućuje:

- Pronaći željeni temeljni model u katalogu, uključujući modele koje prodaje Azure te modele partnerskih i zajedničkih pružatelja usluga. Korisnici mogu filtrirati prema zadatku, pružatelju, licenci, mogućnosti implementacije ili nazivu.

![Katalog modela](../../../translated_images/hr/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Pregledati karticu modela, uključujući detaljan opis namjene i podataka za treniranje, primjere koda i rezultate evaluacije u internoj biblioteci evaluacija.

![Kartica modela](../../../translated_images/hr/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Usporediti mjerila uspješnosti različitih modela i skupova podataka dostupnih u industriji kako bi procijenili koji odgovara poslovnom scenariju, putem okna [Model Benchmarks](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst).

![Mjerila uspješnosti modela](../../../translated_images/hr/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Fino podesiti podržane modele na prilagođenim podacima za treniranje kako bi poboljšali performanse modela u određenom radnom opterećenju, koristeći mogućnosti eksperimentiranja i praćenja u usluzi Microsoft Foundry.

![Fino podešavanje modela](../../../translated_images/hr/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Implementirati izvorni unaprijed trenirani model ili fino podešenu inačicu na udaljenu krajnju točku za zaključivanje u stvarnom vremenu, koristeći upravljano računalstvo ili mogućnosti implementacije bez poslužitelja, kako bi ga aplikacije mogle upotrebljavati.

![Implementacija modela](../../../translated_images/hr/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Nisu svi modeli u katalogu trenutačno dostupni za fino podešavanje i/ili implementaciju uz plaćanje prema potrošnji. Pojedinosti o mogućnostima i ograničenjima modela potražite na kartici modela.

## Poboljšanje rezultata LLM-ova

S našim smo startup timom istražili različite vrste LLM-ova i platformu u oblaku (Microsoft Foundry) koja nam omogućuje usporedbu različitih modela, njihovu procjenu na testnim podacima, poboljšanje performansi i implementaciju na krajnjim točkama za zaključivanje.

No kada bi trebali razmotriti fino podešavanje modela umjesto korištenja prethodno istreniranog modela? Postoje li drugi pristupi za poboljšanje performansi modela za određena radna opterećenja?

Postoji nekoliko pristupa kojima se tvrtka može poslužiti kako bi od LLM-a dobila željene rezultate. Pri implementaciji LLM-a u produkcijsko okruženje možete odabrati različite vrste modela s različitim stupnjevima treniranja, uz različite razine složenosti, troškova i kvalitete. Ovo su neki od mogućih pristupa:

- **Inženjering upita s kontekstom**. Ideja je pružiti dovoljno konteksta u upitu kako biste dobili željene odgovore.

- **Generiranje potpomognuto dohvaćanjem, RAG**. Vaši podaci mogu se, primjerice, nalaziti u bazi podataka ili na web-krajnjoj točki. Da biste osigurali da se ti podaci ili njihov podskup uključe prilikom slanja upita, možete dohvatiti relevantne podatke i dodati ih korisnikovu upitu.

- **Fino podešen model**. U ovom ste slučaju dodatno istrenirali model na vlastitim podacima, što ga je učinilo preciznijim i prilagođenijim vašim potrebama, no to može biti skupo.

![Implementacija LLM-ova](../../../translated_images/hr/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Izvor slike: [Četiri načina na koja poduzeća implementiraju LLM-ove | Fiddler AI Blog](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Inženjering upita s kontekstom

Prethodno istrenirani LLM-ovi vrlo dobro obavljaju opće zadatke obrade prirodnog jezika, čak i kada im se zada kratak upit, poput rečenice koju treba dovršiti ili pitanja – takozvano učenje „bez primjera” (zero-shot).

Međutim, što korisnik bolje oblikuje upit detaljnim zahtjevom i primjerima – kontekstom – to će odgovor biti točniji i bliži korisnikovim očekivanjima. U tom slučaju govorimo o učenju „s jednim primjerom” (one-shot) ako upit uključuje samo jedan primjer, a o učenju „s nekoliko primjera” (few-shot) ako uključuje više primjera.
Inženjering upita s kontekstom najisplativiji je pristup za početak.

### Generiranje potpomognuto dohvaćanjem (RAG)

LLM-ovi su ograničeni na korištenje podataka upotrijebljenih tijekom treniranja za generiranje odgovora. To znači da ne znaju ništa o činjenicama koje su se dogodile nakon procesa treniranja te ne mogu pristupiti nejavnim informacijama (poput podataka tvrtke).
To se može riješiti pomoću RAG-a, tehnike koja nadopunjuje upit vanjskim podacima u obliku dijelova dokumenata, uzimajući u obzir ograničenja duljine upita. To podržavaju alati za vektorske baze podataka (poput [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)), koji dohvaćaju korisne dijelove iz različitih unaprijed definiranih izvora podataka i dodaju ih u kontekst upita.

Ova je tehnika vrlo korisna kada tvrtka nema dovoljno podataka, vremena ili resursa za fino podešavanje LLM-a, ali ipak želi poboljšati performanse za određeno radno opterećenje i smanjiti rizik od haluciniranih, zastarjelih ili nepotkrijepljenih odgovora.

### Fino podešen model

Fino podešavanje proces je koji se služi prijenosnim učenjem kako bi „prilagodio” model daljnjem zadatku ili rješavanju određenog problema. Za razliku od učenja s nekoliko primjera i RAG-a, ovaj proces rezultira stvaranjem novog modela s ažuriranim težinama i pomacima. Zahtijeva skup primjera za treniranje koji se sastoji od jednog ulaza (upita) i pripadajućeg izlaza (dovršetka).
To bi bio poželjan pristup ako:

- **Koristite manje modele specifične za zadatak**. Tvrtka želi fino podesiti manji model za usko definiran zadatak umjesto da opetovano šalje upite većem vrhunskom modelu, čime se dobiva isplativije i brže rješenje.

- **U obzir uzimate latenciju**. Latencija je važna za određeni slučaj upotrebe, pa nije moguće koristiti vrlo duge upite ili se broj primjera iz kojih bi model trebao učiti ne uklapa u ograničenje duljine upita.

- **Prilagođavate stabilno ponašanje**. Tvrtka ima mnogo visokokvalitetnih primjera i želi da model dosljedno slijedi obrazac zadatka, format izlaza, ton ili stil specifičan za domenu. Ako je glavni problem pristup novim činjenicama ili privatnim podacima koji se često mijenjaju, koristite RAG umjesto da se oslanjate samo na fino podešavanje.

### Istrenirani model

Treniranje LLM-a od početka nedvojbeno je najteži i najsloženiji pristup, koji zahtijeva ogromne količine podataka, stručne resurse i odgovarajuću računalnu snagu. Ovu opciju treba razmotriti samo u slučaju kada tvrtka ima slučaj upotrebe specifičan za određenu domenu i veliku količinu podataka povezanih s tom domenom.

## Provjera znanja

Koji bi pristup mogao biti dobar za poboljšanje rezultata dovršavanja LLM-a?

1. Inženjering upita s kontekstom
1. RAG
1. Fino podešen model

O: Sva tri pristupa mogu pomoći. Započnite s inženjeringom upita i kontekstom za brza poboljšanja, a koristite RAG kada su modelu potrebne aktualne činjenice ili privatni poslovni podaci. Odaberite fino podešavanje kada imate dovoljno visokokvalitetnih primjera i želite da model dosljedno slijedi zadatak, format, ton ili obrazac domene.

## 🚀 Izazov

Saznajte više o tome kako možete [koristiti RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) u svojoj tvrtki.

## Odličan posao, nastavite učiti

Nakon što završite ovu lekciju, pogledajte našu [kolekciju za učenje o generativnoj umjetnoj inteligenciji](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste nastavili širiti svoje znanje o generativnoj umjetnoj inteligenciji!

Prijeđite na lekciju 3, u kojoj ćemo pogledati kako [odgovorno stvarati uz generativnu umjetnu inteligenciju](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->