# Usanidi wa Wingu ☁️ – GitHub Codespaces

**Tumia mwongozo huu ikiwa hutaki kusakinisha chochote kwenye kompyuta yako.**  
Codespaces hukupa mazingira ya VS Code ya bure yanayotumia kivinjari, yenye vitegemezi vyote vilivyosakinishwa mapema.

---

## 1. Kwa nini Codespaces?

| Faida | Inamaanisha nini kwako |
|---------|----------------------|
| ✅ Hakuna usakinishaji | Hufanya kazi kwenye Chromebook, iPad, kompyuta za maabara ya shule… |
| ✅ Kontena la uendelezaji lililojengwa mapema | Python 3, Node.js, .NET, Java tayari vimo ndani |
| ✅ Kiwango cha matumizi ya bila malipo | Akaunti za kibinafsi hupata **saa 120 za msingi / saa 60 za GB kwa mwezi** |

> 💡 **Kidokezo**  
> Dumisha kiwango chako cha matumizi kwa **kusimamisha** au **kufuta** Codespaces zisizotumika  
> (View ▸ Command Palette ▸ *Codespaces: Stop Codespace*).

---

## 2. Unda Codespace (kwa kubofya mara moja)

1. **Fork** hazina hii (kona ya juu kulia **Fork** kitufe).  
2. Katika fork yako, bofya **Code ▸ Codespaces ▸ Create codespace on main**.  
   ![Kisanduku cha mazungumzo kinachoonyesha vitufe vya kuunda Codespace](../../../translated_images/sw/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

✅ Dirisha la VS Code kwenye kivinjari hufunguka na kontena la uendelezaji huanza kujengwa.
Hii huchukua **~dakika 2** mara ya kwanza.

## 3. Ongeza ufunguo wako wa API (kwa njia salama)

### Chaguo A: Codespaces Secrets — Inapendekezwa

1. ⚙️ Aikoni ya gia -> Command Pallete-> Codespaces : Manage user secret -> Ongeza siri mpya.
2. Jina: OPENAI_API_KEY
3. Thamani: bandika ufunguo wako → Ongeza siri

Ni hayo tu—msimbo wetu utaitumia kiotomatiki.

### Chaguo B: faili ya .env (ikiwa unahitaji faili hiyo kweli)

```bash
cp .env.copy .env
code .env         # fill in OPENAI_API_KEY=your_key_here
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->