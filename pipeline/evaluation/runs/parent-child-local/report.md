# Three-model parent–child retrieval comparison

Development set; unreviewed labels from two source pages. Operational failures are not zero retrieval scores.

| Model | Strategy | Status | Hit@8 | MRR@10 | Matched excerpt recall@8 |
|---|---|---|---:|---:|---:|
| bge-m3 | direct | complete | 0.653 | 0.413 | 0.618 |
| bge-m3 | hierarchy | complete | 0.708 | 0.524 | 0.701 |
| bge-m3 | combined | complete | 0.694 | 0.514 | 0.688 |
| qwen3-embedding-0.6B | direct | complete | 0.514 | 0.335 | 0.493 |
| qwen3-embedding-0.6B | hierarchy | complete | 0.542 | 0.402 | 0.535 |
| qwen3-embedding-0.6B | combined | complete | 0.583 | 0.398 | 0.569 |
| e5-large | direct | complete | 0.611 | 0.376 | 0.576 |
| e5-large | hierarchy | complete | 0.667 | 0.464 | 0.660 |
| e5-large | combined | complete | 0.653 | 0.482 | 0.646 |

## Per-question model disagreements

### EVAL-KID-002-1a

באילו דרכים מתבצעים קידושי אישה לפי המשנה?

- bge-m3: bavli.bdaf0323810c48a8335a, bavli.b541fcbfe8159c585355, bavli.56b0c55f916a5afb2b86, bavli.4e4a6b0f2476c116c2aa, bavli.5a15ac183df2cad3967a, bavli.21608f6e214e1360e3b3, bavli.782652b161fbf1db223a, tosefta.9915aa94adb1fbc027dd
- qwen3-embedding-0.6B: bavli.b541fcbfe8159c585355, bavli.0985e92e631fde1d9e67, bavli.bdaf0323810c48a8335a, bavli.56b0c55f916a5afb2b86, bavli.eab06fc4b7a85e9d49c4, bavli.9e809acc5976e26d594f, bavli.4f90d815014dcb0f97f6, bavli.6a926377d976e79beadd
- e5-large: bavli.bdaf0323810c48a8335a, bavli.b541fcbfe8159c585355, bavli.56b0c55f916a5afb2b86, bavli.26b250fbe81b1d7002b9, bavli.4e4a6b0f2476c116c2aa, bavli.5a15ac183df2cad3967a, bavli.124c877804ed1d7ef58a, bavli.eab06fc4b7a85e9d49c4

### EVAL-KID-002-1b

כיצד פוקעת זיקת הנישואים והאישה קונה את עצמה?

- bge-m3: bavli.b541fcbfe8159c585355, bavli.2ecd31f29977a6e7dd5c, bavli.0dedea34b84e54281f86, bavli.7c5f5bf5dfa354536776, bavli.03491d02ae37bef93c82, bavli.e152be10addbd94aaebb, bavli.f7f28cd3e6deb27cdb4c, bavli.89b34475442ce6ff5b0b
- qwen3-embedding-0.6B: bavli.b541fcbfe8159c585355, bavli.e5024f06c80947460880, bavli.8206c63497fa00a827cb, bavli.f7f28cd3e6deb27cdb4c, bavli.7c5f5bf5dfa354536776, bavli.89b34475442ce6ff5b0b, bavli.90e9ce7fd539a2c7d498, bavli.4449337272938752af3e
- e5-large: bavli.b541fcbfe8159c585355, bavli.e5024f06c80947460880, bavli.2ecd31f29977a6e7dd5c, bavli.e21561e50babe9ad612c, bavli.7c5f5bf5dfa354536776, bavli.63f2734df12e5007ffb1, bavli.f7f28cd3e6deb27cdb4c, bavli.32ac4067cf8fdcc63f7f

### EVAL-KID-002-1c

מה משמעות הביטוי שהאישה קונה את עצמה, מבחינת האפשרות להינשא שוב?

- bge-m3: bavli.b541fcbfe8159c585355, bavli.0dedea34b84e54281f86, bavli.2ecd31f29977a6e7dd5c, bavli.7c5f5bf5dfa354536776, bavli.89b34475442ce6ff5b0b, bavli.03491d02ae37bef93c82, bavli.9fa326a32edebf7ca0ef, bavli.b8b8d9160d4f0136f74d
- qwen3-embedding-0.6B: bavli.b541fcbfe8159c585355, bavli.7c5f5bf5dfa354536776, bavli.b16e03cacc37d285f6a8, bavli.8206c63497fa00a827cb, bavli.6e18c9b218dc39379a52, bavli.f7f28cd3e6deb27cdb4c, bavli.89b34475442ce6ff5b0b, bavli.71ab8a54c090ebae2e87
- e5-large: bavli.b541fcbfe8159c585355, bavli.2ecd31f29977a6e7dd5c, bavli.7c5f5bf5dfa354536776, bavli.03491d02ae37bef93c82, bavli.e21561e50babe9ad612c, bavli.89b34475442ce6ff5b0b, bavli.9fa326a32edebf7ca0ef, bavli.b8b8d9160d4f0136f74d

### EVAL-KID-002-2a

מה השיעור המזערי לקידושי כסף לדעת בית הלל, לעומת שיעורו של בית שמאי?

- bge-m3: bavli.a59140e86f49a89c9121, bavli.59951b01e821bc98ea2c, bavli.12dc6a75f27858f645c4, bavli.f4ee3e89b4d5351d10a8, bavli.38b228552a8ccff79fe4, bavli.0b3bc5c212fb8bf342a1, bavli.23944f2175704a90db0d, bavli.73e4db9d44fbc72b8290
- qwen3-embedding-0.6B: bavli.a59140e86f49a89c9121, bavli.59951b01e821bc98ea2c, bavli.0b3bc5c212fb8bf342a1, bavli.f4ee3e89b4d5351d10a8, bavli.38b228552a8ccff79fe4, bavli.12dc6a75f27858f645c4, bavli.73e4db9d44fbc72b8290, bavli.23944f2175704a90db0d
- e5-large: bavli.59951b01e821bc98ea2c, bavli.a59140e86f49a89c9121, bavli.12dc6a75f27858f645c4, bavli.38b228552a8ccff79fe4, bavli.f4ee3e89b4d5351d10a8, bavli.0b3bc5c212fb8bf342a1, bavli.3e24ac137efbcdce37dd, bavli.23944f2175704a90db0d

### EVAL-KID-002-2b

כמה פרוטות יש בדינר לפי יחסי המטבעות של המשנה?

- bge-m3: bavli.87a11af57f1b8762fcd4, bavli.59951b01e821bc98ea2c, bavli.ab6140a7dc528f5859f8, bavli.b541fcbfe8159c585355, bavli.00b9216371553333e27e, bavli.4a76588a08ad51ca6edd, bavli.f7f28cd3e6deb27cdb4c, bavli.512b5e9c7e6bd20c3803
- qwen3-embedding-0.6B: bavli.87a11af57f1b8762fcd4, bavli.59951b01e821bc98ea2c, bavli.ab6140a7dc528f5859f8, bavli.0317e78ca7d22fd64d98, bavli.f7f28cd3e6deb27cdb4c, bavli.2f83dc39aff2ae863247, bavli.d7bc2fa6df18cf7b5eb8, bavli.d2aa50777e07883308c2
- e5-large: bavli.87a11af57f1b8762fcd4, bavli.59951b01e821bc98ea2c, bavli.b541fcbfe8159c585355, bavli.ab6140a7dc528f5859f8, bavli.0317e78ca7d22fd64d98, bavli.9da2e5d46587d4ae387c, bavli.f7f28cd3e6deb27cdb4c, bavli.7d7835d561dcbd33562f

### EVAL-KID-002-2d

כמה פרוטות שקולות לאיסר האיטלקי?

- bge-m3: bavli.87a11af57f1b8762fcd4, bavli.0317e78ca7d22fd64d98, bavli.d75d8dbddfceffe11a34, bavli.b41ee4481008b2df7dbf, bavli.569a2ce961b11872f4b5, bavli.a94781675e573d6d04f3, bavli.e7c34947e6d6c0a80bb8, bavli.59951b01e821bc98ea2c
- qwen3-embedding-0.6B: bavli.87a11af57f1b8762fcd4, bavli.d75d8dbddfceffe11a34, bavli.a94781675e573d6d04f3, bavli.4a57b0fee6d40bf52ace, bavli.c424af35bed21fd743ff, bavli.5f322b94e6ab46aa313d, mishnah.770fad5d171d6682d5d8, bavli.6a926377d976e79beadd
- e5-large: bavli.87a11af57f1b8762fcd4, bavli.b541fcbfe8159c585355, bavli.0317e78ca7d22fd64d98, bavli.17f857e904238c8f44b4, bavli.d75d8dbddfceffe11a34, bavli.16bfc1f13326958e59db, bavli.c424af35bed21fd743ff, bavli.ab6140a7dc528f5859f8

### EVAL-KID-002-3a

מה נובע מכך שקניין יבמה נגמר דווקא בביאה, ולא בכסף או בשטר?

- bge-m3: bavli.65396242dd45cd9978f8, bavli.628ce6ea76e88827f283, bavli.03491d02ae37bef93c82, bavli.f42838f200688aa1824a, bavli.0426cfd086241d4c5735, bavli.3df3b015b3c0ae6f5bc7, bavli.36fb2e487119e6febe23, bavli.512b5e9c7e6bd20c3803
- qwen3-embedding-0.6B: bavli.65396242dd45cd9978f8, bavli.628ce6ea76e88827f283, bavli.f42838f200688aa1824a, bavli.d2aa50777e07883308c2, bavli.36fb2e487119e6febe23, bavli.d927fa6ad1683f5afa7b, bavli.d46998e91947491aba2f, bavli.4b3f8cda0f42ccda12fe
- e5-large: bavli.65396242dd45cd9978f8, bavli.628ce6ea76e88827f283, bavli.36fb2e487119e6febe23, bavli.03491d02ae37bef93c82, bavli.6374d94923be571c749d, bavli.3e5af145c669f9e8d864, bavli.f42838f200688aa1824a, bavli.512b5e9c7e6bd20c3803

### EVAL-KID-002-3b

מהו מאמר ביבמה ומה מקור תוקפו?

- bge-m3: bavli.996cfb53a62985b1f1d0, bavli.fbba90a66659dade89ac, bavli.79b945839f12a0da3d80, bavli.189e8a529e59a2e28f31, bavli.b5ae8e3091c74292397e, bavli.c5e9657ff84bb83b5856, bavli.c95a72f42ea0b336b77a, bavli.ac8277ba38f5c7a9cf25
- qwen3-embedding-0.6B: bavli.79b945839f12a0da3d80, bavli.996cfb53a62985b1f1d0, bavli.c95a72f42ea0b336b77a, bavli.ac8277ba38f5c7a9cf25, bavli.23f7fa6c480b261ec3d2, tosefta.5cdb70f2f744b39e58eb, bavli.45f4320a3183f1030909, bavli.dc74452ed2273675978e
- e5-large: bavli.996cfb53a62985b1f1d0, bavli.79b945839f12a0da3d80, bavli.fbba90a66659dade89ac, bavli.ac8277ba38f5c7a9cf25, bavli.b5ae8e3091c74292397e, bavli.c5e9657ff84bb83b5856, bavli.c95a72f42ea0b336b77a, bavli.55bb3dbb7a11108edba0

### EVAL-KID-002-3d

באילו שתי דרכים היבמה משתחררת מזיקתה?

