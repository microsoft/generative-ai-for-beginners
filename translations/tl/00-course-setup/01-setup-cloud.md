# Pag-setup sa Cloud ☁️ – GitHub Codespaces

**Gamitin ang gabay na ito kung ayaw mong mag-install ng anuman sa iyong lokal na device.**  
Nagbibigay ang Codespaces ng libreng VS Code instance na batay sa browser, kasama ang lahat ng dependency na naka-install na.

---

## 1. Bakit Codespaces?

| Benepisyo | Ano ang kahulugan nito para sa iyo |
|---------|----------------------|
| ✅ Walang kailangang i-install | Gumagana sa Chromebook, iPad, mga PC sa computer lab ng paaralan… |
| ✅ Paunang binuong dev container | Nasa loob na ang Python 3, Node.js, .NET, Java |
| ✅ Libreng quota | Nakakakuha ang mga personal na account ng **120 core-hour / 60 GB-hour bawat buwan** |

> 💡 **Tip**  
> Panatilihing sapat ang iyong quota sa pamamagitan ng **paghinto sa** o **pagtanggal sa** mga hindi ginagamit na codespace  
> (View ▸ Command Palette ▸ *Codespaces: Stop Codespace*).

---

## 2. Gumawa ng Codespace (sa isang pag-click)

1. **I-fork** ang repository na ito (sa kanang itaas na bahagi **button na Fork** na button).  
2. Sa iyong fork, i-click ang **Code ▸ Codespaces ▸ Create codespace on main**.  
   ![Dialog na nagpapakita ng mga button para gumawa ng codespace](../../../translated_images/tl/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

✅ Magbubukas ang isang browser window ng VS Code at magsisimulang buuin ang dev container.
Aabutin ito ng **~2 minuto** sa unang pagkakataon.

## 3. Idagdag ang iyong API key (sa ligtas na paraan)

### Opsyon A: Mga Codespaces Secret — Inirerekomenda

1. ⚙️ Icon na gear -> Command Palette-> Codespaces : Pamahalaan ang secret ng user -> Magdagdag ng bagong secret.
2. Pangalan: OPENAI_API_KEY
3. Halaga: i-paste ang iyong key → Magdagdag ng secret

Iyon lang—awtomatikong kukunin ito ng aming code.

### Opsyon B: .env file (kung talagang kailangan mo nito)

```bash
cp .env.copy .env
code .env         # fill in OPENAI_API_KEY=your_key_here
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->