# Cloudinstelling ☁️ – GitHub Codespaces

**Gebruik deze handleiding als je niets lokaal wilt installeren.**  
Codespaces biedt een gratis, browsergebaseerde VS Code-instantie met alle afhankelijkheden vooraf geïnstalleerd.

---

## 1. Waarom Codespaces?

| Voordeel | Wat dit voor jou betekent |
|---------|----------------------|
| ✅ Geen installatie nodig | Werkt op Chromebook, iPad, pc's in schoollabs… |
| ✅ Vooraf gebouwde ontwikkelcontainer | Python 3, Node.js, .NET en Java zijn al inbegrepen |
| ✅ Gratis tegoed | Persoonlijke accounts krijgen **120 core-uren / 60 GB-uren per maand** |

> 💡 **Tip**  
> Houd je tegoed op peil door **te stoppen** of **te verwijderen** inactieve Codespaces  
> (Weergeven ▸ Opdrachtpalet ▸ *Codespaces: Codespace stoppen*).

---

## 2. Een Codespace maken (met één klik)

1. **Fork** deze repo (rechtsboven **Fork** knop).  
2. Klik in je fork op **Code ▸ Codespaces ▸ Codespace maken op main**.  
   ![Dialoogvenster met knoppen om een Codespace te maken](../../../translated_images/nl/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

✅ Er wordt een VS Code-venster in de browser geopend en de ontwikkelcontainer wordt gebouwd.
Dit duurt **~2 minuten** de eerste keer.

## 3. Je API-sleutel toevoegen (op de veilige manier)

### Optie A: Codespaces Secrets — aanbevolen

1. ⚙️ Tandwielpictogram -> Opdrachtpalet-> Codespaces : Gebruikersgeheim beheren -> Een nieuw geheim toevoegen.
2. Naam: OPENAI_API_KEY
3. Waarde: plak je sleutel → Geheim toevoegen

Dat is alles—onze code pikt deze automatisch op.

### Optie B .env-bestand (als je er echt een nodig hebt)

```bash
cp .env.copy .env
code .env         # fill in OPENAI_API_KEY=your_key_here
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->