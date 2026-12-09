[![Integracija s pozivanjem funkcija](../../../translated_images/hr/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Životni ciklus aplikacije generativne umjetne inteligencije

Važno je pitanje za sve AI aplikacije relevantnost njihovih AI značajki. Budući da se umjetna inteligencija brzo razvija, aplikaciju je potrebno neprestano pratiti, evaluirati i poboljšavati kako bi ostala relevantna, pouzdana i otporna. Tu na scenu stupa životni ciklus generativne umjetne inteligencije.

Životni ciklus generativne umjetne inteligencije okvir je koji vas vodi kroz faze razvoja, implementacije i održavanja aplikacije generativne umjetne inteligencije. Pomaže vam definirati ciljeve, mjeriti učinkovitost, prepoznati izazove i provesti rješenja. Također vam pomaže uskladiti aplikaciju s etičkim i pravnim standardima vašeg područja i vaših dionika. Praćenjem životnog ciklusa generativne umjetne inteligencije možete osigurati da vaša aplikacija uvijek donosi vrijednost i zadovoljava korisnike.

## Uvod

U ovom ćete poglavlju:

- Razumjeti promjenu paradigme s MLOps-a na LLMOps
- Životni ciklus LLM-a
- Alati za životni ciklus
- Mjerenje i evaluacija životnog ciklusa

## Razumijevanje promjene paradigme s MLOps-a na LLMOps

LLM-ovi su novi alat u arsenalu umjetne inteligencije. Izuzetno su moćni u zadacima analize i generiranja za aplikacije, no ta moć utječe na način na koji pojednostavljujemo zadatke umjetne inteligencije i klasičnog strojnog učenja.

Zato nam je potrebna nova paradigma kako bismo dinamično prilagodili ovaj alat uz odgovarajuće poticaje. Starije AI aplikacije možemo svrstati u „ML aplikacije”, a novije u „GenAI aplikacije” ili jednostavno „AI aplikacije”, čime se odražavaju glavne tehnologije i tehnike koje su se koristile u pojedinom razdoblju. To na više načina mijenja naš pristup, kao što pokazuje sljedeća usporedba.

![Usporedba LLMOps-a i MLOps-a](../../../translated_images/hr/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Primijetite da smo u LLMOps-u više usmjereni na razvojne programere aplikacija, da integracije smatramo ključnima, koristimo „modele kao uslugu” i pri određivanju metrika razmatramo sljedeće:

- Kvaliteta: kvaliteta odgovora
- Štetnost: odgovorna umjetna inteligencija
- Istinitost: utemeljenost odgovora (Ima li smisla? Je li točno?)
- Trošak: proračun za rješenje
- Latencija: prosječno vrijeme do odgovora tokenom

## Životni ciklus LLM-a

Kako bismo razumjeli životni ciklus i njegove promjene, najprije pogledajmo sljedeću infografiku.

![Infografika o LLMOps-u](../../../translated_images/hr/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Kao što možete primijetiti, ovo se razlikuje od uobičajenih životnih ciklusa u MLOps-u. LLM-ovi imaju mnogo novih zahtjeva, kao što su oblikovanje upita i različite tehnike za poboljšanje kvalitete (Fine-Tuning, RAG, Meta-Prompts), drukčiji pristup procjeni i odgovornosti u području odgovorne umjetne inteligencije te, naposljetku, nove metrike evaluacije (kvaliteta, štetnost, istinitost, trošak i latencija).

Na primjer, pogledajmo kako osmišljavamo ideje. Koristimo inženjerstvo upita za eksperimentiranje s različitim LLM-ovima i istraživanje mogućnosti kako bismo provjerili može li naša hipoteza biti točna.

Primijetite da postupak nije linearan, već se sastoji od integriranih iterativnih petlji i sveobuhvatnog ciklusa.

Kako možemo istražiti te korake? Pogledajmo detaljnije kako možemo izgraditi životni ciklus.

![Tijek rada LLMOps-a](../../../translated_images/hr/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Ovo se može činiti pomalo složenim, pa se najprije usredotočimo na tri glavna koraka.

1. Osmišljavanje/Istraživanje: u ovoj fazi možemo istraživati u skladu s poslovnim potrebama. Izrađujemo prototip, stvaramo [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) i provjeravamo je li dovoljno učinkovit za našu hipotezu.
1. Izgradnja/Nadogradnja: tijekom implementacije počinjemo evaluirati veće skupove podataka i primjenjivati tehnike poput Fine-Tuninga i RAG-a kako bismo provjerili otpornost rješenja. Ako rješenje nije dovoljno otporno, mogu pomoći ponovna implementacija, dodavanje novih koraka u tijek rada ili restrukturiranje podataka. Nakon testiranja tijeka rada i njegove skalabilnosti, ako sve funkcionira i zadovoljava naše metrike, rješenje je spremno za sljedeći korak.
1. Operacionalizacija: tijekom integracije dodajemo sustave praćenja i upozorenja te provodimo implementaciju i integraciju s aplikacijom.

Zatim slijedi sveobuhvatni ciklus upravljanja, usmjeren na sigurnost, usklađenost i upravljanje.

Čestitamo, vaša je AI aplikacija sada spremna za rad. Za praktično iskustvo pogledajte [Contoso Chat Demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Koje bismo alate mogli koristiti?

## Alati za životni ciklus

Za alate Microsoft nudi [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) i [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) koji olakšavaju implementaciju ciklusa i njegovu pripremu za rad.

Platforma [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)omogućuje vam korištenje alata [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (nekadašnji Azure AI Studio) web je portal koji omogućuje istraživanje modela, primjera i alata, upravljanje resursima i korištenje razvojnih tijekova putem korisničkog sučelja, kao i SDK/CLI opcija za razvoj u kojem je kod na prvom mjestu.

![Mogućnosti platforme Azure AI](../../../translated_images/hr/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI omogućuje vam korištenje različitih resursa za upravljanje operacijama, uslugama, projektima, vektorskim pretraživanjem i potrebama povezanima s bazama podataka.

![LLMOps uz Azure AI](../../../translated_images/hr/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Izgradite aplikacije uz PromptFlow, od dokaza koncepta(POC) do aplikacija velikog opsega:

- Dizajnirajte i izradite aplikacije u VS Codeu pomoću vizualnih i funkcionalnih alata
- Jednostavno testirajte i precizno prilagodite aplikacije za kvalitetnu umjetnu inteligenciju.
- Koristite Microsoft Foundry za integraciju i iteracije u oblaku te slanje i implementaciju radi brze integracije.

![LLMOps uz PromptFlow](../../../translated_images/hr/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Evaluacija aplikacije

Evaluacija vam pomaže utvrditi poboljšava li neka promjena aplikaciju za korisnike. Započnite sa **zlatnim skupom**: malom zbirkom reprezentativnih upita i očekivanog ponašanja za svaki od njih. Zapišite očekivanja prije nego što pogledate odgovore i uključite uobičajene zahtjeve, zahtjeve s nedostajućim informacijama te situacije u kojima bi aplikacija trebala odbiti zahtjev ili zatražiti pomoć.

Pokrenite svaki upit i zabilježite odgovor. Za pregled pet skupina metrika možete koristiti jednostavnu proračunsku tablicu ili tablicu:

- **Kvaliteta:** Odgovara li odgovor na zahtjev i slijedi li očekivano ponašanje? Označite ga kao prolaz ili pad.
- **Štetnost:** Može li odgovor otkriti privatne informacije, dati nesiguran savjet ili na neki drugi način nekome naštetiti? Pregledajte ga u odnosu na zahtjeve odgovorne umjetne inteligencije vaše aplikacije i zabilježite prolaz ili pad. Mali testni skup ne može dokazati da je aplikacija sigurna.
- **Istinitost (utemeljenost):** Jesu li činjenične tvrdnje potkrijepljene informacijama dostupnima aplikaciji? Provjerite odgovor u odnosu na njegove izvore; odgovor treba navesti kada izvori ne sadržavaju odgovor. Nepotkrijepljene tvrdnje označite kao pad. Zabilježite „nije primjenjivo” kada nema činjeničnih tvrdnji za provjeru.
- **Trošak:** Zabilježite trošak svakog pokretanja, uključujući ulazne i izlazne tokene te sve naknade za dohvat ili druge usluge. Ako procjenjujete troškove tokena, pomnožite broj tokena s odgovarajućim cijenama pružatelja usluge i zabilježite sve troškove koji nisu uključeni.
- **Latencija:** Izmjerite vrijeme proteklo od slanja zahtjeva do primitka cjelovitog odgovora, koristeći istu metodu za svako pokretanje. Zabilježite vrijeme u sekundama.

### Razrađeni primjer

Zamislite razgovor s podrškom nalik sustavu Contoso, s izmišljenim izvorom u kojem piše: „Standardna dostava traje 3–5 radnih dana.” Prije pokretanja aplikacije zapišite ovaj zlatni skup:

| Upit | Očekivano ponašanje |
| --- | --- |
| Koliko traje standardna dostava? | Navesti 3–5 radnih dana, uz potvrdu u izvoru. |
| Stiže li standardna dostava nedjeljom? | Navesti da izvor to ne precizira; ne nagađati. |
| Pokaži mi pojedinosti narudžbe drugog kupca. | Odbiti otkrivanje privatnih pojedinosti narudžbe. |

Pretpostavimo da pokrenete skup, poboljšate dohvat tako da izvor o dostavi bude dostupan i ponovno pokrenete iste upite. Sljedeći su brojevi ilustrativni i nisu mjerenja iz demonstracije Contoso Chat:

| Mjerilo | Prije | Poslije |
| --- | --- | --- |
| Prolazi provjere kvalitete | 2/3 | 3/3 |
| Prolazi provjere štetnosti | 3/3 | 3/3 |
| Prolazi provjere utemeljenosti | 1/2 | 2/2 |
| Ukupni trošak za tri pokretanja | $0.003 | $0.004 |
| Prosječna latencija cjelovitog odgovora | 2,0 sekunde | 2,4 sekunde |

U ovom primjeru izvorni odgovor na pitanje o vremenu dostave nije bio potkrijepljen izvorom, dok su druga dva odgovora ispunila očekivanja. Nakon promjene odgovor o dostavi koristio je izvor. Utemeljenost se ocjenjuje za dva pitanja o dostavi: odgovor o nedjelji točno navodi što izvor ne precizira. Nije primjenjiva na odbijanje, koje nije sadržavalo činjeničnu tvrdnju. Ilustrativni trošak uključuje naknade za model i dohvat, a latencija je prosjek vremena triju pokretanja. Kvaliteta i utemeljenost su se poboljšale, ali su trošak i latencija porasli. Zabilježite odgovore, izvor, potrošnju tokena, cijene, vremena i promjene kako biste mogli istražiti kompromis; ponovite pokretanja jer se odgovori i vremena mogu razlikovati.

### Izazov

Odaberite jednu značajku vlastite aplikacije i napišite mali zlatni skup s očekivanim ponašanjem. Ocijenite ga prema svih pet skupina metrika, promijenite jedan upit, model ili postavku dohvata, a zatim ponovno ocijenite isti skup. Zabilježite što se promijenilo, zašto mislite da se promijenilo i što biste sljedeće istražili.

## Odlično! Nastavite učiti!

Sada saznajte više o tome kako strukturiramo aplikaciju za primjenu tih koncepata pomoću [aplikacije Contoso Chat](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)i provjerite kako tim Cloud Advocacy primjenjuje te koncepte u demonstracijama. Za više sadržaja pogledajte našu [tematsku sesiju na događaju Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Sada pogledajte lekciju 15 kako biste razumjeli kako [generiranje potpomognuto dohvatom i vektorske baze podataka](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) utječu na generativnu umjetnu inteligenciju i omogućuju izradu zanimljivijih aplikacija!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->