- bge-m3: bavli.b541fcbfe8159c585355, bavli.5da30604a1f4d367e58d, bavli.c5b8df4bf138c4c16282, bavli.0985e92e631fde1d9e67, bavli.bf1f11fbc200561f2d8c, bavli.f42838f200688aa1824a, bavli.458537c9bcdef77a7d86, bavli.45f4320a3183f1030909
- qwen3-embedding-0.6B: bavli.b541fcbfe8159c585355, bavli.0985e92e631fde1d9e67, bavli.bf1f11fbc200561f2d8c, bavli.4f90d815014dcb0f97f6, bavli.dda60db0c89cf4a3e03a, bavli.5da30604a1f4d367e58d, bavli.0b2d170bef1b10bb86c7, bavli.26b250fbe81b1d7002b9
- e5-large: bavli.5da30604a1f4d367e58d, bavli.b541fcbfe8159c585355, bavli.0985e92e631fde1d9e67, bavli.79b945839f12a0da3d80, bavli.bf1f11fbc200561f2d8c, bavli.45f4320a3183f1030909, bavli.c5b8df4bf138c4c16282, bavli.55bb3dbb7a11108edba0

### EVAL-KID-002-4a

מה נלמד מגזרת השווה קיחה–קיחה שבין קידושין לשדה עפרון?

- bge-m3: bavli.043d10b0ca67e0e3fdfd, bavli.0985e92e631fde1d9e67, bavli.6627a7cc82b0a3ca8bf3, bavli.628ce6ea76e88827f283, bavli.da412bdf5a3072dcd220, bavli.8206c63497fa00a827cb, bavli.c9c646ae4990e5ecfbac, bavli.b9330875da0be0ec9eb6
- qwen3-embedding-0.6B: bavli.043d10b0ca67e0e3fdfd, bavli.6627a7cc82b0a3ca8bf3, bavli.d75d8dbddfceffe11a34, bavli.26b250fbe81b1d7002b9, bavli.8d95aff1d7beb916910c, bavli.5b514f1a4acd5424f170, bavli.0985e92e631fde1d9e67, bavli.628ce6ea76e88827f283
- e5-large: bavli.043d10b0ca67e0e3fdfd, bavli.628ce6ea76e88827f283, bavli.0985e92e631fde1d9e67, bavli.26b250fbe81b1d7002b9, bavli.da412bdf5a3072dcd220, bavli.6627a7cc82b0a3ca8bf3, bavli.4e4a6b0f2476c116c2aa, bavli.b9330875da0be0ec9eb6

### EVAL-KID-002-4b

איזה ניסוח חלופי מציעה הגמרא לפתיחת המשנה האישה נקנית, ומדוע עולה ההצעה?

- bge-m3: bavli.b541fcbfe8159c585355, bavli.65396242dd45cd9978f8, bavli.628ce6ea76e88827f283, bavli.3155972bfc1936575221, bavli.45f4320a3183f1030909, bavli.253196155c4389043b72, bavli.35edfdd9ee69010378e9, bavli.60109fa03f3be3068627
- qwen3-embedding-0.6B: bavli.b541fcbfe8159c585355, bavli.65396242dd45cd9978f8, bavli.628ce6ea76e88827f283, bavli.253196155c4389043b72, bavli.3155972bfc1936575221, bavli.35edfdd9ee69010378e9, bavli.45f4320a3183f1030909, bavli.60109fa03f3be3068627
- e5-large: bavli.b541fcbfe8159c585355, bavli.65396242dd45cd9978f8, bavli.628ce6ea76e88827f283, bavli.45f4320a3183f1030909, bavli.3155972bfc1936575221, bavli.253196155c4389043b72, bavli.35edfdd9ee69010378e9, bavli.b0f75cceaf1c7d5c2cb6

### EVAL-KID-002-4c

מדוע אזכור קידושי כסף מסביר את בחירת המשנה בלשון קניין?

- bge-m3: bavli.59951b01e821bc98ea2c, bavli.134ea083f4c3303458bb, bavli.ab6140a7dc528f5859f8, bavli.8206c63497fa00a827cb, bavli.b541fcbfe8159c585355, bavli.65396242dd45cd9978f8, bavli.d2aa50777e07883308c2, bavli.961db4721cb4d2bf6e02
- qwen3-embedding-0.6B: bavli.59951b01e821bc98ea2c, bavli.ab6140a7dc528f5859f8, bavli.8206c63497fa00a827cb, bavli.134ea083f4c3303458bb, bavli.d2aa50777e07883308c2, bavli.65396242dd45cd9978f8, bavli.2f83dc39aff2ae863247, bavli.536bd34f57e7d2efd175
- e5-large: bavli.59951b01e821bc98ea2c, bavli.b541fcbfe8159c585355, bavli.134ea083f4c3303458bb, bavli.d2aa50777e07883308c2, bavli.03491d02ae37bef93c82, bavli.ab6140a7dc528f5859f8, bavli.65396242dd45cd9978f8, bavli.7c5f5bf5dfa354536776

### EVAL-KID-002-4d1

כיצד הפסוק על השדה שקנה אברהם משמש בדיון בלשון המשנה?

- bge-m3: bavli.b541fcbfe8159c585355, bavli.36fb2e487119e6febe23, bavli.043d10b0ca67e0e3fdfd, bavli.d92d4503209f409fa348, bavli.d75d8dbddfceffe11a34, bavli.db9d3a495126071dff7e, bavli.b5ae8e3091c74292397e, bavli.55bb3dbb7a11108edba0
- qwen3-embedding-0.6B: bavli.242fd2631b6e0fdf0271, bavli.d46998e91947491aba2f, bavli.d92d4503209f409fa348, bavli.51eb31625f08adaba8a3, bavli.b541fcbfe8159c585355, bavli.5f3750b5c992e24d0703, bavli.961db4721cb4d2bf6e02, bavli.db9d3a495126071dff7e
- e5-large: bavli.b541fcbfe8159c585355, bavli.00b9216371553333e27e, bavli.043d10b0ca67e0e3fdfd, bavli.db9d3a495126071dff7e, bavli.d92d4503209f409fa348, bavli.0b3bc5c212fb8bf342a1, bavli.0b0a038c339c07a59c32, bavli.f854223bd5c0b8df2222

### EVAL-KID-002-4d2

איזו ראיה נוספת מביאה הגמרא מירמיהו לכך שרכישה בכסף נקראת קניין?

- bge-m3: bavli.65396242dd45cd9978f8, bavli.cbdf48b687c11ff3da22, bavli.00b9216371553333e27e, bavli.b541fcbfe8159c585355, bavli.36fb2e487119e6febe23, bavli.03491d02ae37bef93c82, bavli.49e2d79d778888811ffe, bavli.2d0096d3a3c9ee999075
- qwen3-embedding-0.6B: bavli.65396242dd45cd9978f8, bavli.36fb2e487119e6febe23, bavli.628ce6ea76e88827f283, bavli.cbdf48b687c11ff3da22, bavli.183652dc11fcdbfd1db0, bavli.b541fcbfe8159c585355, bavli.d2aa50777e07883308c2, bavli.49e2d79d778888811ffe
- e5-large: bavli.65396242dd45cd9978f8, bavli.00b9216371553333e27e, bavli.7104b09556341e380680, bavli.03491d02ae37bef93c82, bavli.b541fcbfe8159c585355, bavli.cbdf48b687c11ff3da22, bavli.49e2d79d778888811ffe, bavli.36fb2e487119e6febe23

### EVAL-KID-002-5a

מדוע הפרק השני משתמש בלשון האיש מקדש במקום האיש קונה?

- bge-m3: bavli.b541fcbfe8159c585355, bavli.7d7835d561dcbd33562f, bavli.21608f6e214e1360e3b3, bavli.00b9216371553333e27e, bavli.63f2734df12e5007ffb1, bavli.ac8277ba38f5c7a9cf25, bavli.b5ae8e3091c74292397e, bavli.cbdf48b687c11ff3da22
- qwen3-embedding-0.6B: bavli.b541fcbfe8159c585355, bavli.47394951e5117ac1e6bc, bavli.63f2734df12e5007ffb1, bavli.7d7835d561dcbd33562f, bavli.eb6b75a89643f74d2ce7, bavli.4f90d815014dcb0f97f6, bavli.d75d8dbddfceffe11a34, mishnah.0467f8a9945fa1ceecf6
- e5-large: bavli.7d7835d561dcbd33562f, bavli.b541fcbfe8159c585355, bavli.09e5c05638535ca1a36b, bavli.63f2734df12e5007ffb1, bavli.21608f6e214e1360e3b3, bavli.7c5f5bf5dfa354536776, bavli.4f90d815014dcb0f97f6, tosefta.c3cbd05ce9e10247a6ac

### EVAL-KID-002-5b

מה מבטאת המילה קידושין ביחס לאיסורה של האישה על אחרים?

- bge-m3: bavli.0985e92e631fde1d9e67, bavli.3326f3fddcb4b50e06d9, bavli.eab06fc4b7a85e9d49c4, bavli.d75d8dbddfceffe11a34, bavli.26b250fbe81b1d7002b9, bavli.47394951e5117ac1e6bc, bavli.8206c63497fa00a827cb, bavli.512b5e9c7e6bd20c3803
- qwen3-embedding-0.6B: bavli.d75d8dbddfceffe11a34, bavli.63f2734df12e5007ffb1, bavli.eab06fc4b7a85e9d49c4, bavli.26b250fbe81b1d7002b9, bavli.8206c63497fa00a827cb, bavli.512b5e9c7e6bd20c3803, bavli.5a15ac183df2cad3967a, bavli.41465bb38ee43d387e51
- e5-large: bavli.043d10b0ca67e0e3fdfd, bavli.0985e92e631fde1d9e67, bavli.eab06fc4b7a85e9d49c4, bavli.628ce6ea76e88827f283, bavli.26b250fbe81b1d7002b9, bavli.d75d8dbddfceffe11a34, bavli.8206c63497fa00a827cb, bavli.512b5e9c7e6bd20c3803

### EVAL-KID-002-6a

כיצד סיום המשנה וקונה את עצמה מסביר מדוע פתיחתה אינה האיש קונה?

- bge-m3: bavli.b541fcbfe8159c585355, bavli.63f2734df12e5007ffb1, bavli.7c5f5bf5dfa354536776, bavli.2ecd31f29977a6e7dd5c, bavli.03491d02ae37bef93c82, bavli.6374d94923be571c749d, bavli.9fa326a32edebf7ca0ef, bavli.4874c9471fc81a7c9526
- qwen3-embedding-0.6B: bavli.b541fcbfe8159c585355, bavli.63f2734df12e5007ffb1, bavli.4874c9471fc81a7c9526, bavli.d75d8dbddfceffe11a34, bavli.09e5c05638535ca1a36b, bavli.7c5f5bf5dfa354536776, bavli.9e809acc5976e26d594f, bavli.dda60db0c89cf4a3e03a
- e5-large: bavli.b541fcbfe8159c585355, bavli.63f2734df12e5007ffb1, bavli.2ecd31f29977a6e7dd5c, bavli.03491d02ae37bef93c82, bavli.7c5f5bf5dfa354536776, bavli.6374d94923be571c749d, bavli.e21561e50babe9ad612c, bavli.09e5c05638535ca1a36b

### EVAL-KID-002-6b

מהו ההסבר הנוסף להעדפת האישה נקנית, הקשור להסכמתה?

- bge-m3: bavli.b541fcbfe8159c585355, bavli.65396242dd45cd9978f8, bavli.628ce6ea76e88827f283, bavli.b4677ed651de9067a9f6, bavli.3155972bfc1936575221, bavli.50337b9df4c1717ba033, bavli.99672296c3c12ef7af97, bavli.d46998e91947491aba2f
- qwen3-embedding-0.6B: bavli.b541fcbfe8159c585355, bavli.65396242dd45cd9978f8, bavli.4874c9471fc81a7c9526, bavli.8206c63497fa00a827cb, bavli.90e9ce7fd539a2c7d498, bavli.628ce6ea76e88827f283, bavli.d75d8dbddfceffe11a34, bavli.50337b9df4c1717ba033
- e5-large: bavli.b541fcbfe8159c585355, bavli.628ce6ea76e88827f283, bavli.65396242dd45cd9978f8, bavli.45f4320a3183f1030909, bavli.3155972bfc1936575221, bavli.50337b9df4c1717ba033, bavli.b4677ed651de9067a9f6, bavli.49e2d79d778888811ffe

