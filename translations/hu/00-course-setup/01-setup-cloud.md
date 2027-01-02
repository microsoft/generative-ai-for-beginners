# Felhőalapú beállítás ☁️ – GitHub Codespaces

**Használd ezt az útmutatót, ha nem szeretnél semmit helyben telepíteni.**  
A Codespaces egy ingyenes, böngészőalapú VS Code-példányt biztosít, amelyen minden függőség előre telepítve van.

---

## 1. Miért a Codespaces?

| Előny | Mit jelent ez számodra |
|---------|----------------------|
| ✅ Nincs szükség telepítésre | Működik Chromebookon, iPaden, iskolai számítógépeken… |
| ✅ Előre összeállított fejlesztői konténer | A Python 3, a Node.js, a .NET és a Java már telepítve van |
| ✅ Ingyenes keret | A személyes fiókok havonta **120 magórát / és 60 GB-órát kapnak** |

> 💡 **Tipp**  
> Őrizd meg a keretedet azzal, hogy **leállítod** vagy **törlöd** a tétlen Codespace-eket  
> (Nézet ▸ Parancskatalógus ▸ *Codespaces: Stop Codespace*).

---

## 2. Hozz létre egy Codespace-t (egyetlen kattintással)

1. **Forkold** ezt a repót (jobb felső **Fork** gombján).  
2. A forkodban kattints a **Code ▸ Codespaces ▸ Create codespace on main elemre**.  
   ![Párbeszédablak a Codespace létrehozására szolgáló gombokkal](../../../translated_images/hu/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

✅ Megnyílik egy böngészőben futó VS Code-ablak, és megkezdődik a fejlesztői konténer összeállítása.
Ez első alkalommal körülbelül **~2 percet** vesz igénybe.

## 3. Add hozzá az API-kulcsodat (biztonságosan)

### A lehetőség: Codespaces Secrets – ajánlott

1. ⚙️ Fogaskerék ikon -> Parancskatalógus-> Codespaces: Felhasználói titok kezelése -> Új titok hozzáadása.
2. Név: OPENAI_API_KEY
3. Érték: illeszd be a kulcsodat → Titok hozzáadása

Ennyi—kódunk automatikusan felismeri.

### B lehetőség: .env fájl (ha valóban szükséged van rá)

```bash
cp .env.copy .env
code .env         # fill in OPENAI_API_KEY=your_key_here
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->