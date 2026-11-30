# Cách 01: Tự viết hàm đệ quy: điều kiện đầu == điều kiện dừng.
def a(n: int):
    if (n == 0):
        return 1
    if (n == 1):
        return 8
    return a(n - 1) + 6 * a(n - 2)

print(f"a(0) = {a(0)}")
print(f"a(1) = {a(1)}")
print(f"a(2) = {a(2)}")
print(f"a(3) = {a(3)}")