### EVAL-KID-002-6c

לשם מה מצוטט הפסוק והודעת להם את הדרך ילכו בה בדיון על שלוש דרכים?

- bge-m3: bavli.b541fcbfe8159c585355, bavli.f854223bd5c0b8df2222, bavli.6b6dacefd41d3dc15b5c, bavli.0b0a038c339c07a59c32, bavli.8206c63497fa00a827cb, bavli.da412bdf5a3072dcd220, bavli.bd921a8481b82ce6fd98, bavli.f7f28cd3e6deb27cdb4c
- qwen3-embedding-0.6B: bavli.9e809acc5976e26d594f, bavli.dda60db0c89cf4a3e03a, bavli.f854223bd5c0b8df2222, bavli.6b6dacefd41d3dc15b5c, bavli.b541fcbfe8159c585355, tosefta.e0f8eac1bb02c4d6a8a8, bavli.56b0c55f916a5afb2b86, bavli.55bb3dbb7a11108edba0
- e5-large: bavli.a7de4787d03d1fd09223, bavli.f854223bd5c0b8df2222, bavli.450c78f986448150bca6, bavli.6b6dacefd41d3dc15b5c, bavli.0f054e88100c5f729df1, bavli.b541fcbfe8159c585355, bavli.f7f28cd3e6deb27cdb4c, bavli.5b2390de16efa81a0e6f

### EVAL-KID-002-7c

כיצד הפסוק על יציאה בדרך אחת ומנוסה בשבע דרכים קשור ללשון המשנה בזב?

- bge-m3: bavli.b541fcbfe8159c585355, bavli.55bb3dbb7a11108edba0, bavli.0f054e88100c5f729df1, bavli.0b0a038c339c07a59c32, bavli.7f6c7efaf58c3e2e9c72, bavli.3a2ff0216c68e06eedab, bavli.a7de4787d03d1fd09223, bavli.f42838f200688aa1824a
- qwen3-embedding-0.6B: bavli.9e809acc5976e26d594f, bavli.b541fcbfe8159c585355, bavli.63f2734df12e5007ffb1, bavli.cf8a8827a0704777a30a, bavli.d75d8dbddfceffe11a34, bavli.7f6c7efaf58c3e2e9c72, bavli.55bb3dbb7a11108edba0, bavli.a7de4787d03d1fd09223
- e5-large: bavli.b541fcbfe8159c585355, bavli.55bb3dbb7a11108edba0, bavli.7f6c7efaf58c3e2e9c72, bavli.63f2734df12e5007ffb1, bavli.4a204b7ea5928bed2a2d, bavli.0b0a038c339c07a59c32, bavli.8a9afdcf0d8592d301f9, bavli.f42838f200688aa1824a

### EVAL-KID-002-7d

אילו שתי סתירות מתעוררות מן ההשוואה בין לשונות דרך בפסוקים ובמשניות?

- bge-m3: bavli.b4677ed651de9067a9f6, bavli.f42838f200688aa1824a, bavli.b541fcbfe8159c585355, bavli.e706ec75669fa01daac9, bavli.1adb979cac67d1cea8ee, bavli.f5ddb36952f0d326ac6e, bavli.55bb3dbb7a11108edba0, bavli.90cd2fd4251ca35d21fe
- qwen3-embedding-0.6B: bavli.1adb979cac67d1cea8ee, bavli.d75d8dbddfceffe11a34, bavli.0317e78ca7d22fd64d98, bavli.f42838f200688aa1824a, bavli.b4677ed651de9067a9f6, bavli.a873c10a86bd3d59d8b1, bavli.86ac6feee5facbb03df2, bavli.dda60db0c89cf4a3e03a
- e5-large: bavli.f42838f200688aa1824a, bavli.0f054e88100c5f729df1, bavli.b4677ed651de9067a9f6, bavli.f5ddb36952f0d326ac6e, bavli.51eb31625f08adaba8a3, bavli.ab70e93fa2544eec1111, bavli.7b579d7e914d5b503991, bavli.8af42bbcabb62f05b3e5

### EVAL-KID-002-8a1

מדוע דרך מופיעה בנקבה בהקשר התורה ובזכר בהקשר המלחמה, ומה תפקיד הפסוק תורת ה׳ תמימה?

- bge-m3: bavli.b541fcbfe8159c585355, bavli.56b0c55f916a5afb2b86, bavli.f7f28cd3e6deb27cdb4c, bavli.da412bdf5a3072dcd220, bavli.63f2734df12e5007ffb1, bavli.569a2ce961b11872f4b5, bavli.124c877804ed1d7ef58a, bavli.242fd2631b6e0fdf0271
- qwen3-embedding-0.6B: bavli.b541fcbfe8159c585355, bavli.38b228552a8ccff79fe4, bavli.c9c737b100f83b6164e1, bavli.f42838f200688aa1824a, bavli.d46998e91947491aba2f, bavli.569a2ce961b11872f4b5, bavli.90cd2fd4251ca35d21fe, bavli.17f264d72825ab75d571
- e5-large: bavli.b541fcbfe8159c585355, bavli.569a2ce961b11872f4b5, bavli.63f2734df12e5007ffb1, bavli.17f264d72825ab75d571, bavli.c9c737b100f83b6164e1, bavli.59954f1406d916708a4f, tosefta.2a0b2a610baf2ebb7198, bavli.242fd2631b6e0fdf0271

### EVAL-KID-002-8a2

מדוע משנת קידושין משתמשת בנקבה ואילו משנת בדיקת הזב בזכר?

- bge-m3: bavli.043d10b0ca67e0e3fdfd, bavli.0985e92e631fde1d9e67, bavli.3326f3fddcb4b50e06d9, bavli.eab06fc4b7a85e9d49c4, bavli.628ce6ea76e88827f283, bavli.26b250fbe81b1d7002b9, bavli.6627a7cc82b0a3ca8bf3, bavli.d75d8dbddfceffe11a34
- qwen3-embedding-0.6B: bavli.043d10b0ca67e0e3fdfd, bavli.26b250fbe81b1d7002b9, bavli.6627a7cc82b0a3ca8bf3, bavli.d75d8dbddfceffe11a34, bavli.9da2e5d46587d4ae387c, bavli.0985e92e631fde1d9e67, bavli.eab06fc4b7a85e9d49c4, bavli.8206c63497fa00a827cb
- e5-large: bavli.043d10b0ca67e0e3fdfd, bavli.628ce6ea76e88827f283, bavli.0985e92e631fde1d9e67, bavli.eab06fc4b7a85e9d49c4, bavli.8206c63497fa00a827cb, bavli.6627a7cc82b0a3ca8bf3, bavli.d75d8dbddfceffe11a34, bavli.bdaf0323810c48a8335a

### EVAL-KID-002-8b

מדוע הלשון בשבעה דרכים בודקים את הזב אינה כוללת גם זבה?

- bge-m3: bavli.b541fcbfe8159c585355, bavli.63f2734df12e5007ffb1, bavli.4f90d815014dcb0f97f6, bavli.887b3f94e4904a775a6f, bavli.c9c737b100f83b6164e1, bavli.7c5f5bf5dfa354536776, bavli.f7f28cd3e6deb27cdb4c, bavli.9fbc9421aff95afb45cf
- qwen3-embedding-0.6B: bavli.b541fcbfe8159c585355, bavli.7c5f5bf5dfa354536776, bavli.51eb31625f08adaba8a3, bavli.8a9afdcf0d8592d301f9, bavli.d75d8dbddfceffe11a34, bavli.c9c737b100f83b6164e1, bavli.e152be10addbd94aaebb, bavli.3a2ff0216c68e06eedab
- e5-large: bavli.b541fcbfe8159c585355, bavli.51eb31625f08adaba8a3, bavli.7c5f5bf5dfa354536776, bavli.63f2734df12e5007ffb1, bavli.e152be10addbd94aaebb, bavli.78bfe0c80ae2e4a7d4f9, tosefta.a92a31b3a10f0fa0c809, bavli.f7f28cd3e6deb27cdb4c

### EVAL-KID-002-9a

למה בחרה המשנה בדרכים ולא בדברים לתיאור אופני הקידושין?

- bge-m3: bavli.63f2734df12e5007ffb1, bavli.3326f3fddcb4b50e06d9, bavli.8206c63497fa00a827cb, bavli.124c877804ed1d7ef58a, bavli.b3166a70d80b3a8dc53b, bavli.6627a7cc82b0a3ca8bf3, bavli.00b9216371553333e27e, bavli.512b5e9c7e6bd20c3803
- qwen3-embedding-0.6B: bavli.8d95aff1d7beb916910c, bavli.9e809acc5976e26d594f, bavli.63f2734df12e5007ffb1, bavli.50337b9df4c1717ba033, bavli.a696c2cdded666a8f50f, bavli.00b9216371553333e27e, bavli.512b5e9c7e6bd20c3803, bavli.d75d8dbddfceffe11a34
- e5-large: bavli.b3166a70d80b3a8dc53b, bavli.043d10b0ca67e0e3fdfd, bavli.9da2e5d46587d4ae387c, bavli.63f2734df12e5007ffb1, bavli.512b5e9c7e6bd20c3803, bavli.d2aa50777e07883308c2, bavli.6627a7cc82b0a3ca8bf3, bavli.3326f3fddcb4b50e06d9

### EVAL-KID-002-9b1

אם הכינוי דרך מתאים לביאה, מדוע הוא חל גם על כסף ושטר?

- bge-m3: bavli.59951b01e821bc98ea2c, bavli.ab6140a7dc528f5859f8, bavli.b541fcbfe8159c585355, bavli.134ea083f4c3303458bb, bavli.65396242dd45cd9978f8, bavli.45c987a0ecaa30983196, bavli.00b9216371553333e27e, bavli.f854223bd5c0b8df2222
- qwen3-embedding-0.6B: bavli.59951b01e821bc98ea2c, bavli.134ea083f4c3303458bb, bavli.65396242dd45cd9978f8, bavli.00b9216371553333e27e, bavli.f854223bd5c0b8df2222, bavli.f42838f200688aa1824a, bavli.45c987a0ecaa30983196, bavli.ab6140a7dc528f5859f8
- e5-large: bavli.59951b01e821bc98ea2c, bavli.65396242dd45cd9978f8, bavli.45f4320a3183f1030909, bavli.45c987a0ecaa30983196, bavli.134ea083f4c3303458bb, bavli.00b9216371553333e27e, bavli.0317e78ca7d22fd64d98, bavli.d5b4a13c3d4119943faf

### EVAL-KID-002-9b2

מדוע שני אופני הקידושין האחרים נגררים בלשונם אחר הביאה, אף שהם הרוב?

- bge-m3: bavli.6627a7cc82b0a3ca8bf3, bavli.79b945839f12a0da3d80, bavli.5b514f1a4acd5424f170, bavli.fbba90a66659dade89ac, bavli.0985e92e631fde1d9e67, bavli.4f90d815014dcb0f97f6, bavli.26b250fbe81b1d7002b9, bavli.c70f23a539887b8742ec
- qwen3-embedding-0.6B: bavli.8d95aff1d7beb916910c, bavli.5b514f1a4acd5424f170, bavli.79b945839f12a0da3d80, bavli.d2aa50777e07883308c2, bavli.4f90d815014dcb0f97f6, bavli.a696c2cdded666a8f50f, bavli.fbba90a66659dade89ac, bavli.d75d8dbddfceffe11a34
- e5-large: bavli.628ce6ea76e88827f283, bavli.6627a7cc82b0a3ca8bf3, bavli.79b945839f12a0da3d80, bavli.fbba90a66659dade89ac, bavli.8d95aff1d7beb916910c, bavli.0985e92e631fde1d9e67, bavli.c70f23a539887b8742ec, bavli.26b250fbe81b1d7002b9

