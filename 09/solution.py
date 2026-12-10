import math

def main():
  input_path = 'input.txt'

  with open(input_path, 'r') as file:
    board = [list(line) for line in file.read().splitlines()]

  for line in board:
    print(line)

  print()

  changes = place_traces(board)
  while changes > 0:
    changes = place_traces(board)

    for line in board:
      print(line)
    print()

  time_to_print = 0
  for y in range(len(board)):
    for x in range(len(board[y])):
      time = 1 + y + x*1000
      match board[y][x]:
        case '|':
          time *= 2
        case '-':
          time *= 3
        case 'F':
          time *= 5
        case '7':
          time *= 7
        case 'L':
          time *= 11
        case 'J':
          time *= 13
        case _:
          time = 0
      time_to_print += time

  print("Time to print:")
  print(time_to_print)

  return

def place_traces(board):
  change_cnt = 0
  for y in range(len(board)):
    for x in range(len(board[y])):
      trace = get_trace(x, y, board)
      if trace != board[y][x]:
        board[y][x] = trace
        change_cnt += 1
  return change_cnt

def get_trace(x, y, board):
  if board[y][x] != '.':
    return board[y][x]

  left = '.'
  right = '.'
  top = '.'
  bot = '.'

  if x == 0 or board[y][x - 1] in ('#', '7', 'J', '|'):
    left = '#'
  else:
    left = board[y][x - 1]

  if x == len(board[y]) - 1 or board[y][x + 1] in ('#', 'F', 'L', '|'):
    right = '#'
  else:
    right = board[y][x + 1]

  if y == 0 or board[y - 1][x] in ('#', 'J', 'L', '-'):
    top = '#'
  else:
    top = board[y - 1][x]

  if y == len(board) - 1 or board[y + 1][x] in ('#', '7', 'F', '-'):
    bot = '#'
  else:
    bot = board[y + 1][x]

  if left == '#':
    if right == '#':
      return '|'
    if top == '#':
      return 'F'
    if bot == '#':
      return 'L'
  if right == '#':
    if top == '#':
      return '7'
    if bot == '#':
      return 'J'
  if top == '#' and bot == '#':
    return '-'

  if left in ('-', 'F', 'L'):
    if right in ('-', '7', 'J'):
      return '-'
    if top in ('|', 'F', '7'):
      return 'J'
    if bot in ('|', 'L', 'J'):
      return '7'
  if right in ('-', '7', 'J'):
    if top in ('|', 'F', '7'):
      return 'L'
    if bot in ('|', 'L', 'J'):
      return 'F'
  if top in ('|', 'F', '7') and bot in ('|', 'L', 'J'):
    return '|'

  return '.'

main()