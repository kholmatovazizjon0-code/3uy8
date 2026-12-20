amallar = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
    "**": lambda a, b: a ** b,
}

def son(savol):
    while True:
        matn = input(savol).strip()
        if matn.lstrip("-").replace(".", "", 1).isdigit():
            return float(matn)
        print("xato!(son kiriting)")

a = son("birinchi sonni kiriting: ")

amal = input("amallar (+, -, *, /, **): ")
while amal not in amallar:
    print("xato!(noma'lum amal)")
    amal = input("amallar (+, -, *, /, **): ")

b = son("ikkinchi sonni kiriting: ")

if amal == "/" and b == 0:
    print("xato!(0 ga bo'lish mumkin emas)")
else:
    natija = amallar[amal](a, b)
    if natija == int(natija):
        natija = int(natija)
    print("javob:", natija)