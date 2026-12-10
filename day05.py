import os
import re
from itertools import product
from collections import deque

if __name__ == "__main__":
  filename = "day05-input.txt"

  if not os.path.isfile(filename):
    raise FileExistsError("Error: input file does not exist.")
    exit()
  else:
    with open(filename, 'r') as f:
      read = f.read().rstrip()
      buttons = re.findall(r"\[(.{1,4})\]", read)
      f.close()

def sequences(maxLength):
  length = 1
  while length <= maxLength:
    for sequence in product(buttons, repeat=length):
      yield sequence

    length += 1

def getPushButton(button, number, safety = False):
  if button.startswith("+"):
    newNumber = number + int(button[1:])
  elif button.startswith("-"):
    newNumber = number - int(button[1:])
  elif button.startswith("*"):
    newNumber = number * int(button[1:])
  elif button.startswith("/"):
    newNumber = number // int(button[1:])
  elif "->" in button:
    swapnums = button.split("->")
    newNumber = re.sub(re.escape(swapnums[0]), swapnums[1], str(number))
    newNumber = int(newNumber)
  elif button == "oct":
    newNumber = int(oct(number)[2:])
  elif button == "bksp":
    newNumber = number // 10
  else:
    newNumber = number * 10 + int(button)

  if newNumber <= 0:
    newNumber = 0
  elif newNumber > 9999 and safety:
    newNumber = number

  return newNumber

states = {0: ""}
for s in sequences(3):
  state = 0
  for b in s:
    state = getPushButton(b, state)

  if state not in states:
    states[state] = s

out1 = 0
for s in states:
  out1 += s

print("Day 05 Part 1: ", out1)

visited = {0: ''}

queue = deque([0])
while queue:
  state = queue.popleft()
  for b in buttons:
    newstate = getPushButton(b, state, True)
    if newstate not in visited:
      visited[newstate] = s
      queue.append(newstate)

out2 = 0
for v in visited:
  out2 += v

print("Day 05 Part 2: ", out2)
