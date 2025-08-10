from random import choice
from string import printable
all_character = list(printable)[:-6]
long_password = False
while True:
    count = int(input("Какой будет длина пароля: "))
    if count <7:
        print("Пароль слишком короткий, попробуйте ещё раз")
    elif count >20:
        print("Пароль слишком длинный, попробуйте ещё раз")
    else:
        break

status = False
while status == False:
    password = "".join(choice(all_character) for i in range(count))
    print(f"Пароль: {password.strip()}")
    answer = input("Вам понравился пароль? да/нет: ")
    if answer == "да":
        print("Рады что вам понравилось!")
        status = True
    else:
        print("Попробуем ещё раз.")
    