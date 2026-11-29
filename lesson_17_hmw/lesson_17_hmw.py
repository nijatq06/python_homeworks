
kurslar = [
    {
        "id": 1,
        "ad": "Python Backend",
        "kateqoriya": "Proqramlaşdırma",
        "qiymet": 180,
        "bos_yer": 4,
        "aktiv": True,
    },
    {
        "id": 2,
        "ad": "Frontend",
        "kateqoriya": "Proqramlaşdırma",
        "qiymet": 160,
        "bos_yer": 0,
        "aktiv": True,
    },
    {
        "id": 3,
        "ad": "AI Development",
        "kateqoriya": "Süni intellekt",
        "qiymet": 220,
        "bos_yer": 6,
        "aktiv": True,
    },
    {
        "id": 4,
        "ad": "UI/UX Design",
        "kateqoriya": "Dizayn",
        "qiymet": 140,
        "bos_yer": 0,
        "aktiv": False,
    },
    {
        "id": 5,
        "ad": "Data Analytics",
        "kateqoriya": "Analitika",
        "qiymet": 200,
        "bos_yer": 3,
        "aktiv": True,
    },
    {
        "id": 6,
        "ad": "Graphic Design",
        "kateqoriya": "Dizayn",
        "qiymet": 130,
        "bos_yer": 2,
        "aktiv": True,
    },
    {
        "id": 7,
        "ad": "Python Basics",
        "kateqoriya": "Proqramlaşdırma",
        "qiymet": 100,
        "bos_yer": 0,
        "aktiv": False,
    },
    {
        "id": 8,
        "ad": "Machine Learning",
        "kateqoriya": "Süni intellekt",
        "qiymet": 250,
        "bos_yer": 5,
        "aktiv": True,
    },
]

kurs_adlari = [
    kurs["ad"]
    for kurs in kurslar
]
print(kurs_adlari)

qeydiyyata_aciq_kurslar = [
    kurs["ad"]
    for kurs in kurslar
    if kurs["aktiv"]
    and kurs["bos_yer"] > 0
]
print(qeydiyyata_aciq_kurslar)

kurs_statuslari = [
    (
        kurs["ad"],
        "Açıq" if kurs["aktiv"]  else "Bağlı"
    )
    for kurs in kurslar
]
print(kurs_statuslari)

aktiv_kurs_qiymetleri = {
    kurs["ad"]: kurs["qiymet"]
    for kurs in kurslar
    if kurs["aktiv"]
}
print(aktiv_kurs_qiymetleri) 

kateqoriyalar = {
    kurs["kateqoriya"]
    for kurs in kurslar
}
print(kateqoriyalar)

adlar = kurs_adlari[:3]
iterator = iter(adlar)

print(next(iterator, "Kurs qalmadi"))
print(next(iterator, "Kurs qalmadi"))
print(next(iterator, "Kurs qalmadi"))
print(next(iterator, "Kurs qalmadi"))

yeni_iter = iter(adlar)
print(next(yeni_iter))

def qeydiyyata_aciq_kurslari_getir(kurs_siyahisi):
    for kurs in kurs_siyahisi:
        if kurs["aktiv"] and kurs["bos_yer"] > 0:
            yield kurs
generator = qeydiyyata_aciq_kurslari_getir(kurslar)
print("Ilk iki kurs\n")
print(next(generator)["ad"])
print(next(generator)["ad"])

print("\n")

print("Qalan kurslar\n")

for x in generator:
    print(x["ad"])