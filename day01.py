import os
import re
from sys import argv

def getNumberFrequency(numbers):
  frequencies = {}
  for number in numbers:
    if number in frequencies:
      frequencies[number] += 1
    else:
      frequencies[number] = 1
  return frequencies

def getMostFrequentNumbers(frequencies, amount):
  sorted_frequencies = sorted(frequencies.items(), key=lambda x: x[1], reverse=True)
  return sorted_frequencies[:amount]

def getLeastFrequentNumbers(frequencies, amount):
  sorted_frequencies = sorted(frequencies.items(), key=lambda x: x[1])
  return sorted_frequencies[:amount]

def multiplyNumbers(numbers):
  total = 1
  for number in numbers:
    total *= int(number)
  return total

if __name__ == "__main__":
  filename = "day01-input.txt"

  if not os.path.isfile(filename):
    raise FileExistsError("Error: input file does not exist.")
    exit()
  else:
    with open(filename, 'r') as f:
      read = f.read().rstrip()
      lines = read.splitlines(0)
      f.close()

three_most_frequent = getMostFrequentNumbers(getNumberFrequency(lines), 3)
total = multiplyNumbers([number for number, frequency in three_most_frequent])
print("Day 1 - Part 1: ", total)

three_least_frequent = getLeastFrequentNumbers(getNumberFrequency(lines), 3)
total = multiplyNumbers([number for number, frequency in three_least_frequent])
print("Day 1 - Part 2: ", total)
