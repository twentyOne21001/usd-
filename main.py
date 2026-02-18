print("Конвертер валют")
print("1 - USD в KGS")
print("2 - EUR в KGS")

choice = input("Выберите валюту (1 или 2): ")

try:
    amount = float(input("Введите сумму: "))

    if choice == "1":
        rate = 89  # курс доллара
        print("Результат:", amount * rate, "KGS")
    elif choice == "2":
        rate = 97  # курс евро
        print("Результат:", amount * rate, "KGS")
    else:
        print("Неверный выбор!")

except ValueError:
    print("Ошибка: нужно вводить число!")
