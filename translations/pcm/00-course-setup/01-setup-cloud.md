# Cloud Setup ☁️ – GitHub Codespaces

**Use dis guide if you no wan install anything for your own computer.**  
Codespaces give you free VS Code wey dey run for browser, and all dependencies don already dey inside.

---

## 1.  Why use Codespaces?

| Benefit | Wetin e mean for you |
|---------|----------------------|
| ✅ No installation at all | E dey work for Chromebook, iPad, school lab PCs… |
| ✅ Dev container wey don ready | Python 3, Node.js, .NET, Java don already dey inside |
| ✅ Free quota | Personal accounts dey get **120 core-hours / 60 GB-hours every month** |

> 💡 **Tip**  
> Make your quota no finish quick by **stopping** or **deleting** Codespaces wey you no dey use  
> (View ▸ Command Palette ▸ *Codespaces: Stop Codespace*).

---

## 2.  Create a Codespace (na one click)

1. **Fork** dis repo (top-right **Fork** button).  
2. For your fork, click **Code ▸ Codespaces ▸ Create codespace on main**.  
   ![Dialog wey show buttons to create codespace](../../../translated_images/pcm/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

✅ Browser VS Code window go open, and dev container go start to build.
Dis one go take **~2 minutes** the first time.

## 3. Add your API key (the safe way)

### Option A Codespaces Secrets — Recommended

1. ⚙️ Gear icon -> Command Pallete-> Codespaces : Manage user secret -> Add a new secret.
2. Name: OPENAI_API_KEY
3. Value: paste your key → Add secret

Na so—our code go pick am up by itself.

### Option B .env file (if you really need one)

```bash
cp .env.copy .env
code .env         # fill in OPENAI_API_KEY=your_key_here
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->