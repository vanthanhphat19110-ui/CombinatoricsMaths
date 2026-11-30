# Bài tập A08b: Giải hệ thức đệ quy bằng sympy.rsolve, in 06 số hạng đầu.
from sympy import symbols, Function, rsolve, simplify

n = symbols('n', integer = True)
a = Function('a')
solution = rsolve(a(n) - 2 * a(n - 1) - 2**n, a(n), {a(0): 1})

print(f"Solution: {solution}")
for i in range(6):
    print(f"n = {i}: a({i}) = {solution.subs(n, i)}.")

# Result:
# Solution: 2**n*n + 2**n
# n = 0: a(0) = 1.
# n = 1: a(1) = 4.
# n = 2: a(2) = 12.
# n = 3: a(3) = 32.
# n = 4: a(4) = 80.
# n = 5: a(5) = 192.