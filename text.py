while True: 
    A = str(input("Nhap ten nguoi thu 1: "))
    if A.isalpha():
        break
    else:
        print("Nhap lai")

while True:
    B = str(input("Nhap ten nguoi thu 2: "))
    if B.isalpha():
        break
    else:
        print("Nhap lai")

print("Set 1")

a = int(input("Nhap so diem nguoi thu 1: "))
b = int(input("Nhap so diem nguoi thu 2: "))

if a > b:
    print(f"{A} thang")
    print(f"{B} thua")
    print(f"{a} - {b}")
    x = 1
    y = 0
elif a < b:
    print(f"{B} thang")
    print(f"{A} thua")
    print(f"{a} - {b}")
    y = 1
    x = 0

print("Set 2")

c = int(input("Nhap so diem nguoi thu 1: "))
d = int(input("Nhap so diem nguoi thu 2: "))

if c > d:
    print(f"{A} thang")
    print(f"{B} thua")
    print(f"{c} - {d}")
    x += 1
elif c < d:
    print(f"{B} thang")
    print(f"{A} thua")
    print(f"{c} - {d}")
    y += 1

if a > b and c < d:
    print("Set 3")
    e = int(input("Nhap so diem nguoi thu 1: "))
    f = int(input("Nhap so diem nguoi thu 2: "))

    if e > f:
        print(f"{A} thang")
        print(f"{B} thua")
        print(f"{e} - {f}")
        x += 1
        print(f"Chuc mung {A} da thang")
        print(f"{x} - {y}")

    elif c < d:
        print(f"{B} thang")
        print(f"{A} thua")
        print(f"{e} - {f}")
        y += 1
        print(f"Chuc mung {B} da thang")
        print(f"{x} - {y}")

elif x == 2:
    print(f"Chuc mung {A} da thang")
    print(f"{x} - {y}")
elif y == 2:
    print(f"Chuc mung {B} da thang")
    print(f"{x} - {y}")
