[![Modeli otvorenog koda](../../../translated_images/hr/18-lesson-banner.f30176815b1a5074.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/6UAwhL9Q-TQ?si=5jJd8yeQsCfJ97em)

# Fino ugađanje vašeg LLM-a

Upotreba velikih jezičnih modela za izradu generativnih AI aplikacija donosi nove izazove. Ključno je pitanje osigurati kvalitetu odgovora (točnost i relevantnost) sadržaja koji model generira za određeni korisnički zahtjev. U prethodnim smo lekcijama raspravljali o tehnikama kao što su inženjerstvo upita i generiranje prošireno dohvaćanjem, koje pokušavaju riješiti taj problem _izmjenom ulaznog upita_ postojećem modelu.

U današnjoj lekciji raspravljamo o trećoj tehnici, **finom ugađanju**, koja pokušava riješiti taj izazov _ponovnim treniranjem samog modela_ uz dodatne podatke. Zaronimo u pojedinosti.

## Ciljevi učenja

U ovoj se lekciji predstavlja koncept finog ugađanja unaprijed treniranih jezičnih modela, istražuju prednosti i izazovi tog pristupa te daju smjernice o tome kada i kako primijeniti fino ugađanje radi poboljšanja performansi generativnih AI modela.

Na kraju ove lekcije trebali biste moći odgovoriti na sljedeća pitanja:

- Što je fino ugađanje jezičnih modela?
- Kada je i zašto fino ugađanje korisno?
- Kako mogu fino ugoditi unaprijed trenirani model?
- Koja su ograničenja finog ugađanja?

Spremni? Započnimo.

## Ilustrirani vodič

Želite li prije nego što počnemo dobiti širu sliku o tome što ćemo obraditi? Pogledajte ovaj ilustrirani vodič koji opisuje put učenja u ovoj lekciji – od upoznavanja temeljnih koncepata i motivacije za fino ugađanje do razumijevanja postupka i najboljih praksi za provedbu zadatka finog ugađanja. Ovo je fascinantna tema za istraživanje, stoga ne zaboravite pogledati stranicu [Resursi](./RESOURCES.md?WT.mc_id=academic-105485-koreyst) za dodatne poveznice koje će vam pomoći u samostalnom učenju!

![Ilustrirani vodič za fino ugađanje jezičnih modela](../../../translated_images/hr/18-fine-tuning-sketchnote.11b21f9ec8a70346.webp?WT.mc_id=academic-105485-koreyst)

## Što je fino ugađanje jezičnih modela?

Po definiciji, veliki jezični modeli _unaprijed su trenirani_ na velikim količinama teksta iz različitih izvora, uključujući internet. Kao što smo naučili u prethodnim lekcijama, potrebne su nam tehnike kao što su _inženjerstvo upita_ i _generiranje prošireno dohvaćanjem_ kako bismo poboljšali kvalitetu odgovora modela na korisnička pitanja („upite”).

Popularna tehnika inženjerstva upita sastoji se u tome da se modelu pruži više smjernica o očekivanom odgovoru, bilo navođenjem _uputa_ (izričitih smjernica) ili _davanjem nekoliko primjera_ (neizravnih smjernica). To se naziva _učenje s nekoliko primjera_ no ima dva ograničenja:

- Ograničenja broja tokena u modelu mogu ograničiti broj primjera koje možete navesti i smanjiti učinkovitost.
- Trošak tokena u modelu može učiniti dodavanje primjera svakom upitu skupim i ograničiti fleksibilnost.

Fino ugađanje uobičajena je praksa u sustavima strojnog učenja, pri kojoj uzimamo unaprijed trenirani model i ponovno ga treniramo novim podacima kako bismo poboljšali njegovu izvedbu na određenom zadatku. U kontekstu jezičnih modela možemo fino ugoditi unaprijed trenirani model _pomno odabranim skupom primjera za određeni zadatak ili domenu primjene_ kako bismo izradili **prilagođeni model** koji može biti točniji i relevantniji za taj određeni zadatak ili domenu. Dodatna je prednost finog ugađanja to što može smanjiti broj primjera potrebnih za učenje s nekoliko primjera, čime se smanjuje upotreba tokena i povezani troškovi.

## Kada i zašto bismo trebali fino ugađati modele?

U _ovom_ kontekstu, kada govorimo o finom ugađanju, mislimo na **nadzirano** fino ugađanje, pri kojem se ponovno treniranje provodi **dodavanjem novih podataka** koji nisu bili dio izvornog skupa podataka za treniranje. To se razlikuje od pristupa nenadziranom finom ugađanju, pri kojem se model ponovno trenira na izvornim podacima, ali s drukčijim hiperparametrima.

Važno je zapamtiti da je fino ugađanje napredna tehnika za koju je potrebna određena razina stručnosti kako bi se postigli željeni rezultati. Ako se ne provede ispravno, možda neće donijeti očekivana poboljšanja, pa čak može i pogoršati performanse modela u ciljanoj domeni.

Dakle, prije nego što naučite „kako” fino ugoditi jezične modele, trebate znati „zašto” biste se odlučili za taj pristup i „kada” započeti postupak finog ugađanja. Najprije si postavite sljedeća pitanja:

- **Slučaj upotrebe**: Koji je vaš _slučaj upotrebe_ za fino ugađanje? Koji aspekt trenutačnog unaprijed treniranog modela želite poboljšati?
- **Alternative**: Jeste li isprobali _druge tehnike_ za postizanje željenih rezultata? Upotrijebite ih za uspostavu osnovne vrijednosti za usporedbu.
  - Inženjerstvo upita: Isprobajte tehnike kao što je upit s nekoliko primjera relevantnih odgovora na upite. Procijenite kvalitetu odgovora.
  - Generiranje prošireno dohvaćanjem: Pokušajte proširiti upite rezultatima dohvaćenima pretraživanjem svojih podataka. Procijenite kvalitetu odgovora.
- **Troškovi**: Jeste li utvrdili troškove finog ugađanja?
  - Mogućnost finog ugađanja – je li unaprijed trenirani model dostupan za fino ugađanje?
  - Uloženi trud – za pripremu podataka za treniranje te procjenu i doradu modela.
  - Računalni resursi – za izvođenje zadataka finog ugađanja i implementaciju fino ugađenog modela
  - Podaci – pristup dovoljnom broju kvalitetnih primjera kako bi fino ugađanje imalo učinka
- **Prednosti**: Jeste li potvrdili prednosti finog ugađanja?
  - Kvaliteta – je li fino ugađeni model nadmašio osnovni model?
  - Trošak – smanjuje li se upotreba tokena pojednostavnjenjem upita?
  - Proširivost – možete li osnovni model prilagoditi novim domenama?

Odgovori na ova pitanja trebali bi vam pomoći da odlučite je li fino ugađanje pravi pristup za vaš slučaj upotrebe. U idealnom slučaju, pristup je opravdan samo ako su koristi veće od troškova. Kada odlučite nastaviti, vrijeme je da razmislite o tome _kako_ možete fino ugoditi unaprijed trenirani model.

Želite li saznati više o postupku donošenja odluka? Pogledajte videozapis [Fino ugoditi ili ne fino ugoditi](https://www.youtube.com/watch?v=0Jo-z-MFxJs)

## Kako možemo fino ugoditi unaprijed trenirani model?

Za fino ugađanje unaprijed treniranog modela potrebno vam je:

- unaprijed trenirani model za fino ugađanje
- skup podataka za fino ugađanje
- okruženje za treniranje u kojem će se izvoditi zadatak finog ugađanja
- okruženje za hosting u koje ćete implementirati fino ugađeni model

## Fino ugađanje u Microsoft Foundryju

[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) današnje je mjesto na kojem u Azureu fino ugađate, implementirate i upravljate prilagođenim modelima (objedinjuje ono što su prije bili Azure OpenAI Studio i Azure AI Studio). Prije pokretanja zadatka korisno je razumjeti koje vam mogućnosti Foundry nudi i koje najbolje prakse platforma preporučuje. Foundry u pozadini upotrebljava **LoRA (prilagodbu niskog ranga)** za učinkovito fino ugađanje modela, što ubrzava treniranje i čini ga pristupačnijim od ponovnog treniranja svih težina.

### 1. korak: Odaberite tehniku treniranja

Foundry podržava tri tehnike finog ugađanja. **Započnite s SFT-om** – pokriva najširi raspon scenarija.

| Tehnika | Što radi | Kada je upotrijebiti |
| --- | --- | --- |
| **Nadzirano fino ugađanje (SFT)** | Trenira se na parovima primjera ulaza/i izlaza, kako bi model naučio generirati željene odgovore. | Zadani odabir za većinu zadataka: specijalizacija za domenu, izvedba zadatka, stil i ton, slijeđenje uputa te prilagodba jeziku. |
| **Izravna optimizacija preferencija (DPO)** | Uči iz parova _poželjnih i nepoželjnih_ odgovora kako bi se izlazi uskladili s ljudskim preferencijama. | Poboljšanje kvalitete, sigurnosti i usklađenosti odgovora kada imate komparativne povratne informacije. |
| **Fino ugađanje potkrepljivanjem (RFT)** | Upotrebljava signale nagrade od _ocjenjivača_ za optimizaciju složenih ponašanja učenjem potkrepljivanjem. | Domene s objektivnim odgovorima koje zahtijevaju intenzivno zaključivanje (matematika, kemija, fizika) s jasno određenim točnim/i netočnim odgovorima. Zahtijeva više stručnosti u ML-u. |

### 2. korak: Odaberite razinu treniranja

Foundry vam omogućuje odabir načina i mjesta izvođenja treniranja:

- **Standardno** – treniranje se izvodi u regiji vašeg resursa i jamči boravak podataka u toj regiji. Upotrijebite tu mogućnost kada podaci moraju ostati u određenoj regiji.
- **Globalno** – jeftinije je i brže ulazi u red čekanja jer koristi kapacitet izvan vaše regije (podaci i težine kopiraju se u regiju za treniranje). Dobar zadani odabir kada boravak podataka u određenoj regiji nije uvjet.
- **Za razvojne programere** – najniži trošak, uz upotrebu neiskorištenog kapaciteta i bez jamstava/SLA-a (zadaci se mogu prekinuti i nastaviti). Idealno za eksperimentiranje.

### 3. korak: Odaberite osnovni model

> **Prepreka životnog ciklusa (provjereno 11. prosinca 2026.):** Vježba `gpt-4.1-mini` SFT nije certificirana do **11. lipnja 2027.**. Azure odvojeno određuje povlačenje iz upotrebe za treniranje (najranije **14. travnja 2027.** za postojeće korisnike) od povlačenja iz upotrebe implementacije fino ugađenog modela (**14. listopada 2027.**). Samoposlužno fino ugađanje izravno putem OpenAI-ja prestaje **15. prosinca 2026.**. Zadržite cilj učenja SFT-a: model koji podržava inferenciju ili fino ugađanje potkrepljivanjem nije automatski zamjena za SFT. Prije pokretanja zadatka provjerite [pregled životnog ciklusa davatelja usluge](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) .

U [trenutačnoj tablici podrške za treniranje](https://learn.microsoft.com/azure/foundry/fine-tuning/overview?WT.mc_id=academic-105485-koreyst#supported-models) navedena je podrška za SFT, DPO i RFT za pojedine modele. Podrška za treniranje razlikuje se od podrške za posluživanje rezultata: datum povlačenja modela za inferenciju ne jamči podršku za treniranje.

OpenAI-jev `gpt-oss-20b` mogući je put za migraciju SFT-a, ali nije potvrđena zamjena. Foundry dokumentira upravljano treniranje s Data zone ili globalnim treniranjem te **isključivo globalnu standardnu implementaciju bez poslužitelja**; ne morate dodjeljivati GPU-ove za treniranje. Međutim, provjereni raspored povlačenja iz upotrebe ne potvrđuje vremenski okvir treniranja i posluživanja fino ugađenog modela do **11. lipnja 2027.**. Datum `gpt-oss-120b` ponude za inferenciju ne odnosi se na `gpt-oss-20b`.

Prije migracije bilježnice, osoba zadužena za održavanje mora potvrditi taj vremenski okvir životnog ciklusa, odgovarajući resurs i regiju za treniranje, pristup odabranom modelu te proračun za treniranje i posluživanje. U [vodiču za SFT u Pythonu](https://learn.microsoft.com/azure/foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst) opisana je Azureova API verzija v1 za prijenos podataka i pokretanje zadataka. Za migraciju je potreban i izričit korak implementacije prije inferencije; izravni ID fino ugađenog modela OpenAI-ja nije naziv implementacije u Azureu. Postojeću vježbu označite kao blokiranu dok se te provjere ne dovrše, umjesto da SFT neprimjetno zamijenite s RFT-om.

> Foundry nudi dva načina rada: **bez poslužitelja** (cijene temeljene na potrošnji, bez upravljanja kvotama GPU-a, za OpenAI i odabrane modele) i **upravljano računalno okruženje** (vlastiti virtualni strojevi putem Azure Machine Learninga, za najširi raspon modela). Većina bi korisnika trebala započeti s opcijom bez poslužitelja.

### Najbolje prakse za Foundry

- **Najprije uspostavite osnovnu vrijednost.** Izmjerite performanse osnovnog modela uz inženjerstvo upita i RAG _prije_ finog ugađanja kako biste mogli dokazati poboljšanje.
- **Započnite s malim pa povećavajte opseg.** Započnite s 50–100 kvalitetnih primjera kako biste potvrdili pristup, a zatim povećajte broj na više od 500 za produkcijsku upotrebu. Kvaliteta je važnija od količine – uklonite primjere niske kvalitete.
- **Ispravno oblikujte podatke.** Datoteke za treniranje i validaciju moraju biti u formatu JSONL, kodirane UTF-8 **s BOM-om**, i manje od 512 MB, uz format poruka za chat completions. Uvijek uključite datoteku za validaciju kako biste mogli pratiti prenaučenost.
- **Pri inferenciji zadržite sistemski upit za treniranje.** Pri pozivanju modela upotrijebite istu sistemsku poruku kao i tijekom treniranja.
- **Procijenite kontrolne točke – nemojte slijepo implementirati posljednju.** Foundry zadržava posljednje tri epohe kao kontrolne točke koje je moguće implementirati; odaberite onu koja najbolje generalizira prateći `train_loss` / `valid_loss` i točnost tokena.
- **Uz kvalitetu mjerite i trošak tokena** pri usporedbi fino ugađenog modela s osnovnim modelom.
- **Ponavljajte postupak uz kontinuirano fino ugađanje.** Već fino ugađeni model možete ponovno fino ugoditi novim podacima (podržano za modele OpenAI-ja).
- **Imajte na umu troškove hostinga.** Za implementirani prilagođeni model naplaćuje se satna naknada, a neaktivna se implementacija uklanja nakon 15 dana – uklonite sve što vam ne treba.

Prođite kroz cjeloviti vodič u [Prilagodba modela finim ugađanjem](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst), a kada budete spremni za druge tehnike, pogledajte vodiče za [DPO](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning-direct-preference-optimization?WT.mc_id=academic-105485-koreyst) i [RFT](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/reinforcement-fine-tuning?WT.mc_id=academic-105485-koreyst) .

## Fino ugađanje na djelu

Sljedeći resursi prikazuju tijek rada finog ugađanja s pomno odabranim skupovima podataka. Prije pokretanja plaćenog zadatka provjerite odgovaraju li model i usluga hostinga u svakom vodiču prethodno navedenom pregledu životnog ciklusa. Potreban vam je račun kod određenog davatelja usluge te pristup odgovarajućem modelu i skupovima podataka.

| Davatelj usluge     | Vodič                                                                                                                                                                       | Opis                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| OpenAI       | [Kako fino ugoditi modele za razgovor](https://github.com/openai/openai-cookbook/blob/main/examples/How_to_finetune_chat_models.ipynb?WT.mc_id=academic-105485-koreyst)                | Naučite fino ugoditi noviji OpenAI-jev model za razgovor za određenu domenu („pomoćnik za recepte”) pripremom podataka za treniranje, izvođenjem zadatka finog ugađanja i upotrebom fino ugađenog modela za inferenciju.                                                                                                                                                                                                                                              |
| Microsoft Foundry | [Prilagodba modela finim ugađanjem](https://learn.microsoft.com/azure/ai-foundry/openai/tutorials/fine-tune?WT.mc_id=academic-105485-koreyst) | Naučite fino ugoditi trenutačno podržani model kao što je `gpt-4.1-mini` **u Azureu** putem Microsoft Foundryja: pripremite i prenesite podatke za treniranje i validaciju, pokrenite zadatak finog ugađanja, a zatim implementirajte i upotrijebite novi model.                                                                                                                                                                                                                                                                 |
| Hugging Face | [Fino podešavanje LLM-ova uz Hugging Face](https://www.philschmid.de/fine-tune-llms-in-2024-with-trl?WT.mc_id=academic-105485-koreyst)                                               | Ovaj blog vodi vas kroz fino podešavanje jednog _otvorenog LLM-a_ (npr.: `CodeLlama 7B`) koristeći biblioteku [transformers](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) i [Transformer Reinforcement Learning (TRL)](https://huggingface.co/docs/trl/index?WT.mc_id=academic-105485-koreyst) s otvorenim [skupovima podataka](https://huggingface.co/docs/datasets/index?WT.mc_id=academic-105485-koreyst) na Hugging Faceu. |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🤗 AutoTrain | [Fino podešavanje LLM-ova uz AutoTrain](https://github.com/huggingface/autotrain-advanced/?WT.mc_id=academic-105485-koreyst)                                                         | AutoTrain (ili AutoTrain Advanced) biblioteka je za Python koju je razvio Hugging Face i koja omogućuje fino podešavanje za mnoge različite zadatke, uključujući fino podešavanje LLM-ova. AutoTrain je rješenje bez kodiranja, a fino podešavanje može se obaviti u vlastitom oblaku, na Hugging Face Spacesu ili lokalno. Podržava web-sučelje, CLI i treniranje putem konfiguracijskih datoteka yaml.                                                                               |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🦥 Unsloth | [Fino podešavanje LLM-ova uz Unsloth](https://github.com/unslothai/unsloth?WT.mc_id=academic-105485-koreyst)                                                         | Unsloth je okvir otvorenog koda koji podržava fino podešavanje LLM-ova i učenje potkrepljivanjem (RL). Unsloth pojednostavljuje lokalno treniranje, evaluaciju i implementaciju uz [bilježnice](https://github.com/unslothai/notebooks?WT.mc_id=academic-105485-koreyst). Podržava i pretvorbu teksta u govor (TTS), BERT i multimodalne modele. Za početak pročitajte njihov vodič korak po korak [Vodič za fino podešavanje LLM-ova](https://docs.unsloth.ai/get-started/fine-tuning-llms-guide).                                                                          |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
## Zadatak

Odaberite jedan od gore navedenih vodiča i prođite kroz njega. _Možda ćemo u ovom repozitoriju izraditi inačicu ovih vodiča u Jupyter Notebooksu, isključivo kao referencu. Najnovije verzije potražite izravno u izvornim materijalima_.

## Odlično odrađeno! Nastavite učiti.

Nakon što završite ovu lekciju, pogledajte našu zbirku [materijala za učenje o generativnoj umjetnoj inteligenciji](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste nastavili produbljivati svoje znanje o generativnoj umjetnoj inteligenciji!

Čestitamo!! Završili ste posljednju lekciju iz serije v2 ovog tečaja! Nastavite učiti i stvarati. \*\*Pogledajte stranicu [RESURSI](RESOURCES.md?WT.mc_id=academic-105485-koreyst) na kojoj se nalazi popis dodatnih prijedloga za ovu temu.

Naša serija lekcija v1 također je ažurirana novim zadacima i konceptima. Stoga odvojite trenutak za obnavljanje znanja – i svakako [podijelite svoja pitanja i povratne informacije](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst) kako biste nam pomogli poboljšati ove lekcije za zajednicu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->