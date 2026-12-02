input_path = 'input.txt'


with open(input_path, 'r') as file:
  program = file.read()

pattern = "roygbv"

def calculate_distance(pattern, program):
  pattern_idx = 0
  distance = 0

  for c in program:
    pattern_idx = (pattern_idx+1)%len(pattern)
    distance+=1
    d = pattern[pattern_idx]
    while(c != d):
      pattern_idx = (pattern_idx+1)%len(pattern)
      distance+=1
      d = pattern[pattern_idx]

  return distance

print("Distance traveled:")
print(calculate_distance(pattern, program))

counts = {c: 0 for c in pattern}
for c in program:
  counts[c] +=1

i=0
longest = len(pattern)*len(program)-(len(pattern) -1)

print("Furthest distance traveled:")
print(longest)