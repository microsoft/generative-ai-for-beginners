# Nastavenie cloudu ☁️ – GitHub Codespaces

**Tento návod použite, ak nechcete nič inštalovať lokálne.**  
Codespaces vám poskytne bezplatnú inštanciu VS Code v prehliadači so všetkými predinštalovanými závislosťami.

---

## 1. Prečo Codespaces?

| Výhoda | Čo to pre vás znamená |
|---------|----------------------|
| ✅ Bez inštalácie | Funguje na Chromebooku, iPade, školských počítačoch… |
| ✅ Predpripravený vývojový kontajner | Python 3, Node.js, .NET a Java už sú jeho súčasťou |
| ✅ Bezplatný limit | Osobné účty získajú **120 jadrohodín / 60 GB-hodín mesačne** |

> 💡 **Tip**  
> Udržte svoj limit v dobrom stave tým, že **zastavíte** alebo **odstránite** neaktívne codespaces  
> (Zobraziť ▸ Paleta príkazov ▸ *Codespaces: Zastaviť Codespace*).

---

## 2. Vytvorte Codespace (jedným kliknutím)

1. **Fork** tento repozitár (vpravo hore **Fork** tlačidla).  
2. Vo svojom forku kliknite na **Code ▸ Codespaces ▸ Create codespace on main**.  
   ![Dialógové okno s tlačidlami na vytvorenie codespace](../../../translated_images/sk/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

✅ Otvorí sa okno VS Code v prehliadači a začne sa vytvárať vývojový kontajner.
Prvýkrát to trvá **~2 minúty** .

## 3. Pridajte svoj kľúč API (bezpečným spôsobom)

### Možnosť A: Tajomstvá Codespaces — odporúčané

1. ⚙️ Ikona ozubeného kolieska -> Paleta príkazov-> Codespaces : Spravovať tajný údaj používateľa -> Pridať nový tajný údaj.
2. Názov: OPENAI_API_KEY
3. Hodnota: vložte svoj kľúč → Pridať tajný údaj

To je všetko — náš kód ho nájde automaticky.

### Možnosť B: súbor .env (ak ho naozaj potrebujete)

```bash
cp .env.copy .env
code .env         # fill in OPENAI_API_KEY=your_key_here
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->