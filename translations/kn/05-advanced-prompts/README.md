# ಸುಧಾರಿತ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ರಚಿಸುವುದು

[![ಸುಧಾರಿತ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ರಚಿಸುವುದು](../../../translated_images/kn/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

ಹಿಂದಿನ ಅಧ್ಯಾಯದಲ್ಲಿ ಕಲಿತ ಕೆಲವು ವಿಷಯಗಳನ್ನು ಪುನರಾವರ್ತಿಸೋಣ:

> ಪ್ರಾಂಪ್ಟ್ _ಎಂಜಿನಿಯರಿಂಗ್_ ಎಂಬುದು ನಾವು **ಹೆಚ್ಚು ಪ್ರಸ್ತುತವಾದ ಪ್ರತಿಕ್ರಿಯೆಗಳತ್ತ ಮಾದರಿಯನ್ನು ಮಾರ್ಗದರ್ಶಿಸುವ** ಪ್ರಕ್ರಿಯೆಯಾಗಿದ್ದು, ಇದಕ್ಕಾಗಿ ಹೆಚ್ಚು ಉಪಯುಕ್ತ ಸೂಚನೆಗಳು ಅಥವಾ ಸಂದರ್ಭವನ್ನು ಒದಗಿಸುತ್ತೇವೆ.

ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಬರೆಯಲು ಎರಡು ಹಂತಗಳಿವೆ: ಪ್ರಸ್ತುತ ಸಂದರ್ಭವನ್ನು ಒದಗಿಸುವ ಮೂಲಕ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ರೂಪಿಸುವುದು ಮತ್ತು _ಅದನ್ನು ಸುಧಾರಿಸುವುದು_, ಅಂದರೆ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಹಂತಹಂತವಾಗಿ ಹೇಗೆ ಉತ್ತಮಗೊಳಿಸುವುದು.

ಈ ಹಂತದಲ್ಲಿ, ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಹೇಗೆ ಬರೆಯುವುದು ಎಂಬುದರ ಕುರಿತು ನಮಗೆ ಸ್ವಲ್ಪ ಮೂಲಭೂತ ತಿಳುವಳಿಕೆಯಿದೆ, ಆದರೆ ಇನ್ನೂ ಆಳವಾಗಿ ತಿಳಿಯಬೇಕಿದೆ. ಈ ಅಧ್ಯಾಯದಲ್ಲಿ, ವಿವಿಧ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಪ್ರಯತ್ನಿಸುವುದರಿಂದ ಹಿಡಿದು ಒಂದು ಪ್ರಾಂಪ್ಟ್ ಇನ್ನೊಂದಕ್ಕಿಂತ ಏಕೆ ಉತ್ತಮ ಎಂಬುದನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವವರೆಗೆ ನೀವು ಕಲಿಯುವಿರಿ. ಯಾವುದೇ LLM‌ಗೆ ಅನ್ವಯಿಸಬಹುದಾದ ಕೆಲವು ಮೂಲಭೂತ ತಂತ್ರಗಳನ್ನು ಅನುಸರಿಸಿ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಹೇಗೆ ರೂಪಿಸಬೇಕೆಂದು ತಿಳಿಯುವಿರಿ.

## ಪರಿಚಯ

ಈ ಅಧ್ಯಾಯದಲ್ಲಿ, ನಾವು ಈ ವಿಷಯಗಳನ್ನು ಒಳಗೊಳ್ಳುತ್ತೇವೆ:

- ನಿಮ್ಮ ಪ್ರಾಂಪ್ಟ್‌ಗಳಿಗೆ ವಿಭಿನ್ನ ತಂತ್ರಗಳನ್ನು ಅನ್ವಯಿಸುವ ಮೂಲಕ ಪ್ರಾಂಪ್ಟ್ ಎಂಜಿನಿಯರಿಂಗ್‌ನಲ್ಲಿನ ನಿಮ್ಮ ಜ್ಞಾನವನ್ನು ವಿಸ್ತರಿಸಿ.
- ಔಟ್‌ಪುಟ್ ಬದಲಾಗುವಂತೆ ನಿಮ್ಮ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡುವುದು.

## ಕಲಿಕೆಯ ಗುರಿಗಳು

ಈ ಪಾಠವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನಿಮಗೆ ಇವು ಸಾಧ್ಯವಾಗುತ್ತವೆ:

- ನಿಮ್ಮ ಪ್ರಾಂಪ್ಟ್‌ಗಳ ಫಲಿತಾಂಶವನ್ನು ಸುಧಾರಿಸುವ ಪ್ರಾಂಪ್ಟ್ ಎಂಜಿನಿಯರಿಂಗ್ ತಂತ್ರಗಳನ್ನು ಅನ್ವಯಿಸುವುದು.
- ಬದಲಾಗುವ ಅಥವಾ ನಿರ್ದಿಷ್ಟವಾಗಿರುವ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ನೀಡುವುದು.

## ಪ್ರಾಂಪ್ಟ್ ಎಂಜಿನಿಯರಿಂಗ್

ಪ್ರಾಂಪ್ಟ್ ಎಂಜಿನಿಯರಿಂಗ್ ಎಂದರೆ ಅಪೇಕ್ಷಿತ ಫಲಿತಾಂಶವನ್ನು ನೀಡುವ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ರಚಿಸುವ ಪ್ರಕ್ರಿಯೆ. ಪ್ರಾಂಪ್ಟ್ ಎಂಜಿನಿಯರಿಂಗ್ ಎಂದರೆ ಕೇವಲ ಪಠ್ಯ ಪ್ರಾಂಪ್ಟ್ ಬರೆಯುವುದಷ್ಟೇ ಅಲ್ಲ. ಇದು ಎಂಜಿನಿಯರಿಂಗ್‌ನ ಒಂದು ಶಿಸ್ತು ಅಲ್ಲ; ಬದಲಾಗಿ, ಅಪೇಕ್ಷಿತ ಫಲಿತಾಂಶ ಪಡೆಯಲು ನೀವು ಅನ್ವಯಿಸಬಹುದಾದ ತಂತ್ರಗಳ ಗುಂಪಾಗಿದೆ.

### ಪ್ರಾಂಪ್ಟ್‌ನ ಉದಾಹರಣೆ

ಇಂತಹ ಸರಳ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಪರಿಗಣಿಸೋಣ:

> ಭೂಗೋಳಶಾಸ್ತ್ರದ ಕುರಿತು 10 ಪ್ರಶ್ನೆಗಳನ್ನು ರಚಿಸಿ.

ಈ ಪ್ರಾಂಪ್ಟ್‌ನಲ್ಲಿ, ನೀವು ವಾಸ್ತವವಾಗಿ ಹಲವು ವಿಭಿನ್ನ ಪ್ರಾಂಪ್ಟ್ ತಂತ್ರಗಳನ್ನು ಅನ್ವಯಿಸುತ್ತಿದ್ದೀರಿ.

ಇದನ್ನು ವಿವರವಾಗಿ ನೋಡೋಣ.

- **ಸಂದರ್ಭ**, ಇದು "ಭೂಗೋಳಶಾಸ್ತ್ರ"ದ ಕುರಿತು ಇರಬೇಕೆಂದು ನೀವು ಸೂಚಿಸುತ್ತೀರಿ.
- **ಔಟ್‌ಪುಟ್‌ಗೆ ಮಿತಿ ವಿಧಿಸುವುದು**, ನಿಮಗೆ 10ಕ್ಕಿಂತ ಹೆಚ್ಚು ಪ್ರಶ್ನೆಗಳು ಬೇಡ.

### ಸರಳ ಪ್ರಾಂಪ್ಟ್‌ಗಳ ಮಿತಿಗಳು

ನೀವು ಬಯಸಿದ ಫಲಿತಾಂಶ ಸಿಗಬಹುದು ಅಥವಾ ಸಿಗದಿರಬಹುದು. ಪ್ರಶ್ನೆಗಳು ರಚನೆಯಾಗುತ್ತವೆ, ಆದರೆ ಭೂಗೋಳಶಾಸ್ತ್ರವು ವಿಶಾಲವಾದ ವಿಷಯವಾಗಿರುವುದರಿಂದ, ಈ ಕಾರಣಗಳಿಂದ ನಿಮಗೆ ಬೇಕಾದದ್ದು ಸಿಗದೇ ಇರಬಹುದು:

- **ವಿಶಾಲ ವಿಷಯ**, ಅದು ದೇಶಗಳು, ರಾಜಧಾನಿಗಳು, ನದಿಗಳು ಇತ್ಯಾದಿಗಳ ಕುರಿತು ಇರಲಿದೆಯೇ ಎಂಬುದು ನಿಮಗೆ ತಿಳಿದಿರುವುದಿಲ್ಲ.
- **ಸ್ವರೂಪ**, ಪ್ರಶ್ನೆಗಳನ್ನು ನಿರ್ದಿಷ್ಟ ರೀತಿಯಲ್ಲಿ ಸ್ವರೂಪಗೊಳಿಸಬೇಕೆಂದಿದ್ದರೆ ಏನು ಮಾಡುತ್ತೀರಿ?

ನೋಡಿದಂತೆ, ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ರಚಿಸುವಾಗ ಪರಿಗಣಿಸಬೇಕಾದ ಹಲವು ಸಂಗತಿಗಳಿವೆ.

ಇಲ್ಲಿಯವರೆಗೆ, ಸರಳ ಪ್ರಾಂಪ್ಟ್‌ನ ಉದಾಹರಣೆಯನ್ನು ನೋಡಿದ್ದೇವೆ. ಆದರೆ ಜನರಿಗೆ ವಿವಿಧ ಉದ್ಯೋಗಗಳು ಮತ್ತು ಕೈಗಾರಿಕೆಗಳಲ್ಲಿ ನೆರವಾಗಲು ಜನರೇಟಿವ್ AI ಇನ್ನೂ ಹೆಚ್ಚಿನ ಸಾಮರ್ಥ್ಯ ಹೊಂದಿದೆ. ಈಗ ಕೆಲವು ಮೂಲಭೂತ ತಂತ್ರಗಳನ್ನು ನೋಡೋಣ.

### ಪ್ರಾಂಪ್ಟ್ ನೀಡುವ ತಂತ್ರಗಳು

ಮೊದಲಿಗೆ, ಪ್ರಾಂಪ್ಟ್ ನೀಡುವುದು LLM‌ನ ಒಂದು _ಹೊರಹೊಮ್ಮುವ_ ಗುಣಲಕ್ಷಣ ಎಂಬುದನ್ನು ನಾವು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಬೇಕು. ಅಂದರೆ, ಇದು ಮಾದರಿಯಲ್ಲಿ ಅಂತರ್ನಿರ್ಮಿತವಾಗಿರುವ ವೈಶಿಷ್ಟ್ಯವಲ್ಲ; ಬದಲಾಗಿ, ಮಾದರಿಯನ್ನು ಬಳಸುವಾಗ ನಾವು ಕಂಡುಕೊಳ್ಳುವ ಸಂಗತಿಯಾಗಿದೆ.

LLM‌ಗೆ ಪ್ರಾಂಪ್ಟ್ ನೀಡಲು ನಾವು ಬಳಸಬಹುದಾದ ಕೆಲವು ಮೂಲಭೂತ ತಂತ್ರಗಳಿವೆ. ಅವುಗಳನ್ನು ನೋಡೋಣ.

- **ಶೂನ್ಯ-ಉದಾಹರಣೆ ಪ್ರಾಂಪ್ಟಿಂಗ್**, ಇದು ಪ್ರಾಂಪ್ಟಿಂಗ್‌ನ ಅತ್ಯಂತ ಮೂಲಭೂತ ರೂಪ. LLM‌ನ ತರಬೇತಿ ದತ್ತಾಂಶದ ಆಧಾರದ ಮೇಲೆ ಮಾತ್ರ ಪ್ರತಿಕ್ರಿಯೆ ಕೇಳುವ ಒಂದೇ ಪ್ರಾಂಪ್ಟ್ ಇದಾಗಿದೆ.
- **ಕೆಲವು-ಉದಾಹರಣೆಗಳ ಪ್ರಾಂಪ್ಟಿಂಗ್**, ಈ ಪ್ರಾಂಪ್ಟಿಂಗ್ ವಿಧಾನದಲ್ಲಿ, LLM ತನ್ನ ಪ್ರತಿಕ್ರಿಯೆ ರಚಿಸಲು ಆಧಾರವಾಗಿಸಿಕೊಳ್ಳಬಹುದಾದ ಒಂದು ಅಥವಾ ಹೆಚ್ಚಿನ ಉದಾಹರಣೆಗಳನ್ನು ಒದಗಿಸಿ ಅದಕ್ಕೆ ಮಾರ್ಗದರ್ಶನ ನೀಡಲಾಗುತ್ತದೆ.
- **ಚಿಂತನೆಯ ಸರಣಿ**, ಈ ಪ್ರಾಂಪ್ಟಿಂಗ್ ವಿಧಾನವು ಸಮಸ್ಯೆಯನ್ನು ಹಂತಗಳಾಗಿ ಹೇಗೆ ವಿಭಜಿಸಬೇಕೆಂದು LLM‌ಗೆ ತಿಳಿಸುತ್ತದೆ.
- **ರಚಿಸಿದ ಜ್ಞಾನ**, ಪ್ರಾಂಪ್ಟ್‌ನ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಸುಧಾರಿಸಲು, ನಿಮ್ಮ ಪ್ರಾಂಪ್ಟ್‌ಗೆ ಹೆಚ್ಚುವರಿಯಾಗಿ ರಚಿಸಿದ ಸಂಗತಿಗಳು ಅಥವಾ ಜ್ಞಾನವನ್ನು ಒದಗಿಸಬಹುದು.
- **ಸರಳದಿಂದ ಸಂಕೀರ್ಣಕ್ಕೆ**, ಚಿಂತನೆಯ ಸರಣಿಯಂತೆ, ಈ ತಂತ್ರವು ಸಮಸ್ಯೆಯನ್ನು ಹಂತಗಳ ಸರಣಿಯಾಗಿ ವಿಭಜಿಸಿ, ನಂತರ ಆ ಹಂತಗಳನ್ನು ಕ್ರಮವಾಗಿ ನಿರ್ವಹಿಸುವಂತೆ ಕೇಳುವುದಾಗಿದೆ.
- **ಸ್ವಯಂ-ಪರಿಷ್ಕರಣೆ**, ಈ ತಂತ್ರದಲ್ಲಿ LLM‌ನ ಔಟ್‌ಪುಟ್ ಅನ್ನು ವಿಮರ್ಶಿಸಿ, ನಂತರ ಅದನ್ನು ಸುಧಾರಿಸುವಂತೆ ಕೇಳಲಾಗುತ್ತದೆ.
- **ಮಾಯ್ಯೂಟಿಕ್ ಪ್ರಾಂಪ್ಟಿಂಗ್**. ಇಲ್ಲಿ LLM‌ನ ಉತ್ತರ ಸರಿಯಾಗಿದೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಬೇಕು ಮತ್ತು ಉತ್ತರದ ವಿವಿಧ ಭಾಗಗಳನ್ನು ವಿವರಿಸುವಂತೆ ಅದನ್ನು ಕೇಳಬೇಕು. ಇದು ಸ್ವಯಂ-ಪರಿಷ್ಕರಣೆಯ ಒಂದು ರೂಪವಾಗಿದೆ.

### ಶೂನ್ಯ-ಉದಾಹರಣೆ ಪ್ರಾಂಪ್ಟಿಂಗ್

ಈ ಪ್ರಾಂಪ್ಟಿಂಗ್ ಶೈಲಿ ತುಂಬಾ ಸರಳವಾಗಿದ್ದು, ಒಂದೇ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಒಳಗೊಂಡಿದೆ. LLM‌ಗಳ ಕುರಿತು ಕಲಿಯಲು ಆರಂಭಿಸುವಾಗ ನೀವು ಬಹುಶಃ ಬಳಸುವ ತಂತ್ರ ಇದೇ. ಒಂದು ಉದಾಹರಣೆ ಇಲ್ಲಿದೆ:

- ಪ್ರಾಂಪ್ಟ್: "ಬೀಜಗಣಿತ ಎಂದರೇನು?"
- ಉತ್ತರ: "ಬೀಜಗಣಿತವು ಗಣಿತದ ಸಂಕೇತಗಳು ಮತ್ತು ಅವುಗಳನ್ನು ನಿರ್ವಹಿಸುವ ನಿಯಮಗಳನ್ನು ಅಧ್ಯಯನ ಮಾಡುವ ಗಣಿತದ ಒಂದು ಶಾಖೆಯಾಗಿದೆ."

### ಕೆಲವು-ಉದಾಹರಣೆಗಳ ಪ್ರಾಂಪ್ಟಿಂಗ್

ಈ ಪ್ರಾಂಪ್ಟಿಂಗ್ ಶೈಲಿಯು ವಿನಂತಿಯ ಜೊತೆಗೆ ಕೆಲವು ಉದಾಹರಣೆಗಳನ್ನು ಒದಗಿಸುವ ಮೂಲಕ ಮಾದರಿಗೆ ನೆರವಾಗುತ್ತದೆ. ಇದು ಕಾರ್ಯಕ್ಕೆ ಸಂಬಂಧಿಸಿದ ಹೆಚ್ಚುವರಿ ದತ್ತಾಂಶವಿರುವ ಒಂದೇ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಒಳಗೊಂಡಿದೆ. ಒಂದು ಉದಾಹರಣೆ ಇಲ್ಲಿದೆ:

- ಪ್ರಾಂಪ್ಟ್: "ಷೇಕ್ಸ್‌ಪಿಯರ್‌ನ ಶೈಲಿಯಲ್ಲಿ ಒಂದು ಕವಿತೆ ಬರೆಯಿರಿ. ಷೇಕ್ಸ್‌ಪಿಯರ್‌ನ ಕೆಲವು ಸಾನೆಟ್‌ಗಳ ಉದಾಹರಣೆಗಳು ಇಲ್ಲಿವೆ:
  ಸಾನೆಟ್ 18: 'ನಿನ್ನನ್ನು ಬೇಸಿಗೆಯ ದಿನಕ್ಕೆ ಹೋಲಿಸಲೇ? ನೀನು ಅದಕ್ಕಿಂತ ಹೆಚ್ಚು ಸುಂದರ ಮತ್ತು ಮೃದುಸ್ವಭಾವದವಳು...'
  ಸಾನೆಟ್ 116: 'ನಿಜವಾದ ಮನಸ್ಸುಗಳ ವಿವಾಹಕ್ಕೆ ಅಡ್ಡಿಯಾಗಲು ಬಿಡಬೇಡ. ಬದಲಾವಣೆ ಕಂಡಾಗ ಬದಲಾಗುವ ಪ್ರೀತಿ ಪ್ರೀತಿಯೇ ಅಲ್ಲ...'
  ಸಾನೆಟ್ 132: 'ನಿನ್ನ ಕಣ್ಣುಗಳನ್ನು ನಾನು ಪ್ರೀತಿಸುತ್ತೇನೆ; ಅವು ನನ್ನ ಮೇಲೆ ಕರುಣೆ ತೋರಿ, ನಿನ್ನ ಹೃದಯದ ತಿರಸ್ಕಾರದಿಂದ ನನ್ನನ್ನು ಹಿಂಸಿಸುತ್ತವೆ...'
  ಈಗ, ಚಂದ್ರನ ಸೌಂದರ್ಯದ ಕುರಿತು ಒಂದು ಸಾನೆಟ್ ಬರೆಯಿರಿ."
- ಉತ್ತರ: "ಆಕಾಶದಲ್ಲಿ ಚಂದ್ರನು ಮೃದುವಾಗಿ ಹೊಳೆಯುತ್ತಾನೆ, ಬೆಳ್ಳಿಯ ಬೆಳಕಿನಲ್ಲಿ ತನ್ನ ಸೌಮ್ಯ ಕಿರಣಗಳನ್ನು ಚೆಲ್ಲುತ್ತಾನೆ,..."

ಉದಾಹರಣೆಗಳು ಬಯಸಿದ ಔಟ್‌ಪುಟ್‌ನ ಸಂದರ್ಭ, ಸ್ವರೂಪ ಅಥವಾ ಶೈಲಿಯನ್ನು LLM‌ಗೆ ಒದಗಿಸುತ್ತವೆ. ಅವು ನಿರ್ದಿಷ್ಟ ಕಾರ್ಯವನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಲು ಮತ್ತು ಹೆಚ್ಚು ನಿಖರವಾದ, ಪ್ರಸ್ತುತವಾದ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ರಚಿಸಲು ಮಾದರಿಗೆ ಸಹಾಯ ಮಾಡುತ್ತವೆ.

### ಚಿಂತನೆಯ ಸರಣಿ

ಚಿಂತನೆಯ ಸರಣಿ ಬಹಳ ಆಸಕ್ತಿದಾಯಕ ತಂತ್ರವಾಗಿದೆ; ಏಕೆಂದರೆ ಇದು LLM ಅನ್ನು ಹಂತಗಳ ಸರಣಿಯ ಮೂಲಕ ಮುನ್ನಡೆಸುತ್ತದೆ. ಏನನ್ನಾದರೂ ಹೇಗೆ ಮಾಡಬೇಕೆಂದು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವಂತೆ LLM‌ಗೆ ಸೂಚನೆ ನೀಡುವುದು ಇದರ ಉದ್ದೇಶ. ಚಿಂತನೆಯ ಸರಣಿ ಇಲ್ಲದ ಮತ್ತು ಇರುವ ಕೆಳಗಿನ ಉದಾಹರಣೆಯನ್ನು ಪರಿಗಣಿಸಿ:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM 5 ಎಂದು ಉತ್ತರಿಸುತ್ತದೆ; ಅದು ತಪ್ಪಾಗಿದೆ. ಲೆಕ್ಕಾಚಾರದ ಪ್ರಕಾರ ಸರಿಯಾದ ಉತ್ತರ 1 ಸೇಬು (5 -3 -2 + 1 = 1).

ಹಾಗಾದರೆ ಇದನ್ನು ಸರಿಯಾಗಿ ಮಾಡಲು LLM‌ಗೆ ಹೇಗೆ ಕಲಿಸಬಹುದು?

ಚಿಂತನೆಯ ಸರಣಿಯನ್ನು ಪ್ರಯತ್ನಿಸೋಣ. ಚಿಂತನೆಯ ಸರಣಿಯನ್ನು ಅನ್ವಯಿಸುವುದೆಂದರೆ:

1. LLM‌ಗೆ ಇದೇ ರೀತಿಯ ಉದಾಹರಣೆಯನ್ನು ನೀಡಿ.
1. ಲೆಕ್ಕಾಚಾರವನ್ನು ಮತ್ತು ಅದನ್ನು ಸರಿಯಾಗಿ ಹೇಗೆ ಮಾಡಬೇಕೆಂದು ತೋರಿಸಿ.
1. ಮೂಲ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಒದಗಿಸಿ.

ಹೀಗೆ ಮಾಡಬಹುದು:

- ಪ್ರಾಂಪ್ಟ್: "ಲಿಸಾಳ ಬಳಿ 7 ಸೇಬುಗಳಿವೆ. ಅವಳು 1 ಸೇಬನ್ನು ಎಸೆಯುತ್ತಾಳೆ, ಬಾರ್ಟ್‌ಗೆ 4 ಸೇಬುಗಳನ್ನು ಕೊಡುತ್ತಾಳೆ ಮತ್ತು ಬಾರ್ಟ್ ಒಂದು ಸೇಬನ್ನು ಹಿಂದಿರುಗಿಸುತ್ತಾನೆ:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  ಆಲಿಸ್ ಬಳಿ 5 ಸೇಬುಗಳಿವೆ. ಅವಳು 3 ಸೇಬುಗಳನ್ನು ಎಸೆಯುತ್ತಾಳೆ, ಬಾಬ್‌ಗೆ 2 ಸೇಬುಗಳನ್ನು ಕೊಡುತ್ತಾಳೆ ಮತ್ತು ಬಾಬ್ ಒಂದು ಸೇಬನ್ನು ಹಿಂದಿರುಗಿಸುತ್ತಾನೆ. ಆಲಿಸ್ ಬಳಿ ಈಗ ಎಷ್ಟು ಸೇಬುಗಳಿವೆ?"
  ಉತ್ತರ: 1

ಮತ್ತೊಂದು ಉದಾಹರಣೆ, ಒಂದು ಲೆಕ್ಕಾಚಾರ ಮತ್ತು ನಂತರ ಮೂಲ ಪ್ರಾಂಪ್ಟ್ ಒಳಗೊಂಡಂತೆ ಗಮನಾರ್ಹವಾಗಿ ಉದ್ದವಾದ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಬರೆಯುವುದರಿಂದ ಸರಿಯಾದ ಉತ್ತರ 1 ಸಿಗುತ್ತದೆ ಎಂಬುದನ್ನು ಗಮನಿಸಿ.

ನೋಡಿದಂತೆ, ಚಿಂತನೆಯ ಸರಣಿ ಅತ್ಯಂತ ಶಕ್ತಿಶಾಲಿ ತಂತ್ರವಾಗಿದೆ.

### ರಚಿಸಿದ ಜ್ಞಾನ

ನೀವು ಪ್ರಾಂಪ್ಟ್ ರೂಪಿಸುವಾಗ, ನಿಮ್ಮ ಕಂಪನಿಯ ಸ್ವಂತ ದತ್ತಾಂಶವನ್ನು ಬಳಸಲು ಬಯಸುವ ಸಂದರ್ಭಗಳು ಹಲವು. ಪ್ರಾಂಪ್ಟ್‌ನ ಒಂದು ಭಾಗ ಕಂಪನಿಯಿಂದ ಬರಬೇಕು; ಇನ್ನೊಂದು ಭಾಗವು ನೀವು ಕೇಳಲು ಬಯಸುವ ನಿಜವಾದ ಪ್ರಾಂಪ್ಟ್ ಆಗಿರಬೇಕು.

ಉದಾಹರಣೆಗೆ, ನೀವು ವಿಮಾ ಉದ್ಯಮದಲ್ಲಿದ್ದರೆ ನಿಮ್ಮ ಪ್ರಾಂಪ್ಟ್ ಹೀಗಿರಬಹುದು:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

ಮೇಲೆ, ಟೆಂಪ್ಲೇಟ್ ಬಳಸಿ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಹೇಗೆ ರಚಿಸಲಾಗಿದೆ ಎಂಬುದನ್ನು ನೋಡಬಹುದು. ಟೆಂಪ್ಲೇಟ್‌ನಲ್ಲಿ ಹಲವು ವೇರಿಯೇಬಲ್‌ಗಳಿದ್ದು, ಅವುಗಳನ್ನು `{{variable}}`ಎಂದು ಸೂಚಿಸಲಾಗಿದೆ. ಅವುಗಳನ್ನು ಕಂಪನಿಯ APIಯಿಂದ ಬರುವ ನಿಜವಾದ ಮೌಲ್ಯಗಳಿಂದ ಬದಲಾಯಿಸಲಾಗುತ್ತದೆ.

ಕಂಪನಿಯ ವಿಷಯದಿಂದ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಬದಲಾಯಿಸಿದ ನಂತರ ಪ್ರಾಂಪ್ಟ್ ಹೇಗಿರಬಹುದು ಎಂಬುದಕ್ಕೆ ಒಂದು ಉದಾಹರಣೆ ಇಲ್ಲಿದೆ:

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

ಈ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು LLM ಮೂಲಕ ಚಲಾಯಿಸಿದಾಗ, ಈ ರೀತಿಯ ಪ್ರತಿಕ್ರಿಯೆ ದೊರೆಯುತ್ತದೆ:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

ನೋಡಿದಂತೆ, ಅದು ಜೀವ ವಿಮೆಯನ್ನೂ ಸೂಚಿಸುತ್ತದೆ; ಆದರೆ ಹಾಗೆ ಮಾಡಬಾರದು. ಯಾವ ಆಯ್ಕೆಗಳಿಗೆ ಅನುಮತಿ ಇದೆ ಎಂಬುದನ್ನು ಹೆಚ್ಚು ಸ್ಪಷ್ಟಪಡಿಸಲು ಪ್ರಾಂಪ್ಟ್ ಬದಲಾಯಿಸಿ ಅದನ್ನು ಸುಧಾರಿಸಬೇಕೆಂದು ಈ ಫಲಿತಾಂಶ ಸೂಚಿಸುತ್ತದೆ. ಸ್ವಲ್ಪ _ಪ್ರಯತ್ನ ಮತ್ತು ತಪ್ಪುಗಳ_, ನಂತರ, ನಾವು ಈ ಕೆಳಗಿನ ಪ್ರಾಂಪ್ಟ್‌ಗೆ ಬರುತ್ತೇವೆ:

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

ಸೇರಿಸುವುದನ್ನು ಗಮನಿಸಿ _ಪ್ರಕಾರ_ ಮತ್ತು _ವೆಚ್ಚ_ ಹಾಗೆಯೇ ಈ ಕೀವರ್ಡ್ ಬಳಸುವುದೂ _ನಿರ್ಬಂಧಿಸಿ_ ನಮಗೆ ಬೇಕಾದುದನ್ನು LLM ಅರ್ಥಮಾಡಿಕೊಳ್ಳാൻ ಸಹಾಯ ಮಾಡುತ್ತದೆ.

ಈಗ ನಮಗೆ ಈ ಕೆಳಗಿನ ಪ್ರತಿಕ್ರಿಯೆ ಸಿಗುತ್ತದೆ:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

ಈ ಉದಾಹರಣೆಯ ಉದ್ದೇಶವೆಂದರೆ, ನಾವು _ರಚಿಸಿದ ಜ್ಞಾನ_, ದಂತಹ ಮೂಲಭೂತ ತಂತ್ರವನ್ನು ಬಳಸುತ್ತಿದ್ದರೂ, ಅಪೇಕ್ಷಿತ ಫಲಿತಾಂಶ ಪಡೆಯಲು ಹೆಚ್ಚಿನ ಸಂದರ್ಭಗಳಲ್ಲಿ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಸುಧಾರಿಸಬೇಕಾಗುತ್ತದೆ ಎಂಬುದನ್ನು ತೋರಿಸುವುದು.

### ಸರಳದಿಂದ ಸಂಕೀರ್ಣಕ್ಕೆ

ಸರಳದಿಂದ ಸಂಕೀರ್ಣಕ್ಕೆ ಪ್ರಾಂಪ್ಟಿಂಗ್‌ನ ಉದ್ದೇಶವೆಂದರೆ ದೊಡ್ಡ ಸಮಸ್ಯೆಯನ್ನು ಉಪಸಮಸ್ಯೆಗಳಾಗಿ ವಿಭಜಿಸುವುದು. ಹೀಗೆ ಮಾಡುವುದರಿಂದ, ದೊಡ್ಡ ಸಮಸ್ಯೆಯನ್ನು ಹೇಗೆ "ಗೆಲ್ಲಬೇಕು" ಎಂಬುದರ ಕುರಿತು LLM‌ಗೆ ಮಾರ್ಗದರ್ಶನ ನೀಡುತ್ತೀರಿ. ಉದಾಹರಣೆಗೆ, ದತ್ತಾಂಶ ವಿಜ್ಞಾನದಲ್ಲಿ LLM‌ಗೆ ಸಮಸ್ಯೆಯನ್ನು ಹೀಗೆ ವಿಭಾಗಿಸುವಂತೆ ಕೇಳಬಹುದು:

> ಪ್ರಾಂಪ್ಟ್: 5 ಹಂತಗಳಲ್ಲಿ ದತ್ತಾಂಶ ವಿಜ್ಞಾನವನ್ನು ಹೇಗೆ ನಿರ್ವಹಿಸುವುದು?

ನಿಮ್ಮ AI ಸಹಾಯಕ ಹೀಗೆ ಉತ್ತರಿಸುತ್ತದೆ:

1. ದತ್ತಾಂಶ ಸಂಗ್ರಹಿಸಿ
1. ದತ್ತಾಂಶವನ್ನು ಸ್ವಚ್ಛಗೊಳಿಸಿ
1. ದತ್ತಾಂಶವನ್ನು ವಿಶ್ಲೇಷಿಸಿ
1. ದತ್ತಾಂಶದ ಚಿತ್ರಣ ರಚಿಸಿ
1. ದತ್ತಾಂಶವನ್ನು ಪ್ರಸ್ತುತಪಡಿಸಿ

### ಸ್ವಯಂ-ಪರಿಷ್ಕರಣೆ, ಫಲಿತಾಂಶಗಳ ವಿಮರ್ಶೆ

ಜನರೇಟಿವ್ AI ಮತ್ತು LLM‌ಗಳ ಔಟ್‌ಪುಟ್ ಅನ್ನು ನೀವು ನಂಬಲು ಸಾಧ್ಯವಿಲ್ಲ. ಅದನ್ನು ಪರಿಶೀಲಿಸಬೇಕು. ಏಕೆಂದರೆ LLM ನಿಮಗೆ ಹೇಳಬಹುದಾದ ಅತ್ಯಂತ ಸಂಭಾವ್ಯ ಮುಂದಿನ ವಿಷಯವನ್ನು ಮಾತ್ರ ಪ್ರಸ್ತುತಪಡಿಸುತ್ತದೆ; ಅದು ಸರಿಯಾದದ್ದೇ ಎಂಬುದನ್ನು ಅಲ್ಲ. ಆದ್ದರಿಂದ, LLM ತನ್ನನ್ನೇ ವಿಮರ್ಶಿಸುವಂತೆ ಕೇಳುವುದು ಒಳ್ಳೆಯದು. ಇದರಿಂದ ಸ್ವಯಂ-ಪರಿಷ್ಕರಣೆ ತಂತ್ರಕ್ಕೆ ಬರುತ್ತೇವೆ.

ಇದು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ ಎಂದರೆ, ನೀವು ಈ ಕೆಳಗಿನ ಹಂತಗಳನ್ನು ಅನುಸರಿಸುತ್ತೀರಿ:

1. ಸಮಸ್ಯೆಯನ್ನು ಪರಿಹರಿಸುವಂತೆ LLM‌ಗೆ ಕೇಳುವ ಆರಂಭಿಕ ಪ್ರಾಂಪ್ಟ್
1. LLM ಉತ್ತರಿಸುತ್ತದೆ
1. ನೀವು ಉತ್ತರವನ್ನು ವಿಮರ್ಶಿಸಿ, ಸುಧಾರಿಸುವಂತೆ AIಗೆ ಕೇಳುತ್ತೀರಿ
1. ಈ ಬಾರಿ ವಿಮರ್ಶೆಯನ್ನು ಪರಿಗಣಿಸಿ, ತಾನು ಕಂಡುಕೊಂಡ ಪರಿಹಾರಗಳನ್ನು ಸೂಚಿಸುತ್ತಾ LLM ಮತ್ತೆ ಉತ್ತರಿಸುತ್ತದೆ

ನಿಮಗೆ ಬೇಕಾದಷ್ಟು ಬಾರಿ ಈ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಪುನರಾವರ್ತಿಸಬಹುದು.

ಈ ತಂತ್ರದ ಒಂದು ಉದಾಹರಣೆ ಇಲ್ಲಿದೆ:

> ಪ್ರಾಂಪ್ಟ್: "products ಮತ್ತು customers ಮಾರ್ಗಗಳಿರುವ Python Web API ರಚಿಸಿ"

AI ಉತ್ತರ:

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

> ಪ್ರಾಂಪ್ಟ್: ಮೇಲಿನ ಕೋಡ್‌ಗೆ 3 ಸುಧಾರಣೆಗಳನ್ನು ಸೂಚಿಸಿ

AI ಉತ್ತರ:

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

ನೋಡಿದಂತೆ, ಮೊದಲ ಉತ್ತರವನ್ನು ವಿಮರ್ಶಿಸಿದ್ದರಿಂದ ಮೇಲಿನ AI ಪ್ರತಿಕ್ರಿಯೆಯು ಮೊದಲು ಸೂಚಿಸಿದ ಕೋಡ್ ಅನ್ನು ಸುಧಾರಿಸುತ್ತಿದೆ.

### ಮಾಯ್ಯೂಟಿಕ್ ಪ್ರಾಂಪ್ಟಿಂಗ್

ಮಾಯ್ಯೂಟಿಕ್ ಪ್ರಾಂಪ್ಟಿಂಗ್ ಸ್ವಯಂ-ಪರಿಷ್ಕರಣೆಗೆ ಹೋಲುವ ತಂತ್ರವಾದರೂ, LLM‌ಗೆ ತನ್ನನ್ನೇ ವಿವರಿಸುವಂತೆ ಕೇಳುವುದಕ್ಕೆ ಹೆಚ್ಚು ಒತ್ತು ನೀಡುತ್ತದೆ. LLM‌ನ ಔಟ್‌ಪುಟ್‌ನಲ್ಲಿನ ಅಸಂಗತತೆಗಳನ್ನು ಕಡಿಮೆ ಮಾಡಿ, ಅದು ಸರಿಯಾದ ಉತ್ತರಕ್ಕೆ ಬರುವಂತೆ ಖಚಿತಪಡಿಸುವುದು ಇದರ ಗುರಿ. ಅನುಸರಿಸಬೇಕಾದ ಕಾರ್ಯವಿಧಾನ ಹೀಗಿದೆ:

1. ಪ್ರಶ್ನೆಗೆ ಉತ್ತರಿಸುವಂತೆ LLM‌ಗೆ ಕೇಳಿ
1. ಉತ್ತರದ ಪ್ರತಿಯೊಂದು ಭಾಗಕ್ಕೂ, ಅದನ್ನು ಹೆಚ್ಚು ವಿವರವಾಗಿ ವಿವರಿಸುವಂತೆ LLM‌ಗೆ ಕೇಳಿ.
1. ಅಸಂಗತತೆಗಳಿದ್ದರೆ, ಅಸಂಗತವಾಗಿರುವ ಭಾಗಗಳನ್ನು ತಿರಸ್ಕರಿಸಿ.

ಎಲ್ಲ ಭಾಗಗಳನ್ನು ಪರಿಶೀಲಿಸಿ, ಉತ್ತರದಿಂದ ತೃಪ್ತರಾಗುವವರೆಗೆ 2 ಮತ್ತು 3ನೇ ಹಂತಗಳನ್ನು ಪುನರಾವರ್ತಿಸಿ.

ಒಂದು ಉದಾಹರಣೆ ಪ್ರಾಂಪ್ಟ್ ಇಲ್ಲಿದೆ:

> ಪ್ರಾಂಪ್ಟ್: ಸಾಂಕ್ರಾಮಿಕ ರೋಗವನ್ನು ತಗ್ಗಿಸಲು 5 ಹಂತಗಳಲ್ಲಿ ಬಿಕ್ಕಟ್ಟು ಯೋಜನೆಯನ್ನು ಹೇಗೆ ರಚಿಸಬಹುದು?
> LLM ಉತ್ತರ:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

ಇದು 5 ಹಂತಗಳನ್ನು ಗುರುತಿಸಿದೆ; ಆದರೆ ಅವು ಸರಿಯೇ ಎಂದು ಖಚಿತಪಡಿಸಬಹುದೇ? ಪ್ರತಿಯೊಂದು ಹಂತವನ್ನೂ ವಿವರಿಸುವಂತೆ LLM‌ಗೆ ಕೇಳೋಣ:

> ಪ್ರಾಂಪ್ಟ್: ಮೊದಲ ಹಂತವನ್ನು ಇನ್ನಷ್ಟು ವಿವರಿಸಿ. ಸಾಂಕ್ರಾಮಿಕ ರೋಗದಿಂದ ಉಂಟಾಗುವ ಅಪಾಯಗಳೇನು ಎಂಬುದನ್ನು ವಿವರವಾಗಿ ತಿಳಿಸಿ.

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

ಈ ಹಂತದಲ್ಲಿ, LLM ಸರಿಯಾಗಿದೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಬೇಕು. ಆದ್ದರಿಂದ ಮೊದಲ ಅಪಾಯವನ್ನು ಇನ್ನಷ್ಟು ವಿವರಿಸುವಂತೆ ಕೇಳಿ, ಅದು ಮೇಲಿನ ಉತ್ತರಕ್ಕೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆಯೇ ಎಂದು ನೋಡೋಣ:

> ಪ್ರಾಂಪ್ಟ್: ಸಾಂಕ್ರಾಮಿಕ ರೋಗದ ಸಂದರ್ಭದಲ್ಲಿ ಅತಿ ದೊಡ್ಡ ಅಪಾಯ ಯಾವುದು ಮತ್ತು ಏಕೆ?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> ಸಾಂಕ್ರಾಮಿಕ ರೋಗದಲ್ಲಿ ಎರಡು ಅತಿ ದೊಡ್ಡ ಅಪಾಯಗಳು ಯಾವುವು?

```text
The two biggest risks are loss of life and loss of business.
```

ಈ ಹಂತದಲ್ಲಿ, LLM‌ನ ಉತ್ತರ ಹೊಂದಿಕೆಯಾಗಿದ್ದು, "ಜೀವನ" ಮತ್ತು "ವ್ಯವಹಾರ" ಎಂಬುವು ಎರಡು ಪ್ರಮುಖ ಅಪಾಯಗಳೆಂದು ಹೇಳುತ್ತದೆ. ಈಗ ಮುಂದಿನ ಹಂತಕ್ಕೆ ಮುಂದುವರಿಯಬಹುದು ಮತ್ತು ಸಾಕಷ್ಟು ವಿಶ್ವಾಸ ಹೊಂದಬಹುದು. ಆದರೆ, LLM ಅನ್ನು ಕುರುಡಾಗಿ ನಂಬಬಾರದು; ಔಟ್‌ಪುಟ್ ಅನ್ನು ಯಾವಾಗಲೂ ಪರಿಶೀಲಿಸಬೇಕು.

## ನಿಮ್ಮ ಔಟ್‌ಪುಟ್ ಬದಲಾಗುವಂತೆ ಮಾಡಿ

LLM‌ಗಳು ಸ್ವಭಾವತಃ ಅನಿರ್ದಿಷ್ಟವಾಗಿವೆ; ಅಂದರೆ ಒಂದೇ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಪ್ರತಿಬಾರಿ ಚಲಾಯಿಸಿದಾಗ ವಿಭಿನ್ನ ಫಲಿತಾಂಶಗಳು ಸಿಗುತ್ತವೆ. ಉದಾಹರಣೆಗೆ, ಈ ಕೆಳಗಿನ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಪ್ರಯತ್ನಿಸಿ:

> "Python Web APIಗಾಗಿ ಕೋಡ್ ರಚಿಸಿ"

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

ಅದೇ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸಿದರೆ ಸ್ವಲ್ಪ ವಿಭಿನ್ನ ಪ್ರತಿಕ್ರಿಯೆ ಸಿಗುತ್ತದೆ:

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

> ಹಾಗಾದರೆ, ಬದಲಾಗುವ ಔಟ್‌ಪುಟ್ ಸಮಸ್ಯೆಯೇ?

ನೀವು ಏನು ಮಾಡಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದೀರಿ ಎಂಬುದರ ಮೇಲೆ ಅದು ಅವಲಂಬಿತವಾಗಿರುತ್ತದೆ. ನಿಮಗೆ ನಿರ್ದಿಷ್ಟ ಪ್ರತಿಕ್ರಿಯೆ ಬೇಕಾದರೆ, ಅದು ಸಮಸ್ಯೆ. "ಭೂಗೋಳಶಾಸ್ತ್ರದ ಕುರಿತು ಯಾವುದೇ 3 ಪ್ರಶ್ನೆಗಳನ್ನು ರಚಿಸಿ" ಎಂಬಂತೆ ಬದಲಾಗುವ ಔಟ್‌ಪುಟ್ ಸರಿಯೆನಿಸಿದರೆ, ಅದು ಸಮಸ್ಯೆಯಲ್ಲ.

### ಔಟ್‌ಪುಟ್ ಬದಲಿಸಲು ತಾಪಮಾನದ ಬಳಕೆ

ಸರಿ, ಔಟ್‌ಪುಟ್ ಅನ್ನು ಹೆಚ್ಚು ಊಹಿಸಬಹುದಾದಂತೆ, ಅಂದರೆ ಹೆಚ್ಚು ನಿರ್ದಿಷ್ಟವಾಗಿರುವಂತೆ ಮಿತಿಗೊಳಿಸಲು ನಾವು ನಿರ್ಧರಿಸಿದ್ದೇವೆ. ಅದನ್ನು ಹೇಗೆ ಮಾಡುವುದು?

ತಾಪಮಾನವು 0 ಮತ್ತು 1ರ ನಡುವಿನ ಮೌಲ್ಯವಾಗಿದೆ; 0 ಎಂದರೆ ಅತ್ಯಂತ ನಿರ್ದಿಷ್ಟ ಮತ್ತು 1 ಎಂದರೆ ಅತ್ಯಂತ ಬದಲಾವಣೆಶೀಲ. ಡೀಫಾಲ್ಟ್ ಮೌಲ್ಯ 0.7. ತಾಪಮಾನವನ್ನು 0.1ಕ್ಕೆ ಹೊಂದಿಸಿ ಒಂದೇ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಎರಡು ಬಾರಿ ಚಲಾಯಿಸಿದಾಗ ಏನಾಗುತ್ತದೆ ನೋಡೋಣ:

> "Python Web APIಗಾಗಿ ಕೋಡ್ ರಚಿಸಿ"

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

ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸಿದರೆ ಈ ಫಲಿತಾಂಶ ಸಿಗುತ್ತದೆ:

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

ಈ ಎರಡು ಔಟ್‌ಪುಟ್‌ಗಳ ನಡುವೆ ಅತಿ ಚಿಕ್ಕ ವ್ಯತ್ಯಾಸವಿದೆ. ಈ ಬಾರಿ ವಿರುದ್ಧವಾಗಿ ಪ್ರಯತ್ನಿಸೋಣ; ತಾಪಮಾನವನ್ನು 0.9ಕ್ಕೆ ಹೊಂದಿಸೋಣ:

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

ಮತ್ತು ತಾಪಮಾನದ ಮೌಲ್ಯವನ್ನು 0.9ಕ್ಕೆ ಹೊಂದಿಸಿದ ಎರಡನೇ ಪ್ರಯತ್ನ:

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

ನೋಡಿದಂತೆ, ಫಲಿತಾಂಶಗಳು ಇದಕ್ಕಿಂತ ಹೆಚ್ಚು ವಿಭಿನ್ನವಾಗಿರಲು ಸಾಧ್ಯವಿಲ್ಲ.

> ಗಮನಿಸಿ, top-k, top-p, repetition penalty, length penalty ಮತ್ತು diversity penalty ಯಂತಹ ಔಟ್‌ಪುಟ್ ಬದಲಿಸಲು ಬಳಸಬಹುದಾದ ಇನ್ನೂ ಹಲವು ಪ್ಯಾರಾಮೀಟರ್‌ಗಳಿವೆ; ಆದರೆ ಅವು ಈ ಪಠ್ಯಕ್ರಮದ ವ್ಯಾಪ್ತಿಗೆ ಹೊರತಾಗಿವೆ.

## ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು

ನಿಮಗೆ ಬೇಕಾದುದನ್ನು ಪಡೆಯಲು ಪ್ರಯತ್ನಿಸಲು ನೀವು ಅನೇಕ ವಿಧಾನಗಳನ್ನು ಅನುಸರಿಸಬಹುದು. ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಹೆಚ್ಚು ಹೆಚ್ಚು ಬಳಸುತ್ತಾ ಹೋದಂತೆ, ನಿಮ್ಮದೇ ಆದ ಶೈಲಿಯನ್ನು ಕಂಡುಕೊಳ್ಳುವಿರಿ.

ನಾವು ಚರ್ಚಿಸಿದ ತಂತ್ರಗಳ ಜೊತೆಗೆ, LLM‌ಗೆ ಪ್ರಾಂಪ್ಟ್ ನೀಡುವಾಗ ಪರಿಗಣಿಸಬೇಕಾದ ಕೆಲವು ಉತ್ತಮ ಅಭ್ಯಾಸಗಳಿವೆ.

ಪರಿಗಣಿಸಬೇಕಾದ ಕೆಲವು ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು ಇಲ್ಲಿವೆ:

- **ಸಂದರ್ಭವನ್ನು ನಿರ್ದಿಷ್ಟಪಡಿಸಿ**. ಸಂದರ್ಭ ಮುಖ್ಯ; ಕ್ಷೇತ್ರ, ವಿಷಯ ಇತ್ಯಾದಿಗಳನ್ನು ನೀವು ಹೆಚ್ಚು ನಿರ್ದಿಷ್ಟಪಡಿಸಿದಷ್ಟೂ ಉತ್ತಮ.
- ಔಟ್‌ಪುಟ್‌ಗೆ ಮಿತಿ ನಿಗದಿಪಡಿಸಿ. ನಿಮಗೆ ನಿರ್ದಿಷ್ಟ ಸಂಖ್ಯೆಯ ಅಂಶಗಳು ಅಥವಾ ನಿರ್ದಿಷ್ಟ ಉದ್ದ ಬೇಕಿದ್ದರೆ, ಅದನ್ನು ಸೂಚಿಸಿ.
- **ಏನು ಬೇಕು ಮತ್ತು ಹೇಗೆ ಬೇಕು ಎಂಬುದನ್ನೂ ನಿರ್ದಿಷ್ಟಪಡಿಸಿ**. ನಿಮಗೆ ಏನು ಬೇಕು ಮತ್ತು ಅದನ್ನು ಹೇಗೆ ಬಯಸುತ್ತೀರಿ ಎಂಬುದನ್ನೂ ತಿಳಿಸಲು ಮರೆಯಬೇಡಿ. ಉದಾಹರಣೆಗೆ, "products ಮತ್ತು customers ಮಾರ್ಗಗಳನ್ನು ಹೊಂದಿರುವ Python ವೆಬ್ API ರಚಿಸಿ, ಅದನ್ನು 3 ಫೈಲ್‌ಗಳಾಗಿ ವಿಂಗಡಿಸಿ".
- **ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ಬಳಸಿ**. ನಿಮ್ಮ ಕಂಪನಿಯ ಡೇಟಾದಿಂದ ನಿಮ್ಮ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಸಮೃದ್ಧಗೊಳಿಸಲು ನೀವು ಆಗಾಗ ಬಯಸಬಹುದು. ಇದಕ್ಕಾಗಿ ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ಬಳಸಿ. ಟೆಂಪ್ಲೇಟ್‌ಗಳಲ್ಲಿ ನೈಜ ಡೇಟಾದಿಂದ ಬದಲಾಯಿಸಬಹುದಾದ ವೇರಿಯೇಬಲ್‌ಗಳಿರಬಹುದು.
- **ಕಾಗುಣಿತವನ್ನು ಸರಿಯಾಗಿ ಬರೆಯಿರಿ**. LLM‌ಗಳು ನಿಮಗೆ ಸರಿಯಾದ ಉತ್ತರವನ್ನು ನೀಡಬಹುದು; ಆದರೆ ಕಾಗುಣಿತವನ್ನು ಸರಿಯಾಗಿ ಬರೆದರೆ, ಇನ್ನೂ ಉತ್ತಮ ಉತ್ತರವನ್ನು ಪಡೆಯುತ್ತೀರಿ.

## ಕಾರ್ಯ

ರೆಪೊಸಿಟರಿಯ ಮೂಲ ಡೈರೆಕ್ಟರಿಯಿಂದ, Flask ಕಾರ್ಯ ಮತ್ತು ಉಲ್ಲೇಖ ಪರಿಹಾರಕ್ಕೆ ಅಗತ್ಯವಿರುವ ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

ರೆಪೊಸಿಟರಿಯ ಮೂಲ ಡೈರೆಕ್ಟರಿಯಿಂದ starter ಅನ್ನು ರನ್ ಮಾಡಿ.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Flask ಬಳಸಿ ಸರಳ API ಅನ್ನು ಹೇಗೆ ನಿರ್ಮಿಸುವುದು ಎಂಬುದನ್ನು ತೋರಿಸುವ Python ಕೋಡ್ ಇಲ್ಲಿದೆ:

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

ಕೋಡ್ ಅನ್ನು ಸುಧಾರಿಸಲು "self-refine" ತಂತ್ರವನ್ನು ಬಳಸಿ, GitHub Copilot ಅಥವಾ ChatGPT ಯಂತಹ AI ಸಹಾಯಕವನ್ನು ಬಳಸಿಕೊಳ್ಳಿ.

## ಪರಿಹಾರ

ಕೋಡ್‌ಗೆ ಸೂಕ್ತವಾದ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಸೇರಿಸುವ ಮೂಲಕ ಕಾರ್ಯವನ್ನು ಪರಿಹರಿಸಲು ಪ್ರಯತ್ನಿಸಿ.

> [!TIP]
> ಅದನ್ನು ಸುಧಾರಿಸುವಂತೆ ಕೇಳುವ ಪ್ರಾಂಪ್ಟ್ ರೂಪಿಸಿ. ಎಷ್ಟು ಸುಧಾರಣೆಗಳನ್ನು ಮಾಡಬೇಕು ಎಂಬುದಕ್ಕೆ ಮಿತಿ ಹಾಕುವುದು ಒಳ್ಳೆಯದು. ವಾಸ್ತುಶಿಲ್ಪ, ಕಾರ್ಯಕ್ಷಮತೆ, ಭದ್ರತೆ ಇತ್ಯಾದಿ ನಿರ್ದಿಷ್ಟ ಅಂಶಗಳಲ್ಲಿ ಸುಧಾರಿಸುವಂತೆಯೂ ಕೇಳಬಹುದು.

[ಪರಿಹಾರ](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

starter ಸರ್ವರ್ ನಿಲ್ಲಿಸಿದ ನಂತರ, ಅದೇ Python ಪರಿಸರವನ್ನು ಬಳಸಿ ಪರಿಹಾರವನ್ನು ರನ್ ಮಾಡಿ.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## ಜ್ಞಾನ ಪರೀಕ್ಷೆ

ನಾನು chain-of-thought ಪ್ರಾಂಪ್ಟಿಂಗ್ ಅನ್ನು ಏಕೆ ಬಳಸಬೇಕು? ಒಂದು ಸರಿಯಾದ ಉತ್ತರ ಮತ್ತು ಎರಡು ತಪ್ಪಾದ ಉತ್ತರಗಳನ್ನು ತೋರಿಸಿ.

1. ಸಮಸ್ಯೆಯನ್ನು ಹೇಗೆ ಪರಿಹರಿಸಬೇಕೆಂದು LLM‌ಗೆ ಕಲಿಸಲು.
1. B, ಕೋಡ್‌ನಲ್ಲಿನ ದೋಷಗಳನ್ನು ಹುಡುಕಲು LLM‌ಗೆ ಕಲಿಸಲು.
1. C, ವಿಭಿನ್ನ ಪರಿಹಾರಗಳನ್ನು ಕಂಡುಹಿಡಿಯುವಂತೆ LLM‌ಗೆ ಸೂಚಿಸಲು.

A: 1, ಏಕೆಂದರೆ chain-of-thought ಎಂದರೆ, ಹಂತಗಳ ಸರಣಿಯನ್ನು ಹಾಗೂ ಅದೇ ರೀತಿಯ ಸಮಸ್ಯೆಗಳನ್ನು ಮತ್ತು ಅವುಗಳನ್ನು ಹೇಗೆ ಪರಿಹರಿಸಲಾಯಿತು ಎಂಬುದನ್ನು ಒದಗಿಸುವ ಮೂಲಕ ಸಮಸ್ಯೆಯನ್ನು ಹೇಗೆ ಪರಿಹರಿಸಬೇಕೆಂದು LLM‌ಗೆ ತೋರಿಸುವುದು.

## 🚀 ಸವಾಲು

ನೀವು ಈಗಷ್ಟೇ ಕಾರ್ಯದಲ್ಲಿ self-refine ತಂತ್ರವನ್ನು ಬಳಸಿದ್ದೀರಿ. ನೀವು ನಿರ್ಮಿಸಿದ ಯಾವುದೇ ಪ್ರೋಗ್ರಾಂ ಅನ್ನು ತೆಗೆದುಕೊಂಡು, ಅದರಲ್ಲಿ ಯಾವ ಸುಧಾರಣೆಗಳನ್ನು ಮಾಡಲು ಬಯಸುತ್ತೀರಿ ಎಂದು ಪರಿಗಣಿಸಿ. ಈಗ ಪ್ರಸ್ತಾಪಿಸಿದ ಬದಲಾವಣೆಗಳನ್ನು ಮಾಡಲು self-refine ತಂತ್ರವನ್ನು ಬಳಸಿ. ಫಲಿತಾಂಶ ಉತ್ತಮವಾಗಿತ್ತೇ ಅಥವಾ ಕೆಟ್ಟದಾಗಿತ್ತೇ ಎಂದು ನಿಮಗೆ ಅನಿಸಿತು?

## ಅದ್ಭುತ ಕೆಲಸ! ನಿಮ್ಮ ಕಲಿಕೆಯನ್ನು ಮುಂದುವರಿಸಿ

ಈ ಪಾಠವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನಮ್ಮ [ಜನರೇಟಿವ್ AI ಕಲಿಕಾ ಸಂಗ್ರಹವನ್ನು](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ಪರಿಶೀಲಿಸಿ, ನಿಮ್ಮ ಜನರೇಟಿವ್ AI ಜ್ಞಾನವನ್ನು ಇನ್ನಷ್ಟು ಹೆಚ್ಚಿಸಿಕೊಳ್ಳಿ!

ಪಾಠ 6ಕ್ಕೆ ಹೋಗಿ; ಅಲ್ಲಿ ನಾವು ಪ್ರಾಂಪ್ಟ್ ಎಂಜಿನಿಯರಿಂಗ್‌ನ ನಮ್ಮ ಜ್ಞಾನವನ್ನು ಅನ್ವಯಿಸಲು [ಪಠ್ಯ ರಚನೆಯ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವ ಮೂಲಕ](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->