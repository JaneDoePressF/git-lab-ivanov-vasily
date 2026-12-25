import os

c = input("Введите прописную русскую букву C: ")
a = input("Введите имя исходного файла: ")
b = input("Введите имя результирующего файла: ")

if not a or not b:
    print("Имена файлов не заданы")
    exit()
if not os.path.exists(a):
    print("Файл не найден")
else:
    with open(a, "r", encoding="utf-8") as f:
        g = f.read()

    h = g.split()
    k = []
    for m in h:
        if m[0] == c or m[0] == c.lower():
            k.append(m)

    with open(b, "w", encoding="utf-8") as f:
        for m in k:
            f.write(m + "\n")
    print("Готово")
