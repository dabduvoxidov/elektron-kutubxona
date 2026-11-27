from django.db import migrations

BOOK_VIEW = """
CREATE VIEW v_book_overview AS
SELECT b.id AS book_id, b.title, b.author, b.isbn, b.year,
       COUNT(c.id) AS total_copies,
       COALESCE(SUM(CASE WHEN c.status IN ('mavjud', 'qaytarildi') THEN 1 ELSE 0 END), 0) AS available_copies
FROM books_book b
LEFT JOIN copies_copy c ON c.book_id = b.id
GROUP BY b.id, b.title, b.author, b.isbn, b.year;
"""

LOAN_VIEW = """
CREATE VIEW v_loan_status AS
SELECT l.id AS loan_id, b.title AS book_title, c.inventory_number, m.full_name AS member_name,
       l.borrowed_date, l.due_date, l.returned_date,
       CASE WHEN l.returned_date IS NOT NULL THEN 'qaytarildi'
            WHEN l.due_date < date('now') THEN 'muddati o''tgan'
            ELSE 'berildi' END AS loan_state
FROM loans_loan l
JOIN copies_copy c ON c.id = l.copy_id
JOIN books_book b ON b.id = c.book_id
JOIN members_member m ON m.id = l.member_id;
"""


class Migration(migrations.Migration):
    dependencies = [
        ("loans", "0001_initial"), ("books", "0001_initial"),
        ("copies", "0001_initial"), ("members", "0001_initial"), ("fines", "0001_initial"),
    ]
    operations = [
        migrations.RunSQL(BOOK_VIEW, "DROP VIEW IF EXISTS v_book_overview;"),
        migrations.RunSQL(LOAN_VIEW, "DROP VIEW IF EXISTS v_loan_status;"),
    ]
