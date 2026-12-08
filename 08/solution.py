import math

def main():
  input_path = 'input.txt'

  with open(input_path, 'r') as file:
    input = file.read().splitlines()

  seed = input[0].split(' ')[1]
  pswd_start = int(input[1].split(' ')[2])-1+100000000000000
  pswd_len = int(input[2].split(' ')[2])

  print(f"Seed: {seed}")
  print(f"Password start: {pswd_start}")
  print(f"Password length: {pswd_len}")

  print("Password is:")
  print(find_string(pswd_start, pswd_len, seed))

  return

def old_passwd(start, len, seed):
  key = seed
  key_len = len(key)
  desired_len = len + start

  i = 0
  while key_len < desired_len:
    print(f"{i}: {key}", end='\n')
    key = key[1:] + key[0:i+1][::-1]
    key_len += i
    i += 1

  return key

def find_string(start: int, length: int, seed: str) -> str:
  if length <= 0:
    return ""
  if start + length <= len(seed):
    return seed[start : start + length]
  if start < len(seed):
    prefix_len = len(seed) - start
    return seed[start:] + find_string(len(seed), length - prefix_len, seed)

  result = ""
  norm_start = start - len(seed)
  origin_idx = (math.isqrt(8 * norm_start + 1) - 1) // 2
  next_block = math.comb(origin_idx + 2, 2)

  while norm_start + length >= next_block:
    chunk_len = next_block - norm_start
    result += find_string(origin_idx, chunk_len, seed)[::-1]
    length -= chunk_len
    norm_start = next_block
    origin_idx += 1
    next_block = math.comb(origin_idx + 2, 2)

  if length > 0:
    block_start = math.comb(origin_idx + 1, 2)
    offset = norm_start - block_start
    src_start = 2 * origin_idx + 1 - offset - length
    result += find_string(src_start, length, seed)[::-1]

  return result