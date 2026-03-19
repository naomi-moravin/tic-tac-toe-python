import random

def create_board():
    cards=["[ ]","[ ]","[ ]","[ ]","[ ]","[ ]","[ ]","[ ]","[ ]"]
    start_game(cards)

def start_game(cards):

    first_player_name = input("first player - what is your first name please?")
    first_symbol = (input(f"{first_player_name}, choose your symbol, If you don't want to choose yourself, press any other key :")).upper()

    if first_symbol not in ["X", "O"]:
        first_symbol = random.choice(["X", "O"])

    game_type= input("press C to play against computer, or any other key to play against friend").upper()

    if game_type =="C":
        second_player_name="computer"
    else:second_player_name = input("second player - what is your first name please?")

    if first_symbol == "X":
        second_symbol="O"
        print(f"{second_player_name}, your symbol is O")
    else:
        second_symbol="X"
        print(f"{second_player_name}, your symbol is X")
    return play_turn(first_player_name, first_symbol, second_player_name, second_symbol, cards, game_type)


def play_turn(first_player_name, first_symbol, second_player_name, second_symbol, cards, game_type):

    current_name = first_player_name
    current_symbol = first_symbol

    while True:

        while True:
            print_board(cards)
            if game_type == "C" and current_name == second_player_name:
                free_positions = []

                for i in range(9):
                    if cards[i] == "[ ]":
                        free_positions.append(i)

                position = random.choice(free_positions)
                print(f"computer chose {position}")

            else:
                try:
                    position = int(input(f"{current_name}, where do you want to place your {current_symbol}?"))
                except ValueError:
                    print("please enter a number between 0-8")
                    continue

            if position not in range(0,9):
                print("number has to be between 0-8")
                continue

            if cards[position] == "[ ]":
                cards[position] = f"[{current_symbol}]"
                break
            else:
                print("The place is already taken, please choose another place")

        status = check_status(cards)

        if status == "win":
            print_board(cards)
            print(f"{current_name} won!")
            end_game(cards)
            return

        if status == "tie":
            print_board(cards)
            print("no one won, it's a tie!")
            end_game(cards)
            return

        if current_name == first_player_name:
            current_name = second_player_name
            current_symbol = second_symbol
        else:
            current_name = first_player_name
            current_symbol = first_symbol


def print_board(cards):
    print()

    for i in range(len(cards)):
        print (cards[i], end=" ")
        if (i + 1) % 3 == 0:
            print()

    print()


def check_status(cards):
    if (
            cards[0] == cards[1] == cards[2] != "[ ]" or
            cards[3] == cards[4] == cards[5] != "[ ]" or
            cards[6] == cards[7] == cards[8] != "[ ]" or
            cards[0] == cards[3] == cards[6] != "[ ]" or
            cards[1] == cards[4] == cards[7] != "[ ]" or
            cards[2] == cards[5] == cards[8] != "[ ]" or
            cards[0] == cards[4] == cards[8] != "[ ]" or
            cards[2] == cards[4] == cards[6] != "[ ]"
    ):
        status= "win"
        return status

    elif "[ ]" not in cards:
        status="tie"
        return status
    else: return

def end_game(cards):
    start_again=input("game is over, press r  to start again")
    if start_again=="r" or start_again=="R":
        create_board()
    else:return


if __name__ == "__main__":
    create_board()
