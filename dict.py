# zavd 1
dictionary = {
    "apple": "яблуко",
    "book": "книга",
    "cat": "кіт",
    "dog": "собака",
    "sun": "сонце"
}

word = input("Введіть слово англійською: ")

if word in dictionary:
    print("Переклад:", dictionary[word])
else:
    print("Слово не знайдено")


# zavd 2
n = int(input("Введіть кількість друзів: "))

all_players_games = []

for i in range(n + 1):
    text = input("Введіть ігри через пробіл: ")
    games = text.split()
    all_players_games.append(games)

common_games = all_players_games[0]

for games in all_players_games[1:]:
    new_common = []
    for game in common_games:
        if game in games:
            new_common.append(game)
    common_games = new_common

print("Ігри, в які можуть зіграти всі:", common_games)