# Bài tập A02: Tự viết hàm đệ quy, in 06 số hạng đầu.
def a(n: int):
    if (n == 0): return 1
    if (n == 1): return 3
    return 4 * a(n - 1) - 4 * a(n - 2)

for i in range(7):
    print(f"n = {i}: a({i}) = {a(i)}.")

# Result:
# n = 0: a(0) = 1.
# n = 1: a(1) = 3.
# n = 2: a(2) = 8.
# n = 3: a(3) = 20.
# n = 4: a(4) = 48.
# n = 5: a(5) = 112.
# n = 6: a(6) = 256.