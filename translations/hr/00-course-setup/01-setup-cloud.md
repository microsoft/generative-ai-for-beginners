# Postavljanje u oblaku ☁️ – GitHub Codespaces

**Upotrijebite ovaj vodič ako ne želite ništa instalirati lokalno.**  
Codespaces vam pruža besplatno okruženje VS Code u pregledniku, sa svim unaprijed instaliranim ovisnostima.

---

## 1. Zašto Codespaces?

| Prednost | Što to znači za vas |
|---------|----------------------|
| ✅ Bez instalacije | Radi na Chromebooku, iPadu, računalima u školskom laboratoriju… |
| ✅ Unaprijed izrađen razvojni spremnik | Python 3, Node.js, .NET i Java već su uključeni |
| ✅ Besplatna kvota | Osobni računi dobivaju **120 sati jezgre / 60 GB-sati mjesečno** |

> 💡 **Savjet**  
> Održavajte kvotu u dobrom stanju tako da **zaustavite** ili **izbrišete** neaktivne Codespaces instance  
> (View ▸ Command Palette ▸ *Codespaces: Stop Codespace*).

---

## 2. Izradite Codespace (jednim klikom)

1. **Izradite fork** ovog repozitorija (klikom na gumb **Fork** u gornjem desnom kutu).  
2. U svojem forku kliknite **Code ▸ Codespaces ▸ Create codespace on main**.  
   ![Dijaloški okvir s gumbima za izradu Codespacea](../../../translated_images/hr/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

✅ Otvorit će se prozor VS Codea u pregledniku i započet će izrada razvojnog spremnika.
To traje **~2 minute** prvi put.

## 3. Dodajte API ključ (na siguran način)

### Opcija A: Codespaces Secrets — preporučeno

1. ⚙️ Ikona zupčanika –> Command Palette –> Codespaces: Manage user secret –> Add a new secret.
2. Naziv: OPENAI_API_KEY
3. Vrijednost: zalijepite svoj ključ → Add secret

To je sve — naš će kod automatski preuzeti ključ.

### Opcija B: datoteka .env (ako vam je baš potrebna)

```bash
cp .env.copy .env
code .env         # fill in OPENAI_API_KEY=your_key_here
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->