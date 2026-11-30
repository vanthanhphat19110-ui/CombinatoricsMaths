# Bài tập A06a: Tự viết hàm đệ quy, in 06 số hạng đầu.
def a(n: int):
    if (n == 0): return 1
    return 3 * a(n - 1) + 2**n

for i in range(6):
    print(f"n = {i}: a({i}) = {a(i)}.")

# Result:
# n = 0: a(0) = 1.
# n = 1: a(1) = 5.
# n = 2: a(2) = 19.
# n = 3: a(3) = 65.
# n = 4: a(4) = 211.
# n = 5: a(5) = 665.