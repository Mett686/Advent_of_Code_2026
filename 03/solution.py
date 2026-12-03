input_path = 'input.txt'

with open(input_path, 'r') as file:
  map = file.read()

map = map.splitlines()

def isTree(c):
  if(c =='#'):
    return True
  else:
    return False


def detectSquares(map, size):
  size -= 1
  squareCnt = 0
  for line in range(len(map)-size):
    for i in range(len(map[0])-size):
      if( isTree(map[line][i]) and
          isTree(map[line][i+size]) and
          isTree(map[line+size][i]) and
          isTree(map[line+size][i+size])
        ):
        squareCnt+=1

  return squareCnt

def detctUnAllignedSquares(map, size, rotation):
  size -= 1
  squareCnt = 0
  
  for line in range(len(map)-size):
    for i in range(len(map[0])-size):
      corners = (
          (line, i+rotation),
          (line+rotation, i+size),
          (line+size-rotation, i),
          (line+size, i+size-rotation)
        )
      if( all(isTree(map[r][c]) for r,c in corners) ):
        squareCnt+=1

  return squareCnt

squareCnt = 0
for size in range(2,min(len(map), len(map[0]))):
  for rotation in range(0,size-1):
    squareCnt += detctUnAllignedSquares(map, size, rotation)

print("Final square count:")
print(squareCnt)