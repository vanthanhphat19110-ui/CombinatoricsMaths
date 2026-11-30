# Bài tập A07a: Tự viết hàm đệ quy, in 06 số hạng đầu tiên.
def a(n: int):
    if (n == 0): return 2
    return 2 * a(n - 1) + 6 * n

for i in range(6):
    print(f"n = {i}: a({i}) = {a(i)}.")

# Result:
# n = 0: a(0) = 2.
# n = 1: a(1) = 10.
# n = 2: a(2) = 32.
# n = 3: a(3) = 82.
# n = 4: a(4) = 188.
# n = 5: a(5) = 406.