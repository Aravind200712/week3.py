import numpy as np

a = np.array([[10, 20, 30],
              [40, 50, 60],
              [70, 80, 90]])
print("2D Array:", a)

print("First element:", a[0, 0])
print("Element at first row:", a[0])
print("Element at first row and second column:", a[0, 1])
print("Element at second row and third column:", a[1, 2])
print("Element at last row and last column:", a[-1, -1])

print("First two rows:", a[0:2, :])
print("First two columns:", a[:, 0:2])
print("First two rows and columns:", a[0:2, 0:2])
print("Last two rows and last two columns:", a[-2:, -2:])

b = np.zeros((2, 3))
print("Zeros Array:", b)

c = np.ones((2, 3))
print("Ones Array:", c)

d = np.arange(1, 10)
print("Arange Array:", d)

g = np.linspace(1, 10, 9).reshape(3, 3)
print("Linspace Array:", g)

print("Addition:", a + 5)
print("Subtraction:", a - 5)
print("Multiplication:", a * 2)

print("Transpose:", a.T)

print("Overall Sorting:", np.sort(a.flatten()))
print("Row-wise Sorting:")
print(np.sort(a, axis=1))
print("Column-wise Sorting:")
print(np.sort(a, axis=0))
