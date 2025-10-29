def find_max_element(arr):
    return max(arr)

N = int(input("Введіть кількість елементів у масиві: "))
arr = []

for i in range(N):
    number = float(input(f"Введіть елемент {i+1}: "))
    arr.append(number)

max_element = find_max_element(arr)

print(f"Максимальний елемент у масиві: {max_element}")
