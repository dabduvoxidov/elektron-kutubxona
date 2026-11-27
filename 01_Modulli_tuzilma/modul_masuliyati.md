# Modul mas'uliyati jadvali (01-bosqich)

**Loyiha:** Elektron kutubxona va kitob ijarasi tizimi (Variant 02)
**Talaba:** AT-11-24-guruh talabasi Abduvohidov Diyorbek 

## 1. Modullar, kirish/chiqish va mas'uliyat

| Modul (Django app) | Javobgarlik | Kirish | Chiqish | FR |
|---|---|---|---|---|
| Kitob (`books`) | Kitob yozuvlari va qidiruv/filtr | nomi, muallif, ISBN, yil; qidiruv so'zi | kitoblar ro'yxati, kitob kartochkasi | FR-01, FR-07 |
| Nusxa (`copies`) | Nusxalar va ularning holati (mavjud/band/berildi/qaytarildi) | kitob ID, inventar raqami, yangi holat | nusxa holati, mavjud nusxalar ro'yxati | FR-02, FR-08 |
| Kitobxon (`members`) | Kitobxon yozuvlari, login/logout, rollar | F.I.Sh., telefon, login, parol | sessiya, foydalanuvchi roli | FR-03, FR-06 |
| Ijara (`loans`) | Ijarani yaratish, tahrirlash, qaytarish | nusxa ID, kitobxon ID, muddat | ijara yozuvi, tasdiq yoki rad xabari | FR-04, FR-08 |
| Jarima (`fines`) | Kechikish uchun jarimani hisoblash va boshqarish | ijara ID, kechikkan kunlar | jarima yozuvi va summasi | FR-05 |

Nusxa holatini **faqat Nusxa moduli** o'zgartiradi; Ijara uning servisini chaqiradi. Shu sababli mas'uliyatlar takrorlanmaydi.

## 2. "Kitob nusxasini ijaraga berish" jarayonining 3 ta funksiyasi

| № | Funksiya | Modul | Vazifasi |
|---|---|---|---|
| 1 | `check_availability(copy_id)` | Nusxa | Holat "mavjud" ekanini tekshiradi (FR-08) |
| 2 | `create_loan(copy_id, member_id, due_date)` | Ijara | Ijara yozuvini yaratadi |
| 3 | `mark_copy_borrowed(copy_id)` | Nusxa | Holatni "band" → "berildi" ga o'tkazadi |

## 3. Kitob va Ijara orasidagi ma'lumot oqimi

```
Kitob  →(kitob_id)→  Nusxa  →(nusxa_id)→  Ijara
```

Kitob va Ijara bir-biri bilan to'g'ridan-to'g'ri bog'lanmaydi, oqim Nusxa orqali o'tadi.

## 4. Component diagramma

Diagramma: `modules.png` (5 modul, 6 bog'lanish).
