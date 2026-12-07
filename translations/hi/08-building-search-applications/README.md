# खोज एप्लिकेशन बनाना

[![जनरेटिव AI और बड़े भाषा मॉडल का परिचय](../../../translated_images/hi/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _इस पाठ का वीडियो देखने के लिए ऊपर दी गई छवि पर क्लिक करें_

LLMs में चैटबॉट और टेक्स्ट जनरेशन से कहीं अधिक है। Embeddings का उपयोग करके खोज एप्लिकेशन बनाना भी संभव है। Embeddings डेटा के संख्यात्मक निरूपण होते हैं, जिन्हें वेक्टर भी कहा जाता है, और इनका उपयोग डेटा की अर्थगत खोज के लिए किया जा सकता है।

इस पाठ में, आप हमारे शिक्षा स्टार्टअप के लिए एक खोज एप्लिकेशन बनाने जा रहे हैं। हमारा स्टार्टअप एक गैर-लाभकारी संगठन है, जो विकासशील देशों के छात्रों को निःशुल्क शिक्षा प्रदान करता है। हमारे स्टार्टअप के पास बड़ी संख्या में YouTube वीडियो हैं, जिनका उपयोग छात्र AI के बारे में सीखने के लिए कर सकते हैं। हमारा स्टार्टअप एक ऐसा खोज एप्लिकेशन बनाना चाहता है, जो छात्रों को प्रश्न टाइप करके YouTube वीडियो खोजने की अनुमति दे।

उदाहरण के लिए, कोई छात्र 'Jupyter Notebooks क्या हैं?' या 'Azure ML क्या है?' टाइप कर सकता है और खोज एप्लिकेशन उस प्रश्न से संबंधित YouTube वीडियो की सूची दिखाएगा। इससे भी बेहतर, खोज एप्लिकेशन वीडियो में उस जगह का लिंक देगा जहाँ प्रश्न का उत्तर मौजूद है।

## परिचय

इस पाठ में, हम इन विषयों को शामिल करेंगे:

- अर्थगत खोज बनाम कीवर्ड खोज।
- टेक्स्ट Embeddings क्या हैं।
- टेक्स्ट Embeddings इंडेक्स बनाना।
- टेक्स्ट Embeddings इंडेक्स में खोज करना।

## सीखने के लक्ष्य

इस पाठ को पूरा करने के बाद, आप यह कर सकेंगे:

- अर्थगत खोज और कीवर्ड खोज के बीच अंतर बताना।
- समझाना कि टेक्स्ट Embeddings क्या हैं।
- डेटा खोजने के लिए Embeddings का उपयोग करके एप्लिकेशन बनाना।

## खोज एप्लिकेशन क्यों बनाएँ?

खोज एप्लिकेशन बनाने से आपको यह समझने में मदद मिलेगी कि डेटा खोजने के लिए Embeddings का उपयोग कैसे करें। आप यह भी सीखेंगे कि ऐसा खोज एप्लिकेशन कैसे बनाया जाए जिसका उपयोग छात्र जल्दी से जानकारी ढूँढ़ने के लिए कर सकें।

इस पाठ में Microsoft के [AI शो](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) YouTube चैनल के YouTube ट्रांसक्रिप्ट का Embedding Index शामिल है। AI शो एक YouTube चैनल है जो आपको AI और मशीन लर्निंग के बारे में सिखाता है। Embedding Index में अक्टूबर 2023 तक के प्रत्येक YouTube ट्रांसक्रिप्ट के Embeddings शामिल हैं। आप हमारे स्टार्टअप के लिए खोज एप्लिकेशन बनाने हेतु Embedding Index का उपयोग करेंगे। खोज एप्लिकेशन वीडियो में उस जगह का लिंक देता है जहाँ प्रश्न का उत्तर मौजूद है। छात्रों के लिए आवश्यक जानकारी जल्दी ढूँढ़ने का यह एक शानदार तरीका है।

नीचे 'क्या आप Azure ML के साथ rstudio का उपयोग कर सकते हैं?' प्रश्न के लिए अर्थगत क्वेरी का एक उदाहरण दिया गया है। YouTube URL देखें; आपको उसमें एक टाइमस्टैम्प दिखेगा, जो आपको वीडियो में उस जगह पर ले जाता है जहाँ प्रश्न का उत्तर मौजूद है।

![“क्या आप Azure ML के साथ rstudio का उपयोग कर सकते हैं” प्रश्न के लिए अर्थगत क्वेरी](../../../translated_images/hi/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## अर्थगत खोज क्या है?

अब आप सोच रहे होंगे कि अर्थगत खोज क्या है? अर्थगत खोज एक ऐसी खोज तकनीक है, जो प्रासंगिक परिणाम दिखाने के लिए क्वेरी में मौजूद शब्दों के अर्थ या भाव का उपयोग करती है।

अर्थगत खोज का एक उदाहरण यहाँ दिया गया है। मान लीजिए कि आप कार खरीदना चाहते हैं; आप 'मेरी सपनों की कार' खोज सकते हैं। अर्थगत खोज समझती है कि आप कार के बारे में `dreaming` नहीं कर रहे, बल्कि आप अपनी `ideal` कार खरीदना चाहते हैं। अर्थगत खोज आपके इरादे को समझती है और प्रासंगिक परिणाम दिखाती है। इसका विकल्प `keyword search` है, जो कारों के बारे में सपनों को शाब्दिक रूप से खोजेगा और अक्सर अप्रासंगिक परिणाम दिखाएगा।

## टेक्स्ट Embeddings क्या हैं?

[टेक्स्ट embeddings](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) एक टेक्स्ट निरूपण तकनीक है जिसका उपयोग [प्राकृतिक भाषा प्रसंस्करण](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst) में किया जाता है। टेक्स्ट embeddings, टेक्स्ट के अर्थगत संख्यात्मक निरूपण होते हैं। Embeddings का उपयोग डेटा को इस तरह से दर्शाने के लिए किया जाता है जिसे मशीन आसानी से समझ सके। टेक्स्ट embeddings बनाने के लिए कई मॉडल हैं; इस पाठ में, हम OpenAI Embedding Model का उपयोग करके embeddings जनरेट करने पर ध्यान देंगे।

यहाँ एक उदाहरण है: कल्पना कीजिए कि निम्नलिखित टेक्स्ट AI शो YouTube चैनल के किसी एपिसोड के ट्रांसक्रिप्ट में है:

```text
Today we are going to learn about Azure Machine Learning.
```

हम टेक्स्ट को OpenAI Embedding API को भेजेंगे और यह 1536 संख्याओं वाला निम्नलिखित embedding लौटाएगा, जिसे वेक्टर भी कहते हैं। वेक्टर की प्रत्येक संख्या टेक्स्ट के एक अलग पहलू को दर्शाती है। संक्षिप्तता के लिए, यहाँ वेक्टर की पहली 10 संख्याएँ दी गई हैं।

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Embedding इंडेक्स कैसे बनाया जाता है?

इस पाठ के लिए Embedding इंडेक्स Python स्क्रिप्ट की एक शृंखला से बनाया गया था। इस पाठ के 'scripts` फ़ोल्डर में आपको निर्देशों के साथ ये स्क्रिप्ट [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) में मिलेंगी। इस पाठ को पूरा करने के लिए आपको इन स्क्रिप्ट को चलाने की ज़रूरत नहीं है, क्योंकि Embedding Index आपको दिया गया है।

स्क्रिप्ट निम्नलिखित कार्य करती हैं:

1. [AI शो](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) प्लेलिस्ट में मौजूद प्रत्येक YouTube वीडियो का ट्रांसक्रिप्ट डाउनलोड किया जाता है।
2. [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst) का उपयोग करके, YouTube ट्रांसक्रिप्ट के पहले 3 मिनट से वक्ता का नाम निकालने का प्रयास किया जाता है। प्रत्येक वीडियो के वक्ता का नाम `embedding_index_3m.json` नाम वाले Embedding Index में संग्रहीत किया जाता है।
3. फिर ट्रांसक्रिप्ट टेक्स्ट को **3 मिनट के टेक्स्ट खंडों** में बाँटा जाता है। अगले खंड से लगभग 20 शब्दों का ओवरलैप रखा जाता है, ताकि खंड के लिए Embedding बीच में कट न जाए और खोज के लिए बेहतर संदर्भ मिल सके।
4. इसके बाद प्रत्येक टेक्स्ट खंड को OpenAI Chat API को भेजा जाता है, जो टेक्स्ट का सारांश 60 शब्दों में बनाता है। सारांश भी Embedding Index `embedding_index_3m.json` में संग्रहीत किया जाता है।
5. अंत में, खंड का टेक्स्ट OpenAI Embedding API को भेजा जाता है। Embedding API 1536 संख्याओं वाला एक वेक्टर लौटाता है, जो खंड का अर्थगत आशय दर्शाता है। खंड को OpenAI Embedding वेक्टर के साथ Embedding Index `embedding_index_3m.json` में संग्रहीत किया जाता है।

### वेक्टर डेटाबेस

पाठ को सरल रखने के लिए, Embedding Index को `embedding_index_3m.json` नाम की JSON फ़ाइल में संग्रहीत किया जाता है और Pandas DataFrame में लोड किया जाता है। हालाँकि, प्रोडक्शन में, Embedding Index को [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst) जैसे वेक्टर डेटाबेस में संग्रहीत किया जाएगा; ये केवल कुछ उदाहरण हैं।

## कोसाइन समानता को समझना

हमने टेक्स्ट embeddings के बारे में सीखा है; अगला कदम यह सीखना है कि डेटा खोजने के लिए टेक्स्ट embeddings का उपयोग कैसे करें और विशेष रूप से, कोसाइन समानता का उपयोग करके दी गई क्वेरी से सबसे मिलते-जुलते embeddings कैसे ढूँढ़ें।

### कोसाइन समानता क्या है?

कोसाइन समानता दो वेक्टरों के बीच समानता का माप है; आपने इसे `nearest neighbor search` के नाम से भी सुना होगा। कोसाइन समानता से खोज करने के लिए, आपको OpenAI Embedding API का उपयोग करके _क्वेरी_ टेक्स्ट को _वेक्टराइज़_ करना होगा। फिर क्वेरी वेक्टर और Embedding Index के प्रत्येक वेक्टर के बीच _कोसाइन समानता_ की गणना करें। याद रखें, Embedding Index में प्रत्येक YouTube ट्रांसक्रिप्ट टेक्स्ट खंड के लिए एक वेक्टर होता है। अंत में, परिणामों को कोसाइन समानता के आधार पर क्रमबद्ध करें; जिन टेक्स्ट खंडों की कोसाइन समानता सबसे अधिक होगी, वे क्वेरी से सबसे अधिक मिलते-जुलते होंगे।

गणितीय दृष्टिकोण से, कोसाइन समानता बहुआयामी स्थान में प्रक्षेपित दो वेक्टरों के बीच के कोण का कोसाइन मापती है। यह माप उपयोगी है, क्योंकि आकार के कारण यदि दो दस्तावेज़ यूक्लिडियन दूरी से बहुत दूर हों, तब भी उनके बीच का कोण छोटा और इसलिए कोसाइन समानता अधिक हो सकती है। कोसाइन समानता के समीकरणों के बारे में अधिक जानकारी के लिए, [कोसाइन समानता](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst) देखें।

## अपना पहला खोज एप्लिकेशन बनाना

आगे, हम Embeddings का उपयोग करके खोज एप्लिकेशन बनाना सीखेंगे। खोज एप्लिकेशन छात्रों को प्रश्न टाइप करके वीडियो खोजने की अनुमति देगा। खोज एप्लिकेशन उस प्रश्न से संबंधित वीडियो की सूची दिखाएगा। यह वीडियो में उस जगह का लिंक भी देगा जहाँ प्रश्न का उत्तर मौजूद है।

यह समाधान Python 3.10 या उसके बाद के संस्करण का उपयोग करके Windows 11, macOS और Ubuntu 22.04 पर बनाया और परखा गया था। आप [python.org](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) से Python डाउनलोड कर सकते हैं।

## असाइनमेंट - छात्रों को सक्षम बनाने के लिए खोज एप्लिकेशन बनाना

हमने इस पाठ की शुरुआत में अपने स्टार्टअप का परिचय दिया था। अब छात्रों को उनके मूल्यांकनों के लिए खोज एप्लिकेशन बनाने में सक्षम करने का समय है।

इस असाइनमेंट में, आप Azure OpenAI Services बनाएँगे जिनका उपयोग खोज एप्लिकेशन बनाने के लिए किया जाएगा। आप निम्नलिखित Azure OpenAI Services बनाएँगे। इस असाइनमेंट को पूरा करने के लिए आपको Azure सदस्यता की ज़रूरत होगी।

### Azure Cloud Shell शुरू करें

1. [Azure पोर्टल](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) में साइन इन करें।
2. Azure पोर्टल के ऊपरी-दाएँ कोने में Cloud Shell आइकन चुनें।
3. वातावरण के प्रकार के लिए **Bash** चुनें।

#### संसाधन समूह बनाएँ

> इन निर्देशों के लिए, हम East US में "semantic-video-search" नाम के संसाधन समूह का उपयोग कर रहे हैं।
> आप संसाधन समूह का नाम बदल सकते हैं, लेकिन संसाधनों का स्थान बदलते समय,
> [मॉडल उपलब्धता तालिका](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst) देखें।

```shell
az group create --name semantic-video-search --location eastus
```

#### Azure OpenAI Service संसाधन बनाएँ

Azure Cloud Shell से, Azure OpenAI Service संसाधन बनाने के लिए निम्नलिखित कमांड चलाएँ।

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### इस एप्लिकेशन में उपयोग के लिए एंडपॉइंट और कुंजियाँ प्राप्त करें

Azure Cloud Shell से, Azure OpenAI Service संसाधन के एंडपॉइंट और कुंजियाँ प्राप्त करने के लिए निम्नलिखित कमांड चलाएँ।

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### OpenAI Embedding मॉडल डिप्लॉय करें

Azure Cloud Shell से, OpenAI Embedding मॉडल डिप्लॉय करने के लिए निम्नलिखित कमांड चलाएँ।

```shell
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --sku-capacity 100 --sku-name "Standard"
```

## समाधान

GitHub Codespaces में [समाधान नोटबुक](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) खोलें और Jupyter Notebook में दिए गए निर्देशों का पालन करें।

नोटबुक चलाने पर, आपसे एक क्वेरी दर्ज करने के लिए कहा जाएगा। इनपुट बॉक्स कुछ ऐसा दिखेगा:

![उपयोगकर्ता के लिए क्वेरी दर्ज करने का इनपुट बॉक्स](../../../translated_images/hi/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## शानदार काम! अपनी सीख जारी रखें

इस पाठ को पूरा करने के बाद, जनरेटिव AI के अपने ज्ञान को और बढ़ाने के लिए हमारा [जनरेटिव AI लर्निंग संग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) देखें!

पाठ 9 पर जाएँ, जहाँ हम [इमेज जनरेशन एप्लिकेशन बनाना](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst) सीखेंगे!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->