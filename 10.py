from functools import reduce

mahsulot = [
    {"nomi": "non", "narx": 5000},
    {"nomi": "sut", "narx": 12000},
    {"nomi": "telefon", "narx": 2500000},
    {"nomi": "kitob", "narx": 85000},
    {"nomi": "noutbuk", "narx": 7000000},
    {"nomi": "qalam", "narx": 3000},
]

arzon = list(filter(lambda m: m["narx"] < 100000, mahsulot))
jami = reduce(lambda yigindi, m: yigindi + m["narx"], arzon, 0)

print("100 mingdan arzon mahsulotlar:")
for m in arzon:
    print(" *", m["nomi"], "->", m["narx"])

print("jami:", jami)