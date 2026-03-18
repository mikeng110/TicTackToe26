import time 
import os
import random

def main():
    game()
    
def check_winner(board):
    player = board[0][0] 
    if board[0][1] == player and board[0][2] == player:
        return player
    
    player = board[1][0] 
    if board[1][1] == player and board[1][2] == player:
        return player
    
    player = board[2][0] 
    if board[2][1] == player and board[2][2] == player:
        return player
    
    player = board[0][0] 
    if board[1][0] == player and board[2][0] == player:
        return player
    
    player = board[0][1] 
    if board[1][1] == player and board[2][1] == player:
        return player
    
    player = board[0][2] 
    if board[1][2] == player and board[2][2] == player:
        return player
    
    player = board[0][0] 
    if board[1][1] == player and board[2][2] == player:
        return player
    
    player = board[0][2] 
    if board[1][1] == player and board[2][0] == player:
        return player
    
    return 0 #no winner


def get_free_squares(board):
    result = []
    for row in range(0,3):
        for col in range(0,3):
            if board[row][col] == 0:
                result.append((row, col))
    return result

def show_board(board):
    output = ""
    for row in board:
        output += "| "
        for item in row:
            if item == 1:
                output += "X "
            elif item == 2:
                output += "O "
            else:
                output += ". "
            
        output += "|\n" 
    
    os.system("cls")
    print(output)


board = [[0,0,0],
         [0,0,0],
         [0,0,0]]

def valid_input(input):
    return input >= 0 and input <= 2

def game():
    #idea use modular arithmic to change player 
    player = 1
    row = 1
    col = 1

    show_board(board)
    while True: 
        free_squares = get_free_squares(board)
        if len(free_squares) == 0: #no more moves possible
            break

        if player > 2:
            player = 1

        valid_move = False

        while not valid_move:  #change this, reads strange

            if player == 1:
                row = int(input("Please select row: ")) -1 

                if not valid_input(row):
                    print("Invalid input: expected range 1 to 3")
                    time.sleep(1)
                    continue

                col = int(input("Please select col: ")) -1

                if not valid_input(row):
                    print("Invalid input: expected range 1 to 3")
                    time.sleep(1)
                    continue

                if board[row][col] != 0:
                    print("Invalid selection: The square is occupied")
                    time.sleep(1)
                    continue

            elif player == 2: #Computer
                row, col = random.choice(free_squares)
            
            valid_move = True  #exit the selection loop
            board[row][col] = player
            show_board(board)
        
        #check for win conditions
        winner = check_winner(board)
        if winner > 0:
            break

        player += 1 #next player
        time.sleep(1)

    #check winner 
    winner = check_winner(board)
    if winner == 1:
        print("Congratulations!!!")
        
    elif winner == 2:
        print("Machine won!")

    else:
        print("A draw nobody won, or both won!")

if __name__ == "__main__":
    main()