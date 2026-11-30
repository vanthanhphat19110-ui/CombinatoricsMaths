# Cách 02: Đệ quy có nhớ: lưu giá trị đã tính vào dict.
boNho = {0: 1, 1: 8}
def a(n: int):
    if (n not in boNho):
        boNho[n] = a(n - 1) + 6 * a(n - 2)
    return boNho[n]

print(f"a(0) = {a(0)}")
print(f"a(1) = {a(1)}")
print(f"a(2) = {a(2)}")
print(f"a(3) = {a(3)}")