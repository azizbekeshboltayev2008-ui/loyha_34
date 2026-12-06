# 1. Bitta talabaning ichma-ich lug'at ko'rinishidagi ma'lumotlarini yarating.
talaba = {
    "ism": "Ali",
    "familiya": "Valiyev",
    "manzil": {"shahar": "Termiz", "tuman": "Sariosiyo"},
}

# 2. Talabaning shaxsiy va ta'lim ma'lumotlarini alohida lug'atlarda saqlang.
talaba_info = {
    "shaxsiy": {"ism": "Ali", "yosh": 18},
    "talim": {"universitet": "TerDU", "kurs": 1, "guruh": 226},
}

# 3. Talabaning fanlari va baholarini ichma-ich lug'atda saqlang.
talaba_fanlar = {
    "ism": "Ali",
    "baholar": {"Matematika": 5, "Fizika": 4, "Dasturlash": 5},
}

# 4. Talabaning biror fan bo'yicha bahosini o'zgartiring.
talaba_fanlar["baholar"]["Fizika"] = 5

# 5. Ichma-ich lug'atdan talabaning familiyasini oling.
print("5-topshiriq:", talaba["familiya"])

# 6. Ichma-ich lug'atdan ma'lum fan bahosini oling.
print("6-topshiriq:", talaba_fanlar["baholar"]["Dasturlash"])

# 7. Bir nechta talabalarni ichma-ich lug'atda saqlang.
talabalar = {
    "t1": {"ism": "Ali", "baholar": {"Matematika": 5, "Fizika": 4}},
    "t2": {"ism": "Vali", "baholar": {"Matematika": 4, "Fizika": 3}},
    "t3": {"ism": "Sardor", "baholar": {"Matematika": 5, "Fizika": 5}},
}

# 8. Barcha talabalarning ismlarini chiqaring.
print("8-topshiriq:")
for t in talabalar.values():
    print(t["ism"])

# 9. Barcha talabalarning baholarini chiqaring.
print("9-topshiriq:")
for t in talabalar.values():
    print(t["ism"], "->", t["baholar"])

# 10. Har bir talabaning o'rtacha bahosini hisoblang.
print("10-topshiriq:")
for t in talabalar.values():
    ortacha = sum(t["baholar"].values()) / len(t["baholar"])
    print(f"{t['ism']}ning o'rtacha bahosi: {ortacha}")

# 11. Eng yuqori o'rtacha bahoga ega talabani toping.
eng_yaxshi = max(
    talabalar.values(),
    key=lambda t: sum(t["baholar"].values()) / len(t["baholar"]),
)
print("11-topshiriq: Eng yuqori o'rtacha baho:", eng_yaxshi["ism"])

# 12. Bir nechta mahsulotni ichma-ich lug'atda saqlang.
mahsulotlar = {
    "m1": {"nomi": "Noutbuk", "narxi": 7500000},
    "m2": {"nomi": "Sichqoncha", "narxi": 120000},
    "m3": {"nomi": "Klaviatura", "narxi": 250000},
}

# 13. Mahsulotlarning nomi va narxini chiqaring.
print("13-topshiriq:")
for m in mahsulotlar.values():
    print(f"{m['nomi']}: {m['narxi']} so'm")

# 14. Eng qimmat mahsulotni aniqlang.
eng_qimmat = max(mahsulotlar.values(), key=lambda m: m["narxi"])
print("14-topshiriq: Eng qimmat mahsulot:", eng_qimmat["nomi"])

# 15. Mahsulotlar sonini aniqlang.
print("15-topshiriq: Mahsulotlar soni:", len(mahsulotlar))

# 16. Universitetlar va ularning fakultetlarini ichma-ich lug'atda saqlang.
universitetlar = {
    "TerDU": {
        "Axborot texnologiyalari": 450,
        "Iqtisodiyot": 500,
    },
    "TATU": {
        "Kiberxavfsizlik": 600,
        "Dasturiy injiniring": 700,
    },
}

# 17. Fakultetlar bo'yicha talabalar sonini saqlang (16-topshiriqda birga saqlandi).
print("17-topshiriq:", universitetlar["TerDU"])

