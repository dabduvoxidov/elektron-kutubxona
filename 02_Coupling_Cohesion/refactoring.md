# Refaktoring hisoboti: Coupling va Cohesion

**Loyiha:** Elektron kutubxona va kitob ijarasi tizimi (Variant 02)
**Bosqich:** 02. Coupling va Cohesion
**Talaba:** AT-11-24 guruh talabasi Abduvohidov Diyorbek

## 1. Kitob va Ijara modullarining to'g'ridan-to'g'ri bog'liqligi

Dastlabki (naif) loyihada modullar bir-biriga to'g'ridan-to'g'ri tayangan:

- Ijara moduli kitob nomini olish uchun `Kitob` modelini import qiladi.
- Kitob moduli "ijarada nechta nusxa bor" deb hisoblash uchun `Ijara` modelini import qiladi.
- Ijara view'i nusxa holatini (`copy.status = "band"`) o'zi o'zgartiradi.

**Xulosa:** Kitob va Ijara orasida ikki tomonlama bog'liqlik bor, ya'ni **yuqori coupling**. Biridagi o'zgarish ikkinchisini buzadi.

## 2. Nusxa ma'lumotlariga kirish: servis interfeysi

Nusxa holatiga kirish faqat `copies/services.py` orqali amalga oshiriladi:

```python
# copies/services.py  (Nusxa moduli: yagona interfeys)
def is_available(copy_id) -> bool: ...
def mark_borrowed(copy_id) -> None: ...
def mark_returned(copy_id) -> None: ...
def available_count(book_id) -> int: ...
```

Boshqa modullar `Copy` modelini to'g'ridan-to'g'ri o'zgartirmaydi.

## 3. "Kitob nusxasini ijaraga berish" uchun yagona mas'ul servis

```python
# loans/services.py
def rent_copy(copy_id, member_id, due_date):
    if not copies.services.is_available(copy_id):
        raise CopyUnavailableError("Bu nusxa band")   # FR-08
    loan = Loan.objects.create(copy_id=copy_id, member_id=member_id, due_date=due_date)
    copies.services.mark_borrowed(copy_id)
    return loan
```

View'lar faqat `rent_copy()` ni chaqiradi. Ijaraga berish qoidasi bitta joyda turadi.

## 4. Oldin/keyin jadvali (3 ta refaktoring)

| № | Oldin | Keyin | Coupling | Cohesion |
|---|---|---|---|---|
| 1 | Ijara view'i `copy.status = "band"` deb to'g'ridan-to'g'ri yozadi | `copies.services.mark_borrowed()` chaqiriladi | Yuqori → past | Nusxa holati faqat Nusxa modulida |
| 2 | Ijara logikasi (tekshirish, yaratish, holat o'zgartirish) view ichida tarqoq | Bitta `loans.services.rent_copy()` | O'rta → past | Past → yuqori |
| 3 | Kitob moduli `Ijara` ni import qilib band nusxalarni sanaydi | Kitob faqat `copies.services.available_count(book_id)` ni so'raydi | Yuqori → past | Kitob faqat kitob ishi bilan shug'ullanadi |

### Diagrammalar

- Oldin: `before.png`
- Keyin: `after.png`

Mermaid kodi `before.png` uchun:

```mermaid
flowchart LR
    K["Kitob"] <--> I["Ijara"]
    I -->|"status ni to'g'ridan-to'g'ri yozadi"| N["Nusxa"]
    I --> M["Kitobxon"]
    J["Jarima"] --> I
```

Mermaid kodi `after.png` uchun:

```mermaid
flowchart LR
    I["Ijara<br/>rent_copy()"] -->|"copies.services"| N["Nusxa"]
    N -->|"kitob_id"| K["Kitob"]
    I -->|"kitobxon_id"| M["Kitobxon"]
    J["Jarima"] -->|"ijara_id"| I
```

## 5. Bir modul o'zgarganda qolgan modullarga ta'siri

| O'zgargan modul | Ta'sirlanadigan modullar (oldin) | Ta'sirlanadigan modullar (keyin) |
|---|---|---|
| Nusxa (yangi holat qo'shildi) | Ijara, Kitob | Faqat Nusxa servislari |
| Kitob (yangi maydon qo'shildi) | Ijara | Hech biri |
| Ijara (muddat qoidasi o'zgardi) | Kitob, Jarima | Faqat Jarima |

**Natija:** refaktoringdan keyin o'zgarish ta'siri kamayadi, modullar mustaqil sinovdan o'tadi va har modul o'z mas'uliyatiga e'tibor qaratadi.
