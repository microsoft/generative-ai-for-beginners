[![Odprtokodni modeli](../../../translated_images/sl/16-lesson-banner.6b56555e8404fda1.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/CuICgfuHFSg?si=x8SpFRUsIxM9dohN)

## Uvod

Svet odprtokodnih velikih jezikovnih modelov (LLM) je vznemirljiv in se nenehno razvija. Ta lekcija ponuja poglobljen vpogled v odprtokodne modele. Če iščete informacije o primerjavi lastniških in odprtokodnih modelov, obiščite lekcijo [»Raziskovanje in primerjava različnih LLM-jev«](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst). V tej lekciji bomo obravnavali tudi natančno prilagajanje, podrobnejšo razlago pa najdete v lekciji [»Natančno prilagajanje LLM-jev«](../18-fine-tuning/README.md?WT.mc_id=academic-105485-koreyst).

## Cilji učenja

- Spoznati odprtokodne modele
- Razumeti prednosti uporabe odprtokodnih modelov
- Raziskati odprte modele, ki so na voljo na Hugging Face in v katalogu modelov Microsoft Foundry

## Kaj so odprtokodni modeli?

Odprtokodna programska oprema je imela ključno vlogo pri razvoju tehnologije na različnih področjih. Organizacija Open Source Initiative (OSI) je določila [10 meril za programsko opremo](https://web.archive.org/web/20241126001143/https://opensource.org/osd?WT.mc_id=academic-105485-koreyst) za to, da jo je mogoče označiti kot odprtokodno. Izvorna koda mora biti javno dostopna pod licenco, ki jo je odobrila organizacija OSI.

Čeprav ima razvoj LLM-jev podobne elemente kot razvoj programske opreme, postopka nista povsem enaka. Zato v skupnosti veliko razpravljajo o opredelitvi odprte kode v kontekstu LLM-jev. Da bi bil model skladen s tradicionalno opredelitvijo odprte kode, bi morali biti javno dostopni naslednji podatki:

- Nabori podatkov, uporabljeni za učenje modela.
- Vse uteži modela, uporabljene med učenjem.
- Koda za vrednotenje.
- Koda za natančno prilagajanje.
- Vse uteži modela in metrike učenja.

Trenutno je le nekaj modelov, ki ustrezajo tem merilom. Model [OLMo, ki ga je ustvaril Allen Institute for Artificial Intelligence (AllenAI)](https://huggingface.co/allenai/OLMo-7B?WT.mc_id=academic-105485-koreyst) je eden od modelov, ki spadajo v to kategorijo.

V tej lekciji bomo v nadaljevanju uporabljali izraz »odprti modeli«, saj ob pisanju morda ne izpolnjujejo zgornjih meril.

## Prednosti odprtih modelov

**Zelo prilagodljivi** – Ker so odprti modeli izdani z obsežnimi informacijami o učenju, lahko raziskovalci in razvijalci spreminjajo njihovo notranjost. Tako je mogoče ustvariti zelo specializirane modele, natančno prilagojene za določeno nalogo ali področje raziskovanja. Primeri vključujejo generiranje kode, matematične operacije in biologijo.

**Stroški** – Strošek na žeton pri uporabi in uvajanju teh modelov je nižji kot pri lastniških modelih. Pri izdelavi aplikacij generativne umetne inteligence je treba pri uporabi teh modelov za svoj primer uporabe primerjati zmogljivost in ceno.

![Stroški modelov](../../../translated_images/sl/model-price.3f5a3e4d32ae00b4.webp?WT.mc_id=academic-105485-koreyst)
Vir: Artificial Analysis

**Prilagodljivost** – Delo z odprtimi modeli omogoča prilagodljivost pri uporabi različnih modelov ali njihovem kombiniranju. Primer tega so [pomočniki HuggingChat ](https://huggingface.co/chat?WT.mc_id=academic-105485-koreyst) kjer lahko uporabnik v uporabniškem vmesniku neposredno izbere uporabljeni model:

![Izbira modela](../../../translated_images/sl/choose-model.f095d15bbac92214.webp?WT.mc_id=academic-105485-koreyst)

## Raziskovanje različnih odprtih modelov

### Llama 2

[LLama2](https://huggingface.co/meta-llama?WT.mc_id=academic-105485-koreyst), ki ga je razvila družba Meta, je odprti model, optimiziran za aplikacije za klepet. To je posledica metode natančnega prilagajanja, pri kateri so uporabili veliko dialogov in povratnih informacij ljudi. S to metodo model ustvari več rezultatov, usklajenih s pričakovanji ljudi, kar zagotavlja boljšo uporabniško izkušnjo.

Nekaj primerov natančno prilagojenih različic modela Llama je [Japanese Llama](https://huggingface.co/elyza/ELYZA-japanese-Llama-2-7b?WT.mc_id=academic-105485-koreyst), specializiran za japonščino, in [Llama Pro](https://huggingface.co/TencentARC/LLaMA-Pro-8B?WT.mc_id=academic-105485-koreyst), izboljšana različica osnovnega modela.

### Mistral

[Mistral](https://huggingface.co/mistralai?WT.mc_id=academic-105485-koreyst) je odprti model, ki je posebej osredotočen na visoko zmogljivost in učinkovitost. Uporablja pristop mešanice strokovnjakov (Mixture-of-Experts), ki združuje skupino specializiranih strokovnih modelov v en sistem, v katerem se glede na vhodne podatke izberejo modeli za uporabo. S tem je računanje učinkovitejše, saj modeli obdelujejo le tiste vhodne podatke, za katere so specializirani.

Nekaj primerov natančno prilagojenih različic modela Mistral je [BioMistral](https://huggingface.co/BioMistral/BioMistral-7B?text=Mon+nom+est+Thomas+et+mon+principal?WT.mc_id=academic-105485-koreyst), ki je osredotočen na področje medicine, in [OpenMath Mistral](https://huggingface.co/nvidia/OpenMath-Mistral-7B-v0.1-hf?WT.mc_id=academic-105485-koreyst), ki izvaja matematične izračune.

### Falcon

[Falcon](https://huggingface.co/tiiuae?WT.mc_id=academic-105485-koreyst) je LLM, ki ga je ustvaril Technology Innovation Institute (**TII**). Model Falcon-40B je bil naučen na 40 milijardah parametrov in se je izkazal za zmogljivejšega od modela GPT-3 ob manjšem računalniškem proračunu. To je posledica uporabe algoritma FlashAttention in večpoizvedbene pozornosti (multiquery attention), ki zmanjšata porabo pomnilnika med sklepanjem. Zaradi krajšega časa sklepanja je Falcon-40B primeren za aplikacije za klepet.

Nekaj primerov natančno prilagojenih različic modela Falcon sta [OpenAssistant](https://huggingface.co/OpenAssistant/falcon-40b-sft-top1-560?WT.mc_id=academic-105485-koreyst), pomočnik, zgrajen na odprtih modelih, in [GPT4ALL](https://huggingface.co/nomic-ai/gpt4all-falcon?WT.mc_id=academic-105485-koreyst), ki zagotavlja večjo zmogljivost kot osnovni model.

## Kako izbrati

Za izbiro odprtega modela ni enega samega pravilnega odgovora. Dobro izhodišče je uporaba možnosti filtriranja po nalogi v katalogu modelov Microsoft Foundry. Tako boste lažje razumeli, za katere vrste nalog je bil model naučen. Hugging Face vzdržuje tudi lestvico LLM, ki prikazuje najzmogljivejše modele glede na določene metrike.

Če želite primerjati različne vrste LLM-jev, [Artificial Analysis](https://artificialanalysis.ai/?WT.mc_id=academic-105485-koreyst) ponuja še en odličen vir:

![Kakovost modelov](../../../translated_images/sl/model-quality.aaae1c22e00f7ee1.webp?WT.mc_id=academic-105485-koreyst)
Vir: Artificial Analysis

Če delate na konkretnem primeru uporabe, je lahko učinkovito poiskati natančno prilagojene različice, osredotočene na isto področje. Dobra praksa je tudi preizkusiti več odprtih modelov in preveriti, kako se obnesejo glede na vaša pričakovanja in pričakovanja vaših uporabnikov.

## Naslednji koraki

Najboljše pri odprtih modelih je, da lahko začnete delati z njimi precej hitro. Oglejte si [katalog modelov Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst), ki vključuje namensko zbirko Hugging Face z modeli, ki smo jih obravnavali tukaj.

## Učenje se tu ne konča – nadaljujte svojo pot

Po zaključku te lekcije si oglejte našo [zbirko učnih gradiv o generativni umetni inteligenci](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še naprej nadgrajujte svoje znanje o generativni umetni inteligenci!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->