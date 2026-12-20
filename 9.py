from functools import reduce

def uzunlik(matn):
    return len(matn.replace(" ", ""))

while True:
    matn = input("so'z, son yoki gaplarni vergul bilan ajratib kiriting: ")
    royxat = []
    for q in matn.split(","):
        q = q.strip()
        if q != "":
            royxat.append(q)
    if len(royxat) > 0:
        break
    print("xato!(hech narsa kiritilmadi)")

eng_uzun = reduce(lambda a, b: a if uzunlik(a) >= uzunlik(b) else b, royxat)
print("javob: ", eng_uzun, " ->", uzunlik(eng_uzun), "ta belgi")