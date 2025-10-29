n = 7
arr = [[0] * n for _ in range(n)]

for i in range(n):
    for j in range(n - i):
        arr[i][j] = n - j - i

for row in arr:
    print(" ".join(map(str, row)))
