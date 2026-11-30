# Bài tập A02: Giải hệ thức đệ quy bằng sympy.rsolve, in 06 số hạng đầu.
from sympy import symbols, Function, rsolve, simplify

n = symbols('n', integer = True)
a = Function('a')
solution = rsolve(a(n) - 4 * a(n - 1) + 4 * a(n - 2), a(n), {a(0): 1, a(1): 3})

print(f"Solution: {solution}")
for i in range(7):
    print(f"n = {i}: a({i}) = {solution.subs(n, i)}.")

# Result:
# Solution: 2**n + 2**(n - 1)*n
# n = 0: a(0) = 1.
# n = 1: a(1) = 3.
# n = 2: a(2) = 8.
# n = 3: a(3) = 20.
# n = 4: a(4) = 48.
# n = 5: a(5) = 112.
# n = 6: a(6) = 256.