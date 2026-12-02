# Corpus QA review packet

Snapshot: `personal-reviewed-v2-2026-11-27`. Cases: 35.

Edit `samples.json` review fields, then run `python3 scripts/qa_packet.py --render`.

Use pending / pass / fail / uncertain; boundaries can also be not_applicable. Record your name, date, notes, and suggested correction. All cases start pending. The corpus status reviewed is a prior pipeline label, not your QA approval.

Compare text and references with the exact named edition. Sefaria links are navigation aids; select the edition shown below, since the default website edition may differ. For Bavli, check the numbered PDF heading and the next heading. End positions are exclusive. Full text is included below; adjacent edge segments help detect shifted divisions. This sample is not a certification of all corpus boundaries.

## QA-001 — Kiddushin — unit 1

Selection: opening

Edition: Wikisource Talmud Bavli

Record: `bavli.b541fcbfe8159c585355`

Reference: קידושין 2a:1–קידושין 3a:3 — [Open source](https://www.sefaria.org/Kiddushin_2a:1)

JSONL line: 1 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/bavli-kiddushin-wikisource-talmud-bavli-da4c368723.jsonl`

Sugya: סוגיא :1האשה נקנית בשלש דרכים ,וקונה את עצמה בשתי דרכים (ב ע"א – ג ע"א) (`sugya-0001`)

[Menachmiyot PDF](https://assets.talmudyerushalmi.com/documents/research/bavli_qiddushin.pdf)

Start: `{'offset': 0, 'ref': 'Kiddushin 2a:1'}`; exclusive end: `{'offset': 0, 'ref': 'Kiddushin 3a:4'}`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "pending", "overall": "pass", "reviewer": "corpus owner", "reviewed_at": "2026-11-30", "notes": "User reviewed QA-001 through QA-005 and reported that they look good. Individual checklist criteria were not separately scored.", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**קידושין 2a:1**

<div dir="rtl">מתני׳ האשה נקנית בשלוש דרכים וקונה את עצמה בשתי דרכים נקנית בכסף בשטר ובביאה בכסף בית שמאי אומרים בדינר ובשווה דינר ובית הלל אומרים בפרוטה ובשווה פרוטה וכמה היא פרוטה אחד משמונה באיסר האיטלקי</div>

**קידושין 2a:2**

<div dir="rtl">וקונה את עצמה בגט ובמיתת הבעל היבמה נקנית בביאה וקונה את עצמה בחליצה ובמיתת היבם</div>

**קידושין 2a:3**

<div dir="rtl">גמ׳ האשה נקנית מאי שנא הכא דתני האשה נקנית ומ&quot;ש התם דתני האיש מקדש משום דקא בעי למתני כסף</div>

**קידושין 2a:4**

<div dir="rtl">וכסף מנא לן גמר קיחה קיחה משדה עפרון כתיב הכא (דברים כב,יג) כי יקח איש אשה וכתיב התם (בראשית כג,יג) נתתי כסף השדה קח ממני</div>

**קידושין 2a:5**

<div dir="rtl">וקיחה איקרי קניין דכתיב השדה אשר קנה אברהם</div>

**קידושין 2b:1**

<div dir="rtl">אי נמי שדות בכסף יקנו (ירמיה לב,מד) תני האישה נקנית</div>

**קידושין 2b:2**

<div dir="rtl">וניתני התם האיש קונה מעיקרא תני לישנא דאורייתא ולבסוף תני לישנא דרבנן ומאי לישנא דרבנן דאסר לה אכולי עלמא כהקדש</div>

**קידושין 2b:3**

<div dir="rtl">וניתני הכא האיש קונה משום דקא בעי למיתנא סיפא וקונה את עצמה בדידה תנא נמי רישא בדידה</div>

**קידושין 2b:4**

<div dir="rtl">וניתני האיש קונה ומקנה משום דאיכא מיתת הבעל דלאו איהו קא מקני מן שמיא הוא דמקני לה</div>

**קידושין 2b:5**

<div dir="rtl">ואי בעית אימא אי תנא קונה ה&quot;א אפילו בעל כרחה תנא האשה נקנית דמדעתה אין שלא מדעתה לא</div>

**קידושין 2b:6**

<div dir="rtl">ומאי איריא דתני שלוש ליתני שלושה משום דקא בעי למיתני דרך ודרך לשון נקבה הוא דכתיב והדעת להם את הדרך ילכו בה (שמות יח,כ)</div>

**קידושין 2b:7**

<div dir="rtl">ואלא הא דתניא בשבעה דרכים בודקין את הזב ניתני שבע משום דקא בעי למיתני דרך ואשכחן דרך דאיקרי לשון זכר דכתיב בדרך אחד יצאו אליך ובשבעה דרכים ינוסו לפניך (דברים כח,ז) אי הכי קשו קראי אהדדי וקשיא נמי מתני&#x27; אהדדי</div>

**קידושין 2b:8**

<div dir="rtl">קראי אהדדי לא קשיין הכא דבתורה קאי ותורה איקרי לשון נקבה דכתיב תורת ה&#x27; תמימה משיבת נפש (תהילים יט,ח) כתב לה בלשון נקבה התם דבמלחמה קאי דדרכו של איש לעשות מלחמה ואין דרכה של אשה לעשות מלחמה כתב לה בלשון זכר</div>

**קידושין 2b:9**

<div dir="rtl">מתני&#x27; אהדדי לא קשיין הכא דלגבי אשה קאי קתני לה בלשון נקבה התם דלגבי איש קאי דדרכו של איש ליבדק ואין דרכה של אשה ליבדק דהא אשה נמי באונס מיטמאה תני לשון זכר</div>

**קידושין 2b:10**

<div dir="rtl">מ&quot;ט תני שלוש משום דרכים ניתני דברים וניתני שלושה משום דקבעי למיתני ביאה וביאה איקרי דרך דכתיב ודרך גבר בעלמה כן דרך אשה מנאפת (משלי ל, יט-כ)</div>

**קידושין 2b:11**

<div dir="rtl">הא תינח ביאה כסף ושטר מאי איכא למימר משום ביאה</div>

**קידושין 2b:12**

<div dir="rtl">ותני תרתי אטו חדא הנך נמי צורך ביאה נינהו</div>

**קידושין 2b:13**

<div dir="rtl">ואי בעית אימא הא מני ר&#x27; שמעון היא דתניא ר&quot;ש אומר מפני מה אמרה תורה כי יקח איש אישה (דברים כב,יג) ולא כתב כי תלקח אשה לאיש מפני שדרכו של איש לחזר על אשה ואין דרכה של אשה לחזר על איש משל לאדם שאבדה לו אבידה מי חוזר על מי בעל האבידה מחזר על אבידתו</div>

**קידושין 2b:14**

<div dir="rtl">והא דתנן בז&#x27; דרכים בודקין את הזב ליתני דברים התם הא קמ&quot;ל דדרכא דמיכלא יתירא לאותיי לידי זיבה ודרכה דמישתיא יתירא לאתויי לידי זיבה</div>

**קידושין 2b:15**

<div dir="rtl">והא דתנן אתרוג שווה לאילן בג&#x27; דרכים ליתני דברים משום דבעינן מתני סיפא ולירק בדרך אחד סיפא נמי ניתני דבר</div>

**קידושין 3a:1**

<div dir="rtl">התם הא קמשמע לן דדרכיה דאתרוג כירק מה ירק דרכו ליגדל על כל מים ובשעת לקיטתו עישורו אף אתרוג דרכו ליגדל על כל מים ובשעת לקיטתו עישורו</div>

**קידושין 3a:2**

<div dir="rtl">והא דתנן כוי יש בו דרכים שוה לחיה ויש בו דרכים שוה לבהמה ויש בו דרכים שוה לחיה ולבהמה ויש בו דרכים שאינו שוה לא לחיה ולא לבהמה ניתני דברים ותו הא דתנן זו אחת מן הדרכים ששוו גיטי נשים לשחרורי עבדים ניתני דברים</div>

**קידושין 3a:3**

<div dir="rtl">אלא כל היכא דאיכא פלוגתא תני דרכים וכל היכא דליכא פלוגתא תני דברים דיקא נמי דקתני סיפא ר&quot;א אומר אתרוג שוה לאילן לכל דבר ש&quot;מ</div>

</details>

Next unit edge (קידושין 3a:4):

<div dir="rtl">מניינא דרישא למעוטי מאי מניינא דסיפא למעוטי מאי</div>

## QA-002 — Kiddushin — unit 9

Selection: Previously colliding Rava divisions

Edition: Wikisource Talmud Bavli

Record: `bavli.59a583373bfca1cf83a3`

Reference: קידושין 6b:15–קידושין 7a:10 — [Open source](https://www.sefaria.org/Kiddushin_6b:15)

JSONL line: 9 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/bavli-kiddushin-wikisource-talmud-bavli-da4c368723.jsonl`

Sugya: סוגיא :9מתלמודו של רבא -ב' :מעשה הקידושין ,עיקר מעשה הקניין (ו ע"ב – ז ע"א) (`sugya-0009`)

[Menachmiyot PDF](https://assets.talmudyerushalmi.com/documents/research/bavli_qiddushin.pdf)

Start: `{'offset': 0, 'ref': 'Kiddushin 6b:15'}`; exclusive end: `{'offset': 0, 'ref': 'Kiddushin 7a:11'}`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "pending", "overall": "pass", "reviewer": "corpus owner", "reviewed_at": "2026-11-30", "notes": "User reviewed QA-001 through QA-005 and reported that they look good. Individual checklist criteria were not separately scored.", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**קידושין 6b:15**

<div dir="rtl">אמר רבא תן מנה לפלוני</div>

**קידושין 7a:1**

<div dir="rtl">ואקדש לך מקודשת מדין ערב ערב לאו אף ע&quot;ג דלא מטי הנאה לידיה קא משעביד נפשיה האי איתתא נמי אע&quot;ג דלא מטי הנאה לידה קא משעבדא ומקניא נפשה</div>

**קידושין 7a:2**

<div dir="rtl">הילך מנה והתקדשי לפלוני מקודשת מדין עבד כנעני עבד כנעני לאו אף ע&quot;ג דלא קא חסר ולא מידי קא קני נפשיה האי גברא נמי אע&quot;ג דלא קא חסר ולא מידי קא קני לה להאי איתתא</div>

**קידושין 7a:3**

<div dir="rtl">תן מנה לפלוני ואקדש אני לו מקודשת מדין שניהם ערב לאו אף ע&quot;ג דלא קא מטי הנאה לידיה קא משעבד נפשיה האי איתתא נמי אע&quot;ג דלא קא מטי הנאה לידה קא מקניא נפשה</div>

**קידושין 7a:4**

<div dir="rtl">מי דמי ערב האי דקא קני ליה קא חסר ממונא האי גברא קא קני לה להאי איתתא ולא קא חסר ולא מידי עבד כנעני יוכיח דלא קא חסר ממונא וקא קני נפשיה</div>

**קידושין 7a:5**

<div dir="rtl">מי דמי התם הך דקא מקני קא קני הכא האי איתתא קא מקניא נפשה ולא קא קניא ולא מידי ערב יוכיח אע&quot;ג דלא קא מטי הנאה לידיה משעבד נפשיה</div>

**קידושין 7a:6**

<div dir="rtl">בעי רבא הילך מנה ואקדש אני לך מהו אמר מר זוטרא משמיה דרב פפא מקודשת אמר ליה רב אשי למר זוטרא אם כן הוה ליה נכסים שיש להם אחריות נקנין עם נכסים שאין להם אחריות</div>

**קידושין 7a:7**

<div dir="rtl">ואנן איפכא תנן נכסים שאין להם אחריות נקנין עם נכסים שיש להם אחריות בכסף בשטר ובחזקה אמר ליה מי סברת דאמרה ליה אגב הכא באדם חשוב עסקינן דבההיא הנאה דקא מקבל מתנה מינה גמרה ומקניא ליה נפשה</div>

**קידושין 7a:8**

<div dir="rtl">איתמר נמי משמיה דרבא וכן לענין ממונא וצריכא</div>

**קידושין 7a:9**

<div dir="rtl">דאי אשמועינן קידושין משום דהא איתתא ניחא לה בכל דהו כדריש לקיש דאמר ר&quot;ל טב למיתב טן דו מלמיתב ארמלו אבל ממונא אימא לא</div>

**קידושין 7a:10**

<div dir="rtl">ואי אשמועינן ממונא משום דאיתיהיב למחילה אבל קידושין אימא לא צריכא:</div>

</details>

Previous unit edge (קידושין 6b:14):

<div dir="rtl">אלא אמר רב אשי בכולהו קני לבר מאשה לפי שאין אשה נקנית בחליפין א&quot;ל רב הונא מר בריה דרב נחמיה לרב אשי הכי אמרינן משמיה דרבא כוותיך:</div>

Next unit edge (קידושין 7a:11):

<div dir="rtl">אמר רבא התקדשי לי לחציי מקודשת חצייך מקודשת לי אינה מקודשת אמר ליה אביי לרבא מאי שנא חצייך מקודשת לי דאינה מקודשת אשה אמר רחמנא ולא חצי אשה ה&quot;נ איש אמר רחמנא ולא חצי איש</div>

## QA-003 — Kiddushin — unit 51

Selection: quarter

Edition: Wikisource Talmud Bavli

Record: `bavli.03491d02ae37bef93c82`

Reference: קידושין 23a:3–קידושין 23a:10 — [Open source](https://www.sefaria.org/Kiddushin_23a:3)

JSONL line: 51 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/bavli-kiddushin-wikisource-talmud-bavli-da4c368723.jsonl`

Sugya: סוגיא :5וקונה את עצמו בכסף על ידי אחרים ,ובשטר על ידי עצמו (כג ע"א) (`sugya-0051`)

[Menachmiyot PDF](https://assets.talmudyerushalmi.com/documents/research/bavli_qiddushin.pdf)

Start: `{'offset': 0, 'ref': 'Kiddushin 23a:3'}`; exclusive end: `{'offset': 0, 'ref': 'Kiddushin 23a:11'}`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "pending", "overall": "pass", "reviewer": "corpus owner", "reviewed_at": "2026-11-30", "notes": "User reviewed QA-001 through QA-005 and reported that they look good. Individual checklist criteria were not separately scored.", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**קידושין 23a:3**

<div dir="rtl">וקונה את עצמו בכסף כו&#x27;: בכסף ע&quot;י אחרים אין אבל לא על ידי עצמו במאי עסקינן אילימא שלא מדעתו מכדי שמענא ליה לר&#x27; מאיר דאמר חוב הוא לעבד שיצא מיד רבו לחירות ותנינא זכין לאדם שלא בפניו ואין חבין לו אלא בפניו</div>

**קידושין 23a:4**

<div dir="rtl">אלא פשיטא מדעתו והא קמשמע לן על ידי אחרים אין על ידי עצמו לא אלמא אין קנין לעבד בלא רבו</div>

**קידושין 23a:5**

<div dir="rtl">אי הכי אימא סיפא בשטר על ידי עצמו על ידי עצמו אין על ידי אחרים לא ואי מדעתו על ידי אחרים אמאי לא</div>

**קידושין 23a:6**

<div dir="rtl">וכי תימא מאי ע&quot;י עצמו אף ע&quot;י עצמו והא קמ&quot;ל דגיטו וידו באים כאחד והא לא תני הכי דתניא בשטר ע&quot;י עצמו ולא ע&quot;י אחרים דברי ר&quot;מ</div>

**קידושין 23a:7**

<div dir="rtl">אמר אביי לעולם שלא מדעתו ושאני כסף הואיל וקני ליה בעל כורחיה מקני ליה בעל כורחיה</div>

**קידושין 23a:8**

<div dir="rtl">אי הכי שטר נמי האי שטרא לחוד והאי שטרא לחוד</div>

**קידושין 23a:9**

<div dir="rtl">הכא נמי האי כספא לחוד והאי כספא לחוד טיבעא מיהא חד הוא</div>

**קידושין 23a:10**

<div dir="rtl">רבא אמר כסף קבלת רבו גרמה לו שטר קבלת אחרים גרמה לו:</div>

</details>

Previous unit edge (קידושין 23a:2):

<div dir="rtl">ואיכא דאמרי קטן הוה ודלא כאבא שאול דתניא גר שמת ובזבזו ישראל נכסיו והיו בהן עבדים בין גדולים בין קטנים קנו עצמן בני חורין אבא שאול אומר גדולים קנו עצמן בני חורין קטנים כל המחזיק בהן זכה בהן:</div>

Next unit edge (קידושין 23a:11):

<div dir="rtl">וחכמים אומרים בכסף ע&quot;י עצמו: בכסף ע&quot;י עצמו אין ע&quot;י אחרים לא אמאי נהי נמי דשלא מדעתו מכדי שמענא להו לרבנן דאמרי זכות הוא שיצא מתחת יד רבו לחירות ותנינא זכין לאדם שלא בפניו ואין חבין לו אלא בפניו</div>

## QA-004 — Kiddushin — unit 101

Selection: middle

Edition: Wikisource Talmud Bavli

Record: `bavli.f27915f6de6914068cca`

Reference: קידושין 41a:9–קידושין 42a:8 — [Open source](https://www.sefaria.org/Kiddushin_41a:9)

JSONL line: 101 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/bavli-kiddushin-wikisource-talmud-bavli-da4c368723.jsonl`

Sugya: סוגיא :3שליחות מנלן? (מא ע"א – מב מ"א) (`sugya-0101`)

[Menachmiyot PDF](https://assets.talmudyerushalmi.com/documents/research/bavli_qiddushin.pdf)

Start: `{'offset': 12, 'ref': 'Kiddushin 41a:9'}`; exclusive end: `{'offset': 0, 'ref': 'Kiddushin 42a:9'}`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "pending", "overall": "pass", "reviewer": "corpus owner", "reviewed_at": "2026-11-30", "notes": "User reviewed QA-001 through QA-005 and reported that they look good. Individual checklist criteria were not separately scored.", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**קידושין 41a:9**

<div dir="rtl">דתניא (דברים כד, א) ושלח מלמד שהוא עושה שליח</div>

**קידושין 41a:10**

<div dir="rtl">ושלחה מלמד שהיא עושה שליח ושלח ושלחה מלמד שהשליח עושה שליח</div>

**קידושין 41a:11**

<div dir="rtl">אשכחן בגירושין בקידושין מנלן וכ&quot;ת דיליף מגירושין מה לגירושין שכן ישנן בעל כרחה אמר קרא (דברים כד, ב) ויצאה והיתה מקיש הויה ליציאה מה יציאה משוי שליח אף הויה נמי משוי שליח</div>

**קידושין 41a:12**

<div dir="rtl">ואלא הא דתנן האומר לשלוחו צא תרום תורם כדעת בעל הבית ואם אינו יודע דעת בעל הבית תורם בבינונית אחד מחמשים</div>

**קידושין 41b:1**

<div dir="rtl">פיחת עשרה או הוסיף עשרה תרומתו תרומה מנלן וכי תימא דיליף מגירושין מה לגירושין שכן ישנן חול אמר קרא אתם (במדבר יח, כח) גם אתם לרבות את השליח</div>

**קידושין 41b:2**

<div dir="rtl">ונכתוב רחמנא בתרומה וניתו הנך ונגמרו מיניה משום דאיכא למפרך שכן ישנה במחשבה</div>

**קידושין 41b:3**

<div dir="rtl">והא דתנן חבורה שאבד פסחה ואמרו לאחד צא ובקש ושחוט עלינו והלך ומצא ושחט והן לקחו ושחטו אם שלו נשחט ראשון הוא אוכל משלו והם אוכלים ושותים עמו</div>

**קידושין 41b:4**

<div dir="rtl">מנלן וכי תימא דיליף מהנך מה להנך שכן ישנן חול אצל קדשים</div>

**קידושין 41b:5**

<div dir="rtl">נפקא ליה מדרבי יהושע בן קרחה דא&quot;ר יהושע בן קרחה מנין ששלוחו של אדם כמותו שנאמר (שמות יב, ו) ושחטו אותו כל קהל עדת ישראל בין הערבים וכי כל הקהל כולן שוחטין והלא אינו שוחט אלא אחד אלא מכאן ששלוחו של אדם כמותו</div>

**קידושין 41b:6**

<div dir="rtl">נכתוב רחמנא בקדשים וניתי הנך וניגמרו מיניה משום דאיכא למפרך מה לקדשים שכן רוב מעשיהן ע&quot;י שליח</div>

**קידושין 41b:7**

<div dir="rtl">חדא מחדא לא אתיא תיתי חדא מתרתי הי תיתי</div>

**קידושין 41b:8**

<div dir="rtl">לא נכתוב רחמנא בקדשים ותיתי מהנך מה להנך שכן ישנן חול אצל קדשים לא נכתוב רחמנא בגירושין ותיתי מהנך מה להנך שכן ישנן במחשבה</div>

**קידושין 41b:9**

<div dir="rtl">אלא לא לכתוב רחמנא בתרומה ותיתי מהנך ה&quot;נ</div>

**קידושין 41b:10**

<div dir="rtl">ואלא אתם גם אתם למה לי מיבעי ליה לכדרבי ינאי דא&quot;ר ינאי גם אתם מה אתם בני ברית אף שלוחכם בני ברית</div>

**קידושין 41b:11**

<div dir="rtl">הא למה לי קרא מדרבי חייא בר אבא א&quot;ר יוחנן נפקא דא&quot;ר חייא בר אבא א&quot;ר יוחנן אין העבד נעשה שליח לקבל גט מיד בעלה של אשה לפי. שאינו בתורת גיטין וקידושין</div>

**קידושין 41b:12**

<div dir="rtl">איצטריך ס&quot;ד אמינא עבד דלאו בר היתירא הוא כלל אבל עובד כוכבים הואיל ואיתיה בתרומה דנפשיה דתנן העובד כוכבים והכותי שתרמו תרומתן תרומה אימא שליח נמי עביד קמשמע לן</div>

**קידושין 41b:13**

<div dir="rtl">ולר&#x27; שמעון דפטר דתנן תרומת עובד כוכבים מדמעת וחייבין עליה חומש ור&quot;ש פוטר אתם גם אתם למה לי</div>

**קידושין 41b:14**

<div dir="rtl">איצטריך סד&quot;א הואיל ואמר מר אתם ולא אריסין אתם ולא שותפין אתם ולא אפוטרופוס אתם ולא התורם את שאינו שלו אימא אתם ולא שלוחכם נמי קמ&quot;ל</div>

**קידושין 41b:15**

<div dir="rtl">הניחא לרבי יהושע בן קרחה אלא לרבי יונתן דמפיק ליה להאי קרא לדרשא אחרינא מנא לן דתניא רבי יונתן אומר מנין שכל ישראל כולן יוצאים</div>

**קידושין 42a:1**

<div dir="rtl">בפסח אחד שנא&#x27; (שמות יב, ו) ושחטו אותו כל קהל עדת ישראל בין הערבים וכי כל הקהל כולם שוחטים והלא אינו שוחט אלא אחד אלא מכאן שכל ישראל יוצאים בפסח אחד שליח בקדשים מנא ליה</div>

**קידושין 42a:2**

<div dir="rtl">מיניה ודילמא שאני התם דאית ליה שותפות בגוייהו</div>

**קידושין 42a:3**

<div dir="rtl">אלא מהכא (שמות יב, ג) ויקחו להם איש שה לבית אבות שה לבית ודילמא התם נמי דאית ליה שותפות בגוייהו א&quot;כ תרי קראי למה לי אם אינו ענין להיכא דשייך תניהו ענין להיכא דלא שייך</div>

**קידושין 42a:4**

<div dir="rtl">האי מיבעי ליה לכדרבי יצחק דא&quot;ר יצחק איש זוכה ולא הקטן זוכה ההוא (שמות יב, ד) מאיש לפי אכלו נפקא</div>

**קידושין 42a:5**

<div dir="rtl">ואכתי מיבעי ליה דשוחטין את הפסח על היחיד סבר לה כמ&quot;ד אין שוחטין את הפסח על היחיד</div>

**קידושין 42a:6**

<div dir="rtl">ואלא הא דאמר רב גידל אמר רב מנין ששלוחו של אדם כמותו שנאמר (במדבר לד, יח) ונשיא אחד נשיא אחד ממטה תיפוק ליה שליחות מהכא ותיסברא דהא שליחות הוא והא קטנים לאו בני שליחות נינהו</div>

**קידושין 42a:7**

<div dir="rtl">אלא כי הא דרבא בר רב הונא דאמר רבא בר רב הונא אמר רב גידל אמר רב מנין שזכין לאדם שלא בפניו שנאמר ונשיא אחד נשיא אחד ותיסברא זכות היא הא חובה נמי איכא דאיכא דניחא ליה בהר ולא ניחא ליה בבקעה ואיכא דניחא ליה בבקעה ולא ניחא ליה בהר</div>

**קידושין 42a:8**

<div dir="rtl">ואלא כדרבא בר רב הונא דאמר רבא בר רב הונא אמר רב גידל א&quot;ר מנין ליתומים שבאו לחלוק בנכסי אביהן שבית דין מעמידין להם אפוטרופוס לחוב ולזכות לחוב אמאי אלא לחוב ע&quot;מ לזכות ת&quot;ל ונשיא אחד נשיא אחד ממטה תקחו</div>

</details>

Previous unit edge (קידושין 41a:9):

<div dir="rtl">שליחות מנלן</div>

Next unit edge (קידושין 42a:9):

<div dir="rtl">א&quot;ר נחמן אמר שמואל יתומים שבאו לחלוק בנכסי אביהם בית דין מעמידים להם אפוטרופוס ובוררים להם חלק יפה ואם הגדילו יכולים למחות ורב נחמן דידיה אמר אם הגדילו אינם יכולים למחות דא&quot;כ מה כח בית דין יפה</div>

## QA-005 — Kiddushin — unit 151

Selection: three-quarter

Edition: Wikisource Talmud Bavli

Record: `bavli.043d10b0ca67e0e3fdfd`

Reference: קידושין 66b:14–קידושין 67b:7 — [Open source](https://www.sefaria.org/Kiddushin_66b:14)

JSONL line: 151 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/bavli-kiddushin-wikisource-talmud-bavli-da4c368723.jsonl`

Sugya: סוגיה :1מה בין 'כל מקום …' ל'איזה זו …' (סו ע"ב – סז ע"ב) (`sugya-0151`)

[Menachmiyot PDF](https://assets.talmudyerushalmi.com/documents/research/bavli_qiddushin.pdf)

Start: `{'offset': 0, 'ref': 'Kiddushin 66b:14'}`; exclusive end: `{'offset': 0, 'ref': 'Kiddushin 67b:8'}`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "pending", "overall": "pass", "reviewer": "corpus owner", "reviewed_at": "2026-11-30", "notes": "User reviewed QA-001 through QA-005 and reported that they look good. Individual checklist criteria were not separately scored.", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**קידושין 66b:14**

<div dir="rtl">מתני׳ כל מקום שיש קידושין ואין עבירה הולד הולך אחר הזכר ואיזה זו זו כהנת לויה וישראלית שנשאו לכהן לוי וישראל</div>

**קידושין 66b:15**

<div dir="rtl">וכל מקום שיש קידושין ויש עבירה הולד הולך אחר הפגום ואיזה זו זו אלמנה לכהן גדול גרושה וחלוצה לכהן הדיוט ממזרת ונתינה לישראל בת ישראל לממזר ולנתין</div>

**קידושין 66b:16**

<div dir="rtl">וכל מי שאין לה עליו קידושין אבל יש לה על אחרים קידושין הולד ממזר ואיזה זה זה הבא על אחת מכל העריות שבתורה וכל מי שאין לה לא עליו ולא על אחרים קידושין הולד כמותה ואיזה זה זה ולד שפחה ונכרית</div>

**קידושין 66b:17**

<div dir="rtl">גמ׳ כל מקום שיש קידושין אמר ליה רבי שמעון לרבי יוחנן כללא הוא דכל מקום שיש קידושין ואין עבירה הולד הולך אחר הזכר הרי</div>

**קידושין 67a:1**

<div dir="rtl">גר שנשא ממזרת דיש קידושין ואין עבירה הולד הולך אחר הפגום דתניא גר שנשא ממזרת הולד ממזר דברי רבי יוסי אמר ליה מי סברת מתני&#x27; ר&#x27; יוסי היא מתניתין ר&#x27; יהודה היא דאמר גר לא ישא ממזרת ויש קידושין ויש עבירה הולד הולך אחר הפגום</div>

**קידושין 67a:2**

<div dir="rtl">וניתנייה תנא כל מקום דסיפא לאתויי</div>

**קידושין 67a:3**

<div dir="rtl">ואיבעית אימא לעולם רבי יוסי היא ותנא איזו זו למעוטי</div>

**קידושין 67a:4**

<div dir="rtl">ואיזו זו ותו לא והרי חלל שנשא בת ישראל דיש קידושין ואין עבירה הולד הולך אחר הזכר הא לא קשיא כר&#x27; דוסתאי בן ר&#x27; יהודה ס&quot;ל</div>

**קידושין 67a:5**

<div dir="rtl">והרי ישראל שנשא חללה דיש קידושין ואין עבירה הולד הולך אחר הזכר תנא כל מקום דרישא לאתויי</div>

**קידושין 67a:6**

<div dir="rtl">וניתנייה בהדיא משום דלא מתני לה היכי ניתני כהנת ולויה וישראלית וחללה שנשאת לכהן לוי וישראל וחללה לכהן מי חזיא</div>

**קידושין 67a:7**

<div dir="rtl">והאיכא דרבה בר בר חנה דאמ&#x27; רבה בר בר חנה אמר רבי יוחנן מצרי שני שנשא מצרית ראשונה בנה שלישי הוי</div>

**קידושין 67a:8**

<div dir="rtl">תנא כל מקום דרישא לאתויי ולרב דימי דאמר שני הוי תנא איזו זו למעוטי</div>

**קידושין 67a:9**

<div dir="rtl">והאיכא דכי אתא רבין אמר רבי יוחנן באומות הלך אחר הזכר</div>

**קידושין 67a:10**

<div dir="rtl">נתגיירו הלך אחר הפגום שבשניהם תנא איזו זו למעוטי</div>

**קידושין 67a:11**

<div dir="rtl">האי מאי אי אמרת בשלמא מתניתין רבי יהודה היא כל מקום דרישא לאתויי ישראל שנשא חללה ודרבה בר בר חנה איזו זו למעוטי דרב דימי ורבין</div>

**קידושין 67b:1**

<div dir="rtl">כל מקום דסיפא לאתויי גר שנשא ממזרת אלא אי אמרת רבי יוסי היא כל מקום דרישא כדאמרן איזו זו כדאמרן אלא כל מקום דסיפא לאתויי מאי</div>

**קידושין 67b:2**

<div dir="rtl">ולטעמיך לר&#x27; יהודה איזו זו דסיפ&#x27; למה לי אלא איידי דתנא רישא איזו זו תנא סיפא איזו זו ה&quot;נ איידי דתנא רישא כל מקום תנא נמי סיפא כל מקום</div>

**קידושין 67b:3**

<div dir="rtl">גופא כי אתא רבין אמר רבי יוחנן באומות הלך אחר הזכר נתגיירו הלך אחר הפגום שבשניהם</div>

**קידושין 67b:4**

<div dir="rtl">מאי באומות הלך אחר הזכר כדתניא מנין לא&#x27; מן האומות שבא על הכנענית והוליד בן שאתה רשאי לקנותו בעבד</div>

**קידושין 67b:5**

<div dir="rtl">תלמוד לומר (ויקרא כה, מה) וגם מבני התושבים הגרים עמכם מהם תקנו יכול אף עבד שבא על שפחה מן האומות והוליד בן שאתה רשאי לקנותו בעבד ת&quot;ל (ויקרא כה, מה) אשר הולידו בארצכם מן הנולדין בארצכם ולא מן הגרים בארצכם</div>

**קידושין 67b:6**

<div dir="rtl">נתגיירו הלך אחר הפגום שבשניהם במאי אילימא במצרי שנשא עמונית מאי פגום איכא עמוני ולא עמונית</div>

**קידושין 67b:7**

<div dir="rtl">אלא בעמוני שנשא מצרית ואי זכר הוי האי שדיא אבתריה דידיה ואם נקבה הויא שדיא אבתרה דידה</div>

</details>

Previous unit edge (קידושין 66b:13):

<div dir="rtl">בעל מום דעבודתו פסולה מנלן אמר רב יהודה אמר שמואל דאמר קרא (במדבר כה, יב) לכן אמור הנני נותן לו את בריתי שלום כשהוא שלם ולא כשהוא חסר והא שלום כתיב אמר רב נחמן וי&quot;ו דשלום קטיעה היא</div>

Next unit edge (קידושין 67b:8):

<div dir="rtl">כל שאין לה עליו קידושין מנא הני מילי דאמר רבי חייא בר אבא אמר ר&#x27; יוחנן ומטו בה משום דרבי ינאי ורב אחא בריה דרבא ומטו בה משום רבי יוסי הגלילי אמר קרא (דברים כד, ב) ויצאה מביתו והלכה והיתה לאיש אחר לאחרים ולא לקרובים</div>

## QA-006 — Kiddushin — unit 201

Selection: closing

Edition: Wikisource Talmud Bavli

Record: `bavli.24ff57e8fd8f23088159`

Reference: קידושין 82b:5–קידושין 82b:6 — [Open source](https://www.sefaria.org/Kiddushin_82b:5)

JSONL line: 201 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/bavli-kiddushin-wikisource-talmud-bavli-da4c368723.jsonl`

Sugya: סוגיא :4ר' נהוראי אומר( ...פב ע"ב) (`sugya-0201`)

[Menachmiyot PDF](https://assets.talmudyerushalmi.com/documents/research/bavli_qiddushin.pdf)

Start: `{'offset': 0, 'ref': 'Kiddushin 82b:5'}`; exclusive end: `{'offset': 40, 'ref': 'Kiddushin 82b:6'}`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "pending", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**קידושין 82b:5**

<div dir="rtl">רבי נהוראי אומר מניח אני כל אומנות וכו&#x27; תניא רבי נהוראי אומר מניח אני כל אומנות שבעולם ואיני מלמד את בני אלא תורה שכל אומנות שבעולם אין עומדת לו אלא בימי ילדותו אבל בימי זקנותו הרי הוא מוטל ברעב אבל תורה אינה כן עומדת לו לאדם בעת ילדותו ונותנת לו אחרית ותקוה בעת זקנותו בעת ילדותו מהו אומר (ישעיהו מ, לא) וקוי ה&#x27; יחליפו כח יעלו אבר כנשרים בזקנותו מהו אומר (תהלים צב, טו) עוד ינובון בשיבה דשנים ורעננים יהיו</div>

**קידושין 82b:6**

<div dir="rtl">הדרן עלך עשרה יוחסין וסליקא מסכת קידושין</div>

</details>

Previous unit edge (קידושין 82b:4):

<div dir="rtl">ר&quot;ש בן אלעזר אומר אם ראית מימיך תניא ר&quot;ש בן אלעזר אומר מימי לא ראיתי צבי קייץ וארי סבל ושועל חנוני והם מתפרנסים שלא בצער והם לא נבראו אלא לשמשני ואני נבראתי לשמש את קוני מה אלו שלא נבראו אלא לשמשני מתפרנסים שלא בצער ואני שנבראתי לשמש את קוני אינו דין שאתפרנס שלא בצער אלא שהרעותי את מעשי וקיפחתי את פרנסתי שנאמר (ירמיהו ה, כה) עונותיכם הטו</div>

## QA-007 — Yevamot — unit 1

Selection: opening

Edition: Wikisource Talmud Bavli

Record: `bavli.acd060885c1d86de07bd`

Reference: יבמות 2a:1–יבמות 3a:7 — [Open source](https://www.sefaria.org/Yevamot_2a:1)

JSONL line: 1 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/bavli-yevamot-wikisource-talmud-bavli-cb4313d14d.jsonl`

Sugya: סדר המשנה (ב ע"ב -ג ע"א) סוגיה :1 (`sugya-0001`)

[Menachmiyot PDF](https://assets.talmudyerushalmi.com/documents/research/bavli_yevamot.pdf)

Start: `{'offset': 0, 'ref': 'Yevamot 2a:1'}`; exclusive end: `{'offset': 0, 'ref': 'Yevamot 3a:8'}`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "pending", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**יבמות 2a:1**

<div dir="rtl">מתני׳ חמש עשרה נשים פוטרות צרותיהן וצרות צרותיהן מן החליצה ומן היבום עד סוף העולם</div>

**יבמות 2a:2**

<div dir="rtl">ואלו הן בתו ובת בתו ובת בנו בת אשתו</div>

**יבמות 2a:3**

<div dir="rtl">ובת בנה ובת בתה חמותו ואם חמותו ואם חמיו</div>

**יבמות 2a:4**

<div dir="rtl">אחותו מאמו ואחות אמו ואחות אשתו ואשת אחיו מאמו</div>

**יבמות 2b:1**

<div dir="rtl">ואשת אחיו שלא היה בעולמו וכלתו הרי אלו פוטרות צרותיהן וצרות צרותיהן מן החליצה ומן הייבום עד סוף העולם</div>

**יבמות 2b:2**

<div dir="rtl">וכולן אם מתו או מיאנו</div>

**יבמות 2b:3**

<div dir="rtl">או נתגרשו או שנמצאו אילונית צרותיהן מותרות</div>

**יבמות 2b:4**

<div dir="rtl">ואי אתה יכול לומר בחמותו ובאם חמותו ובאם חמיו שנמצאו אילונית או שמיאנו</div>

**יבמות 2b:5**

<div dir="rtl">כיצד פוטרות צרותיהן היתה בתו או אחת מכל העריות האלו נשואות לאחיו ולו אשה אחרת ומת כשם שבתו פטורה כך צרתה פטורה הלכה צרת בתו ונשאת לאחיו השני ולו אשה אחרת ומת כשם שצרת בתו פטורה כך צרת צרתה פטורה</div>

**יבמות 2b:6**

<div dir="rtl">אפילו הן מאה</div>

**יבמות 2b:7**

<div dir="rtl">כיצד אם מתו צרותיהן מותרות היתה בתו או אחת מכל העריות האלו נשואות לאחיו ולו אשה אחרת מתה בתו או נתגרשה ואח&quot;כ מת אחיו צרתה מותרת</div>

**יבמות 2b:8**

<div dir="rtl">וכל היכולה למאן ולא מיאנה צרתה חולצת ולא מתייבמת:</div>

**יבמות 2b:9**

<div dir="rtl">גמ׳ מכדי כולהו מאחות אשה ילפינן ליתני אחות אשה ברישא</div>

**יבמות 2b:10**

<div dir="rtl">וכ&quot;ת תנא חומרי חומרי נקט ור&quot;ש היא דאמר שריפה חמורה</div>

**יבמות 2b:11**

<div dir="rtl">אי הכי ליתני חמותו ברישא דעיקר שריפה בחמותו כתיבא ועוד בתר חמותו ליתני כלתו דבתר שריפה סקילה חמורה</div>

**יבמות 2b:12**

<div dir="rtl">אלא בתו כיון דאתיא מדרשא חביבא ליה</div>

**יבמות 3a:1**

<div dir="rtl">כולהו נמי מדרשא אתו נהי דלענין ייבום אתיין מדרשא עיקר איסורייהו בהדיא כתיב בהו בתו עיקר איסורא מדרשא</div>

**יבמות 3a:2**

<div dir="rtl">דאמר רבא אמר לי רב יצחק בר אבדימי אתיא (ויקרא יח, י) הנה (ויקרא יח, יז) הנה</div>

**יבמות 3a:3**

<div dir="rtl">אתיא (ויקרא יח, יז) זמה (ויקרא כ, יד) זמה</div>

**יבמות 3a:4**

<div dir="rtl">השתא דאמרת כל מלתא דאתיא מדרשא חביבא ליה ליתני לאחות אשה לבסוף איידי דאיירי באיסור אחוותא תנא אחות אשתו</div>

**יבמות 3a:5**

<div dir="rtl">וליתנייא להאי בבא לבסוף אלא תנא קורבי קורבי נקט תנא בתו ובת בתו ובת בנו דקרובי עצמו</div>

**יבמות 3a:6**

<div dir="rtl">ואיידי דתנא שלשה דורות למטה דידיה תנא נמי שלשה דורות למטה דידה ואיידי דתנא שלשה דורות למטה דידה תנא שלשה דורות למעלה דידה</div>

**יבמות 3a:7**

<div dir="rtl">ותנא אחותו ואחות אמו דקרובי עצמו ואיידי דאיירי באיסור אחוה תנא אחות אשתו ובדין הוא דליקדמה לכלתו מקמי אשת אחיו שלא היה בעולמו דלא משום קורבא הוא דאסירא אלא איידי דאיירי באיסור אחוה תנא אשת אחיו שלא היה בעולמו והדר תנא כלתו</div>

</details>

Next unit edge (יבמות 3a:8):

<div dir="rtl">ומאי איריא דתנא פוטרות ליתני אוסרות אי תנא אוסרות הוה אמינא אסור לייבם אבל מיחלץ חלצה קמ&quot;ל</div>

## QA-008 — Yevamot — unit 95

Selection: quarter

Edition: Wikisource Talmud Bavli

Record: `bavli.52fbacccfc1acd8a8d4d`

Reference: יבמות 36b:6–יבמות 37a:5 — [Open source](https://www.sefaria.org/Yevamot_36b:6)

JSONL line: 95 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/bavli-yevamot-wikisource-talmud-bavli-cb4313d14d.jsonl`

Sugya: ר' אליעזר ור' מאיר (לו ע"ב -לז ע"א) סוגיה :80 (`sugya-0095`)

[Menachmiyot PDF](https://assets.talmudyerushalmi.com/documents/research/bavli_yevamot.pdf)

Start: `{'offset': 0, 'ref': 'Yevamot 36b:6'}`; exclusive end: `{'offset': 0, 'ref': 'Yevamot 37a:6'}`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "pending", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**יבמות 36b:6**

<div dir="rtl">אין הולד של קיימא כו&#x27;: תנא משום רבי אליעזר אמרו יוציא בגט</div>

**יבמות 36b:7**

<div dir="rtl">אמר רבא ר&#x27; מאיר ור&#x27; אליעזר אמרו דבר אחד רבי אליעזר הא דאמרן</div>

**יבמות 36b:8**

<div dir="rtl">ר&quot;מ דתניא לא ישא אדם מעוברת חבירו ומינקת חבירו ואם נשא יוציא ולא יחזיר עולמית דברי ר&#x27; מאיר וחכמים אומרים יוציא ולכשיגיע זמנו לכנוס יכנוס</div>

**יבמות 36b:9**

<div dir="rtl">א&quot;ל אביי ממאי דלמא לא היא עד כאן לא קאמר ר&#x27; אליעזר הכא אלא משום דקפגע באיסור אשת אח דאורייתא אבל התם דרבנן כרבנן סבירא ליה</div>

**יבמות 36b:10**

<div dir="rtl">אי נמי עד כאן לא קאמר רבי מאיר התם אלא משום דרבנן וחכמים עשו חיזוק לדבריהם יותר משל תורה אבל הכא מדאורייתא מפרש פרשי מינה</div>

**יבמות 36b:11**

<div dir="rtl">אמר רבא ולדברי חכמים יוציאה בגט אמר מר זוטרא דיקא נמי דקתני יוציא ולא קתני יפריש ש&quot;מ</div>

**יבמות 36b:12**

<div dir="rtl">א&quot;ל רב אשי לרב הושעיא בריה דרב אידי התם תנן רשב&quot;ג אומר כל ששהא באדם ל&#x27; יום אינו נפל הא לא שהא ספיקא הוי</div>

**יבמות 36b:13**

<div dir="rtl">ואיתמר מת בתוך ל&#x27; יום ועמדה ונתקדשה</div>

**יבמות 36b:14**

<div dir="rtl">רבינא משמיה דרבא אמר אם אשת ישראל היא חולצת ואם אשת כהן היא אינה חולצת</div>

**יבמות 36b:15**

<div dir="rtl">רב משרשיא משמיה דרבא אמר אחת זו ואחת זו חולצת</div>

**יבמות 36b:16**

<div dir="rtl">אמר ליה רבינא לרב משרשיא</div>

**יבמות 37a:1**

<div dir="rtl">באורתא אמר רבא הכי ובצפרא הדר ביה א&quot;ל שריתו יהא רעוא דתשתרו אף תרבא</div>

**יבמות 37a:2**

<div dir="rtl">הכא גבי מעוברת חבירו ומינקת חבירו הנשואה לכהן מאי מי עבוד רבנן תקנתא לכהן או לא</div>

**יבמות 37a:3**

<div dir="rtl">אמר ליה הכי השתא בשלמא התם כיון דאיכא רבנן דפליגי עליה דרשב&quot;ג דאמרי אע&quot;ג דלא שהא ולד מעליא הוי גבי אשת כהן כיון דלא אפשר עבדינן כרבנן</div>

**יבמות 37a:4**

<div dir="rtl">אבל הכא כמאן נעביד אי כר&#x27; מאיר הא אמר יוציא ולא יחזיר עולמית ואי כרבנן האמרי בגט</div>

**יבמות 37a:5**

<div dir="rtl">איתמר קדשה בתוך שלשה וברח פליגי בה רב אחא ורפרם חד אמר משמתינן ליה וחד אמר עירוקיה מסתייה הוה עובדא ואמר להו רפרם עירוקיה מסתייה:</div>

</details>

Previous unit edge (יבמות 36b:5):

<div dir="rtl">ור&quot;ל אמר קנה לוקח קנין פירות לאו כקנין הגוף דמי:</div>

Next unit edge (יבמות 37a:6):

<div dir="rtl">ספק בן תשע וכו&#x27;: אמר ליה רבא לרב נחמן לימא הלך אחר רוב נשים ורוב נשים לתשעה ילדן</div>

## QA-009 — Yevamot — unit 106

Selection: Repeated phrase: verify the selected occurrence against PDF

Edition: Wikisource Talmud Bavli

Record: `bavli.1690b35544f28a0b7ead`

Reference: יבמות 40a:12–יבמות 40a:16 — [Open source](https://www.sefaria.org/Yevamot_40a:12)

JSONL line: 106 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/bavli-yevamot-wikisource-talmud-bavli-cb4313d14d.jsonl`

Sugya: נכסים של אב (מ ע"א) סוגיה :91 (`sugya-0106`)

[Menachmiyot PDF](https://assets.talmudyerushalmi.com/documents/research/bavli_yevamot.pdf)

Start: `{'offset': 135, 'ref': 'Yevamot 40a:12'}`; exclusive end: `{'offset': 0, 'ref': 'Yevamot 40a:17'}`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "pending", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**יבמות 40a:12**

<div dir="rtl">אם יש שם אב נכסים של אב:</div>

**יבמות 40a:13**

<div dir="rtl">גמ׳ פשיטא סד&quot;א חליצה במקום יבום קיימא ונשקול כולהו נכסי קמ&quot;ל</div>

**יבמות 40a:14**

<div dir="rtl">אי הכי הרי הוא כאחד מן האחים אינו אלא כאחד מן האחים מיבעי ליה</div>

**יבמות 40a:15**

<div dir="rtl">אלא סד&quot;א הואיל ואפסדה מיבום לקנסיה קמ&quot;ל:</div>

**יבמות 40a:16**

<div dir="rtl">אם יש שם אב: דאמר מר אב קודם לכל יוצאי ירכו:</div>

</details>

Previous unit edge (יבמות 40a:12):

<div dir="rtl">מתני׳ החולץ ליבמתו הרי הוא כאחד מן האחין לנחלה ואם יש שם אב נכסים של אב הכונס את יבמתו זכה בנכסים של אחיו ר&#x27; יהודה אומר בין כך ובין כך</div>

Next unit edge (יבמות 40a:17):

<div dir="rtl">הכונס את יבמתו וכו&#x27;: מ&quot;ט (דברים כה, ו) יקום על שם אחיו אמר רחמנא והרי קם:</div>

## QA-010 — Yevamot — unit 138

Selection: Two-word opening crossing a daf boundary

Edition: Wikisource Talmud Bavli

Record: `bavli.fbba90a66659dade89ac`

Reference: יבמות 50b:13–יבמות 51a:7 — [Open source](https://www.sefaria.org/Yevamot_50b:13)

JSONL line: 138 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/bavli-yevamot-wikisource-talmud-bavli-cb4313d14d.jsonl`

Sugya: מאי טעמיה דרבן גמליאל (נא ע"ב -נא ע"א) סוגיה :123 (`sugya-0138`)

[Menachmiyot PDF](https://assets.talmudyerushalmi.com/documents/research/bavli_yevamot.pdf)

Start: `{'offset': 0, 'ref': 'Yevamot 50b:13'}`; exclusive end: `{'offset': 0, 'ref': 'Yevamot 51a:8'}`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "pending", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**יבמות 50b:13**

<div dir="rtl">אמר רבא</div>

**יבמות 51a:1**

<div dir="rtl">מ&quot;ט דר&quot;ג דמספקא ליה גט אי דחי אי לא דחי מאמר אי קני אי לא קני גט אי דחי אי לא דחי אי קמא דחי בתרא מאי קעביד אי קמא לא דחי בתרא נמי לא דחי</div>

**יבמות 51a:2**

<div dir="rtl">מאמר אי קני אי לא קני אי קמא קני בתרא מאי קעביד ואי קמא לא קני בתרא נמי לא קני</div>

**יבמות 51a:3**

<div dir="rtl">איתיביה אביי ומודה ר&quot;ג שיש גט אחר מאמר ומאמר אחר הגט וגט אחר ביאה ומאמר ומאמר אחר ביאה וגט</div>

**יבמות 51a:4**

<div dir="rtl">ואי מספקא ליה לר&quot;ג תהוי כביאה דלכתחלה ותקני דהא תנן הבעילה בזמן שהיא בתחלה אין אחריה כלום</div>

**יבמות 51a:5**

<div dir="rtl">אלא אמר אביי לעולם פשיטא ליה לר&quot;ג בגט דדחי ומאמר דקני מיהו אמור רבנן הא יבמה בחד צד מהני בה גט ובחד צד מהני בה מאמר גט אחר גט לא דחי דהא דחה ליה קמא ומאמר אחר מאמר לא קני דהא קני ליה קמא גט אחר מאמר ומאמר אחר הגט האי מילתא קא דחי והאי מילתא קא קני</div>

**יבמות 51a:6**

<div dir="rtl">ורבנן כל חד וחד תקינו ליה רבנן גט ומאמר ביבמה</div>

**יבמות 51a:7**

<div dir="rtl">והאי ביאה פסולה עדיפא ממאמר וגריעא ממאמר עדיפא ממאמר דאילו מאמר אחר מאמר לא מהני ואילו ביאה אחר מאמר מהני וגריעא ממאמר דאילו מאמר אחר הגט קני לכוליה שיורא דגט ואילו ביאה אחר הגט לא קניא ליה לכוליה שיורא דגט</div>

</details>

Previous unit edge (יבמות 50b:12):

<div dir="rtl">ליגזור חליצה אחר מאמר משום חליצה אחר ביאה אטו חליצה אחר מאמר מי לא בעיא גט למאמרו חליצה אחר ביאה נמי בעיא גט לביאתו</div>

Next unit edge (יבמות 51a:8):

<div dir="rtl">ת&quot;ר כיצד אר&quot;ג אין גט אחר גט שתי יבמות שנפלו לפני יבם אחד ונתן גט לזו וגט לזו ר&quot;ג אומר חולץ לראשונה ואסור בקרובותיה ומותר בקרובות שניה</div>

## QA-011 — Yevamot — unit 190

Selection: middle

Edition: Wikisource Talmud Bavli

Record: `bavli.acde723432442bd3e4ca`

Reference: יבמות 65b:3 — [Open source](https://www.sefaria.org/Yevamot_65b:3)

JSONL line: 190 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/bavli-yevamot-wikisource-talmud-bavli-cb4313d14d.jsonl`

Sugya: אאא (סה ע"ב) סוגיה :175 (`sugya-0190`)

[Menachmiyot PDF](https://assets.talmudyerushalmi.com/documents/research/bavli_yevamot.pdf)

Start: `{'offset': 0, 'ref': 'Yevamot 65b:3'}`; exclusive end: `{'offset': 47, 'ref': 'Yevamot 65b:3'}`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "pending", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**יבמות 65b:3**

<div dir="rtl">מתני׳ האיש מצווה על פריה ורביה אבל לא האשה רבי</div>

</details>

Previous unit edge (יבמות 65b:2):

<div dir="rtl">הפילה וחזרה והפילה וחזרה והפילה הוחזקה לנפלים הוא אמר אפילה תרי והיא אמרה תלת אמר רבי יצחק בן אלעזר עובדא הוה בי מדרשא ואמרו היא מהימנא דאם איתא דלא אפלה נפשה בניפלי לא מחזקה:</div>

Next unit edge (יבמות 65b:3):

<div dir="rtl">יוחנן בן ברוקה אומר על שניהם הוא אומר (בראשית א, כח) ויברך אותם אלהים ויאמר להם [אלהים] פרו ורבו:</div>

## QA-012 — Yevamot — unit 234

Selection: Short Rav introduction crossing a daf boundary

Edition: Wikisource Talmud Bavli

Record: `bavli.5db2a669094495ba6492`

Reference: יבמות 82b:12–יבמות 83b:6 — [Open source](https://www.sefaria.org/Yevamot_82b:12)

JSONL line: 234 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/bavli-yevamot-wikisource-talmud-bavli-cb4313d14d.jsonl`

Sugya: שיטת רבי יוסי באנדרוגינוס (פב ע"ב -פג ע"ב) סוגיה :218 (`sugya-0234`)

[Menachmiyot PDF](https://assets.talmudyerushalmi.com/documents/research/bavli_yevamot.pdf)

Start: `{'offset': 0, 'ref': 'Yevamot 82b:12'}`; exclusive end: `{'offset': 4, 'ref': 'Yevamot 83b:6'}`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "pending", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**יבמות 82b:12**

<div dir="rtl">אמר רב</div>

**יבמות 83a:1**

<div dir="rtl">ליתא למתניתין מקמי ברייתא דתניא רבי יוסי אומר אנדרוגינוס בריה בפני עצמה הוא ולא הכריעו בו חכמים אם זכר אם נקבה</div>

**יבמות 83a:2**

<div dir="rtl">אדרבה ליתא לברייתא מקמי מתניתין מדשבקיה רבי יוסי לבר זוגיה ש&quot;מ הדר ביה</div>

**יבמות 83a:3**

<div dir="rtl">ושמואל אמר ליתא לברייתא מקמי מתניתין אדרבה ליתא למתניתין מקמי ברייתא דהא שמעינן ליה לשמואל דחייש ליחידאה הני מילי כי לא מתעקרא מתניתין אבל כי מתעקרא מתניתין לא חייש</div>

**יבמות 83a:4**

<div dir="rtl">אמרי בי רב משמיה דרב הלכה כרבי יוסי באנדרוגינוס ובהרכבה ושמואל אמר בקושי ובקידוש</div>

**יבמות 83a:5**

<div dir="rtl">אנדרוגינוס הא דאמרן הרכבה דתנן אין נוטעין ואין מבריכין ואין מרכיבין ערב שביעית פחות משלשים יום לפני ראש השנה ואם נטע והבריך והרכיב יעקור רבי יהודה אומר כל הרכבה שאינה קולטת בשלשה ימים שוב אינה קולטת רבי יוסי ור&#x27; שמעון אומרים שתי שבתות</div>

**יבמות 83a:6**

<div dir="rtl">ואמר ר&quot;נ אמר רבה בר אבוה לדברי האומר שלשים צריך שלשים ושלשים לדברי האומר שלשה צריך שלשה ושלשים לדברי האומר שתי שבתות צריך שתי שבתות ושלשים</div>

**יבמות 83a:7**

<div dir="rtl">ושמואל אמר בקושי וקידוש קושי דתנן</div>

**יבמות 83a:8**

<div dir="rtl">כמה יהא קישויה ר&quot;מ אומר או ארבעים או חמשים יום רבי יהודה אומר דייה חדשה רבי יוסי ור&#x27; שמעון אומרים אין קישוי יותר משתי שבתות</div>

**יבמות 83a:9**

<div dir="rtl">קידוש דתנן המסכך גפנו על גבי תבואתו של חברו הרי זה קדש וחייב באחריותו דברי רבי מאיר רבי יוסי ורבי שמעון אומרים</div>

**יבמות 83b:1**

<div dir="rtl">אין אדם אוסר דבר שאינו שלו</div>

**יבמות 83b:2**

<div dir="rtl">איבעיא להו באנדרוגינוס מה לי אמר שמואל ת&quot;ש דאמר שמואל לרב ענן ליתא לברייתא מקמי מתני&#x27;</div>

**יבמות 83b:3**

<div dir="rtl">הרכבה מה לי אמר שמואל תא שמע דא&quot;ל שמואל לרב ענן תני כמאן דאמר שלשה ושלשים</div>

**יבמות 83b:4**

<div dir="rtl">קושי מה לי אמר רב תיקו</div>

**יבמות 83b:5**

<div dir="rtl">קידוש מה לי אמר רב אמר רב יוסף ת&quot;ש דאמר רב הונא אמר רב אין הלכה כרבי יוסי אמר ליה אביי מאי חזית דסמכת אהא סמוך אהא דאמר רב אדא אמר רב הלכה כרבי יוסי אמרי בי רב מנו רב הונא ורב הונא אמר אין הלכה:</div>

**יבמות 83b:6**

<div dir="rtl">רבי</div>

</details>

Previous unit edge (יבמות 82b:11):

<div dir="rtl">בין למר בין למר מפשט פשיטא ליה איכא בינייהו סקילה משני מקומות דמר סבר חייבין עליו סקילה משני מקומות ומר סבר כזכר</div>

Next unit edge (יבמות 83b:6):

<div dir="rtl">יהודה אומר טומטום וכו&#x27;: א&quot;ר אמי מאי עביד ליה רבי יהודה לטומטום דבירי דאותבוה אבי כורסיה ואיקרע ואוליד שבע בנין ור&#x27; יהודה א&quot;ל חזר על בניו מאין הם</div>

## QA-013 — Yevamot — unit 285

Selection: three-quarter

Edition: Wikisource Talmud Bavli

Record: `bavli.56b0c55f916a5afb2b86`

Reference: יבמות 100b:7–יבמות 100b:20 — [Open source](https://www.sefaria.org/Yevamot_100b:7)

JSONL line: 285 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/bavli-yevamot-wikisource-talmud-bavli-cb4313d14d.jsonl`

Sugya: עשרה כהנים ופירש אחד מהם ובעל (ק ע"ב) סוגיה :269 (`sugya-0285`)

[Menachmiyot PDF](https://assets.talmudyerushalmi.com/documents/research/bavli_yevamot.pdf)

Start: `{'offset': 0, 'ref': 'Yevamot 100b:7'}`; exclusive end: `{'offset': 0, 'ref': 'Yevamot 101a:1'}`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "pending", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**יבמות 100b:7**

<div dir="rtl">אמר שמואל עשרה כהנים עומדים ופירש אחד מהם ובעל הולד שתוקי מאי שתוקי אילימא שמשתקים אותו מנכסי אביו פשיטא מי ידעינן אבוה מנו אלא שמשתקין אותו מדין כהונה</div>

**יבמות 100b:8**

<div dir="rtl">מאי טעמא אמר קרא (במדבר כה, יג) והיתה לו ולזרעו אחריו בעינן זרעו מיוחס אחריו וליכא</div>

**יבמות 100b:9**

<div dir="rtl">מתקיף לה רב פפא אלא מעתה גבי אברהם דכתיב (בראשית יז, ז) להיות לך לאלהים ולזרעך אחריך התם מאי קא מזהר ליה רחמנא הכי קאמר ליה לא תנסב עובדת כוכבים ושפחה דלא ליזיל זרעך בתרה</div>

**יבמות 100b:10**

<div dir="rtl">מיתיבי ראשון ראוי להיות כהן גדול והא בעינן זרעו מיוחס אחריו וליכא זרעו מיוחס אחריו דרבנן וקרא אסמכתא בעלמא וכי גזור רבנן בזנות בנשואין לא גזור רבנן</div>

**יבמות 100b:11**

<div dir="rtl">ובזנות מי גזור רבנן והתנן מי שלא שהתה אחר בעלה שלשה חדשים ונשאת וילדה</div>

**יבמות 100b:12**

<div dir="rtl">מאי אחר בעלה אילימא אחר מיתת בעלה אימא סיפא הוא אונן עליהם והם אוננים עליו בשלמא הוא אונן עליהם משכחת לה בנשואין דשני וליקוט עצמות דקמא אלא הם אוננים עליו היכי משכחת לה קמא הא מית ליה</div>

**יבמות 100b:13**

<div dir="rtl">ואלא בגרושה ומאי אחר בעלה אחר גט בעלה אימא סיפא הוא אין מטמא להם והם אינן מטמאין לו בשלמא הן אין מטמאין לו לחומרא דכל חד וחד דלמא לאו בריה הוא אלא הוא אין מטמא להם אמאי</div>

**יבמות 100b:14**

<div dir="rtl">בשלמא לשני לא ליטמי ליה אלא לראשון ליטמי ליה ממה נפשך אי בריה הוא שפיר קא מטמא ליה ואי בר בתרא הוא שפיר קא מטמא ליה דחלל הוא</div>

**יבמות 100b:15**

<div dir="rtl">אלא לאו בזנות ומאי אחר בעלה אחר בועלה וקתני סיפא עולה במשמר של זה ושל זה ותיובתא דשמואל</div>

**יבמות 100b:16**

<div dir="rtl">אמר רב שמעיא בממאנת</div>

**יבמות 100b:17**

<div dir="rtl">ממאנת מי קא ילדה והתני רב ביבי קמיה דרב נחמן שלש נשים משמשות במוך קטנה מעוברת ומניקה קטנה שמא תתעבר ותמות מעוברת שמא תעשה עוברה סנדל מניקה שמא תגמול את בנה וימות ואיזו היא קטנה מבת אחת עשרה שנה ויום אחד עד בת שתים עשרה שנה ויום אחד פחות מיכן או יתר על כן משמשת כדרכה והולכת דברי רבי מאיר</div>

**יבמות 100b:18**

<div dir="rtl">וחכמים אומרים אחת זו ואחת זו משמשת כדרכה והולכת ומן השמים ירחמו שנאמר (תהלים קטז, ו) שומר פתאים ה&#x27;</div>

**יבמות 100b:19**

<div dir="rtl">משכחת לה בקידושי טעות וכדרב יהודה אמר שמואל דאמר רב יהודה אמר שמואל משום רבי ישמעאל (במדבר ה, יג) והיא לא נתפשה אסורה הא נתפשה מותרת</div>

**יבמות 100b:20**

<div dir="rtl">ויש לך אחרת שאף על פי שלא נתפשה מותרת ואי זו זו שקדושיה קידושי טעות שאפילו בנה מורכב לה על כתפה ממאנת והולכת לה:</div>

</details>

Previous unit edge (יבמות 100b:6):

<div dir="rtl">גמ׳ דוקא מיחלץ והדר יבומי אבל יבומי ברישא לא דקא פגע ביבמה לשוק</div>

Next unit edge (יבמות 101a:1):

<div dir="rtl">היו שניהם כהנים וכו&#x27;: תנו רבנן הכה זה וחזר והכה זה קלל זה וחזר וקלל זה קלל שניהם בבת אחת הכה שניהם בבת אחת חייב רבי יהודה אומר בבת אחת חייב בזה אחר זה פטור</div>

## QA-014 — Yevamot — unit 307

Selection: Heading daf differs from the opening source segment

Edition: Wikisource Talmud Bavli

Record: `bavli.fbf596d410bdb9dafded`

Reference: יבמות 105a:22–יבמות 105b:12 — [Open source](https://www.sefaria.org/Yevamot_105a:22)

JSONL line: 307 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/bavli-yevamot-wikisource-talmud-bavli-cb4313d14d.jsonl`

Sugya: אאא (קה ע"ב) סוגיה :291 (`sugya-0307`)

[Menachmiyot PDF](https://assets.talmudyerushalmi.com/documents/research/bavli_yevamot.pdf)

Start: `{'offset': 0, 'ref': 'Yevamot 105a:22'}`; exclusive end: `{'offset': 0, 'ref': 'Yevamot 105b:13'}`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "pending", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**יבמות 105a:22**

<div dir="rtl">חרש שנחלץ וכו&#x27;:</div>

**יבמות 105b:1**

<div dir="rtl">אמר רב יהודה אמר רב זו דברי ר&#x27; מאיר אבל חכמים אומרים אין חליצת קטן כלום:</div>

**יבמות 105b:2**

<div dir="rtl">קטנה שחלצה וכו&#x27;: אמר רב יהודה אמר רב זו דברי ר&quot;מ דאמר איש כתוב בפרשה ומקשינן אשה לאיש</div>

**יבמות 105b:3**

<div dir="rtl">אבל חכמים אומרים איש כתיב בפרשה אשה בין גדולה בין קטנה</div>

**יבמות 105b:4**

<div dir="rtl">מאן חכמים רבי יוסי היא דר&#x27; חייא ור&#x27; שמעון בר רבי הוו יתבי פתח חד מינייהו ואמר המתפלל צריך שיתן עיניו למטה שנאמר (מלכים א ט, ג) והיו עיני ולבי שם כל הימים</div>

**יבמות 105b:5**

<div dir="rtl">וחד אמר עיניו למעלה שנאמר (איכה ג, מא) נשא לבבנו אל כפים אדהכי אתא ר&#x27; ישמעאל בר&#x27; יוסי לגבייהו אמר להו במאי עסקיתו אמרו ליה בתפלה אמר להו כך אמר אבא המתפלל צריך שיתן עיניו למטה ולבו למעלה כדי שיתקיימו שני מקראות הללו</div>

**יבמות 105b:6**

<div dir="rtl">אדהכי אתא רבי למתיבתא אינהו דהוו קלילי יתיבו בדוכתייהו רבי ישמעאל ברבי יוסי אגב יוקריה הוה מפסע ואזיל</div>

**יבמות 105b:7**

<div dir="rtl">אמר ליה אבדן מי הוא זה שמפסע על ראשי עם קדוש אמר ליה אני ישמעאל בר&#x27; יוסי שבאתי ללמוד תורה מרבי אמר ליה וכי אתה הגון ללמוד תורה מרבי</div>

**יבמות 105b:8**

<div dir="rtl">אמר ליה וכי משה היה הגון ללמוד תורה מפי הגבורה אמר ליה וכי משה אתה אמר ליה וכי רבך אלהים הוא אמר רב יוסף שקליה רבי למטרפסיה דקאמר ליה רבך ולא רבי</div>

**יבמות 105b:9**

<div dir="rtl">אדהכי אתיא יבמה לקמיה דרבי אמר ליה רבי לאבדן פוק בדקה לבתר דנפק אמר ליה ר&#x27; ישמעאל כך אמר אבא איש כתוב בפרשה אבל אשה בין גדולה בין קטנה</div>

**יבמות 105b:10**

<div dir="rtl">אמר ליה תא לא צריכת כבר הורה זקן קמפסע אבדן ואתי אמר ליה רבי ישמעאל בר&#x27; יוסי מי שצריך לו עם קדוש יפסע על ראשי עם קדוש מי שאין צריך לו עם קדוש היאך יפסע על ראשי עם קדוש</div>

**יבמות 105b:11**

<div dir="rtl">אמר ליה רבי לאבדן קום בדוכתיך תאנא באותה שעה נצטרע אבדן וטבעו שני בניו ומאנו שתי כלותיו אמר רב נחמן בר יצחק בריך רחמנא דכספיה לאבדן בהאי עלמא</div>

**יבמות 105b:12**

<div dir="rtl">אמר ר&#x27; אמי מדבריו של ברבי נלמוד קטנה חולצת בפעוטות רבא אמר עד שתגיע לעונת נדרים והלכתא עד שתביא שתי שערות:</div>

</details>

Previous unit edge (יבמות 105a:21):

<div dir="rtl">ל&quot;ק כאן במוצצת כאן בשותת:</div>

Next unit edge (יבמות 105b:13):

<div dir="rtl">חלצה בשנים וכו&#x27;: אמר רב יוסף בר מניומי אמר רב נחמן אין הלכה כאותו הזוג והא אמר ר&quot;נ חדא זימנא דאמר רב יוסף בר מניומי אמר רב נחמן חליצה בשלשה</div>

## QA-015 — Yevamot — unit 380

Selection: closing

Edition: Wikisource Talmud Bavli

Record: `bavli.bd921a8481b82ce6fd98`

Reference: יבמות 122b:11–יבמות 122b:12 — [Open source](https://www.sefaria.org/Yevamot_122b:11)

JSONL line: 380 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/bavli-yevamot-wikisource-talmud-bavli-cb4313d14d.jsonl`

Sugya: סיום המסכת (קכב ע"ב) סוגיה :364 (`sugya-0380`)

[Menachmiyot PDF](https://assets.talmudyerushalmi.com/documents/research/bavli_yevamot.pdf)

Start: `{'offset': 0, 'ref': 'Yevamot 122b:11'}`; exclusive end: `{'offset': 39, 'ref': 'Yevamot 122b:12'}`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "pending", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**יבמות 122b:11**

<div dir="rtl">אמר רבי אלעזר אמר רבי חנינא תלמידי חכמים מרבים שלום בעולם שנאמר (ישעיהו נד, יג) וכל בניך למודי ה&#x27; ורב שלום בניך:</div>

**יבמות 122b:12**

<div dir="rtl">הדרן עלך האשה בתרא וסליקא לה מסכת יבמות</div>

</details>

Previous unit edge (יבמות 122b:10):

<div dir="rtl">ובמאי קמיפלגי מר סבר כיון דאיכא כתובה למשקל כדיני ממונות דמי ומר סבר כיון דקא שרינן אשת איש לעלמא כדיני נפשות דמי</div>

## QA-016 — Mishnah Kiddushin — unit 1

Selection: opening

Edition: Mishnah based on the Kaufmann manuscript, edited by Dan Be'eri

Record: `mishnah.770fad5d171d6682d5d8`

Reference: משנה קידושין 1:1 — [Open source](https://www.sefaria.org/Mishnah_Kiddushin_1:1)

JSONL line: 1 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/mishnah-mishnah-kiddushin-mishnah-based-on-the-kau-b8ec353716.jsonl`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "not_applicable", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**משנה קידושין 1:1**

<div dir="rtl">א<br>הָאִשָּׁה נִקְנֵית בִּשְׁלוֹשָׁה דְרָכִים,<br>וְקוֹנָה אֶת עַצְמָהּ בִּשְׁתֵּי דְרָכִים:<br>נִקְנֵית בַּכֶּסֶף, וּבִשְׁטָר, וּבַבִּיאָה.<br>בַּכֶּסֶף, בֵּית שַׁמַּי אוֹמְרִים:<br>בְּדִינָר, וּבְשׁוֹוֶה דִינָר.<br>וּבֵית הֶלֵּל אוֹמְרִים:<br>בִּפְרוּטָה, וּבְשׁוֹוֶה פְרוּטָה.<br>וְכַמָּה הִיא פְרוּטָה?<br>אֶחָד מִשְּׁמוֹנָה בְאִסָּר הָאִיטַלְקִי.<br>וְקוֹנָה אֶת עַצְמָהּ בְּגֵט וּבְמִיתַת הַבַּעַל.<br>הַיְבָמָה נִקְנֵית בַּבִּיאָה,<br>וְקוֹנָה אֶת עַצְמָהּ בַּחֲלִיצָה, וּבְמִיתַת הַיָּבָם.</div>

</details>

Next unit edge (משנה קידושין 1:2):

<div dir="rtl">ב
עֶבֶד עִבְרִי נִקְנֶה בַכֶּסֶף וּבִשְׁטָר,
וְקוֹנֶה אֶת עַצְמוֹ בַשָּׁנִים, וּבַיּוֹבֵל, וּבְגִרְעוֹן כֶּסֶף.
יְתֵרָה עָלָיו הָאָמָה הָעִבְרִיָּה,
שֶׁהִיא קוֹנָה אֶת עַצְמָהּ בְּסִימָנִים.
וְהַנִּרְצָע נִקְנֶה בִרְצִיעָה,
וְקוֹנֶה אֶת עַצְמוֹ בַיּוֹבֵל, וּבְמִיתַת הָאָדוֹן.</div>

## QA-017 — Mishnah Kiddushin — unit 12

Selection: quarter

Edition: Mishnah based on the Kaufmann manuscript, edited by Dan Be'eri

Record: `mishnah.3293009728384bcce1ed`

Reference: משנה קידושין 2:2 — [Open source](https://www.sefaria.org/Mishnah_Kiddushin_2:2)

JSONL line: 12 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/mishnah-mishnah-kiddushin-mishnah-based-on-the-kau-b8ec353716.jsonl`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "not_applicable", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**משנה קידושין 2:2**

<div dir="rtl">ב<br>&quot;הִתְקַדְּשִׁי לִי בְכוֹס זֶה שֶׁלַּיַּיִן&quot;,<br>וְנִמְצָא שֶׁלִּדְבַשׁ;<br>&quot;שֶׁלִּדְבַשׁ&quot;, וְנִמְצָא שֶׁלַּיַּיִן;<br>&quot;בְּדִינָר זֶה שֶׁלַּכֶּסֶף&quot;, נִמְצָא שֶׁלַּזָּהָב;<br>&quot;שֶׁלַּזָּהָב&quot;, וְנִמְצָא שֶׁלַּכֶּסֶף;<br>&quot;עַל מְנָת שֶׁאֲנִי עָנִי&quot;, וְנִמְצָא עָשִׁיר; &lt;שני&gt;<br>&quot;עָשִׁיר&quot;, וְנִמְצָא עָנִי,<br>אֵינָה מְקֻדֶּשֶׁת.<br>רְבִּי שִׁמְעוֹן אוֹמֵר:<br>אִם הִטְעָהּ לִשְׁבָח,<br>הֲרֵי זוֹ מְקֻדֶּשֶׁת.</div>

</details>

Previous unit edge (משנה קידושין 2:1):

<div dir="rtl">א
הָאִישׁ מְקַדֵּשׁ בּוֹ וּבִשְׁלוּחוֹ,
וְהָאִשָּׁה מִתְקַדֶּשֶׁת בָּהּ וּבִשְׁלוּחָהּ.
הָאִישׁ מְקַדֵּשׁ אֶת בִּתּוֹ כְּשֶׁהִיא נַעֲרָה
בוֹ וּבִשְׁלוּחוֹ.
הָאוֹמֵר לָאִשָּׁה:
&quot;הִתְקַדְּשִׁי לִי בִתְמָרָה זוֹ&quot;,
&quot;הִתְקַדְּשִׁי לִי בָזוֹ&quot;,
&quot;הִתְקַדְּשִׁי לִי בָזוֹ&quot;,
אִם יֵשׁ בְּאַחַת מֵהֶן שׁוֹוֶה פְרוּטָה, מְקֻדֶּשֶׁת,
וְאִם לָאו, אֵינָה מְקֻדֶּשֶׁת.
&quot;בָּזוֹ וּבָזוֹ וּבָזוֹ&quot;,
אִם יֵשׁ בְּכֻלָּם שׁוֹוֶה פְרוּטָה, מְקֻדֶּשֶׁת,
וְאִם לָאו, אֵינָה מְקֻדֶּשֶׁת.
הָיְתָה אוֹכֶלֶת רִאשׁוֹנָה רִאשׁוֹנָה,
אֵינָה מְקֻדֶּשֶׁת,
עַד שֶׁיְּהֵא בְאַחַת מֵהֶן שׁוֹוֶה פְרוּטָה.</div>

Next unit edge (משנה קידושין 2:3):

<div dir="rtl">ג
&quot;עַל מְנָת שֶׁאֲנִי כֹהֵן&quot;, וְנִמְצָא לֵוִי; &lt;שני&gt;
&quot;לֵוִי&quot;, וְנִמְצָא כֹהֵן;
&quot;נָתִין&quot;, וְנִמְצָא מַמְזֵר;
&quot;מַמְזֵר&quot;, וְנִמְצָא נָתִין;
&quot;בֶּן עִיר&quot;, וְנִמְצָא בֶן כְּרַךְ;
&quot;בֶּן כְּרַךְ&quot;, וְנִמְצָא בֶן עִיר;
&quot;עַל מְנָת שֶׁבֵּיתִי קָרוֹב לַמַּרְחֵץ&quot;, וְנִמְצָא רָחוֹק;
&quot;רָחוֹק&quot;, וְנִמְצָא קָרוֹב;
&quot;עַל מְנָת שֶׁיֶּשׁ לִי בַת אוֹ שִׁפְחָה גַדֶּלֶת&quot;, וְאֵין לוֹ;
&quot;עַל מְנָת שֶׁאֵין לִי&quot;, וְיֶשׁ לוֹ;
&quot;עַל מְנָת שֶׁיֶּשׁ לִי בָּנִים&quot;, וְאֵין לוֹ;
עַל מְנָת שֶׁאֵין לוֹ, וְיֶשׁ לוֹ;
וְעַל כֻּלָּם, אַף עַל פִּי שֶׁאָמְרָה:
&quot;בְּלִבִּי הָיָה לְהִתְקַדֵּשׁ לוֹ אַף עַל פִּי כֵן&quot;,
אֵינָה מְקֻדֶּשֶׁת.
וְכֵן שֶׁהִטְעַתּוּ.</div>

## QA-018 — Mishnah Kiddushin — unit 24

Selection: middle

Edition: Mishnah based on the Kaufmann manuscript, edited by Dan Be'eri

Record: `mishnah.f8afe038e936ae01a132`

Reference: משנה קידושין 3:4 — [Open source](https://www.sefaria.org/Mishnah_Kiddushin_3:4)

JSONL line: 24 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/mishnah-mishnah-kiddushin-mishnah-based-on-the-kau-b8ec353716.jsonl`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "not_applicable", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**משנה קידושין 3:4**

<div dir="rtl">ד<br>רְבִּי מֵאִיר אוֹמֵר:<br>כָּל תְּנַי שֶׁאֵינוּ כִתְנַאי בְּנֵי גָד וּבְנֵי רְאוּבֵן,<br>אֵינוּ תְנַי, שֶׁנֶּאֱמַר: (במדבר לב,כט-ל)<br>&quot;וַיֹּאמֶר מֹשֶׁה אֲלֵהֶם:<br>אִם יַעַבְרוּ בְנֵי גָד וּבְנֵי רְאוּבֵן אִתְּכֶם אֶת הַיַּרְדֵּן,<br>כָּל חָלוּץ לַמִּלְחָמָה לִפְנֵי יי,<br>וְנִכְבְּשָׁה הָאָרֶץ לִפְנֵיכֶם,<br>וּנְתַתֶּם לָהֶם אֶת אֶרֶץ הַגִּלְעָד לַאֲחֻזָּה.<br>וְאִם לֹא יַעַבְרוּ חֲלוּצִים אִתְּכֶם,<br>וְנֹאחֲזוּ בְתֹכְכֶם בְּאֶרֶץ כְּנָעַן.&quot;<br>רְבִּי חֲנַנְיָה בֶן גַּמְלִיאֵל אוֹמֵר:<br>צֹרֶךְ הָיָה הַדָּבָר לוֹמַר, שֶׁאִלְמָלֵא כֵן,<br>יֵשׁ בְּמַשְׁמַע שֶׁאַף בְּאֶרֶץ כְּנַעַן לֹא הֻנְחָלוּ. &lt;הוּנַּח לוֹ&gt;</div>

</details>

Previous unit edge (משנה קידושין 3:3):

<div dir="rtl">ג
&quot;עַל מְנָת שֶׁיֶּשׁ לִי בֵית כּוֹר עָפָר&quot;,
הֲרֵי זוֹ מְקֻדֶּשֶׁת וְיֶשׁ לוֹ.
&quot;עַל מְנָת שֶׁיֶּשׁ לִי בִמְקוֹם פְּלוֹנִי&quot;,
אִם יֵשׁ לוֹ בְאוֹתוֹ הַמָּקוֹם, מְקֻדֶּשֶׁת,
וְאִם לָאו, אֵינָה מְקֻדֶּשֶׁת.
&quot;עַל מְנָת שֶׁאַרְאֵךְ בֵּית כּוֹר עָפָר&quot;,
הֲרֵי זוֹ מְקֻדֶּשֶׁת וְיַרְאֶנָּה.
הֶרְאָהּ בַּבִּקְעָה, אֵינָה מְקֻדֶּשֶׁת.</div>

Next unit edge (משנה קידושין 3:5):

<div dir="rtl">ה
הַמְקַדֵּשׁ אֶת הָאִשָּׁה וְאָמַר:
&quot;סָבוּר הָיִיתִי שֶׁהִיא כֹהֶנֶת&quot;,
וַהֲרֵי הִיא לְוִיָּה;
&quot;לְוִיָּה&quot;, וַהֲרֵי הִיא כֹהֶנֶת;
&quot;עֲנִיָּה&quot;, וַהֲרֵי הִיא עֲשִׁירָה;
&quot;עֲשִׁירָה&quot;, וַהֲרֵי הִיא עֲנִיָּה,
הֲרֵי זוֹ מְקֻדֶּשֶׁת,
מִפְּנֵי שֶׁלֹּא הִטְעַתּוּ.
ו
הָאוֹמֵר לָאִשָּׁה:
&quot;הֲרֵי אַתְּ מְקֻדֶּשֶׁת לִי לְאַחַר שֶׁאֶתְגַּיֵּר&quot;,
וּ&quot;לְאַחַר שֶׁתִּתְגַּיְּרִי&quot;,
&quot;לְאַחַר שֶׁאֶשְׁתַּחְרֵר&quot;,
וּ&quot;לְאַחַר שֶׁתִּשְׁתַּחְרְרִי&quot;,
&quot;לְאַחַר שֶׁיָּמוּת בַּעְלִיךְ&quot;,
אוֹ &quot;לְאַחַר שֶׁיַּחֲלֹץ לִיךְ יְבָמִיךְ&quot;,
אֵינָה מְקֻדֶּשֶׁת.
וְכֵן הָאוֹמֵר לַחֲבֵרוֹ:
&quot;אִם יָלְדָה אִשְׁתָּךְ נְקֵבָה,
הֲרֵי הִיא מְקֻדֶּשֶׁת לִי&quot;,
לֹא אָמַר כְּלוּם.
(אִם הָיְתָה אֵשֶׁת חֲבֵרוֹ מְעֻבֶּרֶת וְהֻכַּר עוֹבָרָהּ,
דְּבָרָיו קַיָּמִין,
וְאִם יָלְדָה נְקֵבָה, מְקֻדֶּשֶׁת.) &lt;ליתא בכ&quot;י קאופמן&gt;</div>

## QA-019 — Mishnah Kiddushin — unit 35

Selection: three-quarter

Edition: Mishnah based on the Kaufmann manuscript, edited by Dan Be'eri

Record: `mishnah.8536fb882769bf78dd4e`

Reference: משנה קידושין 4:2 — [Open source](https://www.sefaria.org/Mishnah_Kiddushin_4:2)

JSONL line: 35 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/mishnah-mishnah-kiddushin-mishnah-based-on-the-kau-b8ec353716.jsonl`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "not_applicable", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**משנה קידושין 4:2**

<div dir="rtl">ב<br>וְאֵלּוּ הֵן הַשַּׁתּוּקֵי?<br>כָּל שֶׁהוּא מַכִּיר אֶת אִמּוֹ,<br>וְאֵינוּ מַכִּיר אֶת אָבִיו.<br>אֲסֻפֵּי?<br>כָּל שֶׁנֶּאֱסַף מִן הַשּׁוּק,<br>וְאֵינוּ מַכִּיר לֹא אֶת אָבִיו וְלֹא אֶת אִמּוֹ.<br>אַבָּא שָׁאוּל הָיָה קוֹרֵא לְשַׁתּוּקֵי בַּדּוּקֵי.</div>

</details>

Previous unit edge (משנה קידושין 4:1):

<div dir="rtl">א
עֲשָׂרָה יֹחָסִים עָלוּ מִבָּבֶל:
כָּהֲנֵי, לְוִיֵּי, יִשְׂרְאֵלֵי,
חֲלָלֵי, גֵּרֵי, חֲרוֹרֵי,
מַמְזֵרֵי וּנְתִינֵי,
שַׁתּוּקֵי וַאֲסֻפֵּי.
כָּהֲנֵי, לְוִיֵּי וְיִשְׂרְאֵלֵי מֻתָּרִין לָבֹא זֶה בָזֶה.
לְוִיֵּי וְיִשְׂרְאֵלֵי, חֲלָלֵי, גֵּרֵי וַחֲרוֹרֵי,
מֻתָּרִין לָבֹא זֶה בָזֶה.
גֵּרֵי וַחֲרוֹרֵי, מַמְזֵרֵי וּנְתִינֵי, שַׁתּוּקֵי וַאֲסֻפֵּי,
מֻתָּרִין לָבֹא זֶה בָזֶה.</div>

Next unit edge (משנה קידושין 4:3):

<div dir="rtl">ג
כָּל הָאֲסוּרִים מִלָּבֹא בַקָּהָל,
מֻתָּרִין לָבֹא זֶה בָזֶה.
רְבִּי יְהוּדָה אוֹסֵר.
רְבִּי אֶלְעָזָר אוֹמֵר:
וַדָּאָן בְּוַדָּאָן,
מֻתָּר,
וַדָּאָן בִּסְפֵקָן, וּסְפֵקָן בְּוַדָּאָן, וּסְפֵקָן בִּסְפֵקָן,
אָסוּר.
אֵילּוּ הֵן הַסְּפֵקוֹת?
שַׁתּוּקִי, וַאֲסֻפֵּי, וְכוּתִי.</div>

## QA-020 — Mishnah Kiddushin — unit 47

Selection: closing

Edition: Mishnah based on the Kaufmann manuscript, edited by Dan Be'eri

Record: `mishnah.ca744c0920df2a46a968`

Reference: משנה קידושין 4:14 — [Open source](https://www.sefaria.org/Mishnah_Kiddushin_4:14)

JSONL line: 47 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/mishnah-mishnah-kiddushin-mishnah-based-on-the-kau-b8ec353716.jsonl`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "not_applicable", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**משנה קידושין 4:14**

<div dir="rtl">יו<br>רְבִּי יְהוּדָה אוֹמֵר:<br>לֹא יִרְעֶה רְוָק בְּהֵמָה,<br>וְלֹא יִישְׁנוּ שְׁנֵי רְוָקִים בְּטַלֵּת אַחַת; &lt;אחד&gt;<br>וַחֲכָמִים מַתִּירִין.<br>כָּל שֶׁעִסְקוֹ עִם הַנָּשִׁים,<br>לֹא יִתְיַחֵד עִם הַנָּשִׁים.<br>וְלֹא יְלַמֵּד אָדָם אֶת בְּנוֹ אֻמָּנוּת בֵּין הַנָּשִׁים.<br>&lt;ליתא בכ&quot;י קאופמן. וראה להלן יט-כ&gt;<br>(רְבִּי מֵאִיר אוֹמֵר:<br>לְעוֹלָם יְלַמֵּד אָדָם אֶת בְּנוֹ אֻמָּנוּת נְקִיָּה וְקַלָּה,<br>וְיִתְפַּלֵּל לְמִי שֶׁהָעֹשֶׂר וְהַנְּכָסִים שֶׁלּוֹ.<br>שֶׁאֵין אֻמָּנוּת שֶׁאֵין בָּהּ עֲנִיּוּת וַעֲשִׁירוּת,<br>שֶׁלֹּא עֲנִיּוּת מִן הָאֻמָּנוּת,<br>וְלֹא עֲשִׁירוּת מִן הָאֻמָּנוּת,<br>אֶלָּא הַכֹּל לְפִי זְכוּתוֹ.<br>רְבִּי שִׁמְעוֹן בֶּן אֶלְעָזָר אוֹמֵר:<br>רָאִיתָ מִיָּמֶיךָ חַיָּה וָעוֹף שֶׁיֵּשׁ לָהֶם אֻמָּנוּת?<br>וְהֵן מִתְפַּרְנְסִין שֶׁלֹּא בְצַעַר;<br>וַהֲלֹא לֹא נִבְרְאוּ אֶלָּא לְשַׁמְּשֵׁנִי,<br>וַאֲנִי נִבְרֵאתִי לְשַׁמֵּשׁ אֶת קוֹנִי,<br>אֵינוּ דִין שֶׁאֶתְפַּרְנֵס שֶׁלֹּא בְצַעַר?<br>אֶלָּא שֶׁהֲרֵעוֹתִי מַעֲשַׂי וְקִפַּחְתִּי אֶת פַּרְנָסָתִי.<br>אַבָּא גֻרְיָן אִישׁ צַיְדָּן אוֹמֵר מִשֵּׁם אַבָּא גֻרְיָא:)<br>יז<br>רְבִּי מֵאִיר אוֹמֵר:<br>לֹא יְלַמֵּד אָדָם אֶת בְּנוֹ חַמָּר, גַּמָּל,<br>סַפָּר, סַפָּן, חַנְוָנִי וְרוֹעֶה,<br>מִפְּנֵי שֶׁאֻמָּנוּתָן אֻמָּנוּת לֶסְטִים.<br>יח<br>רְבִּי מֵאִיר אוֹמֵר:<br>לְעוֹלָם לֹא יְלַמֵּד אָדָם אֶת בְּנוֹ<br>אֶלָּא מִכָּל מָקוֹם שֶׁאָדָם מִתְפַּרְנֵס.<br>אַשְׁרֵי מִי שֶׁלָּמַד אֻמָּנוּת קְטַנָּה,<br>לִהְיוֹת מִתְפַּרְנֵס מִמֶּנָּה,<br>וְרוּחַ הַבְּרִיּוֹת נוֹחָה מִמֶּנָּה.<br>&lt;ליתא בכ&quot;י קאופמן&gt;<br>(רְבִּי יְהוּדָה אוֹמֵר מִשְּׁמוֹ:<br>הַחַמָּרִין רֻבָּן רְשָׁעִים,<br>וְהַגַּמָּלִין רֻבָּן כְּשֵׁרִים,<br>הַסַּפָּנִין רֻבָּן חֲסִידִים;<br>טוֹב שֶׁבָּרוֹפְאִים, לְגֵיהִנָּם,<br>וְהַכָּשֵׁר שֶׁבַּטַּבָּחִים שֻׁתָּפוֹ שֶׁלַּעֲמָלֵק.)<br>יט<br>רְבִּי יְהוּדָה אוֹמֵר:<br>לְעוֹלָם לֹא יְלַמֵּד אָדָן אֶת בְּנוֹ<br>אֶלָּא אֻמָּנוּת נְקִיָּה וְקַלָּה,<br>שֶׁאֵין לָךְ אֻמָּנוּת שֶׁאֵין בָּהּ עֲנִיִּים וַעֲשִׁירִים,<br>אֶלָּא הַכֹּל לְפִי זְכוּתוֹ שֶׁלָּאָדָן.<br>כ<br>הוּא הָיָה אוֹמֵר:<br>הֲרָאִיתָ מִיָּמֶיךָ אֲרִי סַבָּל,<br>צְבִי קַיָּץ, שׁוּעָל חַנְוָנִי, זְאֵב גּוֹדֵר גְּדֵרוֹת?<br>וַהֲרֵי הַדְּבָרִים קַל וָחֹמֶר: &lt;קול&gt;<br>וּמָה אִם אֵלּוּ שֶׁנִּבְרְאוּ שֶׁלֹּא לְשַׁמֵּשׁ אֶת קוֹנָן,<br>הֲרֵי הֵן מִתְפַּרְנְסִים שֶׁלֹּא בְצַעַר,<br>אֲנִי, שֶׁנִּבְרֵאתִי לְשַׁמֵּשׁ אֶת קוֹנִי,<br>אֵינוּ דִין שֶׁתְּהֵא פַרְנָסָתִי שֶׁלֹּא בְצַעַר?<br>וּמִי גָרַם לִי לִהְיוֹת מִתְפַּרְנֵס בְּצַעַר?<br>הֱוֵי אוֹמֵר, חֲטָאַי,<br>לְפִי שֶׁהֵרַעְתִּי אֶת מַעֲשַׂי וְקִפַּחְתִּי אֶת פַּרְנָסָתִי.<br>[כא]<br>אָמַר לָהֶם רְבִּי נְהוֹרַי:<br>מַנִּיחַ אֲנִי כָל אֻמָּנוּת שֶׁבָּעוֹלָם, &lt;את כל&gt;<br>וְאֵינִי מְלַמֵּד אֶת בָּנַי אֶלָּא תוֹרָה,<br>כְּדֵי שֶׁיֹּאכְלוּ שְׂכַר עֲמָלָהּ בָּעוֹלָם הַזֶּה,<br>וְקֶרֶן קַיֶּמֶת לָהֶם לָעוֹלָם הַבָּא.<br>שֶׁאֵין לָךְ אֻמָּנוּת שֶׁעוֹמֶדֶת לָאָדָן<br>אֶלָּא בְנַעְרוּתוֹ בִלְבַד,<br>אֶלָּא אִם בָּא לִידֵי חֹלִי,<br>אוֹ לְמִדָּה שֶׁלְּיִסּוּרִין,<br>אוֹ יִכָּנֵס לִימֵי זִקְנָה,<br>וְאֵין יָכוֹל לַעֲמֹד בִּמְלַאכְתּוֹ,<br>נִמְצָא מֵת בְּרָעָב.<br>אֲבָל הַתּוֹרָה אֵינָה כֵן,<br>אֶלָּא מְשַׁמֶּרֶת אֶת הָאָדָם מִכָּל רַע בְּנַעְרוּתוֹ, &lt;אדם&gt;<br>וְנוֹתֶנֶת לוֹ אַחֲרִית וְתִקְוָה בְזִקְנוּתוֹ.<br>בְּנַעְרוּתוֹ מַה הוּא אוֹמֵר? (ישעיה מ,לא)<br>&quot;וְקוֹיֵ יי יַחֲלִיפוּ כֹחַ, יַעֲלוּ אֵבֶר כַּנְּשָׁרִים,<br>יָרוּצוּ וְלֹא יִיגָעוּ, יֵלְכוּ וְלֹא יִיעָפוּ. &quot;<br>בְּזִקְנוּתוֹ מַה הוּא אוֹמֵר? (תהלים צב,טו)<br>&quot;עוֹד יְנוּבוּן בְּשֵׂיבָה, דְּשֵׁנִים וְרַעֲנַנִּים יִהְיוּ.&quot;<br>[כב]<br>וְכֵן אַתְּ מוֹצֵא בְאָבִינוּ אַבְרָהָם,<br>שֶׁשִּׁמֵּר אֶת הַתּוֹרָה עַד שֶׁלֹּא בָאת לָעוֹלָם,<br>שֶׁנֶּאֱמַר: (בראשית כו,ה)<br>&quot;עֵקֶב אֲשֶׁר שָׁמַע אַבְרָהָם בְּקֹלִי,<br>וַיִּשְׁמֹר מִשְׁמַרְתִּי מִצְוֹתַי חֻקּוֹתַי וְתוֹרֹתָי&quot;.<br>[כג] &lt;הושלם מכ&quot;י פרמה&gt;<br>וְכֵן אַתְּ מוֹצֵא [בְאָבִינוּ אַבְרָהָם],<br>שֶׁבֵּרְכוֹ הַמָּקוֹם בָּרוּךְ הוּא בְּנַעְרוּתוֹ וּבְזִקְנוּתוֹ.<br>בְּנַעְרוּתוֹ [מַה הוּא אוֹמֵר? (בראשית יב,ב)<br>&quot;וְאֶעֶשְׂךָ לְגוֹי גָּדוֹל וַאֲבָרֶכְךָ,<br>וַאֲגַדְּלָה שְׁמֶךָ וֶהְיֵה בְּרָכָה.&quot;<br>בְּזִקְנוּתוֹ] מַה הוּא אוֹמֵר? (בראשית כד,א)<br>&quot;וְאַבְרָהָם זָקֵן בָּא בַּיָּמִים,<br>וַיי בֵּרַךְ אֶת אַבְרָהָם בַּכֹּל. &quot;<br>חסל מסכתא קידושין<br>חסל סדר נשים<br>סדר נזקים</div>

</details>

Previous unit edge (משנה קידושין 4:13):

<div dir="rtl">יה
לֹא יְלַמֵּד רְוָק סוֹפְרִים,
וְלֹא תְלַמֵּד אִשָּׁה סוֹפְרִים.
רְבִּי אֶלְעָזָר אוֹמֵר:
אַף מִי שֶׁאֵין עִמּוֹ אִשָּׁה,
לֹא יְלַמֵּד סוֹפְרִים.</div>

## QA-021 — Mishnah Yevamot — unit 1

Selection: opening

Edition: Mishnah based on the Kaufmann manuscript, edited by Dan Be'eri

Record: `mishnah.767218863d9804e0996e`

Reference: משנה יבמות 1:1 — [Open source](https://www.sefaria.org/Mishnah_Yevamot_1:1)

JSONL line: 1 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/mishnah-mishnah-yevamot-mishnah-based-on-the-kaufm-b97ad39a08.jsonl`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "not_applicable", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**משנה יבמות 1:1**

<div dir="rtl">א<br>חֲמֵשׁ עֶשְׂרֵה נָשִׁים פּוֹטְרוֹת צָרוֹתֵיהֶן וְצָרוֹת צָרוֹתֵיהֶן,<br>מִן הַחֲלִיצָה וּמִן הַיִּבּוּם, עַד סוֹף הָעוֹלָם:<br>בִּתּוֹ, וּבַת בִּתּוֹ, וּבַת בְּנוֹ;<br>וּבַת אִשְׁתּוֹ, וּבַת בִּתָּהּ, וּבַת בְּנָהּ;<br>חֲמוֹתוֹ, וְאֵם חֲמוֹתוֹ, וְאֵם חָמִיו;<br>וַאֲחוֹתוֹ, וַאֲחוֹת אִמּוֹ, וַאֲחוֹת אִשְׁתּוֹ,<br>וְאֵשֶׁת אָחִיו מֵאִמּוֹ,<br>וְאֵשֶׁת אָחִיו שֶׁלֹּא הָיָה בְעוֹלָמוֹ,<br>וְכַלָּתוֹ.<br>ב<br>הֲרֵי אֵלּוּ פוֹטְרוֹת צָרוֹתֵיהֶן וְצָרוֹת צָרוֹתֵיהֶן<br>מִן הַחֲלִיצָה וּמִן הַיִּבּוּם,<br>עַד סוֹף הָעוֹלָם.<br>וְכֻלָּן אִם מֵתוּ, אוֹ מֵאֵנוּ, אוֹ נִתְגָּרָשׁוּ,<br>אוֹ שֶׁנִּמְצְאוּ אַיְלוֹנִיּוֹת,<br>צָרוֹתֵיהֶן מֻתָּרוֹת.<br>אֵין אַתְּ יָכוֹל לוֹמַר בַּחֲמוֹתוֹ,<br>וְאֵם חֲמוֹתוֹ וְאֵם חָמִיו,<br>שֶׁנִּמְצְאוּ אַיְלוֹנִיּוֹת אוֹ שֶׁמֵּאֵנוּ.</div>

</details>

Next unit edge (משנה יבמות 1:2):

<div dir="rtl">ג
כֵּיצַד פּוֹטְרוֹת צָרוֹתֵיהֶן? &lt;צָרוֹתֵיהֶם&gt;
הָיְתָה בִתּוֹ אוֹ אַחַת מִכָּל הָעֲרָיוֹת הָאֵלּוּ נְשׂוּאָה לְאָחִיו,
וְלוֹ אִשָּׁה אַחֶרֶת, וּמֵת,
כַּשֵּׁם שֶׁבִּתּוֹ פְטוּרָה, כָּךְ צָרָתָהּ פְּטוּרָה.
הָלְכָה צָרַת בִּתּוֹ וְנִשֵּׂאת לְאָחִיו הַשֵּׁנִי,
וְלוֹ אִשָּׁה אַחֶרֶת, וּמֵת,
כַּשֵּׁם שֶׁצָּרַת בִּתּוֹ פְטוּרָה,
כָּךְ צָרַת צָרָתָהּ פְּטוּרָה, אֲפִלּוּ הֵן מֵאָה.
ד
כֵּיצַד אִם מֵתוּ הֵן, צָרוֹתֵיהֶן מֻתָּרוֹת? &lt;צָרוֹתֵיהֶם&gt;
הָיְתָה בִתּוֹ אוֹ אַחַת מִכָּל הָעֲרָיוֹת הָאֵלּוּ נְשׂוּאָה לְאָחִיו,
וְלוֹ אִשָּׁה אַחֶרֶת,
מֵתָה בִתּוֹ, אוֹ נִתְגָּרָשָׁה, וְאַחַר כָּךְ מֵת אָחִיו,
צָרָתָהּ מֻתֶּרֶת.
וְכָל הַיְכוּלָה לְמָאֵן וְלֹא מֵאֵנָה,
צָרָתָהּ חוֹלֶצֶת וְלֹא מִתְיַבֶּמֶת.</div>

## QA-022 — Mishnah Yevamot — unit 32

Selection: quarter

Edition: Mishnah based on the Kaufmann manuscript, edited by Dan Be'eri

Record: `mishnah.2eefcfc7aeb5de760efb`

Reference: משנה יבמות 4:8 — [Open source](https://www.sefaria.org/Mishnah_Yevamot_4:8)

JSONL line: 32 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/mishnah-mishnah-yevamot-mishnah-based-on-the-kaufm-b97ad39a08.jsonl`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "not_applicable", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**משנה יבמות 4:8**

<div dir="rtl">ח<br>הַחוֹלֵץ לִיבִמְתּוֹ,<br>וְנָשָׂא אָחִיו אֶת אֲחוֹתָהּ, וּמֵת,<br>חוֹלֶצֶת וְלֹא מִתְיַבֶּמֶת.<br>וְכֵן הַמְגָרֵשׁ אֶת אִשְׁתּוֹ,<br>וְנָשָׂא אָחִיו אֶת אֲחוֹתָהּ, וּמֵת,<br>הֲרֵי זוֹ פְטוּרָה.</div>

</details>

Previous unit edge (משנה יבמות 4:7):

<div dir="rtl">ו
הַחוֹלֵץ לִיבִמְתּוֹ,
הֲרֵי הוּא כְאֶחָד מִכָּל הָאַחִים בַּנַּחֲלָה.
אִם יֶשׁ אָב, הַנְּכָסִים שֶׁלָּאָב.
הַכּוֹנֵס אֶת יְבִמְתּוֹ, זָכָה בְנִכְסֵי אָחִיו.
רְבִּי יְהוּדָה אוֹמֵר:
בֵּין כָּךְ וּבֵין כָּךְ, אִם יֶשׁ אָב, הַנְּכָסִים שֶׁלָּאָב.
ז
הַחוֹלֵץ לִיבִמְתּוֹ,
הוּא אָסוּר בִּקְרוֹבוֹתֶיהָ, וְהִיא אֲסוּרָה בִקְרוֹבָיו.
הוּא אָסוּר בְּאִמָּהּ, וּבְאֵם אִמָּהּ, וּבְאֵם אָבִיהָ,
וּבְבִתָּהּ, וּבְבַת בִּתָּהּ, וּבְבַת בְּנָהּ,
וּבַאֲחוֹתָהּ בִּזְמַן שֶׁהִיא קַיֶּמֶת.
הָאַחִין מֻתָּרִין.
וְהִיא אֲסוּרָה בְאָבִיו, וּבַאֲבִי אָבִיו,
וּבִבְנוֹ, וּבְבֶן בְּנוֹ,
בְּאָחִיו, וּבְבֶן אָחִיו.
מֻתָּר אָדָם בִּקְרוֹבַת צָרַת חֲלוּצָתוֹ,
וְאָסוּר בְּצָרַת קְרוֹבַת חֲלוּצָתוֹ.</div>

Next unit edge (משנה יבמות 4:9):

<div dir="rtl">ט
שׁוֹמֶרֶת יָבָם שֶׁקִּדֵּשׁ אָחִיו אֶת אֲחוֹתָהּ,
מִשֵּׁם רְבִּי יְהוּדָה בֶן בְּתִירָה אָמָרוּ:
אוֹמְרִים לוֹ:
הַמְתֵּן עַד שֶׁיַּעֲשֶׂה אָחִיךָ הַגָּדוֹל מַעֲשֶׂה!
חָלְצוּ אָחִים אוֹ כָנָסוּ,
יִכְנֹס אֶת אִשְׁתּוֹ.
מֵתָה הַיְבָמָה, יִכְנֹס.
מֵת הַיָּבָם, מוֹצִיא אֶת אִשְׁתּוֹ בַגֵּט,
וְאֶת אֵשֶׁת אָחִיו בַּחֲלִיצָה.</div>

## QA-023 — Mishnah Yevamot — unit 64

Selection: middle

Edition: Mishnah based on the Kaufmann manuscript, edited by Dan Be'eri

Record: `mishnah.03a24cef3c65631a55d4`

Reference: משנה יבמות 9:3 — [Open source](https://www.sefaria.org/Mishnah_Yevamot_9:3)

JSONL line: 64 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/mishnah-mishnah-yevamot-mishnah-based-on-the-kaufm-b97ad39a08.jsonl`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "not_applicable", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**משנה יבמות 9:3**

<div dir="rtl">ה<br>שְׁנִיּוֹת מִדִּבְרֵי סוֹפְרִים:<br>שְׁנִיָּה לַבַּעַל וְלֹא שְׁנִיָּה לַיָּבָם,<br>אֲסוּרָה לַבַּעַל וּמֻתֶּרֶת לַיָּבָם.<br>שְׁנִיָּה לַיָּבָם וְלֹא שְׁנִיָּה לַבַּעַל,<br>אֲסוּרָה לַיָּבָם וּמֻתֶּרֶת לַבַּעַל.<br>שְׁנִיָּה לָזֶה וְלָזֶה,<br>אֲסוּרָה לָזֶה וְלָזֶה.<br>אֵין לָהּ לֹא כְתֻבָּה, וְלֹא פֵרוֹת,<br>וְלֹא מְזוֹנוֹת, וְלֹא בְלָיוֹת,<br>וְהַוָּלֶד כָּשֵׁר, כּוֹפִין אוֹתוֹ לְהוֹצִיא.<br>אַלְמָנָה לְכֹהֵן גָּדוֹל,<br>גְּרוּשָׁה וַחֲלוּצָה לְכֹהֵן הֶדְיוֹט,<br>מַמְזֶרֶת וּנְתִינָה לְיִשְׂרָאֵל,<br>בַּת יִשְׂרָאֵל לַמַּמְזֵר וְלַנָּתִין,<br>וְיֵשׁ לָהֶן כְּתֻבָּה.</div>

</details>

Previous unit edge (משנה יבמות 9:2):

<div dir="rtl">ג
אֵלּוּ מֻתָּרוֹת לִיבִמֵיהֶן וַאֲסוּרוֹת לְבַעְלֵיהֶם:
כֹּהֵן גָּדוֹל שֶׁקִּדֵּשׁ אֶת הָאַלְמָנָה,
וְיֵשׁ לוֹ אָח כֹּהֵן הֶדְיוֹט;
כָּשֵׁר שֶׁנָּשָׂא חֲלָלָה,
וְיֵשׁ לוֹ אָח חָלָל;
יִשְׂרָאֵל שֶׁנָּשָׂא מַמְזֶרֶת,
וְיֵשׁ לוֹ אָח מַמְזֵר;
מַמְזֵר שֶׁנָּשָׂא יִשְׂרְאֵלִית,
וְיֵשׁ לוֹ אָח יִשְׂרָאֵל,
מֻתָּרוֹת לִיבִמֵיהֶן וַאֲסוּרוֹת לְבַעְלֵיהֶן.
ד
אֲסוּרוֹת לָאֵלּוּ וְלָאֵלּוּ:
כֹּהֵן גָּדוֹל שֶׁנָּשָׂא אֶת הָאַלְמָנָה,
וְיֵשׁ לוֹ אָח כֹּהֵן גָּדוֹל, אוֹ כֹהֵן הֶדְיוֹט;
כָּשֵׁר שֶׁנָּשָׂא חֲלָלָה,
וְיֵשׁ לוֹ אָח כָּשֵׁר;
יִשְׂרָאֵל שֶׁנָּשָׂא מַמְזֶרֶת,
וְיֵשׁ לוֹ אָח יִשְׂרָאֵל;
מַמְזֵר שֶׁנָּשָׂא יִשְׂרְאֵלִית,
וְיֵשׁ לוֹ אָח מַמְזֵר,
אֲסוּרוֹת לָאֵלּוּ וְלָאֵלּוּ.
וּשְׁאָר כָּל הַנָּשִׁים מֻתָּרוֹת לְבַעְלֵיהֶן וְלִיבִמֵיהֶן.</div>

Next unit edge (משנה יבמות 9:4):

<div dir="rtl">ו
בַּת יִשְׂרָאֵל מְאֹרֶסֶת לַכֹּהֵן,
מְעֻבֶּרֶת מִכֹּהֵן,
שׁוֹמֶרֶת יָבָם לַכֹּהֵן,
וְכֵן בַּת כֹּהֵן לְיִשְׂרָאֵל,
לֹא תֹאכַל בִּתְרוּמָה.
בַּת יִשְׂרָאֵל מְאֹרֶסֶת לַלֵּוִי,
מְעֻבֶּרֶת מִלֵּוִי,
שׁוֹמֶרֶת יָבָם לַלֵּוִי,
וְכֵן בַּת לֵוִי לְיִשְׂרָאֵל,
לֹא תֹאכַל בַּמַּעֲשֵׂר.
בַּת לֵוִי מְאֹרֶסֶת לַכֹּהֵן,
מְעֻבֶּרֶת מִכֹּהֵן,
שׁוֹמֶרֶת יָבָם לַכֹּהֵן,
וְכֵן בַּת כֹּהֵן לַלֵּוִי,
לֹא יֹאכְלוּ לֹא בִתְרוּמָה וְלֹא בַמַּעֲשֵׂר.</div>

## QA-024 — Mishnah Yevamot — unit 96

Selection: three-quarter

Edition: Mishnah based on the Kaufmann manuscript, edited by Dan Be'eri

Record: `mishnah.143dabdd8d02c3d140e1`

Reference: משנה יבמות 13:7 — [Open source](https://www.sefaria.org/Mishnah_Yevamot_13:7)

JSONL line: 96 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/mishnah-mishnah-yevamot-mishnah-based-on-the-kaufm-b97ad39a08.jsonl`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "not_applicable", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**משנה יבמות 13:7**

<div dir="rtl">ז<br>שְׁנֵי אַחִים נְשׁוּאִים שְׁתֵּי אַחְיוֹת יְתוֹמוֹת קְטַנּוֹת,<br>מֵת בַּעְלָהּ שֶׁלְּאַחַת מֵהֶן,<br>תֵּצֵא מִשֵּׁם אֲחוֹת אִשָּׁה;<br>וְכֵן שְׁתֵּי חֵרְשׁוֹת, גְּדוֹלָה וּקְטַנָּה,<br>מֵת בַּעְלָהּ שֶׁלַּקְּטַנָּה,<br>תֵּצֵא מִשֵּׁם אֲחוֹת אִשָּׁה;<br>מֵת בַּעְלָהּ שֶׁלַּגְּדוֹלָה,<br>רְבִּי אֱלִיעֶזֶר אוֹמֵר:<br>מְלַמְּדִין אֶת הַקְּטַנָּה שֶׁתְּמָאֵן בּוֹ.<br>רַבָּן גַּמְלִיאֵל אוֹמֵר:<br>אִם מֵאֵנָה, מֵאֵנָה;<br>וְאִם לָאו, תַּמְתִּין עַד שֶׁתַּגְדִּיל,<br>וְתֵצֵא הַלָּז מִשֵּׁם אֲחוֹת אִשָּׁה.<br>רְבִּי יְהוֹשֻׁעַ אוֹמֵר:<br>אִי לוֹ עַל אִשְׁתּוֹ,<br>וְאִי לוֹ עַל אֵשֶׁת אָחִיו:<br>מוֹצִיא אֶת אִשְׁתּוֹ בַגֵּט,<br>וְאֶת אֵשֶׁת אָחִיו בַּחֲלִיצָה.</div>

</details>

Previous unit edge (משנה יבמות 13:6):

<div dir="rtl">ו
הַמְגָרֵשׁ אֶת הָאִשָּׁה וְהֶחֱזִירָהּ,
מֻתֶּרֶת לַיָּבָם.
רְבִּי אֶלְעָזָר אוֹסֵר.
וְכֵן הַמְגָרֵשׁ אֶת הַיְתוֹמָה וְהֶחֱזִירָהּ,
מֻתֶּרֶת לַיָּבָם.
רְבִּי אֶלְעָזָר אוֹסֵר.
קְטַנָּה שֶׁהִשִּׂיאָהּ אָבִיהָ וְנִתְגָּרְשָׁה,
כִּיתוֹמָה בְחַיֵּי הָאָב:
הֶחֱזִירָהּ, אֲסוּרָה לַיָּבָם.</div>

Next unit edge (משנה יבמות 13:8):

<div dir="rtl">ח
מִי שֶׁהָיָה נָשׂוּי שְׁתֵּי יְתוֹמוֹת קְטַנּוֹת, וּמֵת,
בִּיאָתָהּ אוֹ חֲלִיצָתָהּ שֶׁלְּאַחַת מֵהֶן פּוֹטֶרֶת צָרָתָהּ.
וְכֵן שְׁתֵּי חֵרְשׁוֹת.
קְטַנָּה וְחֵרֶשֶׁת,
אֵין בִּיאַת אַחַת מֵהֶם פּוֹטֶרֶת צָרָתָהּ.
ט
פִּקַּחַת וְחֵרֶשֶׁת,
בִּיאַת הַפִּקַּחַת פּוֹטֶרֶת אֶת הַחֵרֶשֶׁת,
וְאֵין בִּיאַת הַחֵרֶשֶׁת פּוֹטֶרֶת אֶת הַפִּקַּחַת.
י
גְּדוֹלָה וּקְטַנָּה,
בִּיאַת הַגְּדוֹלָה פוֹטֶרֶת אֶת הַקְּטַנָּה,
וְאֵין בִּיאַת הַקְּטַנָּה פוֹטֶרֶת אֶת הַגְּדוֹלָה.</div>

## QA-025 — Mishnah Yevamot — unit 128

Selection: closing

Edition: Mishnah based on the Kaufmann manuscript, edited by Dan Be'eri

Record: `mishnah.44d92b68d658413c1095`

Reference: משנה יבמות 16:7 — [Open source](https://www.sefaria.org/Mishnah_Yevamot_16:7)

JSONL line: 128 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/mishnah-mishnah-yevamot-mishnah-based-on-the-kaufm-b97ad39a08.jsonl`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "not_applicable", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**משנה יבמות 16:7**

<div dir="rtl">ז<br>אָמַר רְבִּי עֲקִיבָה:<br>כְּשֶׁיָּרַדְתִּי לִנְהַרְדְּעָא לְעִבּוּר הַשָּׁנָה,<br>מְצָאָנִי נְחֶמְיָא אִישׁ בֵּית דְּלִי,<br>אָמַר לִי:<br>שָׁמַעְתִּי שֶׁאֵין מַשִּׂיאִין אֶת הָאִשָּׁה בְּאֶרֶץ יִשְׂרָאֵל<br>עַל פִּי עֵד אֶחָד,<br>אֶלָּא יְהוּדָה בֶן בָּבָא.<br>נֻמֵּיתִי לוֹ כֵן הַדְּבָרִים.<br>אָמַר לִי:<br>לֵךְ וֶאֱמֹר לָהֶן מִשְּׁמִי:<br>אַתֶּם יוֹדְעִים שֶׁהַמְּדִינָה הַזֹּאת מְשֻׁבֶּשֶׁת בִּגְיָסוֹת,<br>מְקֻבָּל אֲנִי מֵרַבָּן גַּמְלִיאֵל הַזָּקֵן,<br>שֶׁמַּשִּׂיאִין אֶת הָאִשָּׁה עַל פִּי עֵד אֶחָד.<br>וּכְשֶׁבָּאתִי וְהִרְצֵיתִי אֶת הַדְּבָרִים לִפְנֵי רַבָּן גַּמְלִיאֵל,<br>שָׂמַח לִדְבָרַי וְאָמַר:<br>מָצִינוּ חָבֵר לִיהוּדָה בֶן בָּבָא.<br>ח<br>מִתּוֹךְ הַדְּבָרִים, נִזְכַּר רַבָּן גַּמְלִיאֵל,<br>שֶׁנֶּהֶרְגוּ הֲרוּגִים בְּתֵל אַרְזָא,<br>וְהִשִּׂיא רַבָּן גַּמְלִיאֵל הַזָּקֵן אֶת נְשׁוֹתֵיהֶם<br>עַל פִּי עֵד אֶחָד.<br>וְהָחְזָקוּ לִהְיוֹת מַשִּׂיאִין עֵד מִפִּי עֵד,<br>מִפִּי אִשָּׁה, אִשָּׁה מִפִּי אִשָּׁה,<br>מִפִּי עֶבֶד, וּמִפִּי שִׁפְחָה.<br>ט<br>רְבִּי אֱלִיעֶזֶר וּרְבִּי יְהוֹשֻׁעַ אוֹמְרִים:<br>אֵין מַשִּׂיאִין אֶת הָאִשָּׁה עַל פִּי עֵד אֶחָד.<br>רְבִּי עֲקִיבָה אוֹמֵר:<br>לֹא עַל פִּי אִשָּׁה, וְלֹא עַל פִּי קְרוֹבִים.<br>י<br>אָמְרוּ לוֹ:<br>מַעֲשֶׂה בִבְנֵי לֵוִי שֶׁהָלְכוּ לְצֹעַר הַתְּמָרִים,<br>וְחָלָה אֶחָד מֵהֶם בַּדֶּרֶךְ, וְהִנִּיחוּהוּ בַּפָּנְדֵּק,<br>וּבַחֲזָרָתָן אָמְרוּ לַפָּנְדְּקִית:<br>אַיִן חֲבֵרֵנוּ?<br>וְנֻמַּת לָהֶן:<br>מֵת וּקְבַרְתִּיו.<br>וְהִשִּׂיאוּ אֶת אִשְׁתּוֹ.<br>אָמְרוּ לוֹ:<br>לֹא תְהֵא כֹהָנֶת כַּפָּנְדְּקִית!<br>אָמַר לָהֶן:<br>וּכְשֶׁתְּהֵא הַפָּנְדְּקִית נֶאֱמֶנֶת.<br>אַף הַפָּנְדְּקִית הוֹצִיאָה לָהֶן מַקְלוֹ וּמַנְעַלּוֹ וְתַרְמִלּוֹ,<br>וְסֵפֶר תּוֹרָה שֶׁהָיָה בְיָדוֹ.</div>

</details>

Previous unit edge (משנה יבמות 16:6):

<div dir="rtl">ו
מְעִידִין לְאוֹר הַנֵּר וּלְאוֹר הַלְּבָנָה,
וּמַשִּׂיאִין עַל פִּי בַת קוֹל.
מַעֲשֶׂה בְאֶחָד שֶׁעָמַד עַל רֹאשׁ הָהָר וְאָמַר:
&quot;אִישׁ פְּלוֹנִי בֶן אִישׁ פְּלוֹנִי מִמְּקוֹם פְּלוֹנִי מֵת&quot;,
וְהָלְכוּ וְלֹא מָצְאוּ שָׁם אָדָם,
וְהִשִּׂיאוּ אֶת אִשְׁתּוֹ.
שׁוּב מַעֲשֶׂה בְצַלְמִין בְּאֶחָד שֶׁאָמַר:
&quot;אֲנִי אִישׁ פְּלוֹנִי בֶן אִישׁ פְּלוֹנִי,
נְשָׁכַנִי הַנָּחָשׁ, וַהֲרֵי אֲנִי מֵת&quot;,
וְהָלְכוּ אַחֲרָיו וְלֹא הִכִּירוּהוּ,
וְהִשִּׂיאוּ אֶת אִשְׁתּוֹ.</div>

## QA-026 — Tosefta Kiddushin — unit 1

Selection: opening

Edition: Tosefta Kidushin - Machon Mamre

Record: `tosefta.9915aa94adb1fbc027dd`

Reference: תוספתא קידושין 1:1 — [Open source](https://www.sefaria.org/Tosefta_Kiddushin_1:1)

JSONL line: 1 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/tosefta-tosefta-kiddushin-tosefta-kidushin---macho-6c23953c39.jsonl`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "not_applicable", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**תוספתא קידושין 1:1**

<div dir="rtl">האשה נקנית בשלש דרכים וקונה א&quot;ע בשתי דרכים נקנית בכסף בשטר בביאה. בכסף כיצד נתן לה כסף או שוה כסף אמר לה הרי את מקודשת לי הרי את מאורסת לי הרי את לי לאינתו ה&quot;ז מקודשת אבל נתנה היא לו כסף או שוה כסף ואמרה לו הריני מאורסת לך הריני מקודשת לך הריני לך לאינתו אינה מקודשת ובשטר כיצד צ&quot;ל בשטר שיש בו ש&quot;פ והלא היא מקודשת בדבר שיש בו ש&quot;פ אלא אפילו כתב על חרס ונתן לה על נייר ונתן לה ה&quot;ז מקודשת ובביאה כל ביאה שהיא לשם קדושין מקודשת שאינה לשם קדושין אינה מקודשת.</div>

</details>

Next unit edge (תוספתא קידושין 1:2):

<div dir="rtl">לא ישא אדם אשה עד שתגדל בת אחותו או עד שימצא את ההגון לו שנא&#x27; (ויקרא יט) ומלאה הארץ זמה זמה היא ר&quot;א אומר זה פנוי [הבא] על הפנויה שלא לשם אישות ר&quot;א אומר מנין שענוש לפני [מקום כבא] על אשה ואמה נאמר כאן זמה ונאמר להלן זמה שנאמר (ויקרא כ) ואיש אשר יקח את אשה ואת אמה זמה היא וגו&#x27; ר&quot;א בן יעקב אומר מתוך שבא על נשים הרבה ואין ידוע על [איזו מהן בא והיא שקבלה מאנשים] הרבה ואין ידוע מאיזו מהן קבלה [נמצא זה נושא את בתו וזה נושא את אחותו] נמצא כל העולם מתמלא ממזרין לכך נאמר ומלאה הארץ זמה ר&quot;י בן בתירא אומר הרי הוא אומר (ויקרא כ) ולא תזנה הארץ מזנין הן הפירות זה מזה [הוא] לא כהן ולא לוי ולא ישראל הכריעו חכמים לסייע דברי ר&quot;י בן בתירא שנאמר (ירמיהו ג) שאי עיניך על שפים וראי איפה לא שוגלת וגו&#x27; וימנעו רביבים וגו&#x27;.</div>

## QA-027 — Tosefta Kiddushin — unit 15

Selection: quarter

Edition: Tosefta Kidushin - Machon Mamre

Record: `tosefta.d102145f0d25581d2c6c`

Reference: תוספתא קידושין 2:4 — [Open source](https://www.sefaria.org/Tosefta_Kiddushin_2:4)

JSONL line: 15 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/tosefta-tosefta-kiddushin-tosefta-kidushin---macho-6c23953c39.jsonl`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "not_applicable", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**תוספתא קידושין 2:4**

<div dir="rtl">ע&quot;מ שאני עני והיה עני והעשיר ע&quot;מ שאני עשיר והיה עשיר והעני ע&quot;מ שאני בסם והיה בסם ונעשה בורסי ע&quot;מ שאני בורסי והיה בורסי ונעשה בסם ע&quot;מ שאני בן עיר והיה בן עיר ונעשה בן כרך ע&quot;מ שיש לי בנים והיו לו בנים [ואח&quot;כ מתו] ע&quot;מ שאין לי בנים ולא היה לו בנים ואח&quot;כ נולדו לו ה&quot;ז מקודשת.</div>

</details>

Previous unit edge (תוספתא קידושין 2:3):

<div dir="rtl">התקדשי לי בזו ובזו היתה אוכלת ראשונה אם נשתייר בידו ש&quot;פ מקודשת ואם לאו אינה מקודשת התקדשי בכוס זה ובמה שבתוכו אם יש בו ש&quot;פ מקודשת ואם לאו אינה מקודשת ולא זכתה אלא [בו] במה שבתוכו בלבד.</div>

Next unit edge (תוספתא קידושין 2:5):

<div dir="rtl">שאיני אלא עני והיה עשיר והעני שאיני אלא עשיר והיה עני והעשיר שאיני אלא בסם שאיני אלא בורסי והיה בסם ונעשה בורסי שאיני אלא בן עיר והיה בן כרך ונעשה בן עיר שאיני אלא בן כרך והיה בן עיר ונעשה בן כרך שאין לי בנים והיו לו בנים ואח&quot;כ מתו שיש לי בנים ולא היו לו ואח&quot;כ נולדו אינה מקודשת זה הכלל כל שמתקיים בשעת קדושין אע&quot;פ שבטל לאחר מכן ה&quot;ז מקודשת וכל שאין מתקיים בשעת קדושין אע&quot;פ שמתקיים לאחר מכן אינה מקודשת.</div>

## QA-028 — Tosefta Kiddushin — unit 29

Selection: middle

Edition: Tosefta Kidushin - Machon Mamre

Record: `tosefta.4960791e56b04e73aaed`

Reference: תוספתא קידושין 3:7 — [Open source](https://www.sefaria.org/Tosefta_Kiddushin_3:7)

JSONL line: 29 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/tosefta-tosefta-kiddushin-tosefta-kidushin---macho-6c23953c39.jsonl`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "not_applicable", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**תוספתא קידושין 3:7**

<div dir="rtl">ע&quot;מ שירצה פלוני אע&quot;פ שאמר איני רוצה מקודשת שמא ירצה לאחר שעה עד שיאמר רוצה אני אם אמר רוצה אני מקודשת ואם לאו אינה מקודשת ע&quot;מ שירצה אבא אע&quot;פ שלא רצה האב ה&quot;ז מקודשת [שמא יתרצה האב לאחר שעה מת האב מקודשת שמא] נתרצה האב שעה אחת לפני מיתתו מת הבן זה היה מעשה ובאו ולמדו את האב שיאמר איני רוצה.</div>

</details>

Previous unit edge (תוספתא קידושין 3:6):

<div dir="rtl">[ע&quot;מ שאראך מאתים זוז אם הראה על השולחן אינה מקודשת שלא אמר להראותן אלא משלו] ע&quot;מ שיש לי בית כור עפר ה&quot;ז מקודשת שמא יש לו בסוף העולם ע&quot;מ שיש לי במקום פלוני אם יש לו באותו מקום מקודשת ואם לאו אינה מקודשת ע&quot;מ שאראך בית כור עפר אם הראה בבקעה אינה מקודשת שלא אמר להראות אלא משלו.</div>

Next unit edge (תוספתא קידושין 3:8):

<div dir="rtl">כל תנאי שיש בו מעשה בתחילתו תנאו בטל כיצד הריני חולצך ע&quot;מ שירצה אבא אע&quot;פ שלא רצה האב ה&quot;ז מקודשת הריני בועלך ע&quot;מ שירצה אבא אע&quot;פ שלא רצה האב מקודשת רשב&quot;א אומר [משם] ר&quot;מ רצה האב מקודשת לא רצה אינה מקודשת שלא היתה בעילה אלא מחמת תנאי הראשון כלל ארשב&quot;א כל תנאי שאפשר לעשות בה ובשלוחה והתנה עמה תנאו קיים וכל שא&quot;א לעשות אלא בגופה והתנה עמה תנאו בטל כיצד הריני מגרשך ע&quot;מ שירצה אבא רצה האב מגורשת [לא רצה האב] אינה מגורשת הריני מקדשך ע&quot;מ שירצה אבא רצה האב מקודשת לא רצה האב אינה מקודשת.</div>

## QA-029 — Tosefta Kiddushin — unit 43

Selection: three-quarter

Edition: Tosefta Kidushin - Machon Mamre

Record: `tosefta.1e1f0a02650b5363774b`

Reference: תוספתא קידושין 4:11 — [Open source](https://www.sefaria.org/Tosefta_Kiddushin_4:11)

JSONL line: 43 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/tosefta-tosefta-kiddushin-tosefta-kidushin---macho-6c23953c39.jsonl`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "not_applicable", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**תוספתא קידושין 4:11**

<div dir="rtl">קדשתיך והיא אומרת לא נתקדשה אלא בתי הוא אסור בקרובות גדולה והגדולה מותרת בקרוביו ומותר בקרובות קטנה וקטנה אסורה בקרוביו קדשתי את בתך והיא אומרת לא קדשת אלא אותי אסור בקרובות קטנה וקטנה מותרת בקרוביו ומותר בקרובות גדולה וגדולה אסורה בקרוביו.</div>

</details>

Previous unit edge (תוספתא קידושין 4:10):

<div dir="rtl">ב&#x27; אחים שקדשו שתי אחיות זה אינו יודע לאיזו קדש וזה אינו יודע לאיזו קדש שניהם אסורין מן הספק אם היו עסוקין בגדולה לגדול ובקטנה לקטן אומר אני גדולה לא נתקדשה אלא לגדול וקטנה לא נתקדשה אלא לקטן.</div>

Next unit edge (תוספתא קידושין 4:12):

<div dir="rtl">כהנת ולויה וישראלית שנשאו לגר הולד גר לעבד משוחרר הולד עבד משוחרר כותי ועבד שבאו על בת ישראל והולידה בן הולד ממזר ר&quot;ש בן יהודה [אמר משם] ר&quot;ש אין ממזר אלא מן האשה שאיסורה איסור ערוה וחייבין עליה כרת.</div>

## QA-030 — Tosefta Kiddushin — unit 58

Selection: closing

Edition: Tosefta Kidushin - Machon Mamre

Record: `tosefta.602176e1f595b202b4fe`

Reference: תוספתא קידושין 5:14 — [Open source](https://www.sefaria.org/Tosefta_Kiddushin_5:14)

JSONL line: 58 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/tosefta-tosefta-kiddushin-tosefta-kidushin---macho-6c23953c39.jsonl`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "not_applicable", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**תוספתא קידושין 5:14**

<div dir="rtl">ר&#x27; נהוראי אומר מניח אני כל אומנות שבעולם ואיני מלמד את בני אלא תורה שאוכלין [שכר עמלה] בעולם הזה והקרן קיימת להם לעולם הבא לפי שכל אומנות שבעולם אין עומדין לאדם אלא בנערותו בזמן שכחו עליו אבל אם בא לידי חולי או לידי זקנה או לידי מדת היסורין אין עושה מלאכה לסוף שמת ברעב אבל תורה משמרתו לאדם מכל רע בנערותו ונותנת לו אחרית ותקוה בזקנותו בנערותו מהו אומר (ישעיהו מ׳:ל״א) וקוי ה&#x27; יחליפו כח יעלו אבר כנשרים וגו&#x27; [בזקנותו מהו אומר (תהילים צ״ב:ט״ו) עוד ינובון בשיבה וגו&#x27;] וכן אתה מוצא באברהם אבינו שברכו המקום בזקנותו יתר מנערותו שנא&#x27; (בראשית כ״ד:א׳) ואברהם זקן בא בימים (שם) וה&#x27; ברך את אברהם בכל רמ&quot;א שלא היתה לו בת [ר&#x27; אומר משם] ר&#x27; יהודה שהיתה לו בת ר&#x27; אלעזר המודעי אומר זו אצטגנינות שהיתה [בידו] של אברהם אבינו שהכל היו באין לפניו ר&quot;ש בן יוחאי אומר זו מרגלית טובה שהיתה תלויה בצוארו של אברהם אבינו שכל [הרואה אותה מיד נתרפא] משמת אברהם אבינו נטלה המקום ותלאה בגלגל חמה [מדה שניה] שלא מרד עשו בימיו [מדה שלישית] שעשה ישמעאל תשובה בימיו אחרים אומרים בת היה לאברהם ובכל שמה וברכו המקום בזקנותו יתר מנערותו וכל כך למה מפני שעשה את התורה עד שלא באת שנא&#x27; (בראשית כ״ו:ה׳) עקב אשר שמע אברהם בקולי וישמור משמרתי מצותי חוקותי ותורותי תורתי לא נאמר אלא ותורותי מלמד שנתגלו לו טעמי תורה ודקדוקיה.</div>

</details>

Previous unit edge (תוספתא קידושין 5:13):

<div dir="rtl">[אמר] רשב&quot;א [הראית מימיך] ארי סבל צבי קייץ שועל חנוני זאב מוכר קדרות ובהמה חיה ועוף שיש להם אומנות והם מתפרנסין שלא בצער והן לא נבראו אלא לשמשני ואני לשמש את קוני והלא דברים ק&quot;ו [ומה הם] אלו שלא נבראו אלא לשמשני הרי הן מתפרנסין שלא בצער אני שנבראתי לשמש את קוני אינו דין שאתפרנס שלא בצער אלא שהרעותי את מעשי וקפחתי פרנסתי.</div>

## QA-031 — Tosefta Yevamot — unit 1

Selection: opening

Edition: Tosefta Yevamot -- Machon Mamre

Record: `tosefta.d1dce389c16b9cab0d78`

Reference: תוספתא יבמות 1:1 — [Open source](https://www.sefaria.org/Tosefta_Yevamot_1:1)

JSONL line: 1 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/tosefta-tosefta-yevamot-tosefta-yevamot----machon--e451c51e12.jsonl`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "not_applicable", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**תוספתא יבמות 1:1**

<div dir="rtl">אימתי אמרו אם מתו או נתגרשו צרותיהן מותרות בחיי הבעל אבל לאחר מיתת הבעל צרותיהן אסורות מיאנו בחיי הבעל צרותיהן מותרות לאחר מיתת הבעל צרותיהן חולצות ולא מתיבמות וכולן שנמצאו איילונית או שהיו נשואות לאחרים בין בחיי הבעל ובין לאחר מיתת הבעל צרותיהן מותרות [כל היכולה למאן ולא מיאנה ומת צרתה חולצת ולא מתיבמת] כיצד אם מתו הן צרותיהן מותרות היתה בתו או אחת מכל העריות הללו [נשואה] לאחיו ולו אשה אחרת מתה בתו ואחר כך מת אחיו צרתה מותרת מת אחיו ואח&quot;כ מתה [בתו] צרתה אסורה הלכה צרת בתו ונשאת לאחיו השני ולו אשה אחרת מת אחיו ואח&quot;כ צרתה אע&quot;פ שבתו קיימת צרת צרתה מותרת מתה צרת צרתה ואח&quot;כ מת אחיו אע&quot;פ שבתו קיימת צרתה אסורה אפילו הן מאה נמצאת אומר כל זמן שאחין מרובין צרות מרובות אחין מועטין צרות מועטות כשם שאם מתו או מיאנו או נתגרשו או נמצאו איילונית או שהיו נשואות לאחרים צרותיהן מותרות כך צרת צרותיהן שמתו או שמיאנו או [נתגרשו] או שנמצאו איילונית או שהיו נשואות לאחרים צרותיהן מותרות כשם שפוטרות מן הנשואין כך פוטרות מן האירוסין בד&quot;א באשה שאין לה בה קידושין אבל באשה שיש לה בה קדושין צרותיהן חולצות ולא מתיבמות דברי ב&quot;ה ב&quot;ש מתירין את הצרות לאחין.</div>

</details>

Next unit edge (תוספתא יבמות 1:2):

<div dir="rtl">שש עריות חמורות מאלו מפני שהן נשואות לאחרים צרותיהן מותרות אמו ואשת אביו ואחות אביו ואחותו מאביו ואשת אחיו מאביו ואשת אחי אביו שאין צרה אלא מאח נישאו לאחין שלא בעבירה צרותיהן פטורות הלכו צרות אלו ונשאו ב&quot;ש אומרים הן פסולות והולד פסול וב&quot;ה אומרים הן כשירות והולד כשר נתיבמו ב&quot;ש אומרים הן כשירות והולד כשר וב&quot;ה אומרים הן פסולות והולד ממזר א&quot;ר יוחנן בן נורי בא וראה היאך הלכה זו רווחת בישראל [לקיים] כדברי ב&quot;ש הולד ממזר [כדברי] ב&quot;ה [אם לקיים] כדברי ב&quot;ה הולד פגום [כדברי] ב&quot;ש אלא בואו [נתקן] שיהו הצרות חולצות ולא מתיבמות [ולא הספיק] לגמור את הדבר עד שנטרפה [שעה] אמר רשב&quot;ג מה נעשה לצרות הראשונות שאלו את רבי יהושע [בני צרות מה הן אמר להם למה] אתם מכניסין ראשי בין שני הרים גדולים [בין] ב&quot;ש [ובין ב&quot;ה] שירוצו את ראשי אלא מעיד אני על משפחת בית עלובאי מבית [צבאים] [ועל משפחת] בית קופאי מבית מקושש [שהן] בני צרות ומהם כהנים והיו מקריבין [לגבי מזבח] א&quot;ר טרפון תאב אני שיהא לי צרת הבת ואשיאנה לכהונה א&quot;ר אליעזר אע&quot;פ שנחלקו בית שמאי [כנגד ב&quot;ה] בצרות מודים שאין הולד ממזר [שאין ממזר] אלא [מן האשה שאסורה] איסור ערוה [וחייבין עליה] כרת.</div>

## QA-032 — Tosefta Yevamot — unit 26

Selection: quarter

Edition: Tosefta Yevamot -- Machon Mamre

Record: `tosefta.18483a8425d3e58ae544`

Reference: תוספתא יבמות 6:2 — [Open source](https://www.sefaria.org/Tosefta_Yevamot_6:2)

JSONL line: 26 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/tosefta-tosefta-yevamot-tosefta-yevamot----machon--e451c51e12.jsonl`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "not_applicable", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**תוספתא יבמות 6:2**

<div dir="rtl">שומרת יבם שמתה מותר באמה מה היא למזונות כל זמן שנתחייב הבעל היבמין חייבין לא נתחייב הבעל אין היבמין חייבין. הכונס את יבמתו זכה בנכסי אחיו ר&#x27; יהודה אומר בין כך ובין כך אם יש שם אב הנכסין של אב אם אין שם אב [נכסין] של אחין.</div>

</details>

Previous unit edge (תוספתא יבמות 6:1):

<div dir="rtl">העושה מאמר ביבמתו ונמצאת מעוברת וילדה בזמן שהולד של קיימא אין מאמרו מאמר הוא מותר בקרובותיה והיא מותרת בקרוביו ולא פסלה מן הכהונה אין הולד של קיימא מאמרו מאמר הוא אסור בקרובותיה והיא אסורה בקרוביו ופסלה מן הכהונה. הכונס את יבמתו ונמצאת מעוברת וילדה בזמן שהולד של קיימא יוציא וחייבין בקרבן אין הולד של קיימא יקיים ספק שהוא בן קיימא ספק שאינו בן קיימא מטילין עליו שני חומרין ספק בן תשעה לראשון [ובן] שבעה לאחרון הולד הראשון כשר לעשות כהן גדול [השני] ממזר בספק [ר&quot;א בן יעקב אומר אין ממזר בספק] העושה מאמר ביבמתו ונמצאת מעוברת הרי זו לא תנשא צרתה עד שיודע שהוא עובר של קיימא שאין הולד פוטר עד שיצא לאויר העולם.</div>

Next unit edge (תוספתא יבמות 6:3):

<div dir="rtl">ד&#x27; חייבין מן התורה וד&#x27; שניה להן אביו ובנו אחיו ובן אחיו הרי אלו חייבין עליה אבי אביו ואבי אמו בן בנו ובן בתו הרי אלו שניה להן חומר בגרושה שאין בחלוצה [ובחלוצה] שאין בגרושה גרושה מותרת לחזור למגרש לפיכך חייב על קרובותיה חלוצה אסורה לחזור [לחולץ] לפיכך פטור על קרובותיה.</div>

## QA-033 — Tosefta Yevamot — unit 52

Selection: middle

Edition: Tosefta Yevamot -- Machon Mamre

Record: `tosefta.07458f6379f624e499cb`

Reference: תוספתא יבמות 10:3 — [Open source](https://www.sefaria.org/Tosefta_Yevamot_10:3)

JSONL line: 52 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/tosefta-tosefta-yevamot-tosefta-yevamot----machon--e451c51e12.jsonl`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "not_applicable", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**תוספתא יבמות 10:3**

<div dir="rtl">איזה הוא פצוע דכא כל שנפצעו הבצים שלו שנימוקו שניקבו ושחיסרו א&quot;ר ישמעאל בר&#x27; יוחנן בן ברוקה שמעתי בכרם ביבנה מי שאין לו אלא ביצה אחת זהו סריס חמה א&quot;ר יוסי מעשה באחד בכפר מנדון שעלה לראש [זית] ונפל ונפצעו אחת מביציו ובא ובעל את אשתו ומת ובאו ושאלו את ר&#x27; יוחנן בן נורי אשתו מה היא שתתיבם אמר להן עד שאתם שואלין אותי מה היא שתתיבם שאלוני מהו שתאכל בתרומה שנפסלה מן הכהונה ופסולה מלאכול בתרומה.</div>

</details>

Previous unit edge (תוספתא יבמות 10:2):

<div dir="rtl">טומטום אין אוכל בתרומה אשתו ועבדיו אוכלין משוך ומי שנולד כשהוא מהול הרי אלו אוכלין בתרומה. אנדרוגינוס אוכל בתרומה אבל לא בקדשים טומטום אינו אוכל לא בתרומה ולא בקדשים מי שחציו עבד וחציו בן חורין אינו אוכל לא בתרומה ולא בקדשים אר&quot;א שמעתי באנדרוגינוס שחייבין על משכבו [סקילה כזכר] בד&quot;א בזמן שבא עליו דרך הזכרות לא בא עליו דרך הזכרות פטור.</div>

Next unit edge (תוספתא יבמות 10:4):

<div dir="rtl">איזהו כרות שפכה כל שנכרת הגיד מן העטרה ולפנים אם נשתייר מן עטרה לפנים אפי&#x27; כחוט השערה סמוך לראש ומקיף את כולה כשר ניקב מלמטה פסול מפני שהוא שופך נסתם כשר מפני שהוא מוליד וזהו פסול שחוזר להכשירו מעוך וכתות נתוק וכרות כולם בביצים דברי ר&#x27; יהודה ר&quot;א בן יעקב אומר כולם בגיד ר&#x27; יוסי אומר מעוך וכתות בביצים נתוק וכרות בגיד.</div>

## QA-034 — Tosefta Yevamot — unit 77

Selection: three-quarter

Edition: Tosefta Yevamot -- Machon Mamre

Record: `tosefta.608afefe2fed0e80d4f6`

Reference: תוספתא יבמות 12:9 — [Open source](https://www.sefaria.org/Tosefta_Yevamot_12:9)

JSONL line: 77 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/tosefta-tosefta-yevamot-tosefta-yevamot----machon--e451c51e12.jsonl`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "not_applicable", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**תוספתא יבמות 12:9**

<div dir="rtl">קטנה שחלצה תחלוץ משתגדיל אם לא חלצה חליצתה פסולה דברי ר&quot;א וחכ&quot;א אם לא חלצה חליצתה כשרה נשמטו לו רצועות מנעל וסנדל או שנשמט רוב הרגל חליצתה פסולה אם רצה לחזור לא יחזור חלצה ולא רקקה ולא קראה חליצתה כשירה אם רצה לחזור לא יחזור רקקה ולא קראה ולא חלצה חליצתה פסולה קראה אבל לא רקקה ולא חלצה לא עשה כלום ויכול לחזור.</div>

</details>

Previous unit edge (תוספתא יבמות 12:8):

<div dir="rtl">חלצה בסנדל שנפחת ומקבל את רוב הרגל במנעל שנפרם וחופה את רוב הרגל בסנדל של שעם בסנדל של סיב [ובמוק] ובקב [של קטע בסמיכת] הרגלים באנפליא של עור והחולצת מן הגדול בין עומד בין יושב בין מוטה [החולצת] מן הסומא חליצתה כשרה [בסנדל שנפחת ואין מקבל את רוב הרגל] במנעל [שנפרם ואין] חופה את רוב הרגל [בסמיכת] הידים של בגד [והחולצת] מן הקטן חליצתה פסולה א&quot;ר יהודה אילו ראה ר&quot;א בסנדל של עץ עכשיו היה אומר עליו הרי הוא כסנדל לכל דבר אמר ר&#x27; [שמעון] מצאתי זקן אחד מנציבין נמתי לו בקי [היה לך ר&#x27;] יהודה בן בתירה אמר לי הן ועל שולחני היה תדיר אמרתי לו [ראיתו] כשהוא חולץ מימיך גם לי הן נמתי לו במה ראיתו במנעל או בסנדל גם לי וכי חולצין במנעל אמרתי לו א&quot;כ מה ראה ר&quot;מ לומר [שחולצין] במנעל ר&#x27; יעקב אומר משמו מודה היה ר&#x27; מאיר [שאין חולצין] במנעל.</div>

Next unit edge (תוספתא יבמות 12:10):

<div dir="rtl">חליצה מוטעת כשירה חלץ לה הוא מתכוון והיא אינה מתכוונת היא מתכוונת והוא אין מתכוון חליצתה פסולה חליצה מעושית בב&quot;ד של ישראל כשרה בב&quot;ד של עובדי כוכבים פסולה בעובדי כוכבים היו חובטין אותו ואומרים לו עשה מה שרבי פלוני אומר לך.</div>

## QA-035 — Tosefta Yevamot — unit 103

Selection: closing

Edition: Tosefta Yevamot -- Machon Mamre

Record: `tosefta.130efb3b259f1b0aaad8`

Reference: תוספתא יבמות 14:12 — [Open source](https://www.sefaria.org/Tosefta_Yevamot_14:12)

JSONL line: 103 in `data/corpus/ingestion/personal-reviewed-v2-2026-11-27/tosefta-tosefta-yevamot-tosefta-yevamot----machon--e451c51e12.jsonl`

Review: `{"text": "pending", "references": "pending", "completeness": "pending", "boundaries": "not_applicable", "overall": "pending", "reviewer": "", "reviewed_at": "", "notes": "", "suggested_correction": ""}`

<details><summary>Complete sampled text</summary>

**תוספתא יבמות 14:12**

<div dir="rtl">אין בודקין [לעדי] נשים בדרישה ובחקירה [רבי טרפון ור&quot;ע אומרים] בודקין [לעידי נשים בדרישה ובחקירה] מעשה באחד שבא לפני ר&#x27; טרפון [להעיד לאשה שתנשא אמר] בני היאך אתה יודע [לאשה זו] עדות אמר לו [רבי עמנו היה בשיירה ונפלו עלינו עובדי כוכבים ונתלה הוא ביחור של תאנה ופשחו והחזיר את העובד כוכבים לאחוריו] אמרתי לו משבחך אני [אריה] אמר לי יפה [אמרת] כוונת לשמי [כך אני נקרא] בעירי יוחנן בן יונתן [אריה דמכפר שחרא] אמר לי לאו רבי יונתן בן יוחנן אריה דמכפר שחרא אלא יוחנן בן יונתן [אריה דמכפר שחרא] בדק ר&#x27; טרפון לעדותו שלשה פעמים [ונמצאת] מכוונת והשיא את [האשה על פיו] מכאן ואילך הנהיגו שיהו בודקים לעידי [נשים] בדרישה [ובחקירה] אמר להם ר&quot;ע לכשתהא פונדקית תהא נאמנת.</div>

</details>

Previous unit edge (תוספתא יבמות 14:11):

<div dir="rtl">אין מעידין עליו עד שיהיו מזכירין שמו ושם אביו שמו ושם עירו אבל אמר אחד יצא מעיר פלוני מפשפשין באותה העיר אם לא יצא משם אלא הוא תנשא אשתו מעשה בשנים שהיו רצים אחר העובד כוכבים ונתלה אחד בזית ופשחו ורדף את העובד כוכבים ואמר לו חבירו יישר כוחך [אריה] א&quot;ל מנין אתה מכיר בי [שאני אריה] כך אני נקרא בעירי יוחנן בן יונתן [אריה] דמכפר [שיחרא לאחר שלשה ימים] חלה ומת [והשיאו] את אשתו.</div>
