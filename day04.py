import os
from itertools import product

if __name__ == "__main__":
  filename = "day04-input.txt"

  if not os.path.isfile(filename):
    raise FileExistsError("Error: input file does not exist.")
    exit()
  else:
    with open(filename, 'r') as f:
      read = f.read().rstrip()
      lines = read.splitlines()
      f.close()

ROYGBV = ["r", "o", "y", "g", "b", "v"]

def sequences():
  length = 1
  while True:
    for sequence in product(ROYGBV, repeat=length):
      yield ''.join(sequence)

    length += 1

def checkBarcode(needle, haystack):
  for i, char in enumerate(haystack):
    if char == "?":
      continue

    pos = i % len(needle)
    if char != needle[pos]:
      return False

  return True

out = 0
for line in lines:
  for sequence in sequences():
    if checkBarcode(sequence, line):
      out += len(sequence)
      break
  else:
    raise Exception("No valid sequence found for barcode: " + line)

print("Day 4, Part 1: " + str(out))
