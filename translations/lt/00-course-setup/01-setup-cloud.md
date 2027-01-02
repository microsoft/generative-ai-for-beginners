# Debesijos sąranka ☁️ – GitHub Codespaces

**Vadovaukitės šiuo vadovu, jei nenorite nieko diegti savo kompiuteryje.**  
Codespaces suteikia nemokamą, naršyklėje veikiančią VS Code aplinką su iš anksto įdiegtomis visomis priklausomybėmis.

---

## 1. Kodėl verta rinktis Codespaces?

| Privalumas | Ką tai reiškia jums |
|---------|----------------------|
| ✅ Nereikia nieko diegti | Veikia „Chromebook“, „iPad“, mokyklos kompiuteriuose… |
| ✅ Iš anksto paruoštas kūrimo konteineris | Jame jau įdiegti „Python 3“, „Node.js“, „.NET“ ir „Java“ |
| ✅ Nemokamas limitas | Asmeninėms paskyroms suteikiama **120 branduolio valandų / 60 GB valandų per mėnesį** |

> 💡 **Patarimas**  
> Sumažinkite kvotos naudojimą **sustabdydami** arba **ištrindami** neaktyvias Codespaces aplinkas  
> (Rodinys ▸ Komandų paletė ▸ *Codespaces: sustabdyti Codespace*).

---

## 2. Sukurkite Codespace (vienu spustelėjimu)

1. **Fork** šią saugyklą (viršutiniame dešiniajame kampe esantį **Fork** mygtuką).  
2. Savo šakoje spustelėkite **Code ▸ Codespaces ▸ Create codespace on main**.  
   ![Dialogo langas su Codespace kūrimo mygtukais](../../../translated_images/lt/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

✅ Atsidaro naršyklės VS Code langas ir pradedamas kurti kūrimo konteineris.
Pirmą kartą tai užtrunka **~2 minutes** pirmą kartą.

## 3. Pridėkite API raktą (saugiu būdu)

### A parinktis: Codespaces paslaptys — rekomenduojama

1. ⚙️ Krumpliaračio piktograma –> Command Palette –> Codespaces: Manage user secret –> Pridėti naują paslaptį.
2. Pavadinimas: OPENAI_API_KEY
3. Reikšmė: įklijuokite raktą → Add secret

Štai ir viskas — mūsų kodas jį aptiks automatiškai.

### B parinktis: .env failas (jei jo tikrai reikia)

```bash
cp .env.copy .env
code .env         # fill in OPENAI_API_KEY=your_key_here
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->