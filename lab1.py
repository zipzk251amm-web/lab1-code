# Лабораторна робота
# Тема: Послідовні (лінійні) алгоритми в Python

a = int(input("Введіть ціле число a: "))
b = float(input("Введіть дробове число b: "))
c = int(input("Введіть ціле число c: "))
d = float(input("Введіть дробове число d: "))

results = []

results.append(a + b)
results.append(a - b)
results.append(a * b)
results.append(a / b)
results.append(a ** c)
results.append(a // c)
results.append(a % c)

print("\nСписок результатів обчислень:")
print(results)

print("\nКількість елементів у списку:", len(results))

print("Парні елементи списку:")
for elem in results:
    if elem % 2 == 0:
        print(elem)

results[1], results[4] = results[4], results[1]

print("\nСписок після обміну 2-го і 5-го елементів:")
print(results)

name = input("\nВведіть ваше прізвище та ім’я: ")

print("\nВиконавець лабораторної роботи:")
print(name)

print("\nВисновки:")
print("У ході лабораторної роботи було ознайомлено з лінійними алгоритмами.")
print("Отримано навички введення даних, обчислень та роботи зі списками.")
