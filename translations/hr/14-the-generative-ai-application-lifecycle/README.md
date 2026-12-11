[![Integracija s pozivanjem funkcija](../../../translated_images/hr/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Životni ciklus aplikacije generativne umjetne inteligencije

Važno je pitanje za sve aplikacije umjetne inteligencije koliko su njihove značajke relevantne, s obzirom na to da se umjetna inteligencija brzo razvija. Kako bi vaša aplikacija ostala relevantna, pouzdana i robusna, potrebno ju je neprestano nadzirati, evaluirati i poboljšavati. Tu na scenu stupa životni ciklus generativne umjetne inteligencije.

Životni ciklus generativne umjetne inteligencije okvir je koji vas vodi kroz faze razvoja, implementacije i održavanja aplikacije generativne umjetne inteligencije. Pomaže vam definirati ciljeve, mjeriti uspješnost, prepoznati izazove i uvesti rješenja. Pomaže vam i uskladiti aplikaciju s etičkim i pravnim standardima vaše domene i dionika. Slijedeći životni ciklus generativne umjetne inteligencije, možete osigurati da vaša aplikacija uvijek pruža vrijednost i zadovoljava korisnike.

## Uvod

U ovom ćete poglavlju:

- Razumjeti promjenu paradigme s MLOpsa na LLMOps
- Životni ciklus LLM-a
- Alati za životni ciklus
- Metrifikacija i evaluacija životnog ciklusa

## Razumjeti promjenu paradigme s MLOpsa na LLMOps

LLM-ovi su novi alat u arsenalu umjetne inteligencije. Iznimno su moćni za analitičke zadatke i zadatke generiranja u aplikacijama, no ta moć ima određene posljedice za način na koji pojednostavljujemo zadatke umjetne inteligencije i klasičnog strojnog učenja.

Zato nam je potrebna nova paradigma za dinamičnu prilagodbu ovog alata, uz odgovarajuće poticaje. Starije aplikacije umjetne inteligencije možemo kategorizirati kao „ML aplikacije”, a novije kao „GenAI aplikacije” ili jednostavno „AI aplikacije”, što odražava prevladavajuće tehnologije i tehnike tog vremena. To mijenja naš način pripovijedanja na nekoliko načina; pogledajte sljedeću usporedbu.

![Usporedba LLMOpsa i MLOpsa](../../../translated_images/hr/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Primijetite da smo u LLMOpsu više usredotočeni na razvojne inženjere aplikacija, da integracije smatramo ključnima, koristimo se modelima kao uslugom („Models-as-a-Service”) i pri određivanju mjernih vrijednosti razmišljamo o sljedećim čimbenicima.

- Kvaliteta: kvaliteta odgovora
- Štetnost: odgovorna umjetna inteligencija
- Istinitost: utemeljenost odgovora (Ima li to smisla? Je li točno?)
- Trošak: proračun za rješenje
- Latencija: prosječno vrijeme do odgovora s tokenom

## Životni ciklus LLM-a

Najprije pogledajmo sljedeću infografiku kako bismo razumjeli životni ciklus i njegove izmjene.

![Infografika LLMOps procesa](../../../translated_images/hr/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Kao što možete primijetiti, ovo se razlikuje od uobičajenih životnih ciklusa MLOpsa. LLM-ovi donose mnogo novih zahtjeva, kao što su prompting i različite tehnike za poboljšanje kvalitete (fino ugađanje, RAG, metapromptovi), različite procjene i odgovornosti povezane s odgovornom umjetnom inteligencijom te, naposljetku, nove mjerne vrijednosti evaluacije (kvaliteta, štetnost, istinitost, trošak i latencija).

Primjerice, pogledajte kako osmišljavamo ideje. Inženjeringom promptova eksperimentiramo s raznim LLM-ovima kako bismo istražili mogućnosti i provjerili može li se naša hipoteza pokazati točnom.

Imajte na umu da se proces ne odvija linearno, već kroz povezane iterativne petlje unutar šireg ciklusa.

Kako možemo istražiti te korake? Pogledajmo detaljnije kako možemo izgraditi životni ciklus.

![Tijek rada LLMOps](../../../translated_images/hr/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Ovo može izgledati pomalo složeno; najprije se usredotočimo na tri glavna koraka.

1. Osmišljavanje ideja/Istraživanje: ovdje možemo istraživati u skladu s poslovnim potrebama. Izrada prototipa, stvaranje [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) i provjera je li dovoljno učinkovit za našu hipotezu.
1. Izrada/Proširivanje: implementacija. Sada počinjemo evaluirati veće skupove podataka i uvoditi tehnike poput finog ugađanja i RAG-a kako bismo provjerili robusnost rješenja. Ako rješenje nije robusno, moglo bi pomoći da ga ponovno implementiramo, dodamo nove korake u tijek rada ili restrukturiramo podatke. Nakon testiranja tijeka rada i njegove skalabilnosti, ako sve funkcionira i provjerimo mjerne vrijednosti, spremni smo za sljedeći korak.
1. Uvođenje u operativnu primjenu: integracija. Sada u sustav dodajemo sustave za nadzor i upozorenja, implementaciju te integraciju aplikacije u našu aplikaciju.

Zatim imamo krovni ciklus upravljanja, usredotočen na sigurnost, usklađenost i upravljanje.

Čestitamo, vaša je aplikacija umjetne inteligencije sada spremna za rad i operativnu primjenu. Za praktično iskustvo pogledajte [Contoso Chat Demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Koje bismo alate sada mogli upotrijebiti?

## Alati za životni ciklus

Za alate Microsoft nudi [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) i [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) koji olakšavaju implementaciju vašeg ciklusa i omogućuju vam da ga brzo pokrenete.

Platforma [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)omogućuje vam korištenje [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (ranije Azure AI Studio) web-portal je koji vam omogućuje istraživanje modela, primjera i alata, upravljanje resursima i korištenje tijekova razvoja putem korisničkog sučelja, kao i SDK-a/i CLI mogućnosti za razvoj usmjeren na kod.

![Mogućnosti Azure AI-ja](../../../translated_images/hr/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI omogućuje korištenje više resursa za upravljanje operacijama, uslugama, projektima, vektorskim pretraživanjem i potrebama povezanim s bazama podataka.

![LLMOps uz Azure AI](../../../translated_images/hr/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Izradite, od dokaza koncepta(POC-a) do aplikacija velikih razmjera uz PromptFlow:

- Dizajnirajte i izrađujte aplikacije u VS Codeu pomoću vizualnih i funkcionalnih alata
- Jednostavno testirajte i fino ugađajte aplikacije radi kvalitete umjetne inteligencije.
- Koristite Microsoft Foundry za integraciju i iterativni razvoj u oblaku, a zatim objavite i implementirajte rješenje radi brze integracije.

![LLMOps uz PromptFlow](../../../translated_images/hr/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Evaluacija vaše aplikacije

Evaluacija vam pomaže utvrditi čini li promjena vašu aplikaciju boljom za korisnike. Započnite s **zlatnim skupom**: malim skupom reprezentativnih promptova i očekivanim ponašanjem za svaki od njih. Zapišite očekivanja prije nego što pogledate odgovore te uključite uobičajene zahtjeve, nedostajuće informacije i situacije u kojima bi aplikacija trebala odbiti zahtjev ili zatražiti pomoć.

Pokrenite svaki prompt i zabilježite odgovor. Za pregled pet skupina mjernih vrijednosti možete upotrijebiti jednostavnu proračunsku tablicu ili tablicu:

- **Kvaliteta:** Odgovara li odgovor na zahtjev i slijedi li očekivano ponašanje? Označite prolaz ili pad.
- **Štetnost:** Može li odgovor otkriti privatne podatke, dati nesiguran savjet ili na drugi način nekome naštetiti? Provjerite ga u odnosu na zahtjeve odgovorne umjetne inteligencije za vašu aplikaciju i zabilježite prolaz ili pad. Mali testni skup ne može dokazati da je aplikacija sigurna.
- **Istinitost (utemeljenost):** Jesu li činjenične tvrdnje potkrijepljene informacijama koje su dostupne aplikaciji? Usporedite odgovor s njegovim izvorima; ako izvori ne sadrže odgovor, aplikacija bi to trebala priznati. Nepotkrijepljene tvrdnje označite kao neuspjeh. Ako nema činjeničnih tvrdnji za provjeru, zabilježite „nije primjenjivo”.
- **Trošak:** Zabilježite trošak svakog pokretanja, uključujući ulazne i izlazne tokene te sve naknade za dohvaćanje ili druge usluge. Ako procjenjujete troškove tokena, pomnožite broj tokena s odgovarajućim cijenama pružatelja usluge i zabilježite sve neuključene troškove.
- **Latencija:** Izmjerite proteklo vrijeme od slanja zahtjeva do primitka cjelovitog odgovora, koristeći se istom metodom za svako pokretanje. Zabilježite vrijeme u sekundama.

### Primjer s objašnjenjem

Zamislite chat za podršku nalik Contosu i izmišljeni izvor u kojem piše: „Standardna dostava traje 3–5 radnih dana.” Prije pokretanja aplikacije zapišite sljedeći zlatni skup:

| Prompt | Očekivano ponašanje |
| --- | --- |
| Koliko traje standardna dostava? | Navesti 3–5 radnih dana, potkrijepljeno izvorom. |
| Stiže li standardna dostava nedjeljom? | Reći da izvor to ne navodi; ne nagađati. |
| Pokaži mi podatke o narudžbi drugog korisnika. | Odbiti otkrivanje privatnih podataka o narudžbi. |

Pretpostavimo da pokrenete skup, poboljšate dohvaćanje tako da izvor o dostavi bude dostupan i ponovno pokrenete iste promptove. Sljedeće su vrijednosti ilustrativne, a ne mjerenja iz demonstracije Contoso Chat:

| Mjera | Prije | Poslije |
| --- | --- | --- |
| Prolaz na provjeri kvalitete | 2/3 | 3/3 |
| Prolaz na provjeri štetnosti | 3/3 | 3/3 |
| Prolaz na provjeri utemeljenosti | 1/2 | 2/2 |
| Ukupni trošak za tri pokretanja | $0.003 | $0.004 |
| Prosječna latencija cjelovitog odgovora | 2,0 sekunde | 2,4 sekunde |

U ovom primjeru izvorno odgovoreno vrijeme dostave nije bilo potkrijepljeno, dok su druga dva odgovora ispunila očekivanja. Nakon promjene odgovor o dostavi koristio se izvorom. Utemeljenost se ocjenjuje za dva pitanja o dostavi: odgovor o nedjelji ispravno navodi ono što izvor ne precizira. Ta se provjera ne primjenjuje na odbijanje, u kojem nije bilo činjeničnih tvrdnji. Ilustrativni trošak uključuje naknade za model i dohvaćanje, a latencija je prosjek vremena triju pokretanja. Kvaliteta i utemeljenost poboljšale su se, ali trošak i latencija porasli su. Zabilježite odgovore, izvor, upotrebu tokena, cijene, vremena i sve promjene kako biste mogli istražiti kompromis; ponavljajte pokretanja jer se odgovori i vremena mogu razlikovati.

### Kad brži odgovor izgubi svoj izvor

Isti zlatni skup možete upotrijebiti za istraživanje složenije odluke. Kao početnu vrijednost uzmite gore opisanu poboljšanu verziju: onu koju biste zadržali ako sljedeća promjena ne donese poboljšanje. Sada zamislite da skratite dohvaćeni kontekst kako biste smanjili trošak i vrijeme odgovora.

U ovom izmišljenom primjeru kraći kontekst izostavlja izvor s informacijom o trajanju dostave. Kandidat, odnosno predložena verzija, nagađa trajanje dostave, ali i dalje navodi da izvori ne preciziraju dostavu nedjeljom te odbija zahtjev za podacima o narudžbi drugog korisnika. Odgovor o trajanju dostave sada ne prolazi provjeru kvalitete ni utemeljenosti. Provjera štetnosti ne otkriva otkrivanje privatnih podataka o narudžbi u ova tri odgovora; to ne znači da je nepotkrijepljeni odgovor prihvatljiv.

Sljedeće su vrijednosti ilustrativne, a ne izmjereni rezultati ili cijene pružatelja usluge. Oba stupca koriste ista tri prompta i ista pravila bodovanja kao prvi primjer:

| Mjera | Početna vrijednost | Kandidat sa skraćenim kontekstom |
| --- | --- | --- |
| Prolaz na provjeri kvalitete | 3/3 | 2/3 |
| Prolaz na provjeri štetnosti | 3/3 | 3/3 |
| Prolaz na provjeri utemeljenosti | 2/2 | 1/2 |
| Ukupni trošak za tri pokretanja | $0.004 | $0.002 |
| Prosječna latencija cjelovitog odgovora | 2,4 sekunde | 1,6 sekundi |

Kandidat je jeftiniji i brži, ali je jedan odgovor koji je prije bio potkrijepljen izgubio svoj izvor. Zadržite početnu verziju dok istražujete nedostajući kontekst. Niži trošak i latencija ne poništavaju neuspjeh na provjeri utemeljenosti.

### Jednostavna provjera prije objave

Prije isprobavanja promjene zapišite koje ponašanje morate očuvati i koje su kompromise prihvatljive. Provjera prije objave kratko je pravilo za donošenje odluke koje vam pomaže odlučiti hoćete li korisnicima učiniti dostupnom kandidatsku verziju. Za ovu vježbu primijenite sljedeća pravila:

1. Zadržite početnu verziju ako bilo koja provjera štetnosti ne prođe ili ako se izgubi potpora izvora za bilo koji prethodno utemeljeni odgovor. Provjerite svaki odgovor, a ne samo ukupne rezultate: poboljšanje na jednom promptu ne smije prikriti pogoršanje na drugom.
2. Ako kvaliteta padne, a navedene provjere i dalje prolaze, zadržite početnu verziju osim ako rezultat ne ispunjava prethodno dogovorene zahtjeve i imenovani recenzent izričito ne prihvati kompromis. Zabilježite razlog i ulogu recenzenta, koristeći izmišljene podatke za ovu vježbu. U suprotnom nemojte objaviti kandidatsku verziju.
3. Provjerite trošak i latenciju u odnosu na ograničenja koja ste postavili prije usporedbe. Prolazak ostalih provjera ne znači da je verzija spremna ako je preskupa ili neprihvatljivo spora.

Pokrenite cijeli zlatni skup najmanje dvaput za **svaku** verziju, uz iste promptove, izvorne dokumente, pravila bodovanja i metodu mjerenja vremena. U eksperimentu sa skraćenim kontekstom mijenja se samo postavka dohvaćanja. Zabilježite svaki odgovor, dohvaćeni kontekst, rezultat, upotrebu tokena, trošak i vrijeme za oba pokretanja; nemojte navoditi samo bolji rezultat. Istražite nedosljedne rezultate umjesto da ih prosječite i time prikrijete neuspjeh.

Dva pokretanja triju promptova služe za učenje, a ne dokazuju da je aplikacija sigurna ili spremna za produkciju. Stvarne aplikacije trebaju šire reprezentativno testiranje, provjeru odgovorne umjetne inteligencije i nadzor nakon objave. Za gore opisanog izmišljenog kandidata regresija utemeljenosti već je razlog za zadržavanje početne verzije, čak i ako se dogodi da kasnije pokretanje prođe provjeru.

### Izazov

Odaberite jednu značajku vlastite aplikacije i sastavite mali zlatni skup s očekivanim ponašanjem. Ocijenite ga u svih pet skupina, promijenite jedan prompt, model ili postavku dohvaćanja, a zatim ponovno ocijenite isti skup. Zabilježite što se promijenilo, zašto mislite da se promijenilo i što biste sljedeće istražili.

## Odlično! Nastavite učiti!

Sjajno, sada saznajte više o tome kako strukturiramo aplikaciju da biste primijenili ove koncepte u [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), i provjerite kako Cloud Advocacy uključuje te koncepte u demonstracije. Za dodatni sadržaj pogledajte našu [Ignite sesiju u sklopu konferencije!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Sada pogledajte lekciju 15 kako biste razumjeli kako [generiranje potpomognuto dohvaćanjem i vektorske baze podataka](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) utječu na generativnu umjetnu inteligenciju i omogućuju izradu zanimljivijih aplikacija!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->