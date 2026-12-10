import math

def win(b, p):
    lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    return any(b[i] == b[j] == b[k] == p for i, j, k in lines)

def alphabeta(b, alpha, beta, maximizing):
    if win(b, 'X'): return 1
    if win(b, 'O'): return -1
    if ' ' not in b: return 0

    if maximizing:
        val = -math.inf
        for i in range(9):
            if b[i] == ' ':
                b[i] = 'X'
                val = max(val, alphabeta(b, alpha, beta, False))
                b[i] = ' '
                alpha = max(alpha, val)
                if alpha >= beta: break
        return val
    else:
        val = math.inf
        for i in range(9):
            if b[i] == ' ':
                b[i] = 'O'
                val = min(val, alphabeta(b, alpha, beta, True))
                b[i] = ' '
                beta = min(beta, val)
                if alpha >= beta: break
        return val

def best_move(b):
    best_val, move = -math.inf, -1
    for i in range(9):
        if b[i] == ' ':
            b[i] = 'X'
            val = alphabeta(b, -math.inf, math.inf, False)
            b[i] = ' '
            if val > best_val:
                best_val, move = val, i
    return move

def show(b):
    for i in range(0, 9, 3):
        print(b[i:i+3])
    print()

board = [' '] * 9

while True:
    show(board)
    move = int(input("Your move (0-8): "))
    if board[move] != ' ': continue
    board[move] = 'O'
    if win(board, 'O'):
        show(board)
        print("You win!")
        break
    if ' ' not in board:
        show(board)
        print("Draw!")
        break

    bot = best_move(board)
    board[bot] = 'X'
    print("Bot plays:", bot)
    if win(board, 'X'):
        show(board)
        print("Bot wins!")
        break
