#+title: Tict
def output_field():
    for x in gamefield:
        print(x)

def validate_input(field, row, col):
    if ((row == 0 or row == 1 or row == 2)
    and (col == 0 or col == 1 or col == 2)
    and field[row][col] == "_"):
        return True


# winning condition
def check_winning_condition():
    if ((gamefield[0][0] == "X" and gamefield[0][1] =="X" and gamefield[0][2] == "X") or
        (gamefield[1][0] == "X" and gamefield[1][1] =="X" and gamefield[1][2] == "X") or
    (gamefield[2][0] == "X" and gamefield[2][1] =="X" and gamefield[2][2] == "X") or
    (gamefield[0][0] == "X" and gamefield[1][0] =="X" and gamefield[2][0] == "X") or
    (gamefield[0][1] == "X" and gamefield[1][1] =="X" and gamefield[2][1] == "X") or
    (gamefield[0][2] == "X" and gamefield[1][2] =="X" and gamefield[2][2] == "X") or
    (gamefield[0][0] == "X" and gamefield[1][1] =="X" and gamefield[2][2] == "X") or
    (gamefield[2][0] == "X" and gamefield[1][1] =="X" and gamefield[0][2] == "X")):

        print("Player 1 has won the game")
        return True

    if ((gamefield[0][0] == "O" and gamefield[0][1] =="O" and gamefield[0][2] == "O") or
        (gamefield[1][0] == "O" and gamefield[1][1] =="O" and gamefield[1][2] == "O") or
    (gamefield[2][0] == "O" and gamefield[2][1] =="O" and gamefield[2][2] == "O") or
    (gamefield[0][0] == "O" and gamefield[1][0] =="O" and gamefield[2][0] == "O") or
    (gamefield[0][1] == "O" and gamefield[1][1] =="O" and gamefield[2][1] == "O") or
    (gamefield[0][2] == "O" and gamefield[1][2] =="O" and gamefield[2][2] == "O") or
    (gamefield[0][0] == "O" and gamefield[1][1] =="X" and gamefield[2][2] == "O") or
    (gamefield[2][0] == "O" and gamefield[1][1] =="X" and gamefield[0][2] == "O")):

        print("Player 2 has won the game")
        return True

f = "_"
gamefield = [[f, f, f],
             [f,f,f],
             [f,f,f]]

# at the start, output the game as well:
output_field()

for turn in range(5):
    # turn player 1
    player1_row = int(input("player 1 x-coordinate"))
    player1_col = int(input("player 1 y-coordinate"))
    if not (validate_input(gamefield, player1_row, player1_col)):
        print("input not valid, try again")
        player1_row = int(input("player 1 x-coordinate"))
        player1_col = int(input("player 1 y-coordinate"))
    gamefield[player1_row][player1_col] = "X"
    output_field()
    if (check_winning_condition()):
        break
    # turn player 2
    player2_row = int(input("player 2 x-coordinate"))
    player2_col = int(input("player 2 y-coordinate"))
    gamefield[player2_row][player2_col] = "O"
    if not (validate_input(gamefield, player2_row, player2_col)):
        print("input not valid, try again")
        player1_row = int(input("player 1 x-coordinate"))
        player1_col = int(input("player 1 y-coordinate"))
    gamefield[player1_row][player1_col] = "X"
    output_field()
    if (check_winning_condition()):
        breakactoe

def output_field():
    for x in gamefield:
        print(x)

def validate_input(field, row, col):
    if ((row == 0 or row == 1 or row == 2)
    and (col == 0 or col == 1 or col == 2)
    and field[row][col] == "_"):
        return True


