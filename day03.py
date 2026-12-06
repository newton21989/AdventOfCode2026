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

count = 0
for y1, row1 in enumerate(grid):
  for x1, char1 in enumerate(row1):
    if char1 != '#':
      continue

    v1 = (x1, y1)
    # Find second vertex anywhere below the first vertex, not just directly below
    for y2 in range(y1 + 1, len(grid)):
      for x2, char2 in enumerate(grid[y2]):
        if char2 != '#':
          continue

        v2 = (x2, y2)
        # Get vector from v1 to v2
        vector = (v2[0] - v1[0], v2[1] - v1[1])
        # Rotate vector 90 degrees counter-clockwise to get the direction of the other two vertices
        rotated_vector = (-vector[1], vector[0])
        # Get the nextvertex by adding the rotated vector to v2
        v3 = (v2[0] - rotated_vector[0], v2[1] - rotated_vector[1])
        # Get the last vertex by adding the rotated vector to v1
        v4 = (v1[0] - rotated_vector[0], v1[1] - rotated_vector[1])
        # Check if both v3 and v4 are also '#'
        try:
          if grid[v3[1]][v3[0]] != '#' or grid[v4[1]][v4[0]] != '#':
            continue
        except IndexError:
          continue

        # Check if v1 is the top-left vertex of the square, or topmost vertex of the square if it is oblique
        if v1[1] <= v2[1] and v1[1] <= v3[1] and v1[1] <= v4[1]:
          # print(f"Found a square: {v1}, {v2}, {v3}, {v4}")
          count += 1

print("Day 3 - Part 2: ", count)
