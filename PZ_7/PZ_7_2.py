# Даны строки S, S1 и S2. Заменить в строке S первое вхождение строки S1
# на строку S2.
s = input("Введите строку S: ")
s1 = input("Введите строку S1: ")
s2 = input("Введите строку S2: ")

if not s1:
    print("Строка S1 не должна быть пустой.")
else:
    i = s.find(s1)
    if i == -1:
        result = s
    else:
        result = s[:i] + s2 + s[i + len(s1):]
    print("Исходная строка:", s)
    print("Результат:", result)