input_path = 'input.csv'


with open(input_path, 'r') as file:
  input = file.read()

IDs = [int(id) for id in input.split('\n')]

frequency = [0]*1000

for id in IDs:
  frequency[id] += 1

# range(len(frequency)) gives us array of ids
# sorted sorts this array based on frequency count
# reverse gives us highest to lowest and :3 first 3

IDs = sorted((id for id, count in enumerate(frequency) if count > 0),
                  key=frequency.__getitem__)

top3 = IDs[-3:]
bottom3 = IDs[:3]


print("Top 3 IDs:")
print(top3)

print()

print("Top 3 result:")
print(top3[0]*top3[1]*top3[2])

print("Bottom 3 IDs:")
print(bottom3)

print()

print("Bottom 3 result:")
print(bottom3[0]*bottom3[1]*bottom3[2])