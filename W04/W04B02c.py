# Bài tập B02c:
import sympy

boNho = {0: 0, 1: 1}
def fib(n: int):
    if n not in boNho:
        boNho[n] = fib(n - 1) + fib(n - 2)
    return boNho[n]

print(f"F(100) = {fib(100)}.")

for i in range(41):
    value = fib(i)
    m = sympy.fibonacci(i)
    isExact = value == m
    print(f"n = {i}: F({i}) = {value}, sympy.fibonacci({i}) = {m}.")
    print(f"==> {isExact}.")

# Result:
# F(100) = 354224848179261915075.
# n = 0: F(0) = 0, sympy.fibonacci(0) = 0.
# ==> True.
# n = 1: F(1) = 1, sympy.fibonacci(1) = 1.
# ==> True.
# n = 2: F(2) = 1, sympy.fibonacci(2) = 1.
# ==> True.
# n = 3: F(3) = 2, sympy.fibonacci(3) = 2.
# ==> True.
# n = 4: F(4) = 3, sympy.fibonacci(4) = 3.
# ==> True.
# n = 5: F(5) = 5, sympy.fibonacci(5) = 5.
# ==> True.
# n = 6: F(6) = 8, sympy.fibonacci(6) = 8.
# ==> True.
# n = 7: F(7) = 13, sympy.fibonacci(7) = 13.
# ==> True.
# n = 8: F(8) = 21, sympy.fibonacci(8) = 21.
# ==> True.
# n = 9: F(9) = 34, sympy.fibonacci(9) = 34.
# ==> True.
# n = 10: F(10) = 55, sympy.fibonacci(10) = 55.
# ==> True.
# n = 11: F(11) = 89, sympy.fibonacci(11) = 89.
# ==> True.
# n = 12: F(12) = 144, sympy.fibonacci(12) = 144.
# ==> True.
# n = 13: F(13) = 233, sympy.fibonacci(13) = 233.
# ==> True.
# n = 14: F(14) = 377, sympy.fibonacci(14) = 377.
# ==> True.
# n = 15: F(15) = 610, sympy.fibonacci(15) = 610.
# ==> True.
# n = 16: F(16) = 987, sympy.fibonacci(16) = 987.
# ==> True.
# n = 17: F(17) = 1597, sympy.fibonacci(17) = 1597.
# ==> True.
# n = 18: F(18) = 2584, sympy.fibonacci(18) = 2584.
# ==> True.
# n = 19: F(19) = 4181, sympy.fibonacci(19) = 4181.
# ==> True.
# n = 20: F(20) = 6765, sympy.fibonacci(20) = 6765.
# ==> True.
# n = 21: F(21) = 10946, sympy.fibonacci(21) = 10946.
# ==> True.
# n = 22: F(22) = 17711, sympy.fibonacci(22) = 17711.
# ==> True.
# n = 23: F(23) = 28657, sympy.fibonacci(23) = 28657.
# ==> True.
# n = 24: F(24) = 46368, sympy.fibonacci(24) = 46368.
# ==> True.
# n = 25: F(25) = 75025, sympy.fibonacci(25) = 75025.
# ==> True.
# n = 26: F(26) = 121393, sympy.fibonacci(26) = 121393.
# ==> True.
# n = 27: F(27) = 196418, sympy.fibonacci(27) = 196418.
# ==> True.
# n = 28: F(28) = 317811, sympy.fibonacci(28) = 317811.
# ==> True.
# n = 29: F(29) = 514229, sympy.fibonacci(29) = 514229.
# ==> True.
# n = 30: F(30) = 832040, sympy.fibonacci(30) = 832040.
# ==> True.
# n = 31: F(31) = 1346269, sympy.fibonacci(31) = 1346269.
# ==> True.
# n = 32: F(32) = 2178309, sympy.fibonacci(32) = 2178309.
# ==> True.
# n = 33: F(33) = 3524578, sympy.fibonacci(33) = 3524578.
# ==> True.
# n = 34: F(34) = 5702887, sympy.fibonacci(34) = 5702887.
# ==> True.
# n = 35: F(35) = 9227465, sympy.fibonacci(35) = 9227465.
# ==> True.
# n = 36: F(36) = 14930352, sympy.fibonacci(36) = 14930352.
# ==> True.
# n = 37: F(37) = 24157817, sympy.fibonacci(37) = 24157817.
# ==> True.
# n = 38: F(38) = 39088169, sympy.fibonacci(38) = 39088169.
# ==> True.
# n = 39: F(39) = 63245986, sympy.fibonacci(39) = 63245986.
# ==> True.
# n = 40: F(40) = 102334155, sympy.fibonacci(40) = 102334155.
# ==> True.