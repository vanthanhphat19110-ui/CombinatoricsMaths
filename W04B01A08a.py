# Bài tập A08a: Tự viết hàm đệ quy, in 06 số hạng đầu tiên.
def a(n: int):
    if (n == 0): return 1
    return 2 * a(n - 1) + 2**n

for i in range(6):
    print(f"n = {i}: a({i}) = {a(i)}.")

# Result:
# n = 0: a(0) = 1.
# n = 1: a(1) = 4.
# n = 2: a(2) = 12.
# n = 3: a(3) = 32.
# n = 4: a(4) = 80.
# n = 5: a(5) = 192.