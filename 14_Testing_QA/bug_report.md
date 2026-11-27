# BR-01 — ISBN validatsiyasi
- Muhit: lokal Django, Windows, Chrome.
- Qadam: Yangi kitob formasida ISBN sifatida 9780000000002 kiriting va saqlashga urining.
- Kutilgan: 10–17 raqam/defis formatiga mos qiymat format tekshiruvidan o‘tadi (qo‘shimcha ISBN qoidalari bo‘lsa, aniq xabar beriladi).
- Amaldagi: “ISBN 10-17 ta raqam/defisdan iborat bo‘lsin” xabari.
- Dalil: image(20261127-113038).png.
- Holat: ochiq, qayta tekshirish kerak. Boshqa qiymat bilan kitob qo‘shilgan; kod tuzatilgani tasdiqlanmagan.
- Taklif: HTML pattern, JS regex, Django validator va checksum talablarini solishtirish; oddiy, defisli va noto‘g‘ri qiymatlar bilan qayta sinash.

# QA yakuni
19 test: 5 PASS, 4 PASS* (talaba tasdig‘i), 10 NT. NT testlarni lokal ilovada bajarib, test_cases.csv ni yangilang.
