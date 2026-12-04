input_path = 'input.csv'

with open(input_path, 'r') as file:
  file = file.read()

barcodes = file.splitlines()

def findInstruction(barcode):
  for i in range(1,len(barcode)+1):
    instruction = checkColisions(i, barcode)
    if ( instruction != ""):
      return instruction

def checkColisions(length, barcode):
  instruction = ['?']*length
  for i in range(len(barcode)):
    # If color is specified
    if (barcode[i] != '?'):
      instruction_idx = i % length
      # Check if it is correct
      if(barcode[i] == instruction[instruction_idx]):
        continue
      # check if you can overwrite and do it
      elif(instruction[instruction_idx] == '?'):
        instruction[instruction_idx] = barcode[i]
      # if not there is a collision
      else:
        return ""

  # if this cycle goes through the whole barcode
  # we have correct instruction
  return "".join(instruction)

total_instructions = 0
for barcode in barcodes:
  total_instructions += len(findInstruction(barcode))

print("Minimal count of all instructions:")
print(total_instructions)


long_barcode = "".join(barcodes)
long_instruction = findInstruction(long_barcode)

print("Minimal count for one long barcode:")
print(len(long_instruction))