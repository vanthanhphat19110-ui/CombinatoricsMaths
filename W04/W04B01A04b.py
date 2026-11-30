# Bài tập A04b: Giải hệ thức đệ quy bằng sympy.rsolve, in 06 số hạng đầu.
from sympy import symbols, Function, rsolve, simplify

n = symbols('n', integer = True)
a = Function('a')
solution = rsolve(a(n) - 6 * a(n - 1) + 11 * a(n - 2) - 6 * a(n - 3), a(n), {a(0): 2, a(1): 5, a(2): 15})

print(f"Solution: {solution}")
for i in range(6):
    print(f"n = {i}: a({i}) = {solution.subs(n, i)}.")

# Result:
# Solution: -2**n + 2*3**n + 1
# n = 0: a(0) = 2.
# n = 1: a(1) = 5.
# n = 2: a(2) = 15.
# n = 3: a(3) = 47.
# n = 4: a(4) = 147.
# n = 5: a(5) = 455.