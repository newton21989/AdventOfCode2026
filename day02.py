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

def getNodeFrequency(nodes):
  frequencies = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
  for node in nodes:
    if node in frequencies:
      frequencies[node] += 1
    else:
      frequencies[node] = 1
  return frequencies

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

node_frequencies = getNodeFrequency(read)
new_path = ""
for i in range(node_frequencies["r"] or 0):
  new_path += "r"
for i in range(node_frequencies["v"] or 0):
  new_path += "v"
for i in range(node_frequencies["b"] or 0):
  new_path += "b"
for i in range(node_frequencies["g"] or 0):
  new_path += "g"
for i in range(node_frequencies["y"] or 0):
  new_path += "y"
for i in range(node_frequencies["o"] or 0):
  new_path += "o"

curPosition = 0
steps = 0
for char in new_path:
  if char not in ROYGBV:
    raise ValueError("Error: input file contains invalid characters.")
    exit()
  else:
    stepSize = ROYGBV.index(char) - curPosition
    curPosition = ROYGBV.index(char)
    if stepSize <= 0:
      stepSize += 6

    steps += stepSize

print("Day 2 - Part 2: ", steps)
