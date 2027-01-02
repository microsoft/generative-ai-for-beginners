# Ogrodja za nevronske mreže

Kot smo se že naučili, moramo za učinkovito učenje nevronskih mrež narediti dve stvari:

* Izvajati operacije nad tenzorji, npr. jih množiti in seštevati ter računati funkcije, kot sta sigmoidna funkcija ali softmax
* Izračunati gradiente vseh izrazov, da lahko izvedemo optimizacijo z gradientnim spustom



Čeprav lahko `numpy` opravi prvi del, potrebujemo mehanizem za izračun gradientov. V ogrodju, ki smo ga razvili v prejšnjem razdelku, smo morali vse funkcije odvodov ročno sprogramirati znotraj metode `backward` za povratno razširjanje napake. V idealnem primeru bi nam ogrodje moralo omogočati izračun gradientov *poljubnega izraza* ki ga lahko definiramo.

Pomembno je tudi, da lahko računamo na grafičnem procesorju (GPU) ali drugih specializiranih računalniških enotah, kot je TPU. Učenje globokih nevronskih mrež zahteva *veliko* računskih operacij, zato je zelo pomembno, da jih lahko vzporedno izvajamo na grafičnih procesorjih.

> ✅ Izraz »vzporediti« pomeni porazdeliti računske operacije med več naprav.

Trenutno sta najbolj priljubljeni ogrodji za nevronske mreže TensorFlow in PyTorch. Obe ponujata nizkonivojski API za delo s tenzorji na procesorju (CPU) in grafičnem procesorju (GPU). Poleg nizkonivojskega API-ja je na voljo tudi visokonivojski API, imenovan Keras oziroma PyTorch Lightning.

Nizkonivojski API | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
Visokonivojski API| Keras| PyTorch

**Nizkonivojska API-ja** v obeh ogrodjih omogočata izdelavo tako imenovanih **računskih grafov**. Ta graf določa, kako izračunati izhod (običajno funkcijo izgube) za dane vhodne parametre; če je na voljo grafični procesor, lahko izračun izvedemo na njem. Obstajajo funkcije za odvajanje tega računskega grafa in izračun gradientov, ki jih lahko nato uporabimo za optimizacijo parametrov modela.

**Visokonivojska API-ja** nevronske mreže obravnavata kot **zaporedje plasti**, in precej olajšata izdelavo večine nevronskih mrež. Učenje modela običajno zahteva pripravo podatkov in nato klic `fit` funkcije, ki opravi to nalogo.

Visokonivojski API omogoča zelo hitro sestavljanje običajnih nevronskih mrež, ne da bi se morali ukvarjati s številnimi podrobnostmi. Nizkonivojski API pa omogoča veliko več nadzora nad postopkom učenja, zato se pogosto uporablja v raziskavah, ko delamo z novimi arhitekturami nevronskih mrež.

Pomembno je tudi razumeti, da lahko oba API-ja uporabljate skupaj. Svoj sloj nevronske mreže lahko na primer razvijete z nizkonivojskim API-jem, nato pa ga uporabite v večji mreži, sestavljeni in naučeni z visokonivojskim API-jem. Lahko pa z visokonivojskim API-jem definirate mrežo kot zaporedje plasti in nato za optimizacijo uporabite lastno zanko za učenje na nizkonivojski ravni. Oba API-ja uporabljata iste osnovne koncepte in sta zasnovana tako, da dobro delujeta skupaj.

## Učenje

V tem tečaju je večina vsebine na voljo tako za PyTorch kot za TensorFlow. Izberete lahko ogrodje, ki vam bolj ustreza, in predelate samo ustrezne zvezke. Če niste prepričani, katero ogrodje izbrati, si na spletu preberite razprave o primerjavi **PyTorcha in TensorFlowa**. Za boljše razumevanje si lahko ogledate tudi obe ogrodji.

Kjer je mogoče, bomo zaradi preprostosti uporabljali visokonivojske API-je. Vendar menimo, da je pomembno razumeti delovanje nevronskih mrež od temeljev, zato bomo na začetku uporabljali nizkonivojski API in tenzorje. Če pa želite hitro začeti in učenju teh podrobnosti ne želite posvetiti veliko časa, jih lahko preskočite in se lotite neposredno zvezkov z visokonivojskim API-jem.

## ✍️ Vaje: ogrodja

Nadaljujte učenje v naslednjih zvezkih:

Nizkonivojski API | Zvezek za TensorFlow+Keras | PyTorch
--------------|-------------------------------------|--------------------------------
Visokonivojski API| Keras | *PyTorch Lightning*

