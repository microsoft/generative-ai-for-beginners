# खोज अनुप्रयोग निर्माण

[![Generative AI र Large Language Models को परिचय](../../../translated_images/ne/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _यस पाठको भिडियो हेर्न माथिको चित्रमा क्लिक गर्नुहोस्_

LLM हरू च्याटबट र पाठ उत्पादनमा मात्र सीमित छैनन्। Embeddings प्रयोग गरेर खोज अनुप्रयोगहरू पनि बनाउन सकिन्छ। Embeddings डेटाका संख्यात्मक प्रतिनिधित्व हुन्, जसलाई भेक्टर पनि भनिन्छ, र तिनलाई डेटाको अर्थमा आधारित खोजका लागि प्रयोग गर्न सकिन्छ।

यस पाठमा, तपाईं हाम्रो शैक्षिक स्टार्टअपका लागि खोज अनुप्रयोग बनाउनुहुनेछ। हाम्रो स्टार्टअप विकासशील देशका विद्यार्थीहरूलाई निःशुल्क शिक्षा प्रदान गर्ने गैरनाफामूलक संस्था हो। यस स्टार्टअपसँग विद्यार्थीहरूले AI बारे सिक्न प्रयोग गर्न सक्ने धेरै YouTube भिडियोहरू छन्। हाम्रो स्टार्टअप विद्यार्थीहरूलाई प्रश्न टाइप गरेर YouTube भिडियो खोज्न मिल्ने अनुप्रयोग बनाउन चाहन्छ।

उदाहरणका लागि, विद्यार्थीले 'Jupyter Notebooks के हुन्?' वा 'Azure ML के हो?' टाइप गर्न सक्छन्। त्यसपछि खोज अनुप्रयोगले प्रश्नसँग सम्बन्धित YouTube भिडियोहरूको सूची देखाउनेछ र अझ राम्रो कुरा, प्रश्नको उत्तर रहेको भिडियोको ठ्याक्कै स्थानको लिङ्क पनि दिनेछ।

## परिचय

यस पाठमा हामी निम्न विषयहरू समेट्नेछौं:

- अर्थमा आधारित खोज र कुञ्जीशब्द खोजको तुलना।
- Text Embeddings के हुन्।
- Text Embeddings Index बनाउने तरिका।
- Text Embeddings Index मा खोज्ने तरिका।

## सिकाइका लक्ष्यहरू

यो पाठ पूरा गरेपछि, तपाईं निम्न कार्य गर्न सक्नुहुनेछ:

- अर्थमा आधारित खोज र कुञ्जीशब्द खोजबीचको भिन्नता छुट्याउन।
- Text Embeddings के हुन् भनेर व्याख्या गर्न।
- डेटा खोज्न Embeddings प्रयोग गर्ने अनुप्रयोग बनाउन।

## खोज अनुप्रयोग किन बनाउने?

खोज अनुप्रयोग बनाउनाले तपाईंलाई डेटा खोज्न Embeddings कसरी प्रयोग गर्ने भनेर बुझ्न मद्दत गर्नेछ। तपाईंले विद्यार्थीहरूलाई छिटो जानकारी खोज्न उपयोगी हुने खोज अनुप्रयोग कसरी बनाउने भनेर पनि सिक्नुहुनेछ।

यस पाठमा Microsoft को [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) YouTube च्यानलका ट्रान्सक्रिप्टहरूको Embedding Index समावेश छ। AI Show, AI र मेसिन लर्निङबारे सिकाउने YouTube च्यानल हो। Embedding Index मा अक्टोबर 2023 सम्मका प्रत्येक YouTube ट्रान्सक्रिप्टका Embeddings छन्। तपाईंले हाम्रो स्टार्टअपका लागि खोज अनुप्रयोग बनाउन यो Embedding Index प्रयोग गर्नुहुनेछ। खोज अनुप्रयोगले प्रश्नको उत्तर रहेको भिडियोको स्थानको लिङ्क दिन्छ। विद्यार्थीहरूलाई आवश्यक जानकारी छिटो खोज्न यो उत्कृष्ट तरिका हो।

तल 'के तपाईं azure ml सँग rstudio प्रयोग गर्न सक्नुहुन्छ?' भन्ने प्रश्नका लागि अर्थमा आधारित क्वेरीको उदाहरण छ। YouTube URL हेर्नुहोस्, त्यसमा प्रश्नको उत्तर रहेको भिडियोको स्थानमा पुर्‍याउने टाइमस्ट्याम्प देख्नुहुनेछ।

!["के तपाईं Azure ML सँग rstudio प्रयोग गर्न सक्नुहुन्छ" भन्ने प्रश्नका लागि अर्थमा आधारित क्वेरी](../../../translated_images/ne/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## अर्थमा आधारित खोज के हो?

अब तपाईंलाई अर्थमा आधारित खोज के हो भन्ने जिज्ञासा हुन सक्छ। यो खोज प्रविधिले सान्दर्भिक नतिजा दिन क्वेरीका शब्दहरूको अर्थ प्रयोग गर्छ।

यहाँ अर्थमा आधारित खोजको एउटा उदाहरण छ। मानौं तपाईं कार किन्न खोज्दै हुनुहुन्छ र 'मेरो सपनाको कार' भनेर खोज्नुहुन्छ। अर्थमा आधारित खोजले तपाईं कारबारे `dreaming` गरिरहनुभएको छैन, बरु आफ्नो `ideal` कार किन्न खोज्दै हुनुहुन्छ भन्ने बुझ्छ। अर्थमा आधारित खोजले तपाईंको अभिप्राय बुझेर सान्दर्भिक नतिजा दिन्छ। यसको विकल्प हो `keyword search` जसले शाब्दिक रूपमा कारबारेका सपनाहरू खोज्छ र प्रायः असान्दर्भिक नतिजा दिन्छ।

## Text Embeddings के हुन्?

[Text embeddings](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) भनेको [प्राकृतिक भाषा प्रशोधन](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst)मा प्रयोग हुने पाठ प्रतिनिधित्व गर्ने प्रविधि हो। Text embeddings पाठका अर्थगत संख्यात्मक प्रतिनिधित्व हुन्। मेसिनले सजिलै बुझ्न सक्ने गरी डेटा प्रस्तुत गर्न Embeddings प्रयोग गरिन्छ। Text embeddings बनाउन धेरै मोडेल छन्; यस पाठमा हामी OpenAI Embedding Model प्रयोग गरेर embeddings बनाउनमा ध्यान केन्द्रित गर्नेछौं।

यहाँ एउटा उदाहरण छ। AI Show YouTube च्यानलको एउटा एपिसोडको ट्रान्सक्रिप्टमा निम्न पाठ छ भनेर कल्पना गर्नुहोस्:

```text
Today we are going to learn about Azure Machine Learning.
```

हामी यो पाठ OpenAI Embedding API मा पठाउनेछौं र यसले 1536 सङ्ख्याहरू मिलेर बनेको निम्न embedding अर्थात् भेक्टर फर्काउनेछ। भेक्टरको प्रत्येक सङ्ख्याले पाठको फरक पक्षलाई जनाउँछ। छोटकरीका लागि, यहाँ भेक्टरका पहिलो 10 सङ्ख्या दिइएका छन्।

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Embedding index कसरी बनाइन्छ?

यस पाठको Embedding index Python स्क्रिप्टहरूको शृङ्खला प्रयोग गरेर बनाइएको थियो। तपाईंले यस पाठको 'scripts [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) मा स्क्रिप्टहरू र तिनका निर्देशनहरू पाउनुहुनेछ। 'scripts` फोल्डरमा। Embedding Index तपाईंलाई उपलब्ध गराइएको हुनाले यो पाठ पूरा गर्न यी स्क्रिप्टहरू चलाउनु पर्दैन।

स्क्रिप्टहरूले निम्न कार्यहरू गर्छन्:

1. यस [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) प्लेलिस्टमा रहेको प्रत्येक YouTube भिडियोको ट्रान्सक्रिप्ट डाउनलोड गरिन्छ।
2. यसको प्रयोग गरेर [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), YouTube ट्रान्सक्रिप्टको पहिलो 3 मिनेटबाट वक्ताको नाम निकाल्ने प्रयास गरिन्छ। प्रत्येक भिडियोको वक्ताको नाम यस नामको Embedding Index मा भण्डारण गरिन्छ `embedding_index_3m.json`.
3. त्यसपछि ट्रान्सक्रिप्टको पाठलाई यस्ता खण्डमा विभाजन गरिन्छ: **3 मिनेटका पाठ खण्डहरू**. खण्डको Embedding अधुरो नहोस् र खोजका लागि राम्रो सन्दर्भ मिलोस् भनेर प्रत्येक खण्डमा अर्को खण्डका लगभग 20 शब्द पनि समावेश गरिन्छ।
4. त्यसपछि प्रत्येक पाठ खण्डलाई 60 शब्दमा सारांश बनाउन OpenAI Chat API मा पठाइन्छ। सारांश पनि Embedding Index मा भण्डारण गरिन्छ `embedding_index_3m.json`.
5. अन्त्यमा, खण्डको पाठ OpenAI Embedding API मा पठाइन्छ। Embedding API ले खण्डको अर्थ जनाउने 1536 सङ्ख्याको भेक्टर फर्काउँछ। खण्डलाई OpenAI Embedding भेक्टरसँगै Embedding Index मा भण्डारण गरिन्छ `embedding_index_3m.json`.

### भेक्टर डेटाबेसहरू

पाठलाई सरल बनाउन, Embedding Index यस नामको JSON फाइलमा भण्डारण गरिन्छ `embedding_index_3m.json` र Pandas DataFrame मा लोड गरिन्छ। तर उत्पादन वातावरणमा Embedding Index लाई यस्ता भेक्टर डेटाबेसमा भण्डारण गरिन्छ: [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst)यी केही उदाहरण मात्र हुन्।

## कोसाइन समानता बुझ्ने

हामीले text embeddings बारे सिक्यौं। अब अर्को चरण भनेको डेटा खोज्न text embeddings कसरी प्रयोग गर्ने र विशेष गरी कोसाइन समानता प्रयोग गरेर दिइएको क्वेरीसँग सबैभन्दा मिल्दोजुल्दो embeddings कसरी पत्ता लगाउने भनेर सिक्नु हो।

### कोसाइन समानता के हो?

कोसाइन समानता दुई भेक्टरबीचको समानताको मापन हो। यसलाई यस नामले पनि चिनिन्छ `nearest neighbor search`। कोसाइन समानता खोज गर्न तपाईंले _भेक्टरमा रूपान्तरण_ गर्नुपर्छ, यसका लागि: _क्वेरी_ को पाठलाई OpenAI Embedding API प्रयोग गरेर। त्यसपछि _कोसाइन समानता_ क्वेरी भेक्टर र Embedding Index मा रहेका प्रत्येक भेक्टरबीच गणना गर्नुहोस्। याद गर्नुहोस्, Embedding Index मा प्रत्येक YouTube ट्रान्सक्रिप्टको पाठ खण्डका लागि एउटा भेक्टर हुन्छ। अन्त्यमा, नतिजाहरूलाई कोसाइन समानताका आधारमा क्रमबद्ध गर्नुहोस्। सबैभन्दा बढी कोसाइन समानता भएका पाठ खण्डहरू क्वेरीसँग सबैभन्दा मिल्दोजुल्दो हुन्छन्।

गणितीय दृष्टिकोणबाट, कोसाइन समानताले बहुआयामिक स्थानमा प्रक्षेपित दुई भेक्टरबीचको कोणको कोसाइन मापन गर्छ। यो मापन उपयोगी छ, किनकि आकारका कारण दुई कागजात युक्लिडियन दूरीका आधारमा टाढा भए पनि तिनबीचको कोण सानो र त्यसैले कोसाइन समानता उच्च हुन सक्छ। कोसाइन समानताका समीकरणबारे थप जानकारीका लागि हेर्नुहोस् [कोसाइन समानता](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## तपाईंको पहिलो खोज अनुप्रयोग बनाउने

अब हामी Embeddings प्रयोग गरेर खोज अनुप्रयोग कसरी बनाउने भनेर सिक्नेछौं। यस अनुप्रयोगले विद्यार्थीहरूलाई प्रश्न टाइप गरेर भिडियो खोज्न दिनेछ। यसले प्रश्नसँग सम्बन्धित भिडियोहरूको सूची र प्रश्नको उत्तर रहेको भिडियोको स्थानको लिङ्क पनि दिनेछ।

यो समाधान Python 3.10 वा पछिल्लो संस्करण प्रयोग गरेर Windows 11, macOS र Ubuntu 22.04 मा बनाइएको र परीक्षण गरिएको थियो। तपाईं यहाँबाट Python डाउनलोड गर्न सक्नुहुन्छ [python.org](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst).

## कार्यभार - विद्यार्थीहरूलाई सक्षम बनाउन खोज अनुप्रयोग बनाउने

हामीले यस पाठको सुरुवातमा हाम्रो स्टार्टअपको परिचय दिएका थियौं। अब विद्यार्थीहरूलाई आफ्ना मूल्याङ्कनका लागि खोज अनुप्रयोग बनाउन सक्षम बनाउने समय आएको छ।

यस कार्यभारमा, तपाईंले खोज अनुप्रयोग बनाउन प्रयोग हुने Azure OpenAI Services सिर्जना गर्नुहुनेछ। तपाईंले निम्न Azure OpenAI Services सिर्जना गर्नुहुनेछ। यो कार्यभार पूरा गर्न तपाईंलाई Azure subscription चाहिन्छ।

### Azure Cloud Shell सुरु गर्नुहोस्

1. यहाँ साइन इन गर्नुहोस्: [Azure portal](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Azure portal को माथिल्लो दायाँ कुनामा रहेको Cloud Shell आइकन चयन गर्नुहोस्।
3. चयन गर्नुहोस्: **Bash** वातावरणको प्रकारका रूपमा।

#### रिसोर्स समूह सिर्जना गर्नुहोस्

> यी निर्देशनहरूका लागि हामी East US मा "semantic-video-search" नामको रिसोर्स समूह प्रयोग गर्दैछौं।
> तपाईं रिसोर्स समूहको नाम परिवर्तन गर्न सक्नुहुन्छ, तर रिसोर्सहरूको स्थान परिवर्तन गर्दा
> यो जाँच गर्नुहोस्: [मोडेल उपलब्धता तालिका](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Azure OpenAI Service रिसोर्स सिर्जना गर्नुहोस्

Azure OpenAI Service रिसोर्स सिर्जना गर्न Azure Cloud Shell बाट निम्न कमाण्ड चलाउनुहोस्।

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### यस अनुप्रयोगमा प्रयोग गर्न endpoint र keys प्राप्त गर्नुहोस्

Azure OpenAI Service रिसोर्सका endpoint र keys प्राप्त गर्न Azure Cloud Shell बाट निम्न कमाण्डहरू चलाउनुहोस्।

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### OpenAI Embedding मोडेल डिप्लोय गर्नुहोस्

OpenAI Embedding मोडेल डिप्लोय गर्न Azure Cloud Shell बाट निम्न कमाण्ड चलाउनुहोस्।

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

खोल्नुहोस्: [समाधान नोटबुक](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) GitHub Codespaces मा र Jupyter Notebook मा भएका निर्देशनहरू पालना गर्नुहोस्।

तपाईंले नोटबुक चलाउँदा क्वेरी प्रविष्ट गर्न अनुरोध गरिनेछ। इनपुट बक्स यस्तो देखिनेछ:

![प्रयोगकर्ताले क्वेरी प्रविष्ट गर्ने इनपुट बक्स](../../../translated_images/ne/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## उत्कृष्ट काम! आफ्नो सिकाइ जारी राख्नुहोस्

यो पाठ पूरा गरेपछि, हाम्रो यो सङ्ग्रह हेर्नुहोस्: [Generative AI सिकाइ सङ्ग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) आफ्नो Generative AI ज्ञान थप बढाउँदै जान!

पाठ 9 मा जानुहोस्, जहाँ हामी यसबारे हेर्नेछौं: [छवि उत्पादन गर्ने अनुप्रयोगहरू बनाउने तरिका](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->