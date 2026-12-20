from functools import reduce

while True:
    birinchi = input("birinchi so'z yoki gapni kiriting: ").strip()
    if birinchi != "":
        break
    print("xato!(hech narsa kiritilmadi)")

while True:
    ikkinchi = input("ikkinchi so'z yoki gapni kiriting: ").strip()
    if ikkinchi != "":
        break
    print("xato!(hech narsa kiritilmadi)")

sozlar = [birinchi, ikkinchi]
gap = reduce(lambda a, b: a + " " + b, sozlar)
print("javob:", gap)