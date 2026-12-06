import os

ROYGBV = ["r", "o", "y", "g", "b", "v"]

if __name__ == "__main__":
  filename = "day02-input.txt"

  if not os.path.isfile(filename):
    raise FileExistsError("Error: input file does not exist.")
    exit()
  else:
    with open(filename, 'r') as f:
      read = f.read().rstrip()
      f.close()

curPosition = 0
steps = 0
for char in read:
  if char not in ROYGBV:
    raise ValueError("Error: input file contains invalid characters.")
    exit()
  else:
    stepSize = ROYGBV.index(char) - curPosition
    curPosition = ROYGBV.index(char)
    if stepSize <= 0:
      stepSize += 6

    steps += stepSize

print("Day 2 - Part 1: ", steps)
