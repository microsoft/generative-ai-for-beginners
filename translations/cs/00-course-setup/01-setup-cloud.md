# Nastavení cloudu ☁️ – GitHub Codespaces

**Tuto příručku použijte, pokud nechcete nic instalovat lokálně.**  
Codespaces vám poskytne bezplatnou instanci VS Code v prohlížeči se všemi předinstalovanými závislostmi.

---

## 1. Proč Codespaces?

| Výhoda | Co to pro vás znamená |
|---------|----------------------|
| ✅ Bez instalace | Funguje na Chromebooku, iPadu, školních počítačích… |
| ✅ Předpřipravený vývojový kontejner | Python 3, Node.js, .NET a Java jsou již součástí |
| ✅ Bezplatný limit | Osobní účty získají **120 hodin výpočetního výkonu / 60 GB-hodin měsíčně** |

> 💡 **Tip**  
> Abyste si zachovali dostupný limit, **zastavováním** nebo **mazáním** neaktivních Codespaces  
> (Zobrazení ▸ Paleta příkazů ▸ *Codespaces: Stop Codespace*).

---

## 2. Vytvoření Codespace (jedním kliknutím)

1. **Vytvořte fork** tohoto repozitáře (vpravo nahoře **Fork** tlačítko).  
2. Ve svém forku klikněte na **Code ▸ Codespaces ▸ Create codespace on main**.  
   ![Dialogové okno s tlačítky pro vytvoření Codespace](../../../translated_images/cs/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

✅ Otevře se okno VS Code v prohlížeči a začne se vytvářet vývojový kontejner.
To **~2 minuty** při prvním spuštění.

## 3. Přidejte svůj API klíč (bezpečným způsobem)

### Možnost A: Tajné údaje Codespaces — doporučeno

1. ⚙️ Ikona ozubeného kola -> Paleta příkazů-> Codespaces : Spravovat tajný údaj uživatele -> Přidat nový tajný údaj.
2. Název: OPENAI_API_KEY
3. Hodnota: vložte svůj klíč → Přidat tajný údaj

A je to—náš kód ho automaticky načte.

### Možnost B: soubor .env (pokud ho opravdu potřebujete)

```bash
cp .env.copy .env
code .env         # fill in OPENAI_API_KEY=your_key_here
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->