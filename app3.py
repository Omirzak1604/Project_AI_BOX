login = "Omirzak"
password = "12345"

attempts = 3

while attempts > 0:
    a = input(f"Введите логин:")
    b = input(f"Введите пароль:")

    if a == login and b == password:
        print(f"Вы ввели правильный логин и пароль! Доступ разрешен!")
        break

    else:
        attempts -= 1
    if attempts > 0:
        print(f"Вы ввели неправильный логин или пароль. Осталось попыток: {attempts}")

    else:
        print(f"Аккаунт заблокирован!") 
