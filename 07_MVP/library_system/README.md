# Elektron kutubxona va kitob ijarasi tizimi (Variant 02)

Django + SQLite. Rollar: kutubxonachi, kitobxon. Asosiy qoida: band nusxa qayta berilmaydi.

## Ishga tushirish
```
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_data          # sintetik demo ma'lumot (--books 1000 bilan ko'proq)
python manage.py runserver
python manage.py test               # 17 ta test
```
Brauzerda http://127.0.0.1:8000/ oching.

## Demo hisoblar
- Kutubxonachi: `kutubxona` / `kutubxona123`
- Kitobxon: `kitobxon1` / `kitobxon1123`

## Modullar
books, copies, members, loans, fines (har biri alohida Django app).
SQL VIEW'lar: loans/migrations/0002_sql_views.py (v_book_overview, v_loan_status).
