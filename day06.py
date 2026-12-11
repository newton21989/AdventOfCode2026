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
