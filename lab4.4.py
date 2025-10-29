def search_value():

    A = list(map(int, input('Введіть список чисел: ').split()))


    print("Список:", A)

    value = int(input('Введіть значення для пошуку: '))

    if value in A:
        index = A.index(value)
        print(f"Значення {value} знайдено на індексі {index}.")
    else:
        print(f"Значення {value} не знайдено в списку.")

    return A

search_value()
