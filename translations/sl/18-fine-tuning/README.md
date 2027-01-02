[![Odprtokodni modeli](../../../translated_images/sl/18-lesson-banner.f30176815b1a5074.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/6UAwhL9Q-TQ?si=5jJd8yeQsCfJ97em)

# Fino prilagajanje vašega LLM

Uporaba velikih jezikovnih modelov za gradnjo aplikacij generativne umetne inteligence prinaša nove izzive. Ključno vprašanje je zagotavljanje kakovosti odzivov (natančnosti in ustreznosti) vsebine, ki jo model ustvari za uporabnikovo zahtevo. V prejšnjih lekcijah smo obravnavali tehnike, kot sta inženiring pozivov in generiranje, podprto z iskanjem, ki poskušajo rešiti to težavo tako, da _spremenimo vhodni poziv_ obstoječemu modelu.

V današnji lekciji bomo obravnavali tretjo tehniko, **fino prilagajanje**, ki poskuša rešiti ta izziv tako, da _ponovno uči sam model_ z dodatnimi podatki. Poglobimo se v podrobnosti.

## Učni cilji

V tej lekciji boste spoznali koncept finega prilagajanja vnaprej naučenih jezikovnih modelov, raziskali prednosti in izzive tega pristopa ter dobili napotke, kdaj in kako uporabiti fino prilagajanje za izboljšanje delovanja svojih modelov generativne umetne inteligence.

Ob koncu te lekcije boste znali odgovoriti na naslednja vprašanja:

- Kaj je fino prilagajanje jezikovnih modelov?
- Kdaj in zakaj je fino prilagajanje uporabno?
- Kako lahko fino prilagodim vnaprej naučen model?
- Kakšne so omejitve finega prilagajanja?

Ste pripravljeni? Začnimo.

## Ilustrirani vodnik

Želite dobiti splošno predstavo o tem, kaj bomo obravnavali, še preden se lotimo lekcije? Oglejte si ta ilustrirani vodnik, ki predstavlja učno pot te lekcije – od spoznavanja temeljnih konceptov in razlogov za fino prilagajanje do razumevanja postopka in najboljših praks za izvedbo finega prilagajanja. To je zanimiva tema za raziskovanje, zato ne pozabite obiskati strani z [viri](./RESOURCES.md?WT.mc_id=academic-105485-koreyst) za dodatne povezave, ki vam bodo v pomoč pri samostojnem učenju!

![Ilustrirani vodnik za fino prilagajanje jezikovnih modelov](../../../translated_images/sl/18-fine-tuning-sketchnote.11b21f9ec8a70346.webp?WT.mc_id=academic-105485-koreyst)

## Kaj je fino prilagajanje jezikovnih modelov?

Veliki jezikovni modeli so po definiciji _vnaprej naučeni_ na velikih količinah besedil iz različnih virov, vključno z internetom. Kot smo spoznali v prejšnjih lekcijah, potrebujemo tehnike, kot sta _inženiring pozivov_ in _generiranje, podprto z iskanjem_ za izboljšanje kakovosti odgovorov modela na uporabnikova vprašanja oziroma (»pozive«).

Priljubljena tehnika inženiringa pozivov je, da modelu podamo dodatna navodila o tem, kaj pričakujemo v odgovoru, in sicer tako, da mu zagotovimo _navodila_ (izrecna navodila) ali _mu podamo nekaj primerov_ (posredna navodila). To se imenuje _učenje z malo primeri_ vendar ima dve omejitvi:

- Omejitve števila žetonov v modelu lahko omejijo število primerov, ki jih lahko podate, in zmanjšajo učinkovitost.
- Stroški žetonov v modelu lahko podražijo dodajanje primerov v vsak poziv in zmanjšajo prilagodljivost.

Fino prilagajanje je pogosta praksa v sistemih strojnega učenja, pri kateri vzamemo vnaprej naučen model in ga ponovno učimo z novimi podatki, da izboljšamo njegovo delovanje pri določeni nalogi. Pri jezikovnih modelih lahko vnaprej naučen model fino prilagodimo _z naborom skrbno izbranih primerov za določeno nalogo ali področje uporabe_ in ustvarimo **prilagojen model** ki je lahko natančnejši in ustreznejši za to določeno nalogo ali področje. Dodatna prednost finega prilagajanja je, da lahko zmanjša število primerov, potrebnih za učenje z malo primeri, s tem pa zmanjša porabo žetonov in povezane stroške.

## Kdaj in zakaj naj fino prilagodimo modele?

V _tem_ kontekstu z izrazom fino prilagajanje mislimo na **nadzorovano** fino prilagajanje, pri katerem model ponovno učimo tako, da **dodamo nove podatke** ki niso bili del izvirnega nabora podatkov za učenje. To se razlikuje od nenadzorovanega finega prilagajanja, pri katerem model ponovno učimo z izvirnimi podatki, vendar z drugačnimi hiperparametri.

Pomembno je vedeti, da je fino prilagajanje napredna tehnika, za katero je potrebno določeno strokovno znanje, da dosežemo želene rezultate. Če ga izvedemo nepravilno, morda ne bomo dosegli pričakovanih izboljšav, lahko pa celo poslabšamo delovanje modela na ciljnem področju.

Preden se naučite, »kako« fino prilagoditi jezikovne modele, morate vedeti, »zakaj« se odločiti za ta pristop in »kdaj« začeti postopek finega prilagajanja. Najprej si zastavite naslednja vprašanja:

- **Primer uporabe**: Kakšen je vaš _primer uporabe_ finega prilagajanja? Kateri vidik trenutnega vnaprej naučenega modela želite izboljšati?
- **Alternative**: Ste preizkusili _druge tehnike_ za doseganje želenih rezultatov? Uporabite jih za vzpostavitev osnovnega merila za primerjavo.
  - Inženiring pozivov: Preizkusite tehnike, kot je pozivanje z malo primeri ustreznih odzivov na pozive. Ocenite kakovost odzivov.
  - Generiranje, podprto z iskanjem: Pozive poskusite dopolniti z rezultati poizvedb, pridobljenimi z iskanjem po svojih podatkih. Ocenite kakovost odzivov.
- **Stroški**: Ste določili stroške finega prilagajanja?
  - Možnost prilagajanja – ali je vnaprej naučen model na voljo za fino prilagajanje?
  - Napori – za pripravo učnih podatkov ter ocenjevanje in izboljševanje modela.
  - Računski viri – za izvajanje opravil finega prilagajanja in uvajanje fino prilagojenega modela
  - Podatki – dostop do zadostnega števila kakovostnih primerov za učinkovito fino prilagajanje
- **Prednosti**: Ste potrdili prednosti finega prilagajanja?
  - Kakovost – ali je fino prilagojeni model presegel osnovno merilo?
  - Stroški – ali zmanjša porabo žetonov s poenostavitvijo pozivov?
  - Razširljivost – ali lahko osnovni model prilagodite za nova področja?

Z odgovori na ta vprašanja bi morali znati presoditi, ali je fino prilagajanje pravi pristop za vaš primer uporabe. V idealnem primeru je ta pristop smiseln le, če prednosti odtehtajo stroške. Ko se odločite nadaljevati, je čas, da premislite, _kako_ lahko fino prilagodite vnaprej naučen model.

Želite izvedeti več o postopku odločanja? Oglejte si [Fino prilagoditi ali ne fino prilagoditi](https://www.youtube.com/watch?v=0Jo-z-MFxJs)

## Kako lahko fino prilagodimo vnaprej naučen model?

Za fino prilagajanje vnaprej naučenega modela potrebujete:

- vnaprej naučen model za fino prilagajanje
- nabor podatkov za fino prilagajanje
- učno okolje za izvajanje opravila finega prilagajanja
- okolje za gostovanje, v katerem boste uvedli fino prilagojeni model

## Fino prilagajanje v Microsoft Foundry

[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) je okolje, kjer lahko danes v Azure fino prilagajate, uvajate in upravljate prilagojene modele (združuje nekdanja Azure OpenAI Studio in Azure AI Studio). Pred začetkom opravila je koristno razumeti možnosti, ki jih ponuja Foundry, in najboljše prakse, ki jih priporoča platforma. V ozadju Foundry za učinkovito fino prilagajanje modelov uporablja **LoRA (prilagoditev z nizkim rangom)** ki omogoča hitrejše in cenovno ugodnejše učenje kot ponovno učenje vseh uteži.

### 1. korak: Izberite tehniko učenja

Foundry podpira tri tehnike finega prilagajanja. **Začnite s SFT** – pokriva najširši nabor primerov uporabe.

| Tehnika | Kaj počne | Kdaj jo uporabiti |
| --- | --- | --- |
| **Nadzorovano fino prilagajanje (SFT)** | Uči se na parih primerov/vhodov in izhodov, da se model nauči ustvarjati želene odzive. | Privzeta izbira za večino opravil: specializacija za določeno področje, izboljšanje izvajanja nalog, slog in ton, upoštevanje navodil ter prilagajanje jeziku. |
| **Neposredna optimizacija preferenc (DPO)** | Uči se iz parov _zaželenih in manj zaželenih_ odzivov, da uskladi izhode s človeškimi preferencami. | Izboljšanje kakovosti, varnosti in usklajenosti odzivov, kadar imate primerjalne povratne informacije. |
| **Ojačitveno fino prilagajanje (RFT)** | Za optimizacijo kompleksnega vedenja z ojačitvenim učenjem uporablja signale nagrajevanja, ki jih podajo _ocenjevalci_ . | Področja z objektivnimi odgovori, ki zahtevajo zahtevno sklepanje (matematika, kemija, fizika) z jasno določenimi pravilnimi in/napačnimi odgovori. Zahteva več strokovnega znanja s področja strojnega učenja. |

### 2. korak: Izberite raven učenja

V Foundry lahko izberete, kako in kje bo potekalo učenje:

- **Standard** – uči se v regiji vašega vira in zagotavlja, da podatki ostanejo v njej. Uporabite ga, kadar morajo podatki ostati v določeni regiji.
- **Global** – zaradi uporabe zmogljivosti zunaj vaše regije omogoča cenejše uvrščanje v čakalno vrsto in krajši čas čakanja (podatki in uteži se kopirajo v regijo, v kateri poteka učenje). Dobra privzeta izbira, kadar lokalizacija podatkov ni zahtevana.
- **Developer** – najcenejša možnost, ki uporablja neizkoriščene zmogljivosti in nima jamstev glede zakasnitve/SLA (opravila je mogoče prekiniti in jih nato nadaljevati). Idealno za preizkušanje.

### 3. korak: Izberite osnovni model

> **Omejitev zaradi življenjskega cikla (preverjeno 11. decembra 2026):** Opravilo `gpt-4.1-mini` SFT ni potrjeno po datumu **11. junij 2027**. Azure ločuje ukinitev učenja, ki ne bo nastopila (pred **14. aprilom 2027** za obstoječe stranke,) od ukinitve uvajanja fino prilagojenih modelov (**14. oktobra 2027**). Samopostrežno fino prilagajanje OpenAI bo ukinjeno **15. decembra 2026**. Ohranite učni cilj SFT: model, ki podpira sklepanje ali ojačitveno fino prilagajanje, ni samodejno ustrezna zamenjava za SFT. Pred začetkom opravila preverite [pregled življenjskega cikla ponudnika](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) .

V [trenutni tabeli podpore za učenje](https://learn.microsoft.com/azure/foundry/fine-tuning/overview?WT.mc_id=academic-105485-koreyst#supported-models) so navedene podprte različice SFT, DPO in RFT za posamezne modele. Podpora za učenje se razlikuje od podpore za izvajanje: datum ukinitve modela za sklepanje ne zagotavlja, da bo učenje še vedno podprto.

Model OpenAI `gpt-oss-20b` je možna pot za prehod na SFT, ne pa potrjena zamenjava. Foundry dokumentira upravljano učenje z območjem Data zone ali Global ter uvajanje brezstrežniškega modela Global Standard **le**; za kar vam ni treba zagotoviti grafičnih procesorjev za učenje. Vendar preverjeni časovni načrt ukinjanja ne potrjuje, da bosta učenje tega modela in izvajanje fino prilagojenega modela podprta do **11. junija 2027**. Datum ponudbe za `gpt-oss-120b` sklepanje ne velja za `gpt-oss-20b`.

Pred selitvijo zvezka mora skrbnik potrditi trajanje podpore glede na življenjski cikel, ustrezen učni vir in regijo, dostop do izbranega modela ter proračun za učenje in izvajanje. V [priročniku za SFT v Pythonu](https://learn.microsoft.com/azure/foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst) je opisan API Azure v1 za nalaganje in opravila. Selitev zahteva tudi izrecen korak uvajanja pred sklepanjem; ID fino prilagojenega modela OpenAI ni ime uvajanja v Azure. Obstoječe vaje ne označite kot blokirane, dokler ta preverjanja niso zaključena, namesto da bi SFT neopazno zamenjali z RFT.

> Foundry ponuja dva načina: **brezstrežniško izvajanje** (obračunavanje glede na porabo, brez upravljanja kvot za grafične procesorje, OpenAI in izbrani modeli) ter **upravljano računalniško okolje** (lastni navidezni stroji prek Azure Machine Learning za najširši nabor modelov). Večina uporabnikov naj začne z brezstrežniškim izvajanjem.

### Najboljše prakse za Foundry

- **Najprej določite osnovno merilo.** Izmerite delovanje osnovnega modela z inženiringom pozivov in generiranjem, podprtim z iskanjem, _preden_ ga fino prilagodite, da boste lahko dokazali izboljšanje.
- **Začnite z majhnim obsegom in ga nato povečajte.** Za preverjanje pristopa začnite s 50–100 kakovostnimi primeri, nato pa za produkcijsko uporabo povečajte število na več kot 500. Kakovost je pomembnejša od količine – odstranite nekakovostne primere.
- **Pravilno oblikujte podatke.** Datoteki za učenje in validacijo morata biti v obliki JSONL, kodirani v UTF-8 **z oznako BOM**, in manjši od 512 MB ter uporabljati obliko sporočil za dopolnjevanje klepeta. Vedno vključite datoteko za validacijo, da lahko spremljate pretirano prilagajanje.
- **Pri sklepanju uporabite isti sistemski poziv kot pri učenju.** Pri klicu modela uporabite isto sistemsko sporočilo kot pri učenju.
- **Ocenite kontrolne točke – ne uvedite zadnje na slepo.** Foundry ohrani zadnje tri epohe kot kontrolne točke, ki jih je mogoče uvesti. Izberite tisto, ki se najbolje posplošuje, tako da spremljate `train_loss` / `valid_loss` in natančnost žetonov.
- **Poleg kakovosti merite tudi stroške žetonov** pri primerjavi fino prilagojenega modela z osnovnim merilom.
- **Postopek ponavljajte z nenehnim finim prilagajanjem.** Že fino prilagojen model lahko fino prilagodite z novimi podatki (podprto za modele OpenAI).
- **Upoštevajte stroške gostovanja.** Za uveden prilagojen model se zaračunava urna postavka, neaktivna uvedba pa se po 15 dneh odstrani – počistite vse, česar ne potrebujete.

Oglejte si podroben vodnik od začetka do konca v razdelku [Prilagodite model s finim prilagajanjem](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst)in vodnika za [DPO](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning-direct-preference-optimization?WT.mc_id=academic-105485-koreyst) ter [RFT](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/reinforcement-fine-tuning?WT.mc_id=academic-105485-koreyst) ko boste pripravljeni preizkusiti druge tehnike.

## Fino prilagajanje v praksi

Naslednji viri prikazujejo potek finega prilagajanja z izbranimi nabori podatkov. Pred začetkom plačljivega opravila glede na zgornji pregled življenjskega cikla preverite model in storitev gostovanja za vsako vadnico. Potrebujete račun pri konkretnem ponudniku ter dostop do ustreznega modela in naborov podatkov.

| Ponudnik     | Vadnica                                                                                                                                                                       | Opis                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| OpenAI       | [Kako fino prilagoditi modele za klepet](https://github.com/openai/openai-cookbook/blob/main/examples/How_to_finetune_chat_models.ipynb?WT.mc_id=academic-105485-koreyst)                | Naučite se fino prilagoditi novejši model OpenAI za klepet za določeno področje, (»pomočnik za recepte«) tako da pripravite učne podatke, zaženete opravilo finega prilagajanja in uporabite fino prilagojeni model za sklepanje.                                                                                                                                                                                                                                              |
| Microsoft Foundry | [Prilagodite model s finim prilagajanjem](https://learn.microsoft.com/azure/ai-foundry/openai/tutorials/fine-tune?WT.mc_id=academic-105485-koreyst) | Naučite se fino prilagoditi trenutno podprt model, kot je `gpt-4.1-mini` **v Azure** z Microsoft Foundry: pripravite in naložite učne podatke ter podatke za validacijo, zaženite opravilo finega prilagajanja ter nato uvedite in uporabite novi model.                                                                                                                                                                                                                                                                 |
| Hugging Face | [Fino prilagajanje LLM-ov s Hugging Face](https://www.philschmid.de/fine-tune-llms-in-2024-with-trl?WT.mc_id=academic-105485-koreyst)                                               | Ta objava na blogu vas vodi skozi fino prilagajanje _odprtega LLM-a_ (npr.: `CodeLlama 7B`) z uporabo knjižnice [transformers](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) in [Transformer Reinforcement Learning (TRL)](https://huggingface.co/docs/trl/index?WT.mc_id=academic-105485-koreyst) z odprtimi [nabori podatkov](https://huggingface.co/docs/datasets/index?WT.mc_id=academic-105485-koreyst) na Hugging Face. |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🤗 AutoTrain | [Fino prilagajanje LLM-ov z AutoTrain](https://github.com/huggingface/autotrain-advanced/?WT.mc_id=academic-105485-koreyst)                                                         | AutoTrain (ali AutoTrain Advanced) je knjižnica za Python, ki jo je razvilo podjetje Hugging Face in omogoča fino prilagajanje za številne različne naloge, vključno s finim prilagajanjem LLM-ov. AutoTrain je rešitev brez kodiranja, fino prilagajanje pa lahko izvajate v svojem oblaku, v storitvi Hugging Face Spaces ali lokalno. Podpira spletni grafični uporabniški vmesnik, vmesnik ukazne vrstice in učenje prek konfiguracijskih datotek yaml.                                                                               |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🦥 Unsloth | [Fino prilagajanje LLM-ov z Unsloth](https://github.com/unslothai/unsloth?WT.mc_id=academic-105485-koreyst)                                                         | Unsloth je odprtokodno ogrodje, ki podpira fino prilagajanje LLM-ov in učenje s spodbujevanjem (RL). Unsloth poenostavi lokalno učenje, vrednotenje in uvajanje z že pripravljenimi [beležnicami](https://github.com/unslothai/notebooks?WT.mc_id=academic-105485-koreyst). Podpira tudi pretvorbo besedila v govor (TTS), modele BERT in večmodalne modele. Za začetek preberite njihov vodnik po korakih [Vodnik za fino prilagajanje LLM-ov](https://docs.unsloth.ai/get-started/fine-tuning-llms-guide).                                                                          |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
## Naloga

Izberite enega od zgornjih vodičev in mu sledite. _Različico teh vodičev bomo morda za referenco ponovili v beležnicah Jupyter v tem repozitoriju. Za najnovejše različice uporabite neposredno izvirne vire_.

## Odlično opravljeno! Nadaljujte z učenjem.

Po zaključku te lekcije si oglejte našo zbirko [učnih gradiv o generativni umetni inteligenci](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še poglobite svoje znanje o generativni umetni inteligenci!

Čestitke!! Zaključili ste zadnjo lekcijo iz serije v2 za ta tečaj! Ne prenehajte se učiti in ustvarjati. \*\*Oglejte si [VIRI](RESOURCES.md?WT.mc_id=academic-105485-koreyst) za seznam dodatnih predlogov prav za to temo.

Posodobljena je bila tudi naša serija lekcij v1, ki zdaj vključuje več nalog in konceptov. Zato si vzemite trenutek in obnovite svoje znanje – in prosimo, [delite svoja vprašanja in povratne informacije](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst) ter nam tako pomagajte izboljšati te lekcije za skupnost.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->