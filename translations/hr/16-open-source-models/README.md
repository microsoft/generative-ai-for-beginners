[![Modeli otvorenog koda](../../../translated_images/hr/16-lesson-banner.6b56555e8404fda1.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/CuICgfuHFSg?si=x8SpFRUsIxM9dohN)

## Uvod

Svijet LLM-ova otvorenog koda uzbudljiv je i stalno se razvija. Cilj je ove lekcije pružiti detaljan pregled modela otvorenog koda. Ako vas zanima kako se vlasnički modeli uspoređuju s modelima otvorenog koda, pogledajte lekciju [„Istraživanje i usporedba različitih LLM-ova”](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst). Ova će lekcija obraditi i temu finog podešavanja, no detaljnije objašnjenje možete pronaći u lekciji [„Fino podešavanje LLM-ova”](../18-fine-tuning/README.md?WT.mc_id=academic-105485-koreyst).

## Ciljevi učenja

- Steći razumijevanje modela otvorenog koda
- Razumjeti prednosti rada s modelima otvorenog koda
- Istražiti otvorene modele dostupne u katalogu modela Hugging Facea i Microsoft Foundryja

## Što su modeli otvorenog koda?

Softver otvorenog koda odigrao je ključnu ulogu u razvoju tehnologije u različitim područjima. Open Source Initiative (OSI) definirala je [10 kriterija za softver](https://web.archive.org/web/20241126001143/https://opensource.org/osd?WT.mc_id=academic-105485-koreyst) koji se klasificira kao softver otvorenog koda. Izvorni kod mora biti javno dostupan pod licencom koju je odobrio OSI.

Iako razvoj LLM-ova ima sličnosti s razvojem softvera, postupak nije posve jednak. Zbog toga se u zajednici mnogo raspravlja o definiciji otvorenog koda u kontekstu LLM-ova. Da bi model bio usklađen s tradicionalnom definicijom otvorenog koda, sljedeće informacije trebale bi biti javno dostupne:

- Skupovi podataka upotrijebljeni za treniranje modela.
- Cjelovite težine modela kao dio postupka treniranja.
- Kôd za evaluaciju.
- Kôd za fino podešavanje.
- Cjelovite težine modela i metrike treniranja.

Trenutačno samo nekoliko modela zadovoljava te kriterije. Model [OLMo koji je razvio Allen Institute for Artificial Intelligence (AllenAI)](https://huggingface.co/allenai/OLMo-7B?WT.mc_id=academic-105485-koreyst) jedan je od modela koji pripadaju toj kategoriji.

U ovoj ćemo se lekciji nadalje služiti izrazom „otvoreni modeli”, jer u trenutku pisanja možda ne zadovoljavaju navedene kriterije.

## Prednosti otvorenih modela

**Izrazita prilagodljivost** – Budući da se otvoreni modeli objavljuju s detaljnim informacijama o treniranju, istraživači i razvojni inženjeri mogu mijenjati njihovu unutarnju strukturu. To omogućuje stvaranje vrlo specijaliziranih modela, fino podešenih za određeni zadatak ili područje istraživanja. Primjeri uključuju generiranje koda, matematičke operacije i biologiju.

**Cijena** – Cijena po tokenu za upotrebu i implementaciju tih modela niža je nego kod vlasničkih modela. Pri izradi generativnih aplikacija umjetne inteligencije pri radu s tim modelima valja usporediti njihove performanse i cijenu u odnosu na konkretan slučaj upotrebe.

![Cijena modela](../../../translated_images/hr/model-price.3f5a3e4d32ae00b4.webp?WT.mc_id=academic-105485-koreyst)
Izvor: Artificial Analysis

**Fleksibilnost** – Rad s otvorenim modelima omogućuje fleksibilnost pri upotrebi različitih modela ili njihovu kombiniranju. Primjer za to su [HuggingChat Assistants ](https://huggingface.co/chat?WT.mc_id=academic-105485-koreyst) u kojima korisnik može izravno u korisničkom sučelju odabrati model koji će se upotrebljavati:

![Odaberite model](../../../translated_images/hr/choose-model.f095d15bbac92214.webp?WT.mc_id=academic-105485-koreyst)

## Istraživanje različitih otvorenih modela

### Llama 2

[LLama2](https://huggingface.co/meta-llama?WT.mc_id=academic-105485-koreyst), koji je razvio Meta, otvoreni je model optimiziran za aplikacije temeljene na razgovoru. To je rezultat metode finog podešavanja koja je obuhvaćala veliku količinu dijaloga i ljudskih povratnih informacija. Tom metodom model daje više rezultata usklađenih s ljudskim očekivanjima, što pruža bolje korisničko iskustvo.

Neki primjeri fino podešenih verzija modela Llama uključuju [Japanese Llama](https://huggingface.co/elyza/ELYZA-japanese-Llama-2-7b?WT.mc_id=academic-105485-koreyst), specijaliziran za japanski jezik, i [Llama Pro](https://huggingface.co/TencentARC/LLaMA-Pro-8B?WT.mc_id=academic-105485-koreyst), poboljšanu verziju osnovnog modela.

### Mistral

[Mistral](https://huggingface.co/mistralai?WT.mc_id=academic-105485-koreyst) otvoreni je model s naglaskom na visoke performanse i učinkovitost. Upotrebljava pristup Mixture-of-Experts, koji objedinjuje skup specijaliziranih ekspertskih modela u jedan sustav, pri čemu se, ovisno o ulazu, odabiru modeli koji će se upotrijebiti. Time se računanje čini učinkovitijim jer se modeli bave samo ulazima za koje su specijalizirani.

Neki primjeri fino podešenih verzija modela Mistral uključuju [BioMistral](https://huggingface.co/BioMistral/BioMistral-7B?text=Mon+nom+est+Thomas+et+mon+principal?WT.mc_id=academic-105485-koreyst), usmjeren na medicinsko područje, i [OpenMath Mistral](https://huggingface.co/nvidia/OpenMath-Mistral-7B-v0.1-hf?WT.mc_id=academic-105485-koreyst), koji izvodi matematičke izračune.

### Falcon

[Falcon](https://huggingface.co/tiiuae?WT.mc_id=academic-105485-koreyst) je LLM koji je izradio Technology Innovation Institute (**TII**). Falcon-40B treniran je na 40 milijardi parametara i pokazalo se da uz manji računalni budžet postiže bolje rezultate od GPT-3. Tome pridonose algoritam FlashAttention i višestruka pažnja na upite, koji smanjuju potrebnu količinu memorije tijekom zaključivanja. Zahvaljujući kraćem vremenu zaključivanja, Falcon-40B prikladan je za aplikacije za razgovor.

Neki primjeri fino podešenih verzija modela Falcon jesu [OpenAssistant](https://huggingface.co/OpenAssistant/falcon-40b-sft-top1-560?WT.mc_id=academic-105485-koreyst), asistent izgrađen na otvorenim modelima, i [GPT4ALL](https://huggingface.co/nomic-ai/gpt4all-falcon?WT.mc_id=academic-105485-koreyst), koji pruža bolje performanse od osnovnog modela.

## Kako odabrati

Ne postoji jedan jedini odgovor na pitanje kako odabrati otvoreni model. Dobar je početak upotrijebiti značajku filtriranja prema zadatku u katalogu modela Microsoft Foundryja. Tako ćete lakše razumjeti za koje je vrste zadataka model treniran. Hugging Face također održava ljestvicu LLM-ova koja prikazuje modele s najboljim rezultatima prema određenim metrikama.

Želite li usporediti LLM-ove različitih vrsta, [Artificial Analysis](https://artificialanalysis.ai/?WT.mc_id=academic-105485-koreyst) još je jedan izvrstan izvor:

![Kvaliteta modela](../../../translated_images/hr/model-quality.aaae1c22e00f7ee1.webp?WT.mc_id=academic-105485-koreyst)
Izvor: Artificial Analysis

Ako radite na konkretnom slučaju upotrebe, učinkovito može biti potražiti fino podešene verzije usmjerene na isto područje. Dobra je praksa i isprobati više otvorenih modela kako biste vidjeli odgovaraju li njihovi rezultati vašim očekivanjima i očekivanjima vaših korisnika

## Sljedeći koraci

Najbolje je kod otvorenih modela to što možete vrlo brzo početi raditi s njima. Pogledajte [katalog modela Microsoft Foundryja](https://ai.azure.com?WT.mc_id=academic-105485-koreyst), u kojem se nalazi posebna zbirka Hugging Facea s modelima o kojima smo ovdje govorili.

## Učenje ne prestaje ovdje; nastavite svoje putovanje

Nakon što završite ovu lekciju, pogledajte našu [zbirku za učenje generativne umjetne inteligencije](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste nastavili širiti svoje znanje o generativnoj umjetnoj inteligenciji!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->