### EVAL-KID-002-9c

כיצד רבי שמעון מסביר שהאיש מחזר אחר האישה, ואיך הדבר מסייע ללשון דרכים?

- bge-m3: bavli.9e809acc5976e26d594f, bavli.b541fcbfe8159c585355, bavli.731151be8fa8f080f8ee, bavli.bbe7ebfff3de819b0dca, bavli.f7f28cd3e6deb27cdb4c, bavli.3a64bd136b82f9162ffe, bavli.71f17a33032a41f3e412, bavli.35edfdd9ee69010378e9
- qwen3-embedding-0.6B: bavli.9e809acc5976e26d594f, bavli.731151be8fa8f080f8ee, bavli.3eec42cc5da21baf061c, bavli.35edfdd9ee69010378e9, bavli.71f17a33032a41f3e412, bavli.dc74452ed2273675978e, bavli.af6c0cfea590ae4a50d3, bavli.3a64bd136b82f9162ffe
- e5-large: bavli.af6c0cfea590ae4a50d3, bavli.35edfdd9ee69010378e9, bavli.bbe7ebfff3de819b0dca, bavli.731151be8fa8f080f8ee, bavli.63f2734df12e5007ffb1, bavli.71f17a33032a41f3e412, bavli.0426cfd086241d4c5735, bavli.043d10b0ca67e0e3fdfd

### EVAL-KID-002-9d

מדוע גם במשנת הזב נאמר דרכים ולא דברים?

- bge-m3: bavli.b541fcbfe8159c585355, bavli.51eb31625f08adaba8a3, bavli.7c5f5bf5dfa354536776, bavli.f42838f200688aa1824a, bavli.00b9216371553333e27e, bavli.ab70e93fa2544eec1111, bavli.64cab300ca4a2fbad64e, bavli.124c877804ed1d7ef58a
- qwen3-embedding-0.6B: bavli.51eb31625f08adaba8a3, bavli.b541fcbfe8159c585355, bavli.7c5f5bf5dfa354536776, bavli.0b0a038c339c07a59c32, bavli.b41ee4481008b2df7dbf, bavli.99672296c3c12ef7af97, bavli.0b2d170bef1b10bb86c7, bavli.4b3f8cda0f42ccda12fe
- e5-large: bavli.b541fcbfe8159c585355, bavli.f94dbbd66d7ddad26bed, bavli.7c5f5bf5dfa354536776, bavli.51eb31625f08adaba8a3, bavli.80620c22e5ed80f1406a, bavli.ab70e93fa2544eec1111, bavli.f42838f200688aa1824a, bavli.64cab300ca4a2fbad64e

### EVAL-YEV-121-1a

מהן שתי האפשרויות לפרש את מחלוקת רבי יהודה בן בבא על זיהוי מת לאחר שלושה ימים?

- bge-m3: bavli.78cc72874a4bdaa5b194, bavli.9e809acc5976e26d594f, bavli.3eec42cc5da21baf061c, bavli.55bb3dbb7a11108edba0, bavli.a87d05776a15a5c34bdf, bavli.35edfdd9ee69010378e9, bavli.71f17a33032a41f3e412, bavli.71e64c1df7cf1946b624
- qwen3-embedding-0.6B: bavli.0317e78ca7d22fd64d98, bavli.78cc72874a4bdaa5b194, bavli.55bb3dbb7a11108edba0, bavli.4bea1f0ef7de486d190d, bavli.6cf353b52f2f0824bfd0, bavli.35edfdd9ee69010378e9, bavli.71f17a33032a41f3e412, bavli.eb6511e459e117708aba
- e5-large: bavli.69743f9cc229aa905c70, bavli.78cc72874a4bdaa5b194, bavli.63b978c43be8c68d547d, bavli.450c78f986448150bca6, bavli.35edfdd9ee69010378e9, bavli.fc3bd52d5d1f894e622a, bavli.71f17a33032a41f3e412, bavli.71e64c1df7cf1946b624

### EVAL-YEV-121-1b

כיצד פסקו רב דימי ורבא לגבי גופות שנמשו מן המים לאחר כמה ימים, ומה חשיבות הזיהוי מיד עם העלאתן?

- bge-m3: bavli.782652b161fbf1db223a, bavli.b4677ed651de9067a9f6, bavli.63f2734df12e5007ffb1, bavli.a873c10a86bd3d59d8b1, bavli.7be85959c6e0a950b0d7, bavli.9e809acc5976e26d594f, bavli.639961f8d793af9d7788, bavli.d46998e91947491aba2f
- qwen3-embedding-0.6B: bavli.782652b161fbf1db223a, bavli.6b6dacefd41d3dc15b5c, bavli.63f2734df12e5007ffb1, bavli.64cab300ca4a2fbad64e, bavli.7f68465bf91a4b34fef1, bavli.b4677ed651de9067a9f6, bavli.17f857e904238c8f44b4, bavli.d927fa6ad1683f5afa7b
- e5-large: bavli.6b6dacefd41d3dc15b5c, bavli.ab70e93fa2544eec1111, bavli.c9ecd6929e2f2d88ee06, bavli.b4677ed651de9067a9f6, bavli.782652b161fbf1db223a, bavli.63f2734df12e5007ffb1, bavli.3a64bd136b82f9162ffe, bavli.458537c9bcdef77a7d86

### EVAL-YEV-121-1c

מדוע ההיתרים של רב דימי ורבא נראים כראיה שרבי יהודה בן בבא מקל?

- bge-m3: bavli.e706ec75669fa01daac9, bavli.78cc72874a4bdaa5b194, bavli.bdaf0323810c48a8335a, bavli.eb6b75a89643f74d2ce7, bavli.35edfdd9ee69010378e9, bavli.cf8a8827a0704777a30a, bavli.183652dc11fcdbfd1db0, bavli.60997fcf1ea1a27458db
- qwen3-embedding-0.6B: bavli.78cc72874a4bdaa5b194, bavli.35edfdd9ee69010378e9, bavli.d46998e91947491aba2f, bavli.bdaf0323810c48a8335a, bavli.041dcebe35f40b21d3ce, bavli.21d9dfc01433639bf6c8, bavli.eb6b75a89643f74d2ce7, bavli.5a15ac183df2cad3967a
- e5-large: bavli.db9d3a495126071dff7e, bavli.a56808101fbd849cb733, bavli.d46998e91947491aba2f, bavli.bdaf0323810c48a8335a, bavli.4f90d815014dcb0f97f6, bavli.35edfdd9ee69010378e9, bavli.4e4a6b0f2476c116c2aa, bavli.dce5f467fef2b484c473

### EVAL-YEV-121-1d

כיצד ניתן להסביר את היתרי הזיהוי לאחר טביעה גם כחכמים, למרות השפעת המים על פצע?

- bge-m3: bavli.db9d3a495126071dff7e, bavli.a7de4787d03d1fd09223, bavli.512b5e9c7e6bd20c3803, bavli.f7f28cd3e6deb27cdb4c, bavli.183652dc11fcdbfd1db0, bavli.f854223bd5c0b8df2222, bavli.55bb3dbb7a11108edba0, bavli.6d181bcfed384736e690
- qwen3-embedding-0.6B: bavli.d75d8dbddfceffe11a34, bavli.9e809acc5976e26d594f, bavli.6b6dacefd41d3dc15b5c, bavli.f7f28cd3e6deb27cdb4c, bavli.8a9afdcf0d8592d301f9, bavli.db9d3a495126071dff7e, bavli.f854223bd5c0b8df2222, bavli.ad396a1f5f1205cb15e0
- e5-large: bavli.291bf1bf569bef923c4f, bavli.94301a975056bdcf5808, bavli.db9d3a495126071dff7e, bavli.9fbc9421aff95afb45cf, bavli.253196155c4389043b72, bavli.bc202d37433ababd9e53, bavli.f854223bd5c0b8df2222, bavli.55bb3dbb7a11108edba0

### EVAL-YEV-121-2a

מדוע רבי מאיר אוסר את האישה לאחר שבעלה נפל למים, גם כאשר יש להם סוף?

- bge-m3: bavli.6b6dacefd41d3dc15b5c, bavli.3eec42cc5da21baf061c, bavli.b3166a70d80b3a8dc53b, bavli.80bdf4e0c1aa365204e2, bavli.db1c2da84cd0f6ad32dd, bavli.0426cfd086241d4c5735, bavli.d75d8dbddfceffe11a34, bavli.71f17a33032a41f3e412
- qwen3-embedding-0.6B: bavli.6b6dacefd41d3dc15b5c, bavli.3eec42cc5da21baf061c, bavli.7f68465bf91a4b34fef1, bavli.db1c2da84cd0f6ad32dd, bavli.1d3c0f5e951c21072052, bavli.8473aba4294de3af745d, bavli.d75d8dbddfceffe11a34, bavli.80bdf4e0c1aa365204e2
- e5-large: bavli.6b6dacefd41d3dc15b5c, bavli.0426cfd086241d4c5735, bavli.7f68465bf91a4b34fef1, bavli.3eec42cc5da21baf061c, bavli.db1c2da84cd0f6ad32dd, bavli.80bdf4e0c1aa365204e2, bavli.d75d8dbddfceffe11a34, bavli.71f17a33032a41f3e412

### EVAL-YEV-121-2b

איזה מעשה באדם שנפל לבור מביא רבי מאיר כראיה לשיטתו?

- bge-m3: bavli.db1c2da84cd0f6ad32dd, bavli.6b6dacefd41d3dc15b5c, bavli.3eec42cc5da21baf061c, bavli.fbf596d410bdb9dafded, bavli.71f17a33032a41f3e412, bavli.2360fb8d1e3e75bd79df, bavli.52fbacccfc1acd8a8d4d, bavli.7be85959c6e0a950b0d7
- qwen3-embedding-0.6B: bavli.db1c2da84cd0f6ad32dd, bavli.6b6dacefd41d3dc15b5c, bavli.3eec42cc5da21baf061c, bavli.80bdf4e0c1aa365204e2, bavli.720b67ed3ea62a21768b, bavli.52fbacccfc1acd8a8d4d, bavli.2360fb8d1e3e75bd79df, bavli.71f17a33032a41f3e412
- e5-large: bavli.db1c2da84cd0f6ad32dd, bavli.6b6dacefd41d3dc15b5c, bavli.71f17a33032a41f3e412, bavli.2360fb8d1e3e75bd79df, bavli.3eec42cc5da21baf061c, bavli.661bdacb49325968e9ab, bavli.4f90d815014dcb0f97f6, bavli.52fbacccfc1acd8a8d4d

### EVAL-YEV-121-2c

מה אירע לסומא ולמלווהו במערה, וכיצד עדות רבי יוסי חולקת על רבי מאיר?

- bge-m3: bavli.731151be8fa8f080f8ee, bavli.a87d05776a15a5c34bdf, bavli.71e64c1df7cf1946b624, bavli.5db2a669094495ba6492, bavli.3eec42cc5da21baf061c, bavli.26b250fbe81b1d7002b9, bavli.71f17a33032a41f3e412, bavli.fbf596d410bdb9dafded
- qwen3-embedding-0.6B: bavli.2b0bc4687e31aa3d5575, bavli.731151be8fa8f080f8ee, bavli.26b250fbe81b1d7002b9, bavli.db1c2da84cd0f6ad32dd, bavli.80bdf4e0c1aa365204e2, bavli.71f17a33032a41f3e412, bavli.2360fb8d1e3e75bd79df, bavli.6b6dacefd41d3dc15b5c
- e5-large: bavli.2b0bc4687e31aa3d5575, bavli.71e64c1df7cf1946b624, bavli.6b6dacefd41d3dc15b5c, bavli.731151be8fa8f080f8ee, bavli.43fc9a90c4523dd19a3c, bavli.5680431aaa4ceba81c6c, bavli.4f90d815014dcb0f97f6, bavli.71f17a33032a41f3e412

