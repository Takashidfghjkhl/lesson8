from random import choice
from string import printable
all_character = list(printable)[:-6]
status = False
while not status:
    count = int(input("Какой будет длина пароля: "))
    if count <7:
        print("Пароль слишком короткий, попробуйте ещё раз")
    elif count >20:
        print("Пароль слишком длинный, попробуйте ещё раз")
    else:
        status = True

while status:
    password = "".join([choice(all_character) for symbols in range(count)])
    print(f"Пароль: {password}")
    answer = input("Вам понравился пароль? да/нет: ")
    if answer == "да":
        print("Рады что вам понравилось!")
        status = False
    elif answer == "нет":
        print("Попробуем ещё раз.")
    else:
        print("попробуйте в другой раз")
        break
