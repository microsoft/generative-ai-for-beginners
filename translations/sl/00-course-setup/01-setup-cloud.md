# Nastavitev v oblaku ☁️ – GitHub Codespaces

**Ta vodič uporabite, če ne želite ničesar namestiti lokalno.**  
Codespaces vam omogoča brezplačno okolje VS Code v brskalniku, z vsemi vnaprej nameščenimi odvisnostmi.

---

## 1. Zakaj Codespaces?

| Prednost | Kaj to pomeni za vas |
|---------|----------------------|
| ✅ Brez nameščanja | Deluje v Chromebooku, iPadu, šolskih računalnikih … |
| ✅ Vnaprej pripravljen razvojni vsebnik | Python 3, Node.js, .NET in Java so že vključeni |
| ✅ Brezplačna kvota | Osebni računi imajo **120 ur uporabe procesorja / 60 GB-ur na mesec** |

> 💡 **Nasvet**  
> Kvoto ohranite v dobrem stanju tako, da **ustavljate** ali **brišete** nedejavne Codespaces  
> (Ogled ▸ Paleta ukazov ▸ *Codespaces: Stop Codespace*).

---

## 2. Ustvarite Codespace (z enim klikom)

1. **Razvejite** ta repozitorij (zgoraj desno **Fork** gumb).  
2. V svoji razvejitvi kliknite **Code ▸ Codespaces ▸ Create codespace on main**.  
   ![Pogovorno okno z gumbi za ustvarjanje Codespace](../../../translated_images/sl/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

✅ Odpre se okno VS Code v brskalniku in začne se graditi razvojni vsebnik.
To traja **~2 minuti** prvič.

## 3. Dodajte svoj ključ API-ja (na varen način)

### Možnost A: Codespaces Secrets — priporočeno

1. ⚙️ Ikona zobnika -> Command Pallete-> Codespaces : Manage user secret -> Add a new secret.
2. Ime: OPENAI_API_KEY
3. Vrednost: prilepite svoj ključ → Add secret

To je vse – naša koda ga bo zaznala samodejno.

### Možnost B: datoteka .env (če jo res potrebujete)

```bash
cp .env.copy .env
code .env         # fill in OPENAI_API_KEY=your_key_here
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->