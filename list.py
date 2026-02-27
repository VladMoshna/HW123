# zavd 1
text = input("Введіть числа через пробіл: ")
parts = text.split()
lst = []
for p in parts:
    lst.append(int(p))

s = 0
for i in lst:
    s += i

avg = s / len(lst)
print("Сума:", s)
print("Середнє:", avg)


# zavd 2
text = input("Введіть числа через пробіл: ")
parts = text.split()
lst = []
for p in parts:
    lst.append(int(p))

num = int(input("Введіть число для пошуку: "))

count = 0
for i in lst:
    if i == num:
        count += 1

print("Кількість:", count)


# zavd 3
text = input("Введіть числа через пробіл: ")
parts = text.split()
lst = []
for p in parts:
    lst.append(int(p))

s = 0
for i in lst:
    if i > 0:
        s += i

print("Сума додатних:", s)


# zavd 4
text = input("Введіть числа через пробіл: ")
parts = text.split()
lst = []
for p in parts:
    lst.append(int(p))

print("Індекси парних:", end=" ")
for i in range(len(lst)):
    if lst[i] % 2 == 0:
        print(i, end=" ")
print()


# zavd 5
text = input("Введіть числа через пробіл: ")
parts = text.split()
lst = []
for p in parts:
    lst.append(int(p))

unique = []
for i in lst:
    if i not in unique:
        unique.append(i)

print("Унікальні елементи:", unique)