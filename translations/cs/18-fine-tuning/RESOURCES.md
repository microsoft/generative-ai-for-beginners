# Zdroje pro samostatné studium

Lekce využívá jako reference pro terminologii a návody základní zdroje od OpenAI a Microsoft Foundry. Níže najdete neúplný seznam, který vám může posloužit při samostatném studiu. Všechny odkazy vedou na aktuální podporované materiály.

## 1. Základní zdroje

| Název/Odkaz | Popis |
| :--- | :--- |
| [Doladění modelů OpenAI](https://platform.openai.com/docs/guides/fine-tuning?WT.mc_id=academic-105485-koreyst) | Doladění vylepšuje učení pomocí několika příkladů tím, že model trénuje na mnohem větším počtu příkladů, než kolik se jich vejde do výzvy – snižuje náklady, zlepšuje kvalitu odpovědí a umožňuje požadavky s nižší latencí. **Přehled doladění od OpenAI.** |
| [Kdy použít doladění v Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/fine-tuning-considerations?WT.mc_id=academic-105485-koreyst) | Zjistěte **co je doladění (za koncept)**, proč byste o něm měli uvažovat, jaká data použít a jak měřit kvalitu – a také kdy je vhodné SFT, DPO nebo RFT. |
| [Přizpůsobení modelu pomocí doladění](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst) | Kompletní **návod (postup)** doladění v Microsoft Foundry pomocí portálu, OpenAI / Foundry Python SDK nebo REST API – zahrnuje přípravu dat, trénování, kontrolní body i nasazení. |
| [Průběžné doladění](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst#perform-continuous-fine-tuning) | Iterativní proces, při kterém se jako základní model vybere již doladěný model a **dále se doladí** na nových trénovacích příkladech. |
| [Doladění s voláním (funkcí) nástrojů](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning-functions?WT.mc_id=academic-105485-koreyst) | Doladění modelu **pomocí příkladů volání nástrojů** zlepšuje výstup – přináší přesnější a konzistentnější odpovědi s jednotným formátováním při použití menšího počtu tokenů ve výzvě. |
| [Doladění modelů: pokyny pro Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/foundry-models/concepts/models-sold-directly-by-azure?WT.mc_id=academic-105485-koreyst#fine-tuning-models) | Zjistěte, **které modely lze doladit**, jaké metody podporují (SFT / DPO / RFT)a v jakých oblastech jsou dostupné. |
| [Přehled doladění: techniky a modality](https://learn.microsoft.com/azure/ai-foundry/concepts/fine-tuning-overview?WT.mc_id=academic-105485-koreyst) | Porovnejte tři trénovací techniky (SFT, DPO, RFT) a dvě modality (bezserverové vs. spravované výpočetní prostředky)a získejte pokyny pro výběr základního modelu a začátek práce. |
| **Návod**: [Doladění modelu v Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/openai/tutorials/fine-tune?WT.mc_id=academic-105485-koreyst) | Vytvořte ukázkovou datovou sadu, připravte se na doladění, spusťte úlohu doladění s aktuálně podporovaným modelem, například `gpt-4.1-mini`, a nasaďte doladěný model v Azure. |
| **Návod**: [Doladění modelů pomocí bezserverových nasazení API](https://learn.microsoft.com/azure/ai-foundry/how-to/fine-tune-serverless?WT.mc_id=academic-105485-koreyst) | Přizpůsobte otevřené modely a modely partnerů (Phi, Llama, Mistral a další) svým datovým sadám _pomocí pracovního postupu založeného na uživatelském rozhraní s minimem kódu_ v Microsoft Foundry. |
| **Návod**: [Doladění modelů Hugging Face v Azure Databricks](https://learn.microsoft.com/azure/databricks/machine-learning/train-model/huggingface/fine-tune-model?WT.mc_id=academic-105485-koreyst) | Dolaďte model Hugging Face pomocí `transformers` knihovny na jednom GPU s využitím Azure Databricks a Hugging Face Trainer. |
| **Trénování**: [Doladění základního modelu pomocí Azure Machine Learning](https://learn.microsoft.com/training/modules/finetune-foundation-model-with-azure-machine-learning/?WT.mc_id=academic-105485-koreyst) | Katalog modelů Azure Machine Learning nabízí mnoho modelů s otevřeným zdrojovým kódem, které lze doladit. Je součástí [výukové cesty Azure ML Generative AI](https://learn.microsoft.com/training/paths/work-with-generative-models-azure-machine-learning/?WT.mc_id=academic-105485-koreyst). |
| **Návod**: [Doladění Azure OpenAI pomocí Weights & Biases](https://docs.wandb.ai/guides/integrations/azure-openai-fine-tuning?WT.mc_id=academic-105485-koreyst) | Sledujte a analyzujte běhy doladění v Azure pomocí W&B. Rozšiřuje průvodce doladěním OpenAI o kroky specifické pro Azure a sledování experimentů. |

## 2. Další zdroje

Tato část obsahuje další zdroje, které stojí za prozkoumání, ale v lekci jsme na ně neměli čas. Využijte je k rozšíření svých znalostí o tomto tématu.

| Název/Odkaz | Popis |
| :--- | :--- |
| **Kuchařka OpenAI**: [Příprava a analýza dat pro doladění chatovacích modelů](https://cookbook.openai.com/examples/chat_finetuning_data_prep?WT.mc_id=academic-105485-koreyst) | Předzpracujte a analyzujte datovou sadu pro chat před doladěním: zkontrolujte chyby formátování, zjistěte základní statistiky a odhadněte počet tokenů (a náklady). Navazuje na [průvodce doladěním OpenAI](https://platform.openai.com/docs/guides/fine-tuning?WT.mc_id=academic-105485-koreyst). |
| **Kuchařka OpenAI**: [Doladění pro generování rozšířené vyhledáváním (RAG) s Qdrant](https://cookbook.openai.com/examples/fine-tuned_qa/ft_retrieval_augmented_generation_qdrant?WT.mc_id=academic-105485-koreyst) | Komplexní příklad doladění modelů OpenAI pro RAG, který integruje Qdrant a učení pomocí několika příkladů s cílem zvýšit výkon a omezit vymýšlení informací. |
| **Kuchařka OpenAI**: [Doladění GPT pomocí Weights & Biases](https://cookbook.openai.com/examples/third_party/gpt_finetuning_with_wandb?WT.mc_id=academic-105485-koreyst) | Pomocí W&B sledujte trénování a doladění modelu. Nejprve si přečtěte jejich [doladění OpenAI](https://docs.wandb.ai/guides/integrations/openai-fine-tuning/?WT.mc_id=academic-105485-koreyst) průvodce a poté vyzkoušejte cvičení z Kuchařky. |
| **Výukový kurz Hugging Face**: [Jak doladit LLM pomocí Hugging Face TRL](https://www.philschmid.de/fine-tune-llms-in-2024-with-trl?WT.mc_id=academic-105485-koreyst) | Dolaďte otevřené LLM pomocí Hugging Face TRL, Transformers a datových sad: určete případ použití, nastavte vývojové prostředí, připravte datovou sadu, model dolaďte a vyhodnoťte a poté ho nasaďte. |
| **Hugging Face**: [AutoTrain Advanced](https://github.com/huggingface/autotrain-advanced?WT.mc_id=academic-105485-koreyst) | Knihovna bez kódu a s minimem kódu / od Hugging Face pro doladění mnoha typů modelů. Spusťte ji ve vlastním cloudu, v Hugging Face Spaces nebo místně pomocí grafického rozhraní, CLI či konfigurace YAML. |
| **Unsloth**: [Průvodce doladěním LLM](https://docs.unsloth.ai/get-started/fine-tuning-llms-guide) | Rámec s otevřeným zdrojovým kódem, který zjednodušuje místní doladění LLM a posilované učení a nabízí připravené [notebooky](https://github.com/unslothai/notebooks?WT.mc_id=academic-105485-koreyst). |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->