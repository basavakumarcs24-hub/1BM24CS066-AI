grid = [[" " for _ in range(3)] for _ in range(3)]
HUMAN, AI = "X", "O"

def print_grid():
    print()
    for idx, row in enumerate(grid):
        print(" | ".join(row))
        if idx < 2:
            print("--+---+--")
    print()

def check_win(mark):
    lines = (
        [[(r, c) for c in range(3)] for r in range(3)] +
        [[(r, c) for r in range(3)] for c in range(3)] +
        [[(i, i) for i in range(3)], [(i, 2 - i) for i in range(3)]]
    )
    return any(all(grid[r][c] == mark for r, c in line) for line in lines)

def empty_cells():
    return [(r, c) for r in range(3) for c in range(3) if grid[r][c] == " "]

def find_critical_spot(target_mark):
    for r, c in empty_cells():
        grid[r][c] = target_mark
        won = check_win(target_mark)
        grid[r][c] = " "
        if won:
            return (r, c)
    return None

def ai_turn():
    # Priority 1: Block human win, Priority 2: Take AI win, Priority 3: First open cell
    move = find_critical_spot(HUMAN) or find_critical_spot(AI) or empty_cells()[0]
    grid[move[0]][move[1]] = AI

while True:
    print_grid()
    print("Your turn!")
    r = int(input("Enter row (1-3): ")) - 1
    c = int(input("Enter column (1-3): ")) - 1

    if not (0 <= r < 3 and 0 <= c < 3):
        print("Invalid position!")
        continue
    if grid[r][c] != " ":
        print("Position already occupied!")
        continue

    grid[r][c] = HUMAN
    if check_win(HUMAN):
        print_grid()
        print("You Win!")
        break
    if not empty_cells():
        print_grid()
        print("Draw!")
        break

    print("Bot's turn...")
    ai_turn()
    if check_win(AI):
        print_grid()
        print("Bot Wins!")
        break
    if not empty_cells():
        print_grid()
        print("Draw!")
        break
