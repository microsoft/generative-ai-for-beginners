# כלי עבודה למאגר

## ייצוא תוכנית הלימודים ל-PDF

יש להשתמש ב-Node.js 22 ואילך. משורש המאגר, הריצו:

```shell
npm ci
npm run pdf:install
npm run convert
```

ב-Linux, ייתכן ש-Playwright ידרוש גם תלויות מערכת של הדפדפן. התקינו אותן
באמצעות `npx playwright install --with-deps chromium`.

הממיר קורא את קישורי פרקי ה-Markdown מתוך `docs/_sidebar.md`, לפי הסדר,
וכותב אל `pdf/readme.pdf`. ערכו את `docsifytopdf.js` כדי לשנות את קובצי התוכן,
נתיב הפלט, שולי ההדפסה או מצב המדיה. תמונות פרקים יחסיות נפתרות ביחס
לספריות המקוריות שלהן. קובץ HTML זמני מוסר תמיד, גם במקרה של כישלון.

הייצוא משתמש ב-Markdown-it וב-Chromium של Playwright במקום בשרשרת הכלים
docsify-to-pdf שהוצאה משימוש. JavaScript במסמך המרונדר מושבת.

## תלויות שיעורי TypeScript

אפליקציות שיעורי TypeScript דורשות Node.js 20 או 22 ואילך. הן עוקפות באופן זמני
רק את תלות minimatch של nodemon לגרסה 11, מכיוון ש-nodemon 3.1.14
עדיין מבקש גרסה 10. יש להשאיר כל עותק נעול של minimatch בגרסה 11.0.10 או
ואילך, כולל התלות הטרנזיטיבית של glob, שעליה עקיפת nodemon אינה משפיעה.
גרסאות 11.0.6 עד 11.0.9 מושפעות מ־
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
יש להסיר את העקיפה כאשר nodemon יתמוך בגרסה מתוקנת של minimatch במעלה הזרם.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->