### EVAL-YEV-121-2d

מה פסקו חכמים כאשר מן האיש שהורד לים הועלתה רק רגלו?

- bge-m3: bavli.6b6dacefd41d3dc15b5c, bavli.7be85959c6e0a950b0d7, bavli.3df3b015b3c0ae6f5bc7, bavli.b50139e226e967d691eb, bavli.7f68465bf91a4b34fef1, bavli.fbf596d410bdb9dafded, bavli.a70e38c2b344ab8b685d, bavli.b4677ed651de9067a9f6
- qwen3-embedding-0.6B: bavli.6b6dacefd41d3dc15b5c, bavli.7f68465bf91a4b34fef1, bavli.0814f6f6492da7054241, bavli.b4677ed651de9067a9f6, bavli.51eb31625f08adaba8a3, bavli.e7c34947e6d6c0a80bb8, bavli.9e809acc5976e26d594f, bavli.d75d8dbddfceffe11a34
- e5-large: bavli.6b6dacefd41d3dc15b5c, bavli.7be85959c6e0a950b0d7, bavli.dbe1e98d80b9938c3463, bavli.b4677ed651de9067a9f6, bavli.a70e38c2b344ab8b685d, bavli.7b579d7e914d5b503991, bavli.0814f6f6492da7054241, bavli.e7c34947e6d6c0a80bb8

### EVAL-YEV-121-3a

מהו המבחן להגדרת מים שיש להם סוף?

- bge-m3: bavli.6b6dacefd41d3dc15b5c, bavli.7f68465bf91a4b34fef1, bavli.21d9dfc01433639bf6c8, bavli.00b9216371553333e27e, bavli.569a2ce961b11872f4b5, bavli.639961f8d793af9d7788, bavli.c1c629e43180abb42872, bavli.7d7835d561dcbd33562f
- qwen3-embedding-0.6B: bavli.6b6dacefd41d3dc15b5c, bavli.7f68465bf91a4b34fef1, bavli.00b9216371553333e27e, bavli.569a2ce961b11872f4b5, bavli.7d7835d561dcbd33562f, bavli.a7de4787d03d1fd09223, tosefta.fdb0ce37fdbd01ccc746, bavli.9e809acc5976e26d594f
- e5-large: bavli.6b6dacefd41d3dc15b5c, bavli.7f68465bf91a4b34fef1, bavli.21d9dfc01433639bf6c8, bavli.569a2ce961b11872f4b5, bavli.00b9216371553333e27e, bavli.639961f8d793af9d7788, bavli.7d7835d561dcbd33562f, tosefta.fdb0ce37fdbd01ccc746

### EVAL-YEV-121-3b

כיצד הגיב שמואל להצעת רב לנדות את רב שילא בעקבות היתר שנתן לאשת הטובע?

- bge-m3: bavli.528fad41bf616406d8b7, bavli.e706ec75669fa01daac9, bavli.8e7cfee7614f9c97cf47, bavli.782652b161fbf1db223a, bavli.bdaf0323810c48a8335a, bavli.2e99133392a50c3e5319, bavli.63f2734df12e5007ffb1, bavli.90cd2fd4251ca35d21fe
- qwen3-embedding-0.6B: bavli.183652dc11fcdbfd1db0, bavli.63f2734df12e5007ffb1, bavli.9da2e5d46587d4ae387c, bavli.4e4a6b0f2476c116c2aa, bavli.782652b161fbf1db223a, bavli.8e7cfee7614f9c97cf47, bavli.639961f8d793af9d7788, bavli.632bb33bf2994c9623cb
- e5-large: bavli.782652b161fbf1db223a, bavli.63f2734df12e5007ffb1, bavli.8e7cfee7614f9c97cf47, bavli.4e4a6b0f2476c116c2aa, bavli.528fad41bf616406d8b7, bavli.bdaf0323810c48a8335a, bavli.09e5c05638535ca1a36b, bavli.9da2e5d46587d4ae387c

### EVAL-YEV-121-3c

מה היה שיקולו של רב שילא בהיתר אשת הטובע באגם, ומה הייתה טעותו?

- bge-m3: bavli.4e4a6b0f2476c116c2aa, bavli.dda60db0c89cf4a3e03a, bavli.6b6dacefd41d3dc15b5c, bavli.f7f28cd3e6deb27cdb4c, bavli.69c07da424927f064e2e, bavli.5a15ac183df2cad3967a, bavli.4f792288aec316dc2fbf, bavli.52fbacccfc1acd8a8d4d
- qwen3-embedding-0.6B: bavli.4e4a6b0f2476c116c2aa, bavli.ad142fafd2ea385489c9, bavli.f7f28cd3e6deb27cdb4c, bavli.d75d8dbddfceffe11a34, bavli.6b6dacefd41d3dc15b5c, bavli.56b0c55f916a5afb2b86, bavli.3e24ac137efbcdce37dd, bavli.02ca018ab6e8de54e3c1
- e5-large: bavli.4e4a6b0f2476c116c2aa, bavli.6b6dacefd41d3dc15b5c, bavli.d75d8dbddfceffe11a34, bavli.69c07da424927f064e2e, bavli.5a15ac183df2cad3967a, bavli.09e5c05638535ca1a36b, bavli.f7f28cd3e6deb27cdb4c, bavli.3a64bd136b82f9162ffe

### EVAL-YEV-121-3d

איזה פסוק אמר רב בשבח שמואל לאחר בירור המעשה של רב שילא?

- bge-m3: bavli.5a15ac183df2cad3967a, bavli.2e99133392a50c3e5319, bavli.f7f28cd3e6deb27cdb4c, bavli.8e7cfee7614f9c97cf47, bavli.5680431aaa4ceba81c6c, bavli.9da2e5d46587d4ae387c, bavli.90cd2fd4251ca35d21fe, bavli.43fc9a90c4523dd19a3c
- qwen3-embedding-0.6B: bavli.5a15ac183df2cad3967a, bavli.183652dc11fcdbfd1db0, bavli.f7f28cd3e6deb27cdb4c, bavli.8e7cfee7614f9c97cf47, bavli.b4677ed651de9067a9f6, bavli.545f683af3272b8728ee, bavli.e7c34947e6d6c0a80bb8, bavli.35edfdd9ee69010378e9
- e5-large: bavli.5a15ac183df2cad3967a, bavli.34d42174b2ce4e9a4bd9, bavli.4f90d815014dcb0f97f6, bavli.f7f28cd3e6deb27cdb4c, bavli.782652b161fbf1db223a, bavli.2e99133392a50c3e5319, bavli.d46998e91947491aba2f, bavli.109457cd7218e4655af5

### EVAL-YEV-121-4a

מה אירע לדייג שנכנס למחילת דגים בירדן, ומה מצא כשחזר לביתו?

- bge-m3: bavli.0b3bc5c212fb8bf342a1, bavli.6b6dacefd41d3dc15b5c, bavli.4f059741cf4fdeaf6b64, bavli.51eb31625f08adaba8a3, bavli.16bfc1f13326958e59db, bavli.b4677ed651de9067a9f6, bavli.21d9dfc01433639bf6c8, bavli.e7c34947e6d6c0a80bb8
- qwen3-embedding-0.6B: bavli.6b6dacefd41d3dc15b5c, bavli.0b3bc5c212fb8bf342a1, bavli.17f857e904238c8f44b4, bavli.16bfc1f13326958e59db, bavli.21d9dfc01433639bf6c8, bavli.f854223bd5c0b8df2222, bavli.ee621cf249b4aa0549ea, bavli.b4677ed651de9067a9f6
- e5-large: bavli.0b3bc5c212fb8bf342a1, bavli.6b6dacefd41d3dc15b5c, bavli.b4677ed651de9067a9f6, bavli.16bfc1f13326958e59db, bavli.661bdacb49325968e9ab, bavli.7be85959c6e0a950b0d7, bavli.17f857e904238c8f44b4, bavli.7185e9edb9e5da5ab5bc

### EVAL-YEV-121-4b

מה אמר רבי בעקבות חזרתו של הדייג שנחשב לטבוע?

- bge-m3: bavli.e7c34947e6d6c0a80bb8, bavli.5db2a669094495ba6492, bavli.d75d8dbddfceffe11a34, bavli.35edfdd9ee69010378e9, bavli.5a15ac183df2cad3967a, bavli.71f17a33032a41f3e412, bavli.00b9216371553333e27e, bavli.2360fb8d1e3e75bd79df
- qwen3-embedding-0.6B: bavli.e7c34947e6d6c0a80bb8, bavli.71f17a33032a41f3e412, bavli.35edfdd9ee69010378e9, bavli.7f68465bf91a4b34fef1, bavli.1bf9361f3bea072a735f, bavli.d46998e91947491aba2f, bavli.00b9216371553333e27e, bavli.795be141a9f41b3b059d
- e5-large: bavli.35edfdd9ee69010378e9, bavli.e7c34947e6d6c0a80bb8, bavli.7be85959c6e0a950b0d7, bavli.71f17a33032a41f3e412, bavli.5479e3ee5cd2749d2139, bavli.5a15ac183df2cad3967a, bavli.795be141a9f41b3b059d, bavli.8c68e7c5c341e1d58199

### EVAL-YEV-121-4c

מדוע אין חוששים למחילת דגים גם במים שיש להם סוף?

- bge-m3: bavli.6b6dacefd41d3dc15b5c, bavli.7f68465bf91a4b34fef1, bavli.00b9216371553333e27e, bavli.b4677ed651de9067a9f6, bavli.8473aba4294de3af745d, tosefta.fdb0ce37fdbd01ccc746, bavli.ad396a1f5f1205cb15e0, bavli.cddb294f79e240366905
- qwen3-embedding-0.6B: bavli.6b6dacefd41d3dc15b5c, bavli.7f68465bf91a4b34fef1, bavli.00b9216371553333e27e, bavli.15c1f37b844fe012ed0f, bavli.a7bc01c657740593c8c0, tosefta.fdb0ce37fdbd01ccc746, bavli.ad396a1f5f1205cb15e0, bavli.64cab300ca4a2fbad64e
- e5-large: bavli.6b6dacefd41d3dc15b5c, bavli.7f68465bf91a4b34fef1, bavli.b4677ed651de9067a9f6, bavli.00b9216371553333e27e, bavli.7be85959c6e0a950b0d7, bavli.9fa326a32edebf7ca0ef, tosefta.fdb0ce37fdbd01ccc746, bavli.cddb294f79e240366905

### EVAL-YEV-121-5a

מדוע רב אשי מציע להקל באשת תלמיד חכם שטבע במים שאין להם סוף?

- bge-m3: bavli.6b6dacefd41d3dc15b5c, bavli.7f68465bf91a4b34fef1, bavli.e9c7a0a840a0495c122a, bavli.a45cf6cd7bc2590cd6e3, bavli.639961f8d793af9d7788, bavli.f058eb13f33615191aef, bavli.fabc34df903899239c03, bavli.59c51b6801697d2fff85
- qwen3-embedding-0.6B: bavli.6b6dacefd41d3dc15b5c, bavli.7f68465bf91a4b34fef1, bavli.02ca018ab6e8de54e3c1, bavli.a45cf6cd7bc2590cd6e3, bavli.639961f8d793af9d7788, bavli.59c51b6801697d2fff85, bavli.ad142fafd2ea385489c9, bavli.8e7cfee7614f9c97cf47
- e5-large: bavli.6b6dacefd41d3dc15b5c, bavli.7f68465bf91a4b34fef1, bavli.e9c7a0a840a0495c122a, bavli.a45cf6cd7bc2590cd6e3, bavli.dcdb9681709f667eb963, bavli.639961f8d793af9d7788, bavli.59c51b6801697d2fff85, bavli.02ca018ab6e8de54e3c1

