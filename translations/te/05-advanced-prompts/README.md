# అధునాతన ప్రాంప్ట్‌లను రూపొందించడం

[![అధునాతన ప్రాంప్ట్‌లను రూపొందించడం](../../../translated_images/te/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

మునుపటి అధ్యాయంలో నేర్చుకున్న కొన్ని విషయాలను మళ్లీ గుర్తుచేసుకుందాం:

> మరింత ఉపయోగకరమైన సూచనలు లేదా సందర్భాన్ని అందించడం ద్వారా **మరింత సంబంధిత ప్రతిస్పందనల దిశగా మోడల్‌ను నడిపించే** ప్రక్రియనే ప్రాంప్ట్ _ఇంజినీరింగ్_ అంటారు.

ప్రాంప్ట్‌లను రాయడంలో రెండు దశలు కూడా ఉన్నాయి: సంబంధిత సందర్భాన్ని అందించి ప్రాంప్ట్‌ను రూపొందించడం, అలాగే _ఆప్టిమైజేషన్_ ద్వారా ప్రాంప్ట్‌ను క్రమంగా మెరుగుపరచడం.

ఈ దశలో ప్రాంప్ట్‌లను ఎలా రాయాలో మనకు కొంత ప్రాథమిక అవగాహన ఉంది, కానీ మనం ఇంకా లోతుగా పరిశీలించాలి. ఈ అధ్యాయంలో, వివిధ ప్రాంప్ట్‌లను ప్రయత్నించడం నుంచి ఒక ప్రాంప్ట్ మరొకదాని కంటే ఎందుకు మెరుగైనదో అర్థం చేసుకోవడం వరకు మీరు నేర్చుకుంటారు. ఏ LLMకైనా వర్తింపజేయగల కొన్ని ప్రాథమిక పద్ధతులను అనుసరించి ప్రాంప్ట్‌లను ఎలా రూపొందించాలో తెలుసుకుంటారు.

## పరిచయం

ఈ అధ్యాయంలో, మేము ఈ క్రింది అంశాలను వివరిస్తాము:

- మీ ప్రాంప్ట్‌లకు విభిన్న పద్ధతులను వర్తింపజేయడం ద్వారా ప్రాంప్ట్ ఇంజినీరింగ్‌పై మీ జ్ఞానాన్ని విస్తరించుకోండి.
- అవుట్‌పుట్‌ను మార్చుకునేలా మీ ప్రాంప్ట్‌లను కాన్ఫిగర్ చేయడం.

## అభ్యాస లక్ష్యాలు

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, మీరు వీటిని చేయగలరు:

- మీ ప్రాంప్ట్‌ల ఫలితాన్ని మెరుగుపరిచే ప్రాంప్ట్ ఇంజినీరింగ్ పద్ధతులను వర్తింపజేయడం.
- వైవిధ్యంగా లేదా నిర్ణీతంగా ఉండే ప్రాంప్టింగ్‌ను నిర్వహించడం.

## ప్రాంప్ట్ ఇంజినీరింగ్

కోరుకున్న ఫలితాన్ని అందించే ప్రాంప్ట్‌లను రూపొందించే ప్రక్రియనే ప్రాంప్ట్ ఇంజినీరింగ్ అంటారు. ప్రాంప్ట్ ఇంజినీరింగ్ అంటే కేవలం టెక్స్ట్ ప్రాంప్ట్ రాయడమే కాదు. ప్రాంప్ట్ ఇంజినీరింగ్ అనేది ఇంజినీరింగ్ విభాగం కాదు; కోరుకున్న ఫలితాన్ని సాధించడానికి మీరు వర్తింపజేయగల పద్ధతుల సమాహారం.

### ప్రాంప్ట్‌కు ఒక ఉదాహరణ

ఇలాంటి ఒక ప్రాథమిక ప్రాంప్ట్‌ను తీసుకుందాం:

> భౌగోళిక శాస్త్రంపై 10 ప్రశ్నలను రూపొందించండి.

ఈ ప్రాంప్ట్‌లో, మీరు నిజానికి విభిన్న ప్రాంప్ట్ పద్ధతుల సమాహారాన్ని వర్తింపజేస్తున్నారు.

దీన్ని విడమర్చి చూద్దాం.

- **సందర్భం**, ఇది "భౌగోళిక శాస్త్రం" గురించి ఉండాలని మీరు పేర్కొంటారు.
- **అవుట్‌పుట్‌ను పరిమితం చేయడం**, 10 కంటే ఎక్కువ ప్రశ్నలు వద్దని మీరు కోరుకుంటారు.

### సరళమైన ప్రాంప్టింగ్ పరిమితులు

మీరు కోరుకున్న ఫలితాన్ని పొందవచ్చు లేదా పొందకపోవచ్చు. మీకు ప్రశ్నలు రూపొందించబడతాయి, కానీ భౌగోళిక శాస్త్రం చాలా విస్తృతమైన అంశం; కింది కారణాల వల్ల మీకు కావలసినది దక్కకపోవచ్చు:

- **విస్తృతమైన అంశం**, ఇది దేశాలు, రాజధానులు, నదులు మొదలైనవాటి గురించి ఉంటుందో మీకు తెలియదు.
- **ఫార్మాట్**, ప్రశ్నలు ఒక నిర్దిష్ట పద్ధతిలో ఫార్మాట్ చేయబడాలని మీరు కోరుకుంటే?

మీరు చూడగలిగినట్లుగా, ప్రాంప్ట్‌లను రూపొందించేటప్పుడు పరిగణించాల్సిన అంశాలు చాలా ఉన్నాయి.

ఇప్పటివరకు, ఒక సరళమైన ప్రాంప్ట్ ఉదాహరణను చూశాం; అయితే ఉత్పాదక AIకి వివిధ పాత్రలు, పరిశ్రమల్లోని వ్యక్తులకు సహాయపడే మరెన్నో సామర్థ్యాలు ఉన్నాయి. ఇప్పుడు కొన్ని ప్రాథమిక పద్ధతులను పరిశీలిద్దాం.

### ప్రాంప్టింగ్ పద్ధతులు

మొదటగా, ప్రాంప్టింగ్ అనేది LLM యొక్క ఒక _ఉద్భవించే_ లక్షణమని మనం అర్థం చేసుకోవాలి. అంటే, ఇది మోడల్‌లో అంతర్నిర్మితంగా ఉన్న లక్షణం కాదు; మోడల్‌ను ఉపయోగిస్తున్నప్పుడు మనం కనుగొనే విషయం.

LLMకు ప్రాంప్ట్ ఇవ్వడానికి మనం ఉపయోగించగల కొన్ని ప్రాథమిక పద్ధతులు ఉన్నాయి. వాటిని పరిశీలిద్దాం.

- **జీరో-షాట్ ప్రాంప్టింగ్**, ఇది ప్రాంప్టింగ్‌లో అత్యంత ప్రాథమిక రూపం. LLM తన శిక్షణ డేటా ఆధారంగా మాత్రమే ప్రతిస్పందన ఇవ్వాలని కోరే ఒకే ప్రాంప్ట్ ఇది.
- **ఫ్యూ-షాట్ ప్రాంప్టింగ్**, ఈ రకమైన ప్రాంప్టింగ్‌లో LLM తన ప్రతిస్పందనను రూపొందించడానికి ఆధారపడగల ఒకటి లేదా అంతకంటే ఎక్కువ ఉదాహరణలను అందించి దానికి మార్గనిర్దేశం చేస్తారు.
- **ఆలోచనా-శ్రేణి**, ఈ రకమైన ప్రాంప్టింగ్‌లో ఒక సమస్యను దశలుగా ఎలా విభజించాలో LLMకు చెబుతారు.
- **రూపొందించిన జ్ఞానం**, ప్రాంప్ట్ ప్రతిస్పందనను మెరుగుపరచడానికి, మీ ప్రాంప్ట్‌తో పాటు రూపొందించిన వాస్తవాలు లేదా జ్ఞానాన్ని అందించవచ్చు.
- **సరళం నుంచి సంక్లిష్టానికి**, ఆలోచనా-శ్రేణి వలె, ఈ పద్ధతిలో సమస్యను దశల శ్రేణిగా విభజించి, ఆపై ఆ దశలను క్రమంగా చేయమని అడుగుతారు.
- **స్వీయ-మెరుగుదల**, ఈ పద్ధతిలో LLM అవుట్‌పుట్‌ను విమర్శించి, దాన్ని మెరుగుపరచమని అడుగుతారు.
- **మయూటిక్ ప్రాంప్టింగ్**. ఇక్కడ మీరు కోరుకునేది LLM సమాధానం సరైనదని నిర్ధారించుకోవడం; సమాధానంలోని వివిధ భాగాలను వివరించమని దాన్ని అడగడం. ఇది స్వీయ-మెరుగుదల యొక్క ఒక రూపం.

### జీరో-షాట్ ప్రాంప్టింగ్

ఈ ప్రాంప్టింగ్ శైలి చాలా సరళమైనది; ఇందులో ఒకే ప్రాంప్ట్ ఉంటుంది. మీరు LLMల గురించి నేర్చుకోవడం ప్రారంభించినప్పుడు బహుశా ఉపయోగించే పద్ధతి ఇదే. ఇదిగో ఒక ఉదాహరణ:

- ప్రాంప్ట్: "బీజగణితం అంటే ఏమిటి?"
- సమాధానం: "బీజగణితం అనేది గణిత చిహ్నాలను, ఆ చిహ్నాలను మార్చేందుకు ఉపయోగించే నియమాలను అధ్యయనం చేసే గణితశాస్త్రంలోని ఒక శాఖ."

### ఫ్యూ-షాట్ ప్రాంప్టింగ్

ఈ ప్రాంప్టింగ్ శైలి అభ్యర్థనతో పాటు కొన్ని ఉదాహరణలను అందించడం ద్వారా మోడల్‌కు సహాయపడుతుంది. ఇందులో పనికి సంబంధించిన అదనపు డేటాతో కూడిన ఒకే ప్రాంప్ట్ ఉంటుంది. ఇదిగో ఒక ఉదాహరణ:

- ప్రాంప్ట్: "షేక్స్‌పియర్ శైలిలో ఒక కవిత రాయండి. షేక్స్‌పియర్ సానెట్‌లకు సంబంధించిన కొన్ని ఉదాహరణలు ఇవి.:
  సానెట్ 18: 'నేను నిన్ను వేసవి రోజుతో పోల్చనా? నీవు దానికంటే సుందరమైనదానివి, మరింత మృదువైనదానివి...'
  సానెట్ 116: 'నిజమైన మనసుల కలయికకు నేను అడ్డంకులను అంగీకరించను. మార్పు వచ్చినప్పుడు మారిపోయేది ప్రేమ కాదు; ప్రేమే ప్రేమ...'
  సానెట్ 132: 'నీ కళ్లంటే నాకు ఇష్టం; నాపై జాలితో చూస్తూ, నీ హృదయం నన్ను నిరాదరణతో బాధిస్తోందని తెలిసినా,...'
  ఇప్పుడు, చంద్రుని అందం గురించి ఒక సానెట్ రాయండి."
- సమాధానం: "ఆకాశంలో చంద్రుడు మృదువుగా మెరుస్తూ, వెండి వెలుగులో తన సున్నితమైన కాంతిని వెదజల్లుతూ,..."

ఉదాహరణలు కోరుకున్న అవుట్‌పుట్‌కు సంబంధించిన సందర్భం, ఫార్మాట్ లేదా శైలిని LLMకు అందిస్తాయి. అవి నిర్దిష్ట పనిని అర్థం చేసుకుని, మరింత ఖచ్చితమైన మరియు సంబంధిత ప్రతిస్పందనలను రూపొందించడంలో మోడల్‌కు సహాయపడతాయి.

### ఆలోచనా-శ్రేణి

ఆలోచనా-శ్రేణి చాలా ఆసక్తికరమైన పద్ధతి, ఎందుకంటే ఇందులో LLMను దశల శ్రేణి ద్వారా నడిపిస్తారు. ఏదైనా ఎలా చేయాలో అర్థం చేసుకునేలా LLMకు సూచించడం దీని ఉద్దేశం. ఆలోచనా-శ్రేణితో మరియు అది లేకుండా ఇచ్చిన ఈ ఉదాహరణను పరిశీలించండి:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM సమాధానంగా 5 అని చెబుతుంది; అది తప్పు. (5 -3 -2 + 1 = 1) అనే లెక్క ప్రకారం సరైన సమాధానం 1 ఆపిల్.

కాబట్టి, దీన్ని సరిగ్గా చేయడం LLMకు ఎలా నేర్పించగలం?

ఆలోచనా-శ్రేణిని ప్రయత్నిద్దాం. ఆలోచనా-శ్రేణిని వర్తింపజేయడం అంటే:

1. LLMకు ఇలాంటి ఒక ఉదాహరణ ఇవ్వండి.
1. లెక్కను, దాన్ని సరిగ్గా ఎలా చేయాలో చూపించండి.
1. అసలు ప్రాంప్ట్‌ను అందించండి.

ఇలా చేయాలి:

- ప్రాంప్ట్: "లీసా వద్ద 7 ఆపిల్స్ ఉన్నాయి; ఆమె 1 ఆపిల్ విసిరేస్తుంది, 4 ఆపిల్స్‌ను బార్ట్‌కు ఇస్తుంది, బార్ట్ ఒకటి తిరిగి ఇస్తాడు:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  ఆలిస్ వద్ద 5 ఆపిల్స్ ఉన్నాయి; ఆమె 3 ఆపిల్స్ విసిరేస్తుంది, 2 ఆపిల్స్‌ను బాబ్‌కు ఇస్తుంది, బాబ్ ఒకటి తిరిగి ఇస్తాడు. ఆలిస్ వద్ద ఎన్ని ఆపిల్స్ ఉంటాయి?"
  సమాధానం: 1

మరొక ఉదాహరణ, ఒక లెక్క, ఆపై అసలు ప్రాంప్ట్‌తో కలిపి చాలా పొడవైన ప్రాంప్ట్‌లను ఎలా రాస్తున్నామో గమనించండి; దాంతో మనకు సరైన సమాధానం 1 వస్తుంది.

మీరు చూడగలిగినట్లుగా, ఆలోచనా-శ్రేణి చాలా శక్తివంతమైన పద్ధతి.

### రూపొందించిన జ్ఞానం

ప్రాంప్ట్‌ను రూపొందించాలనుకున్నప్పుడు, చాలాసార్లు మీ సొంత కంపెనీ డేటాను ఉపయోగించాలని అనుకుంటారు. ప్రాంప్ట్‌లోని కొంత భాగం కంపెనీ నుంచి ఉండాలి, మరో భాగం మీరు కోరుకునే అసలు ప్రాంప్ట్ అయి ఉండాలి.

ఉదాహరణకు, మీరు బీమా వ్యాపారంలో ఉంటే మీ ప్రాంప్ట్ ఇలా ఉండవచ్చు:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

పైన, టెంప్లేట్‌ను ఉపయోగించి ప్రాంప్ట్ ఎలా రూపొందించబడిందో మీరు చూడవచ్చు. టెంప్లేట్‌లో `{{variable}}` అని సూచించిన అనేక వేరియబుల్స్ ఉంటాయి; వీటిని కంపెనీ API నుంచి వచ్చిన వాస్తవ విలువలతో భర్తీ చేస్తారు.

మీ కంపెనీ నుంచి వచ్చిన కంటెంట్‌తో వేరియబుల్స్‌ను భర్తీ చేసిన తర్వాత ప్రాంప్ట్ ఎలా ఉంటుందో ఇక్కడ ఒక ఉదాహరణ ఉంది:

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

ఈ ప్రాంప్ట్‌ను LLM ద్వారా అమలు చేస్తే ఇలాంటి ప్రతిస్పందన వస్తుంది:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

మీరు చూడగలిగినట్లుగా, అది లైఫ్ ఇన్సూరెన్స్‌ను కూడా సూచిస్తోంది, కానీ అలా చేయకూడదు. ఏది అనుమతించవచ్చో మరింత స్పష్టంగా చెప్పేలా ప్రాంప్ట్‌ను మార్చి ఆప్టిమైజ్ చేయాల్సి ఉందని ఈ ఫలితం సూచిస్తోంది. కొంత _ప్రయత్నం మరియు పొరపాట్ల_ తర్వాత, మనం ఈ ప్రాంప్ట్‌కు చేరుకుంటాం:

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

_రకం_ మరియు _ఖర్చు_ జోడించడం, అలాగే _పరిమితం చేయి_ అనే కీలకపదాన్ని ఉపయోగించడం వల్ల మనం ఏమి కోరుకుంటున్నామో LLMకు అర్థం కావడానికి ఎలా సహాయపడుతుందో గమనించండి.

ఇప్పుడు మనకు ఈ క్రింది ప్రతిస్పందన వస్తుంది:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

ఈ ఉదాహరణ ఉద్దేశం ఏమిటంటే, _రూపొందించిన జ్ఞానం_ వంటి ప్రాథమిక పద్ధతిని ఉపయోగిస్తున్నప్పటికీ, కోరుకున్న ఫలితాన్ని పొందడానికి చాలా సందర్భాల్లో ప్రాంప్ట్‌ను ఆప్టిమైజ్ చేయాల్సి ఉంటుందని చూపించడం.

### సరళం నుంచి సంక్లిష్టానికి

సరళం నుంచి సంక్లిష్టానికి ప్రాంప్టింగ్‌లోని ఆలోచన, పెద్ద సమస్యను ఉపసమస్యలుగా విభజించడం. అలా చేయడం ద్వారా పెద్ద సమస్యను ఎలా "జయించాలో" LLMకు మార్గనిర్దేశం చేయడంలో మీరు సహాయపడతారు. డేటా సైన్స్‌కు సంబంధించిన ఒక మంచి ఉదాహరణగా, సమస్యను ఇలా విభజించమని LLMను అడగవచ్చు:

> ప్రాంప్ట్: డేటా సైన్స్‌ను 5 దశల్లో ఎలా చేయాలి?

మీ AI సహాయకుడు ఇలా సమాధానం ఇస్తుంది:

1. డేటాను సేకరించండి
1. డేటాను శుభ్రపరచండి
1. డేటాను విశ్లేషించండి
1. డేటాను గ్రాఫ్ రూపంలో చూపించండి
1. డేటాను ప్రదర్శించండి

### స్వీయ-మెరుగుదల, ఫలితాలను విమర్శించడం

ఉత్పాదక AIలు, LLMల అవుట్‌పుట్‌ను మీరు నమ్మలేరు. దాన్ని మీరు ధృవీకరించాలి. అన్నింటికంటే, LLM మీకు సరైనది ఏమిటో కాకుండా, తర్వాత చెప్పడానికి అత్యంత అవకాశం ఉన్నదాన్ని మాత్రమే అందిస్తుంది. అందువల్ల, LLMను తనను తానే విమర్శించమని అడగడం మంచి ఆలోచన; ఇది మనల్ని స్వీయ-మెరుగుదల పద్ధతికి దారి తీస్తుంది.

ఇది ఇలా పనిచేస్తుంది; మీరు ఈ క్రింది దశలను అనుసరిస్తారు:

1. సమస్యను పరిష్కరించమని LLMను అడిగే ప్రారంభ ప్రాంప్ట్
1. LLM సమాధానం ఇస్తుంది
1. మీరు సమాధానాన్ని విమర్శించి, మెరుగుపరచమని AIను అడుగుతారు
1. LLM మళ్లీ సమాధానం ఇస్తుంది; ఈసారి విమర్శను పరిగణనలోకి తీసుకుని, తాను కనుగొన్న పరిష్కారాలను సూచిస్తుంది

మీకు కావలసినన్ని సార్లు ఈ ప్రక్రియను పునరావృతం చేయవచ్చు.

ఈ పద్ధతిని ఉపయోగించిన ఉదాహరణ ఇక్కడ ఉంది:

> ప్రాంప్ట్: "products మరియు customers రూట్‌లతో ఒక Python Web APIని రూపొందించండి"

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

> ప్రాంప్ట్: పై కోడ్‌ను 3 విధాలుగా మెరుగుపరచమని సూచించండి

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

మీరు చూడగలిగినట్లుగా, మొదటి సమాధానాన్ని విమర్శించడం వల్ల పై AI ప్రతిస్పందన మొదట సూచించిన కోడ్‌ను మెరుగుపరుస్తోంది.

### మయూటిక్ ప్రాంప్టింగ్

మయూటిక్ ప్రాంప్టింగ్ అనేది స్వీయ-మెరుగుదలకు సమానమైన పద్ధతి, అయితే ఇందులో LLMను తన సమాధానాన్ని వివరించమని అడగడంపై ఎక్కువ దృష్టి ఉంటుంది. LLM అవుట్‌పుట్‌లోని అస్థిరతలను తగ్గించి, అది సరైన సమాధానానికి చేరుకునేలా చేయడం దీని లక్ష్యం. అనుసరించాల్సిన పనివిధానం:

1. ఒక ప్రశ్నకు సమాధానం చెప్పమని LLMను అడగండి
1. సమాధానంలోని ప్రతి భాగం గురించి, మరింత వివరంగా చెప్పమని LLMను అడగండి.
1. అస్థిరతలు ఉంటే, అస్థిరంగా ఉన్న భాగాలను విస్మరించండి.

అన్ని భాగాలను పరిశీలించి, సమాధానంతో మీరు సంతృప్తి చెందే వరకు 2 మరియు 3 దశలను పునరావృతం చేయండి.

ప్రాంప్ట్‌కు ఒక ఉదాహరణ ఇక్కడ ఉంది:

> ప్రాంప్ట్: మహమ్మారిని తగ్గించడానికి 5 దశల్లో సంక్షోభ ప్రణాళికను ఎలా రూపొందించగలను?
> LLM సమాధానం:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

ఇది 5 దశలను గుర్తించింది, కానీ ఇది సరైనదో లేదో మనం నిర్ధారించగలమా? ప్రతి దశను వివరించమని LLMను అడుగుదాం:

> ప్రాంప్ట్: మొదటి దశను మరింత వివరంగా వివరించండి; మహమ్మారితో వచ్చే ప్రమాదాలు ఏమిటో వివరంగా చెప్పండి.

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

ఈ దశలో, LLM సరైనదని నిర్ధారించుకోవాలనుకుంటాం. కాబట్టి మొదటి ప్రమాదాన్ని మరింత వివరంగా చెప్పమని అడిగి, అది పైన ఇచ్చిన సమాధానంతో సరిపోతుందని ఆశిస్తాం:

> ప్రాంప్ట్: మహమ్మారిలో అతి పెద్ద ప్రమాదం ఏది, ఎందుకు?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> మహమ్మారిలో రెండు అతి పెద్ద ప్రమాదాలు ఏమిటి?

```text
The two biggest risks are loss of life and loss of business.
```

ఈ దశలో, LLM స్థిరమైన సమాధానం ఇస్తూ "జీవితం" మరియు "వ్యాపారం" అనే రెండింటిని ప్రధాన ప్రమాదాలుగా పేర్కొంటుంది. ఇప్పుడు మనం తదుపరి దశకు కొనసాగవచ్చు, అలాగే కొంతవరకు నమ్మకంగా ఉండవచ్చు. అయితే, LLMను గుడ్డిగా నమ్మకూడదు; అవుట్‌పుట్‌ను ఎల్లప్పుడూ ధృవీకరించాలి.

## మీ అవుట్‌పుట్‌ను వైవిధ్యపరచండి

LLMలు స్వభావరీత్యా నిర్దిష్టంగా ఉండవు; అంటే ఒకే ప్రాంప్ట్‌ను ప్రతిసారి అమలు చేసినప్పుడు మీకు వేర్వేరు ఫలితాలు వస్తాయి. ఉదాహరణకు, ఈ ప్రాంప్ట్‌ను ప్రయత్నించండి:

> "Python Web API కోసం కోడ్ రూపొందించండి"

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

> కాబట్టి, వైవిధ్యమైన అవుట్‌పుట్ సమస్యేనా?

మీరు ఏమి చేయాలనుకుంటున్నారనే దానిపై ఇది ఆధారపడి ఉంటుంది. మీకు నిర్దిష్ట ప్రతిస్పందన కావాలంటే, అది సమస్యే. "భౌగోళిక శాస్త్రంపై ఏవైనా 3 ప్రశ్నలను రూపొందించండి" వంటి వైవిధ్యమైన అవుట్‌పుట్‌తో మీకు అభ్యంతరం లేకపోతే, అది సమస్య కాదు.

### అవుట్‌పుట్‌ను వైవిధ్యపరచడానికి టెంపరేచర్‌ను ఉపయోగించడం

సరే, అవుట్‌పుట్‌ను మరింత ఊహించదగినదిగా, అంటే మరింత నిర్ణీతంగా ఉండేలా పరిమితం చేయాలని నిర్ణయించుకున్నాం. దాన్ని ఎలా చేయాలి?

టెంపరేచర్ అనేది 0 నుంచి 1 మధ్య ఉండే విలువ; ఇక్కడ 0 అత్యంత నిర్ణీతమైనది, 1 అత్యంత వైవిధ్యమైనది. డిఫాల్ట్ విలువ 0.7. టెంపరేచర్‌ను 0.1గా సెట్ చేసి, ఒకే ప్రాంప్ట్‌ను రెండుసార్లు అమలు చేస్తే ఏమి జరుగుతుందో చూద్దాం:

> "Python Web API కోసం కోడ్ రూపొందించండి"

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

ఈ రెండు అవుట్‌పుట్‌ల మధ్య చాలా స్వల్పమైన తేడా మాత్రమే ఉంది. ఇప్పుడు దీనికి విరుద్ధంగా చేద్దాం; టెంపరేచర్‌ను 0.9గా సెట్ చేద్దాం:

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

టెంపరేచర్ విలువ 0.9గా ఉన్న రెండో ప్రయత్నం:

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

> గమనిక: టాప్-k, టాప్-p, పునరావృత పెనాల్టీ, నిడివి పెనాల్టీ మరియు వైవిధ్య పెనాల్టీ వంటి అవుట్‌పుట్‌ను వైవిధ్యపరచడానికి మార్చగల మరిన్ని పారామీటర్లు ఉన్నాయి; అయితే ఇవి ఈ పాఠ్యప్రణాళిక పరిధికి వెలుపలివి.

## మంచి పద్ధతులు

మీరు కోరుకున్నది పొందడానికి ప్రయత్నించేందుకు అనేక పద్ధతులను అనుసరించవచ్చు. ప్రాంప్టింగ్‌ను మరింత ఎక్కువగా ఉపయోగిస్తున్న కొద్దీ, మీకంటూ ఒక శైలి ఏర్పడుతుంది.

మేము చర్చించిన పద్ధతులతో పాటు, LLMకు ప్రాంప్ట్ ఇచ్చేటప్పుడు పరిగణించాల్సిన కొన్ని మంచి పద్ధతులు ఉన్నాయి.

పరిగణించాల్సిన కొన్ని మంచి పద్ధతులు ఇవి:

- **సందర్భాన్ని నిర్దేశించండి**. సందర్భం ముఖ్యం; డొమైన్, అంశం మొదలైన వాటిని ఎంత స్పష్టంగా నిర్దేశిస్తే అంత మంచిది.
- అవుట్‌పుట్‌ను పరిమితం చేయండి. మీకు నిర్దిష్ట సంఖ్యలో అంశాలు లేదా నిర్దిష్ట నిడివి కావాలంటే, దాన్ని నిర్దేశించండి.
- **ఏమి కావాలో, ఎలా కావాలో రెండింటినీ నిర్దేశించండి**. మీకు ఏమి కావాలో, అది ఎలా కావాలో రెండింటినీ పేర్కొనాలని గుర్తుంచుకోండి; ఉదాహరణకు, "products మరియు customers రూట్‌లతో Python Web APIని రూపొందించి, దాన్ని 3 ఫైళ్లుగా విభజించండి".
- **టెంప్లేట్‌లను ఉపయోగించండి**. తరచుగా, మీ కంపెనీకి సంబంధించిన డేటాతో మీ ప్రాంప్ట్‌లను మెరుగుపరచాలనుకుంటారు. ఇందుకోసం టెంప్లేట్‌లను ఉపయోగించండి. టెంప్లేట్‌లలో మీరు నిజమైన డేటాతో భర్తీ చేసే వేరియబుల్‌లు ఉండవచ్చు.
- **సరైన అక్షరక్రమంతో రాయండి**. LLMలు మీకు సరైన సమాధానం ఇవ్వవచ్చు, కానీ మీరు సరైన అక్షరక్రమంతో రాస్తే, మరింత మెరుగైన సమాధానం పొందుతారు.

## అసైన్‌మెంట్

రిపోజిటరీ రూట్ నుంచి, Flask అసైన్‌మెంట్ మరియు రిఫరెన్స్ సొల్యూషన్ కోసం డిపెండెన్సీలను ఇన్‌స్టాల్ చేయండి.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

రిపోజిటరీ రూట్ నుంచి స్టార్టర్‌ను రన్ చేయండి.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Flaskను ఉపయోగించి సరళమైన APIని ఎలా రూపొందించాలో చూపించే Python కోడ్ ఇదిగో:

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

GitHub Copilot లేదా ChatGPT వంటి AI సహాయకాన్ని ఉపయోగించి, కోడ్‌ను మెరుగుపరచడానికి "self-refine" పద్ధతిని అనుసరించండి.

## పరిష్కారం

కోడ్‌కు తగిన ప్రాంప్ట్‌లను జోడించి అసైన్‌మెంట్‌ను పరిష్కరించడానికి ప్రయత్నించండి.

> [!TIP]
> కోడ్‌ను మెరుగుపరచమని అడిగేలా ప్రాంప్ట్‌ను రూపొందించండి. ఎన్ని మెరుగుదలలు చేయాలో పరిమితం చేయడం మంచిది. ఆర్కిటెక్చర్, పనితీరు, భద్రత మొదలైన నిర్దిష్ట విధానంలో మెరుగుపరచమని కూడా అడగవచ్చు.

[పరిష్కారం](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

స్టార్టర్ సర్వర్‌ను ఆపిన తర్వాత, అదే Python ఎన్విరాన్‌మెంట్‌ను ఉపయోగించి పరిష్కారాన్ని రన్ చేయండి.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## జ్ఞాన పరీక్ష

నేను chain-of-thought ప్రాంప్టింగ్‌ను ఎందుకు ఉపయోగించాలి? 1 సరైన సమాధానం, 2 తప్పు సమాధానాలు చూపించండి.

1. సమస్యను ఎలా పరిష్కరించాలో LLMకు నేర్పడానికి.
1. B, కోడ్‌లోని లోపాలను కనుగొనడం LLMకు నేర్పడానికి.
1. C, విభిన్న పరిష్కారాలను రూపొందించమని LLMకు సూచించడానికి.

A: 1, ఎందుకంటే chain-of-thought అంటే, దశల శ్రేణిని అందించడంతో పాటు ఇలాంటి సమస్యలను ఎలా పరిష్కరించారో చూపించడం ద్వారా, సమస్యను ఎలా పరిష్కరించాలో LLMకు చూపించడం.

## 🚀 సవాలు

మీరు అసైన్‌మెంట్‌లో self-refine పద్ధతిని ఇప్పుడే ఉపయోగించారు. మీరు రూపొందించిన ఏదైనా ప్రోగ్రామ్‌ను తీసుకుని, దానికి ఏ మెరుగుదలలు చేయాలనుకుంటున్నారో ఆలోచించండి. ఇప్పుడు సూచించిన మార్పులను అమలు చేయడానికి self-refine పద్ధతిని ఉపయోగించండి. ఫలితం ఎలా ఉందని మీరు అనుకున్నారు—మెరుగ్గా ఉందా, లేక అధ్వాన్నంగా ఉందా?

## అద్భుతమైన పని! మీ అభ్యాసాన్ని కొనసాగించండి

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, మీ జనరేటివ్ AI పరిజ్ఞానాన్ని మరింత పెంచుకోవడానికి మా [జనరేటివ్ AI అభ్యాస సేకరణను](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) చూడండి!

పాఠం 6కి వెళ్లండి; అక్కడ మన ప్రాంప్ట్ ఇంజినీరింగ్ పరిజ్ఞానాన్ని [టెక్స్ట్ జనరేషన్ యాప్‌లను రూపొందించడానికి](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst) ఉపయోగిస్తాము

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->