# winning condition
def check_winning_condition():
    if ((gamefield[0][0] == "X" and gamefield[0][1] =="X" and gamefield[0][2] == "X") or
        (gamefield[1][0] == "X" and gamefield[1][1] =="X" and gamefield[1][2] == "X") or
    (gamefield[2][0] == "X" and gamefield[2][1] =="X" and gamefield[2][2] == "X") or
    (gamefield[0][0] == "X" and gamefield[1][0] =="X" and gamefield[2][0] == "X") or
    (gamefield[0][1] == "X" and gamefield[1][1] =="X" and gamefield[2][1] == "X") or
    (gamefield[0][2] == "X" and gamefield[1][2] =="X" and gamefield[2][2] == "X") or
    (gamefield[0][0] == "X" and gamefield[1][1] =="X" and gamefield[2][2] == "X") or
    (gamefield[2][0] == "X" and gamefield[1][1] =="X" and gamefield[0][2] == "X")):

        print("Player 1 has won the game")
        return True

    if ((gamefield[0][0] == "O" and gamefield[0][1] =="O" and gamefield[0][2] == "O") or
        (gamefield[1][0] == "O" and gamefield[1][1] =="O" and gamefield[1][2] == "O") or
    (gamefield[2][0] == "O" and gamefield[2][1] =="O" and gamefield[2][2] == "O") or
    (gamefield[0][0] == "O" and gamefield[1][0] =="O" and gamefield[2][0] == "O") or
    (gamefield[0][1] == "O" and gamefield[1][1] =="O" and gamefield[2][1] == "O") or
    (gamefield[0][2] == "O" and gamefield[1][2] =="O" and gamefield[2][2] == "O") or
    (gamefield[0][0] == "O" and gamefield[1][1] =="X" and gamefield[2][2] == "O") or
    (gamefield[2][0] == "O" and gamefield[1][1] =="X" and gamefield[0][2] == "O")):

        print("Player 2 has won the game")
        return True

f = "_"
gamefield = [[f, f, f],
             [f,f,f],
             [f,f,f]]

# at the start, output the game as well:
output_field()

for turn in range(5):
    # turn player 1
    player1_row = int(input("player 1 x-coordinate"))
    player1_col = int(input("player 1 y-coordinate"))
    if not (validate_input(gamefield, player1_row, player1_col)):
        print("input not valid, try again")
        player1_row = int(input("player 1 x-coordinate"))
        player1_col = int(input("player 1 y-coordinate"))
    gamefield[player1_row][player1_col] = "X"
    output_field()
    if (check_winning_condition()):
        break
    # turn player 2
    player2_row = int(input("player 2 x-coordinate"))
    player2_col = int(input("player 2 y-coordinate"))
    gamefield[player2_row][player2_col] = "O"
    if not (validate_input(gamefield, player2_row, player2_col)):
        print("input not valid, try again")
        player1_row = int(input("player 1 x-coordinate"))
        player1_col = int(input("player 1 y-coordinate"))
    gamefield[player1_row][player1_col] = "X"
    output_field()
    if (check_winning_condition()):
        break
#+title: Tictdef output_field():
    for x in gamefield:
        print(x)

def validate_input(field, row, col):
    if ((row == 0 or row == 1 or row == 2)
    and (col == 0 or col == 1 or col == 2)
    and field[row][col] == "_"):
        return True


# winning condition
def check_winning_condition():
    if ((gamefield[0][0] == "X" and gamefield[0][1] =="X" and gamefield[0][2] == "X") or
        (gamefield[1][0] == "X" and gamefield[1][1] =="X" and gamefield[1][2] == "X") or
    (gamefield[2][0] == "X" and gamefield[2][1] =="X" and gamefield[2][2] == "X") or
    (gamefield[0][0] == "X" and gamefield[1][0] =="X" and gamefield[2][0] == "X") or
    (gamefield[0][1] == "X" and gamefield[1][1] =="X" and gamefield[2][1] == "X") or
    (gamefield[0][2] == "X" and gamefield[1][2] =="X" and gamefield[2][2] == "X") or
    (gamefield[0][0] == "X" and gamefield[1][1] =="X" and gamefield[2][2] == "X") or
    (gamefield[2][0] == "X" and gamefield[1][1] =="X" and gamefield[0][2] == "X")):

        print("Player 1 has won the game")
        return True

    if ((gamefield[0][0] == "O" and gamefield[0][1] =="O" and gamefield[0][2] == "O") or
        (gamefield[1][0] == "O" and gamefield[1][1] =="O" and gamefield[1][2] == "O") or
    (gamefield[2][0] == "O" and gamefield[2][1] =="O" and gamefield[2][2] == "O") or
    (gamefield[0][0] == "O" and gamefield[1][0] =="O" and gamefield[2][0] == "O") or
    (gamefield[0][1] == "O" and gamefield[1][1] =="O" and gamefield[2][1] == "O") or
    (gamefield[0][2] == "O" and gamefield[1][2] =="O" and gamefield[2][2] == "O") or
    (gamefield[0][0] == "O" and gamefield[1][1] =="X" and gamefield[2][2] == "O") or
    (gamefield[2][0] == "O" and gamefield[1][1] =="X" and gamefield[0][2] == "O")):

        print("Player 2 has won the game")
        return True