### EVAL-YEV-121-5b

מה המסקנה בנוגע לאשת תלמיד חכם שטבע במים שאין להם סוף, ומה ההבדל בין לכתחילה לבדיעבד?

- bge-m3: bavli.6b6dacefd41d3dc15b5c, bavli.7f68465bf91a4b34fef1, bavli.f42838f200688aa1824a, bavli.69c07da424927f064e2e, tosefta.fdb0ce37fdbd01ccc746, bavli.fbf596d410bdb9dafded, bavli.a56808101fbd849cb733, bavli.02ca018ab6e8de54e3c1
- qwen3-embedding-0.6B: bavli.6b6dacefd41d3dc15b5c, bavli.7f68465bf91a4b34fef1, bavli.02ca018ab6e8de54e3c1, bavli.03b71bd2c80809c9ec64, bavli.a7de4787d03d1fd09223, tosefta.fdb0ce37fdbd01ccc746, bavli.9e809acc5976e26d594f, bavli.f42838f200688aa1824a
- e5-large: bavli.6b6dacefd41d3dc15b5c, bavli.7f68465bf91a4b34fef1, bavli.f5ddb36952f0d326ac6e, bavli.69c07da424927f064e2e, bavli.f42838f200688aa1824a, bavli.eeb8f10397836696d8b6, tosefta.fdb0ce37fdbd01ccc746, bavli.9e809acc5976e26d594f

### EVAL-YEV-121-5c

כיצד ניצל רבי עקיבא מן הספינה שנשברה, ומה למדו חכמים מהתנהגותו כלפי הגלים?

- bge-m3: bavli.9e809acc5976e26d594f, bavli.7f68465bf91a4b34fef1, bavli.6a926377d976e79beadd, bavli.0426cfd086241d4c5735, bavli.7be85959c6e0a950b0d7, bavli.86ac6feee5facbb03df2, bavli.4944458cdd2652559db8, bavli.17f857e904238c8f44b4
- qwen3-embedding-0.6B: bavli.86ac6feee5facbb03df2, bavli.b41ee4481008b2df7dbf, bavli.6a926377d976e79beadd, bavli.7f68465bf91a4b34fef1, bavli.17f857e904238c8f44b4, bavli.0426cfd086241d4c5735, bavli.71f17a33032a41f3e412, bavli.ee621cf249b4aa0549ea
- e5-large: bavli.7f68465bf91a4b34fef1, bavli.4944458cdd2652559db8, bavli.86ac6feee5facbb03df2, bavli.6a926377d976e79beadd, bavli.71f17a33032a41f3e412, bavli.b0d00d9825965c4bd8f5, bavli.0426cfd086241d4c5735, bavli.21d9dfc01433639bf6c8

### EVAL-YEV-121-5d

מי היה החכם שניצל מן הספינה שעליה סיפר רבי עקיבא במעשה המקביל?

- bge-m3: bavli.fbf596d410bdb9dafded, bavli.86ac6feee5facbb03df2, bavli.6a926377d976e79beadd, bavli.7f68465bf91a4b34fef1, bavli.e7c34947e6d6c0a80bb8, bavli.0426cfd086241d4c5735, bavli.21d9dfc01433639bf6c8, bavli.71f17a33032a41f3e412
- qwen3-embedding-0.6B: bavli.9e809acc5976e26d594f, bavli.6a926377d976e79beadd, bavli.7f68465bf91a4b34fef1, bavli.71f17a33032a41f3e412, bavli.0426cfd086241d4c5735, bavli.4944458cdd2652559db8, bavli.26b250fbe81b1d7002b9, bavli.90cd2fd4251ca35d21fe
- e5-large: bavli.0b3bc5c212fb8bf342a1, bavli.9e809acc5976e26d594f, bavli.7f68465bf91a4b34fef1, bavli.db1c2da84cd0f6ad32dd, bavli.71f17a33032a41f3e412, bavli.6a926377d976e79beadd, bavli.86ac6feee5facbb03df2, bavli.21d9dfc01433639bf6c8

### EVAL-YEV-121-6b

מדוע תנא קמא אינו חושש שהנופל לבור נחשים ניצל בזכות היותו חבר, בניגוד לרבי יהודה המוזכר בשאלה?

- bge-m3: bavli.4f90d815014dcb0f97f6, bavli.661bdacb49325968e9ab, bavli.bdaf0323810c48a8335a, bavli.9e809acc5976e26d594f, bavli.2ec2d97e5b39fb74d4bc, bavli.eb6b75a89643f74d2ce7, bavli.2c436aae9bd4f76fcc06, bavli.301200ff5ed9cf7e6795
- qwen3-embedding-0.6B: bavli.4f90d815014dcb0f97f6, bavli.d46998e91947491aba2f, bavli.bcdb0fe4ea0112b6294f, bavli.23b0f409d2ae405d06e3, bavli.bdaf0323810c48a8335a, bavli.eb6b75a89643f74d2ce7, bavli.5a15ac183df2cad3967a, bavli.301200ff5ed9cf7e6795
- e5-large: bavli.bdaf0323810c48a8335a, bavli.301200ff5ed9cf7e6795, bavli.4f90d815014dcb0f97f6, bavli.eb6511e459e117708aba, bavli.59954f1406d916708a4f, bavli.661bdacb49325968e9ab, bavli.9e809acc5976e26d594f, bavli.eb6b75a89643f74d2ce7

### EVAL-YEV-121-7a1

מה הדין בעדות על אדם שנפל לכבשן אש לעניין היתר אשתו?

- bge-m3: bavli.32ac4067cf8fdcc63f7f, bavli.89b34475442ce6ff5b0b, bavli.6b6dacefd41d3dc15b5c, bavli.512b5e9c7e6bd20c3803, bavli.458537c9bcdef77a7d86, bavli.f7f28cd3e6deb27cdb4c, bavli.db9d3a495126071dff7e, bavli.f854223bd5c0b8df2222
- qwen3-embedding-0.6B: bavli.512b5e9c7e6bd20c3803, bavli.32ac4067cf8fdcc63f7f, bavli.6b6dacefd41d3dc15b5c, bavli.458537c9bcdef77a7d86, bavli.f7f28cd3e6deb27cdb4c, bavli.db9d3a495126071dff7e, bavli.f854223bd5c0b8df2222, bavli.5214d2899d5bf356b60d
- e5-large: bavli.db9d3a495126071dff7e, bavli.a94781675e573d6d04f3, bavli.512b5e9c7e6bd20c3803, bavli.89b34475442ce6ff5b0b, bavli.f7f28cd3e6deb27cdb4c, bavli.6b6dacefd41d3dc15b5c, bavli.e5fcdf61bf6a6a70720d, bavli.f854223bd5c0b8df2222

### EVAL-YEV-121-7a2

מה הדין לפי תנא קמא כשאדם נפל ליורה של יין או שמן רותחים?

- bge-m3: bavli.661bdacb49325968e9ab, bavli.2f290385aeb809013646, bavli.512b5e9c7e6bd20c3803, bavli.17f857e904238c8f44b4, bavli.7b579d7e914d5b503991, tosefta.821060f6305259f5ed7b, bavli.63f2734df12e5007ffb1, bavli.a873c10a86bd3d59d8b1
- qwen3-embedding-0.6B: bavli.2f290385aeb809013646, bavli.17f857e904238c8f44b4, bavli.4e4a6b0f2476c116c2aa, bavli.7f68465bf91a4b34fef1, bavli.27354d6ae44b03a13a75, bavli.512b5e9c7e6bd20c3803, bavli.2c7f9cec7bd55413b962, bavli.cbdf48b687c11ff3da22
- e5-large: bavli.661bdacb49325968e9ab, bavli.543d0c776d705a00ec84, bavli.d05c0a4c49478e0744dd, bavli.17f857e904238c8f44b4, bavli.7b579d7e914d5b503991, tosefta.821060f6305259f5ed7b, bavli.512b5e9c7e6bd20c3803, bavli.183652dc11fcdbfd1db0

### EVAL-YEV-121-7b

מדוע רבי אחא מבחין בין יורת שמן ליורת יין?

- bge-m3: bavli.71f17a33032a41f3e412, bavli.0426cfd086241d4c5735, bavli.35edfdd9ee69010378e9, bavli.a7de4787d03d1fd09223, bavli.e40d6350fdbc73d74392, bavli.661bdacb49325968e9ab, bavli.00b9216371553333e27e, bavli.6a926377d976e79beadd
- qwen3-embedding-0.6B: bavli.2c436aae9bd4f76fcc06, bavli.661bdacb49325968e9ab, bavli.6a926377d976e79beadd, bavli.26b250fbe81b1d7002b9, bavli.7f6bd66b3d1a4f36b544, bavli.71f17a33032a41f3e412, bavli.7f68465bf91a4b34fef1, bavli.fbf596d410bdb9dafded
- e5-large: bavli.0dbd4b9c2313efbc9291, bavli.661bdacb49325968e9ab, bavli.71f17a33032a41f3e412, bavli.b0d00d9825965c4bd8f5, bavli.3e24ac137efbcdce37dd, bavli.6a926377d976e79beadd, bavli.26b250fbe81b1d7002b9, bavli.d75d8dbddfceffe11a34

### EVAL-YEV-121-7c

מה משיבים חכמים לטענת רבי אחא שהיין מכבה את האש?

- bge-m3: bavli.a873c10a86bd3d59d8b1, bavli.661bdacb49325968e9ab, bavli.dc74452ed2273675978e, bavli.71f17a33032a41f3e412, bavli.3eec42cc5da21baf061c, bavli.7f68465bf91a4b34fef1, bavli.8e7cfee7614f9c97cf47, bavli.00b9216371553333e27e
- qwen3-embedding-0.6B: bavli.661bdacb49325968e9ab, bavli.7f68465bf91a4b34fef1, bavli.71f17a33032a41f3e412, bavli.26b250fbe81b1d7002b9, bavli.17f857e904238c8f44b4, bavli.ad92be1f5d7d6ce7947c, bavli.4f90d815014dcb0f97f6, bavli.3eec42cc5da21baf061c
- e5-large: bavli.661bdacb49325968e9ab, bavli.71f17a33032a41f3e412, bavli.e05429346e88e7da2ae4, bavli.8e7cfee7614f9c97cf47, bavli.ba1dc078c045ef9d72f0, bavli.b0d00d9825965c4bd8f5, bavli.52fbacccfc1acd8a8d4d, bavli.450c78f986448150bca6

### EVAL-YEV-121-8a

איזה נס מזהים חכמים בהישרדות האיש בבור שלושה ימים?

- bge-m3: bavli.6b6dacefd41d3dc15b5c, bavli.db1c2da84cd0f6ad32dd, bavli.0814f6f6492da7054241, bavli.e7c34947e6d6c0a80bb8, bavli.7be85959c6e0a950b0d7, bavli.eb6b75a89643f74d2ce7, bavli.21608f6e214e1360e3b3, bavli.7b579d7e914d5b503991
- qwen3-embedding-0.6B: bavli.0814f6f6492da7054241, bavli.e7c34947e6d6c0a80bb8, bavli.6b6dacefd41d3dc15b5c, bavli.eb6b75a89643f74d2ce7, bavli.ad142fafd2ea385489c9, bavli.0b0a038c339c07a59c32, bavli.720b67ed3ea62a21768b, bavli.db1c2da84cd0f6ad32dd
- e5-large: bavli.6b6dacefd41d3dc15b5c, bavli.db1c2da84cd0f6ad32dd, bavli.0814f6f6492da7054241, bavli.7be85959c6e0a950b0d7, bavli.e7c34947e6d6c0a80bb8, bavli.450c78f986448150bca6, bavli.4b3f8cda0f42ccda12fe, bavli.fbf596d410bdb9dafded

