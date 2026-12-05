# sorry to everyone reading this i had 1‰


input_path = 'input.txt'

with open(input_path, 'r') as file:
  file = file.read()

buttons = file.split(' ')

def replaceDigit(val, old, new):
  if val == 0:
    return new if old == 0 else 0
  
  result = 0
  place = 1
  while val > 0:
    digit = val % 10
    if digit == old:
      digit = new
    result += digit * place
    place *= 10
    val //= 10
  return result

def doOperation(button, val):
  # i know this is extreme junk but it is simple (internet helped)
  match button[1]:
    case '*':
      return val * int(button[2])
    case '/':
      return val // int(button[2])
    case 'o':
      return int(oct(val)[2:])
    case 'b':
      return val//10
    case _:
      if(button[2] == '-'):
        return replaceDigit(val, int(button[1]), int(button[4]))
      else:
        return val*10 + int(button[1])

values = set([0])

for i in range(3):
  # calculate all possible values
  new_values = set()
  for val in values:
    for operation in buttons:
      new_values.add(doOperation(operation, val))

  values = values.union(new_values)

sum = 0
for val in values:
  sum += val

print("Final sum:")
print(sum)

# reset for part 2
sum = 0
values = set([0])

while True:
  # calculate all possible values
  new_values = set()
  for val in values:
    for operation in buttons:
      res = doOperation(operation, val)
      if res <= 9999:
        new_values.add(res)

  # check for loop end
  if not len(new_values.difference(values)):
    break
  values = values.union(new_values)

sum = 0
for val in values:
  sum += val

print("Final sum:")
print(sum)