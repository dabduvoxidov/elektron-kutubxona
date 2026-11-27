# Elektron kutubxona — Variant 02
AT-11-24 | Abduvohidov Diyorbek

## Windows CMD
Loyiha papkasida (`manage.py` yonida):
```cmd
py -m pip install -r requirements.txt
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver
```
Brauzer: http://127.0.0.1:8000/ . Avval yaratilgan hisob bo‘lsa, qayta yaratish shart emas.

## Demo va test
Faqat yangi yoki zaxiralangan sinov bazasida `py manage.py seed_data` buyrug‘ini ishlating: u mavjud domen yozuvlari va superuser bo‘lmagan hisoblarni o‘chiradi. Demo hisoblar seed_data chiqishida beriladi.
```cmd
py manage.py test -v 2
py benchmark.py
```
17 avtomatik test 27.11.2026 kuni 79.774 soniyada OK bilan yakunlangan (14_Testing_QA papkasidagi dalil). `performance.csv` sintetik SQLite benchmark natijasidir.

## Himoya
Kitob va nusxa yarating, kitobxon tanlang, ijara yarating, band nusxani qayta berib ko‘ring, ijarani qaytaring. SQL VIEW: v_book_overview, v_loan_status. Shaxsiy ma’lumotlarni namoyishdan oldin almashtiring. GitHub URL: [talaba kiritadi].
