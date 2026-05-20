import random

def check_spot(spot, matrix):
    while not any(spot in row for row in matrix):
        spot = input('Spot taken, choose again: (1-9)\n')
    return spot

def check_win(matrix):
    win_list = [
        [(0, 0), (0, 1), (0, 2)],
        [(1, 0), (1, 1), (1, 2)],
        [(2, 0), (2, 1), (2, 2)],
        [(0, 0), (1, 0), (2, 0)],
        [(0, 1), (1, 1), (2, 1)],
        [(0, 2), (1, 2), (2, 2)],
        [(0, 0), (1, 1), (2, 2)],
        [(0, 2), (1, 1), (2, 0)],
    ]
    x_indices = {(i, j) for i, row in enumerate(matrix) for j, val in enumerate(row) if val == 'X'}
    o_indices = {(i, j) for i, row in enumerate(matrix) for j, val in enumerate(row) if val == 'O'}

    for index in win_list:
        if set(index).issubset(x_indices):
            print('Player 1 wins! \n')
            return True
        if set(index).issubset(o_indices):
            print('Player 2 wins! \n')
            return True

    return False

def check_draw(grid) -> bool:
    num_list = ['1', '2', '3', '4', '5', '6', '7', '8', '9']
    checked = []
    for num in num_list:

        if num not in grid:
            checked.append(num)

            if len(checked) == len(num_list):
                print("Its a Cat's Game! \n")
                return True

        elif num in grid:
            return False

def check_if_num(char):
    num_list = ['1', '2', '3', '4', '5', '6', '7', '8', '9']
    while char not in num_list:
        char = input('Invalid entry, choose your next move: (1-9) \n')
    return char

def ai_turn(matrix):
    spot = random.randint(1, 9)
    while not any(spot in row for row in matrix):
        spot = random.randint(1, 9)
    return spot

def game_start():
    game = True
    turn = 0
    ai = False

    grid = '''
     1 | 2 | 3 
    ---+---+---
     4 | 5 | 6 
    ---+---+---
     7 | 8 | 9 
    '''

    matrix = [
        ['1', '2', '3'],
        ['4', '5', '6'],
        ['7', '8', '9']
              ]

    computer = input('Do you want to play against the computer? (Y,N) \n').upper()
    if computer == 'Y':
        ai = True
    else:
        print('Invalid input \n Assuming you ment "N" \n Players get ready! \n')
    print(grid)
    while game:

        if turn % 2 == 0:
            current_player = 'Player 1'
            icon = 'X'
        else:
            current_player = 'Player 2'
            icon = 'O'

        print(f'{current_player} it is your turn! ({icon}) \n')
        if current_player == 'Player 2' and ai == True:
            place = ai_turn(matrix)
        else:
            place = input(f'{current_player} choose your next move: (1-9) \n')
            place = check_if_num(place)
            place = check_spot(place, matrix)

        index = next(((i, row.index(place)) for i, row in enumerate(matrix) if place in row), None)
        matrix[index[0]][index[1]] = icon
        grid = grid.replace(place, icon)
        print(grid)

        if check_win(matrix) or check_draw(grid):
            again = input('Do you want to play again? (Y,N) \n').upper()

            if again == 'Y':
                game_start()
            elif again == 'N':
                game = False
                print('Hope to see you again soon!')
            else:
                print('Invalid input \n Assuming you ment "N" \n Closing Game')
                game = False
        turn += 1

def main():
    choice = input('Do you want to play a game? (Y,N) \n').upper()
    if choice == 'Y':
        game_start()
    elif choice == 'N':
        print('Hope to see you again soon!')
    else:
        print('Invalid input \n')

if __name__ == '__main__':
    main()