### EVAL-YEV-121-8b

מה אמר רבי יוחנן על הנשבע שלא יישן במשך שלושה ימים?

- bge-m3: bavli.7f6bd66b3d1a4f36b544, bavli.0426cfd086241d4c5735, bavli.18b770ca8144637906c2, bavli.db1c2da84cd0f6ad32dd, bavli.4eb296326ab812215668, bavli.d75d8dbddfceffe11a34, bavli.71e64c1df7cf1946b624, bavli.93882daca2babf9a528b
- qwen3-embedding-0.6B: bavli.18b770ca8144637906c2, bavli.d75d8dbddfceffe11a34, bavli.0317e78ca7d22fd64d98, bavli.4eb296326ab812215668, bavli.eb168e12ca34ab4702d9, bavli.4b3f8cda0f42ccda12fe, bavli.93882daca2babf9a528b, bavli.0426cfd086241d4c5735
- e5-large: bavli.cb1891e8c14bad7018ac, bavli.4eb296326ab812215668, bavli.49e2d79d778888811ffe, bavli.f125604a2394ec594dac, bavli.d75d8dbddfceffe11a34, bavli.eb168e12ca34ab4702d9, bavli.71e64c1df7cf1946b624, bavli.93882daca2babf9a528b

### EVAL-YEV-121-8c

מה הראיה שאפשר להתקיים שלושה ימים בלי אכילה ושתייה?

- bge-m3: bavli.9fbc9421aff95afb45cf, bavli.fc1ef11be770e15804ed, bavli.1f7f8226833d8a9794c0, bavli.145b8e48284f1328f890, bavli.450c78f986448150bca6, bavli.5e1ac092f04934c2893a, bavli.db1c2da84cd0f6ad32dd, bavli.f854223bd5c0b8df2222
- qwen3-embedding-0.6B: bavli.145b8e48284f1328f890, bavli.0317e78ca7d22fd64d98, bavli.3542ce76ba0425cc7008, bavli.1f7f8226833d8a9794c0, bavli.9fbc9421aff95afb45cf, bavli.4eb296326ab812215668, bavli.17f857e904238c8f44b4, bavli.0b0a038c339c07a59c32
- e5-large: bavli.db1c2da84cd0f6ad32dd, bavli.543d0c776d705a00ec84, bavli.9fbc9421aff95afb45cf, bavli.145b8e48284f1328f890, bavli.1f7f8226833d8a9794c0, bavli.4eb296326ab812215668, bavli.450c78f986448150bca6, bavli.b41ee4481008b2df7dbf

### EVAL-YEV-121-8d

כיצד משיב רבי מאיר לטענה שקירות השיש בבור אינם מאפשרים להישען ולישון?

- bge-m3: bavli.3eec42cc5da21baf061c, bavli.b3166a70d80b3a8dc53b, bavli.db1c2da84cd0f6ad32dd, bavli.71f17a33032a41f3e412, bavli.543d0c776d705a00ec84, bavli.720b67ed3ea62a21768b, bavli.fbf596d410bdb9dafded, bavli.26b250fbe81b1d7002b9
- qwen3-embedding-0.6B: bavli.26b250fbe81b1d7002b9, bavli.3eec42cc5da21baf061c, bavli.720b67ed3ea62a21768b, bavli.4f90d815014dcb0f97f6, bavli.80bdf4e0c1aa365204e2, bavli.6b6dacefd41d3dc15b5c, bavli.db1c2da84cd0f6ad32dd, bavli.71f17a33032a41f3e412
- e5-large: bavli.80bdf4e0c1aa365204e2, bavli.4f90d815014dcb0f97f6, bavli.b3166a70d80b3a8dc53b, bavli.720b67ed3ea62a21768b, bavli.db1c2da84cd0f6ad32dd, bavli.71f17a33032a41f3e412, bavli.3eec42cc5da21baf061c, bavli.26b250fbe81b1d7002b9

### EVAL-YEV-121-9a

באיזו שעה הודיע רבי חנינא בן דוסא שבתו של נחוניא עלתה מן הבור?

- bge-m3: bavli.db1c2da84cd0f6ad32dd, bavli.71e64c1df7cf1946b624, bavli.d75d8dbddfceffe11a34, bavli.f7f28cd3e6deb27cdb4c, bavli.35edfdd9ee69010378e9, bavli.71f17a33032a41f3e412, bavli.26b250fbe81b1d7002b9, bavli.52fbacccfc1acd8a8d4d
- qwen3-embedding-0.6B: bavli.db1c2da84cd0f6ad32dd, bavli.8c68e7c5c341e1d58199, bavli.1b697227536871a48d38, bavli.720b67ed3ea62a21768b, bavli.71e64c1df7cf1946b624, bavli.26b250fbe81b1d7002b9, bavli.35edfdd9ee69010378e9, bavli.d75d8dbddfceffe11a34
- e5-large: bavli.db1c2da84cd0f6ad32dd, bavli.26b250fbe81b1d7002b9, bavli.3a2ff0216c68e06eedab, bavli.71e64c1df7cf1946b624, bavli.d75d8dbddfceffe11a34, bavli.35edfdd9ee69010378e9, bavli.2ec2d97e5b39fb74d4bc, bavli.639961f8d793af9d7788

### EVAL-YEV-121-9d

איזה אסון נזכר בהמשך למעשה בת נחוניא, ומה למדו ממנו רבי אבא ורבי חנינא?

- bge-m3: bavli.db1c2da84cd0f6ad32dd, bavli.381ce878d9550b54a87f, bavli.71f17a33032a41f3e412, bavli.7b579d7e914d5b503991, bavli.3eec42cc5da21baf061c, bavli.4f90d815014dcb0f97f6, bavli.720b67ed3ea62a21768b, bavli.3a2ff0216c68e06eedab
- qwen3-embedding-0.6B: bavli.720b67ed3ea62a21768b, bavli.db1c2da84cd0f6ad32dd, bavli.9e809acc5976e26d594f, bavli.26b250fbe81b1d7002b9, bavli.3eec42cc5da21baf061c, bavli.71f17a33032a41f3e412, bavli.3a2ff0216c68e06eedab, bavli.d75d8dbddfceffe11a34
- e5-large: bavli.720b67ed3ea62a21768b, bavli.db1c2da84cd0f6ad32dd, bavli.26b250fbe81b1d7002b9, bavli.71f17a33032a41f3e412, bavli.3eec42cc5da21baf061c, bavli.d75d8dbddfceffe11a34, bavli.8a9afdcf0d8592d301f9, bavli.381ce878d9550b54a87f

### EVAL-YEV-121-10a

האם אפשר להעיד על מות אדם על סמך שיחת נשים שלא נאמרה כעדות רשמית?

- bge-m3: bavli.db9d3a495126071dff7e, bavli.59b76d190ec76f13b367, bavli.44453e7e0761cf01605d, bavli.a7de4787d03d1fd09223, bavli.63b978c43be8c68d547d, bavli.3eec42cc5da21baf061c, bavli.f125604a2394ec594dac, bavli.56b0c55f916a5afb2b86
- qwen3-embedding-0.6B: bavli.db9d3a495126071dff7e, bavli.56b0c55f916a5afb2b86, bavli.9e809acc5976e26d594f, bavli.59b76d190ec76f13b367, bavli.aaf3382461bd1932decb, bavli.acd060885c1d86de07bd, bavli.3eec42cc5da21baf061c, bavli.e5fcdf61bf6a6a70720d
- e5-large: bavli.db9d3a495126071dff7e, bavli.59b76d190ec76f13b367, bavli.f8aa4f5346cce4e0407b, bavli.832da63111c1790e7b51, bavli.89b34475442ce6ff5b0b, bavli.3eec42cc5da21baf061c, bavli.63b978c43be8c68d547d, bavli.4bea1f0ef7de486d190d

### EVAL-YEV-121-10b

מה צריכים הילדים לומר כדי שנדע שהשתתפו בהספד ובקבורה ולא רק התכוונו ללכת?

- bge-m3: bavli.512b5e9c7e6bd20c3803, bavli.6d181bcfed384736e690, bavli.7b579d7e914d5b503991, bavli.dcdb9681709f667eb963, bavli.16bfc1f13326958e59db, bavli.a00ec0c0a588d506eebf, bavli.9485eb8d5aa4b547c9cd, bavli.6e18c9b218dc39379a52
- qwen3-embedding-0.6B: bavli.512b5e9c7e6bd20c3803, bavli.e152be10addbd94aaebb, bavli.16bfc1f13326958e59db, bavli.51eb31625f08adaba8a3, bavli.b41ee4481008b2df7dbf, bavli.6e18c9b218dc39379a52, bavli.124c877804ed1d7ef58a, bavli.f854223bd5c0b8df2222
- e5-large: bavli.512b5e9c7e6bd20c3803, bavli.dcdb9681709f667eb963, bavli.7b579d7e914d5b503991, bavli.a00ec0c0a588d506eebf, bavli.33b1a504273c77bd6cca, bavli.50337b9df4c1717ba033, bavli.2fa1e3f33a87697fb720, bavli.51eb31625f08adaba8a3

### EVAL-YEV-121-10c

כיצד מוודאים שהילדים דיברו על אדם שמת ולא על חגב שקראו בשמו?

- bge-m3: bavli.db9d3a495126071dff7e, bavli.dcdb9681709f667eb963, bavli.4b3f8cda0f42ccda12fe, bavli.f7f28cd3e6deb27cdb4c, bavli.9485eb8d5aa4b547c9cd, bavli.77edbd8469b0948215d2, bavli.9fa326a32edebf7ca0ef, bavli.55bb3dbb7a11108edba0
- qwen3-embedding-0.6B: bavli.db9d3a495126071dff7e, bavli.55bb3dbb7a11108edba0, bavli.9e809acc5976e26d594f, bavli.f7f28cd3e6deb27cdb4c, bavli.d46998e91947491aba2f, bavli.80bdf4e0c1aa365204e2, bavli.74c8a52e519c6cb465b4, bavli.b16e03cacc37d285f6a8
- e5-large: bavli.db9d3a495126071dff7e, bavli.4449337272938752af3e, bavli.f7f28cd3e6deb27cdb4c, bavli.63b978c43be8c68d547d, bavli.512b5e9c7e6bd20c3803, bavli.55bb3dbb7a11108edba0, bavli.2efaffb8db1b9cda6336, bavli.5a15ac183df2cad3967a

### EVAL-YEV-121-11a

מה ההבדל בקבלת עדות מיתה בין אישה או ילד לבין גוי מבחינת כוונתם להעיד?

- bge-m3: bavli.639961f8d793af9d7788, bavli.a7de4787d03d1fd09223, bavli.f42838f200688aa1824a, bavli.d948e419374cbac98946, bavli.89b34475442ce6ff5b0b, bavli.44453e7e0761cf01605d, bavli.86ac6feee5facbb03df2, bavli.8ce255d808130e260696
- qwen3-embedding-0.6B: bavli.639961f8d793af9d7788, bavli.0985e92e631fde1d9e67, bavli.9e809acc5976e26d594f, bavli.89b34475442ce6ff5b0b, bavli.b16e03cacc37d285f6a8, bavli.86ac6feee5facbb03df2, bavli.ad142fafd2ea385489c9, bavli.e55ba9edea21eb1c0292
- e5-large: bavli.639961f8d793af9d7788, bavli.44453e7e0761cf01605d, bavli.dc0a87f43688c4e3eea5, bavli.832da63111c1790e7b51, bavli.f42838f200688aa1824a, bavli.db9d3a495126071dff7e, bavli.512b5e9c7e6bd20c3803, bavli.e51e55e88203c13df0ba

