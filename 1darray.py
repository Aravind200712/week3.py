import numpy as np

a = np.array([10, 20, 30, 40, 50])
print("Array:", a)

print("First element:", a[0])
print("Third element:", a[2])
print("Last element: ", a[-1])

print("First three elements:", a[0:3])
print("Last two elements:", a[-2:])
print("Second element:", a[1:2])

b = np.linspace(1, 10, 5)
print("Linspace array:", b)

c = np.arange(1, 11, 2)
print("Arange array:", c)

d = np.zeros(5)
print("Zeros array:", d)

e = np.ones(5)
print("Ones array:", e)

print("Addition:", a + 5)
print("Subtraction:", a - 5)
print("Multiplication:", a * 2)

a = np.array([40, 10, 50, 20, 30])
print("Sorted array:", np.sort(a))
