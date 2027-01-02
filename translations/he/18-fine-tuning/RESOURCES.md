# משאבים ללמידה עצמית

השיעור נבנה תוך שימוש במשאבי ליבה של OpenAI ו-Microsoft Foundry כמקורות עזר למונחים ולמדריכים. להלן רשימה חלקית ללמידה עצמית. כל הקישורים שלהלן מפנים לחומרים עדכניים הנתמכים כיום.

## 1. משאבים עיקריים

| כותרת/קישור | תיאור |
| :--- | :--- |
| [כוונון עדין של מודלים ב-OpenAI](https://platform.openai.com/docs/guides/fine-tuning?WT.mc_id=academic-105485-koreyst) | כוונון עדין משפר למידה ממספר קטן של דוגמאות באמצעות אימון על הרבה יותר דוגמאות מכפי שאפשר לכלול בהנחיה — חוסך בעלויות, משפר את איכות התשובות ומאפשר בקשות עם שיהוי נמוך יותר. **קבלו סקירה כללית על כוונון עדין מ-OpenAI.** |
| [מתי להשתמש בכוונון עדין ב-Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/fine-tuning-considerations?WT.mc_id=academic-105485-koreyst) | הבינו **מהו כוונון עדין ((המושג))**, מדוע כדאי לשקול אותו, באילו נתונים להשתמש וכיצד למדוד איכות — וגם מתי SFT,‏ DPO או RFT הם הבחירה המתאימה. |
| [התאמה אישית של מודל באמצעות כוונון עדין](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst) | מדריך מקיף שלב אחר שלב ל **אופן הביצוע (התהליך)** של כוונון עדין ב-Microsoft Foundry באמצעות הפורטל, OpenAI / Foundry Python SDK או REST API — כולל הכנת נתונים, אימון, נקודות ביקורת ופריסה. |
| [כוונון עדין מתמשך](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst#perform-continuous-fine-tuning) | התהליך האיטרטיבי של בחירת מודל שכבר עבר כוונון עדין כמודל הבסיס, ו **ביצוע כוונון עדין נוסף** על קבוצות חדשות של דוגמאות אימון. |
| [כוונון עדין עם שימוש בכלים (בקריאות לפונקציות) (function calling)](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning-functions?WT.mc_id=academic-105485-koreyst) | כוונון עדין של המודל **באמצעות דוגמאות לקריאה לכלים** משפר את הפלט — תשובות מדויקות ועקביות יותר, בפורמט אחיד, תוך שימוש בפחות טוקנים בהנחיה. |
| [מודלים לכוונון עדין: הנחיות של Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/foundry-models/concepts/models-sold-directly-by-azure?WT.mc_id=academic-105485-koreyst#fine-tuning-models) | בדקו **אילו מודלים אפשר לכוונן בעדינות**, ואילו שיטות הם תומכים בהן (SFT / DPO / RFT)וכן באילו אזורים הם זמינים. |
| [סקירה כללית על כוונון עדין: טכניקות ואופני פריסה](https://learn.microsoft.com/azure/ai-foundry/concepts/fine-tuning-overview?WT.mc_id=academic-105485-koreyst) | השוו בין שלוש טכניקות האימון (SFT,‏ DPO ו-RFT) ובין שני אופני הפריסה (ללא שרת לעומת משאבי מחשוב מנוהלים)עם הנחיות לבחירת מודל בסיס ולהתחלת העבודה. |
| **מדריך**: [כוונון עדין של מודל ב-Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/openai/tutorials/fine-tune?WT.mc_id=academic-105485-koreyst) | צרו מערך נתונים לדוגמה, התכוננו לכוונון עדין והפעילו עבודת כוונון עדין על מודל נתמך ועדכני, כגון `gpt-4.1-mini`, ופרסו את המודל שעבר כוונון עדין ב-Azure. |
| **מדריך**: [כוונון עדין של מודלים בפריסות API ללא שרת](https://learn.microsoft.com/azure/ai-foundry/how-to/fine-tune-serverless?WT.mc_id=academic-105485-koreyst) | התאימו מודלים פתוחים ומודלים של שותפים (כגון Phi,‏ Llama,‏ Mistral ועוד) למערכי הנתונים שלכם _באמצעות תהליך עבודה מבוסס ממשק משתמש ובמעט כתיבת קוד_ ב-Microsoft Foundry. |
| **מדריך**: [כוונון עדין של מודלים מ-Hugging Face ב-Azure Databricks](https://learn.microsoft.com/azure/databricks/machine-learning/train-model/huggingface/fine-tune-model?WT.mc_id=academic-105485-koreyst) | כווננו בעדינות מודל של Hugging Face באמצעות `transformers` הספרייה על GPU יחיד, בעזרת Azure Databricks ו-Hugging Face Trainer. |
| **אימון**: [כוונון עדין של מודל בסיס באמצעות Azure Machine Learning](https://learn.microsoft.com/training/modules/finetune-foundation-model-with-azure-machine-learning/?WT.mc_id=academic-105485-koreyst) | קטלוג המודלים של Azure Machine Learning מציע מודלים רבים בקוד פתוח שאפשר לכוונן בעדינות. חלק מ [מסלול הלמידה של Azure ML Generative AI](https://learn.microsoft.com/training/paths/work-with-generative-models-azure-machine-learning/?WT.mc_id=academic-105485-koreyst). |
| **מדריך**: [כוונון עדין של Azure OpenAI באמצעות Weights & Biases](https://docs.wandb.ai/guides/integrations/azure-openai-fine-tuning?WT.mc_id=academic-105485-koreyst) | עקבו אחר הרצות כוונון עדין ב-Azure ונתחו אותן באמצעות W&B. המדריך מרחיב את מדריך הכוונון העדין של OpenAI בשלבים ייחודיים ל-Azure ובמעקב אחר ניסויים. |

## 2. משאבים נוספים

הסעיף הזה כולל משאבים נוספים שכדאי לעיין בהם, אך לא הספקנו לעסוק בהם במהלך השיעור. היעזרו בהם כדי לפתח מומחיות משלכם בנושא.

| כותרת/קישור | תיאור |
| :--- | :--- |
| **ספר הבישול של OpenAI**: [הכנה וניתוח של נתונים לכוונון עדין של מודלי צ'אט](https://cookbook.openai.com/examples/chat_finetuning_data_prep?WT.mc_id=academic-105485-koreyst) | עבדו עיבוד מקדים על מערך נתונים של צ'אט ונתחו אותו לפני הכוונון העדין: בדקו שגיאות בפורמט, הפיקו נתונים סטטיסטיים בסיסיים ואמדו את מספר הטוקנים (ואת העלות). משלים את [מדריך הכוונון העדין של OpenAI](https://platform.openai.com/docs/guides/fine-tuning?WT.mc_id=academic-105485-koreyst). |
| **ספר הבישול של OpenAI**: [כוונון עדין ליצירה מוגברת באמצעות אחזור ((RAG)) עם Qdrant](https://cookbook.openai.com/examples/fine-tuned_qa/ft_retrieval_augmented_generation_qdrant?WT.mc_id=academic-105485-koreyst) | דוגמה מקיפה לכוונון עדין של מודלים ב-OpenAI עבור RAG, המשלבת את Qdrant ולמידה ממספר קטן של דוגמאות כדי לשפר ביצועים ולצמצם המצאות. |
| **ספר הבישול של OpenAI**: [כוונון עדין של GPT באמצעות Weights & Biases](https://cookbook.openai.com/examples/third_party/gpt_finetuning_with_wandb?WT.mc_id=academic-105485-koreyst) | השתמשו ב-W&B כדי לעקוב אחר אימון מודלים וכוונון עדין. קראו תחילה את [המדריך של OpenAI לכוונון עדין](https://docs.wandb.ai/guides/integrations/openai-fine-tuning/?WT.mc_id=academic-105485-koreyst) ולאחר מכן נסו את התרגיל מתוך ספר הבישול. |
| **מדריך של Hugging Face**: [כיצד לכוונן בעדינות מודלי שפה גדולים באמצעות Hugging Face TRL](https://www.philschmid.de/fine-tune-llms-in-2024-with-trl?WT.mc_id=academic-105485-koreyst) | כווננו מודלי שפה גדולים פתוחים באמצעות Hugging Face TRL,‏ Transformers ומערכי נתונים: הגדירו תרחיש שימוש, הקימו סביבת פיתוח, הכינו מערך נתונים, בצעו כוונון עדין, העריכו ופרסו. |
| **Hugging Face**: [AutoTrain Advanced](https://github.com/huggingface/autotrain-advanced?WT.mc_id=academic-105485-koreyst) | ספרייה ללא קוד או / עם מעט קוד, מבית Hugging Face, לכוונון עדין של סוגי מודלים רבים. הפעילו אותה בענן שלכם, ב-Hugging Face Spaces או באופן מקומי דרך ממשק משתמש גרפי, CLI או קובץ תצורה בפורמט YAML. |
| **Unsloth**: [מדריך לכוונון עדין של מודלי שפה גדולים](https://docs.unsloth.ai/get-started/fine-tuning-llms-guide) | מסגרת קוד פתוח שמפשטת כוונון עדין מקומי של מודלי שפה גדולים ולמידת חיזוק, וכוללת [מחברות מוכנות לשימוש](https://github.com/unslothai/notebooks?WT.mc_id=academic-105485-koreyst). |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->