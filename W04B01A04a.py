# Bài tập A04: Tự viết hàm đệ quy, in 06 số hạng đầu.
def a(n: int):
    if (n == 0): return 2
    if (n == 1): return 5
    if (n == 2): return 15
    return 6 * a(n - 1) - 11 * a(n - 2) + 6 * a(n - 3)

for i in range(7):
    print(f"n = {i}: a({i}) = {a(i)}.")

# Result:
# n = 0: a(0) = 2.
# n = 1: a(1) = 5.
# n = 2: a(2) = 15.
# n = 3: a(3) = 47.
# n = 4: a(4) = 147.
# n = 5: a(5) = 455.
# n = 6: a(6) = 1395.