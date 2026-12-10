import os
import re
from itertools import product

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

def getPushButton(button, number):
  if button.startswith("+"):
    number += int(button[1:])
  elif button.startswith("-"):
    number -= int(button[1:])
  elif button.startswith("*"):
    number *= int(button[1:])
  elif button.startswith("/"):
    number = number // int(button[1:])
  elif "->" in button:
    swapnums = button.split("->")
    number = re.sub(re.escape(swapnums[0]), swapnums[1], str(number))
    number = int(number)
  elif button == "oct":
    number = int(oct(number)[2:])
  elif button == "bksp":
    number = number // 10
  else:
    number = number * 10 + int(button)

  if number <= 0:
    number = 0

  return number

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
