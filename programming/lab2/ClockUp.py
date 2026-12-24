import os

c = input("Введите прописную русскую букву C: ")
a = input("Введите имя исходного файла: ")
b = input("Введите имя результирующего файла: ")

if not os.path.exists(a):
    print("Файл не найден")
else:
    f = open(a, "r")
    g = f.read()
    f.close()

    h = g.split()
    k = []
    for m in h:
        if m[0] == c or m[0] == c.lower():
            k.append(m)

    f = open(b, "w")
    for m in k:
        f.write(m + "\n")
    f.close()
    print("Готово")
