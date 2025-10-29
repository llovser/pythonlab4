def insert_before():
    A = list(map(int, input('Введіть список: ').split()))
    print(f"Початковий список: {A}")

    existing_elem = int(input('Введіть елемент, перед яким вставити: '))
    new_elem = int(input('Введіть новий елемент: '))

    if existing_elem in A:
        index = A.index(existing_elem)
        A.insert(index, new_elem)
        print(f"Оновлений список: {A}")
    else:
        print(f"Елемент {existing_elem} не знайдено у списку.")

    return A

insert_before()