### EVAL-YEV-121-11b

כיצד מבחינים בדברי הגוי בין כוונה להעיד לבין כוונה להתיר את האישה לפי שמואל?

- bge-m3: bavli.639961f8d793af9d7788, bavli.f42838f200688aa1824a, bavli.183652dc11fcdbfd1db0, bavli.bdb52614708c28378058, bavli.512b5e9c7e6bd20c3803, bavli.e55ba9edea21eb1c0292, bavli.5992c34d0f6c4a8853ba, bavli.9da2e5d46587d4ae387c
- qwen3-embedding-0.6B: bavli.8206c63497fa00a827cb, bavli.639961f8d793af9d7788, bavli.183652dc11fcdbfd1db0, bavli.f42838f200688aa1824a, bavli.9da2e5d46587d4ae387c, bavli.0985e92e631fde1d9e67, bavli.b4677ed651de9067a9f6, bavli.fd7e91e67d2e31d1e7ca
- e5-large: bavli.639961f8d793af9d7788, bavli.512b5e9c7e6bd20c3803, bavli.f42838f200688aa1824a, bavli.db9d3a495126071dff7e, bavli.183652dc11fcdbfd1db0, bavli.e55ba9edea21eb1c0292, bavli.8206c63497fa00a827cb, bavli.545f683af3272b8728ee

### EVAL-YEV-121-11c

מה הייתה עמדת הזקנים ביחס לגוי המתכוון להעיד, וכיצד מעמידים בעקבותיה את המשנה?

- bge-m3: bavli.639961f8d793af9d7788, bavli.7c5f5bf5dfa354536776, bavli.63f2734df12e5007ffb1, bavli.dce5f467fef2b484c473, bavli.89b34475442ce6ff5b0b, bavli.b16e03cacc37d285f6a8, bavli.f8aa4f5346cce4e0407b, bavli.6e18c9b218dc39379a52
- qwen3-embedding-0.6B: bavli.63f2734df12e5007ffb1, bavli.639961f8d793af9d7788, bavli.4b3f8cda0f42ccda12fe, bavli.7b579d7e914d5b503991, bavli.ad142fafd2ea385489c9, bavli.b16e03cacc37d285f6a8, bavli.89b34475442ce6ff5b0b, bavli.7c5f5bf5dfa354536776
- e5-large: bavli.63f2734df12e5007ffb1, bavli.639961f8d793af9d7788, bavli.db9d3a495126071dff7e, bavli.6cf353b52f2f0824bfd0, bavli.dce5f467fef2b484c473, bavli.a00ec0c0a588d506eebf, bavli.2d0096d3a3c9ee999075, bavli.6e18c9b218dc39379a52

### EVAL-YEV-121-11d

איזה מקרה בגמרא מדגים גוי המסיח לפי תומו על מותו של יהודי?

- bge-m3: bavli.17f857e904238c8f44b4, bavli.e7c34947e6d6c0a80bb8, bavli.f7f28cd3e6deb27cdb4c, bavli.7b579d7e914d5b503991, bavli.4e4a6b0f2476c116c2aa, bavli.db1c2da84cd0f6ad32dd, tosefta.be74244e4d3efcd251e7, bavli.89b34475442ce6ff5b0b
- qwen3-embedding-0.6B: bavli.17f857e904238c8f44b4, bavli.7be85959c6e0a950b0d7, bavli.4b3f8cda0f42ccda12fe, bavli.3d61657baf6b547c2b53, bavli.f7f28cd3e6deb27cdb4c, bavli.4f90d815014dcb0f97f6, bavli.183652dc11fcdbfd1db0, bavli.9e809acc5976e26d594f
- e5-large: bavli.17f857e904238c8f44b4, bavli.7be85959c6e0a950b0d7, bavli.639961f8d793af9d7788, bavli.f125604a2394ec594dac, bavli.59954f1406d916708a4f, bavli.7b579d7e914d5b503991, bavli.4e4a6b0f2476c116c2aa, bavli.f7f28cd3e6deb27cdb4c

### EVAL-YEV-121-12a

מה אמר רב נחמן על חסא הטובע, ואיך הבינה זאת אשת חסא?

- bge-m3: bavli.dda60db0c89cf4a3e03a, bavli.63f2734df12e5007ffb1, bavli.59b76d190ec76f13b367, bavli.141e1add11b3bebbbbf2, bavli.5a15ac183df2cad3967a, bavli.a12f09042ca3638c541b, bavli.f7f28cd3e6deb27cdb4c, bavli.4a204b7ea5928bed2a2d
- qwen3-embedding-0.6B: bavli.59b76d190ec76f13b367, bavli.5a15ac183df2cad3967a, bavli.bd921a8481b82ce6fd98, bavli.f7f28cd3e6deb27cdb4c, bavli.db1c2da84cd0f6ad32dd, bavli.141e1add11b3bebbbbf2, bavli.9e809acc5976e26d594f, bavli.f854223bd5c0b8df2222
- e5-large: bavli.bdaf0323810c48a8335a, bavli.4f90d815014dcb0f97f6, bavli.d46998e91947491aba2f, bavli.5a15ac183df2cad3967a, bavli.f854223bd5c0b8df2222, bavli.9da2e5d46587d4ae387c, bavli.38b228552a8ccff79fe4, bavli.59b76d190ec76f13b367

### EVAL-YEV-121-12b

מה נלמד מכך שלא מחו בנישואי אשת חסא?

- bge-m3: bavli.512b5e9c7e6bd20c3803, bavli.59b76d190ec76f13b367, bavli.3326f3fddcb4b50e06d9, bavli.47ac3e59b29a2ebd6f4d, bavli.4f792288aec316dc2fbf, bavli.77b490b72b38535c99a9, bavli.3e5af145c669f9e8d864, bavli.09a0189b0b83109845b9
- qwen3-embedding-0.6B: bavli.512b5e9c7e6bd20c3803, bavli.59b76d190ec76f13b367, bavli.4f792288aec316dc2fbf, bavli.141e1add11b3bebbbbf2, bavli.d5012050919bad2f6e72, bavli.f7f28cd3e6deb27cdb4c, bavli.9e809acc5976e26d594f, bavli.a873c10a86bd3d59d8b1
- e5-large: bavli.f0433fb221027b487e12, bavli.512b5e9c7e6bd20c3803, bavli.4f792288aec316dc2fbf, bavli.a59140e86f49a89c9121, bavli.59b76d190ec76f13b367, bavli.77b490b72b38535c99a9, bavli.ad142fafd2ea385489c9, bavli.09a0189b0b83109845b9

### EVAL-YEV-121-12c

על סמך מה התיר רב נחמן את אשת חסא לפי הלשון האחרת?

- bge-m3: bavli.512b5e9c7e6bd20c3803, bavli.dda60db0c89cf4a3e03a, bavli.59b76d190ec76f13b367, bavli.ad142fafd2ea385489c9, bavli.09a0189b0b83109845b9, bavli.bdaf0323810c48a8335a, bavli.e6bcef214cd4077a9175, bavli.a873c10a86bd3d59d8b1
- qwen3-embedding-0.6B: bavli.512b5e9c7e6bd20c3803, bavli.141e1add11b3bebbbbf2, bavli.59b76d190ec76f13b367, bavli.bdaf0323810c48a8335a, bavli.f854223bd5c0b8df2222, bavli.5a15ac183df2cad3967a, bavli.9485eb8d5aa4b547c9cd, bavli.9e809acc5976e26d594f
- e5-large: bavli.dda60db0c89cf4a3e03a, bavli.4e4a6b0f2476c116c2aa, bavli.512b5e9c7e6bd20c3803, bavli.f854223bd5c0b8df2222, bavli.f0433fb221027b487e12, bavli.bdaf0323810c48a8335a, bavli.5a15ac183df2cad3967a, bavli.59b76d190ec76f13b367

### EVAL-YEV-121-12d

האם הגמרא מקבלת להלכה את ההיתר המיוחד שנתן רב נחמן לאשת חסא?

- bge-m3: bavli.639961f8d793af9d7788, bavli.dda60db0c89cf4a3e03a, bavli.0dbd4b9c2313efbc9291, bavli.bdaf0323810c48a8335a, bavli.63f2734df12e5007ffb1, bavli.4e4a6b0f2476c116c2aa, bavli.09a0189b0b83109845b9, bavli.3e5af145c669f9e8d864
- qwen3-embedding-0.6B: bavli.bdaf0323810c48a8335a, bavli.63f2734df12e5007ffb1, bavli.dda60db0c89cf4a3e03a, bavli.71e64c1df7cf1946b624, bavli.d46998e91947491aba2f, bavli.9485eb8d5aa4b547c9cd, bavli.5a15ac183df2cad3967a, bavli.639961f8d793af9d7788
- e5-large: bavli.639961f8d793af9d7788, bavli.4e4a6b0f2476c116c2aa, bavli.bdaf0323810c48a8335a, bavli.63f2734df12e5007ffb1, bavli.09a0189b0b83109845b9, bavli.dda60db0c89cf4a3e03a, bavli.a12f09042ca3638c541b, bavli.5a15ac183df2cad3967a

### EVAL-YEV-121-13a

כיצד איים הגוי על היהודי כדי שיכין מספוא לבהמתו בשבת?

- bge-m3: bavli.a873c10a86bd3d59d8b1, bavli.4f792288aec316dc2fbf, bavli.db9d3a495126071dff7e, bavli.7b579d7e914d5b503991, bavli.17f857e904238c8f44b4, bavli.db8ed222e10a9384d091, bavli.51a4376a5501708df30a, bavli.55bb3dbb7a11108edba0
- qwen3-embedding-0.6B: bavli.a873c10a86bd3d59d8b1, bavli.6a01fa5b5b07c2588f28, bavli.63f2734df12e5007ffb1, bavli.4f792288aec316dc2fbf, bavli.db9d3a495126071dff7e, bavli.1ca700dd4750d2f5cee7, bavli.a7de4787d03d1fd09223, bavli.0b0a038c339c07a59c32
- e5-large: bavli.a873c10a86bd3d59d8b1, bavli.17f857e904238c8f44b4, bavli.6a01fa5b5b07c2588f28, bavli.db9d3a495126071dff7e, bavli.7b579d7e914d5b503991, bavli.55bb3dbb7a11108edba0, bavli.45c987a0ecaa30983196, bavli.f854223bd5c0b8df2222

### EVAL-YEV-121-13b

מה למד רב יוסף מן הדין של מוכר גוי הטוען שפירותיו ערלה או נטע רבעי לעניין איום המיתה?

- bge-m3: bavli.e706ec75669fa01daac9, bavli.0b0a038c339c07a59c32, bavli.639961f8d793af9d7788, bavli.f7f28cd3e6deb27cdb4c, bavli.89b34475442ce6ff5b0b, bavli.7b579d7e914d5b503991, bavli.eb03a0599e1f9bbb43b5, bavli.5a15ac183df2cad3967a
- qwen3-embedding-0.6B: bavli.0317e78ca7d22fd64d98, bavli.179f592da41df63e3beb, bavli.35edfdd9ee69010378e9, bavli.d46998e91947491aba2f, bavli.2c436aae9bd4f76fcc06, bavli.4e4a6b0f2476c116c2aa, bavli.639961f8d793af9d7788, bavli.f7f28cd3e6deb27cdb4c
- e5-large: bavli.eb03a0599e1f9bbb43b5, bavli.f7f28cd3e6deb27cdb4c, bavli.dce5f467fef2b484c473, bavli.35edfdd9ee69010378e9, bavli.ab70e93fa2544eec1111, bavli.52a0a6c3b4d08a139069, bavli.639961f8d793af9d7788, bavli.5a15ac183df2cad3967a

