# Cách 03: Đệ quy có nhớ bằng thư viện.
from functools import lru_cache

@lru_cache(maxsize = None)
def a(n: int):
    if (n == 0): return 1
    if (n == 1): return 8
    return a(n - 1) + 6 * a(n - 2)

print(f"a(0) = {a(0)}")
print(f"a(1) = {a(1)}")
print(f"a(2) = {a(2)}")
print(f"a(3) = {a(3)}")