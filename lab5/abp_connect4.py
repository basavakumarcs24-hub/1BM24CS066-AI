import math

ROWS, COLS = 7, 6

def win(b, p):
    for r in range(ROWS):
        for c in range(COLS - 3):
            if all(b[r][c+i] == p for i in range(4)): return True
    for r in range(ROWS - 3):
        for c in range(COLS):
            if all(b[r+i][c] == p for i in range(4)): return True
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            if all(b[r+i][c+i] == p for i in range(4)): return True
            if all(b[r+3-i][c+i] == p for i in range(4)): return True
    return False

def drop(b, c, p):
    for r in range(ROWS - 1, -1, -1):
        if b[r][c] == 0:
            b[r][c] = p
            return r

def alphabeta(b, depth, alpha, beta, maximizing):
    if win(b, 1): return 100 + depth
    if win(b, 2): return -100 - depth
    valid = [c for c in range(COLS) if b[0][c] == 0]
    if depth == 0 or not valid: return 0

    if maximizing:
        val = -math.inf
        for c in valid:
            r = drop(b, c, 1)
            val = max(val, alphabeta(b, depth - 1, alpha, beta, False))
            b[r][c] = 0
            alpha = max(alpha, val)
            if alpha >= beta: break
        return val
    else:
        val = math.inf
        for c in valid:
            r = drop(b, c, 2)
            val = min(val, alphabeta(b, depth - 1, alpha, beta, True))
            b[r][c] = 0
            beta = min(beta, val)
            if alpha >= beta: break
        return val

def best_move(b, depth=5):
    best_val, move = -math.inf, -1
    for c in range(COLS):
        if b[0][c] == 0:
            r = drop(b, c, 1)
            val = alphabeta(b, depth - 1, -math.inf, math.inf, False)
            b[r][c] = 0
            if val > best_val:
                best_val, move = val, c
    return move

def show(b):
    for r in b:
        print(r)
    print()

board = [[0] * COLS for _ in range(ROWS)]

while True:
    show(board)
    col = int(input("Your move (0-5): "))
    if col < 0 or col >= COLS or board[0][col] != 0: continue
    drop(board, col, 2)
    if win(board, 2):
        show(board)
        print("You win!")
        break
    if all(board[0][c] != 0 for c in range(COLS)):
        show(board)
        print("Draw!")
        break

    bot = best_move(board)
    drop(board, bot, 1)
    print("Bot plays:", bot)
    if win(board, 1):
        show(board)
        print("Bot wins!")
        break
    if all(board[0][c] != 0 for c in range(COLS)):
        show(board)
        print("Draw!")
        break
