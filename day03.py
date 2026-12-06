import os

if __name__ == "__main__":
  filename = "day03-input.txt"

  if not os.path.isfile(filename):
    raise FileExistsError("Error: input file does not exist.")
    exit()
  else:
    with open(filename, 'r') as f:
      read = f.read().rstrip()
      lines = read.splitlines()
      f.close()

grid = [list(line) for line in lines]
count = 0
for y1, row1 in enumerate(grid):
  for x1, char1 in enumerate(row1):
    if char1 != '#':
      continue

    # Find # below the top-left corner
    for y2 in range(y1 + 1, len(grid)):
      if grid[y2][x1] != '#':
        continue

      height = y2 - y1
      try:
        if grid[y1][x1 + height] != '#':
          continue
      except IndexError:
        continue

      try:
        if grid[y1 + height][x1 + height] != '#':
          continue
      except IndexError:
        continue

      if grid[y1 + height][x1] == '#' and grid[y1 + height][x1 + height] == '#':
        # print(f"Found a square: ({x1}, {y1}), ({x1 + height}, {y1}), ({x1}, {y1 + height}), ({x1 + height}, {y1 + height})")
        count += 1

print("Day 3 - Part 1: ", count)