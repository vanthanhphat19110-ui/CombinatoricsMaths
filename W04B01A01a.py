# Bài tập A01: Tự viết hàm đệ quy, in 06 số hạng đầu.
def a(n: int):
    if (n == 0): return 1
    if (n == 1): return 0
    return 5 * a(n - 1) - 6 * a(n - 2)

for i in range(7):
    print(f"n = {i}: a({i}) = {a(i)}.")

# Result:
# n = 0: a(0) = 1.
# n = 1: a(1) = 0.
# n = 2: a(2) = -6.
# n = 3: a(3) = -30.
# n = 4: a(4) = -114.
# n = 5: a(5) = -390.
# n = 6: a(6) = -1266.