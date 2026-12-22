import unittest
def add(a,b):
  return a+b
def subtract(a,b):
  return a-b
def multiply(a,b):
  return a*b
class TestCalculator(unittest,TestCase):
  def.test_add(self):
    self.assertEqual(add(20,10),30)
  def.test_subtract(self):
    self.assertEqual(subtract(20,10),10)
  def.test_multiply(self):
    self.assertEqual(multiply(5,4),20)

if __name__="__main__":
  print("Student Calculator Application")
  print("Multiplication: ",multiply(5,4))
  print("Addition: ",add(20,10))
  print("Subtraction: ",subtraction(20,10))
  print("Executed automated test...")
  unittest.main(argv=['first-arg-is-ignored'],exit=False)
  
