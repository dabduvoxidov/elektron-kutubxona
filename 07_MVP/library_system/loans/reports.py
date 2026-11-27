"""SQL VIEW'lardan o'qiydigan hisobotlar (10-bosqich)."""
from django.db import connection


def _rows(sql, params=()):
    with connection.cursor() as cur:
        cur.execute(sql, params)
        cols = [c[0] for c in cur.description]
        return [dict(zip(cols, r)) for r in cur.fetchall()]


def overdue_loans(limit=10):
    return _rows("SELECT * FROM v_loan_status WHERE loan_state = %s ORDER BY due_date LIMIT %s",
                 ["muddati o'tgan", limit])


def books_without_available(limit=10):
    return _rows("SELECT * FROM v_book_overview WHERE total_copies > 0 AND available_copies = 0 ORDER BY title LIMIT %s",
                 [limit])
