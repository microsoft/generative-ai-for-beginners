# అధునాతన ప్రాంప్ట్‌లను రూపొందించడం

[![అధునాతన ప్రాంప్ట్‌లను రూపొందించడం](../../../translated_images/te/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

మునుపటి అధ్యాయంలో నేర్చుకున్న కొన్ని విషయాలను మళ్లీ గుర్తుచేసుకుందాం:

> ప్రాంప్ట్ _ఇంజినీరింగ్_ అనేది మనం **మరింత సందర్భోచితమైన ప్రతిస్పందనల వైపు మోడల్‌ను నడిపించే** మరింత ఉపయోగకరమైన సూచనలు లేదా సందర్భాన్ని అందించే ప్రక్రియ.

ప్రాంప్ట్‌లు రాయడంలో రెండు దశలు కూడా ఉన్నాయి: సంబంధిత సందర్భాన్ని అందించి ప్రాంప్ట్‌ను నిర్మించడం, అలాగే _ఆప్టిమైజేషన్_, ప్రాంప్ట్‌ను క్రమంగా ఎలా మెరుగుపరచాలనేది.

ఈ దశలో, ప్రాంప్ట్‌లు ఎలా రాయాలో మనకు కొంత ప్రాథమిక అవగాహన ఉంది, కానీ మనం మరింత లోతుగా తెలుసుకోవాలి. ఈ అధ్యాయంలో, మీరు వివిధ ప్రాంప్ట్‌లను ప్రయత్నించడం నుంచి ఒక ప్రాంప్ట్ మరొకదానికంటే ఎందుకు మెరుగైనదో అర్థం చేసుకునే స్థాయికి వెళ్తారు. ఏ LLMకైనా వర్తించే కొన్ని ప్రాథమిక పద్ధతులను అనుసరించి ప్రాంప్ట్‌లను ఎలా నిర్మించాలో నేర్చుకుంటారు.

## పరిచయం

ఈ అధ్యాయంలో, మేము ఈ అంశాలను చర్చిస్తాము:

- మీ ప్రాంప్ట్‌లకు విభిన్న పద్ధతులను వర్తింపజేసి ప్రాంప్ట్ ఇంజినీరింగ్‌పై మీ పరిజ్ఞానాన్ని విస్తరించుకోండి.
- ఫలితాన్ని వైవిధ్యంగా మార్చేలా మీ ప్రాంప్ట్‌లను కాన్ఫిగర్ చేయడం.

## నేర్చుకునే లక్ష్యాలు

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, మీరు చేయగలిగేది:

- మీ ప్రాంప్ట్‌ల ఫలితాన్ని మెరుగుపరిచే ప్రాంప్ట్ ఇంజినీరింగ్ పద్ధతులను వర్తింపజేయడం.
- వైవిధ్యంగా లేదా నిర్ణీతంగా ఉండే ప్రాంప్టింగ్ చేయడం.

## ప్రాంప్ట్ ఇంజినీరింగ్

ప్రాంప్ట్ ఇంజినీరింగ్ అనేది కోరుకున్న ఫలితాన్ని అందించే ప్రాంప్ట్‌లను రూపొందించే ప్రక్రియ. ప్రాంప్ట్ ఇంజినీరింగ్ అంటే కేవలం టెక్స్ట్ ప్రాంప్ట్ రాయడం మాత్రమే కాదు. ఇది ఇంజినీరింగ్ విభాగం కాదు; కోరుకున్న ఫలితాన్ని పొందడానికి మీరు వర్తింపజేయగల పద్ధతుల సమాహారం.

### ప్రాంప్ట్‌కు ఒక ఉదాహరణ

ఇలాంటి ఒక ప్రాథమిక ప్రాంప్ట్‌ను తీసుకుందాం:

> భౌగోళికంపై 10 ప్రశ్నలు రూపొందించండి.

ఈ ప్రాంప్ట్‌లో, మీరు నిజానికి విభిన్న ప్రాంప్టింగ్ పద్ధతులను వర్తింపజేస్తున్నారు.

దీన్ని విడదీసి చూద్దాం.

- **సందర్భం**, ఇది "భౌగోళికం" గురించి ఉండాలని మీరు నిర్దేశిస్తారు.
- **ఫలితాన్ని పరిమితం చేయడం**, మీకు 10 కంటే ఎక్కువ ప్రశ్నలు వద్దు.

### సాధారణ ప్రాంప్టింగ్ పరిమితులు

మీకు కావాల్సిన ఫలితం రావచ్చు లేదా రాకపోవచ్చు. ప్రశ్నలు రూపొందుతాయి, కానీ భౌగోళికం చాలా విస్తృతమైన అంశం; కింది కారణాల వల్ల మీకు కావాల్సినది రాకపోవచ్చు:

- **విస్తృతమైన అంశం**, అవి దేశాలు, రాజధానులు, నదులు మొదలైన వాటి గురించి ఉంటాయో మీకు తెలియదు.
- **ఆకృతి**, ప్రశ్నలు ఒక నిర్దిష్ట ఆకృతిలో ఉండాలని మీరు కోరుకుంటే?

ప్రాంప్ట్‌లను రూపొందించేటప్పుడు పరిగణించాల్సిన విషయాలు చాలా ఉన్నాయని మీరు చూడవచ్చు.

ఇప్పటివరకు, ఒక సాధారణ ప్రాంప్ట్ ఉదాహరణను చూశాం; అయితే ఉత్పాదక AI అనేక పాత్రలు, పరిశ్రమల్లోని వ్యక్తులకు సహాయం చేయడానికి ఇంకా చాలా చేయగలదు. ఇప్పుడు కొన్ని ప్రాథమిక పద్ధతులను పరిశీలిద్దాం.

### ప్రాంప్టింగ్ పద్ధతులు

ముందుగా, ప్రాంప్టింగ్ అనేది LLM యొక్క ఒక _ఉద్భవించే_ లక్షణమని మనం అర్థం చేసుకోవాలి. అంటే, ఇది మోడల్‌లో అంతర్నిర్మితంగా ఉన్న ఫీచర్ కాదు; మోడల్‌ను ఉపయోగిస్తున్నప్పుడు మనం కనుగొనే విషయం.

LLMకు ప్రాంప్ట్ ఇవ్వడానికి మనం ఉపయోగించగల కొన్ని ప్రాథమిక పద్ధతులు ఉన్నాయి. వాటిని పరిశీలిద్దాం.

- **జీరో-షాట్ ప్రాంప్టింగ్**, ఇది ప్రాంప్టింగ్‌లో అత్యంత ప్రాథమిక రూపం. LLM తన శిక్షణ డేటాపై మాత్రమే ఆధారపడి సమాధానం ఇవ్వాలని కోరే ఒకే ప్రాంప్ట్ ఇది.
- **ఫ్యూ-షాట్ ప్రాంప్టింగ్**, ఈ రకమైన ప్రాంప్టింగ్‌లో, ప్రతిస్పందనను రూపొందించడానికి ఆధారంగా ఉపయోగించగల ఒకటి లేదా అంతకంటే ఎక్కువ ఉదాహరణలను అందించడం ద్వారా LLMకు మార్గనిర్దేశం చేస్తారు.
- **ఆలోచనా శ్రేణి**, ఈ రకమైన ప్రాంప్టింగ్‌లో, సమస్యను దశలవారీగా ఎలా విభజించాలో LLMకు చెబుతారు.
- **రూపొందించిన జ్ఞానం**, ప్రాంప్ట్ ప్రతిస్పందనను మెరుగుపరచడానికి, ప్రాంప్ట్‌తో పాటు రూపొందించిన వాస్తవాలు లేదా జ్ఞానాన్ని అదనంగా అందించవచ్చు.
- **సులభం నుంచి క్లిష్టం వరకు**, ఆలోచనా శ్రేణి పద్ధతిలాగే, ఈ పద్ధతిలో సమస్యను దశల శ్రేణిగా విభజించి, ఆ దశలను క్రమంగా పూర్తి చేయమని అడుగుతారు.
- **స్వీయ-మెరుగుదల**, ఈ పద్ధతిలో LLM ఫలితాన్ని సమీక్షించి, దాన్ని మెరుగుపరచమని అడుగుతారు.
- **మైయూటిక్ ప్రాంప్టింగ్**. ఇక్కడ మీరు కోరుకునేది, LLM సమాధానం సరైనదని నిర్ధారించుకోవడం; అందుకోసం సమాధానంలోని వివిధ భాగాలను వివరించమని దాన్ని అడగాలి. ఇది స్వీయ-మెరుగుదల పద్ధతిలో ఒక రూపం.

### జీరో-షాట్ ప్రాంప్టింగ్

ఈ ప్రాంప్టింగ్ శైలి చాలా సరళమైనది; ఇందులో ఒకే ప్రాంప్ట్ ఉంటుంది. మీరు LLMల గురించి నేర్చుకోవడం ప్రారంభించినప్పుడు బహుశా ఇదే పద్ధతిని ఉపయోగిస్తుండవచ్చు. ఇదిగో ఒక ఉదాహరణ:

- ప్రాంప్ట్: "బీజగణితం అంటే ఏమిటి?"
- సమాధానం: "బీజగణితం అనేది గణిత చిహ్నాలను, వాటిని మార్చడానికి సంబంధించిన నియమాలను అధ్యయనం చేసే గణితశాస్త్రంలోని ఒక శాఖ."

### ఫ్యూ-షాట్ ప్రాంప్టింగ్

ఈ ప్రాంప్టింగ్ శైలి, అభ్యర్థనతో పాటు కొన్ని ఉదాహరణలను అందించడం ద్వారా మోడల్‌కు సహాయపడుతుంది. ఇందులో పని-నిర్దిష్టమైన అదనపు డేటాతో కూడిన ఒకే ప్రాంప్ట్ ఉంటుంది. ఇదిగో ఒక ఉదాహరణ:

- ప్రాంప్ట్: "షేక్స్పియర్ శైలిలో ఒక కవిత రాయండి. షేక్స్పియర్ సొనెట్‌లకు కొన్ని ఉదాహరణలు ఇవి:
  సొనెట్ 18: 'నిన్ను వేసవి రోజుతో పోల్చనా? నీవు మరింత సుందరమైనవాడివి, మరింత మృదువైనవాడివి...'
  సొనెట్ 116: 'నిజమైన మనసుల వివాహానికి నేను అడ్డంకులు కల్పించను. మార్పు వచ్చినప్పుడు మారిపోయేదీ ప్రేమ కాదు...'
  సొనెట్ 132: 'నీ కళ్లను నేను ప్రేమిస్తున్నాను; అవి, నాపై జాలితో, నీ హృదయం నన్ను నిరాదరణతో బాధిస్తోందని తెలుసుకుంటూ,...'
  ఇప్పుడు, చంద్రుని అందం గురించి ఒక సొనెట్ రాయండి."
- సమాధానం: "ఆకాశంలో చంద్రుడు మృదువుగా మెరుస్తున్నాడు, వెండి కాంతితో తన సున్నితమైన అందాన్ని విరజిమ్ముతున్నాడు,..."

ఉదాహరణలు కోరుకున్న ఫలితానికి సంబంధించిన సందర్భం, ఆకృతి లేదా శైలిని LLMకు అందిస్తాయి. అవి నిర్దిష్టమైన పనిని అర్థం చేసుకుని, మరింత ఖచ్చితమైన మరియు సందర్భోచితమైన ప్రతిస్పందనలను రూపొందించడానికి మోడల్‌కు సహాయపడతాయి.

### ఆలోచనా శ్రేణి

ఆలోచనా శ్రేణి చాలా ఆసక్తికరమైన పద్ధతి; ఎందుకంటే ఇందులో LLMను దశల శ్రేణి ద్వారా నడిపిస్తారు. ఏదైనా ఎలా చేయాలో అర్థం చేసుకునేలా LLMకు సూచించడం దీని ఉద్దేశం. ఆలోచనా శ్రేణి లేకుండా, దానితో కలిపి ఇచ్చిన కింది ఉదాహరణను పరిశీలించండి:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM 5 అని సమాధానమిస్తుంది, అది తప్పు. లెక్క ప్రకారం సరైన సమాధానం 1 ఆపిల్ (5 -3 -2 + 1 = 1).

అయితే, దీన్ని సరిగ్గా చేయడం LLMకు ఎలా నేర్పగలం?

ఆలోచనా శ్రేణిని ప్రయత్నిద్దాం. ఆలోచనా శ్రేణిని వర్తింపజేయడం అంటే:

1. LLMకు ఇలాంటి ఉదాహరణ ఇవ్వండి.
1. లెక్కను, దాన్ని సరిగ్గా ఎలా చేయాలో చూపండి.
1. అసలు ప్రాంప్ట్‌ను అందించండి.

ఇలా చేయాలి:

- ప్రాంప్ట్: "లిసా వద్ద 7 ఆపిల్స్ ఉన్నాయి; ఆమె 1 ఆపిల్‌ను విసిరేస్తుంది, బార్ట్‌కు 4 ఆపిల్స్ ఇస్తుంది, బార్ట్ ఒకటి తిరిగి ఇస్తాడు:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  ఆలిస్ వద్ద 5 ఆపిల్స్ ఉన్నాయి; ఆమె 3 ఆపిల్స్‌ను విసిరేస్తుంది, బాబ్‌కు 2 ఇస్తుంది, బాబ్ ఒకటి తిరిగి ఇస్తాడు. ఆలిస్ వద్ద ఎన్ని ఆపిల్స్ ఉన్నాయి?"
  సమాధానం: 1

మరొక ఉదాహరణ, ఒక లెక్క, ఆ తర్వాత అసలు ప్రాంప్ట్‌తో చాలా పొడవైన ప్రాంప్ట్‌లను రాసి, సరైన సమాధానమైన 1కు ఎలా చేరుకున్నామో గమనించండి.

ఆలోచనా శ్రేణి చాలా శక్తివంతమైన పద్ధతి అని మీరు చూడవచ్చు.

### రూపొందించిన జ్ఞానం

ప్రాంప్ట్‌ను నిర్మించేటప్పుడు, మీ కంపెనీ డేటాను ఉపయోగించి అలా చేయాలనుకునే సందర్భాలు చాలా ఉంటాయి. ప్రాంప్ట్‌లోని ఒక భాగం కంపెనీ నుంచి రావాలి; మరో భాగం మీరు ఆసక్తి చూపుతున్న అసలు ప్రాంప్ట్ అయి ఉండాలి.

ఉదాహరణకు, మీరు బీమా రంగంలో ఉంటే మీ ప్రాంప్ట్ ఇలా ఉండవచ్చు:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

పైన, టెంప్లేట్‌ను ఉపయోగించి ప్రాంప్ట్ ఎలా నిర్మించబడిందో చూడవచ్చు. టెంప్లేట్‌లో, ఇలా సూచించిన అనేక వేరియబుల్స్ ఉన్నాయి `{{variable}}`, అవి కంపెనీ API నుంచి వచ్చిన వాస్తవ విలువలతో భర్తీ చేయబడతాయి.

మీ కంపెనీ కంటెంట్‌తో వేరియబుల్స్ భర్తీ చేసిన తర్వాత ప్రాంప్ట్ ఎలా ఉంటుందో ఒక ఉదాహరణ ఇక్కడ ఉంది:

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- Car, cheap, 500 USD
- Car, expensive, 1100 USD
- Home, cheap, 600 USD
- Home, expensive, 1200 USD
- Life, cheap, 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000
Requirements: Car, Home, and Life insurance
```

ఈ ప్రాంప్ట్‌ను LLM ద్వారా అమలు చేస్తే, ఇలాంటి ప్రతిస్పందన వస్తుంది:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

అది లైఫ్ ఇన్సూరెన్స్‌ను కూడా సూచిస్తోందని మీరు చూడవచ్చు; అలా చేయకూడదు. ఏది అనుమతించవచ్చో ప్రాంప్ట్‌లో మరింత స్పష్టంగా చెప్పడానికి దాన్ని మార్చి ఆప్టిమైజ్ చేయాల్సిన అవసరం ఉందని ఈ ఫలితం సూచిస్తోంది. కొంత _ప్రయత్నం మరియు పొరపాటు_, తర్వాత, కింది ప్రాంప్ట్‌కు చేరుకుంటాం:

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- type: Car, cheap, cost: 500 USD
- type: Car, expensive, cost: 1100 USD
- type: Home, cheap, cost: 600 USD
- type: Home, expensive, cost: 1200 USD
- type: Life, cheap, cost: 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000 restrict choice to types: Car, Home
```

జోడించడం వల్ల _రకం_ మరియు _ఖర్చు_ అలాగే ఈ కీవర్డ్‌ను ఉపయోగించడం వల్ల _పరిమితం చేయి_ మనకు ఏమి కావాలో LLM అర్థం చేసుకోవడానికి సహాయపడుతుంది.

ఇప్పుడు మనకు కింది ప్రతిస్పందన వస్తుంది:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

ఈ ఉదాహరణ ఉద్దేశం ఏమిటంటే, ఇలాంటి ప్రాథమిక పద్ధతిని ఉపయోగిస్తున్నప్పటికీ _రూపొందించిన జ్ఞానం_, కోరుకున్న ఫలితాన్ని పొందడానికి చాలా సందర్భాల్లో ప్రాంప్ట్‌ను ఆప్టిమైజ్ చేయాల్సి ఉంటుందని చూపడం.

### సులభం నుంచి క్లిష్టం వరకు

సులభం నుంచి క్లిష్టం వరకు చేసే ప్రాంప్టింగ్ ఉద్దేశం, పెద్ద సమస్యను ఉపసమస్యలుగా విభజించడం. అలా చేయడం ద్వారా, పెద్ద సమస్యను ఎలా "సాధించాలో" LLMకు మార్గనిర్దేశం చేయడంలో మీరు సహాయపడతారు. ఉదాహరణకు, డేటా సైన్స్‌లో ఒక సమస్యను ఇలా విభజించమని LLMను అడగవచ్చు:

> ప్రాంప్ట్: 5 దశల్లో డేటా సైన్స్‌ను ఎలా నిర్వహించాలి?

మీ AI సహాయకుడు ఇలా సమాధానమిస్తుంది:

1. డేటాను సేకరించండి
1. డేటాను శుభ్రపరచండి
1. డేటాను విశ్లేషించండి
1. డేటాను గ్రాఫ్‌లో చూపండి
1. డేటాను ప్రదర్శించండి

### స్వీయ-మెరుగుదల, ఫలితాల సమీక్ష

ఉత్పాదక AIలు మరియు LLMల ఫలితాలను నమ్మలేరు. వాటిని ధృవీకరించాలి. ఎందుకంటే, LLM మీకు సరైనదాన్ని కాకుండా, తర్వాత చెప్పడానికి అత్యంత సంభావ్యమైనదాన్ని మాత్రమే అందిస్తుంది. అందువల్ల, LLMను తననే సమీక్షించమని అడగడం మంచి ఆలోచన; ఇదే మనల్ని స్వీయ-మెరుగుదల పద్ధతికి తీసుకువెళ్తుంది.

ఇది పనిచేసే విధానం ఏమిటంటే, మీరు కింది దశలను అనుసరిస్తారు:

1. సమస్యను పరిష్కరించమని LLMను అడిగే ప్రారంభ ప్రాంప్ట్
1. LLM సమాధానమిస్తుంది
1. మీరు సమాధానాన్ని సమీక్షించి, మెరుగుపరచమని AIను అడుగుతారు
1. ఈసారి సమీక్షను పరిగణనలోకి తీసుకుని, తాను రూపొందించిన పరిష్కారాలను సూచిస్తూ LLM మళ్లీ సమాధానమిస్తుంది

ఈ ప్రక్రియను మీకు కావలసినన్ని సార్లు పునరావృతం చేయవచ్చు.

ఈ పద్ధతిని ఉపయోగించిన ఒక ఉదాహరణ ఇక్కడ ఉంది:

> ప్రాంప్ట్: "products మరియు customers రూట్‌లతో Python Web APIని రూపొందించండి"

AI సమాధానం:

```python
import flask
app = Flask(__name__)

@app.route('/products')
def products():
    return 'Products'

@app.route('/customers')
def customers():
    return 'Customers'
```

> ప్రాంప్ట్: పై కోడ్‌కు 3 మెరుగుదలలను సూచించండి

AI సమాధానం:

```text
Sure, here are three suggestions to improve the code:

Import the correct module: The first line should import Flask instead of flask. The correct import statement should be from flask import Flask.

Add a main function: Add a if __name__ == '__main__': block to the end of the file to run the application when the file is executed.

Use f-strings: Use f-strings to format the return statements in the route functions. For example, return 'Products' can be changed to return f'This is the {request.path} page'.
```

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/products')
def products():
    return f'This is the {request.path} page'

@app.route('/customers')
def customers():
    return f'This is the {request.path} page'

if __name__ == '__main__':
    app.run()
```

మీరు చూడగలిగినట్లుగా, మొదటి సమాధానాన్ని సమీక్షించినందువల్ల పై AI ప్రతిస్పందన మొదట సూచించిన కోడ్‌ను మెరుగుపరుస్తోంది.

### మైయూటిక్ ప్రాంప్టింగ్

మైయూటిక్ ప్రాంప్టింగ్ స్వీయ-మెరుగుదల పద్ధతిని పోలి ఉంటుంది, కానీ ఇందులో LLMను తన సమాధానాన్ని వివరించమని అడగడంపై ఎక్కువ దృష్టి ఉంటుంది. LLM ఫలితంలోని అసంగతతలను తగ్గించి, అది సరైన సమాధానానికి చేరుకునేలా చేయడం దీని లక్ష్యం. అనుసరించాల్సిన పని విధానం ఇలా ఉంటుంది:

1. ఒక ప్రశ్నకు సమాధానం చెప్పమని LLMను అడగండి
1. సమాధానంలోని ప్రతి భాగానికి, దాన్ని మరింత వివరంగా వివరించమని LLMను అడగండి.
1. అసంగతతలు ఉంటే, అసంగతమైన భాగాలను విస్మరించండి.

అన్ని భాగాలను పరిశీలించి, సమాధానంతో సంతృప్తి చెందే వరకు 2 మరియు 3 దశలను పునరావృతం చేయండి.

ఈ ప్రాంప్ట్ ఒక ఉదాహరణ:

> ప్రాంప్ట్: మహమ్మారిని తగ్గించడానికి 5 దశల్లో సంక్షోభ ప్రణాళికను ఎలా రూపొందించగలను?
> LLM సమాధానం:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

ఇది 5 దశలను గుర్తించింది; కానీ ఇవి సరైనవో లేదో నిర్ధారించగలమా? ప్రతి దశను వివరించమని LLMను అడుగుదాం:

> ప్రాంప్ట్: మొదటి దశను మరింత వివరంగా వివరించండి. మహమ్మారి వల్ల కలిగే ప్రమాదాలు ఏమిటి?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

ఈ దశలో, LLM సరైనదని నిర్ధారించుకోవాలనుకుంటున్నాం. అందుకే మొదటి ప్రమాదాన్ని మరింత వివరంగా వివరించమని అడిగి, అది పైన ఇచ్చిన సమాధానంతో సరిపోతుందని ఆశిస్తాం:

> ప్రాంప్ట్: మహమ్మారిలో అతిపెద్ద ప్రమాదం ఏది, ఎందుకు?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> మహమ్మారిలోని రెండు అతిపెద్ద ప్రమాదాలు ఏమిటి?

```text
The two biggest risks are loss of life and loss of business.
```

ఈ దశలో, LLM పరస్పర విరుద్ధత లేకుండా స్పందిస్తూ "జీవితం" మరియు "వ్యాపారం" రెండే అతిపెద్ద ప్రమాదాలని పేర్కొంటోంది. ఇప్పుడు తర్వాతి దశకు వెళ్లి, కొంతవరకు నమ్మకంగా ఉండవచ్చు. అయినప్పటికీ, LLMను గుడ్డిగా నమ్మకూడదు; ఫలితాన్ని ఎల్లప్పుడూ ధృవీకరించాలి.

## మీ ఫలితాన్ని వైవిధ్యంగా మార్చండి

LLMలు సహజంగానే అనిర్ణీతమైనవి; అంటే, ఒకే ప్రాంప్ట్‌ను ప్రతిసారి అమలు చేసినప్పుడు మీకు వేర్వేరు ఫలితాలు వస్తాయి. ఉదాహరణకు, కింది ప్రాంప్ట్‌ను ప్రయత్నించండి:

> "Python Web API కోసం కోడ్‌ను రూపొందించండి"

```python
# Import necessary modules
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result as JSON
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

అదే ప్రాంప్ట్‌ను మళ్లీ అమలు చేస్తే కొద్దిగా భిన్నమైన ప్రతిస్పందన వస్తుంది:

```python
#import necessary packages
import flask
from flask import request, jsonify

#create the Flask application
app = flask.Flask(__name__)
app.config["DEBUG"] = True

#create a list of books
books = [
    {'id': 0,
     'title': 'A Fire Upon the Deep',
     'author': 'Vernor Vinge',
     'first_sentence': 'The coldsleep itself was dreamless.',
     'year_published': '1992'},
    {'id': 1,
     'title': 'The Ones Who Walk Away From Omelas',
     'author': 'Ursula K. Le Guin',
     'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.',
     'published': '1973'},
    {'id': 2,
     'title': 'Dhalgren',
     'author': 'Samuel R. Delany',
     'first_sentence': 'to wound the autumnal city.',
     'published': '1975'}
]

#create an endpoint for the API
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Books API</h1>
<p>A prototype API for retrieving books.</p>'''

#create an endpoint to return all books
@app.route('/api/v1/resources/books/all', methods=['GET'])
def api_all():
    return jsonify(books)

#create an endpoint to return a single book
@app.route('/api/v1/resources/books', methods=['GET'])
def api_id():
    #check if an ID was provided as part of the URL
    #if ID is provided, assign it to a variable
    #if no ID is provided, display an error
    if 'id' in request.args:
        id = int(request.args['id'])
    else:
        return "Error: No id field provided. Please specify an id."

    #create an empty list for our results
    results = []

    #loop through the data and match results that fit the requested ID
    #IDs are unique, but other fields might return many results
    for book in books:
        if book['id'] == id:
            results.append(book)

    #use the jsonify function from Flask to convert our list of
    #Python dictionaries to the JSON format
    return jsonify(results)

app.run()
```

> అయితే, ఫలితంలో వైవిధ్యం సమస్యేనా?

మీరు ఏమి చేయాలనుకుంటున్నారనే దానిపై ఆధారపడి ఉంటుంది. మీకు నిర్దిష్టమైన ప్రతిస్పందన కావాలంటే, అది సమస్యే. "భౌగోళికంపై ఏవైనా 3 ప్రశ్నలను రూపొందించండి" వంటి వైవిధ్యమైన ఫలితం మీకు సరిపోతే, అది సమస్య కాదు.

### మీ ఫలితాన్ని వైవిధ్యంగా మార్చడానికి టెంపరేచర్‌ను ఉపయోగించడం

సరే, ఫలితం మరింత ఊహించదగినదిగా, అంటే మరింత నిర్ణీతంగా ఉండేలా పరిమితం చేయాలని నిర్ణయించుకున్నాం. అది ఎలా చేయాలి?

టెంపరేచర్ అనేది 0 నుంచి 1 మధ్య ఉండే విలువ. 0 అత్యంత నిర్ణీతమైనది; 1 అత్యంత వైవిధ్యమైనది. డిఫాల్ట్ విలువ 0.7. టెంపరేచర్‌ను 0.1గా సెట్ చేసి, ఒకే ప్రాంప్ట్‌ను రెండుసార్లు అమలు చేస్తే ఏమవుతుందో చూద్దాం:

> "Python Web API కోసం కోడ్‌ను రూపొందించండి"

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create an instance of the Flask class
app = flask.Flask(__name__)

#create an endpoint for the API
@app.route('/api/v1/endpoint', methods=['GET'])
def api_endpoint():
    #get the request data
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#function to process the data
def process_data(data):
    #process the data
    result = {'result': 'success'}

    #return the result
    return result

#run the Flask app
if __name__ == '__main__':
    app.run()

```

ప్రాంప్ట్‌ను మళ్లీ అమలు చేస్తే ఈ ఫలితం వస్తుంది:

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create a Flask app
app = flask.Flask(__name__)

#create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    #get the data from the request
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#define the process_data function
def process_data(data):
    #do something with the data
    result = data + 1

    #return the result
    return result

#run the app
if __name__ == '__main__':
    app.run()

```

ఈ రెండు ఫలితాల మధ్య తేడా చాలా స్వల్పంగా మాత్రమే ఉంది. ఈసారి దీనికి విరుద్ధంగా చేసి, టెంపరేచర్‌ను 0.9గా సెట్ చేద్దాం:

```python
# Import necessary libraries
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

రెండో ప్రయత్నంలో టెంపరేచర్ విలువను 0.9గా సెట్ చేస్తే:

```python
import flask
from flask import request, jsonify

# create the Flask app
app = flask.Flask(__name__)
app.config['DEBUG'] = True

# create some test data
books = [
    {'id': 0, 'title': 'A Fire Upon The Deep', 'author': 'Vernor Vinge', 'first_sentence': 'The coldsleep itself was dreamless.', 'year_published': '1992'},
    {'id': 1, 'title': 'The Ones Who Walk Away From Omelas', 'author': 'Ursula K. Le Guin', 'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.', 'published': '1973'},
    {'id': 2, 'title': 'Dhalgren', 'author': 'Samuel R. Delany', 'first_sentence': 'to wound the autumnal city.', 'published': '1975'}
]

# create an endpoint
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Welcome to our book API!</h1>'''

@app.route('/api/v1/resources/books

```

మీరు చూడగలిగినట్లుగా, ఫలితాలు ఇంతకంటే ఎక్కువగా వైవిధ్యంగా ఉండలేవు.

> గమనించండి: top-k, top-p, repetition penalty, length penalty మరియు diversity penalty వంటి ఇతర పారామీటర్లను కూడా మార్చి ఫలితాన్ని వైవిధ్యంగా చేయవచ్చు; అయితే ఇవి ఈ పాఠ్యాంశ పరిధిలోకి రావు.

## మంచి పద్ధతులు

మీరు కోరుకున్నది పొందడానికి ప్రయత్నించేందుకు అనేక పద్ధతులను అనుసరించవచ్చు. ప్రాంప్టింగ్‌ను మరింత ఎక్కువగా ఉపయోగించే కొద్దీ, మీకంటూ ఒక శైలి ఏర్పడుతుంది.

మనం చర్చించిన పద్ధతులతో పాటు, LLMకు ప్రాంప్ట్ ఇచ్చేటప్పుడు పరిగణించాల్సిన కొన్ని మంచి ఆచరణలు ఉన్నాయి.

పరిగణించాల్సిన కొన్ని మంచి ఆచరణలు ఇవి:

- **సందర్భాన్ని పేర్కొనండి**. సందర్భం ముఖ్యం. డొమైన్, అంశం మొదలైన వివరాలను ఎంత ఎక్కువగా పేర్కొంటే అంత మంచిది.
- అవుట్‌పుట్‌ను పరిమితం చేయండి. మీకు నిర్దిష్ట సంఖ్యలో అంశాలు లేదా నిర్దిష్ట నిడివి కావాలంటే, దాన్ని పేర్కొనండి.
- **ఏమి కావాలో, ఎలా కావాలో రెండూ పేర్కొనండి**. మీకు ఏమి కావాలో, అది ఎలా కావాలో రెండింటినీ పేర్కొనండి. ఉదాహరణకు, "products మరియు customers రూట్‌లతో Python Web APIని రూపొందించి, దాన్ని 3 ఫైళ్లుగా విభజించండి" అని చెప్పండి.
- **టెంప్లేట్‌లను ఉపయోగించండి**. తరచుగా, మీ కంపెనీకి సంబంధించిన డేటాతో ప్రాంప్ట్‌లను మెరుగుపరచాలనుకుంటారు. ఇందుకోసం టెంప్లేట్‌లను ఉపయోగించండి. టెంప్లేట్‌లలో వేరియబుల్స్ ఉండవచ్చు; వాటిని వాస్తవ డేటాతో భర్తీ చేయవచ్చు.
- **సరిగ్గా రాయండి**. మీరు తప్పుగా రాసినా LLMలు సరైన సమాధానం ఇవ్వవచ్చు, కానీ సరిగ్గా రాస్తే మరింత మెరుగైన సమాధానం పొందుతారు.

## అభ్యాస పని

రిపోజిటరీ రూట్ నుంచి, Flask అభ్యాస పని మరియు సూచన పరిష్కారం కోసం అవసరమైన డిపెండెన్సీలను ఇన్‌స్టాల్ చేయండి.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

రిపోజిటరీ రూట్ నుంచి స్టార్టర్‌ను అమలు చేయండి.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Flaskను ఉపయోగించి ఒక సరళమైన APIని ఎలా రూపొందించాలో చూపించే Python కోడ్ ఇది:

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def hello():
    name = request.args.get('name', 'World')
    return f'Hello, {name}!'

if __name__ == '__main__':
    app.run()
```

కోడ్‌ను మెరుగుపరచడానికి "self-refine" పద్ధతిని ఉపయోగించి, GitHub Copilot లేదా ChatGPT వంటి AI సహాయకుడిని వినియోగించండి.

## పరిష్కారం

కోడ్‌కు తగిన ప్రాంప్ట్‌లను జోడించి, అభ్యాస పనిని పరిష్కరించడానికి ప్రయత్నించండి.

> [!TIP]
> దాన్ని మెరుగుపరచమని కోరే ప్రాంప్ట్‌ను రూపొందించండి. ఎన్ని మెరుగుదలలు చేయాలో పరిమితం చేయడం మంచిది. ఆర్కిటెక్చర్, పనితీరు, భద్రత మొదలైన నిర్దిష్ట అంశాల్లో మెరుగుపరచమని కూడా అడగవచ్చు.

[పరిష్కారం](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

స్టార్టర్ సర్వర్‌ను ఆపిన తర్వాత, అదే Python వాతావరణాన్ని ఉపయోగించి పరిష్కారాన్ని అమలు చేయండి.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## అవగాహన పరీక్ష

నేను చైన్-ఆఫ్-థాట్ ప్రాంప్టింగ్‌ను ఎందుకు ఉపయోగించాలి? ఒక సరైన సమాధానం, రెండు తప్పు సమాధానాలు చూపించండి.

1. సమస్యను ఎలా పరిష్కరించాలో LLMకు నేర్పడానికి.
1. B, కోడ్‌లోని లోపాలను కనుగొనడం LLMకు నేర్పడానికి.
1. C, విభిన్న పరిష్కారాలను సూచించమని LLMకు చెప్పడానికి.

A: 1, ఎందుకంటే చైన్-ఆఫ్-థాట్‌లో సమస్యను పరిష్కరించే దశల శ్రేణిని, అలాగే ఇలాంటి సమస్యలను ఎలా పరిష్కరించారో చూపించడం ద్వారా సమస్యను ఎలా పరిష్కరించాలో LLMకు నేర్పిస్తారు.

## 🚀 సవాలు

మీరు అభ్యాస పనిలో self-refine పద్ధతిని ఉపయోగించారు. మీరు రూపొందించిన ఏదైనా ప్రోగ్రామ్‌ను తీసుకుని, దానికి చేయాలనుకునే మెరుగుదలల గురించి ఆలోచించండి. ఇప్పుడు ప్రతిపాదించిన మార్పులను అమలు చేయడానికి self-refine పద్ధతిని ఉపయోగించండి. ఫలితం మెరుగ్గా ఉందని అనిపించిందా, లేక అధ్వాన్నంగా ఉందా?

## చక్కగా చేశారు! మీ అభ్యాసాన్ని కొనసాగించండి

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, మా [జనరేటివ్ AI అభ్యాస సేకరణ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ను పరిశీలించి, జనరేటివ్ AIపై మీ పరిజ్ఞానాన్ని మరింత పెంచుకోండి!

ప్రాంప్ట్ ఇంజినీరింగ్‌పై మన జ్ఞానాన్ని ఉపయోగించే పాఠం 6కి వెళ్లి, [టెక్స్ట్ రూపొందించే యాప్‌లను నిర్మించండి](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->