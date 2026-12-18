count = 0


def move(player, number):
    global count
    if player == "Петя":
        count += number
    elif player == "Ваня":
        count -= number


def game_over():
    if count > 0:
        result = "Петя"
    elif count < 0:
        result = "Ваня"
    else:
        result = "Ничья"
    return result