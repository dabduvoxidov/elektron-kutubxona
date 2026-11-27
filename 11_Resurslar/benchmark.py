# Run from library_system; does not modify db.sqlite3.
import sqlite3, csv, time, statistics, pathlib, tempfile
P=pathlib.Path.cwd()
def measure(c,sql,args=()):
    c.execute(sql,args).fetchall()
    return round(statistics.median([(lambda t: (c.execute(sql,args).fetchall(),(time.perf_counter()-t)*1000)[1])(time.perf_counter()) for _ in range(21)]),5)
rows=[]
for n in (100,1000,5000):
    with tempfile.TemporaryDirectory() as d:
        f=pathlib.Path(d)/'test.sqlite3'; c=sqlite3.connect(f)
        c.execute('CREATE TABLE auth_user(id integer primary key)')
        c.executescript((P/'schema.sql').read_text(encoding='utf-8-sig'))
        c.executemany('INSERT INTO books_book(title,author,isbn,year) VALUES(?,?,?,?)',[(f'Kitob {i:05}',f'Muallif {i%20}',str(i),2020) for i in range(n)])
        c.execute("INSERT INTO auth_user VALUES(1)"); c.execute("INSERT INTO members_member(full_name,phone,role,registered,user_id) VALUES('Demo','000','kitobxon','2026-11-27',1)")
        c.executemany("INSERT INTO copies_copy(inventory_number,status,book_id) VALUES(?,'berildi',?)",[(f'INV-{i}',i) for i in range(1,n+1)])
        c.executemany("INSERT INTO loans_loan(borrowed_date,due_date,copy_id,member_id) VALUES('2026-11-27',?, ?,1)",[(f'2026-12-{i%28+1:02}',i) for i in range(1,n+1)])
        c.commit(); size=f.stat().st_size
        for label,a,b,args in [('Pagination','SELECT * FROM books_book ORDER BY id','SELECT * FROM books_book ORDER BY id LIMIT 20',()),('Ijara indeksi','SELECT * FROM loans_loan WHERE due_date=?','SELECT * FROM loans_loan WHERE due_date=?',('2026-12-14',)),('Ustunlarni tanlash','SELECT * FROM books_book','SELECT id,title FROM books_book',())]:
            before=measure(c,a,args)
            if label=='Ijara indeksi': c.execute('CREATE INDEX idx_demo_due ON loans_loan(due_date)'); c.commit()
            after=measure(c,b,args)
            rows.append([n,label,before,after,round((before-after)/before*100,2) if before else '',size,f.stat().st_size,'Sintetik SQLite sinovi; 21 takror medianasi'])
        c.close()
with open(P/'performance.csv','w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f); w.writerow(['Yozuv','Usul','Oldin_ms','Keyin_ms','Tejalish_foiz','DB_oldin_bayt','DB_keyin_bayt','Izoh']); w.writerows(rows)
for name in ('db.sqlite3','static','templates'):
    p=P/name
    print(name, p.stat().st_size if p.is_file() else sum(x.stat().st_size for x in p.rglob('*') if x.is_file()) if p.exists() else 'mavjud emas')
print('Rasmlar bayt:',sum(x.stat().st_size for x in (P/'static').rglob('*') if x.is_file() and x.suffix.lower() in {'.png','.jpg','.jpeg','.webp','.svg','.gif'}))
print('performance.csv tayyor')
