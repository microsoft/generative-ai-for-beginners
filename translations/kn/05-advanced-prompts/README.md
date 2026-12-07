# ಸುಧಾರಿತ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ರಚಿಸುವುದು

[![ಸುಧಾರಿತ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ರಚಿಸುವುದು](../../../translated_images/kn/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

ಹಿಂದಿನ ಅಧ್ಯಾಯದಿಂದ ಕಲಿತ ಕೆಲವು ವಿಷಯಗಳನ್ನು ನೆನಪಿಸಿಕೊಳ್ಳೋಣ:

> ಪ್ರಾಂಪ್ಟ್ _ಎಂಜಿನಿಯರಿಂಗ್_ ಎನ್ನುವುದು ಹೆಚ್ಚು ಉಪಯುಕ್ತವಾದ ಸೂಚನೆಗಳು ಅಥವಾ ಸಂದರ್ಭವನ್ನು ಒದಗಿಸುವ ಮೂಲಕ **ಹೆಚ್ಚು ಸೂಕ್ತವಾದ ಪ್ರತಿಕ್ರಿಯೆಗಳತ್ತ ಮಾದರಿಯನ್ನು ಮಾರ್ಗದರ್ಶಿಸುವ** ಪ್ರಕ್ರಿಯೆಯಾಗಿದೆ.

ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಬರೆಯಲು ಎರಡು ಹಂತಗಳೂ ಇವೆ: ಸೂಕ್ತ ಸಂದರ್ಭವನ್ನು ಒದಗಿಸುವ ಮೂಲಕ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ರಚಿಸುವುದು, ಮತ್ತು _ಆಪ್ಟಿಮೈಜೇಶನ್_ ಅಂದರೆ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಕ್ರಮೇಣ ಸುಧಾರಿಸುವುದು.

ಈ ಹಂತದಲ್ಲಿ, ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಹೇಗೆ ಬರೆಯಬೇಕು ಎಂಬುದರ ಕುರಿತು ನಮಗೆ ಕೆಲವು ಮೂಲಭೂತ ತಿಳುವಳಿಕೆ ಇದೆ, ಆದರೆ ನಾವು ಇನ್ನಷ್ಟು ಆಳವಾಗಿ ತಿಳಿದುಕೊಳ್ಳಬೇಕು. ಈ ಅಧ್ಯಾಯದಲ್ಲಿ, ವಿವಿಧ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಪ್ರಯತ್ನಿಸುವುದರಿಂದ ಒಂದು ಪ್ರಾಂಪ್ಟ್ ಮತ್ತೊಂದಕ್ಕಿಂತ ಏಕೆ ಉತ್ತಮವಾಗಿದೆ ಎಂಬುದನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವವರೆಗೆ ನೀವು ಕಲಿಯುವಿರಿ. ಯಾವುದೇ LLM‌ಗೆ ಅನ್ವಯಿಸಬಹುದಾದ ಕೆಲವು ಮೂಲಭೂತ ತಂತ್ರಗಳನ್ನು ಅನುಸರಿಸಿ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಹೇಗೆ ರಚಿಸಬೇಕು ಎಂಬುದನ್ನು ನೀವು ಕಲಿಯುವಿರಿ.

## ಪರಿಚಯ

ಈ ಅಧ್ಯಾಯದಲ್ಲಿ, ನಾವು ಈ ಕೆಳಗಿನ ವಿಷಯಗಳನ್ನು ಒಳಗೊಳ್ಳುತ್ತೇವೆ:

- ನಿಮ್ಮ ಪ್ರಾಂಪ್ಟ್‌ಗಳಿಗೆ ವಿಭಿನ್ನ ತಂತ್ರಗಳನ್ನು ಅನ್ವಯಿಸುವ ಮೂಲಕ ಪ್ರಾಂಪ್ಟ್ ಎಂಜಿನಿಯರಿಂಗ್‌ನಲ್ಲಿನ ನಿಮ್ಮ ಜ್ಞಾನವನ್ನು ವಿಸ್ತರಿಸಿ.
- ಔಟ್‌ಪುಟ್‌ನಲ್ಲಿ ವ್ಯತ್ಯಾಸ ತರಲು ನಿಮ್ಮ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ.

## ಕಲಿಕೆಯ ಗುರಿಗಳು

ಈ ಪಾಠವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನಿಮಗೆ ಸಾಧ್ಯವಾಗುವುದು:

- ನಿಮ್ಮ ಪ್ರಾಂಪ್ಟ್‌ಗಳ ಫಲಿತಾಂಶವನ್ನು ಸುಧಾರಿಸುವ ಪ್ರಾಂಪ್ಟ್ ಎಂಜಿನಿಯರಿಂಗ್ ತಂತ್ರಗಳನ್ನು ಅನ್ವಯಿಸುವುದು.
- ವಿಭಿನ್ನ ಅಥವಾ ನಿರ್ಧಾರಾತ್ಮಕ ಫಲಿತಾಂಶ ನೀಡುವ ಪ್ರಾಂಪ್ಟಿಂಗ್ ಮಾಡುವುದು.

## ಪ್ರಾಂಪ್ಟ್ ಎಂಜಿನಿಯರಿಂಗ್

ಪ್ರಾಂಪ್ಟ್ ಎಂಜಿನಿಯರಿಂಗ್ ಎಂದರೆ ಬಯಸಿದ ಫಲಿತಾಂಶವನ್ನು ನೀಡುವ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ರಚಿಸುವ ಪ್ರಕ್ರಿಯೆ. ಪ್ರಾಂಪ್ಟ್ ಎಂಜಿನಿಯರಿಂಗ್ ಎಂದರೆ ಕೇವಲ ಪಠ್ಯ ಪ್ರಾಂಪ್ಟ್ ಬರೆಯುವುದಷ್ಟೇ ಅಲ್ಲ. ಪ್ರಾಂಪ್ಟ್ ಎಂಜಿನಿಯರಿಂಗ್ ಒಂದು ಎಂಜಿನಿಯರಿಂಗ್ ಶಿಸ್ತು ಅಲ್ಲ; ಬದಲಾಗಿ, ಬಯಸಿದ ಫಲಿತಾಂಶವನ್ನು ಪಡೆಯಲು ನೀವು ಅನ್ವಯಿಸಬಹುದಾದ ತಂತ್ರಗಳ ಒಂದು ಗುಂಪು.

### ಪ್ರಾಂಪ್ಟ್‌ನ ಒಂದು ಉದಾಹರಣೆ

ಈ ರೀತಿಯ ಒಂದು ಸರಳ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ತೆಗೆದುಕೊಳ್ಳೋಣ:

> ಭೂಗೋಳಶಾಸ್ತ್ರದ ಕುರಿತು 10 ಪ್ರಶ್ನೆಗಳನ್ನು ರಚಿಸಿ.

ಈ ಪ್ರಾಂಪ್ಟ್‌ನಲ್ಲಿ, ನೀವು ವಾಸ್ತವವಾಗಿ ಹಲವು ವಿಭಿನ್ನ ಪ್ರಾಂಪ್ಟ್ ತಂತ್ರಗಳನ್ನು ಅನ್ವಯಿಸುತ್ತಿದ್ದೀರಿ.

ಇದನ್ನು ಬಿಡಿಸಿ ನೋಡೋಣ.

- **ಸಂದರ್ಭ**, ಅದು "ಭೂಗೋಳಶಾಸ್ತ್ರ"ದ ಕುರಿತು ಇರಬೇಕು ಎಂದು ನೀವು ಸೂಚಿಸುತ್ತೀರಿ.
- **ಔಟ್‌ಪುಟ್‌ಗೆ ಮಿತಿ ಹಾಕುವುದು**, 10ಕ್ಕಿಂತ ಹೆಚ್ಚು ಪ್ರಶ್ನೆಗಳು ಬೇಡವೆಂದು ನೀವು ಬಯಸುತ್ತೀರಿ.

### ಸರಳ ಪ್ರಾಂಪ್ಟಿಂಗ್‌ನ ಮಿತಿಗಳು

ನಿಮಗೆ ಬಯಸಿದ ಫಲಿತಾಂಶ ಸಿಗಬಹುದು ಅಥವಾ ಸಿಗದೇ ಇರಬಹುದು. ನಿಮ್ಮ ಪ್ರಶ್ನೆಗಳು ರಚನೆಯಾಗುತ್ತವೆ, ಆದರೆ ಭೂಗೋಳಶಾಸ್ತ್ರ ಒಂದು ವಿಶಾಲ ವಿಷಯವಾದ್ದರಿಂದ, ಈ ಕೆಳಗಿನ ಕಾರಣಗಳಿಂದಾಗಿ ನಿಮಗೆ ಬೇಕಾದುದೇ ಸಿಗದೇ ಇರಬಹುದು:

- **ವಿಶಾಲ ವಿಷಯ**, ಅದು ದೇಶಗಳು, ರಾಜಧಾನಿಗಳು, ನದಿಗಳು ಇತ್ಯಾದಿಗಳ ಕುರಿತು ಇರಬಹುದೇ ಎಂದು ನಿಮಗೆ ತಿಳಿದಿರುವುದಿಲ್ಲ.
- **ಸ್ವರೂಪ**, ಪ್ರಶ್ನೆಗಳು ನಿರ್ದಿಷ್ಟ ರೀತಿಯಲ್ಲಿ ಫಾರ್ಮ್ಯಾಟ್ ಆಗಿರಬೇಕೆಂದು ನೀವು ಬಯಸಿದರೆ ಹೇಗೆ?

ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ರಚಿಸುವಾಗ ಪರಿಗಣಿಸಬೇಕಾದ ವಿಷಯಗಳು ಬಹಳಷ್ಟಿವೆ ಎಂಬುದು ನಿಮಗೆ ಕಾಣಿಸುತ್ತದೆ.

ಇಲ್ಲಿಯವರೆಗೆ, ನಾವು ಸರಳ ಪ್ರಾಂಪ್ಟ್‌ನ ಉದಾಹರಣೆಯನ್ನು ನೋಡಿದ್ದೇವೆ; ಆದರೆ ವಿವಿಧ ಪಾತ್ರಗಳು ಮತ್ತು ಉದ್ಯಮಗಳಲ್ಲಿರುವ ಜನರಿಗೆ ಸಹಾಯ ಮಾಡಲು ಜನರೇಟಿವ್ AI ಇನ್ನೂ ಬಹಳಷ್ಟು ಸಾಮರ್ಥ್ಯ ಹೊಂದಿದೆ. ಮುಂದೆ ಕೆಲವು ಮೂಲಭೂತ ತಂತ್ರಗಳನ್ನು ನೋಡೋಣ.

### ಪ್ರಾಂಪ್ಟಿಂಗ್‌ಗಾಗಿ ತಂತ್ರಗಳು

ಮೊದಲಿಗೆ, ಪ್ರಾಂಪ್ಟಿಂಗ್ ಎನ್ನುವುದು LLM‌ನ ಒಂದು _ಹೊರಹೊಮ್ಮುವ_ ಗುಣಲಕ್ಷಣ ಎಂಬುದನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಬೇಕು. ಅಂದರೆ, ಇದು ಮಾದರಿಯಲ್ಲಿ ಅಂತರ್ನಿರ್ಮಿತವಾಗಿರುವ ವೈಶಿಷ್ಟ್ಯವಲ್ಲ; ಬದಲಾಗಿ, ಮಾದರಿಯನ್ನು ಬಳಸುವಾಗ ನಾವು ಕಂಡುಕೊಳ್ಳುವ ಸಂಗತಿಯಾಗಿದೆ.

LLM‌ಗೆ ಪ್ರಾಂಪ್ಟ್ ನೀಡಲು ನಾವು ಬಳಸಬಹುದಾದ ಕೆಲವು ಮೂಲಭೂತ ತಂತ್ರಗಳಿವೆ. ಅವುಗಳನ್ನು ನೋಡೋಣ.

- **ಜೀರೋ-ಶಾಟ್ ಪ್ರಾಂಪ್ಟಿಂಗ್**, ಇದು ಪ್ರಾಂಪ್ಟಿಂಗ್‌ನ ಅತ್ಯಂತ ಮೂಲಭೂತ ರೂಪ. ಇದು LLM‌ನ ತರಬೇತಿ ದತ್ತಾಂಶವನ್ನು ಮಾತ್ರ ಆಧರಿಸಿ ಪ್ರತಿಕ್ರಿಯೆ ನೀಡುವಂತೆ ಕೇಳುವ ಒಂದೇ ಪ್ರಾಂಪ್ಟ್ ಆಗಿದೆ.
- **ಫ್ಯೂ-ಶಾಟ್ ಪ್ರಾಂಪ್ಟಿಂಗ್**, ಈ ರೀತಿಯ ಪ್ರಾಂಪ್ಟಿಂಗ್‌ನಲ್ಲಿ, ತನ್ನ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ರಚಿಸಲು ಆಧಾರವಾಗಿಸಿಕೊಳ್ಳಬಹುದಾದ ಒಂದು ಅಥವಾ ಹೆಚ್ಚಿನ ಉದಾಹರಣೆಗಳನ್ನು ಒದಗಿಸುವ ಮೂಲಕ LLM‌ಗೆ ಮಾರ್ಗದರ್ಶನ ನೀಡಲಾಗುತ್ತದೆ.
- **ಚೈನ್-ಆಫ್-ಥಾಟ್**, ಈ ರೀತಿಯ ಪ್ರಾಂಪ್ಟಿಂಗ್‌ನಲ್ಲಿ, ಸಮಸ್ಯೆಯನ್ನು ಹಂತಗಳಾಗಿ ಹೇಗೆ ವಿಭಜಿಸಬೇಕು ಎಂದು LLM‌ಗೆ ತಿಳಿಸಲಾಗುತ್ತದೆ.
- **ರಚಿಸಿದ ಜ್ಞಾನ**, ಪ್ರಾಂಪ್ಟ್‌ನ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಸುಧಾರಿಸಲು, ನಿಮ್ಮ ಪ್ರಾಂಪ್ಟ್‌ಗೆ ಹೆಚ್ಚುವರಿಯಾಗಿ ರಚಿಸಿದ ಸಂಗತಿಗಳು ಅಥವಾ ಜ್ಞಾನವನ್ನು ಒದಗಿಸಬಹುದು.
- **ಕಡಿಮೆಯಿಂದ ಹೆಚ್ಚಿಗೆ**, ಚೈನ್-ಆಫ್-ಥಾಟ್‌ನಂತೆ, ಈ ತಂತ್ರವು ಸಮಸ್ಯೆಯನ್ನು ಹಂತಗಳ ಸರಣಿಯಾಗಿ ವಿಭಜಿಸಿ, ಆ ಹಂತಗಳನ್ನು ಕ್ರಮವಾಗಿ ನಿರ್ವಹಿಸುವಂತೆ ಕೇಳುವುದನ್ನು ಒಳಗೊಂಡಿದೆ.
- **ಸ್ವಯಂ-ಪರಿಷ್ಕರಣೆ**, ಈ ತಂತ್ರದಲ್ಲಿ LLM‌ನ ಔಟ್‌ಪುಟ್ ಅನ್ನು ವಿಮರ್ಶಿಸಿ, ನಂತರ ಅದನ್ನು ಸುಧಾರಿಸುವಂತೆ ಕೇಳಲಾಗುತ್ತದೆ.
- **ಮಾಯೂಟಿಕ್ ಪ್ರಾಂಪ್ಟಿಂಗ್**. ಇಲ್ಲಿ, LLM‌ನ ಉತ್ತರ ಸರಿಯಾಗಿದೆ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಬೇಕು ಮತ್ತು ಉತ್ತರದ ವಿವಿಧ ಭಾಗಗಳನ್ನು ವಿವರಿಸುವಂತೆ ಅದನ್ನು ಕೇಳಬೇಕು. ಇದು ಸ್ವಯಂ-ಪರಿಷ್ಕರಣೆಯ ಒಂದು ರೂಪ.

### ಜೀರೋ-ಶಾಟ್ ಪ್ರಾಂಪ್ಟಿಂಗ್

ಈ ಪ್ರಾಂಪ್ಟಿಂಗ್ ವಿಧಾನ ಬಹಳ ಸರಳವಾಗಿದೆ; ಇದು ಒಂದೇ ಪ್ರಾಂಪ್ಟ್‌ನಿಂದ ಕೂಡಿದೆ. ನೀವು LLM‌ಗಳ ಬಗ್ಗೆ ಕಲಿಯಲು ಆರಂಭಿಸಿದಾಗ ಬಹುಶಃ ಈ ತಂತ್ರವನ್ನೇ ಬಳಸುತ್ತಿರಬಹುದು. ಒಂದು ಉದಾಹರಣೆ ಇಲ್ಲಿದೆ:

- ಪ್ರಾಂಪ್ಟ್: "ಬೀಜಗಣಿತ ಎಂದರೇನು?"
- ಉತ್ತರ: "ಬೀಜಗಣಿತವು ಗಣಿತದ ಸಂಕೇತಗಳು ಮತ್ತು ಅವುಗಳನ್ನು ನಿರ್ವಹಿಸುವ ನಿಯಮಗಳನ್ನು ಅಧ್ಯಯನ ಮಾಡುವ ಗಣಿತದ ಒಂದು ಶಾಖೆಯಾಗಿದೆ."

### ಫ್ಯೂ-ಶಾಟ್ ಪ್ರಾಂಪ್ಟಿಂಗ್

ಈ ಪ್ರಾಂಪ್ಟಿಂಗ್ ವಿಧಾನವು ವಿನಂತಿಯ ಜೊತೆಗೆ ಕೆಲವು ಉದಾಹರಣೆಗಳನ್ನು ಒದಗಿಸುವ ಮೂಲಕ ಮಾದರಿಗೆ ಸಹಾಯ ಮಾಡುತ್ತದೆ. ಇದು ಕಾರ್ಯ-ನಿರ್ದಿಷ್ಟ ಹೆಚ್ಚುವರಿ ದತ್ತಾಂಶವನ್ನು ಹೊಂದಿರುವ ಒಂದೇ ಪ್ರಾಂಪ್ಟ್‌ನಿಂದ ಕೂಡಿದೆ. ಒಂದು ಉದಾಹರಣೆ ಇಲ್ಲಿದೆ:

- ಪ್ರಾಂಪ್ಟ್: "ಶೇಕ್ಸ್‌ಪಿಯರ್‌ನ ಶೈಲಿಯಲ್ಲಿ ಒಂದು ಕವಿತೆ ಬರೆಯಿರಿ. ಶೇಕ್ಸ್‌ಪಿಯರ್‌ನ ಕೆಲವು ಸಾನೆಟ್‌ಗಳ ಉದಾಹರಣೆಗಳು ಇಲ್ಲಿವೆ.:
  ಸಾನೆಟ್ 18: 'ನಿನ್ನನ್ನು ಬೇಸಿಗೆಯ ದಿನಕ್ಕೆ ಹೋಲಿಸಲೇ? ನೀನು ಅದಕ್ಕಿಂತ ಸುಂದರ, ಹಿತಕರ...'
  ಸಾನೆಟ್ 116: 'ನಿಜವಾದ ಮನಗಳ ವಿವಾಹಕ್ಕೆ ಅಡ್ಡಿಯಾಗಲು ಬಿಡಬೇಡ. ಪ್ರೀತಿ ಪ್ರೀತಿಯಲ್ಲ, ಬದಲಾವಣೆಯಾದಾಗ ಬದಲಾಗುವುದಾದರೆ...'
  ಸಾನೆಟ್ 132: 'ನಿನ್ನ ಕಣ್ಣುಗಳನ್ನು ನಾನು ಪ್ರೀತಿಸುತ್ತೇನೆ; ಅವು ನನ್ನ ಮೇಲೆ ಕರುಣೆ ತೋರಿ, ನಿನ್ನ ಹೃದಯದ ನೋವನ್ನು ತಿರಸ್ಕಾರದಿಂದ ನನಗೆ ತಿಳಿಸುತ್ತವೆ,...'
  ಈಗ, ಚಂದ್ರನ ಸೌಂದರ್ಯದ ಕುರಿತು ಒಂದು ಸಾನೆಟ್ ಬರೆಯಿರಿ."
- ಉತ್ತರ: "ಆಕಾಶದಲಿ ಚಂದ್ರನು ಮೃದುವಾಗಿ ಹೊಳೆಯುವನು, ಬೆಳ್ಳಿಯ ಬೆಳಕಲಿ ಸೌಮ್ಯ ಸೊಬಗನು ಚೆಲ್ಲುವನು,..."

ಉದಾಹರಣೆಗಳು ಬಯಸಿದ ಔಟ್‌ಪುಟ್‌ನ ಸಂದರ್ಭ, ಸ್ವರೂಪ ಅಥವಾ ಶೈಲಿಯನ್ನು LLM‌ಗೆ ಒದಗಿಸುತ್ತವೆ. ಅವು ನಿರ್ದಿಷ್ಟ ಕಾರ್ಯವನ್ನು ಅರ್ಥಮಾಡಿಕೊಂಡು ಹೆಚ್ಚು ನಿಖರವಾದ ಮತ್ತು ಸೂಕ್ತವಾದ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ರಚಿಸಲು ಮಾದರಿಗೆ ಸಹಾಯ ಮಾಡುತ್ತವೆ.

### ಚೈನ್-ಆಫ್-ಥಾಟ್

ಚೈನ್-ಆಫ್-ಥಾಟ್ ಬಹಳ ಆಸಕ್ತಿದಾಯಕ ತಂತ್ರವಾಗಿದೆ, ಏಕೆಂದರೆ ಇದು LLM ಅನ್ನು ಹಂತಗಳ ಸರಣಿಯ ಮೂಲಕ ಕರೆದೊಯ್ಯುವುದನ್ನು ಒಳಗೊಂಡಿದೆ. ಏನನ್ನಾದರೂ ಹೇಗೆ ಮಾಡಬೇಕೆಂದು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವಂತೆ LLM‌ಗೆ ಸೂಚಿಸುವುದು ಇದರ ಉದ್ದೇಶ. ಚೈನ್-ಆಫ್-ಥಾಟ್‌ನೊಂದಿಗೆ ಮತ್ತು ಅದು ಇಲ್ಲದೆ ಇರುವ ಕೆಳಗಿನ ಉದಾಹರಣೆಯನ್ನು ಪರಿಗಣಿಸಿ:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM 5 ಎಂದು ಉತ್ತರಿಸುತ್ತದೆ; ಇದು ತಪ್ಪಾಗಿದೆ. ಲೆಕ್ಕಾಚಾರದ ಪ್ರಕಾರ (5 -3 -2 + 1 = 1), ಸರಿಯಾದ ಉತ್ತರ 1 ಸೇಬು.

ಹಾಗಾದರೆ ಇದನ್ನು ಸರಿಯಾಗಿ ಮಾಡಲು ನಾವು LLM‌ಗೆ ಹೇಗೆ ಕಲಿಸಬಹುದು?

ಚೈನ್-ಆಫ್-ಥಾಟ್ ಪ್ರಯತ್ನಿಸೋಣ. ಚೈನ್-ಆಫ್-ಥಾಟ್ ಅನ್ವಯಿಸುವುದೆಂದರೆ:

1. LLM‌ಗೆ ಇದೇ ರೀತಿಯ ಉದಾಹರಣೆಯನ್ನು ನೀಡಿ.
1. ಲೆಕ್ಕಾಚಾರವನ್ನು ಮತ್ತು ಅದನ್ನು ಸರಿಯಾಗಿ ಹೇಗೆ ಮಾಡಬೇಕೆಂಬುದನ್ನು ತೋರಿಸಿ.
1. ಮೂಲ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಒದಗಿಸಿ.

ಹೀಗೆ ಮಾಡಿ:

- ಪ್ರಾಂಪ್ಟ್: "ಲಿಸಾ ಬಳಿ 7 ಸೇಬುಗಳಿವೆ, 1 ಸೇಬನ್ನು ಎಸೆಯುತ್ತಾಳೆ, 4 ಸೇಬುಗಳನ್ನು ಬಾರ್ಟ್‌ಗೆ ಕೊಡುತ್ತಾಳೆ ಮತ್ತು ಬಾರ್ಟ್ ಒಂದು ಸೇಬನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತಾನೆ:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  ಆಲಿಸ್ ಬಳಿ 5 ಸೇಬುಗಳಿವೆ, 3 ಸೇಬುಗಳನ್ನು ಎಸೆಯುತ್ತಾಳೆ, 2 ಸೇಬುಗಳನ್ನು ಬಾಬ್‌ಗೆ ಕೊಡುತ್ತಾಳೆ ಮತ್ತು ಬಾಬ್ ಒಂದು ಸೇಬನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತಾನೆ. ಆಲಿಸ್ ಬಳಿ ಈಗ ಎಷ್ಟು ಸೇಬುಗಳಿವೆ?"
  ಉತ್ತರ: 1

ಇನ್ನೊಂದು ಉದಾಹರಣೆ, ಒಂದು ಲೆಕ್ಕಾಚಾರ ಮತ್ತು ನಂತರ ಮೂಲ ಪ್ರಾಂಪ್ಟ್ ಸೇರಿಸಿ ನಾವು ಗಮನಾರ್ಹವಾಗಿ ಉದ್ದವಾದ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಹೇಗೆ ಬರೆಯುತ್ತೇವೆ ಮತ್ತು ಸರಿಯಾದ ಉತ್ತರ 1ಕ್ಕೆ ಹೇಗೆ ತಲುಪುತ್ತೇವೆ ಎಂಬುದನ್ನು ಗಮನಿಸಿ.

ಚೈನ್-ಆಫ್-ಥಾಟ್ ಬಹಳ ಶಕ್ತಿಶಾಲಿ ತಂತ್ರ ಎಂಬುದು ನಿಮಗೆ ಕಾಣಿಸುತ್ತದೆ.

### ರಚಿಸಿದ ಜ್ಞಾನ

ಅನೇಕ ಬಾರಿ, ನೀವು ಪ್ರಾಂಪ್ಟ್ ರಚಿಸುವಾಗ ನಿಮ್ಮ ಸ್ವಂತ ಕಂಪನಿಯ ದತ್ತಾಂಶವನ್ನು ಬಳಸಲು ಬಯಸುತ್ತೀರಿ. ಪ್ರಾಂಪ್ಟ್‌ನ ಒಂದು ಭಾಗ ಕಂಪನಿಯಿಂದ ಬರಬೇಕು ಮತ್ತು ಇನ್ನೊಂದು ಭಾಗವು ನೀವು ಆಸಕ್ತಿ ಹೊಂದಿರುವ ನಿಜವಾದ ಪ್ರಾಂಪ್ಟ್ ಆಗಿರಬೇಕು ಎಂದು ನೀವು ಬಯಸುತ್ತೀರಿ.

ಉದಾಹರಣೆಗೆ, ನೀವು ವಿಮಾ ವ್ಯವಹಾರದಲ್ಲಿದ್ದರೆ ನಿಮ್ಮ ಪ್ರಾಂಪ್ಟ್ ಹೀಗಿರಬಹುದು:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

ಮೇಲೆ, ಟೆಂಪ್ಲೇಟ್ ಬಳಸಿ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಹೇಗೆ ರಚಿಸಲಾಗಿದೆ ಎಂಬುದನ್ನು ನೋಡಬಹುದು. ಟೆಂಪ್ಲೇಟ್‌ನಲ್ಲಿ `{{variable}}` ಎಂದು ಸೂಚಿಸಲಾದ ಹಲವಾರು ವೇರಿಯಬಲ್‌ಗಳಿವೆ; ಅವುಗಳನ್ನು ಕಂಪನಿಯ APIಯಿಂದ ಬಂದ ನೈಜ ಮೌಲ್ಯಗಳಿಂದ ಬದಲಿಸಲಾಗುತ್ತದೆ.

ನಿಮ್ಮ ಕಂಪನಿಯ ವಿಷಯದಿಂದ ವೇರಿಯಬಲ್‌ಗಳನ್ನು ಬದಲಿಸಿದ ನಂತರ ಪ್ರಾಂಪ್ಟ್ ಹೇಗಿರಬಹುದು ಎಂಬುದಕ್ಕೆ ಒಂದು ಉದಾಹರಣೆ ಇಲ್ಲಿದೆ:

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

ಈ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು LLM ಮೂಲಕ ಚಲಾಯಿಸಿದರೆ, ಈ ರೀತಿಯ ಪ್ರತಿಕ್ರಿಯೆ ಬರುತ್ತದೆ:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

ಅದು ಜೀವ ವಿಮೆಯನ್ನೂ ಸೂಚಿಸುತ್ತದೆ; ಆದರೆ ಹಾಗೆ ಮಾಡಬಾರದು ಎಂಬುದು ನಿಮಗೆ ಕಾಣಿಸುತ್ತದೆ. ಅನುಮತಿಸಬಹುದಾದುದನ್ನು ಹೆಚ್ಚು ಸ್ಪಷ್ಟವಾಗಿ ತಿಳಿಸುವಂತೆ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಬದಲಿಸುವ ಮೂಲಕ ನಾವು ಅದನ್ನು ಆಪ್ಟಿಮೈಸ್ ಮಾಡಬೇಕೆಂಬುದನ್ನು ಈ ಫಲಿತಾಂಶ ಸೂಚಿಸುತ್ತದೆ. ಕೆಲವು _ಪ್ರಯತ್ನ ಮತ್ತು ತಪ್ಪುಗಳ_ ನಂತರ, ನಾವು ಈ ಪ್ರಾಂಪ್ಟ್‌ಗೆ ತಲುಪುತ್ತೇವೆ:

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

_ಪ್ರಕಾರ_ ಮತ್ತು _ವೆಚ್ಚ_ ಸೇರಿಸುವುದರಿಂದ ಹಾಗೂ _ನಿರ್ಬಂಧಿಸು_ ಎಂಬ ಕೀವರ್ಡ್ ಬಳಸುವುದರಿಂದ ನಾವು ಬಯಸುವುದನ್ನು LLM ಅರ್ಥಮಾಡಿಕೊಳ್ಳಲು ಹೇಗೆ ಸಹಾಯವಾಗುತ್ತದೆ ಎಂಬುದನ್ನು ಗಮನಿಸಿ.

ಈಗ ನಮಗೆ ಈ ಕೆಳಗಿನ ಪ್ರತಿಕ್ರಿಯೆ ಸಿಗುತ್ತದೆ:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

ಈ ಉದಾಹರಣೆಯ ಉದ್ದೇಶ, _ರಚಿಸಿದ ಜ್ಞಾನ_ದಂತಹ ಮೂಲಭೂತ ತಂತ್ರವನ್ನು ಬಳಸುತ್ತಿದ್ದರೂ, ಬಯಸಿದ ಫಲಿತಾಂಶ ಪಡೆಯಲು ಹೆಚ್ಚಿನ ಸಂದರ್ಭಗಳಲ್ಲಿ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಆಪ್ಟಿಮೈಸ್ ಮಾಡಬೇಕಾಗುತ್ತದೆ ಎಂಬುದನ್ನು ತೋರಿಸುವುದಾಗಿತ್ತು.

### ಕಡಿಮೆಯಿಂದ ಹೆಚ್ಚಿಗೆ

ಕಡಿಮೆಯಿಂದ ಹೆಚ್ಚಿಗೆ ಪ್ರಾಂಪ್ಟಿಂಗ್‌ನ ಉದ್ದೇಶ ದೊಡ್ಡ ಸಮಸ್ಯೆಯನ್ನು ಉಪಸಮಸ್ಯೆಗಳಾಗಿ ವಿಭಜಿಸುವುದು. ಆ ಮೂಲಕ, ದೊಡ್ಡ ಸಮಸ್ಯೆಯನ್ನು ಹೇಗೆ "ಗೆಲ್ಲಬೇಕು" ಎಂದು LLM‌ಗೆ ಮಾರ್ಗದರ್ಶನ ನೀಡಲು ನೀವು ಸಹಾಯ ಮಾಡುತ್ತೀರಿ. ಉದಾಹರಣೆಗೆ, ದತ್ತಾಂಶ ವಿಜ್ಞಾನದಲ್ಲಿ ನೀವು LLM‌ಗೆ ಸಮಸ್ಯೆಯನ್ನು ಹೀಗೆ ವಿಭಜಿಸಲು ಕೇಳಬಹುದು:

> ಪ್ರಾಂಪ್ಟ್: 5 ಹಂತಗಳಲ್ಲಿ ದತ್ತಾಂಶ ವಿಜ್ಞಾನವನ್ನು ಹೇಗೆ ನಿರ್ವಹಿಸಬೇಕು?

ನಿಮ್ಮ AI ಸಹಾಯಕ ಹೀಗೆ ಉತ್ತರಿಸುತ್ತದೆ:

1. ದತ್ತಾಂಶ ಸಂಗ್ರಹಿಸಿ
1. ದತ್ತಾಂಶವನ್ನು ಸ್ವಚ್ಛಗೊಳಿಸಿ
1. ದತ್ತಾಂಶವನ್ನು ವಿಶ್ಲೇಷಿಸಿ
1. ದತ್ತಾಂಶವನ್ನು ಚಾರ್ಟ್‌ನಲ್ಲಿ ತೋರಿಸಿ
1. ದತ್ತಾಂಶವನ್ನು ಪ್ರಸ್ತುತಪಡಿಸಿ

### ಸ್ವಯಂ-ಪರಿಷ್ಕರಣೆ, ಫಲಿತಾಂಶಗಳನ್ನು ವಿಮರ್ಶಿಸಿ

ಜನರೇಟಿವ್ AIಗಳು ಮತ್ತು LLM‌ಗಳ ಔಟ್‌ಪುಟ್ ಅನ್ನು ನಂಬಲು ಸಾಧ್ಯವಿಲ್ಲ. ನೀವು ಅದನ್ನು ಪರಿಶೀಲಿಸಬೇಕು. ಕೊನೆಗೂ, LLM ನಿಮಗೆ ಹೇಳುವ ಮುಂದಿನ ಅತಿ ಹೆಚ್ಚು ಸಂಭವನೀಯ ವಿಷಯವನ್ನಷ್ಟೇ ನೀಡುತ್ತದೆ; ಅದು ಸರಿಯೇ ಎಂದು ಹೇಳುವುದಿಲ್ಲ. ಆದ್ದರಿಂದ, LLM ತನ್ನನ್ನೇ ವಿಮರ್ಶಿಸುವಂತೆ ಕೇಳುವುದು ಒಳ್ಳೆಯ ಆಲೋಚನೆ. ಇದರಿಂದ ನಾವು ಸ್ವಯಂ-ಪರಿಷ್ಕರಣೆ ತಂತ್ರಕ್ಕೆ ಬರುತ್ತೇವೆ.

ಇದು ಹೀಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ; ನೀವು ಈ ಕೆಳಗಿನ ಹಂತಗಳನ್ನು ಅನುಸರಿಸುತ್ತೀರಿ:

1. ಸಮಸ್ಯೆಯನ್ನು ಪರಿಹರಿಸುವಂತೆ LLM‌ಗೆ ಕೇಳುವ ಪ್ರಾರಂಭಿಕ ಪ್ರಾಂಪ್ಟ್
1. LLM ಉತ್ತರಿಸುತ್ತದೆ
1. ನೀವು ಉತ್ತರವನ್ನು ವಿಮರ್ಶಿಸಿ, ಸುಧಾರಿಸುವಂತೆ AIಗೆ ಕೇಳುತ್ತೀರಿ
1. LLM ಮತ್ತೆ ಉತ್ತರಿಸುತ್ತದೆ; ಈ ಬಾರಿ ವಿಮರ್ಶೆಯನ್ನು ಪರಿಗಣಿಸಿ, ತಾನು ಕಂಡುಕೊಂಡ ಪರಿಹಾರಗಳನ್ನು ಸೂಚಿಸುತ್ತದೆ

ನೀವು ಬಯಸಿದಷ್ಟು ಬಾರಿ ಈ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಪುನರಾವರ್ತಿಸಬಹುದು.

ಈ ತಂತ್ರವನ್ನು ಬಳಸುವ ಒಂದು ಉದಾಹರಣೆ ಇಲ್ಲಿದೆ:

> ಪ್ರಾಂಪ್ಟ್: "products ಮತ್ತು customers ಮಾರ್ಗಗಳನ್ನು ಹೊಂದಿರುವ Python Web API ರಚಿಸಿ"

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

> ಪ್ರಾಂಪ್ಟ್: ಮೇಲಿನ ಕೋಡ್‌ನಲ್ಲಿ 3 ಸುಧಾರಣೆಗಳನ್ನು ಸೂಚಿಸಿ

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

ಮೊದಲ ಉತ್ತರವನ್ನು ವಿಮರ್ಶಿಸಿದ ಕಾರಣ, ಮೇಲಿನ AI ಪ್ರತಿಕ್ರಿಯೆಯು ಮೊದಲು ಸೂಚಿಸಿದ ಕೋಡ್ ಅನ್ನು ಹೇಗೆ ಸುಧಾರಿಸುತ್ತದೆ ಎಂಬುದು ನಿಮಗೆ ಕಾಣಿಸುತ್ತದೆ.

### ಮಾಯೂಟಿಕ್ ಪ್ರಾಂಪ್ಟಿಂಗ್

ಮಾಯೂಟಿಕ್ ಪ್ರಾಂಪ್ಟಿಂಗ್ ಸ್ವಯಂ-ಪರಿಷ್ಕರಣೆಗೆ ಹೋಲುವ ತಂತ್ರ; ಆದರೆ ಇದು LLM‌ಗೆ ತನ್ನ ಉತ್ತರವನ್ನು ವಿವರಿಸುವಂತೆ ಕೇಳುವುದರ ಮೇಲೆ ಹೆಚ್ಚು ಗಮನಹರಿಸುತ್ತದೆ. LLM‌ನ ಔಟ್‌ಪುಟ್‌ನಲ್ಲಿನ ಅಸಂಗತತೆಗಳನ್ನು ಕಡಿಮೆ ಮಾಡಿ, ಅದು ಸರಿಯಾದ ಉತ್ತರಕ್ಕೆ ತಲುಪುವುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳುವುದು ಇದರ ಗುರಿ. ಅನುಸರಿಸಬೇಕಾದ ಕಾರ್ಯವಿಧಾನ ಹೀಗಿದೆ:

1. ಪ್ರಶ್ನೆಗೆ ಉತ್ತರಿಸುವಂತೆ LLM‌ಗೆ ಕೇಳಿ
1. ಉತ್ತರದ ಪ್ರತಿಯೊಂದು ಭಾಗವನ್ನೂ ಹೆಚ್ಚು ವಿವರವಾಗಿ ವಿವರಿಸುವಂತೆ LLM‌ಗೆ ಕೇಳಿ.
1. ಅಸಂಗತತೆಗಳಿದ್ದರೆ, ಅಸಂಗತವಾಗಿರುವ ಭಾಗಗಳನ್ನು ತಿರಸ್ಕರಿಸಿ.

ಎಲ್ಲ ಭಾಗಗಳನ್ನೂ ಪರಿಶೀಲಿಸಿ ಉತ್ತರದಿಂದ ತೃಪ್ತರಾಗುವವರೆಗೆ 2 ಮತ್ತು 3ನೇ ಹಂತಗಳನ್ನು ಪುನರಾವರ್ತಿಸಿ.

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

ಅದು 5 ಹಂತಗಳನ್ನು ಗುರುತಿಸಿದೆ; ಆದರೆ ಇದು ಸರಿಯೇ ಎಂದು ನಾವು ನಿರ್ಧರಿಸಬಹುದೇ? ಪ್ರತಿಯೊಂದು ಹಂತವನ್ನೂ ವಿವರಿಸುವಂತೆ LLM‌ಗೆ ಕೇಳೋಣ:

> ಪ್ರಾಂಪ್ಟ್: ಮೊದಲ ಹಂತವನ್ನು ಹೆಚ್ಚು ವಿವರವಾಗಿ ವಿವರಿಸಿ; ಸಾಂಕ್ರಾಮಿಕ ರೋಗದ ಸಂದರ್ಭದಲ್ಲಿ ಅಪಾಯಗಳು ಯಾವುವು ಎಂಬುದನ್ನು ವಿವರವಾಗಿ ತಿಳಿಸಿ.

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

ಈ ಹಂತದಲ್ಲಿ, LLM ಸರಿಯಾಗಿದೆ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಲು ನಾವು ಮೊದಲ ಅಪಾಯವನ್ನು ಹೆಚ್ಚು ವಿವರವಾಗಿ ವಿವರಿಸುವಂತೆ ಕೇಳುತ್ತೇವೆ; ಅದು ಮೇಲಿನ ಉತ್ತರದೊಂದಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ ಎಂದು ಆಶಿಸುತ್ತೇವೆ:

> ಪ್ರಾಂಪ್ಟ್: ಒಂದು ಸಾಂಕ್ರಾಮಿಕ ರೋಗದಲ್ಲಿ ಅತಿ ದೊಡ್ಡ ಅಪಾಯ ಯಾವುದು ಮತ್ತು ಏಕೆ?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> ಸಾಂಕ್ರಾಮಿಕ ರೋಗದಲ್ಲಿ ಅತಿ ದೊಡ್ಡ ಎರಡು ಅಪಾಯಗಳು ಯಾವುವು?

```text
The two biggest risks are loss of life and loss of business.
```

ಈ ಹಂತದಲ್ಲಿ, LLM‌ನ ಉತ್ತರ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ ಮತ್ತು "ಜೀವನ" ಹಾಗೂ "ವ್ಯಾಪಾರ" ಇವೆರಡನ್ನೂ ಅತಿ ದೊಡ್ಡ ಅಪಾಯಗಳೆಂದು ಉಲ್ಲೇಖಿಸುತ್ತದೆ. ಈಗ ನಾವು ಮುಂದಿನ ಹಂತಕ್ಕೆ ಮುಂದುವರಿಯಬಹುದು ಮತ್ತು ಸಾಕಷ್ಟು ವಿಶ್ವಾಸ ಹೊಂದಬಹುದು. ಆದರೂ, ನಾವು LLM ಅನ್ನು ಕುರುಡಾಗಿ ನಂಬಬಾರದು; ಔಟ್‌ಪುಟ್ ಅನ್ನು ಯಾವಾಗಲೂ ಪರಿಶೀಲಿಸಬೇಕು.

## ನಿಮ್ಮ ಔಟ್‌ಪುಟ್‌ನಲ್ಲಿ ವ್ಯತ್ಯಾಸ ತನ್ನಿ

LLM‌ಗಳು ಸ್ವಭಾವತಃ ನಿರ್ಧಾರಾತ್ಮಕವಲ್ಲ; ಅಂದರೆ ಒಂದೇ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಪ್ರತಿ ಬಾರಿ ಚಲಾಯಿಸಿದಾಗ ವಿಭಿನ್ನ ಫಲಿತಾಂಶಗಳು ಸಿಗುತ್ತವೆ. ಉದಾಹರಣೆಗೆ, ಈ ಕೆಳಗಿನ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಪ್ರಯತ್ನಿಸಿ:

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

> ಹಾಗಾದರೆ, ವಿಭಿನ್ನ ಔಟ್‌ಪುಟ್ ಸಮಸ್ಯೆಯೇ?

ನೀವು ಏನು ಮಾಡಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದೀರಿ ಎಂಬುದರ ಮೇಲೆ ಇದು ಅವಲಂಬಿತವಾಗಿದೆ. ನಿರ್ದಿಷ್ಟ ಪ್ರತಿಕ್ರಿಯೆ ಬೇಕಿದ್ದರೆ, ಅದು ಸಮಸ್ಯೆ. "ಭೂಗೋಳಶಾಸ್ತ್ರದ ಕುರಿತು ಯಾವುದೇ 3 ಪ್ರಶ್ನೆಗಳನ್ನು ರಚಿಸಿ" ಎಂಬಂತಹ ವಿಭಿನ್ನ ಔಟ್‌ಪುಟ್ ನಿಮಗೆ ಸರಿಹೊಂದಿದರೆ, ಅದು ಸಮಸ್ಯೆಯಲ್ಲ.

### ನಿಮ್ಮ ಔಟ್‌ಪುಟ್‌ನಲ್ಲಿ ವ್ಯತ್ಯಾಸ ತರಲು temperature ಬಳಸುವುದು

ಸರಿ, ಔಟ್‌ಪುಟ್ ಹೆಚ್ಚು ಊಹಿಸಬಹುದಾದಂತೆ, ಅಂದರೆ ಹೆಚ್ಚು ನಿರ್ಧಾರಾತ್ಮಕವಾಗಿರುವಂತೆ ಮಿತಿಗೊಳಿಸಬೇಕೆಂದು ನಾವು ನಿರ್ಧರಿಸಿದ್ದೇವೆ. ಅದನ್ನು ಹೇಗೆ ಮಾಡುವುದು?

Temperature ಮೌಲ್ಯವು 0 ಮತ್ತು 1ರ ನಡುವೆ ಇರುತ್ತದೆ; ಇಲ್ಲಿ 0 ಅತ್ಯಂತ ನಿರ್ಧಾರಾತ್ಮಕ ಮತ್ತು 1 ಅತ್ಯಂತ ವಿಭಿನ್ನ ಫಲಿತಾಂಶ ನೀಡುತ್ತದೆ. ಡೀಫಾಲ್ಟ್ ಮೌಲ್ಯ 0.7. temperature ಅನ್ನು 0.1ಕ್ಕೆ ಹೊಂದಿಸಿ, ಒಂದೇ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಎರಡು ಬಾರಿ ಚಲಾಯಿಸಿದಾಗ ಏನಾಗುತ್ತದೆ ಎಂದು ನೋಡೋಣ:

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

ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸಿದರೆ ನಮಗೆ ಈ ಫಲಿತಾಂಶ ಸಿಗುತ್ತದೆ:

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

ಈ ಎರಡು ಔಟ್‌ಪುಟ್‌ಗಳ ನಡುವೆ ಅಲ್ಪ ವ್ಯತ್ಯಾಸವಷ್ಟೇ ಇದೆ. ಈ ಬಾರಿ ವಿರುದ್ಧವಾಗಿ ಮಾಡಿ, temperature ಅನ್ನು 0.9ಕ್ಕೆ ಹೊಂದಿಸೋಣ:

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

ಮತ್ತು temperature ಮೌಲ್ಯ 0.9 ಆಗಿರುವ ಎರಡನೇ ಪ್ರಯತ್ನ:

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

ಫಲಿತಾಂಶಗಳು ಇದಕ್ಕಿಂತ ಹೆಚ್ಚು ವಿಭಿನ್ನವಾಗಿರಲು ಸಾಧ್ಯವಿಲ್ಲ ಎಂಬುದು ನಿಮಗೆ ಕಾಣಿಸುತ್ತದೆ.

> ಗಮನಿಸಿ, ಔಟ್‌ಪುಟ್‌ನಲ್ಲಿ ವ್ಯತ್ಯಾಸ ತರಲು ನೀವು ಬದಲಾಯಿಸಬಹುದಾದ top-k, top-p, repetition penalty, length penalty ಮತ್ತು diversity penalty ಮುಂತಾದ ಇತರ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳೂ ಇವೆ; ಆದರೆ ಅವು ಈ ಪಠ್ಯಕ್ರಮದ ವ್ಯಾಪ್ತಿಗೆ ಹೊರತಾಗಿವೆ.

## ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು

ನಿಮಗೆ ಬೇಕಾದುದನ್ನು ಪಡೆಯಲು ಪ್ರಯತ್ನಿಸಲು ನೀವು ಅನೇಕ ಅಭ್ಯಾಸಗಳನ್ನು ಅನ್ವಯಿಸಬಹುದು. ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಹೆಚ್ಚು ಹೆಚ್ಚು ಬಳಸುತ್ತಾ ಹೋದಂತೆ, ನಿಮ್ಮದೇ ಆದ ಶೈಲಿಯನ್ನು ಕಂಡುಕೊಳ್ಳುವಿರಿ.

ನಾವು ಚರ್ಚಿಸಿದ ತಂತ್ರಗಳ ಜೊತೆಗೆ, LLM ಗೆ ಪ್ರಾಂಪ್ಟ್ ನೀಡುವಾಗ ಪರಿಗಣಿಸಬೇಕಾದ ಕೆಲವು ಉತ್ತಮ ಅಭ್ಯಾಸಗಳಿವೆ.

ಪರಿಗಣಿಸಬೇಕಾದ ಕೆಲವು ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು ಇಲ್ಲಿವೆ:

- **ಸಂದರ್ಭವನ್ನು ನಿರ್ದಿಷ್ಟಪಡಿಸಿ**. ಸಂದರ್ಭ ಮುಖ್ಯ; ಕ್ಷೇತ್ರ, ವಿಷಯ ಇತ್ಯಾದಿಗಳನ್ನು ನೀವು ಎಷ್ಟು ಹೆಚ್ಚು ನಿರ್ದಿಷ್ಟಪಡಿಸುತ್ತೀರೋ ಅಷ್ಟು ಉತ್ತಮ.
- ಔಟ್‌ಪುಟ್ ಅನ್ನು ಮಿತಿಗೊಳಿಸಿ. ನಿಮಗೆ ನಿರ್ದಿಷ್ಟ ಸಂಖ್ಯೆಯ ಐಟಂಗಳು ಅಥವಾ ನಿರ್ದಿಷ್ಟ ಉದ್ದ ಬೇಕಿದ್ದರೆ, ಅದನ್ನು ನಿರ್ದಿಷ್ಟಪಡಿಸಿ.
- **ಏನು ಮತ್ತು ಹೇಗೆ ಎಂಬುದನ್ನು ಎರಡನ್ನೂ ನಿರ್ದಿಷ್ಟಪಡಿಸಿ**. ನಿಮಗೆ ಏನು ಬೇಕು ಮತ್ತು ಅದು ಹೇಗಿರಬೇಕು ಎಂಬುದನ್ನೂ ತಿಳಿಸಲು ಮರೆಯದಿರಿ. ಉದಾಹರಣೆಗೆ, "products ಮತ್ತು customers ಮಾರ್ಗಗಳನ್ನು ಹೊಂದಿರುವ Python Web API ರಚಿಸಿ, ಅದನ್ನು 3 ಫೈಲ್‌ಗಳಾಗಿ ವಿಭಜಿಸಿ".
- **ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ಬಳಸಿ**. ನಿಮ್ಮ ಕಂಪನಿಯ ಡೇಟಾದಿಂದ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಸಮೃದ್ಧಗೊಳಿಸಲು ನೀವು ಆಗಾಗ ಬಯಸಬಹುದು. ಇದಕ್ಕಾಗಿ ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ಬಳಸಿ. ಟೆಂಪ್ಲೇಟ್‌ಗಳಲ್ಲಿ ನೈಜ ಡೇಟಾದಿಂದ ಬದಲಾಯಿಸಬಹುದಾದ ವೇರಿಯೇಬಲ್‌ಗಳು ಇರಬಹುದು.
- **ಸರಿಯಾಗಿ ಕಾಗುಣಿತ ಬರೆಯಿರಿ**. LLM ಗಳು ನಿಮಗೆ ಸರಿಯಾದ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ನೀಡಬಹುದು, ಆದರೆ ನೀವು ಸರಿಯಾಗಿ ಕಾಗುಣಿತ ಬರೆದರೆ, ಇನ್ನೂ ಉತ್ತಮ ಪ್ರತಿಕ್ರಿಯೆ ಪಡೆಯುವಿರಿ.

## ನಿಯೋಜನೆ

ರೆಪೊಸಿಟರಿಯ ಮೂಲ ಡೈರೆಕ್ಟರಿಯಿಂದ, Flask ನಿಯೋಜನೆ ಮತ್ತು ಉಲ್ಲೇಖ ಪರಿಹಾರಕ್ಕೆ ಬೇಕಾದ ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

ರೆಪೊಸಿಟರಿಯ ಮೂಲ ಡೈರೆಕ್ಟರಿಯಿಂದ ಸ್ಟಾರ್ಟರ್ ಅನ್ನು ರನ್ ಮಾಡಿ.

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

GitHub Copilot ಅಥವಾ ChatGPT ಯಂತಹ AI ಸಹಾಯಕವನ್ನು ಬಳಸಿ, ಕೋಡ್ ಅನ್ನು ಸುಧಾರಿಸಲು "self-refine" ತಂತ್ರವನ್ನು ಅನ್ವಯಿಸಿ.

## ಪರಿಹಾರ

ಕೋಡ್‌ಗೆ ಸೂಕ್ತವಾದ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಸೇರಿಸುವ ಮೂಲಕ ನಿಯೋಜನೆಯನ್ನು ಪರಿಹರಿಸಲು ಪ್ರಯತ್ನಿಸಿ.

> [!TIP]
> ಅದನ್ನು ಸುಧಾರಿಸಲು ಕೇಳುವ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ರೂಪಿಸಿ; ಎಷ್ಟು ಸುಧಾರಣೆಗಳನ್ನು ಮಾಡಬೇಕೆಂಬುದನ್ನು ಮಿತಿಗೊಳಿಸುವುದು ಒಳ್ಳೆಯದು. ವಾಸ್ತುಶಿಲ್ಪ, ಕಾರ್ಯಕ್ಷಮತೆ, ಭದ್ರತೆ ಇತ್ಯಾದಿಗಳಂತಹ ನಿರ್ದಿಷ್ಟ ರೀತಿಯಲ್ಲಿ ಸುಧಾರಿಸಲು ಸಹ ನೀವು ಕೇಳಬಹುದು.

[ಪರಿಹಾರ](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

ಸ್ಟಾರ್ಟರ್ ಸರ್ವರ್ ಅನ್ನು ನಿಲ್ಲಿಸಿದ ನಂತರ, ಅದೇ Python ಪರಿಸರವನ್ನು ಬಳಸಿಕೊಂಡು ಪರಿಹಾರವನ್ನು ರನ್ ಮಾಡಿ.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## ಜ್ಞಾನ ಪರೀಕ್ಷೆ

ಚೈನ್-ಆಫ್-ಥಾಟ್ ಪ್ರಾಂಪ್ಟಿಂಗ್ ಅನ್ನು ನಾನು ಏಕೆ ಬಳಸಬೇಕು? 1 ಸರಿಯಾದ ಉತ್ತರ ಮತ್ತು 2 ತಪ್ಪಾದ ಉತ್ತರಗಳನ್ನು ತೋರಿಸಿ.

1. ಸಮಸ್ಯೆಯನ್ನು ಹೇಗೆ ಪರಿಹರಿಸಬೇಕೆಂದು LLM ಗೆ ಕಲಿಸಲು.
1. B, ಕೋಡ್‌ನಲ್ಲಿನ ದೋಷಗಳನ್ನು ಕಂಡುಹಿಡಿಯಲು LLM ಗೆ ಕಲಿಸಲು.
1. C, ವಿಭಿನ್ನ ಪರಿಹಾರಗಳನ್ನು ರೂಪಿಸುವಂತೆ LLM ಗೆ ಸೂಚಿಸಲು.

A: 1, ಏಕೆಂದರೆ ಚೈನ್-ಆಫ್-ಥಾಟ್ ಎನ್ನುವುದು ಹಂತಗಳ ಸರಣಿಯನ್ನು ಒದಗಿಸುವ ಮೂಲಕ, ಹಾಗೆಯೇ ಅದೇ ರೀತಿಯ ಸಮಸ್ಯೆಗಳು ಮತ್ತು ಅವುಗಳನ್ನು ಹೇಗೆ ಪರಿಹರಿಸಲಾಯಿತು ಎಂಬುದನ್ನು ತೋರಿಸುವ ಮೂಲಕ, ಸಮಸ್ಯೆಯನ್ನು ಹೇಗೆ ಪರಿಹರಿಸಬೇಕೆಂದು LLM ಗೆ ತೋರಿಸುವುದಾಗಿದೆ.

## 🚀 ಸವಾಲು

ನೀವು ನಿಯೋಜನೆಯಲ್ಲಿ self-refine ತಂತ್ರವನ್ನು ಬಳಸಿದ್ದೀರಿ. ನೀವು ನಿರ್ಮಿಸಿದ ಯಾವುದೇ ಪ್ರೋಗ್ರಾಂ ಅನ್ನು ತೆಗೆದುಕೊಂಡು, ಅದಕ್ಕೆ ಯಾವ ಸುಧಾರಣೆಗಳನ್ನು ಅನ್ವಯಿಸಲು ಬಯಸುತ್ತೀರಿ ಎಂಬುದನ್ನು ಪರಿಗಣಿಸಿ. ಈಗ ಪ್ರಸ್ತಾಪಿಸಿದ ಬದಲಾವಣೆಗಳನ್ನು ಅನ್ವಯಿಸಲು self-refine ತಂತ್ರವನ್ನು ಬಳಸಿ. ಫಲಿತಾಂಶದ ಬಗ್ಗೆ ನಿಮ್ಮ ಅಭಿಪ್ರಾಯವೇನು—ಉತ್ತಮವಾಯಿತೇ ಅಥವಾ ಕೆಟ್ಟದಾಯಿತೇ?

## ಉತ್ತಮ ಕೆಲಸ! ನಿಮ್ಮ ಕಲಿಕೆಯನ್ನು ಮುಂದುವರಿಸಿ

ಈ ಪಾಠವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನಿಮ್ಮ ಜನರೇಟಿವ್ AI ಜ್ಞಾನವನ್ನು ಇನ್ನಷ್ಟು ಹೆಚ್ಚಿಸಿಕೊಳ್ಳಲು ನಮ್ಮ [ಜನರೇಟಿವ್ AI ಕಲಿಕಾ ಸಂಗ್ರಹವನ್ನು](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ನೋಡಿ!

ಪಾಠ 6 ಕ್ಕೆ ತೆರಳಿ; ಅಲ್ಲಿ [ಪಠ್ಯ ಉತ್ಪಾದನೆ ಆ್ಯಪ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವ](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst) ಮೂಲಕ ಪ್ರಾಂಪ್ಟ್ ಎಂಜಿನಿಯರಿಂಗ್ ಕುರಿತು ನಮ್ಮ ಜ್ಞಾನವನ್ನು ಅನ್ವಯಿಸೋಣ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->