# 18. Talaba, fan va baholarni murakkab lug'atda saqlang.
jurnal = {
    "Ali": {"Matematika": 5, "Fizika": 4, "Ingliz tili": 5},
    "Vali": {"Matematika": 3, "Fizika": 4, "Ingliz tili": 4},
}

# 19. Ma'lum talabaning barcha baholarini chiqaring.
print("19-topshiriq: Alining baholari:", jurnal["Ali"])

# 20. Ma'lum fan bo'yicha barcha talabalar bahosini chiqaring.
print("20-topshiriq: Matematika baholari:")
for ism, fanlar in jurnal.items():
    print(ism, "->", fanlar["Matematika"])

# 21. Bir nechta sinflar va ularning o'quvchilarini lug'atda saqlang.
sinflar = {
    "10-A": ["Ali", "Vali", "Hasan"],
    "10-B": ["Husan", "Olim"],
}

# 22. Har bir sinfdagi o'quvchilar sonini aniqlang.
print("22-topshiriq:")
for sinf, oquvchilar in sinflar.items():
    print(f"{sinf} sinfida {len(oquvchilar)} ta o'quvchi bor.")

# 23. Shaharlar va ularning tumanlarini ichma-ich lug'atda saqlang.
shaharlar = {
    "Toshkent": ["Chilonzor", "Yunusobod", "Mirzo Ulug'bek"],
    "Termiz": ["Termiz shahri", "Angor", "Muzrabot"],
}

# 24. Mamlakatlar, shaharlar va aholi sonini uch darajali lug'atda saqlang.
mamlakatlar = {
    "O'zbekiston": {
        "Toshkent": {"aholi": 3000000},
        "Samarqand": {"aholi": 600000},
    },
    "Qozog'iston": {
        "Ostona": {"aholi": 1300000},
        "Olmaota": {"aholi": 2100000},
    },
}

# 25. Avtomobillar haqida marka, model, yil va narx ma'lumotlarini saqlang.
avtomobillar = {
    "avto1": {"marka": "Chevrolet", "model": "Cobalt", "yil": 2023, "narx": 13000},
    "avto2": {"marka": "Chevrolet", "model": "Malibu", "yil": 2024, "narx": 32000},
    "avto3": {"marka": "Kia", "model": "K5", "yil": 2022, "narx": 28000},
}

# 26. Bir nechta avtomobillardan eng yangi avtomobilni toping.
eng_yangi = max(avtomobillar.values(), key=lambda a: a["yil"])
print("26-topshiriq: Eng yangi avtomobil:", eng_yangi["model"], eng_yangi["yil"])

# 27. Ichma-ich lug'atdagi barcha narxlarning o'rtacha qiymatini hisoblang.
narxlar = [a["narx"] for a in avtomobillar.values()]
print("27-topshiriq: O'rtacha narx:", sum(narxlar) / len(narxlar))

# 28. Ichma-ich lug'atdan berilgan ID bo'yicha ma'lumot qidiring.
qidiruv_id = "avto2"
print("28-topshiriq:", avtomobillar.get(qidiruv_id, "Bunday ID topilmadi"))

# 29. Talabalar, fanlar va baholarni tahlil qiluvchi dastur yarating.
print("29-topshiriq: Talabalar tahlili:")
for ism, fanlar in jurnal.items():
    eng_yuqori_fan = max(fanlar, key=fanlar.get)
    eng_past_fan = min(fanlar, key=fanlar.get)
    print(f"{ism}: eng yuqori baho - {eng_yuqori_fan} ({fanlar[eng_yuqori_fan]}), "
          f"eng past baho - {eng_past_fan} ({fanlar[eng_past_fan]})")

# 30. Mini "Universitet ma'lumotlar bazasi" yarating:
# fakultet -> guruh -> talaba -> fanlar -> baholar ko'rinishidagi ma'lumotlar bilan ishlasin.
universitet_db = {
"Axborot texnologiyalari": {
"226-guruh": {
"Azizbek": {
"Dasturlash": 5,
"Matematika": 5,
"Fizika": 4,
},
"Lazizbek": {
"Dasturlash": 5,
"Matematika": 4,
"Fizika": 5,
},
}
}
}

print("30-topshiriq: Azizbekning Dasturlash bahosi:",
      universitet_db["Axborot texnologiyalari"]["226-guruh"]["Azizbek"]["Dasturlash"])