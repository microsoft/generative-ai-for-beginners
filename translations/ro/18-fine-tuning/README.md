[![Modele cu sursă deschisă](../../../translated_images/ro/18-lesson-banner.f30176815b1a5074.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/6UAwhL9Q-TQ?si=5jJd8yeQsCfJ97em)

# Ajustarea fină a LLM-ului tău

Utilizarea modelelor lingvistice mari pentru a crea aplicații de IA generativă vine cu noi provocări. O problemă-cheie este asigurarea calității răspunsurilor (acurateței și relevanței) conținutului generat de model pentru o anumită solicitare a utilizatorului. În lecțiile anterioare, am discutat tehnici precum ingineria prompturilor și generarea augmentată prin recuperare, care încearcă să rezolve problema prin _modificarea intrării promptului_ modelului existent.

În lecția de astăzi, discutăm o a treia tehnică, **ajustarea fină**, care încearcă să abordeze provocarea prin _reantrenarea modelului propriu-zis_ cu date suplimentare. Să analizăm detaliile.

## Obiective de învățare

Această lecție prezintă conceptul de ajustare fină a modelelor lingvistice preantrenate, explorează beneficiile și provocările acestei abordări și oferă îndrumări privind când și cum să folosiți ajustarea fină pentru a îmbunătăți performanța modelelor voastre de IA generativă.

La finalul acestei lecții, ar trebui să puteți răspunde la următoarele întrebări:

- Ce este ajustarea fină a modelelor lingvistice?
- Când și de ce este utilă ajustarea fină?
- Cum pot ajusta fin un model preantrenat?
- Care sunt limitările ajustării fine?

Sunteți gata? Să începem.

## Ghid ilustrat

Vreți să vedeți imaginea de ansamblu a subiectelor pe care le vom aborda înainte de a începe? Consultați acest ghid ilustrat, care descrie parcursul de învățare al acestei lecții — de la învățarea conceptelor de bază și a motivației pentru ajustarea fină până la înțelegerea procesului și a celor mai bune practici pentru realizarea acesteia. Este un subiect fascinant de explorat, așa că nu uitați să consultați pagina de [Resurse](./RESOURCES.md?WT.mc_id=academic-105485-koreyst) pentru linkuri suplimentare care să vă susțină parcursul de învățare individuală!

![Ghid ilustrat pentru ajustarea fină a modelelor lingvistice](../../../translated_images/ro/18-fine-tuning-sketchnote.11b21f9ec8a70346.webp?WT.mc_id=academic-105485-koreyst)

## Ce este ajustarea fină a modelelor lingvistice?

Prin definiție, modelele lingvistice mari sunt _preantrenate_ pe cantități mari de text provenite din surse diverse, inclusiv de pe internet. După cum am învățat în lecțiile anterioare, avem nevoie de tehnici precum _ingineria prompturilor_ și _generarea augmentată prin recuperare_ pentru a îmbunătăți calitatea răspunsurilor modelului la întrebările utilizatorului, numite („prompturi”).

O tehnică populară de inginerie a prompturilor presupune să-i oferim modelului mai multe îndrumări despre răspunsul așteptat, fie prin furnizarea de _instrucțiuni_ (îndrumări explicite) fie prin _oferirea câtorva exemple_ (îndrumări implicite). Aceasta se numește _învățare few-shot_ dar are două limitări:

- Limitele de tokenuri ale modelului pot restricționa numărul de exemple pe care le puteți oferi și pot reduce eficacitatea.
- Costurile tokenurilor modelului pot face costisitoare adăugarea de exemple la fiecare prompt și pot limita flexibilitatea.

Ajustarea fină este o practică obișnuită în sistemele de învățare automată, în care preluăm un model preantrenat și îl reantrenăm cu date noi pentru a-i îmbunătăți performanța într-o anumită sarcină. În cazul modelelor lingvistice, putem ajusta fin modelul preantrenat _cu un set selectat cu grijă de exemple pentru o anumită sarcină sau un anumit domeniu de aplicație_ pentru a crea un **model personalizat** care poate fi mai exact și mai relevant pentru sarcina sau domeniul respectiv. Un beneficiu suplimentar al ajustării fine este că poate reduce și numărul de exemple necesare pentru învățarea few-shot, reducând utilizarea tokenurilor și costurile aferente.

## Când și de ce ar trebui să ajustăm fin modelele?

În _acest_ context, când vorbim despre ajustarea fină, ne referim la ajustarea fină **supravegheată** în care reantrenarea se face prin **adăugarea de date noi** care nu făceau parte din setul de date original de antrenare. Aceasta diferă de o abordare de ajustare fină nesupravegheată, în care modelul este reantrenat pe datele originale, dar cu hiperparametri diferiți.

Cel mai important lucru de reținut este că ajustarea fină este o tehnică avansată, care necesită un anumit nivel de expertiză pentru a obține rezultatele dorite. Dacă este efectuată incorect, este posibil să nu ofere îmbunătățirile așteptate și chiar să degradeze performanța modelului în domeniul vizat.

Așadar, înainte să învățați „cum” să ajustați fin modelele lingvistice, trebuie să știți „de ce” ar trebui să alegeți această cale și „când” să începeți procesul de ajustare fină. Începeți prin a vă pune următoarele întrebări:

- **Scenariu de utilizare**: Care este _scenariul vostru de utilizare_ pentru ajustarea fină? Ce aspect al modelului preantrenat actual doriți să îmbunătățiți?
- **Alternative**: Ați încercat _alte tehnici_ pentru a obține rezultatele dorite? Folosiți-le pentru a crea un punct de referință pentru comparație.
  - Ingineria prompturilor: Încercați tehnici precum prompturile few-shot cu exemple de răspunsuri relevante la prompturi. Evaluați calitatea răspunsurilor.
  - Generarea augmentată prin recuperare: Încercați să augmentați prompturile cu rezultatele interogărilor obținute prin căutarea în datele voastre. Evaluați calitatea răspunsurilor.
- **Costuri**: Ați identificat costurile ajustării fine?
  - Posibilitatea de ajustare — modelul preantrenat este disponibil pentru ajustare fină?
  - Efort — pentru pregătirea datelor de antrenare și evaluarea și rafinarea modelului.
  - Calcul — pentru rularea operațiilor de ajustare fină și implementarea modelului ajustat fin
  - Date — acces la suficiente exemple de calitate pentru ca ajustarea fină să aibă efect
- **Beneficii**: Ați confirmat beneficiile ajustării fine?
  - Calitate — modelul ajustat fin a depășit punctul de referință?
  - Cost — reduce utilizarea tokenurilor prin simplificarea prompturilor?
  - Extensibilitate — puteți reutiliza modelul de bază pentru domenii noi?

Răspunzând la aceste întrebări, ar trebui să puteți decide dacă ajustarea fină este abordarea potrivită pentru scenariul vostru de utilizare. În mod ideal, abordarea este justificată doar dacă beneficiile depășesc costurile. După ce decideți să continuați, este timpul să vă gândiți la _cum_ puteți ajusta fin modelul preantrenat.

Vreți să aflați mai multe despre procesul de luare a deciziilor? Urmăriți [Ajustare fină sau nu](https://www.youtube.com/watch?v=0Jo-z-MFxJs)

## Cum putem ajusta fin un model preantrenat?

Pentru a ajusta fin un model preantrenat, aveți nevoie de:

- un model preantrenat de ajustat fin
- un set de date pentru ajustarea fină
- un mediu de antrenare în care să rulați operația de ajustare fină
- un mediu de găzduire pentru a implementa modelul ajustat fin

## Ajustarea fină în Microsoft Foundry

[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) este locul în care ajustați fin, implementați și gestionați astăzi modele personalizate în Azure (reunește funcționalitățile oferite anterior de Azure OpenAI Studio și Azure AI Studio). Înainte de a începe o operație, este util să înțelegeți opțiunile oferite de Foundry și cele mai bune practici recomandate de platformă. În culise, Foundry folosește **LoRA (adaptarea de rang scăzut)** pentru a ajusta fin modelele eficient, ceea ce face antrenarea mai rapidă și mai accesibilă decât reantrenarea fiecărui parametru.

### Pasul 1: Alegeți o tehnică de antrenare

Foundry acceptă trei tehnici de ajustare fină. **Începeți cu SFT** — acoperă cea mai largă gamă de scenarii.

| Tehnică | Ce face | Când se folosește |
| --- | --- | --- |
| **Ajustare fină supravegheată (SFT)** | Se antrenează pe perechi de exemple de intrare/și ieșire, astfel încât modelul să învețe să genereze răspunsurile dorite. | Opțiunea implicită pentru majoritatea sarcinilor: specializare pe domeniu, performanța sarcinii, stil și ton, urmarea instrucțiunilor și adaptarea lingvistică. |
| **Optimizare directă a preferințelor (DPO)** | Învață din perechi de răspunsuri _preferate și nepreferate_ pentru a alinia rezultatele la preferințele oamenilor. | Îmbunătățirea calității, siguranței și alinierii răspunsurilor atunci când aveți feedback comparativ. |
| **Ajustare fină prin învățare prin întărire (RFT)** | Folosește semnale de recompensă de la _evaluatori_ pentru a optimiza comportamente complexe prin învățare prin întărire. | Domenii obiective, cu raționament intensiv (matematică, chimie, fizică) cu răspunsuri corecte și/greșite clare. Necesită mai multă expertiză în învățarea automată. |

### Pasul 2: Alegeți un nivel de antrenare

Foundry vă permite să alegeți cum și unde se desfășoară antrenarea:

- **Standard** — antrenează în regiunea resursei voastre și garantează rezidența datelor. Folosiți această opțiune când datele trebuie să rămână într-o anumită regiune.
- **Global** — oferă o punere în coadă mai ieftină și mai rapidă, utilizând capacitate din afara regiunii voastre (datele și ponderile sunt copiate în regiunea de antrenare). Este o opțiune implicită potrivită când rezidența datelor nu este obligatorie.
- **Developer** — cel mai mic cost, utilizând capacitate inactivă, fără garanții de/SLA privind latența (operațiile pot fi întrerupte și reluate). Ideală pentru experimentare.

### Pasul 3: Alegeți un model de bază

> **Blocaj legat de ciclul de viață (verificat la 11 decembrie 2026):** Exercițiul `gpt-4.1-mini` SFT nu este certificat după **11 iunie 2027**. Azure separă retragerea antrenării, care nu va avea loc (mai devreme de **14 aprilie 2027** pentru clienții existenți,) de retragerea implementării modelelor ajustate fin, stabilită pentru (**14 octombrie 2027**). Serviciul de ajustare fină cu autoservire OpenAI va fi închis la **15 decembrie 2026**. Păstrați obiectivul de învățare SFT: un model care acceptă inferența sau ajustarea fină prin învățare prin întărire nu înlocuiește automat un model SFT. Consultați [revizuirea ciclului de viață al furnizorului](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) înainte de a începe o operație.

Tabelul [actual privind compatibilitatea cu antrenarea](https://learn.microsoft.com/azure/foundry/fine-tuning/overview?WT.mc_id=academic-105485-koreyst#supported-models) enumeră compatibilitatea specifică fiecărui model cu SFT, DPO și RFT. Compatibilitatea cu antrenarea este diferită de compatibilitatea cu servirea rezultatului: data retragerii unui model de inferență nu garantează disponibilitatea pentru antrenare.

Modelul OpenAI `gpt-oss-20b` este o posibilă cale de migrare pentru SFT, nu un înlocuitor aprobat. Foundry documentează Managed Training cu antrenare Data zone sau Global și **doar implementarea serverless Global Standard**; nu este necesar să alocați GPU-uri pentru antrenare. Cu toate acestea, calendarul de retragere verificat nu stabilește perioada de disponibilitate pentru antrenarea acestui model și servirea versiunii ajustate fin până la **11 iunie 2027**. Data `gpt-oss-120b` ofertei de inferență nu se aplică `gpt-oss-20b`.

Înainte de a migra notebookul, un responsabil de mentenanță trebuie să confirme perioada de disponibilitate, o resursă și o regiune eligibile pentru antrenare, accesul la modelul ales și un buget pentru antrenare și servire. Ghidul [Python pentru SFT](https://learn.microsoft.com/azure/foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst) documentează API-ul v1 al Azure pentru încărcarea datelor și crearea operațiilor. Migrarea necesită și un pas explicit de implementare înainte de inferență; ID-ul unui model ajustat fin direct în OpenAI nu este un nume de implementare Azure. Păstrați exercițiul existent marcat ca blocat până la finalizarea acestor verificări, în loc să schimbați în tăcere SFT în RFT.

> Foundry oferă două modalități: **serverless** (tarifare în funcție de consum, fără gestionarea cotelor GPU, pentru OpenAI și anumite modele) și **calcul gestionat** (mașini virtuale proprii prin Azure Machine Learning, pentru cea mai largă gamă de modele). Majoritatea utilizatorilor ar trebui să înceapă cu serverless.

### Cele mai bune practici Foundry

- **Stabiliți mai întâi un punct de referință.** Măsurați performanța modelului de bază folosind ingineria prompturilor și RAG _înainte să_ îl ajustați fin, astfel încât să puteți demonstra îmbunătățirea.
- **Începeți cu puțin, apoi extindeți.** Începeți cu 50–100 de exemple de înaltă calitate pentru a valida abordarea, apoi măriți setul la peste 500 pentru producție. Calitatea contează mai mult decât cantitatea — eliminați exemplele de calitate scăzută.
- **Formatați corect datele.** Fișierele de antrenare și validare trebuie să fie în format JSONL, cu codificare UTF-8 **cu BOM**, și să nu depășească 512 MB; folosiți formatul de mesaje chat-completions. Includeți întotdeauna un fișier de validare pentru a putea urmări supraînvățarea.
- **Păstrați promptul de sistem folosit la antrenare și în inferență.** Folosiți același mesaj de sistem la apelarea modelului pe care l-ați folosit în timpul antrenării.
- **Evaluați punctele de control — nu implementați orbește ultimul.** Foundry păstrează ultimele trei epoci ca puncte de control implementabile; alegeți-l pe cel care generalizează cel mai bine urmărind `train_loss` / `valid_loss` și acuratețea tokenurilor.
- **Măsurați costul tokenurilor alături de calitate** atunci când comparați modelul ajustat fin cu punctul de referință.
- **Iterați prin ajustare fină continuă.** Puteți ajusta fin un model deja ajustat fin folosind date noi (acceptată pentru modelele OpenAI).
- **Țineți cont de costurile de găzduire.** Un model personalizat implementat este tarifat pe oră, iar o implementare inactivă este eliminată după 15 zile — ștergeți resursele de care nu aveți nevoie.

Parcurgeți tutorialul complet, de la un capăt la altul, din [Personalizarea unui model prin ajustare fină](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst), și consultați ghidurile pentru [DPO](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning-direct-preference-optimization?WT.mc_id=academic-105485-koreyst) și [RFT](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/reinforcement-fine-tuning?WT.mc_id=academic-105485-koreyst) când sunteți gata să încercați celelalte tehnici.

## Ajustarea fină în practică

Următoarele resurse ilustrează fluxul de lucru pentru ajustarea fină cu seturi de date selectate cu grijă. Înainte de a începe o operație contra cost, verificați modelul și serviciul de găzduire din fiecare tutorial în raport cu revizuirea ciclului de viață de mai sus. Aveți nevoie de un cont la furnizorul respectiv și de acces la modelul și seturile de date relevante.

| Furnizor     | Tutorial                                                                                                                                                                       | Descriere                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| OpenAI       | [Cum să ajustați fin modelele chat](https://github.com/openai/openai-cookbook/blob/main/examples/How_to_finetune_chat_models.ipynb?WT.mc_id=academic-105485-koreyst)                | Aflați cum să ajustați fin un model chat OpenAI recent pentru un anumit domeniu („asistent pentru rețete”) pregătind datele de antrenare, rulând operația de ajustare fină și folosind modelul ajustat fin pentru inferență.                                                                                                                                                                                                                                              |
| Microsoft Foundry | [Personalizarea unui model prin ajustare fină](https://learn.microsoft.com/azure/ai-foundry/openai/tutorials/fine-tune?WT.mc_id=academic-105485-koreyst) | Aflați cum să ajustați fin un model compatibil în prezent, precum `gpt-4.1-mini` **în Azure** cu Microsoft Foundry: pregătiți și încărcați datele de antrenare și validare, rulați operația de ajustare fină, apoi implementați și utilizați noul model.                                                                                                                                                                                                                                                                 |
| Hugging Face | [Reglarea fină a LLM-urilor cu Hugging Face](https://www.philschmid.de/fine-tune-llms-in-2024-with-trl?WT.mc_id=academic-105485-koreyst)                                               | Această postare de blog vă ghidează în procesul de reglare fină a unui _LLM cu sursă deschisă_ (de ex.: `CodeLlama 7B`) folosind biblioteca [transformers](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) și [Transformer Reinforcement Learning (TRL)](https://huggingface.co/docs/trl/index?WT.mc_id=academic-105485-koreyst) cu seturi de date deschise [datasets](https://huggingface.co/docs/datasets/index?WT.mc_id=academic-105485-koreyst) pe Hugging Face. |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🤗 AutoTrain | [Reglarea fină a LLM-urilor cu AutoTrain](https://github.com/huggingface/autotrain-advanced/?WT.mc_id=academic-105485-koreyst)                                                         | AutoTrain (sau AutoTrain Advanced) este o bibliotecă Python dezvoltată de Hugging Face, care permite reglarea fină pentru multe sarcini diferite, inclusiv reglarea fină a LLM-urilor. AutoTrain este o soluție fără cod, iar reglarea fină se poate face în propriul cloud, pe Hugging Face Spaces sau local. Acceptă atât o interfață grafică web, cât și CLI și antrenarea prin fișiere de configurare yaml.                                                                               |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🦥 Unsloth | [Reglarea fină a LLM-urilor cu Unsloth](https://github.com/unslothai/unsloth?WT.mc_id=academic-105485-koreyst)                                                         | Unsloth este un cadru open-source care acceptă reglarea fină a LLM-urilor și învățarea prin consolidare (RL). Unsloth simplifică antrenarea, evaluarea și implementarea locală, cu [notebooks](https://github.com/unslothai/notebooks?WT.mc_id=academic-105485-koreyst). De asemenea, acceptă sinteza vocală din text (TTS), BERT și modele multimodale. Pentru a începe, consultați ghidul lor pas cu pas [Ghid de reglare fină a LLM-urilor](https://docs.unsloth.ai/get-started/fine-tuning-llms-guide).                                                                          |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
## Temă

Alegeți unul dintre tutorialele de mai sus și parcurgeți-l. _Este posibil să reproducem o versiune a acestor tutoriale în Jupyter Notebooks din acest depozit, doar ca material de referință. Vă rugăm să consultați direct sursele originale pentru a obține cele mai recente versiuni_.

## Excelent!! Continuați să învățați.

După ce ați parcurs această lecție, consultați [colecția noastră de materiale de învățare despre IA generativă](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a vă aprofunda în continuare cunoștințele despre IA generativă!

Felicitări!! Ați parcurs ultima lecție din seria v2 a acestui curs! Continuați să învățați și să creați. \*\*Consultați pagina [RESURSE](RESOURCES.md?WT.mc_id=academic-105485-koreyst) pentru o listă de sugestii suplimentare doar pentru acest subiect.

Seria noastră de lecții v1 a fost, de asemenea, actualizată cu mai multe teme și concepte. Așadar, acordați-vă un minut pentru a vă reîmprospăta cunoștințele și vă rugăm să [ne împărtășiți întrebările și feedbackul](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst) pentru a ne ajuta să îmbunătățim aceste lecții pentru comunitate.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->