def qollash(f, royxat):
    natija = []
    for x in royxat:
        natija.append(f(x))
    return natija

matn = input("sonlarni probel bilan kiriting: ")
royxat = [int(s) for s in matn.split()]
print(qollash(abs, royxat))