Ko boste obvladali ogrodja, ponovimo pojem prekomernega prilagajanja.

# Prekomerno prilagajanje

Prekomerno prilagajanje je izjemno pomemben pojem v strojnem učenju, zato je zelo pomembno, da ga pravilno razumemo!

Oglejmo si naslednji problem: približati želimo 5 točk (ki jih predstavljajo `x` na spodnjih grafih):

!linearno | prekomerno prilagajanje
-------------------------|--------------------------
**Linearni model, 2 parametra** | **Nelinearni model, 7 parametrov**
Napaka na učnih podatkih = 5,3 | Napaka na učnih podatkih = 0
Napaka na validacijskih podatkih = 5,1 | Napaka na validacijskih podatkih = 20

* Levo vidimo dobro približano ravno črto. Ker je število parametrov ustrezno, model pravilno zajame razporeditev točk.
* Desno je model preveč zmogljiv. Ker imamo samo 5 točk, model pa 7 parametrov, se lahko prilagodi tako, da gre skozi vse točke, zato je napaka na učnih podatkih enaka 0. Vendar to modelu preprečuje, da bi razumel pravi vzorec v podatkih, zato je napaka na validacijskih podatkih zelo velika.

Zelo pomembno je najti pravo ravnovesje med kompleksnostjo modela (številom parametrov) in številom učnih primerov.

## Zakaj pride do prekomernega prilagajanja

  * Premalo učnih podatkov
  * Preveč zmogljiv model
  * Preveč šuma v vhodnih podatkih

## Kako zaznati prekomerno prilagajanje

Kot lahko vidite na zgornjem grafu, lahko prekomerno prilagajanje zaznamo po zelo majhni napaki na učnih podatkih in veliki napaki na validacijskih podatkih. Med učenjem se obe napaki običajno začneta zmanjševati, nato pa se lahko na neki točki napaka na validacijskih podatkih neha zmanjševati in začne naraščati. To je znak prekomernega prilagajanja in pokazatelj, da bi se verjetno morali takrat prenehati učiti (ali pa vsaj shraniti posnetek modela).

prekomernega prilagajanja

## Kako preprečiti prekomerno prilagajanje

Če opazite, da prihaja do prekomernega prilagajanja, lahko storite nekaj od naslednjega:

 * Povečajte količino učnih podatkov
 * Zmanjšajte kompleksnost modela
 * Uporabite tehniko regularizacije, na primer Dropout, ki jo bomo obravnavali pozneje.

## Prekomerno prilagajanje in kompromis pristranskost–varianca

Prekomerno prilagajanje je pravzaprav primer splošnejšega problema v statistiki, imenovanega kompromis pristranskost–varianca. Če upoštevamo možne vire napake v našem modelu, lahko prepoznamo dve vrsti napak:

* **Napake zaradi pristranskosti** nastanejo, kadar naš algoritem ne more pravilno zajeti povezave med učnimi podatki. Do njih lahko pride, ker model ni dovolj zmogljiv (**nezadostno prilagajanje**).
* **Napake zaradi variance**, nastanejo, kadar model namesto smiselne povezave prilagaja šum v vhodnih podatkih (**prekomerno prilagajanje**).

Med učenjem se napaka zaradi pristranskosti zmanjšuje, (ko se model uči približati podatkom), napaka zaradi variance pa narašča. Pomembno je, da učenje ustavimo – ročno (ko zaznamo prekomerno prilagajanje) ali samodejno (z uvedbo regularizacije) – da preprečimo prekomerno prilagajanje.

## Zaključek

V tej lekciji ste spoznali razlike med različnimi API-ji dveh najbolj priljubljenih ogrodij za umetno inteligenco, TensorFlow in PyTorch. Spoznali ste tudi zelo pomembno temo, prekomerno prilagajanje.

## 🚀 Izziv

V priloženih zvezkih boste na dnu našli naloge; predelajte zvezke in jih rešite.

## Ponovitev in samostojno učenje

Raziščite naslednje teme:

- TensorFlow
- PyTorch
- Prekomerno prilagajanje

Zastavite si naslednja vprašanja:

- Kakšna je razlika med TensorFlowom in PyTorchem?
- Kakšna je razlika med prekomernim in nezadostnim prilagajanjem?

## Naloga

V tej laboratorijski vaji morate rešiti dva klasifikacijska problema z uporabo enoplastnih in večplastnih polno povezanih mrež v PyTorchu ali TensorFlowu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->