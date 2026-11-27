# 11-bosqich — Resurslardan samarali foydalanish

`benchmark.py` haqiqiy schema.sql asosida vaqtinchalik sintetik SQLite bazalarini yaratadi. 100, 1000 va 5000 kitob, nusxa hamda ijara yozuvlari; har so‘rov 21 marta, medianasi millisekundda. Asl db.sqlite3 o‘zgarmaydi. performance.csv natijalari sinov muhiti uchun; brauzer yuklanish vaqti emas.

## Uch optimallashtirish
- Pagination: ORDER BY id LIMIT 20. Django Paginator bilan sahifalash tavsiya etiladi; barcha kitoblarni birdan yuklash o‘rniga 20 yozuv.
- Ijara qidiruvi: due_date indeksini vaqtinchalik bazada qo‘llash; EXPLAIN QUERY PLAN orqali SCAN va SEARCH farqini tekshirish. Real loyihaga indeks Django migration orqali, sinovdan keyin kiritiladi.
- Keraksiz ustunlarni uzatmaslik: SELECT id,title. Natija to‘plami qisqaradi; faqat shu maydonlar kerak bo‘lganda qo‘llanadi.

## Mahalliy tekshiruv
1. benchmark.py, schema.sql fayllarini manage.py yoniga qo‘ying. `py benchmark.py` buyrug‘i performance.csv ni yaratadi va DB/static/templates/rasmlar hajmini baytda chiqaradi. Natijani skrinshot qiling.
2. Chrome F12 → Network → Disable cache; kitoblar sahifasini qayta yuklang, Load va transferred qiymatlarini yozing. 100/1000/5000 yozuvli alohida test bazalarida takrorlang; real bazaga test yozuvlari kiritmang. Ushbu HTTP o‘lchovlar hozircha bajarilmagan.
3. Ijara yaratishda Django DEBUG rejimida CaptureQueriesContext yoki Debug Toolbar yordamida SQL sonini o‘lchang. Bir xil copy/member qayta o‘qilishi va N+1 so‘rovlarini tekshiring; select_related('copy__book','member') ro‘yxat uchun tavsiya. Ijara yaratishdagi haqiqiy ortiqcha so‘rovlar kod/profil bo‘lmagani sababli aniqlanmagan.
4. Oldin/keyin bir xil sharoitda solishtiring, natija va skrinshotlarni saqlang. Indeks yozish xarajati va DB hajmini oshirishi mumkin. 
