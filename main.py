import math

def main():
  print("Hello learners!")

num = []

def addmultiplenumbers(num):
  return sum(num)

def multiplymultiplenumbers(num):
  return math.prod(num)

def isiteven(num):
  result = num % 2 == 0
  return result

def isitaninteger(num):
  result = num.is_integer()
  return result

print(addmultiplenumbers([1,2,3]))
print(multiplymultiplenumbers([2,4]))
print(isiteven(6))
print(isitaninteger(3.5))

if __name__=="__main__":
  main()