f = "_"
gamefield = [[f, f, f],
             [f,f,f],
             [f,f,f]]

# at the start, output the game as well:
output_field()

for turn in range(5):
    # turn player 1
    player1_row = int(input("player 1 x-coordinate"))
    player1_col = int(input("player 1 y-coordinate"))
    if not (validate_input(gamefield, player1_row, player1_col)):
        print("input not valid, try again")
        player1_row = int(input("player 1 x-coordinate"))
        player1_col = int(input("player 1 y-coordinate"))
    gamefield[player1_row][player1_col] = "X"
    output_field()
    if (check_winning_condition()):
        break
    # turn player 2
    player2_row = int(input("player 2 x-coordinate"))
    player2_col = int(input("player 2 y-coordinate"))
    gamefield[player2_row][player2_col] = "O"
    if not (validate_input(gamefield, player2_row, player2_col)):
        print("input not valid, try again")
        player1_row = int(input("player 1 x-coordinate"))
        player1_col = int(input("player 1 y-coordinate"))
    gamefield[player1_row][player1_col] = "X"
    output_field()
    if (check_winning_condition()):
        breakactoe

def output_field():
    for x in gamefield:
        print(x)

def validate_input(field, row, col):
    if ((row == 0 or row == 1 or row == 2)
    and (col == 0 or col == 1 or col == 2)
    and field[row][col] == "_"):
        return True


# winning condition
def check_winning_condition():
    if ((gamefield[0][0] == "X" and gamefield[0][1] =="X" and gamefield[0][2] == "X") or
        (gamefield[1][0] == "X" and gamefield[1][1] =="X" and gamefield[1][2] == "X") or
    (gamefield[2][0] == "X" and gamefield[2][1] =="X" and gamefield[2][2] == "X") or
    (gamefield[0][0] == "X" and gamefield[1][0] =="X" and gamefield[2][0] == "X") or
    (gamefield[0][1] == "X" and gamefield[1][1] =="X" and gamefield[2][1] == "X") or
    (gamefield[0][2] == "X" and gamefield[1][2] =="X" and gamefield[2][2] == "X") or
    (gamefield[0][0] == "X" and gamefield[1][1] =="X" and gamefield[2][2] == "X") or
    (gamefield[2][0] == "X" and gamefield[1][1] =="X" and gamefield[0][2] == "X")):

        print("Player 1 has won the game")
        return True

    if ((gamefield[0][0] == "O" and gamefield[0][1] =="O" and gamefield[0][2] == "O") or
        (gamefield[1][0] == "O" and gamefield[1][1] =="O" and gamefield[1][2] == "O") or
    (gamefield[2][0] == "O" and gamefield[2][1] =="O" and gamefield[2][2] == "O") or
    (gamefield[0][0] == "O" and gamefield[1][0] =="O" and gamefield[2][0] == "O") or
    (gamefield[0][1] == "O" and gamefield[1][1] =="O" and gamefield[2][1] == "O") or
    (gamefield[0][2] == "O" and gamefield[1][2] =="O" and gamefield[2][2] == "O") or
    (gamefield[0][0] == "O" and gamefield[1][1] =="X" and gamefield[2][2] == "O") or
    (gamefield[2][0] == "O" and gamefield[1][1] =="X" and gamefield[0][2] == "O")):

        print("Player 2 has won the game")
        return True

f = "_"
gamefield = [[f, f, f],
             [f,f,f],
             [f,f,f]]

# at the start, output the game as well:
output_field()

for turn in range(5):
    # turn player 1
    player1_row = int(input("player 1 x-coordinate"))
    player1_col = int(input("player 1 y-coordinate"))
    if not (validate_input(gamefield, player1_row, player1_col)):
        print("input not valid, try again")
        player1_row = int(input("player 1 x-coordinate"))
        player1_col = int(input("player 1 y-coordinate"))
    gamefield[player1_row][player1_col] = "X"
    output_field()
    if (check_winning_condition()):
        break
    # turn player 2
    player2_row = int(input("player 2 x-coordinate"))
    player2_col = int(input("player 2 y-coordinate"))
    gamefield[player2_row][player2_col] = "O"
    if not (validate_input(gamefield, player2_row, player2_col)):
        print("input not valid, try again")
        player1_row = int(input("player 1 x-coordinate"))
        player1_col = int(input("player 1 y-coordinate"))
    gamefield[player1_row][player1_col] = "X"
    output_field()
    if (check_winning_condition()):
        break
