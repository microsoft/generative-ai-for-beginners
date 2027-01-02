# כלי עבודה למאגר

## ייצוא תוכנית הלימודים ל-PDF

השתמשו ב-Node.js 22 ומעלה. משורש המאגר, הריצו:

```shell
npm ci
npm run pdf:install
npm run convert
```

ב-Linux, ייתכן שגם Playwright ידרוש תלות מערכת של הדפדפן. התקינו אותן
באמצעות `npx playwright install --with-deps chromium`.

הממיר קורא את קישורי הפרקים ב-Markdown שב `docs/_sidebar.md`, לפי הסדר,
וכותב אל `pdf/readme.pdf`. ערכו את `docsifytopdf.js` כדי לשנות את קובצי התוכן,
נתיב הפלט, שולי ההדפסה או מצב המדיה. תמונות פרקים יחסיות נפתרות ביחס לתיקיות
המקוריות שלהן. קובץ HTML זמני נמחק תמיד, גם במקרה של כישלון.

הייצוא משתמש ב-Markdown-it וב-Chromium של Playwright במקום בשרשרת הכלים שהוצאה משימוש,
docsify-to-pdf. JavaScript במסמך המרונדר מושבת.

## תלויות של שיעורי TypeScript

אפליקציות שיעורי TypeScript דורשות Node.js 20 או 22 ומעלה. הן עוקפות באופן זמני
רק את התלות minimatch של nodemon ומצמידות אותה לגרסה 11, משום ש-nodemon 3.1.14
עדיין מבקש את גרסה 10. יש להשאיר כל עותק נעול של minimatch בגרסה 11.0.10 או
גרסה מאוחרת יותר, לרבות התלות הטרנזיטיבית של glob, שעליה עקיפת nodemon אינה חלה. הגרסאות
11.0.6 עד 11.0.9 מושפעות מהודעת האבטחה
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
הסירו את העקיפה כאשר nodemon יתמוך בגרסה מתוקנת של minimatch במעלה הזרם.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->