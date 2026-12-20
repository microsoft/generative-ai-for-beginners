# Pilvekeskkonna seadistamine ☁️ – GitHub Codespaces

**Kasutage seda juhendit, kui te ei soovi midagi kohapeal installida.**  
Codespaces pakub tasuta brauseripõhist VS Code’i keskkonda, kuhu kõik sõltuvused on juba installitud.

---

## 1. Miks Codespaces?

| Eelis | Mida see teie jaoks tähendab |
|---------|----------------------|
| ✅ Paigaldusi pole | Töötab Chromebookis, iPadis, kooli arvutiklassi arvutites… |
| ✅ Eelehitatud arenduskonteiner | Python 3, Node.js, .NET ja Java on juba olemas |
| ✅ Tasuta kasutusmaht | Isiklikud kontod saavad **120 tuumatundi / 60 GB-tundi kuus** |

> 💡 **Nõuanne**  
> Hoidke oma kasutusmaht korras, **peatades** või **kustutades** jõudeolekus Codespace’id  
> (Vaade ▸ käsupalett ▸ *Codespaces: peata Codespace*).

---

## 2. Codespace’i loomine (ühe klõpsuga)

1. **Hargne** see repo (paremas ülanurgas asuvat **Hargne** nuppu).  
2. Klõpsake oma harus **Kood ▸ Codespaces ▸ Loo Codespace haru main põhjal**.  
   ![Dialoog, kus kuvatakse Codespace’i loomise nupud](../../../translated_images/et/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

✅ Avaneb brauseris VS Code’i aken ja arenduskonteinerit hakatakse looma.
Selleks kulub **~2 minutit** esimesel korral.

## 3. API-võtme lisamine (turvalisel viisil)

### Variant A: Codespacesi saladused — soovitatav

1. ⚙️ Hammasrattaikoon -> Käsupalett-> Codespaces : Kasutaja saladuse haldamine -> Lisa uus saladus.
2. Nimi: OPENAI_API_KEY
3. Väärtus: kleepige võti → Lisa saladus

Valmis – meie kood leiab selle automaatselt.

### Variant B .env-fail (kui teil seda tõesti vaja on)

```bash
cp .env.copy .env
code .env         # fill in OPENAI_API_KEY=your_key_here
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->