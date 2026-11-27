# 03. Algoritmlar va ma'lumotlar tuzilmalari

**Loyiha:** Elektron kutubxona va kitob ijarasi tizimi (Variant 02)
**Talaba:** Abduvohidov Diyorbek

## 1. Ma'lumotlar tuzilmasi tanlovi (list, dict yoki set)

| Ma'lumot | Tuzilma | Sababi | Murakkablik |
|---|---|---|---|
| Nusxalar (id → nusxa yozuvi) | `dict` | ID bo'yicha tez qidiruv kerak | qidiruv O(1) |
| Band/berilgan nusxa ID'lari | `set` | "Bu ID band to'plamda bormi?" tekshiruvi va takror bo'lmaydi | tekshiruv O(1) |
| Kitoblar ro'yxati (qidirish/saralash uchun) | `list` | Tartib kerak, saralash va filtr o'tkaziladi | filtr O(n) |
| Ijara tarixi | `list` | Tartib bilan qo'shiladi, faqat o'qiladi | qo'shish O(1) |

## 2. 1-algoritm: Kitob nusxasini ijaraga berish

```
FUNKSIYA rent_copy(copy_id, member_id, due_date):
    1. agar copy_id NUSXALAR da yo'q bo'lsa:
           QAYTAR xato("Nusxa topilmadi")
    2. agar check_not_rented(copy_id) == YOLG'ON:      // 2-algoritm
           QAYTAR xato("Bu nusxa band")
    3. agar member_id KITOBXONLAR da yo'q bo'lsa:
           QAYTAR xato("Kitobxon topilmadi")
    4. agar due_date <= bugun:
           QAYTAR xato("Muddat noto'g'ri")
    5. ijara = yangi Ijara(copy_id, member_id, bugun, due_date)
    6. IJARALAR ga ijara qo'sh
    7. NUSXALAR[copy_id].holat = "berildi"
    8. BAND_TO'PLAM ga copy_id qo'sh
    9. QAYTAR ijara
```

**Big-O:** barcha qadamlar dict/set bo'yicha, shuning uchun vaqt **O(1)**, xotira O(1).

**Testlar:**

| № | Kirish | Kutilgan natija |
|---|---|---|
| T1-1 | copy_id=5 (mavjud), member_id=2, muddat=bugun+14 | Ijara yaratiladi, nusxa holati "berildi" |
| T1-2 | copy_id=12 (band) | Xato "Bu nusxa band", yangi ijara yo'q |

## 3. 2-algoritm: "Band nusxa qayta berilmasin" tekshiruvi (FR-08)

```
FUNKSIYA check_not_rented(copy_id):
    1. agar copy_id BAND_TO'PLAM da bo'lsa:
           QAYTAR YOLG'ON          // band yoki berilgan
    2. agar NUSXALAR[copy_id].holat in ("band", "berildi"):
           QAYTAR YOLG'ON
    3. QAYTAR HAQIQAT              // "mavjud" yoki "qaytarildi"
```

**Big-O:** set va dict bo'yicha tekshiruv, vaqt **O(1)**. Agar set bo'lmasa va ijaralar ro'yxati skanerlansa, bu O(L) bo'lar edi (L = ijaralar soni). Shuning uchun set tanlandi.

**Testlar:**

| № | Kirish | Kutilgan natija |
|---|---|---|
| T2-1 | copy_id holati "mavjud" | HAQIQAT |
| T2-2 | copy_id holati "band" (chegaraviy: muddati bugun tugaydigan ijara) | YOLG'ON |

## 4. 3-algoritm: Kitob yozuvlarini qidirish va saralash

```
FUNKSIYA search_books(kitoblar, so'z, holat_filtri, saralash_kaliti):
    1. natija = bo'sh ro'yxat
    2. HAR BIR kitob UCHUN kitoblar ichida:
           a. agar so'z bo'sh emas VA so'z (kichik harf) nomi yoki muallifida yo'q:
                  KEYINGISIGA o't
           b. agar holat_filtri berilgan VA
                  kitobning mavjud nusxalari soni == 0 (holat "mavjud" so'ralganda):
                  KEYINGISIGA o't
           c. natija ga kitob qo'sh
    3. natija ni saralash_kaliti (nomi / muallif / yil) bo'yicha sarala
    4. QAYTAR natija
```

**Big-O:** filtr **O(n)**, saralash **O(m log m)** (m ≤ n natija soni). Umumiy: **O(n + m log m)**, eng yomon holatda O(n log n).

**Testlar:**

| № | Kirish | Kutilgan natija |
|---|---|---|
| T3-1 | so'z="Alisher", saralash=nomi | Faqat muallifi/nomida "alisher" bor kitoblar, nom bo'yicha tartiblangan |
| T3-2 | so'z="" (bo'sh), kitoblar=[] (chegaraviy) | Bo'sh ro'yxat, xatosiz |

## 5. Blok-sxemalar

Fayllar: `flowchart_1.png`, `flowchart_2.png`, `flowchart_3.png`

### flowchart_1: rent_copy

```mermaid
flowchart TD
    S([Boshlash]) --> A{Nusxa mavjudmi?}
    A -- Yo'q --> E1[/Xato: Nusxa topilmadi/]
    A -- Ha --> B{check_not_rented?}
    B -- Yo'q --> E2[/Xato: Bu nusxa band/]
    B -- Ha --> C{Kitobxon mavjudmi?}
    C -- Yo'q --> E3[/Xato: Kitobxon topilmadi/]
    C -- Ha --> D{Muddat to'g'rimi?}
    D -- Yo'q --> E4[/Xato: Muddat noto'g'ri/]
    D -- Ha --> F[Ijara yaratish]
    F --> G[Holat = berildi]
    G --> H[copy_id ni BAND_TO'PLAM ga qo'shish]
    H --> R[/Ijarani qaytarish/]
    E1 --> X([Tugatish])
    E2 --> X
    E3 --> X
    E4 --> X
    R --> X
```

### flowchart_2: check_not_rented

```mermaid
flowchart TD
    S([Boshlash]) --> A{copy_id BAND_TO'PLAM da bormi?}
    A -- Ha --> F[/YOLG'ON/]
    A -- Yo'q --> B{Holat band yoki berildi?}
    B -- Ha --> F
    B -- Yo'q --> T[/HAQIQAT/]
    F --> X([Tugatish])
    T --> X
```

### flowchart_3: search_books

```mermaid
flowchart TD
    S([Boshlash]) --> A[natija = bo'sh ro'yxat]
    A --> B{Keyingi kitob bormi?}
    B -- Yo'q --> G[natijani saralash]
    B -- Ha --> C{So'z nom/muallifga mos keladimi?}
    C -- Yo'q --> B
    C -- Ha --> D{Holat filtriga mosmi?}
    D -- Yo'q --> B
    D -- Ha --> E[natija ga qo'shish]
    E --> B
    G --> R[/natijani qaytarish/]
    R --> X([Tugatish])
```
