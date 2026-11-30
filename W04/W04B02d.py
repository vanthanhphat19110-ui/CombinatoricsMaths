# Bài tập B02d:
from functools import lru_cache
import sympy

@lru_cache(maxsize = None)
def fib(n: int):
    if (n == 0): return 0
    if (n == 1): return 1
    return fib(n - 1) + fib(n - 2)

print(f"Exact: {fib(100) == sympy.fibonacci(100)}.")

# Result:
# Exact: True.