import os
from collections import deque


if __name__ == "__main__":
  filename = "day06-input.txt"

  if not os.path.isfile(filename):
    raise FileExistsError("Error: input file does not exist.")
    exit()
  else:
    with open(filename, 'r') as f:
      read = f.read().rstrip()
      lines = read.splitlines()
      f.close()

def getCorners(graph):
  corners = []
  for node in graph:
    if len(graph[node]) == 2:
      corners.append(node)

  if len(corners) != 4:
    raise ValueError("Error: graph does not have exactly 4 corners.")
  else:
    return corners

def getEccentricity(graph, node):
  visited = {node: 0}

  queue = deque([node])
  while queue:
    curNode = queue.popleft()
    neighbors = graph[curNode]
    for neighbor in neighbors:
      if neighbor not in visited:
        visited[neighbor] = visited[curNode] + 1
        queue.append(neighbor)

  return max(visited.values())

def getDegree(node):
  return len(graph[node])

def setCoords(graph, origin):
  visited = {origin: (0, 0)}
  queue = deque([origin])
  while queue:
    curNode = queue.popleft()
    neighbors = graph[curNode]
    try:
      if visited[curNode] == (0, 0):
        if neighbors[0] not in visited:
          visited[neighbors[0]] = (visited[curNode][0], visited[curNode][1] + 1)
          queue.append(neighbors[0])
        if neighbors[1] not in visited:
          visited[neighbors[1]] = (visited[curNode][0] + 1, visited[curNode][1])
          queue.append(neighbors[1])
        continue
    except:
      pass

    nv = 0
    for neighbor in neighbors:
      if neighbor in visited:
        nv += 1

    if nv == 2:
      # get the coords of the 2 neighbors that have already been visited
      # our current coord is the max of each dimension
      vCoords = {}
      for neighbor in neighbors:
        if neighbor in visited:
          vCoords[len(vCoords)] = visited[neighbor]
        elif neighbor not in visited and neighbor not in queue:
          queue.append(neighbor)

      if len(vCoords) == 2:
        visited[curNode] = (max(vCoords[0][0], vCoords[1][0]), max(vCoords[0][1], vCoords[1][1]))
      else:
        queue.append(curNode)

    elif nv == 1:
      # get the coords of the neighbor that has already been visited
      for neighbor in neighbors:
        if neighbor in visited:
          # increment the non-zero coord by 1
          # make the result our current coord
          if visited[neighbor][0] != 0:
            visited[curNode] = (visited[neighbor][0] + 1, visited[neighbor][1])
          elif visited[neighbor][1] != 0:
            visited[curNode] = (visited[neighbor][0], visited[neighbor][1] + 1)
        elif neighbor not in visited and neighbor not in queue:
          queue.append(neighbor)
      continue

  return visited

graph = {}
for line in lines:
  node, neighbors = line.split("-")
  node = int(node)
  neighbors = neighbors.split(",")

  if node not in graph:
    graph[node] = []

  for neighbor in neighbors:
    neighbor = int(neighbor)

    graph[node].append(neighbor)

    if neighbor not in graph:
      graph[neighbor] = []

    graph[neighbor].append(node)

eccentricies = {}
for node in graph:
  eccentricies[node]  = getEccentricity(graph, node)

center = min(eccentricies, key=eccentricies.get)

print("Day 6 Part 1: ", center)

def get_transform(v2, v3, w2, w3):
  a, b = v2
  c, d = v3

  det = a * d - b * c

  if det == 0:
    raise ValueError("Anchor vectors are collinear")

  # Inverse of V
  inv = (
    (d / det, -c / det),
    (-b / det, a / det)
  )

  # W * inverse(V)
  return (
    (
      w2[0] * inv[0][0] + w3[0] * inv[1][0],
      w2[0] * inv[0][1] + w3[0] * inv[1][1]
    ),
    (
      w2[1] * inv[0][0] + w3[1] * inv[1][0],
      w2[1] * inv[0][1] + w3[1] * inv[1][1]
    )
  )

def apply_transform(matrix, point):
  x, y = point
  return (
    matrix[0][0] * x + matrix[0][1] * y,
    matrix[1][0] * x + matrix[1][1] * y
  )

def map_coords(matrix, offset, point):
  x, y = apply_transform(matrix, point)
  return (x + offset[0], y + offset[1])

corners = getCorners(graph)
coords = setCoords(graph, corners[0])

p1 = coords[1] # reference point 1
p2 = coords[2] # reference point 2
p3 = coords[3] # reference point 3

t1 = (47, 30) # target point 1
t2 = (29, 59) # target point 2
t3 = (56, 35) # target point 3

v2 = (p2[0] - p1[0], p2[1] - p1[1]) # local vector 2
v3 = (p3[0] - p1[0], p3[1] - p1[1]) # local vector 3

w2 = (t2[0] - t1[0], t2[1] - t1[1]) # world vector 2
w3 = (t3[0] - t1[0], t3[1] - t1[1]) # world vector 3

matrix = get_transform(v2, v3, w2, w3)
mapped_p1 = apply_transform(matrix, p1)
offset = (
  t1[0] - mapped_p1[0],
  t1[1] - mapped_p1[1]
)

test1 = map_coords(matrix, offset, coords[1])
test2 = map_coords(matrix, offset, coords[2])
test3 = map_coords(matrix, offset, coords[3])
out2 = map_coords(matrix, offset, coords[2026])

print("Day 6 Part 2: %d,%d" % (out2[0], out2[1]))
