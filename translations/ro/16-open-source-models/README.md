[![Modele open source](../../../translated_images/ro/16-lesson-banner.6b56555e8404fda1.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/CuICgfuHFSg?si=x8SpFRUsIxM9dohN)

## Introducere

Lumea LLM-urilor open source este captivantă și evoluează constant. Această lecție își propune să ofere o privire aprofundată asupra modelelor open source. Dacă doriți să aflați cum se compară modelele proprietare cu cele open source, consultați lecția [„Explorarea și compararea diferitelor LLM-uri”](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst). Această lecție va aborda și subiectul ajustării fine, însă o explicație mai detaliată poate fi găsită în lecția [„Ajustarea fină a LLM-urilor”](../18-fine-tuning/README.md?WT.mc_id=academic-105485-koreyst).

## Obiective de învățare

- Înțelegerea modelelor open source
- Înțelegerea beneficiilor utilizării modelelor open source
- Explorarea modelelor deschise disponibile pe Hugging Face și în catalogul de modele Microsoft Foundry

## Ce sunt modelele open source?

Software-ul open source a jucat un rol esențial în dezvoltarea tehnologiei în diverse domenii. Open Source Initiative (OSI) a definit [10 criterii pentru software](https://web.archive.org/web/20241126001143/https://opensource.org/osd?WT.mc_id=academic-105485-koreyst) pentru ca acesta să fie clasificat drept open source. Codul sursă trebuie să fie pus la dispoziție publică sub o licență aprobată de OSI.

Deși dezvoltarea LLM-urilor are elemente comune cu dezvoltarea software-ului, procesul nu este exact același. Acest lucru a generat numeroase discuții în comunitate cu privire la definiția open source în contextul LLM-urilor. Pentru ca un model să corespundă definiției tradiționale a termenului open source, următoarele informații ar trebui să fie disponibile public:

- Seturile de date utilizate pentru antrenarea modelului.
- Greutățile complete ale modelului, ca parte a procesului de antrenare.
- Codul pentru evaluare.
- Codul pentru ajustarea fină.
- Greutățile complete ale modelului și valorile parametrilor de antrenare.

În prezent, doar câteva modele îndeplinesc aceste criterii. Modelul [OLMo, creat de Allen Institute for Artificial Intelligence (AllenAI)](https://huggingface.co/allenai/OLMo-7B?WT.mc_id=academic-105485-koreyst) este unul dintre cele care se încadrează în această categorie.

În această lecție, ne vom referi în continuare la modele drept „modele deschise”, deoarece este posibil ca, la momentul redactării, acestea să nu îndeplinească criteriile de mai sus.

## Beneficiile modelelor deschise

**Foarte personalizabile** - Deoarece modelele deschise sunt lansate împreună cu informații detaliate despre antrenare, cercetătorii și dezvoltatorii pot modifica componentele interne ale modelului. Astfel, se pot crea modele foarte specializate, ajustate fin pentru o anumită sarcină sau un anumit domeniu de studiu. Câteva exemple sunt generarea de cod, operațiile matematice și biologia.

**Cost** - Costul per token pentru utilizarea și implementarea acestor modele este mai mic decât cel al modelelor proprietare. Atunci când creați aplicații de IA generativă, ar trebui să luați în considerare raportul dintre performanță și preț al acestor modele pentru cazul dvs. de utilizare.

![Costul modelului](../../../translated_images/ro/model-price.3f5a3e4d32ae00b4.webp?WT.mc_id=academic-105485-koreyst)
Sursa: Artificial Analysis

**Flexibilitate** - Utilizarea modelelor deschise vă oferă flexibilitatea de a folosi modele diferite sau de a le combina. Un exemplu în acest sens este [Asistenții HuggingChat ](https://huggingface.co/chat?WT.mc_id=academic-105485-koreyst) unde utilizatorul poate selecta direct din interfața de utilizare modelul folosit:

![Alegeți modelul](../../../translated_images/ro/choose-model.f095d15bbac92214.webp?WT.mc_id=academic-105485-koreyst)

## Explorarea diferitelor modele deschise

### Llama 2

[LLama2](https://huggingface.co/meta-llama?WT.mc_id=academic-105485-koreyst), dezvoltat de Meta, este un model deschis optimizat pentru aplicații de chat. Acest lucru se datorează metodei sale de ajustare fină, care a inclus o cantitate mare de dialoguri și feedback uman. Prin această metodă, modelul generează rezultate mai bine aliniate cu așteptările oamenilor, oferind astfel o experiență de utilizare mai bună.

Câteva exemple de versiuni Llama ajustate fin sunt [Japanese Llama](https://huggingface.co/elyza/ELYZA-japanese-Llama-2-7b?WT.mc_id=academic-105485-koreyst), specializat în japoneză, și [Llama Pro](https://huggingface.co/TencentARC/LLaMA-Pro-8B?WT.mc_id=academic-105485-koreyst), o versiune îmbunătățită a modelului de bază.

### Mistral

[Mistral](https://huggingface.co/mistralai?WT.mc_id=academic-105485-koreyst) este un model deschis care pune un accent deosebit pe performanță ridicată și eficiență. Acesta folosește abordarea Mixture-of-Experts, care combină un grup de modele specializate într-un singur sistem. În funcție de intrare, sunt selectate anumite modele. Astfel, calculele sunt mai eficiente, deoarece modelele procesează doar intrările pentru care sunt specializate.

Câteva exemple de versiuni Mistral ajustate fin sunt [BioMistral](https://huggingface.co/BioMistral/BioMistral-7B?text=Mon+nom+est+Thomas+et+mon+principal?WT.mc_id=academic-105485-koreyst), axat pe domeniul medical, și [OpenMath Mistral](https://huggingface.co/nvidia/OpenMath-Mistral-7B-v0.1-hf?WT.mc_id=academic-105485-koreyst), care efectuează calcule matematice.

### Falcon

[Falcon](https://huggingface.co/tiiuae?WT.mc_id=academic-105485-koreyst) este un LLM creat de Technology Innovation Institute (**TII**). Falcon-40B a fost antrenat cu 40 de miliarde de parametri și s-a dovedit a avea performanțe mai bune decât GPT-3, folosind mai puține resurse de calcul. Acest lucru se datorează utilizării algoritmului FlashAttention și a mecanismului de atenție multi-query, care reduc necesarul de memorie în timpul inferenței. Datorită timpului de inferență redus, Falcon-40B este potrivit pentru aplicații de chat.

Câteva exemple de versiuni Falcon ajustate fin sunt [OpenAssistant](https://huggingface.co/OpenAssistant/falcon-40b-sft-top1-560?WT.mc_id=academic-105485-koreyst), un asistent construit pe baza modelelor deschise, și [GPT4ALL](https://huggingface.co/nomic-ai/gpt4all-falcon?WT.mc_id=academic-105485-koreyst), care oferă performanțe mai bune decât modelul de bază.

## Cum să alegeți

Nu există un singur răspuns la întrebarea cum să alegeți un model deschis. Un bun punct de plecare este să folosiți filtrul după sarcină din catalogul de modele Microsoft Foundry. Acesta vă va ajuta să înțelegeți pentru ce tipuri de sarcini a fost antrenat modelul. Hugging Face menține, de asemenea, un clasament al LLM-urilor, care vă arată modelele cu cele mai bune performanțe pe baza anumitor indicatori.

Pentru a compara LLM-uri din diferite categorii, [Artificial Analysis](https://artificialanalysis.ai/?WT.mc_id=academic-105485-koreyst) este o altă resursă excelentă:

![Calitatea modelului](../../../translated_images/ro/model-quality.aaae1c22e00f7ee1.webp?WT.mc_id=academic-105485-koreyst)
Sursa: Artificial Analysis

Dacă lucrați la un anumit caz de utilizare, căutarea unor versiuni ajustate fin și axate pe același domeniu poate fi eficientă. O altă practică bună este să experimentați cu mai multe modele deschise pentru a vedea cum se comportă în raport cu așteptările dvs. și ale utilizatorilor dvs.

## Pașii următori

Cel mai bun lucru la modelele deschise este că puteți începe să le folosiți destul de repede. Consultați [catalogul de modele Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst), care include o colecție Hugging Face dedicată modelelor discutate aici.

## Procesul de învățare nu se oprește aici; continuați-vă parcursul

După ce terminați această lecție, consultați colecția noastră [de materiale de învățare despre IA generativă](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a vă aprofunda în continuare cunoștințele despre IA generativă!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->