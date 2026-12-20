# Configurare în cloud ☁️ – GitHub Codespaces

**Folosește acest ghid dacă nu vrei să instalezi nimic local.**  
Codespaces îți oferă o instanță VS Code gratuită, în browser, cu toate dependențele preinstalate.

---

## 1. De ce Codespaces?

| Avantaj | Ce înseamnă pentru tine |
|---------|----------------------|
| ✅ Fără instalări | Funcționează pe Chromebook, iPad, PC-urile din laboratorul școlii… |
| ✅ Container de dezvoltare preconfigurat | Python 3, Node.js, .NET și Java sunt deja incluse |
| ✅ Cotă gratuită | Conturile personale primesc **120 core-hours / 60 GB-hours pe lună** |

> 💡 **Sfat**  
> Menține-ți cota în limite bune **oprind** sau **ștergând** codespace-urile inactive  
> (Vizualizare ▸ Paleta de comenzi ▸ *Codespaces: Oprește codespace-ul*).

---

## 2. Creează un Codespace (cu un singur clic)

1. **Creează un fork al** acestui depozit (din colțul din dreapta sus **butonul „Fork”** buton).  
2. În fork-ul tău, dă clic pe **Code ▸ Codespaces ▸ Creează un codespace pe main**.  
   ![Dialog cu butoanele pentru crearea unui codespace](../../../translated_images/ro/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

✅ Se deschide o fereastră VS Code în browser, iar containerul de dezvoltare începe să se construiască.
Acest proces durează **~2 minute** prima dată.

## 3. Adaugă cheia API (în mod sigur)

### Opțiunea A: Secrete Codespaces — Recomandată

1. ⚙️ Pictograma rotiță -> Paleta de comenzi-> Codespaces: Gestionează secretul utilizatorului -> Adaugă un secret nou.
2. Nume: OPENAI_API_KEY
3. Valoare: lipește cheia → Adaugă secret

Gata — codul nostru o va prelua automat.

### Opțiunea B: fișierul .env (dacă ai neapărat nevoie de unul)

```bash
cp .env.copy .env
code .env         # fill in OPENAI_API_KEY=your_key_here
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->